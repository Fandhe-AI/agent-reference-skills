// Claude Code のセッションログ（JSONL）と memory の列挙・読み取り・イベント化と、並列数の上限。
// import に副作用は無い。読み取りだけを行う。
// 読むログの形式とイベントの意味: ../../references/measure-questions.md
import { createReadStream } from 'node:fs'
import { readdir, realpath, stat } from 'node:fs/promises'
import { homedir } from 'node:os'
import { join } from 'node:path'
import { isTime } from './decision-records.mjs'
import { LIMITS, OversizeError } from './limits.mjs'

const SKILL_NAME = /^[A-Za-z0-9][A-Za-z0-9._:-]{0,127}$/
const AUTOMATIC_TEXT = ['<task-notification', '<local-command', '<command-name', '<bash-', '<system-reminder']

/** `--root` を渡さないときのログの置き場。 */
export const defaultRoots = () => [join(homedir(), '.claude', 'projects')]

/** ログの列挙で使う、開けない対象の数と重複の記録。
 * - inspect: stat の結果。開けなければ null を返し、unreadable に数える（同じパスは 1 回）
 * - isFirst: 同じ実体（dev と ino）の 1 回目だけ true。種類を確かめた後に呼ぶ */
export function createInspector() {
  const seen = new Set()
  let unreadable = 0
  return {
    get unreadable() {
      return unreadable
    },
    fail() {
      unreadable++
    },
    async inspect(path) {
      try {
        return await stat(path, { bigint: true })
      } catch {
        if (!seen.has(path)) unreadable++
        seen.add(path)
        return null
      }
    },
    // 対象外の symlink が同じ実体のログを隠さないよう、種類の確認とは分ける。
    isFirst(info) {
      const key = `${info.dev}:${info.ino}`
      if (seen.has(key)) return false
      seen.add(key)
      return true
    },
  }
}

/** 各 root の直下のディレクトリにある `*.jsonl` を列挙する。
 * - 戻り値: files は実体パスの昇順（dev と ino が同じものは 1 つ）。unreadable は開けない対象の数
 * - エラー: root 自体を読めなければ例外 */
export async function listLogFiles(roots) {
  const found = createInspector()
  const files = []

  // 別名で重ねて渡した root は、開けない対象を二重に数えないよう実体パスでまとめる。
  const realRoots = new Set()
  for (const root of roots) realRoots.add(await realpath(root))

  for (const root of realRoots) {
    for (const project of await readdir(root)) {
      const dir = join(root, project)
      const dirInfo = await found.inspect(dir)
      if (!dirInfo?.isDirectory() || !found.isFirst(dirInfo)) continue
      let names
      try {
        names = await readdir(dir)
      } catch {
        found.fail()
        continue
      }
      for (const name of names.filter((n) => n.endsWith('.jsonl'))) {
        const path = join(dir, name)
        const info = await found.inspect(path)
        if (!info) continue
        // FIFO などは開くと戻らないことがあるため、通常ファイルだけを残す。
        if (!info.isFile()) found.fail()
        else if (found.isFirst(info)) files.push(await realpath(path).catch(() => path))
      }
    }
  }
  return { files: files.sort(), unreadable: found.unreadable }
}

/** 各 root の `<project>/memory/*.md`（MEMORY.md を除く）を列挙する。
 * - 戻り値: files は実体パス順の `{ path, project, dir, name }`（dir は project のディレクトリ）。unreadable は開けない対象の数
 * - エラー: root 自体を読めなければ例外 */
export async function listMemoryFiles(roots) {
  const seen = new Set()
  const files = []
  let unreadable = 0
  const realRoots = new Set()
  for (const root of roots) realRoots.add(await realpath(root))

  for (const root of realRoots) {
    for (const project of await readdir(root)) {
      const dir = join(root, project)
      const memory = join(dir, 'memory')
      let names
      try {
        names = await readdir(memory)
      } catch (error) {
        // memory の無い project と、project でない直下のファイルは対象外。
        if (error.code !== 'ENOENT' && error.code !== 'ENOTDIR') unreadable++
        continue
      }
      for (const name of names.filter((n) => n.endsWith('.md') && n !== 'MEMORY.md')) {
        try {
          const path = await realpath(join(memory, name))
          const info = await stat(path, { bigint: true })
          if (!info.isFile()) {
            unreadable++
            continue
          }
          const key = `${info.dev}:${info.ino}`
          if (!seen.has(key)) files.push({ path, project, dir, name })
          seen.add(key)
        } catch {
          unreadable++
        }
      }
    }
  }
  return { files: files.sort((a, b) => (a.path < b.path ? -1 : 1)), unreadable }
}

