// 書き出す文の秘密情報の検出とメールアドレスの置き換え。import に副作用は無い。
// - create-commit Step 2 (a) の形に、サービス別の形式と一般則を足す。プレースホルダは除外しない（伏せすぎる側へ倒す）
// - 検出は網羅的でない。量指定子には上限を付ける（ReDoS 対策）
// 詳細: ../../references/extract-decisions.md

/** 秘密情報と判定するパターン。1 つでも一致すれば文全体を伏せる。 */
const SECRET_PATTERNS = [
  /(?<![A-Za-z0-9])sk-[A-Za-z0-9_-]{20,200}/,
  /gh[pousr]_[A-Za-z0-9]{20,200}/,
  /github_pat_[A-Za-z0-9_]{20,200}/,
  /AKIA[0-9A-Z]{16}/,
  // AWS の一時キー。
  /(?<![A-Za-z0-9])ASIA[0-9A-Z]{16}/,
  /xox[baprs]-[A-Za-z0-9-]{1,200}/,
  /AIza[0-9A-Za-z_-]{35}/,
  /BEGIN (?:RSA |EC |OPENSSH |PGP )?PRIVATE KEY/,
  // JWT は 2 つ目の区切りまでで判定する。
  /eyJ[A-Za-z0-9_=-]{8,4096}\.eyJ[A-Za-z0-9_=-]{8}/,
  /[a-zA-Z][a-zA-Z0-9+.-]{0,30}:\/\/[^\s/@:]{0,2000}:[^\s/@]{1,2000}@/,
  // 接頭辞で分かる形式。短い接頭辞は直前が英数字の語を除く。
  /figd_[A-Za-z0-9_-]{20,200}/,
  /(?<![A-Za-z0-9])(?:npm|hf)_[A-Za-z0-9]{20,200}/,
  /glpat-[A-Za-z0-9_-]{20,200}/,
  /pypi-AgE[A-Za-z0-9_-]{16,200}/,
  /(?<![A-Za-z0-9])(?:sk|rk)_(?:live|test)_[A-Za-z0-9]{16,200}/,
  /whsec_[A-Za-z0-9+/=]{20,200}/,
  /(?:dop_v1|lin_api)_[A-Za-z0-9]{20,200}/,
  /(?<![A-Za-z0-9])SG\.[A-Za-z0-9_-]{16,200}\.[A-Za-z0-9_-]{16,200}/,
  /(?<![A-Za-z0-9])ya29\.[A-Za-z0-9_-]{20,200}/,
  /xapp-\d-[A-Za-z0-9-]{10,200}/,
  /hooks\.slack\.com\/(?:services|workflows|triggers)\/[A-Za-z0-9/_-]{20,200}/i,
  // HTTP の認証ヘッダ。ヘッダ名が無い Bearer は、数字を含む長い値だけ。
  /authorization["'`]?\s{0,20}[:=]\s{0,20}["'`]?(?:bearer|basic|token)\s{1,20}[A-Za-z0-9._~+/=-]{8,200}/i,
  /\bbearer\s{1,20}(?=[A-Za-z._~+/=-]{0,200}[0-9])[A-Za-z0-9._~+/=-]{16,200}/i,
  // 代入形（鍵名 + 区切り + 値）。鍵名は `SECRET_KEY` のような後ろの語を許し、区切りは全角も含める。
  /(?:password|passwd|secret|api[_-]?key|[a-z_]{0,40}token|access[_-]?key|private[_-]?key)(?:[_-][a-z0-9]{1,20}){0,4}["'`]?\s{0,20}[:=：＝]\s{0,20}\S{8}/i,
  // コマンドの引数（`--password 値`）。`--password-stdin` のような後ろに語が続く形は値を持たない。
  /--(?:[a-z0-9]{1,20}-){0,4}(?:password|passwd|secret|token|api-?key|secret-key|access-key|private-key)(?:\s{1,20}|=)["'`]?(?!-)[!-~]{6}/i,
  // 日本語の鍵名と区切り記号（「パスワード：値」）。
  /(?:パスワード|パスフレーズ|トークン|シークレット|秘密鍵|暗証番号|API ?キー|認証キー)\s{0,20}[:=：＝]\s{0,20}["'`「]?[!-~]{6}/i,
  // 日本語の地の文（「パスワードは 値」）。値は、数字か記号を含む ASCII の連続だけ。
  /(?:パスワード|パスフレーズ|トークン|シークレット|秘密鍵|暗証番号|API ?キー|認証キー|password|token|secret)\s{0,20}(?:は|が)\s{0,20}["'`「]?(?=[!-~]{0,200}?[0-9!@#$%^&+=])[!-~]{6}/i,
]

// 一般則: 接頭辞 + 区切り + 大文字・小文字・数字がすべて混ざる英数字 20 文字以上。
// 本体に区切りを含めないので、kebab-case の名前やブランチ名には当たらない。
const GENERIC_PATTERN =
  /(?<![A-Za-z0-9])[A-Za-z][A-Za-z0-9]{0,31}[_.-](?=[A-Za-z0-9]{0,200}?[A-Z])(?=[A-Za-z0-9]{0,200}?[a-z])(?=[A-Za-z0-9]{0,200}?[0-9])[A-Za-z0-9]{20}/

const EMAIL = /[A-Za-z0-9._%+-]{1,256}@[A-Za-z0-9-]{1,63}(?:\.[A-Za-z0-9-]{1,63}){1,8}/g
export const EMAIL_MARK = '[メールアドレス]'

/** 文を検査する。
 * - 引数: generic が false なら一般則だけを外す（形の決まった識別子用。他の検査は外さない）
 * - 戻り値: 秘密情報があれば `{ secret: true, text: null }`。無ければメールアドレスを置き換えた text */
export function mask(value, { generic = true } = {}) {
  const patterns = generic ? [...SECRET_PATTERNS, GENERIC_PATTERN] : SECRET_PATTERNS
  if (patterns.some((pattern) => pattern.test(value))) return { secret: true, text: null }
  return { secret: false, text: value.replace(EMAIL, EMAIL_MARK) }
}

// 偽の値は連結で組み立てる（リテラルだとコミット時の検査に掛かる）。
const FILL = 'a1B2'.repeat(10)
export const FAKE_SECRETS = Object.freeze([
  ['s', 'k-', FILL],
  ...['p', 'o', 'u', 's', 'r'].map((kind) => ['gh', `${kind}_`, FILL]),
  ['github', '_pat_', FILL],
  ['AK', 'IA', 'ABCD'.repeat(4)],
  ...['b', 'a', 'p', 'r', 's'].map((kind) => ['xo', `x${kind}-`, '0000-fake']),
  ['AI', 'za', FILL.slice(0, 35)],
  ...['', 'RSA ', 'EC ', 'OPENSSH ', 'PGP '].map((kind) => ['BEGIN ', kind, 'PRIVATE', ' KEY']),
  ['ey', 'J', FILL, '.ey', 'J', FILL, '.', FILL],
  ['postgres:', '//user', ':', 'pw@host/db'],
  ...[
    'password', 'passwd', 'secret', 'client_secret', 'api_key', 'apikey', 'GITHUB_TOKEN',
    'aws_secret_access_key', 'private_key', 'privatekey',
  ].map((name) => [name, '=', FILL]),
  ['"token', '": "', FILL],
  ['x-api', '-key: ', FILL],
  ['SECRET', '_KEY=', FILL],
  ['--pass', 'word ', FILL],
  ['--tok', 'en ', FILL],
  ['パスワード', 'は ', FILL],
  ['pass', 'word：', FILL],
  ['パスワード', '：', FILL],
  ['redis:', '//:', 'pw@localhost:6379'],
  // 形式ごとの偽値は本体を小文字と数字にする（一般則に当たると、形式の欠けを検出できない）。
  ...[
    ['fig', 'd_'], ['np', 'm_'], ['h', 'f_'], ['glp', 'at-'], ['sk_', 'live_'], ['sk_', 'test_'],
    ['rk_', 'live_'], ['wh', 'sec_'], ['dop_', 'v1_'], ['lin_', 'api_'], ['ya', '29.'], ['xa', 'pp-1-'],
    ['hooks.', 'slack.com/services/'], ['Authorization: ', 'Bearer '], ['Authorization: ', 'Basic '], ['Bear', 'er '],
  ].map((prefix) => [...prefix, FILL.toLowerCase()]),
  // 本体を区切って一般則から外す。
  ['py', 'pi-', 'AgE', 'a1b2_'.repeat(4)],
  ['S', 'G.', FILL.toLowerCase(), '.', FILL.toLowerCase()],
  ['AS', 'IA', 'ABCD'.repeat(4)],
  // 一般則の偽値（未知の接頭辞）。
  ...['zzq_', 'svc-', 'acme.'].map((prefix) => [prefix, FILL]),
].map((parts) => parts.join('')))

const FAKE_EMAIL = ['someone', '@', 'example.invalid'].join('')
const PLAIN = [
  'CI が全て成功したら squash でマージする',
  // sk- の直前が英数字の語は伏せない。
  ['task', '-run-the-whole-suite-before-merging を実行する'].join(''),
  'トークンの更新手順を確認する',
  'パスワードは定期的に変える',
  'owner/repo の main へ直接 push しない',
  'decide-before-ask-criteria を見直す',
  'feature/ABC-1234-Update-OAuth2-token-refresh を削除する',
  '1218c086a1b2c3d4e5f60718293a4b5c6d7e8f90 を revert する',
  'https://github.com/example-org/sample-app/issues/1366 を起票する',
  'skills/decide-before-ask/scripts/lib/mask.mjs を直す',
]

/** mask が偽の値を伏せ、普通の文を変えないことを確かめる。1 つでも外れたら例外。 */
export function assertMaskWorks(candidate) {
  const hidden = FAKE_SECRETS.every((sample) => {
    const result = candidate(`例 ${sample} 以上`)
    return result?.secret === true && result.text === null
  })
  const replaced = candidate(`連絡先 ${FAKE_EMAIL} へ`)
  const kept = PLAIN.every((text) => {
    const result = candidate(text)
    return result?.secret === false && result.text === text
  })
  if (!hidden || !kept || replaced?.secret !== false || replaced.text !== `連絡先 ${EMAIL_MARK} へ`) {
    throw new Error('マスクの自己テストに失敗した')
  }
}
