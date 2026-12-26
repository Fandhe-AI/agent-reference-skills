// 判断記録（records.jsonl）の定数・置き場の解決・検証・読み込み・選択。import に副作用は無い。
// - 読み取りだけを行う。検証に通らない行が 1 つでもあれば全体を失敗にする（聞く側へ倒す）
// - エラー文には行番号・キー名・理由の種類だけを入れる。記録の値と置き場のパスは入れない
// 形式と参照の規則: ../../references/record-format.md
import { lstatSync, readFileSync, statSync } from 'node:fs'
import { homedir } from 'node:os'
import { isAbsolute, join } from 'node:path'
import { LIMITS } from './limits.mjs'

/** 記録があっても必ず利用者に聞く類型。 */
export const ALWAYS_ASK_CATEGORIES = Object.freeze(['secrets', 'cost', 'legal', 'visibility', 'safety-gate'])
/** 記録を引いて判断の材料にできる類型。 */
export const DECIDABLE_CATEGORIES = Object.freeze([
  'merge', 'unprotected-merge', 'delete', 'archive', 'bypass', 'ruleset-change',
  'review-loop', 'out-of-scope-finding', 'reversible-technical',
])
export const CATEGORIES = Object.freeze([...ALWAYS_ASK_CATEGORIES, ...DECIDABLE_CATEGORIES])
export const SOURCES = Object.freeze(['user-message', 'question-answer', 'memory'])
export const STATUSES = Object.freeze(['candidate', 'active', 'superseded'])

const KEYS = ['id', 'category', 'decision', 'scope', 'source', 'decidedAt', 'expiresAt', 'status']
const ID = /^[A-Za-z0-9][A-Za-z0-9._-]{0,127}$/
const OWNER = '[A-Za-z0-9][A-Za-z0-9_-]{0,38}'
const NAME = '(?!\\.{1,2}$)[A-Za-z0-9._-]{1,100}'
const REPO = new RegExp(`^${OWNER}/${NAME}$`)
const SCOPE = new RegExp(`^(global|org:${OWNER}|repo:${OWNER}/${NAME})$`)
const TIME = /^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(\.\d{3})?Z$/

/** 引数・環境変数の誤り。 */
export class UsageError extends Error {}
/** 記録の破損・読み取り失敗。 */
export class RecordError extends Error {}

export const isRepo = (value) => REPO.test(value)
export const isScope = (value) => typeof value === 'string' && SCOPE.test(value)

/** 置き場の絶対パスを返す。空文字と相対パスは UsageError。 */
export function resolveHome(env) {
  const home = env.DECIDE_BEFORE_ASK_HOME ?? join(homedir(), '_', 'decisions')
  if (!isAbsolute(home)) throw new UsageError('判断記録の置き場は絶対パスで指定する（DECIDE_BEFORE_ASK_HOME または HOME）')
  return home
}

// 実在しない日時は Date が繰り上げるため、往復して同じ文字列になるものだけを通す。
export function isTime(value) {
  const match = typeof value === 'string' && TIME.exec(value)
  if (!match) return false
  const date = new Date(value)
  return !Number.isNaN(date.getTime()) && date.toISOString() === (match[1] ? value : `${value.slice(0, -1)}.000Z`)
}

const CHECKS = {
  id: (v) => typeof v === 'string' && ID.test(v),
  category: (v) => CATEGORIES.includes(v),
  decision: (v) => typeof v === 'string' && v.trim() !== '',
  scope: isScope,
  source: (v) => SOURCES.includes(v),
  decidedAt: isTime,
  expiresAt: (v) => v === null || isTime(v),
  status: (v) => STATUSES.includes(v),
}

