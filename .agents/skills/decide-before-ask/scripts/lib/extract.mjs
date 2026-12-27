// Claude Code と Codex のログ、OpenCode の DB、memory の未処理分から候補を作り、置き場へ書く。import に副作用は無い。
// 差分処理と出力の規則: ../../references/extract-decisions.md
import { createHash } from 'node:crypto'
import { readFile, readdir, realpath, stat } from 'node:fs/promises'
import { basename, dirname, join } from 'node:path'
import * as zlib from 'node:zlib'
import { StoreError, assertFits, loadStore, saveStore } from './candidate-store.mjs'
import { memoryCandidate, parseMemory, questionCandidates } from './candidates.mjs'
import { listCodexFiles, readCodexEvents } from './codex-logs.mjs'
import { LIMITS, OversizeError } from './limits.mjs'
import { firstCwd, listLogFiles, listMemoryFiles, readEvents } from './log-sources.mjs'
import { assertMaskWorks } from './mask.mjs'
import { databaseStamp, listOpencodeDbs, loadSqlite as loadNodeSqlite, readOpencodeDb } from './opencode-db.mjs'
import { UNKNOWN_SCOPE, createScopeResolver } from './repo-scope.mjs'

const REASONS = [
  'json', 'shape', 'question', 'answer', 'timestamp', 'frontmatter', 'description',
  'noQuestion', 'asyncQuestion', 'compressed', 'sqlite', 'schema', 'oversize',
]

// state.json のキー。パス名に含まれ得る秘密情報を置き場へ残さない。
const stateKey = (path) => createHash('sha256').update(path).digest('hex')

// project 名と一致する cwd がすべて同じリポジトリを指すときだけ、そのリポジトリにする。
// 読んだ位置に依らないよう、毎回ログの先頭から引く。
async function projectScope({ dir, project }, resolve, { lineBytes }) {
  const scopes = new Set()
  try {
    for (const name of (await readdir(dir)).filter((n) => n.endsWith('.jsonl'))) {
      const path = join(dir, name)
      try {
        if (!(await stat(path)).isFile()) continue
        const cwd = await firstCwd(await realpath(path), { maxLineBytes: lineBytes })
        if (cwd?.replace(/[^A-Za-z0-9]/g, '-') === project) scopes.add(resolve(cwd))
      } catch {
        // 読めないログは手掛かりにしない。
      }
    }
  } catch {
    return UNKNOWN_SCOPE
  }
  return scopes.size === 1 ? [...scopes][0] : UNKNOWN_SCOPE
}

/** 1 ファイル分の集計。読み切ったファイルだけを全体へ足すため、分けて持つ。
 * - 引数: ids は既にある候補の id、used は既存の候補と他のファイルから貯めたバイト数
 * - エラー: 書く候補が置き場の上限を超えた時点で StoreError（書く段階で必ず失敗する量） */
function fileTally({ ids, used, maxBytes }) {
  const tally = { rows: new Map(), reasons: {}, bytes: 0, duplicate: 0 }
  tally.skip = (reason) => {
    tally.reasons[reason] = (tally.reasons[reason] ?? 0) + 1
  }
  tally.add = (row) => {
    if (ids.has(row.id) || tally.rows.has(row.id)) {
      tally.duplicate++
      return
    }
    tally.bytes += Buffer.byteLength(JSON.stringify(row)) + 1
    assertFits('candidates.jsonl', used + tally.bytes, maxBytes)
    tally.rows.set(row.id, row)
  }
  return tally
}

async function readLog({ path }, cursor, { resolve, mask, caps, tally }) {
  const project = basename(dirname(path))
  for await (const event of readEvents(path, cursor, { maxLineBytes: caps.lineBytes })) {
    if (event.type === 'unknown') tally.skip(event.reason)
    if (event.type !== 'answer' || !event.result || event.answers === null) continue
    const { id: toolUseId, result, line } = event
    questionCandidates({ toolUseId, result, scope: resolve(result.cwd), project, line, mask }, tally)
  }
}

