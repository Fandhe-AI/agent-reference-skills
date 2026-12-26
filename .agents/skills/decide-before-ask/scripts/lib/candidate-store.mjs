// 置き場のファイルの読み込み・ロック・原子的な書き込み。
// - 壊れたファイルと通常ファイル以外は StoreError / RecordError にし、何も書かない
// - エラー文にパスと値を入れない
// 形式と差分処理の規則: ../../references/extract-decisions.md
import { randomBytes } from 'node:crypto'
import {
  chmodSync, closeSync, fchmodSync, fsyncSync, lstatSync, mkdirSync, openSync, readFileSync, renameSync, rmSync,
  unlinkSync, writeFileSync,
} from 'node:fs'
import { basename, dirname, join } from 'node:path'
import { loadRecords, parseRecords } from './decision-records.mjs'
import { LIMITS } from './limits.mjs'

export class StoreError extends Error {}

const isObject = (value) => value !== null && typeof value === 'object' && !Array.isArray(value)
const isCount = (value) => Number.isSafeInteger(value) && value >= 0

/** size が上限を超えれば StoreError。次に読めなくなる内容は、書く前に止める。 */
export function assertFits(name, size, maxBytes) {
  if (size > maxBytes) throw new StoreError(`${name} が大きさの上限を超える`)
}

/** ファイルが無ければ null。通常ファイルでないか、maxBytes を超えれば失敗にする。 */
function readRegular(home, name, maxBytes) {
  const file = join(home, name)
  try {
    const info = lstatSync(file)
    if (!info.isFile()) throw new StoreError(`${name} が通常ファイルでない`)
    assertFits(name, info.size, maxBytes)
    return readFileSync(file)
  } catch (error) {
    if (error.code === 'ENOENT') return null
    if (error instanceof StoreError) throw error
    throw new StoreError(`${name} を読めない`)
  }
}

function parseJson(buffer, name, split) {
  try {
    const content = new TextDecoder('utf-8', { fatal: true, ignoreBOM: true }).decode(buffer)
    if (!split) return JSON.parse(content)
    return content === '' ? [] : content.replace(/\n$/, '').split('\n').map((line) => JSON.parse(line))
  } catch {
    throw new StoreError(`${name} が壊れている`)
  }
}

function candidateRows(buffer) {
  if (buffer === null) return []
  const rows = parseJson(buffer, 'candidates.jsonl', true)
  const valid = (row) => isObject(row) && typeof row.id === 'string' && row.id !== ''
  if (!rows.every(valid)) throw new StoreError('candidates.jsonl が壊れている')
  return rows
}

function stateFiles(buffer) {
  if (buffer === null) return new Map()
  const state = parseJson(buffer, 'state.json', false)
  const valid = (entry) => isObject(entry) && typeof entry.ino === 'string' && typeof entry.mtimeMs === 'number' &&
    isCount(entry.size) && isCount(entry.offset) && isCount(entry.line)
  if (!isObject(state) || state.version !== 1 || !isObject(state.files) || !Object.values(state.files).every(valid)) {
    throw new StoreError('state.json が壊れている')
  }
  return new Map(Object.entries(state.files))
}

/** 置き場の 3 ファイルを読んで検証する。何も書かない。
 * - 戻り値: 既存の候補のバイト列、候補と記録の id の集合、処理済みの位置 */
export function loadStore(home, { maxBytes = LIMITS.storeBytes } = {}) {
  const existing = readRegular(home, 'candidates.jsonl', maxBytes)
  const files = stateFiles(readRegular(home, 'state.json', maxBytes))
  const ids = new Set([...candidateRows(existing), ...loadRecords(home, { maxBytes })].map((row) => row.id))
  return { existing, ids, files }
}

/** 同じディレクトリの一時ファイル（0600）へ書いてから rename する。失敗時は元のファイルを残し、一時ファイルを消す。 */
export function writeAtomic(file, data, { rename = renameSync } = {}) {
  const temporary = join(dirname(file), `.${basename(file)}.${randomBytes(8).toString('hex')}.tmp`)
  const descriptor = openSync(temporary, 'wx', 0o600)
  try {
    try {
      // umask に左右されないようにする。
      fchmodSync(descriptor, 0o600)
      writeFileSync(descriptor, data)
      fsyncSync(descriptor)
    } finally {
      closeSync(descriptor)
    }
    rename(temporary, file)
  } catch (error) {
    unlinkSync(temporary)
    throw error
  }
}

