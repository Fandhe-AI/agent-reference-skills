// Codex のセッションログ（rollout）の列挙・読み取り・回答の変換。import に副作用は無い。読み取りだけを行う。
// 読むログの形式: ../../references/record-format.md
import { createReadStream, lstatSync, statSync } from 'node:fs'
import { readdir, realpath } from 'node:fs/promises'
import { homedir } from 'node:os'
import { join } from 'node:path'
import { pipeline } from 'node:stream'
// 名前付きの import は、zstd の無い Node で読み込みに失敗する。
import * as zlib from 'node:zlib'
import { LIMITS, OversizeError } from './limits.mjs'
import { createInspector, readLines } from './log-sources.mjs'

const LOG_DIRS = ['sessions', 'archived_sessions']
const LOG_NAME = /^rollout-.*\.jsonl(\.zst)?$/
const NOTE = 'user_note: '

/** `--codex-root` を渡さないときの Codex のホーム。 */
export const codexHome = (env) => env.CODEX_HOME || join(homedir(), '.codex')

/** path があるか。途中がディレクトリでない場合も「無い」。権限などのエラーは投げる。 */
export function exists(path) {
  try {
    return lstatSync(path, { throwIfNoEntry: false }) !== undefined
  } catch (error) {
    if (error.code === 'ENOTDIR') return false
    throw error
  }
}

/** root の下に `sessions` か `archived_sessions` があるか。種類は問わない（ディレクトリ以外は列挙で unreadable になる）。 */
export const hasCodexLogs = (root) => LOG_DIRS.some((name) => exists(join(root, name)))

/** root の下の `sessions` か `archived_sessions` がディレクトリ（symlink は先を見る）か。
 * - エラー: どちらもディレクトリと確かめられず、権限などで確認できないものがあれば投げる */
export function hasCodexLogDirectory(root) {
  let failure
  for (const name of LOG_DIRS) {
    try {
      if (statSync(join(root, name), { throwIfNoEntry: false })?.isDirectory()) return true
    } catch (error) {
      if (error.code !== 'ENOTDIR' && error.code !== 'ELOOP') failure = error
    }
  }
  if (failure) throw failure
  return false
}

/** 各 root の `sessions` と `archived_sessions` を再帰でたどり、rollout を列挙する。
 * - 戻り値: files は実体パスの昇順（dev と ino が同じものは 1 つ）。unreadable は開けない対象の数 */
export async function listCodexFiles(roots) {
  const found = createInspector()
  const files = []

  async function walk(dir) {
    const info = await found.inspect(dir)
    if (!info) return
    if (!info.isDirectory()) return found.fail()
    // symlink の循環も、同じ実体を 1 回だけたどることで止まる。
    if (!found.isFirst(info)) return
    let entries
    try {
      entries = await readdir(dir, { withFileTypes: true })
    } catch {
      return found.fail()
    }
    for (const entry of entries) {
      const path = join(dir, entry.name)
      const named = LOG_NAME.test(entry.name)
      if (!named && !entry.isDirectory() && !entry.isSymbolicLink()) continue
      const target = await found.inspect(path)
      if (!target) continue
      if (target.isDirectory()) await walk(path)
      else if (!named) continue
      // FIFO などは開くと戻らないことがあるため、通常ファイルだけを残す。
      else if (!target.isFile()) found.fail()
      else if (found.isFirst(target)) files.push(await realpath(path).catch(() => path))
    }
  }

  for (const root of roots) {
    for (const name of LOG_DIRS) {
      const dir = join(root, name)
      if (exists(dir)) await walk(dir)
    }
  }
  return { files: files.sort(), unreadable: found.unreadable }
}

const isObject = (value) => value !== null && typeof value === 'object' && !Array.isArray(value)

function parseJson(value) {
  try {
    return JSON.parse(value)
  } catch {
    return undefined
  }
}

function parseQuestions(source) {
  const questions = typeof source === 'string' ? parseJson(source)?.questions : undefined
  if (!Array.isArray(questions) || questions.length === 0) return null
  const valid = questions.every((q) => typeof q?.id === 'string' && q.id !== '' && typeof q.question === 'string')
  if (!valid) return null
  // id か質問文が重なると、回答との対応が決められない。
  const unique = (key) => new Set(questions.map((q) => q[key])).size === questions.length
  return unique('id') && unique('question') ? questions : null
}

/** 回答の出力を、質問文をキーにした values と annotations へ直す。
 * - 戻り値: 出力全体が読めなければ null。読めない回答の値は null、未回答の質問はキーを作らない */
export function toAnswer(questions, output) {
  const answers = typeof output === 'string' ? parseJson(output)?.answers : undefined
  if (!isObject(answers)) return null
  const ids = new Set(questions.map((q) => q.id))
  if (!Object.keys(answers).every((id) => ids.has(id))) return null
  const values = []
  const annotations = []
  for (const { id, question } of questions) {
    if (!Object.hasOwn(answers, id)) continue
    const list = answers[id]?.answers
    if (Array.isArray(list) && list.length === 0) continue
    const [first, note] = Array.isArray(list) ? list : []
    const noted = typeof note === 'string' && note.startsWith(NOTE)
    const valid = typeof first === 'string' && (list.length === 1 || (list.length === 2 && noted))
    values.push([question, valid ? first : null])
    if (valid && noted) annotations.push([question, { notes: note.slice(NOTE.length) }])
  }
  return { values: Object.fromEntries(values), annotations: Object.fromEntries(annotations) }
}

