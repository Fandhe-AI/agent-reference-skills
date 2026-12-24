"""secret_gate.py の自己テスト（試行 PR の準備、2026-12-01）。
使い方: python3 -I secret_gate_selftest.py <作業ディレクトリ（新しい空ディレクトリ）>
検出側の値は実行時に乱数で作り、ファイルにもログにも残さない形で渡す（値は出力しない）。期待:
  1 detect   : aws_access_key_id（1b は JSON の "AccessKeyId" / "SessionToken"） に AKIA+16 桁（全大文字。GCP 版の placeholder 除外に当たる形）と 40 字の秘密鍵形 → exit 1
  2 allowed  : CLI User Guide の文書化された例の値だけ → exit 0
  3 error    : 存在しないファイル / UTF-8 でないファイル / 引数不足 → exit 2
  4 sha      : 40 桁の小文字 16 進（api-models-aws の pin SHA）は secret40 に当たらない → exit 0
  5 diff     : 標準入力の unified diff（追加行だけを見る）で 1 と同じ値 → exit 1、削除行だけなら exit 0
  6 EXAMPLE  : 許可リストに無いが大文字の EXAMPLE を含む値（AKIA + 乱数 9 桁 + EXAMPLE、EXAMPLE を含む 40 字の秘密鍵形、
               EXAMPLE を含む SessionToken）→ exit 0。同じ値は allowlisted_only でも ok（gen_ops の公式例の判定）。
               小文字の example を含むだけの乱数鍵 → exit 1（大文字小文字を区別する）。1 の乱数値は EXAMPLE を含まないことを確かめる
  7 minified : 1 行の JSON で、乱数の長いトークン（"SessionToken"）の後に許可リストの key ID・EXAMPLE を含む値が続く → exit 1、
               allowlisted_only も False（値は閉じ引用符で切る。後ろのフィールドの EXAMPLE で前の値を通さない）
  8 SM ARN   : Secrets Manager ARN の例外（2026-12-14 ユーザー承認、PR #2930）。
               8a rds-data の data-api.access 例の ARN 行（arn:aws:secretsmanager:*:*:secret:rds-db-credentials/*）→ exit 0、
                  allowlisted_only も True（一致 0 件）。具体的なリージョン・12 桁アカウントの形も同じ
               8b 同じ行に乱数の SessionToken / 40 字の秘密鍵形を足す → exit 1、allowlisted_only False
               8c YAML の secret: <乱数> と client_secret=<乱数> → exit 1、allowlisted_only False
               8d 例外の外: secretsmanager 以外のサービスの :secret:、aws 以外のパーティション、ARN の後ろの secret: <乱数>
                  → allowlisted_only False（scan_line の既存の pattern 除外は別、値は乱数で * を含まない）
  9 formats  : AWS 以外の鍵形式（secret_gate.FORMATS の全形式）→ exit 1、allowlisted_only False。同じ行や値の中に EXAMPLE が
               あっても exit 1（例外は適用されない）。形式に似ているだけの文字列 → exit 0"""
import os, sys, random, string, subprocess

work = sys.argv[1]
os.makedirs(work, exist_ok=False)          # 既存ディレクトリは使わない（前回の残りで結果が変わるのを防ぐ）
gate = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'secret_gate.py')
rnd = random.SystemRandom()
akid = 'AKIA' + ''.join(rnd.choice(string.ascii_uppercase + string.digits) for _ in range(16))
sec = ''.join(rnd.choice(string.ascii_letters + string.digits + '/+') for _ in range(38)) + 'a1'
sec = sec[:20] + 'Q' + sec[21:]              # 大文字・小文字・数字を必ず含める
assert 'EXAMPLE' not in akid and 'EXAMPLE' not in sec   # 1 の検出側が EXAMPLE 規則で通ってしまわないこと
akid_ex = 'AKIA' + ''.join(rnd.choice(string.ascii_uppercase + string.digits) for _ in range(9)) + 'EXAMPLE'
sec_ex = sec[:30] + 'EXAMPLEKEY'
akid_lc = 'AKIA' + ''.join(rnd.choice(string.ascii_uppercase + string.digits) for _ in range(16))
sec_lc = sec[:33] + 'example'                 # 小文字の example は EXAMPLE 規則に当たらない


def w(name, text, mode='w'):
    p = os.path.join(work, name)
    with open(p, mode) as f:
        f.write(text)
    return p


def run(args, stdin=None):
    r = subprocess.run([sys.executable, '-I', gate] + args, input=stdin, capture_output=True, text=True)
    return r.returncode, r.stdout.strip().replace('\n', ' | ')