async function readCodexLog({ path }, { resolve, mask, createDecompress, caps, tally }) {
  let asked = false
  const options = {
    createDecompress, maxLineBytes: caps.lineBytes, maxTotalBytes: caps.zstdBytes,
    maxPendingCalls: caps.pendingCalls, maxPendingBytes: caps.pendingBytes,
  }
  for await (const event of readCodexEvents(path, options)) {
    if (event.type === 'unknown') tally.skip(event.reason)
    if (event.type === 'asked') asked = true
    if (event.type !== 'answer') continue
    const { id: toolUseId, result, line } = event
    const scope = resolve(result.cwd)
    questionCandidates({ toolUseId, result, scope, project: null, line, mask }, tally)
  }
  if (!asked) tally.skip('noQuestion')
}

// 必要な表・列が無ければ false。
function readDatabase({ path }, { sqlite, resolve, mask, caps, tally }) {
  const limits = { maxValueBytes: caps.dbValueBytes, maxRows: caps.dbRows, maxBytes: caps.dbBytes }
  const events = readOpencodeDb(path, { sqlite, ...limits })
  if (!events) return false
  for (const event of events) {
    if (event.type === 'unknown') {
      tally.skip(event.reason)
      continue
    }
    const { id: toolUseId, result } = event
    const scope = resolve(result.cwd)
    questionCandidates({ toolUseId, result, scope, project: null, line: null, mask }, tally)
  }
  return true
}

async function readMemory(file, { size, mtimeMs }, { scopeOf, mask, caps, tally }) {
  if (size > caps.memoryBytes) throw new OversizeError('memory が上限を超える')
  const parsed = parseMemory(await readFile(file.path, 'utf8'))
  if (parsed.unknown) return tally.skip(parsed.unknown)
  tally.add(memoryCandidate({
    project: file.project,
    name: file.name,
    description: parsed.description,
    modifiedAt: parsed.modified ?? new Date(mtimeMs).toISOString(),
    scope: await scopeOf(file),
    mask,
  }))
}

/** 抽出を実行し、件数だけの集計を返す。
 * - 引数: roots は Claude Code のログの親ディレクトリ、codexRoots は Codex のホーム、opencodeDbs は OpenCode の DB、
 *   home は置き場の絶対パス、limit は読むファイル数の上限、mask は mask.mjs の形の関数。
 *   createDecompress・loadSqlite と limits（LIMITS の一部の上書き）はテスト用の差し替え
 * - エラー: マスクの自己テスト・置き場の検証・root の読み取りの失敗と、置き場の上限超えは例外。何も書かない */
