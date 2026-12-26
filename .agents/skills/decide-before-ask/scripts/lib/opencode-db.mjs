// OpenCode の SQLite の DB の列挙・読み取り・回答の変換。import に副作用は無い。
// - DB と WAL へ書かない（WAL に中身があるときは、SQLite が `-shm` を作成・更新し得る）
// - 読むのは session_v2・session_message・session_part の必要な列だけ（DB には認証情報の表もある）
// 読む DB の形式: ../../references/record-format.md。開き方: ../../references/extract-decisions.md
import { statSync } from 'node:fs'
import { realpath } from 'node:fs/promises'
import { homedir } from 'node:os'
import { join } from 'node:path'
import { pathToFileURL } from 'node:url'
import { SELECTED } from './candidates.mjs'
import { LIMITS, OversizeError } from './limits.mjs'
import { createInspector } from './log-sources.mjs'

/** `--opencode-db` を渡さないときの DB。 */
export const defaultOpencodeDb = () => join(homedir(), '.local', 'share', 'opencode', 'opencode.db')

/** DB の実体パスの列にする。
 * - 戻り値: files は重複の無い実体パス。unreadable は開けない対象と通常ファイル以外の数 */
export async function listOpencodeDbs(paths) {
  const found = createInspector()
  const files = new Set()
  for (const path of paths) {
    const info = await found.inspect(path)
    if (!info) continue
    if (!info.isFile()) found.fail()
    else files.add(await realpath(path).catch(() => path))
  }
  return { files: [...files], unreadable: found.unreadable }
}

/** `node:sqlite` を返す。無いか URL のクエリが SQLite へ渡らない Node では undefined。読み込み時の ExperimentalWarning は出さない。 */
export function loadSqlite() {
  const emit = process.emitWarning
  process.emitWarning = (warning, ...rest) => {
    const type = typeof rest[0] === 'string' ? rest[0] : (rest[0]?.type ?? warning?.name)
    if (type !== 'ExperimentalWarning') emit.call(process, warning, ...rest)
  }
  try {
    const sqlite = process.getBuiltinModule?.('node:sqlite')
    return sqlite && appliesUrlQuery(sqlite) ? sqlite : undefined
  } finally {
    process.emitWarning = emit
  }
}

// URL の対応は `node:sqlite` より後の版。クエリが捨てられると immutable が効かないため、実際に開いて確かめる。
// `/dev/null` の下にファイルは作れないので、`mode=memory` が SQLite へ渡ったときだけ開ける。
function appliesUrlQuery({ DatabaseSync }) {
  try {
    new DatabaseSync(new URL('file:///dev/null/probe.db?mode=memory'), { readOnly: true }).close()
    return true
  } catch {
    return false
  }
}

const statOf = (path) => statSync(path, { bigint: true, throwIfNoEntry: false })

/** 差分判定の値。DB 本体は WAL への追記では変わらないため、`-wal` を合わせる。
 * - 戻り値: ino は DB、size は合計、mtimeMs は新しい方
 * - エラー: DB が無ければ例外 */
export function databaseStamp(path) {
  const db = statSync(path, { bigint: true })
  const wal = statOf(`${path}-wal`)
  const mtime = wal && wal.mtimeMs > db.mtimeMs ? wal.mtimeMs : db.mtimeMs
  return { ino: String(db.ino), size: Number(db.size + (wal?.size ?? 0n)), mtimeMs: Number(mtime) }
}

const isObject = (value) => value !== null && typeof value === 'object' && !Array.isArray(value)
const unknown = (reason) => ({ type: 'unknown', reason })

// ミリ秒の整数を ISO 形式にする。整数でない値と日時の範囲外は null。
function isoTime(value) {
  if (!Number.isInteger(value)) return null
  const date = new Date(value)
  return Number.isNaN(date.getTime()) ? null : date.toISOString()
}

function validQuestions(questions) {
  return Array.isArray(questions) && questions.length > 0 &&
    questions.every((q) => typeof q?.question === 'string') &&
    // 回答の値は質問文をキーにするため、重なると対応が決められない。
    new Set(questions.map((q) => q.question)).size === questions.length
}