cases = []
p1 = w('detect.md', f'```ini\n[default]\naws_access_key_id = {akid}\naws_secret_access_key = {sec}\n```\n')
cases.append(('1 detect', run(['--files', p1]), 1))
p2 = w('allowed.md', '```ini\n[default]\naws_access_key_id = AKIAIOSFODNN7EXAMPLE\n'
                     'aws_secret_access_key = wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY\n```\n')
cases.append(('2 allowed', run(['--files', p2]), 0))
p5 = w('json.md', '```json\n{\n  "Credentials": {\n    "AccessKeyId": "' + akid + '",\n    "SessionToken": "' + sec + sec + '"\n  }\n}\n```\n')
cases.append(('1b detect JSON keys', run(['--files', p5]), 1))
cases.append(('3a error: missing file', run(['--files', os.path.join(work, 'nope.md')]), 2))
p3 = w('binary.md', b'\xff\xfe\xfa not utf-8\n', 'wb')
cases.append(('3b error: not UTF-8', run(['--files', p3]), 2))
cases.append(('3c error: no path', run(['--files']), 2))
p4 = w('sha.md', '- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sqs\n')
cases.append(('4 sha not a secret', run(['--files', p4]), 0))
diff_add = f'+++ b/x.md\n@@ -0,0 +1,2 @@\n+aws_access_key_id = {akid}\n+ok\n'
cases.append(('5a diff added line', run([], diff_add), 1))
diff_del = f'+++ b/x.md\n@@ -1,1 +1,0 @@\n-aws_access_key_id = {akid}\n'
cases.append(('5b diff removed line only', run([], diff_del), 0))
p6 = w('example.md', '```ini\n[default]\naws_access_key_id = ' + akid_ex + '\naws_secret_access_key = ' + sec_ex +
              '\n```\n\n```json\n{"SessionToken": "AQoEXAMPLE' + sec + '"}\n```\n')
cases.append(('6a EXAMPLE rule: values containing EXAMPLE', run(['--files', p6]), 0))
p7 = w('example_lc.md', '```ini\n[default]\naws_access_key_id = ' + akid_lc + '\naws_secret_access_key = ' + sec_lc + '\n```\n')
cases.append(('6b lowercase example is not EXAMPLE', run(['--files', p7]), 1))
sys.path.insert(0, os.path.dirname(gate))
sys.dont_write_bytecode = True             # tools/ に __pycache__ を作らない
from secret_gate import allowlisted_only  # noqa: E402  自作のゲート（ダウンロード物ではない）
for name, path, want in (('6c allowlisted_only EXAMPLE', p6, True), ('6d allowlisted_only no EXAMPLE', p1, False)):
    got = allowlisted_only(open(path).read().split('\n'))[0]
    cases.append((name, (0 if got else 1, f'allowlisted_only -> {got}'), 0 if want else 1))
tok = ''.join(rnd.choice(string.ascii_lowercase + string.digits) for _ in range(30))   # 鍵の形（akid / secret40）に当たらない乱数トークン
p8 = w('minified.md', '```json\n{"SessionToken":"' + tok + '","AccessKeyId":"AKIAIOSFODNN7EXAMPLE","Note":"EXAMPLE"}\n```\n')
cases.append(('7a minified line: token then EXAMPLE field', run(['--files', p8]), 1))
got8 = allowlisted_only(open(p8).read().split('\n'))[0]
cases.append(('7b allowlisted_only minified', (0 if got8 else 1, f'allowlisted_only -> {got8}'), 1))
# 8 Secrets Manager ARN の例外
arn = 'arn:aws:secretsmanager:*:*:secret:rds-db-credentials/*'
p9 = w('smarn.md', '```json\n{\n  "Version": "2012-10-17",\n  "Statement": [\n    {\n      "Effect": "Allow",\n'
              '      "Action": "secretsmanager:GetSecretValue",\n      "Resource": "' + arn + '"\n    }\n  ]\n}\n```\n'
              '- Resource: arn:aws:secretsmanager:us-east-1:123456789012:secret:prod/db-creds-AbCdEf\n')
cases.append(('8a SM ARN line clean', run(['--files', p9]), 0))
ok9 = allowlisted_only(open(p9).read().split('\n'))
cases.append(('8a allowlisted_only SM ARN', (0 if ok9 == (True, 0) else 1, f'allowlisted_only -> {ok9}'), 0))
p10 = w('smarn_tok.md', '{"Resource": "' + arn + '", "SessionToken": "' + tok + '"}\n')
cases.append(('8b SM ARN + token on same line', run(['--files', p10]), 1))
p10b = w('smarn_s40.md', '"Resource": "' + arn + '" ' + sec + '\n')
cases.append(('8b SM ARN + secret40 on same line', run(['--files', p10b]), 1))
for name, path in (('8b allowlisted_only SM ARN + token', p10), ('8b allowlisted_only SM ARN + secret40', p10b)):
    got = allowlisted_only(open(path).read().split('\n'))[0]
    cases.append((name, (0 if got else 1, f'allowlisted_only -> {got}'), 1))