export async function extract({
  roots, codexRoots = [], opencodeDbs = [], home, limit = Infinity, mask,
  createDecompress = zlib.createZstdDecompress, loadSqlite = loadNodeSqlite, limits = {},
}) {
  assertMaskWorks(mask)
  const caps = { ...LIMITS, ...limits }
  const store = loadStore(home, { maxBytes: caps.storeBytes })
  const logs = await listLogFiles(roots)
  const codexLogs = await listCodexFiles(codexRoots)
  const databases = await listOpencodeDbs(opencodeDbs)
  const memories = await listMemoryFiles(roots)
  let sqliteModule
  const sqlite = () => (sqliteModule ??= loadSqlite())
  const resolve = createScopeResolver()
  const scopes = new Map()
  const scopeOf = (file) => {
    if (!scopes.has(file.dir)) scopes.set(file.dir, projectScope(file, resolve, caps))
    return scopes.get(file.dir)
  }

  const unreadable = [logs, codexLogs, databases, memories].reduce((sum, list) => sum + list.unreadable, 0)
  const files = { read: 0, skipped: 0, remaining: 0, unreadable }
  const counts = { added: 0, duplicate: 0, sessionOnly: 0, withheld: 0, unknownScope: 0, uncategorized: 0 }
  const unknown = Object.fromEntries(REASONS.map((reason) => [reason, 0]))
  const positions = new Map(store.files)
  const added = []
  // saveStore が書く大きさと合わせる。区切りの改行は、足す行があるときだけ書かれる。
  const old = store.existing
  let usedBytes = old?.length ? old.length + (old[old.length - 1] === 0x0a ? 0 : 1) : 0
  const targets = [
    ...logs.files.map((path) => ({ path, kind: 'claude' })),
    ...codexLogs.files.map((path) => ({ path, kind: 'codex' })),
    ...databases.files.map((path) => ({ path, kind: 'opencode' })),
    ...memories.files.map((file) => ({ ...file, kind: 'memory' })),
  ].map((target) => ({ ...target, key: stateKey(target.path) }))
  // 上限で分けても全ファイルに届くよう、未読、次に前回の処理が古い順に読む。
  const lastRead = ({ key }) => store.files.get(key)?.mtimeMs ?? -1
  targets.sort((a, b) => lastRead(a) - lastRead(b))

  for (const target of targets) {
    const tally = fileTally({ ids: store.ids, used: usedBytes, maxBytes: caps.storeBytes })
    const { key, kind } = target
    try {
      let now
      if (kind === 'opencode') {
        now = databaseStamp(target.path)
      } else {
        const info = await stat(target.path, { bigint: true })
        now = { ino: String(info.ino), size: Number(info.size), mtimeMs: Number(info.mtimeMs) }
      }
      const seen = store.files.get(key)
      if (seen && seen.ino === now.ino && seen.size === now.size && seen.mtimeMs === now.mtimeMs) {
        files.skipped++
        continue
      }
      // 展開や DB の読み取りができない Node では位置を記録せず、Node の更新後に読めるようにする。
      if (kind === 'codex' && target.path.endsWith('.zst') && !createDecompress) {
        unknown.compressed++
        continue
      }
      if (kind === 'opencode' && !sqlite()) {
        unknown.sqlite++
        continue
      }
      // 読めないファイルは上限の枠を使わない。
      if (files.read >= limit) {
        files.remaining++
        continue
      }
      const resume = kind === 'claude' && seen && seen.ino === now.ino && now.size >= seen.offset
      const cursor = resume ? { offset: seen.offset, line: seen.line } : { offset: 0, line: 0 }
      if (kind === 'claude') await readLog(target, cursor, { resolve, mask, caps, tally })
      else if (kind === 'codex') await readCodexLog(target, { resolve, mask, createDecompress, caps, tally })
      else if (kind === 'memory') await readMemory(target, now, { scopeOf, mask, caps, tally })
      // 形式の合わない DB も位置を記録しない。
      else if (!readDatabase(target, { sqlite: sqlite(), resolve, mask, caps, tally })) {
        unknown.schema++
        continue
      }
      // Codex のログと OpenCode の DB は毎回全体を読むため、位置は進めない。memory は全体を読み終えた位置にする。
      const position = kind === 'memory' ? { offset: now.size, line: 0 } : cursor
      positions.set(key, { ...now, ...position })
    } catch (error) {
      // 置き場の上限超えはファイルの失敗にせず、全体を止める。
      if (error instanceof StoreError) throw error
      // 上限を超えたファイルも位置を記録せず、毎回数える。
      if (error instanceof OversizeError) unknown.oversize++
      files.unreadable++
      continue
    }
    files.read++
    for (const [reason, count] of Object.entries(tally.reasons)) unknown[reason] += count
    counts.duplicate += tally.duplicate
    usedBytes += tally.bytes
    for (const [id, row] of tally.rows) {
      store.ids.add(id)
      added.push(row)
    }
  }

  // 件数は実際に書いた行で数える。読み取り後に別の実行が先に書いた行は duplicate にする。
  const written = saveStore(home, added, positions, { maxBytes: caps.storeBytes })
  counts.added = written.length
  counts.duplicate += added.length - written.length
  for (const row of written) {
    if (row.sessionOnly) counts.sessionOnly++
    if (row.withheld) counts.withheld++
    if (row.scope === UNKNOWN_SCOPE) counts.unknownScope++
    if (row.category === null) counts.uncategorized++
  }
  return { files, candidates: counts, unknown }
}