/** バイトの列を行に分ける。
 * - bytes は改行を含む長さ。terminated が false なのは、改行で終わらない末尾の行だけ
 * - maxLineBytes を超える行は本文を持たず、`text: null` と `oversize: true` にする（bytes は数え続ける）
 * - readline は U+2028 / U+2029 でも行を切り JSON を壊すため、バイト 0x0A だけで分ける
 * - エラー: 読んだ総量が maxTotalBytes を超えたら OversizeError */
export async function* readLines(chunks, { maxLineBytes = LIMITS.lineBytes, maxTotalBytes = Infinity } = {}) {
  let parts = []
  let size = 0
  let total = 0
  const add = (piece) => {
    size += piece.length
    if (size > maxLineBytes) parts = []
    else parts.push(piece)
  }
  const line = (terminated) => {
    const bytes = size + (terminated ? 1 : 0)
    const made = size > maxLineBytes
      ? { text: null, bytes, terminated, oversize: true }
      : { text: Buffer.concat(parts).toString('utf8'), bytes, terminated }
    parts = []
    size = 0
    return made
  }
  for await (const chunk of chunks) {
    total += chunk.length
    if (total > maxTotalBytes) throw new OversizeError('展開後の大きさが上限を超える')
    let from = 0
    for (let end = chunk.indexOf(0x0a); end !== -1; end = chunk.indexOf(0x0a, from)) {
      add(chunk.subarray(from, end))
      yield line(true)
      from = end + 1
    }
    if (from < chunk.length) add(chunk.subarray(from))
  }
  if (size > 0) yield line(false)
}

const isObject = (value) => value !== null && typeof value === 'object' && !Array.isArray(value)
const skillName = (value) => (typeof value === 'string' && SKILL_NAME.test(value) ? value : null)
const unknown = (reason) => ({ type: 'unknown', reason })

// 質問の行の帰属。state はそのファイルで直前に起動したスキルと、その後の人の発言の有無。
// rank は複製を統合するときの優先順位（大きい方を採る）。
function originOf(line, state) {
  const attributed = skillName(line.attributionSkill)
  if (attributed) return { rank: 3, origin: 'skill', name: attributed }
  if (!state.launched) return { rank: 0, origin: 'spontaneous', name: null }
  if (state.humanSpoke || !state.name) return { rank: 2, origin: 'unknown', name: state.name }
  return { rank: 1, origin: 'skill', name: state.name }
}

/** 同じ質問の複製 2 つの帰属から 1 つを選ぶ。引数の順に依らない。
 * - 順: rank が大きい方。同じなら名前のある方、名前が小さい方 */
export function preferOrigin(a, b) {
  if (a.rank !== b.rank) return a.rank > b.rank ? a : b
  if (a.name === null || b.name === null) return a.name === null ? b : a
  return b.name < a.name ? b : a
}

function launch(state, name) {
  Object.assign(state, { launched: true, name: skillName(name), humanSpoke: false })
}

function assistantEvents(line, state) {
  const events = []
  const at = isTime(line.timestamp) ? Date.parse(line.timestamp) : null
  let badTime = false
  let text = null
  for (const block of Array.isArray(line.message.content) ? line.message.content : []) {
    if (!isObject(block)) continue
    if (block.type === 'text' && typeof block.text === 'string') text = block.text
    if (block.type !== 'tool_use') continue
    if (block.name === 'Skill') launch(state, block.input?.skill)
    if (block.name !== 'AskUserQuestion') continue
    const questions = block.input?.questions
    const valid = typeof block.id === 'string' && block.id !== '' && Array.isArray(questions) && questions.length > 0 &&
      questions.every((q) => typeof q?.question === 'string')
    if (!valid) events.push(unknown('question'))
    else if (at === null) badTime = true
    else {
      const skill = originOf(line, state)
      events.push({ type: 'question', id: block.id, at, questions: questions.map((q) => q.question), skill })
    }
  }
  if (text !== null && line.message.stop_reason === 'end_turn') {
    const messageId = line.message.id
    if (typeof messageId !== 'string') events.push(unknown('shape'))
    else if (at === null) badTime = true
    else events.push({ type: 'finalText', messageId, at, text })
  }
  if (badTime) events.push(unknown('timestamp'))
  return events
}

// 結果の行が持つ質問と回答。候補の抽出が使う。値の検査は呼び出し側が行う。
const resultDetail = (line) => ({
  questions: line.toolUseResult.questions,
  values: line.toolUseResult.answers,
  annotations: line.toolUseResult.annotations,
  cwd: line.cwd,
  sessionId: line.sessionId,
  timestamp: line.timestamp,
})