const unknown = (reason) => ({ type: 'unknown', reason })

function callEvents(payload, state) {
  if (payload.name === 'request_user_input_async') return [{ type: 'asked' }, unknown('asyncQuestion')]
  if (payload.name !== 'request_user_input') return []
  const questions = parseQuestions(payload.arguments)
  if (!questions || typeof payload.call_id !== 'string' || payload.call_id === '') {
    return [{ type: 'asked' }, unknown('question')]
  }
  // 同じ呼び出し id の出し直しは置き換えるので、前の分を引いてから、足す前に確かめる。
  const previous = state.pending.get(payload.call_id)
  const bytes = Buffer.byteLength(payload.call_id) + Buffer.byteLength(payload.arguments) + state.cwdBytes
  const total = state.pendingBytes - (previous?.bytes ?? 0) + bytes
  if (state.pending.size + (previous ? 0 : 1) > state.maxPendingCalls || total > state.maxPendingBytes) {
    throw new OversizeError('回答を待つ質問が上限を超える')
  }
  state.pendingBytes = total
  state.pending.set(payload.call_id, { questions, cwd: state.cwd, bytes })
  return [{ type: 'asked' }]
}

function outputEvents(payload, timestamp, state) {
  const asked = state.pending.get(payload.call_id)
  if (!asked) return []
  state.pending.delete(payload.call_id)
  state.pendingBytes -= asked.bytes
  const answer = toAnswer(asked.questions, payload.output)
  if (!answer) return [unknown('answer')]
  const result = { questions: asked.questions, ...answer, cwd: asked.cwd, sessionId: state.sessionId, timestamp }
  return [{ type: 'answer', id: payload.call_id, result }]
}

// 作業場所は形を確かめていないので、文字列でなければ、書かれていた行の長さを大きさの上限として使う。
function setCwd(state, cwd, raw) {
  state.cwd = cwd
  state.cwdBytes = Buffer.byteLength(typeof cwd === 'string' ? cwd : cwd == null ? '' : raw)
}

function lineEvents(raw, state) {
  if (raw.trim() === '') return []
  const line = parseJson(raw)
  if (line === undefined) return [unknown('json')]
  if (!isObject(line) || typeof line.type !== 'string' || !isObject(line.payload)) return [unknown('shape')]
  const { type, payload, timestamp } = line
  // fork したログには親の session_meta が続くため、最初の 1 つだけを使う。
  if (type === 'session_meta' && !state.started) {
    Object.assign(state, { started: true, sessionId: payload.id })
    setCwd(state, payload.cwd, raw)
  }
  if (type === 'turn_context') setCwd(state, payload.cwd, raw)
  if (type !== 'response_item') return []
  if (payload.type === 'function_call') return callEvents(payload, state)
  return payload.type === 'function_call_output' ? outputEvents(payload, timestamp, state) : []
}

/** 1 ファイルを先頭から読み、asked / answer / unknown のイベントを出す。line は行番号。
 * - 改行で終わった行だけを扱う。回答の行だけでは質問と cwd が分からないため、続きからは読まない
 * - 引数: createDecompress は `.zst` を展開するストリームの生成。`.zst` では必須。maxTotalBytes は `.zst` の展開後だけに掛ける。
 *   maxPendingCalls と maxPendingBytes は回答を待つ質問の件数と合計
 * - エラー: 長すぎる行、展開後の超過、回答を待つ質問の超過は OversizeError。作業場所や呼び出しの行が欠けると範囲と対応を誤るので、行だけを飛ばさない
 * - エラー: 読み取りと展開の失敗、`.zst` の空の展開結果・改行の無い末尾・読み残しは例外（呼び出し側は途中の結果を捨てる） */
export async function* readCodexEvents(path, {
  createDecompress = zlib.createZstdDecompress, maxLineBytes = LIMITS.lineBytes, maxTotalBytes = LIMITS.zstdBytes,
  maxPendingCalls = LIMITS.pendingCalls, maxPendingBytes = LIMITS.pendingBytes,
} = {}) {
  const state = {
    started: false, sessionId: null, cwd: null, cwdBytes: 0,
    pending: new Map(), pendingBytes: 0, maxPendingCalls, maxPendingBytes,
  }
  // pipe() は読み取り側のエラーを伝えないので pipeline を使う。エラーは反復で投げられる。
  const compressed = path.endsWith('.zst')
  const size = compressed ? statSync(path).size : 0
  const decompress = compressed ? createDecompress() : null
  const chunks = compressed
    ? pipeline(createReadStream(path), decompress, () => {})
    : createReadStream(path)
  let number = 0
  const lines = readLines(chunks, { maxLineBytes, maxTotalBytes: compressed ? maxTotalBytes : Infinity })
  for await (const { text, terminated, oversize } of lines) {
    if (oversize) throw new OversizeError('ログの行が上限を超える')
    if (!terminated) {
      // `.zst` は追記されないので、書きかけではなく途中で切れている。
      if (compressed) throw new Error('truncated zstd')
      return
    }
    number++
    for (const event of lineEvents(text, state)) yield { ...event, line: number }
  }
  // 切れた zstd の展開はエラーにならず、何も出ないことがある。
  if (compressed && number === 0) throw new Error('empty zstd')
  // Node の展開は最初のフレームで終わり、後続のフレームや余分なバイトはエラーにならない。
  if (compressed && decompress.bytesWritten !== size) throw new Error('unread zstd')
}