// 質問ごとの回答（文字列の配列）を、questionCandidates が読む形へ直す。
function toResult(questions, answers) {
  const asked = []
  const values = []
  questions.forEach(({ question, header, options, multiple }, index) => {
    const list = answers[index]
    const labels = new Set(Array.isArray(options) ? options.map((option) => option?.label) : [])
    const valid = Array.isArray(list) && list.every((item) => typeof item === 'string') &&
      (multiple === true || list.length <= 1)
    // 全要素が重複の無い label なら、連結せずに配列のまま選択済みとして渡す。
    const selected = multiple === true && valid && new Set(list).size === list.length &&
      list.every((item) => item !== '' && labels.has(item))
    // 2 要素以上でそうでなければ、連結した文が別の label と一致しても採らないよう選択肢を渡さない。
    const mixed = valid && list.length > 1 && !selected && Array.isArray(options)
    asked.push({ question, header, options: mixed ? [] : options, ...(selected && { [SELECTED]: list }) })
    if (Array.isArray(list) && list.length === 0) return
    values.push([question, valid ? list.join(', ') : null])
  })
  return { questions: asked, values: Object.fromEntries(values) }
}

/** ツールの部品 1 つをイベントの列にする。
 * - 戻り値: 回答済みの質問は answer、読めない形は unknown、質問でない部品と未回答は空
 * - answer の result には cwd と sessionId が無い（呼び出し側が足す） */
export function partEvents(part) {
  if (!isObject(part) || part.type !== 'tool' || part.name !== 'question') return []
  const { id, state, time } = part
  if (!isObject(state)) return [unknown('shape')]
  // 未完了の部品は入力が書きかけのことがあるため、入力より先に状態を見る。
  if (['error', 'streaming', 'running'].includes(state.status)) return []
  if (state.status !== 'completed') return [unknown('shape')]
  const questions = state.input?.questions
  if (typeof id !== 'string' || id === '' || !validQuestions(questions)) return [unknown('question')]
  const answers = state.metadata?.answers
  if (!Array.isArray(answers) || answers.length !== questions.length) return [unknown('answer')]
  const timestamp = isoTime(time?.completed)
  if (timestamp === null || isoTime(time.created) === null) return [unknown('timestamp')]
  // 呼び出し id は会話をまたいで重なり得る。fork の複製は id と作成日時が同じになる。
  const toolUseId = `opencode:${id}:${time.created}`
  return [{ type: 'answer', id: toolUseId, result: { ...toResult(questions, answers), timestamp } }]
}

const COLUMNS = {
  session_v2: ['id', 'directory', 'time_created'],
  session_message: ['id', 'session_id', 'type', 'seq', 'data'],
  session_part: ['message_id', 'session_id', 'ordinal', 'type', 'data'],
}

// 上限を超える値は NULL にして、JS へ持ってこない。長さは octet_length で値を読まずに得る。
const capped = (column, max) => `CASE WHEN octet_length(${column}) <= ${max} THEN ${column} END`
// 大きすぎる data は中を調べられないので、質問の有無にかかわらず行を残して数える。
const asks = (column, max) => `(octet_length(${column}) > ${max} OR instr(${column}, '"question"') > 0)`

const messageRows = (max) => `
  SELECT s.id AS sessionId, ${capped('s.directory', max)} AS directory, s.time_created AS created, m.seq AS seq,
    -1 AS ordinal, 'message' AS kind, ${capped('m.data', max)} AS data
  FROM session_message m JOIN session_v2 s ON s.id = m.session_id
  WHERE m.type = 'assistant' AND ${asks('m.data', max)}`

const partRows = (max) => `
  SELECT s.id, ${capped('s.directory', max)}, s.time_created, m.seq, p.ordinal, 'part', ${capped('p.data', max)}
  FROM session_part p JOIN session_message m ON m.id = p.message_id JOIN session_v2 s ON s.id = p.session_id
  WHERE p.type = 'tool' AND ${asks('p.data', max)}`

function dataEvents({ kind, data }) {
  if (data === null) return [unknown('oversize')]
  let value
  try {
    value = JSON.parse(data)
  } catch {
    return [unknown('json')]
  }
  if (kind === 'part') return isObject(value) ? partEvents(value) : [unknown('shape')]
  if (!isObject(value) || !Array.isArray(value.content)) return [unknown('shape')]
  return value.content.flatMap(partEvents)
}