function userEvents(line, state) {
  const { content } = line.message
  const blocks = typeof content === 'string' ? [{ type: 'text', text: content }] : content.filter(isObject)
  const results = blocks.filter((b) => b.type === 'tool_result' && typeof b.tool_use_id === 'string')
  // toolUseResult は行に 1 つなので、結果のブロックが 1 つのときだけ対応づける。
  const detail = results.length === 1 && line.toolUseResult?.questions !== undefined ? resultDetail(line) : undefined
  const events = results
    .map((b) => {
      const answers = line.toolUseResult?.answers
      if (b.is_error === true) return { type: 'answer', id: b.tool_use_id, answers: null }
      // 質問への結果かは全ファイルを統合するまで分からないため、形の不正は undefined で渡す。
      const keys = isObject(answers) ? Object.keys(answers) : undefined
      return { type: 'answer', id: b.tool_use_id, answers: keys, ...(detail && { result: detail }) }
    })

  const texts = blocks.filter((b) => b.type === 'text' && typeof b.text === 'string').map((b) => b.text)
  if (texts.length === 0) return events
  if (texts[0].startsWith('<command-message>')) {
    const name = /<command-name>\/?([^<]*)<\/command-name>/.exec(texts[0].slice(0, 2000))
    launch(state, name?.[1])
    return events
  }
  const kind = line.origin?.kind
  const automatic = line.isMeta || line.isCompactSummary ||
    (kind ? kind !== 'human' : AUTOMATIC_TEXT.some((prefix) => texts[0].startsWith(prefix)))
  if (!automatic) state.humanSpoke = true
  return events
}

function lineEvents(raw, state) {
  if (raw.trim() === '') return []
  let line
  try {
    line = JSON.parse(raw)
  } catch {
    return [unknown('json')]
  }
  if (!isObject(line) || typeof line.type !== 'string') return [unknown('shape')]
  if (line.isSidechain === true) return []
  // ターン中に送られた人の発言は、user の行が無くこの形だけで残ることがある。
  if (line.type === 'attachment') {
    if (line.attachment?.type === 'queued_command' && line.attachment.origin?.kind === 'human') state.humanSpoke = true
    return []
  }
  if (line.type !== 'user' && line.type !== 'assistant') return []
  const content = line.message?.content
  if (typeof content !== 'string' && !Array.isArray(content)) return [unknown('shape')]
  return line.type === 'user' ? userEvents(line, state) : assistantEvents(line, state)
}

/** 1 ファイルを 1 行ずつ読み、question / answer / finalText / unknown のイベントを出す。line は行番号。
 * - cursor: `{ offset, line }`（読み終えた位置）。渡すとその続きを読み、改行で終わった行だけを扱って cursor を進める
 * - maxLineBytes を超える行は unknown（oversize）にする。改行の無い末尾でも出し、cursor は進めない
 * - エラー: 読み取りに失敗したら例外（呼び出し側は途中の結果と cursor を捨てる） */
export async function* readEvents(file, cursor, { maxLineBytes } = {}) {
  const state = { launched: false, name: null, humanSpoke: false }
  let number = cursor?.line ?? 0
  const lines = readLines(createReadStream(file, { start: cursor?.offset ?? 0 }), { maxLineBytes })
  for await (const { text, bytes, terminated, oversize } of lines) {
    if (cursor && !terminated && !oversize) return
    number++
    // 読めない行は人の発言かもしれないので、以後の質問の帰属を断定しない。
    if (oversize) state.humanSpoke = true
    for (const event of oversize ? [unknown('oversize')] : lineEvents(text, state)) yield { ...event, line: number }
    if (cursor && terminated) Object.assign(cursor, { offset: cursor.offset + bytes, line: number })
  }
}

/** ログの先頭から読み、最初に現れる `cwd` を返す。無ければ null。 */
export async function firstCwd(file, { maxLineBytes } = {}) {
  for await (const { text, oversize } of readLines(createReadStream(file), { maxLineBytes })) {
    // 長すぎる行は、同じファイルを読む抽出の側が件数に数える。
    if (oversize) continue
    try {
      const { cwd } = JSON.parse(text)
      if (typeof cwd === 'string' && cwd !== '') return cwd
    } catch {
      // 壊れた行と null の行は飛ばす。
    }
  }
  return null
}

/** 同時実行数を limit 以下に保って fn を適用し、結果を入力順で返す。 */
export async function mapLimit(items, limit, fn) {
  const results = new Array(items.length)
  let next = 0
  async function worker() {
    while (next < items.length) {
      const index = next++
      results[index] = await fn(items[index])
    }
  }
  await Promise.all(Array.from({ length: Math.min(limit, items.length) }, worker))
  return results
}