p11 = w('yaml_secret.md', '```yaml\nsecret: ' + tok + '\n```\n')
p12 = w('client_secret.md', '```ini\nclient_secret=' + tok + '\n```\n')
for name, path in (('8c YAML secret:', p11), ('8c client_secret=', p12)):
    cases.append((name, run(['--files', path]), 1))
    got = allowlisted_only(open(path).read().split('\n'))[0]
    cases.append((name + ' allowlisted_only', (0 if got else 1, f'allowlisted_only -> {got}'), 1))
for name, text in (('8d other service :secret:', 'arn:aws:ssm:*:*:secret:' + tok),
                   ('8d other partition', 'arn:aws-cn:secretsmanager:*:*:secret:' + tok),
                   ('8d secret: after the ARN', arn + ' secret: ' + tok),
                   ('8d ARN glued to a word', 'xarn:aws:secretsmanager:*:*:secret:' + tok)):
    got = allowlisted_only([text])[0]
    cases.append((name + ' allowlisted_only', (0 if got else 1, f'allowlisted_only -> {got}'), 1))
# 9 AWS 以外の鍵形式。見本は実行時に乱数で作る（このファイルに鍵の形の文字列を置かない）。例外は 1 つも適用されない
an = string.ascii_letters + string.digits


def rs(n):
    return ''.join(rnd.choice(an) for _ in range(n))


formats = {'github': 'gh' + 'p_' + rs(36), 'github-pat': 'github' + '_pat_' + rs(60), 'google-api': 'AI' + 'za' + rs(35),
           'google-oauth': 'ya' + '29.' + rs(40), 'google-secret': 'GOC' + 'SPX-' + rs(28), 'slack': 'xo' + 'xb-' + rs(30),
           'pem': '-----BEGIN RSA ' + 'PRIVATE KEY-----', 'jwt': 'ey' + 'J' + rs(20) + '.ey' + 'J' + rs(20) + '.' + rs(20),
           'sk': 'sk' + '-' + rs(40), 'sk-prefixed': 'sk' + '-ab-c01-' + rs(16) + '-' + rs(16) + '_' + rs(8), 'url-cred': 'postgres://user:' + rs(12) + '@db.internal',
           'url-cred-nouser': 'redis://:' + rs(12) + '@db.internal'}
rule_of = {'github-pat': 'github', 'sk-prefixed': 'sk', 'url-cred-nouser': 'url-cred'}   # 見本の名前 -> 規則名（同じなら省く）
assert {rule_of.get(k, k) for k in formats} == set(__import__('secret_gate').FORMATS)   # 全形式に見本がある
for k, v in formats.items():
    rule = rule_of.get(k, k)
    for tag, text in (('', f'text {v} text'), (' + EXAMPLE on the line', f'EXAMPLE {v} EXAMPLE')):
        r = run(['--files', w(f'fmt-{k}.md', text + '\n')])
        cases.append((f'9a format {k}{tag}', r if rule in r[1] else (9, r[1]), 1))
    cases.append((f'9b format {k} in a diff', run([], f'+++ b/x.md\n@@ -0,0 +1 @@\n+{v}\n'), 1))
    got = allowlisted_only([f'text {v} text'])[0]
    cases.append((f'9c allowlisted_only format {k}', (0 if got else 1, f'allowlisted_only -> {got}'), 1))
gh_ex = 'gh' + 'p_' + rs(29) + 'EXAMPLE'
cases.append(('9d EXAMPLE inside the value is not an exemption', run(['--files', w('fmt-ex.md', gh_ex + '\n')]), 1))
clean = ('hyperdisk-balanced-high-availability https://example.com:443/a@b https://user@example.com/ '
         'eyJhbGciOi... sk-learn -----BEGIN CERTIFICATE----- ghp_xxxx\n')
cases.append(('9e near misses are clean', run(['--files', w('fmt-clean.md', clean)]), 0))
fail = 0
for name, (rc, out), want in cases:
    ok = rc == want
    fail += not ok
    # 出力には値が出ない（REVIEW 行は file:line と規則名だけ）ことも確かめる
    leak = any(x in out for x in (akid, sec, akid_ex, sec_ex, akid_lc, sec_lc, tok, gh_ex, *formats.values()))
    fail += leak
    print(f'{"PASS" if ok and not leak else "FAIL"} {name}: exit {rc} (want {want}) leak={leak} :: {out[:220]}')
print('selftest failures', fail)
sys.exit(1 if fail else 0)