// 必要な表と列が無ければ null。session_part は、表ごと無ければ読まない。
function queryEvents(db, { maxValueBytes, maxRows, maxBytes }) {
  const info = db.prepare('SELECT name FROM pragma_table_info(?)')
  const columns = (table) => new Set(info.all(table).map((row) => row.name))
  const has = (table) => {
    const names = columns(table)
    return COLUMNS[table].every((name) => names.has(name))
  }
  const parts = columns('session_part').size > 0
  if (!has('session_v2') || !has('session_message') || (parts && !has('session_part'))) return null

  const tooMany = () => new OversizeError('DB の取得結果が上限を超える')
  const moved = db.prepare(
    `SELECT DISTINCT session_id AS id FROM session_message WHERE type = 'location-switched' LIMIT ${maxRows + 1}`)
  const switched = new Set(moved.all().map((row) => row.id))
  if (switched.size > maxRows) throw tooMany()
  // 元のセッションを fork より先に読み、重複した回答には元の作業場所を使う。
  const query = [messageRows(maxValueBytes), ...(parts ? [partRows(maxValueBytes)] : [])].join(' UNION ALL ')
  // 並べ替えは取得する値をすべてメモリへ持つので、先に件数と総量を確かめる。
  const size = db.prepare(`SELECT count(*) AS count,
    coalesce(sum(coalesce(octet_length(data), 0) + coalesce(octet_length(directory), 0)), 0) AS bytes
    FROM (${query})`).get()
  if (size.count > maxRows || size.bytes > maxBytes) throw tooMany()
  const events = []
  for (const row of db.prepare(`${query} ORDER BY created, sessionId, seq, ordinal`).iterate()) {
    // 移動したセッションは、質問の時点の作業場所が分からない。
    const cwd = switched.has(row.sessionId) ? null : row.directory
    for (const event of dataEvents(row)) {
      if (event.type !== 'answer') events.push(event)
      else events.push({ ...event, result: { ...event.result, cwd, sessionId: row.sessionId } })
    }
  }
  return events
}

const fingerprint = (path) =>
  [path, `${path}-wal`].map((file) => {
    const info = statOf(file)
    return info ? `${info.ino}:${info.size}:${info.mtimeNs}` : ''
  }).join('/')

const hasContent = (path) => (statOf(path)?.size ?? 0n) > 0n

/** DB を読み取り専用で開き、answer / unknown のイベントの列を返す。
 * - 引数: path は実体パス（`-wal` の場所を決めるため）。sqlite は loadSqlite の戻り値
 * - 戻り値: 必要な表・列が無ければ null
 * - 上限: maxValueBytes を超える値の行は unknown（oversize）にする（作業場所なら持たない）
 * - エラー: 開けない・読めない・読み取り中にファイルが変わった場合は例外。行数と総量の超過は OversizeError */
export function readOpencodeDb(path, {
  sqlite, maxValueBytes = LIMITS.dbValueBytes, maxRows = LIMITS.dbRows, maxBytes = LIMITS.dbBytes,
}) {
  const before = fingerprint(path)
  // WAL もジャーナルも空なら immutable にし、`-shm` と `-wal` を作らせない。中身があれば未反映の行を読む。
  const immutable = !hasContent(`${path}-wal`) && !hasContent(`${path}-journal`)
  const url = pathToFileURL(path)
  if (immutable) url.searchParams.set('immutable', '1')
  const db = new sqlite.DatabaseSync(url, { readOnly: true })
  let events
  try {
    // 並べ替えで会話の内容を一時ファイルへ書かせない。
    db.exec('PRAGMA temp_store = MEMORY')
    db.exec('BEGIN')
    events = queryEvents(db, { maxValueBytes, maxRows, maxBytes })
  } finally {
    db.close()
  }
  // immutable は他の書き込みを検知しないので、読み取り中の変化を自分で確かめる。
  if (immutable && fingerprint(path) !== before) throw new Error('database changed while reading')
  return events
}
