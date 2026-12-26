// 候補の一覧・有効化・見送りと、記録の撤回の判定。読み書きをしない純粋関数で、現在時刻は引数で受ける。
// - 候補の行は id 以外が未検証なので、すべての値を疑う
// 規則: ../../references/record-format.md
import { safeSessionId } from './candidates.mjs'
import { ALWAYS_ASK_CATEGORIES, DECIDABLE_CATEGORIES, isScope, isTime, parseRecords } from './decision-records.mjs'
import { mask } from './mask.mjs'

// 旧版はこの長さ（コードポイント数）で決定を切り、切った印を残さなかった。
const LEGACY_LIMIT = 200

/** 指定した候補を扱えない。文には --ids の位置と理由だけを入れる。 */
export class RejectedError extends Error {}

const REASONS = {
  'always-ask': '必ず聞く類型',
  category: '類型が決まっていない',
  decision: '決定の文が無い',
  truncated: '決定の文が切り詰められた可能性があるか、長すぎる',
  secret: '決定の文に秘密情報とみなす値がある',
  'needs-decision': '回答の候補は、条件を含めた判断文を --decision で指定する',
  override: '--decision を使える候補でない（回答の候補と、切り詰めの候補だけ）',
  scope: '範囲が決まっていない（--scope で指定する）',
  'session-only': 'セッション限り（--expires が要る）',
  expired: '期限が切れている',
  invalid: '記録にできない値がある',
}

// 候補の行から記録の 8 キーだけを組み立てる。
const toRecord = (candidate, { scope, expires, decision }) => ({
  id: candidate.id,
  category: candidate.category,
  decision: decision ?? (candidate.withheld ? null : candidate.decision),
  scope: scope ?? candidate.scope,
  source: candidate.source,
  decidedAt: candidate.decidedAt,
  expiresAt: expires ?? candidate.expiresAt,
  status: 'active',
})

const isRecord = (record) => {
  try {
    parseRecords(Buffer.from(`${JSON.stringify(record)}\n`))
    return true
  } catch {
    return false
  }
}

// truncated が false の行だけは長さを問わない。欄の無い旧版の行と不正な値は長さで拒む側に倒す。
const maybeTruncated = ({ truncated, decision }) => truncated === true ||
  (truncated !== false && typeof decision === 'string' && Array.from(decision).length >= LEGACY_LIMIT)

// 保存済みの決定は古い規則で伏せた可能性があるので、出力の前にもう一度検査する。
function shown(decision) {
  if (typeof decision !== 'string') return { decision: null }
  const result = mask(decision)
  return result.secret ? { decision: null, withheld: 'secret' } : { decision: result.text }
}

// 確認用の質問文。欄の無い古い行は、質問への回答ならその旨を出す。
function context({ source, question, questionWithheld, evidence }, legacy) {
  const shownQuestion = typeof question === 'string' ? shown(question) : { decision: null }
  const secret = questionWithheld === 'secret' || shownQuestion.withheld === 'secret'
  const questionNote = secret ? '秘密情報を含むため出さない'
    : legacy && source === 'question-answer' ? '質問文なし（古い形式）' : null
  const { sessionId, line } = evidence ?? {}
  return {
    question: secret ? null : shownQuestion.decision,
    questionNote,
    evidence: {
      sessionId: safeSessionId(sessionId, mask),
      line: Number.isSafeInteger(line) ? line : null,
    },
  }
}

// 保存された決定の文を、そのまま判断にできない理由。利用者が完全な文を指定すれば解消する。
// 回答の決定は選択肢の label だけで、説明・質問文・メモにある対象の限定や例外が落ちる。
// source は未検証なので、本文がそのまま判断文になる memory だけを外す。
function inexactReasons(candidate) {
  if (candidate.source !== 'memory') return ['needs-decision']
  return maybeTruncated(candidate) ? ['truncated'] : []
}

/** 候補を有効にできない理由の配列。空なら有効にできる。一覧の表示と apply の拒否で共用する。 */
export function blockers(candidate, { scope, expires, now, decision }) {
  const record = toRecord(candidate, { scope, expires, decision })
  const reasons = []
  if (ALWAYS_ASK_CATEGORIES.includes(record.category)) reasons.push('always-ask')
  else if (!DECIDABLE_CATEGORIES.includes(record.category)) reasons.push('category')
  if (typeof record.decision !== 'string' || record.decision.trim() === '') reasons.push('decision')
  const inexact = inexactReasons(candidate)
  if (decision === undefined) reasons.push(...inexact)
  else if (inexact.length === 0) reasons.push('override')
  // 自由記述と秘密情報で伏せた回答は、判断文を指定しても有効にしない。
  if (['freeform', 'secret'].includes(candidate.withheld) && !reasons.includes('decision')) reasons.push('decision')
  if (typeof record.decision === 'string' && mask(record.decision).secret) reasons.push('secret')
  if (!isScope(record.scope)) reasons.push('scope')
  if (candidate.sessionOnly !== false && expires === undefined) reasons.push('session-only')
  const { expiresAt } = record
  if (expiresAt !== null && !(isTime(expiresAt) && now.getTime() < Date.parse(expiresAt))) reasons.push('expired')
  if (reasons.length === 0 && !isRecord(record)) reasons.push('invalid')
  return reasons
}

/** 類型と範囲が同じか。範囲は lookup と同じく大文字小文字を区別しない。 */
export const sameTarget = (a, b) =>
  a.category === b.category && String(a.scope).toLowerCase() === String(b.scope).toLowerCase()

const compare = (a, b) => (a < b ? -1 : a > b ? 1 : 0)
const sortKeys = (row) =>
  [String(row.category), String(row.scope).toLowerCase(), String(row.decidedAt), row.id]
