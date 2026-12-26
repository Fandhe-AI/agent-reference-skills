// 回答と memory から候補を組み立てる純粋関数。ファイルもプロセスも触らない。
// - 質問文・メモ・選んだ選択肢の説明はマスクして確認用に持つ。自由記述・memory の本文は判定にだけ使い、戻り値に含めない
// 候補の形式と判定の規則: ../../references/extract-decisions.md
import { createHash } from 'node:crypto'
import { ALWAYS_ASK_CATEGORIES, DECIDABLE_CATEGORIES, isTime } from './decision-records.mjs'

// 持てる決定の文の上限（コードポイント数）。超える文は切らずに持たない。
export const MAX_TEXT = 2000
// 確認用に見せる文脈の上限。超える分は省く（決定の文には使わない）。
const MAX_CONTEXT = 500
const SAFE_ID = /^[A-Za-z0-9][A-Za-z0-9_-]{0,127}$/

const KEYWORDS = {
  secrets: /秘密情報|シークレット|認証情報|トークン|API ?キー|API ?key|secret|credential|token/i,
  cost: /費用|料金|課金|コスト|有料|予算|billing|pricing|\bcost/i,
  legal: /法務|ライセンス|著作権|利用規約|license|\blegal/i,
  visibility: /公開範囲|非公開|公開に|公開する|公開リポ|visibility|\bpublic\b|\bprivate\b/i,
  'safety-gate': /安全ゲート|安全上の確認|safety.?gate/i,
  'unprotected-merge':
    /(?:保護[のが]?(?:ない|無い|なし)|未保護|unprotected).{0,30}(?:マージ|merge)|(?:マージ|merge).{0,30}(?:保護[のが]?(?:ない|無い|なし)|未保護|unprotected)/i,
  merge: /マージ|\bmerge/i,
  delete: /削除|消去|\bdelete|\bremove/i,
  archive: /アーカイブ|\barchive/i,
  bypass: /バイパス|迂回|bypass/i,
  'ruleset-change': /ruleset|ルールセット|branch protection|ブランチ保護/i,
  'review-loop': /(?:レビュー|指摘)の?(?:指摘)?の?(?:ループ|連鎖)|review.?loop/i,
  'out-of-scope-finding': /スコープ外|out.of.scope/i,
}
// セッション限りの判定。過少検出は危険側なので、指示語の付く対象は原則セッション限りとみなし、
// 長く続く対象の名詞だけを除外する（除外を広げない。規則は references と揃える）。
// 除外の名詞で始まる別の語（「ルールセット」「リポート」「repo-local」）は除外しない。
const LASTING_EN = '(?:repo|project|org|organization|skill|rule)s?|repositor(?:y|ies)|polic(?:y|ies)|(?:kind|type)s? of'
const LASTING_JA = `リポジトリ|リポ|プロジェクト|組織|スキル|規約|ルール|方針|種類|類型|${LASTING_EN}`
// 「本」「当」は対象の語を列挙し、担当・基本・日本などの熟語の一部を除く。
// 対象の語に限定の語が続く形（「PR限り」）は指示語が無くても拾う。「プラン」「APR」の末尾は除く。
const SESSION_ONLY = [
  // 空白は先読みの中で読む（外に置くと、空白の有無を戻り読みして除外を抜ける）。
  new RegExp(`(?:この|今の|その|あの|これらの|それらの)(?! ?(?:(?:${LASTING_JA})(?![A-Za-z0-9_ァ-ヶー一-龠々-])))`, 'i'),
  new RegExp(`\\b(?:this|these|those|current)\\b(?! (?:${LASTING_EN})(?![\\w-]))`, 'i'),
  // 指示代名詞。一度きりを指さない形だけを除く（「これらの」「それらの」は名詞の除外を上の行で判定する）。
  /これ(?!らの|からは|からも|まで(?:通り|どおり|も))|それ(?!らの|ぞれ)|あれ(?!ば)/,
  /(?<![担基日相適見手正配該割妥不充台原根脚抜資標製弁本])[本当] ?(?:PR(?![A-Za-z])|セッション|会話|タスク|ラン(?![ァ-ヶー])|作業)/i,
  /(?:(?<![A-Za-z])PR|セッション|会話|タスク|(?<![ァ-ヶー])ラン|作業) ?(?:限り|中だけ|中のみ)/i,
  /\bsession[- ]only\b|\bfor the session\b/i,
  /今回/,
  /今(?:だけ|のみ)/,
  /\bfor now\b|\bfor the time being\b|\b(?:only|just) now\b/i,
  /(?:今日|本日|当日)(?:だけ|限り|のみ|中)/,
  /\btoday only\b|\b(?:only|just|for) today\b/i,
  /一時的/,
  /\btemporar(?:y|ily)\b/i,
  /離席中/,
  /\bwhile (?:I(?:['’]m| am) )?(?:away|AFK)\b|\bin my absence\b/i,
  /(?:(?<![0-9０-９])[1１]|一) ?[回度](?:だけ|限り|のみ|きり)/,
  /\b(?:just|only) once\b|\bonce only\b|\bone[- ]time\b/i,
]

// 質問への回答が特定の対象を指す表現。あればその対象限りの回答とみなす。
const SPECIFIC_TARGET = [
  /(?<![A-Za-z0-9&])[#＃][0-9]{1,10}/,
  /\/(?:pull|pulls|issues|merge_requests|commit)\/[0-9a-f]{1,40}/i,
  /(?:\bPR|\bissue|\bpull request|プルリクエスト|イシュー) ?[0-9]{1,10}/i,
  // コミットの sha。数字と英字の両方を含むものだけにする。
  /(?<![A-Za-z0-9])(?=[0-9a-f]{0,39}?[0-9])(?=[0-9a-f]{0,39}?[a-f])[0-9a-f]{7,40}(?![A-Za-z0-9])/,
  /当該|上記|同(?:じ)? ?(?:PR|issue|イシュー|ブランチ|コミット)/i,
]

/** 文から類型を 1 つ選ぶ。決められなければ null。 */
export function classify(text) {
  const always = ALWAYS_ASK_CATEGORIES.find((name) => KEYWORDS[name].test(text))
  if (always) return always
  let matched = DECIDABLE_CATEGORIES.filter((name) => KEYWORDS[name]?.test(text))
  if (matched.includes('unprotected-merge')) matched = matched.filter((name) => name !== 'merge')
  return matched.length === 1 ? matched[0] : null
}

export const isSessionOnly = (text) => SESSION_ONLY.some((pattern) => pattern.test(text))

const pointsAtTarget = (text) => SPECIFIC_TARGET.some((pattern) => pattern.test(text))

/** 制御文字と書式文字を除き、空白を 1 つに畳む。 */
export function cleanText(value) {
  return value.replace(/(?!\s)\p{Cf}|\uFEFF/gu, '').replace(/\s+/g, ' ').replace(/\p{Cc}/gu, '').replace(/ {2,}/g, ' ').trim()
}

// 切り詰めた文は末尾の例外や禁止条件を失うので、上限を超えたら全体を捨てて truncated にする。
const fit = (value) => (Array.from(value).length > MAX_TEXT
  ? { secret: false, text: null, truncated: true }
  : { secret: false, text: value, truncated: false })

function sanitize(value, mask) {
  const result = mask(cleanText(value))
  return result.secret ? result : fit(result.text)
}

// 確認する人に見せる文脈。全文をマスクしてから省く。
function excerpt(value, mask) {
  const result = mask(cleanText(value))
  if (result.secret) return { text: null, withheld: 'secret' }
  const points = Array.from(result.text)
  const text = points.length > MAX_CONTEXT ? `${points.slice(0, MAX_CONTEXT).join('')}…` : result.text
  return { text: text || null, withheld: null }
}

// 選んだ選択肢の説明。一部だけを見せると条件が欠けたまま読まれるので、1 つでも秘密情報なら全部を伏せる。
function explain(chosen, mask) {
  const made = chosen
    .filter((option) => cleanText(text(option.description)) !== '')
    .map((option) => excerpt(`${option.label}: ${option.description}`, mask))
  const secret = made.some((result) => result.withheld === 'secret')
  return { texts: secret ? [] : made.map((result) => result.text), withheld: secret ? 'secret' : null }
}

const digest = (prefix, parts) => `${prefix}-${createHash('sha256').update(parts.join('\0')).digest('hex').slice(0, 24)}`
const safeId = (value, mask) => (typeof value === 'string' && SAFE_ID.test(value) && !mask(value).secret ? value : null)
// OpenCode の sessionId は英大文字・小文字・数字が混ざるので、この形だけは mask の一般則を外す。
export const safeSessionId = (value, mask) => (typeof value === 'string' && /^ses_[A-Za-z0-9]{1,60}$/.test(value)
  ? (mask(value, { generic: false }).secret ? null : value)
  : safeId(value, mask))
// ログ側の名前は、切らずにマスクだけを通す。
const safeName = (value, mask) => mask(cleanText(value)).text

function candidate({ id, category, header, decision, withheld, scope, source, decidedAt, sessionOnly, evidence, truncated = false, asked = null, hasNote = false, noted = null, explained = null }) {
  return {
    id, category, header, decision, truncated, withheld, scope, source, decidedAt,
    expiresAt: sessionOnly ? decidedAt : null,
    status: 'candidate', sessionOnly, evidence,
    question: asked?.text ?? null, questionWithheld: asked?.withheld ?? null,
    hasNote, note: noted?.text ?? null, noteWithheld: noted?.withheld ?? null,
    descriptions: explained?.texts ?? [], descriptionsWithheld: explained?.withheld ?? null,
  }
}

/** 回答を label の列に分ける。分け方がちょうど 1 通り（同じ label は 1 回まで）でなければ null。 */
export function matchLabels(answer, labels, multiSelect) {
  const known = [...new Set(labels.filter((label) => label !== ''))]
  if (!multiSelect) return known.includes(answer) ? [answer] : null
  const memo = new Map()
  // position 以降の分け方を最大 2 通りまで返す。
  const split = (position) => {
    if (memo.has(position)) return memo.get(position)
    const found = []
    for (const label of known) {
      if (found.length > 1 || !answer.startsWith(label, position)) continue
      const end = position + label.length
      if (end === answer.length) found.push([label])
      else if (answer.startsWith(', ', end)) found.push(...split(end + 2).map((rest) => [label, ...rest]))
    }
    memo.set(position, found.slice(0, 2))
    return memo.get(position)
  }
  const ways = split(0)
  return ways.length === 1 && new Set(ways[0]).size === ways[0].length ? ways[0] : null
}

/** 質問に、検証済みの選択済み label の配列を持たせるキー。ログの JSON からは作れない。 */
export const SELECTED = Symbol('selected')

const isObject = (value) => value !== null && typeof value === 'object' && !Array.isArray(value)
const text = (value) => (typeof value === 'string' ? value : '')

/** 質問ツールの結果 1 行から候補を作る。
 * - 引数: result は readEvents / readCodexEvents の answer イベントの result。scope は解決済みの値。project は無ければ null
 * - 戻り値: candidates と、読めなかった理由の列 unknown。回答の無い質問は候補にしない
 * - sink: `{ add, skip }` を渡すと、配列に貯めず 1 件ずつ渡す（戻り値の列は空になる） */
export function questionCandidates({ toolUseId, result, scope, project, line, mask }, sink) {
  const candidates = []
  const unknown = []
  const { add, skip } = sink ?? { add: (row) => candidates.push(row), skip: (reason) => unknown.push(reason) }
  const done = { candidates, unknown }
  const { questions, values, annotations, sessionId, timestamp } = result
  if (!Array.isArray(questions) || !isObject(values)) {
    skip('answer')
    return done
  }
  if (!isTime(timestamp)) {
    skip('timestamp')
    return done
  }
  questions.forEach((question, index) => {
    if (typeof question?.question !== 'string' || !Array.isArray(question.options)) return skip('question')
    if (!Object.hasOwn(values, question.question)) return
    const answer = values[question.question]
    if (typeof answer !== 'string') return skip('answer')

    const options = question.options.filter((option) => typeof option?.label === 'string')
    const labels = question[SELECTED] ?? matchLabels(answer, options.map((option) => option.label), question.multiSelect === true)
    const chosen = options.filter((option) => labels?.includes(option.label))
    const header = text(question.header)
    const rawNote = isObject(annotations) && Object.hasOwn(annotations, question.question)
      ? annotations[question.question]?.notes
      : null
    const note = text(rawNote)
    // 文字列でないメモも、条件が無いとは言えないので「あり」にする。
    const hasNote = typeof rawNote === 'string' ? cleanText(rawNote) !== '' : (rawNote ?? null) !== null
    const judged = cleanText(
      [header, question.question, answer, ...chosen.map((option) => text(option.description)), note].join(' '),
    )

    // 未選択の選択肢は、対象を指す表現を探すときだけ見る。「今回だけ」を選ばなかった回答を期限付きにしないため。
    const shownText = [header, question.question, answer, note,
      ...options.flatMap((option) => [option.label, text(option.description)])].join(' ')
    const maskedHeader = sanitize(header, mask)
    const joined = labels && sanitize(header === '' ? labels.join(', ') : `${header}: ${labels.join(', ')}`, mask)
    const hidden = maskedHeader.secret || Boolean(joined?.secret)
    const truncated = !hidden && Boolean(joined?.truncated)
    const withheld = hidden ? 'secret' : !labels ? 'freeform' : truncated ? 'too-long' : null
    add(candidate({
      id: digest('q', [toolUseId, index]),
      category: classify(judged),
      header: hidden ? null : maskedHeader.text || null,
      decision: withheld ? null : joined.text || null,
      truncated,
      withheld,
      scope,
      source: 'question-answer',
      decidedAt: timestamp,
      sessionOnly: isSessionOnly(judged) || pointsAtTarget(cleanText(shownText)),
      asked: excerpt(question.question, mask),
      hasNote,
      // Codex は自由記述をメモとして渡すので、label に合わない回答の本文は持たない。
      noted: hasNote && labels ? excerpt(note, mask) : null,
      explained: explain(chosen, mask),
      evidence: { project: project === null ? null : safeName(project, mask), sessionId: safeSessionId(sessionId, mask), file: null, line },
    }))
  })
  return done
}

// 値が 1 行で完結する形だけを読む。ブロックスカラーや継続行は推測しない。
// rest は frontmatter の残りの行。空行とコメント行は飛ばして、次の行で継続の有無を見る。
function scalar(raw, rest, indent) {
  const next = rest.find((line) => !/^\s*(?:#|$)/.test(line))
  // 深い字下げの行は継続行。キーの形でない行も、値の一部でないと決められないので読まない。
  if (next !== undefined && (/^\s*/.exec(next)[0].length > indent.length || !/:(?:\s|$)/.test(next))) return null
  const value = raw.trim()
  if (value.startsWith('"')) {
    try {
      const parsed = JSON.parse(value)
      return typeof parsed === 'string' ? parsed : null
    } catch {
      return null
    }
  }
  if (value.startsWith("'")) {
    const match = /^'((?:[^']|'')*)'$/.exec(value)
    return match ? match[1].replaceAll("''", "'") : null
  }
  if (/^[|>[{&*!]/.test(value)) return null
  // 引用符の無い「 #」は、コメントか本文か決められない。
  return /(^|\s)#/.test(value) ? null : value
}

/** memory の frontmatter から description と metadata.modified を読む。
 * - 戻り値: `{ description, modified }`。読めなければ `{ unknown: 'frontmatter' | 'description' }` */
export function parseMemory(source) {
  const lines = source.replace(/^\uFEFF/, '').split(/\r?\n/)
  const end = lines.indexOf('---', 1)
  if (lines[0] !== '---' || end === -1) return { unknown: 'frontmatter' }
  let description = null
  let modified = null
  let parent = null
  for (let index = 1; index < end; index++) {
    const match = /^(\s*)([A-Za-z_][\w-]*):(.*)$/.exec(lines[index])
    if (!match) continue
    const [, indent, key, raw] = match
    const rest = lines.slice(index + 1, end)
    if (indent === '') parent = key
    if (indent === '' && key === 'description') description = scalar(raw, rest, indent)
    if (indent !== '' && parent === 'metadata' && key === 'modified') modified = scalar(raw, rest, indent)
  }
  if (!description) return { unknown: 'description' }
  return { description, modified: isTime(modified) ? modified : null }
}

/** memory 1 件から候補を作る。
 * - 引数: modifiedAt は metadata.modified が無いときの日時（mtime） */
export function memoryCandidate({ project, name, description, modifiedAt, scope, mask }) {
  const judged = cleanText(description)
  const result = mask(judged)
  // id は上限を掛ける前の文から作る（長さの扱いを変えても id を保つ）。
  const full = result.secret ? '' : result.text
  const kept = fit(full)
  return candidate({
    id: digest('m', [project, name, full]),
    category: classify(judged),
    header: null,
    decision: kept.text || null,
    truncated: kept.truncated,
    withheld: result.secret ? 'secret' : kept.truncated ? 'too-long' : null,
    scope,
    source: 'memory',
    decidedAt: modifiedAt,
    sessionOnly: isSessionOnly(judged),
    evidence: { project: safeName(project, mask), sessionId: null, file: safeName(name, mask), line: null },
  })
}