function parseLine(line, number) {
  const fail = (reason) => new RecordError(`records.jsonl の ${number} 行目: ${reason}`)
  let record
  try {
    record = JSON.parse(line)
  } catch {
    throw fail('JSON として読めない')
  }
  if (record === null || typeof record !== 'object' || Array.isArray(record)) throw fail('オブジェクトでない')
  const missing = KEYS.find((key) => !Object.hasOwn(record, key))
  if (missing) throw fail(`キー ${missing} が無い`)
  if (Object.keys(record).length !== KEYS.length) throw fail('未知のキーがある')
  const invalid = KEYS.find((key) => !CHECKS[key](record[key]))
  if (invalid) throw fail(`キー ${invalid} の値が不正`)
  // 値はすべて文字列か null なので、直後に ':' を持つ文字列の数がキーの出現数になる。
  const names = [...line.matchAll(/"(?:[^"\\]|\\.)*"(\s*:)?/g)].filter((m) => m[1]).length
  if (names !== KEYS.length) throw fail('キーが重複している')
  return record
}

/** records.jsonl のバイト列を検証して記録の配列にする。末尾の改行 1 つは許す。 */
export function parseRecords(buffer) {
  let text
  try {
    text = new TextDecoder('utf-8', { fatal: true, ignoreBOM: true }).decode(buffer)
  } catch {
    throw new RecordError('records.jsonl が UTF-8 でない')
  }
  if (text === '') return []
  const ids = new Set()
  return text.replace(/\n$/, '').split('\n').map((line, index) => {
    const record = parseLine(line, index + 1)
    if (ids.has(record.id)) throw new RecordError(`records.jsonl の ${index + 1} 行目: id が重複している`)
    ids.add(record.id)
    return record
  })
}

/** 置き場の記録を読む。records.jsonl 自体が無いときだけ空配列。maxBytes を超えるファイルは RecordError。 */
export function loadRecords(home, { maxBytes = LIMITS.storeBytes } = {}) {
  const file = join(home, 'records.jsonl')
  const unreadable = (error) => new RecordError(`records.jsonl を読めない（${error?.code ?? '原因不明'}）`)
  try {
    lstatSync(file)
  } catch (error) {
    if (error.code === 'ENOENT') return []
    throw unreadable(error)
  }
  let buffer
  try {
    // 通常ファイル以外（FIFO 等）は読み込みが終わらないことがあるため先に弾く。
    const info = statSync(file)
    if (!info.isFile()) throw new RecordError('records.jsonl が通常ファイルでない')
    if (info.size > maxBytes) throw new RecordError('records.jsonl が大きさの上限を超える')
    buffer = readFileSync(file)
  } catch (error) {
    if (error instanceof RecordError) throw error
    throw unreadable(error)
  }
  return parseRecords(buffer)
}

/** 有効な記録から 1 件を選ぶ。
 * - 前提: records は parseRecords を通したもの。now は Date
 * - 戻り値: result が found / none / conflict の出力オブジェクト */
export function selectDecision(records, { category, repo, now }) {
  const usable = records.filter(
    (r) => r.category === category && r.status === 'active' && (r.expiresAt === null || now.getTime() < Date.parse(r.expiresAt)),
  )
  // owner と repo は大文字小文字を区別しない（GitHub と同じ扱い）。
  for (const scope of [`repo:${repo}`, `org:${repo.split('/')[0]}`, 'global']) {
    const matched = usable.filter((r) => r.scope.toLowerCase() === scope.toLowerCase())
    if (matched.length === 0) continue
    // 件数は入力しだいなので、引数へ展開しない。
    const latest = matched.reduce((max, r) => Math.max(max, Date.parse(r.decidedAt)), -Infinity)
    const newest = matched.filter((r) => Date.parse(r.decidedAt) === latest)
    const [first] = newest
    if (newest.some((r) => r.decision !== first.decision)) {
      return { result: 'conflict', category, scope: first.scope, ids: newest.map((r) => r.id) }
    }
    const { status, ...found } = first
    return { result: 'found', ...found }
  }
  return { result: 'none', category }
}