const byOrder = (a, b) => {
  const right = sortKeys(b)
  return sortKeys(a).reduce((result, key, index) => result || compare(key, right[index]), 0)
}

// 判断文を書く材料の説明とメモ。欄の無い古い行の説明は null（説明が無いことを表す [] と区別する）。
function material({ descriptions, descriptionsWithheld, note, noteWithheld }) {
  const valid = Array.isArray(descriptions) && descriptions.every((item) => typeof item === 'string')
  const results = valid ? descriptions.map(shown) : []
  const hidden = descriptionsWithheld === 'secret' || results.some((result) => result.withheld === 'secret')
  const shownNote = shown(note)
  const noteHidden = noteWithheld === 'secret' || shownNote.withheld === 'secret'
  return {
    descriptions: valid && !hidden ? results.map((result) => result.decision) : null,
    descriptionsWithheld: hidden ? 'secret' : null,
    note: noteHidden ? null : shownNote.decision,
    noteWithheld: noteHidden ? 'secret' : null,
  }
}

/** 未処理の候補を類型と範囲でまとめた出力オブジェクト。 */
export function listCandidates(rows, records, now) {
  const taken = new Set(records.map((record) => record.id))
  const active = records.filter((record) => record.status === 'active')
  const pending = rows.filter((row) => row.status === 'candidate' && !taken.has(row.id)).sort(byOrder)
  const groups = []
  pending.forEach((row, index) => {
    let group = groups.at(-1)
    if (!group || !sameTarget(group, row)) {
      const related = active
        .filter((record) => record.category === row.category)
        .map(({ id, scope, decision, decidedAt, expiresAt }) => ({ id, scope, ...shown(decision), decidedAt, expiresAt }))
      group = { category: row.category, scope: row.scope, records: related, candidates: [] }
      groups.push(group)
    }
    const { id, decision, withheld, source, decidedAt, expiresAt, sessionOnly } = row
    group.candidates.push({
      number: index + 1, id, withheld, ...shown(withheld ? null : decision), source, decidedAt, expiresAt, sessionOnly,
      hasNote: typeof row.hasNote === 'boolean' ? row.hasNote : null,
      ...context(row, row.question === undefined),
      ...material(row),
      blockers: blockers(row, { now }),
      conflictsWith: active.filter((r) => sameTarget(r, row) && r.decision !== decision).map((r) => r.id),
    })
  })
  const hidden = {
    applied: rows.filter((row) => taken.has(row.id)).length,
    rejected: rows.filter((row) => row.status === 'rejected' && !taken.has(row.id)).length,
  }
  return { result: 'list', groups, hidden }
}

// 期限付きの record が切れた後も残すべき記録か。期限が record より後（無期限を含む）のもの。
const outlives = (other, record) =>
  record.expiresAt !== null && (other.expiresAt === null || Date.parse(other.expiresAt) > Date.parse(record.expiresAt))

const refuse = (index, reason) => new RejectedError(`--ids の ${index + 1} 番目: ${reason}`)

// ids の順に、未処理の候補の位置を返す。
function pendingIndexes(rows, records, ids) {
  const taken = new Set(records.map((record) => record.id))
  return ids.map((id, index) => {
    const at = rows.findIndex((row) => row.id === id)
    if (at === -1) throw refuse(index, '候補に無い')
    if (taken.has(id)) throw refuse(index, '有効化済み')
    if (rows[at].status === 'rejected') throw refuse(index, '見送り済み')
    if (rows[at].status !== 'candidate') throw refuse(index, '未処理の候補でない')
    return at
  })
}

/** 指定した候補を有効にした後の記録を返す。1 件でも不適なら RejectedError で、何も返さない。
 * - 期限付きの記録は、自分より後まで有効な記録を置き換えない（期限後にその記録が再び効く）
 * - 戻り値: records は書き込む全体、superseded は置き換えた記録の id */
export function applyCandidates(rows, records, ids, { scope, expires, now, decision }) {
  const added = []
  pendingIndexes(rows, records, ids).forEach((at, index) => {
    const reasons = blockers(rows[at], { scope, expires, now, decision })
    if (reasons.length > 0) throw refuse(index, reasons.map((reason) => REASONS[reason]).join('・'))
    const record = toRecord(rows[at], { scope, expires, decision })
    if (added.some((other) => sameTarget(other, record))) throw refuse(index, '類型と範囲が同じ候補を同時に指定している')
    // 残る記録より新しくないと、参照で選ばれないか矛盾になる。
    const shadowed = records.some((other) => other.status === 'active' && sameTarget(other, record) &&
      outlives(other, record) && Date.parse(other.decidedAt) >= Date.parse(record.decidedAt))
    if (shadowed) throw refuse(index, '期限付きで、残る記録より新しくない')
    added.push(record)
  })
  const superseded = []
  const kept = records.map((record) => {
    const replaced = added.some((other) => sameTarget(other, record) && !outlives(record, other))
    if (record.status !== 'active' || !replaced) return record
    superseded.push(record.id)
    return { ...record, status: 'superseded' }
  })
  return { records: [...kept, ...added], superseded }
}

/** 指定した記録を参照されない状態にした全体を返す。1 件でも active の記録でなければ RejectedError で、何も返さない。 */
export function revokeRecords(records, ids) {
  ids.forEach((id, index) => {
    if (!records.some((record) => record.id === id && record.status === 'active')) {
      throw refuse(index, '有効な記録に無い')
    }
  })
  return records.map((record) => (ids.includes(record.id) ? { ...record, status: 'superseded' } : record))
}

/** 見送りにする候補の行の位置を返す。類型を問わず、未処理の候補だけを受け付ける。 */
export const rejectCandidates = pendingIndexes