/** 置き場の `.lock` を取って同期関数を実行する。
 * - 残ったロックは奪わない（持ち主の生死を競合なく判定できないため）
 * - エラー: 取れなければ StoreError。置き場は作らない */
export function withLock(home, action) {
  const file = join(home, '.lock')
  let descriptor
  try {
    descriptor = openSync(file, 'wx', 0o600)
  } catch (error) {
    if (error.code === 'EEXIST') throw new StoreError('別の処理が実行中（置き場に .lock がある）')
    throw new StoreError(`置き場に書き込めない（${error.code ?? '原因不明'}）`)
  }
  try {
    return action()
  } finally {
    closeSync(descriptor)
    rmSync(file, { force: true })
  }
}

/** 候補を行の単位で読む。
 * - 戻り値: lines は改行で分けた行（末尾の改行は空の要素として残る）、rows は解析した行
 * - エラー: 壊れた行と id の重複は StoreError */
export function loadCandidates(home, { maxBytes = LIMITS.storeBytes } = {}) {
  const buffer = readRegular(home, 'candidates.jsonl', maxBytes)
  const rows = candidateRows(buffer)
  if (new Set(rows.map((row) => row.id)).size !== rows.length) throw new StoreError('candidates.jsonl の id が重複している')
  return { lines: buffer === null ? [] : buffer.toString('utf8').split('\n'), rows }
}

/** loadCandidates の行を書き戻す。 */
export function saveCandidates(home, lines) {
  const data = Buffer.from(lines.join('\n'))
  assertFits('candidates.jsonl', data.length, LIMITS.storeBytes)
  writeAtomic(join(home, 'candidates.jsonl'), data)
}

/** 記録の全体を検証してから書く。
 * - エラー: 検証に通らなければ RecordError、records.jsonl がシンボリックリンクなら StoreError */
export function saveRecords(home, records, { maxBytes = LIMITS.storeBytes } = {}) {
  const file = join(home, 'records.jsonl')
  // rename はリンクを通常ファイルへ置き換えてしまうので拒否する。
  if (lstatSync(file, { throwIfNoEntry: false })?.isSymbolicLink()) {
    throw new StoreError('records.jsonl がシンボリックリンクのため書き換えない')
  }
  const data = Buffer.from(records.map((record) => `${JSON.stringify(record)}\n`).join(''))
  parseRecords(data)
  assertFits('records.jsonl', data.length, maxBytes)
  writeAtomic(file, data)
}

/** ロック内で置き場を読み直し、まだ無い id の候補を末尾に足して位置を書く。既存の行はバイト単位で残す。
 * - 順: candidates.jsonl → state.json（間で止まっても次回は id で重複しない）
 * - 戻り値: 実際に足した行 */
export function saveStore(home, added, files, { maxBytes = LIMITS.storeBytes } = {}) {
  mkdirSync(home, { recursive: true, mode: 0o700 })
  chmodSync(home, 0o700)
  return withLock(home, () => {
    const { existing, ids } = loadStore(home, { maxBytes })
    const fresh = added.filter((row) => !ids.has(row.id))
    const old = existing ?? Buffer.alloc(0)
    const newline = fresh.length > 0 && old.length > 0 && old[old.length - 1] !== 0x0a ? '\n' : ''
    const lines = fresh.map((row) => `${JSON.stringify(row)}\n`).join('')
    const data = Buffer.concat([old, Buffer.from(newline + lines)])
    const state = Buffer.from(`${JSON.stringify({ version: 1, files: Object.fromEntries(files) })}\n`)
    assertFits('candidates.jsonl', data.length, maxBytes)
    assertFits('state.json', state.length, maxBytes)
    writeAtomic(join(home, 'candidates.jsonl'), data)
    writeAtomic(join(home, 'state.json'), state)
    return fresh
  })
}
