#!/usr/bin/env python3
"""aws-* スキルの構造検査（Phase 0-8 の試作。_/tools/gcp/check_gcp_skills.py を AWS の計画 aws-skills.md「仕様」に合わせた版）。
使い方: python3 -I check_skills.py <skills_root> <glob 例: aws-*> [--expect-prefix 'AWS (Amazon Web Services) の']
検査:
- SKILL.md の frontmatter が name / description / user-invocable の 3 キーのみ、name が ^[a-z0-9]+(-[a-z0-9]+)*$ で
  ディレクトリ名と一致
- description: 空でない / 400 字以内（改行・連続空白を 1 空白に畳む）/ 先頭が --expect-prefix / 禁止 lead word で始まらない
  （prefix の直後の語も lead word とみなす。計画の禁止語一覧）
- references / samples / scripts の個別ページ（README.md 以外）: frontmatter の source: / fenced code ≥ 1
- H2 が Signature / Usage, Options / Props, Notes, Related の順の部分列だけ（skill-update-pitfalls.md の書式）
- スキルルートの外へ出る相対リンク（スキル間リンク禁止）
先頭 160 字の意味（主用途・最重要 API）は機械判定できないため、description-optimizer の出力を人が確認する。
2026-12-01 追加（ユーザー決定 6・7）:
- 各 aws-* スキルに LICENSE.md がある
- references の個別ページの ## Notes に `- Source: https://` の行がある
- 公開するファイルに servicereference.us-east-1.amazonaws.com（SAR JSON）が出てこない
- iam-actions ページの fence の免除: --iam-no-example <file> に載る prefix のページ（<prefix>.md / <prefix>-N.md）だけ。
  さらに（2026-12-01 コーディネーター指示）fence の無い iam-actions ページは ## Notes に "- No policy example: " で始まる行
  （理由）が要る。fence も理由の行も無いページは NG。--self-test-request-lines を付けると、この判定も合成ページ 3 通り
  （fence も理由も無い → NG、理由だけ → OK、fence あり → OK）で確かめる
- fence の種類: --fence-audit "<models dir>" "<twins dir>" を渡すと fence_audit.py を各スキルに走らせ、C（許可外）が
  1 件でもあれば NG（生成物の fence は A: 公式の verbatim、B: 要求行の例外 だけ）
- 要求行の例外の検証（コーディネーター指示 2026-12-01、ルール PR で約束したもの）: --models <api-models-aws dir> を渡すと、
  「Generated example (not in the official docs)」の fence を全件、pin したモデルから要求行を作り直して照合する。
  作り直しは gen_ops.py を import せずこのファイルの rl_derive() で行う（生成器の誤りを生成器で検証しないため）。
  規則: smithy.api#http があれば "<method> <uri> HTTP/1.1"。無ければサービスの aws.protocols#*（awsQueryCompatible を除く）が
  awsJson1_0 / awsJson1_1 なら "POST / HTTP/1.1" と "X-Amz-Target: <service shape 名>.<operation>"、awsQuery / ec2Query なら
  "POST / HTTP/1.1"・空行・"Action=<operation>&Version=<service の version>"、aws.protocols# が無く smithy.protocols#rpcv2Cbor
  なら "POST /service/<service shape 名>/operation/<operation> HTTP/1.1"。fence の言語は http、本文はこの行だけで
  1 バイトでも違うか余分な行（値・本文・他のヘッダー）があれば NG。前置きの無い ```http の fence も NG。
  --self-test-request-lines を足すと、最初に照合できたページの fence を改変した 3 通り（ヘッダー追加・method 変更・
  本文追加）がすべて NG になることを確かめ、結果を出力する（どれかが通れば終了コード 1）。
2026-12-02 追加（試行 PR #1486 / #1488 の指摘と Phase 0 で未実装だったライセンス検査）:
- 日本語: SKILL.md 以外の公開ファイル（references / samples / scripts の全 .md と LICENSE.md）に仮名・漢字があれば NG。スキル直下の補助ファイル
  （coverage.md・layout.md・task-map.md・freshness.md）は対象外
  （参照本文と README の説明は英語。#1488 の iam-actions/README.md「Amazon DynamoDB の IAM actions」）
- 件数の一致（#1486 の「リソース型 18 件」と表の 17 行）: iam-actions/README.md の説明の
  "(N actions, N resource types, N condition keys)" と、その prefix のページ（分割ページの合計）の表の行数。SKILL.md
  （frontmatter の description を含む）の「IAM アクション N 件」「リソース型 N 件」「condition key N 件」「N operation」
  「operation 一覧（N）」と、行に書かれた prefix / モデル（スキル内に 1 つしか無ければそれ）の表の行数。どの prefix /
  モデルか決まらない記述は照合せず件数だけ出す
- ライセンスと帰属表示（aws-skills-phase0.md 0-6 のユーザー決定、LICENSE.draft.md）: LICENSE.md が
  "# License and attribution (<skill>)" で始まり、1〜5 章の見出しと "AWS does not endorse this skill." を含む。
  --license-draft <LICENSE.draft.md> を渡すと、{{SKILL}} を置き換えた草案とバイト単位で一致することも見る。SKILL.md に
  「## 出典・ライセンス・改変」節があり、その中に [LICENSE.md](LICENSE.md)・docs.aws.amazon.com・CC BY-SA 4.0・MIT-0・
  Apache-2.0・「改変内容」・"AWS does not endorse this skill" がある（試行 PR 1〜4 の SKILL.md の節の形）
- 型の定義（2026-12-02、試行 PR #1510 の Codex P2: エラー構造体からしか参照されない ValidationExceptionField や
  AccessDeniedReason 等の定義が無かった）: references/api/<model>/ の operations-*.md / shapes-*.md の表の Type 列に出る
  プリミティブ以外の型名は、同じモデルのページに "### <名前>" の定義があること（無ければ NG）。リンクされた型名は、
  リンク先ページにその見出しのアンカーがあること（無ければ NG）。定義があるのにリンクしていない型名は件数だけ出す。
  --self-test-type-defs で、定義の無い型名と壊れたアンカーを入れた合成ページが NG になることを確かめる"""
import sys, re, glob, os, subprocess

root, pat = sys.argv[1], sys.argv[2]
prefix = sys.argv[sys.argv.index('--expect-prefix') + 1] if '--expect-prefix' in sys.argv else None
NOEX = set()
if '--iam-no-example' in sys.argv:
    for l in open(sys.argv[sys.argv.index('--iam-no-example') + 1], encoding='utf-8'):
        if l.strip() and not l.startswith('#'):
            NOEX.add(l.split('\t')[0].strip())
MODELS = sys.argv[sys.argv.index('--models') + 1] if '--models' in sys.argv else None
SELFTEST = '--self-test-request-lines' in sys.argv
MODEL_PIN = '5f67801665323ce243c208079783ed895324e99a'
RL_PRE = re.compile(r'^Generated example \(not in the official docs\): the request line of `([^`]+)`, built from .+; '
                    r'no values or body\.$')
_MCACHE = {}


def iam_nofence_problem(name, rel, body):
    """aws-* の iam-actions ページで fence が無いときの問題の説明。問題が無ければ None。iam-actions 以外のページは対象外
    （None）。理由の行は gen_iam.py の noex_note() が書く "- No policy example: ..."。"""
    iamp = re.match(r'references/iam-actions/(.+?)(-\d+)?\.md$', rel.replace(os.sep, '/'))
    if not iamp or not name.startswith('aws-') or '```' in body or '~~~' in body:
        return None
    if NOEX and not (iamp.group(1) in NOEX or (iamp.group(2) and iamp.group(1) + iamp.group(2) in NOEX)):
        return 'fenced code block なし（--iam-no-example に無い prefix）'
    notes = re.search(r'^## Notes\n(.*?)(?=^## |\Z)', body, re.S | re.M)
    if not notes or not re.search(r'^- No policy example: \S', notes.group(1), re.M):
        return 'fenced code block なし、かつ ## Notes に "- No policy example:" の理由の行なし'
    return None


def rl_derive(model_file, op):
    """pin したモデル（JSON AST）から要求行を作り直す（gen_ops.request_line とは独立に書いたもの）。None は作れない。"""
    import json
    if model_file not in _MCACHE:
        _MCACHE[model_file] = json.load(open(model_file, encoding='utf-8'))
    sh = _MCACHE[model_file]['shapes']
    svcs = [k for k, v in sh.items() if v['type'] == 'service']
    ops = [k for k, v in sh.items() if v['type'] == 'operation' and k.split('#')[1] == op]
    if len(svcs) != 1 or len(ops) != 1:
        return None
    svc, sname = sh[svcs[0]], svcs[0].split('#')[1]
    st = svc.get('traits', {})
    ot = sh[ops[0]].get('traits', {})
    if 'smithy.api#http' in ot:
        return [f"{ot['smithy.api#http']['method']} {ot['smithy.api#http']['uri']} HTTP/1.1"]
    pr = [k.split('#')[1] for k in st if k.startswith('aws.protocols#') and k != 'aws.protocols#awsQueryCompatible']
    if pr and pr[0] in ('awsJson1_0', 'awsJson1_1'):
        return ['POST / HTTP/1.1', f'X-Amz-Target: {sname}.{op}']
    if pr and pr[0] in ('awsQuery', 'ec2Query'):
        return ['POST / HTTP/1.1', '', f"Action={op}&Version={svc.get('version', '')}"]
    if not pr and 'smithy.protocols#rpcv2Cbor' in st:
        return [f'POST /service/{sname}/operation/{op} HTTP/1.1']
    return None


def rl_check(text):
    """ページ本文の要求行の fence を全件照合する。(照合数, [不一致の説明])。"""
    probs, n = [], 0
    src = re.search(r'^source: https://github\.com/aws/api-models-aws/blob/([0-9a-f]+)/(models/\S+\.json)$', text, re.M)
    L = text.split('\n')
    for i, l in enumerate(L):
        if l.startswith('```http') and not (i >= 2 and RL_PRE.match(L[i - 2]) and L[i - 1] == ''):
            probs.append(f'line {i + 1}: ```http fence without the request-line preface')
        m = RL_PRE.match(l)
        if not m:
            continue
        n += 1
        if not src or src.group(1) != MODEL_PIN:
            probs.append(f'line {i + 1}: source is not the pinned api-models-aws model'); continue
        if i + 2 >= len(L) or L[i + 1] != '' or L[i + 2] != '```http':
            probs.append(f'line {i + 1}: preface not followed by a blank line and ```http'); continue
        j = i + 3
        while j < len(L) and L[j] != '```':
            j += 1
        want = rl_derive(os.path.join(MODELS, src.group(2)), m.group(1))
        if want is None:
            probs.append(f'line {i + 1}: cannot re-derive `{m.group(1)}` from the model')
        elif L[i + 3:j] != want:
            probs.append(f'line {i + 1}: `{m.group(1)}` fence differs from the model ({len(L[i + 3:j])} vs {len(want)} lines)')
    return n, probs


LIC_DRAFT = open(sys.argv[sys.argv.index('--license-draft') + 1], encoding='utf-8').read() \
    if '--license-draft' in sys.argv else None
JA = re.compile(r'[\u3040-\u30ff\u3400-\u9fff\uff01-\uff60]')
# SKILL.md が 30KB を超えるとき探索ガイドの節を移すスキル直下の補助ファイル（skill-anatomy.md「補助ファイル」）。日本語の検査から外す。references/ 配下の同名ファイルは外さない
COMPANION_MD = ('coverage.md', 'layout.md', 'task-map.md', 'freshness.md')
LIC_HEADS = ['## 1. AWS documentation text: CC BY-SA 4.0', '## 2. Code from the AWS documentation: MIT-0',
             '## 3. Content generated from aws/api-models-aws: Apache-2.0',
             '## 4. boto3 method names from boto/botocore 1.44.15: Apache-2.0',
             '## 5. Service Authorization Reference JSON: not used']
ATTR_NEED = ['[LICENSE.md](LICENSE.md)', 'docs.aws.amazon.com', 'CC BY-SA 4.0', 'MIT-0', 'Apache-2.0', '改変内容',
             'AWS does not endorse this skill']


def license_problems(d, name):
    """LICENSE.md と SKILL.md の帰属表示の問題の一覧（aws-* のみ。問題が無ければ空）。"""
    out = []
    lp = os.path.join(d, 'LICENSE.md')
    if not os.path.exists(lp):
        return ['LICENSE.md なし']
    t = open(lp, encoding='utf-8').read()
    if not t.startswith(f'# License and attribution ({name})\n'):
        out.append('LICENSE.md の 1 行目が "# License and attribution (<skill>)" でない')
    for h in LIC_HEADS:
        if not re.search('^' + re.escape(h) + '$', t, re.M):
            out.append(f'LICENSE.md に見出し {h!r} なし')
    if 'AWS does not endorse this skill.' not in t:
        out.append('LICENSE.md に "AWS does not endorse this skill." なし')
    if LIC_DRAFT is not None and t != LIC_DRAFT.replace('{{SKILL}}', name):
        out.append('LICENSE.md が LICENSE.draft.md（{{SKILL}} を置換）と一致しない')
    sp = os.path.join(d, 'SKILL.md')
    if os.path.exists(sp):
        st = open(sp, encoding='utf-8').read()
        sec = re.search(r'^## 出典・ライセンス・改変\n(.*?)(?=^## |\Z)', st, re.S | re.M)
        if not sec:
            out.append('SKILL.md に「## 出典・ライセンス・改変」節なし')
        else:
            for w in ATTR_NEED:
                if w not in sec.group(1):
                    out.append(f'SKILL.md の「## 出典・ライセンス・改変」節に {w!r} なし')
    return out


def table_counts(d):
    """スキル内の表の行数。iam: prefix -> {actions, resource types, condition keys}（分割ページの合計）、
    ops: モデル id -> operation の行数（api/<id>/README.md で operations-N.md を指す行）。"""
    iam, ops = {}, {}
    for f in sorted(glob.glob(os.path.join(d, 'references', 'iam-actions', '*.md'))):
        m = re.match(r'(.+?)(-\d+)?\.md$', os.path.basename(f))
        if os.path.basename(f) == 'README.md' or not m:
            continue
        t = open(f, encoding='utf-8').read()
        c = iam.setdefault(m.group(1), {'actions': 0, 'resource types': 0, 'condition keys': 0})
        for sec, key in (('Actions', 'actions'), ('Resource types', 'resource types'), ('Condition keys', 'condition keys')):
            for b in re.findall(r'^### ' + sec + r'(?: \(continued\))?\n(.*?)(?=^#{2,3} |\Z)', t, re.S | re.M):
                c[key] += len(re.findall(r'^\| `', b, re.M))
    # 分割ページの名前（<prefix>-N）と、名前が -数字 で終わる prefix を区別するため、README の Path 列で引き直す
    rd = os.path.join(d, 'references', 'iam-actions', 'README.md')
    if os.path.exists(rd):
        fix = {}
        for row in open(rd, encoding='utf-8').read().splitlines():
            m = re.match(r'^\| `([^`]+)`.*\[([^\]]+\.md)\]', row)
            if m:
                fix.setdefault(m.group(1), []).append(m.group(2))
        if fix:
            iam2 = {}
            for p_, fns in fix.items():
                c = iam2.setdefault(p_, {'actions': 0, 'resource types': 0, 'condition keys': 0})
                for fn in fns:
                    fp = os.path.join(d, 'references', 'iam-actions', fn)
                    if not os.path.exists(fp):
                        continue
                    t = open(fp, encoding='utf-8').read()
                    for sec, key in (('Actions', 'actions'), ('Resource types', 'resource types'),
                                     ('Condition keys', 'condition keys')):
                        for b in re.findall(r'^### ' + sec + r'(?: \(continued\))?\n(.*?)(?=^#{2,3} |\Z)', t, re.S | re.M):
                            c[key] += len(re.findall(r'^\| `', b, re.M))
            iam = iam2
    for f in glob.glob(os.path.join(d, 'references', 'api', '*', 'README.md')):
        mid = os.path.basename(os.path.dirname(f))
        ops[mid] = len(re.findall(r'^\| `[^`]+` \|.*\]\(operations-\d+\.md', open(f, encoding='utf-8').read(), re.M))
    return iam, ops


CLAIMS = [(re.compile(r'IAM アクション\s*(\d+)\s*件|(\d+) actions'), 'iam', 'actions'),
          (re.compile(r'リソース型\s*(\d+)\s*件|(\d+) resource types'), 'iam', 'resource types'),
          (re.compile(r'condition key\s*(\d+)\s*件|(\d+) condition keys'), 'iam', 'condition keys'),
          (re.compile(r'(\d+)\s*operation(?!s? 表)|operation 一覧（(\d+)）'), 'ops', None)]


def count_problems(d, name):
    """README の説明と SKILL.md・補助ファイルの件数を表の行数と照合する。(問題, 照合した数, 照合できなかった数)。"""
    out, n_ok, n_skip = [], 0, 0
    iam, ops = table_counts(d)
    rd = os.path.join(d, 'references', 'iam-actions', 'README.md')
    if os.path.exists(rd):
        for row in open(rd, encoding='utf-8').read().splitlines():
            m = re.match(r'^\| `([^`]+)`.*\((\d+) actions, (\d+) resource types, (\d+) condition keys\)', row)
            if m and m.group(1) in iam:
                got = iam[m.group(1)]
                for k, v in zip(('actions', 'resource types', 'condition keys'), m.group(2, 3, 4)):
                    n_ok += 1
                    if int(v) != got[k]:
                        out.append(f'iam-actions/README.md の `{m.group(1)}` の {k} {v} が表の {got[k]} 行と不一致')
    sp = os.path.join(d, 'SKILL.md')
    if not os.path.exists(sp):
        return out, n_ok, n_skip
    # SKILL.md から分けた補助ファイル（COMPANION_MD）の件数も同じ基準で照合する。分けた節の件数が検査から漏れないようにする
    claim_files = [sp] + [os.path.join(d, c) for c in COMPANION_MD if os.path.exists(os.path.join(d, c))]
    claim_lines = [(os.path.basename(f), i, line) for f in claim_files
                   for i, line in enumerate(open(f, encoding='utf-8').read().splitlines(), 1)]
    for fname, i, line in claim_lines:
        for rx, kind, key in CLAIMS:
            for m in rx.finditer(line):
                v = int(next(g for g in m.groups() if g))
                pool = iam if kind == 'iam' else ops
                named = [x for x in pool if re.search(r'`' + re.escape(x) + (r':' if kind == 'iam' else r'') + r'[^`]*`', line)]
                cand = named if named else (list(pool) if len(pool) == 1 else [])
                if len(cand) != 1:
                    n_skip += 1
                    continue
                got = pool[cand[0]] if kind == 'ops' else pool[cand[0]][key]
                n_ok += 1
                if v != got:
                    out.append(f'{fname}:{i} の {key or "operation"} {v} が `{cand[0]}` の表の {got} 行と不一致')
    return out, n_ok, n_skip


FA = None
if '--fence-audit' in sys.argv:
    i = sys.argv.index('--fence-audit')
    FA = (sys.argv[i + 1], sys.argv[i + 2])
# 計画 aws-skills.md「仕様」の description 規則の禁止 lead word
BANNED_LEAD = ['Lambda', 'Functions', 'Storage', 'Bucket', 'Queue', 'Cache', 'Workers', 'Secrets', 'Auth', 'Agent',
               'Gateway', 'Edge', 'Pipeline', 'Container', 'Hooks', 'Guardrails', 'Knowledge Base', 'skills', 'MCP']
H2_ORDER = ['Signature / Usage', 'Options / Props', 'Notes', 'Related']
NAME = re.compile(r'^[a-z0-9]+(-[a-z0-9]+)*$')
err = 0


def bad(m):
    global err
    err += 1
    print('NG', m)


def fm(text):
    m = re.match(r'---\n(.*?)\n---\n', text, re.S)
    return (m.group(1), text[m.end():]) if m else (None, text)



PRIM = {'string', 'integer', 'long', 'boolean', 'timestamp', 'blob', 'double', 'float', 'document', 'unit', 'short',
        'byte', 'biginteger', 'bigdecimal', 'primitiveboolean', 'primitiveinteger', 'primitivelong', 'list', 'map', 'set'}


def _cells(row):
    return [c.strip() for c in re.split(r'(?<!\\)\|', row.strip().strip('|'))]


def _slug(h):
    return re.sub(r'[^a-z0-9_ -]', '', h.lower()).replace(' ', '-')


def type_def_problems(pages):
    """pages: {ファイル名: 本文}（同じモデルの operations-*.md / shapes-*.md）。(問題の一覧, 照合した型名の数, 未リンクの定義済み数)"""
    heads = {}
    for fn, body in pages.items():
        heads[fn] = {re.sub(r'`', '', h).strip() for h in re.findall(r'^### (.+)$', body, re.M)}
    defined = set().union(*heads.values()) if heads else set()
    probs, n, unlinked = [], 0, 0
    for fn, body in pages.items():
        body_ = re.sub(r'```.*?```', '', body, flags=re.S)
        lines = body_.split('\n')
        i = 0
        while i < len(lines):
            if lines[i].startswith('| Name | Type |'):
                i += 2
                while i < len(lines) and lines[i].startswith('|'):
                    c = _cells(lines[i])
                    if len(c) > 1:
                        ty = c[1]
                        for txt, tgt in re.findall(r'\[([A-Za-z0-9_]+)\]\(([^)]*)\)', ty):
                            n += 1
                            f_, _, a_ = tgt.partition('#')
                            f_ = f_ or fn
                            if f_ not in heads or a_ not in {_slug(h) for h in heads[f_]}:
                                probs.append(f'{fn}:{i + 1}: type link [{txt}]({tgt}) has no matching heading')
                        rest = re.sub(r'\[[^\]]*\]\([^)]*\)', ' ', ty)
                        for w in re.findall(r'[A-Za-z_][A-Za-z0-9_]*', rest):
                            if w.lower() in PRIM:
                                continue
                            n += 1
                            if w in defined:
                                unlinked += 1
                            else:
                                probs.append(f'{fn}:{i + 1}: type {w} has no definition in this model\'s pages')
                    i += 1
            else:
                i += 1
    return probs, n, unlinked



def options_prose(body):
    """`## Options / Props` の中に表でない本文があれば最初の行番号（本文内）と行を返す（reference-template.md「Options / Props は
    必ず表形式。散文で書かない」。#1769 の Codex P1、2026-12-02）。許すのは表の行・`###` 以下の見出し・空行・
    `Adapted (not in the official docs):` の行・`(no members)` だけ。"""
    m = re.search(r'^## Options / Props\n(.*?)(?=^## |\Z)', body, re.S | re.M)
    if not m:
        return None
    start = body[:m.start(1)].count('\n') + 1
    in_f = False
    for k, ln in enumerate(m.group(1).split('\n')):
        if ln.startswith('```') or ln.startswith('~~~'):
            in_f = not in_f
            return (start + k, ln)
        if in_f or not ln.strip() or ln.startswith('|') or re.match(r'#{3,6} ', ln) \
                or ln.startswith('Adapted (not in the official docs):') or ln.strip() == '(no members)':
            continue
        return (start + k, ln)
    return None


def kind_problem(line):
    """"- Kind:" 行の trait の描画が空のもの（"HTTP )"、"HTTP" の後に数字が無い、"error, ," 等）。2026-12-02、#1510。"""
    if not line.startswith('- Kind:'):
        return None
    if re.search(r'HTTP\s*\)', line) or (re.search(r'\bHTTP\b', line) and not re.search(r'HTTP \d{3}\)', line)):
        return 'Kind line renders an empty or non-numeric HTTP status'
    if re.search(r'\(\s*,|,\s*,|,\s*\)|\(error\s*\)', line):
        return 'Kind line has an empty trait value'
    return None

TD_N = TD_UNLINKED = 0


def type_def_check(d, name):
    global TD_N, TD_UNLINKED
    for md_dir in sorted(glob.glob(os.path.join(d, 'references', 'api', '*'))):
        if not os.path.isdir(md_dir):
            continue
        pg = {os.path.basename(f): open(f, encoding='utf-8').read()
              for f in glob.glob(os.path.join(md_dir, '*.md')) if re.match(r'(operations|shapes)-\d+\.md$', os.path.basename(f))}
        if not pg:
            continue
        pr, n_, u_ = type_def_problems(pg)
        TD_N += n_; TD_UNLINKED += u_
        for x in pr:
            bad(f'{name}/references/api/{os.path.basename(md_dir)}/{x}')

dirs = [d for d in sorted(glob.glob(os.path.join(root, pat))) if os.path.isdir(d)]
pages = 0
lic_checked = cnt_ok = cnt_skip = 0
rl_n = rl_bad = 0
iam_checked = iam_nofence = 0
rl_sample = None
for d in dirs:
    name = os.path.basename(d)
    if name.startswith('aws-'):
        for x in license_problems(d, name):
            bad(f'{name}: {x}')
        lic_checked += 1
        cp_, ok_, sk_ = count_problems(d, name)
        for x in cp_:
            bad(f'{name}: {x}')
        cnt_ok += ok_; cnt_skip += sk_
        for f in glob.glob(os.path.join(d, '**', '*'), recursive=True):
            rel_ = os.path.relpath(f, d).replace(os.sep, '/')
            if os.path.isfile(f) and f.endswith('.md') and rel_ != 'SKILL.md' and rel_ not in COMPANION_MD:
                for k_, l_ in enumerate(open(f, encoding='utf-8', errors='replace'), 1):
                    if JA.search(l_):
                        bad(f'{name}/{rel_}:{k_}: 日本語の文字（参照本文と README は英語）')
                        break
    type_def_check(d, name)
    for f_ in glob.glob(os.path.join(d, 'references', 'api', '*', '*.md')):
        for k_, l_ in enumerate(open(f_, encoding='utf-8'), 1):
            if kind_problem(l_):
                bad(f'{name}/{os.path.relpath(f_, d)}:{k_}: {kind_problem(l_)}')
    for f in glob.glob(os.path.join(d, '**', '*'), recursive=True):
        if os.path.isfile(f) and 'servicereference.us-east-1.amazonaws.com' in open(f, encoding='utf-8', errors='replace').read():
            bad(f'{name}/{os.path.relpath(f, d)}: servicereference.us-east-1.amazonaws.com（SAR JSON）が出てくる')
    if FA:
        r = subprocess.run([sys.executable, '-I', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fence_audit.py'), d,
                            '--models', FA[0], '--twins', FA[1]], capture_output=True, text=True)
        cl = re.search(r'^class C: (\d+)', r.stdout, re.M)
        if r.returncode != 0 or not cl or cl.group(1) != '0':
            bad(f'{name}: fence_audit の C（許可外の fence）{cl.group(1) if cl else "?"} 件 / exit {r.returncode}')
    sk = os.path.join(d, 'SKILL.md')
    if not os.path.exists(sk):
        bad(f'{name}: SKILL.md なし')
        continue
    f, _ = fm(open(sk, encoding='utf-8').read())
    if f is None:
        bad(f'{name}: frontmatter なし')
        continue
    keys = re.findall(r'^([A-Za-z-]+):', f, re.M)
    if sorted(set(keys)) != ['description', 'name', 'user-invocable']:
        bad(f'{name}: frontmatter キー {sorted(set(keys))}')
    nm = re.search(r'^name:\s*(\S+)', f, re.M)
    if not nm or not NAME.match(nm.group(1)) or nm.group(1) != name:
        bad(f'{name}: name が規則違反かディレクトリ名と不一致 ({nm.group(1) if nm else None})')
    m = re.search(r'^description:\s*>?-?\s*\n?(.*?)(?=^\S|\Z)', f, re.S | re.M)
    desc = re.sub(r'\s+', ' ', m.group(1)).strip() if m else ''
    if not desc:
        bad(f'{name}: description 空')
    if len(desc) > 400:
        bad(f'{name}: description {len(desc)} 字 > 400')
    rest = desc
    if prefix:
        if not desc.startswith(prefix):
            bad(f'{name}: description の先頭が {prefix!r} でない')
        else:
            rest = desc[len(prefix):]
    for w in BANNED_LEAD:
        if re.match(r'\s*' + re.escape(w) + r'\b', desc) or (prefix and re.match(r'\s*' + re.escape(w) + r'\b', rest)):
            bad(f'{name}: 禁止 lead word {w}')
    for p in glob.glob(os.path.join(d, '**', '*.md'), recursive=True):
        rel = os.path.relpath(p, d)
        t = open(p, encoding='utf-8').read()
        if os.path.basename(p) not in ('README.md', 'SKILL.md') and rel.split(os.sep)[0] in ('references', 'samples', 'scripts'):
            pages += 1
            ff, body = fm(t)
            if ff is None or not re.search(r'^source:\s*https://', ff, re.M):
                bad(f'{name}/{rel}: source: なし')
            iamp = re.match(r'references/iam-actions/(.+?)(-\d+)?\.md$', rel.replace(os.sep, '/'))
            if iamp and name.startswith('aws-'):
                pr = iam_nofence_problem(name, rel, body)
                if pr:
                    bad(f'{name}/{rel}: {pr}')
                iam_checked += 1
                iam_nofence += '```' not in body and '~~~' not in body and not pr
            elif '```' not in body and '~~~' not in body:
                bad(f'{name}/{rel}: fenced code block なし')
            if rel.split(os.sep)[0] == 'references':
                notes = re.search(r'^## Notes\n(.*?)(?=^## |\Z)', re.sub(r'```.*?```', '', body, flags=re.S), re.S | re.M)
                if not notes or not re.search(r'^- Source: https://', notes.group(1), re.M):
                    bad(f'{name}/{rel}: ## Notes に Source 行なし')
            if MODELS and rel.replace(os.sep, '/').startswith('references/'):
                n_, pr_ = rl_check(t)
                rl_n += n_
                for x in pr_:
                    rl_bad += 1
                    bad(f'{name}/{rel}: request line: {x}')
                if n_ and not pr_ and rl_sample is None:
                    rl_sample = t
            # API ページの Options / Props は ### 型ごとの箇条書き（Kind 行など）+ 表の形なので、散文の検査は
            # 表だけを置く CLI の wait ページ（references/cli-waiters/）に限る
            op_ = options_prose(body) if '/cli-waiters/' in '/' + rel else None
            if op_:
                bad(f'{name}/{rel}: ## Options / Props に表でない行（本文 {op_[0]} 行目）: {op_[1][:80]}')
            h2 = [h.strip() for h in re.findall(r'^## (.+)$', re.sub(r'```.*?```', '', body, flags=re.S), re.M)]
            it = iter(H2_ORDER)
            if any(h not in H2_ORDER for h in h2) or not all(h in it for h in h2):
                bad(f'{name}/{rel}: H2 がテンプレート外か順序違い {h2}')
        # fence とインラインコードの中は除く（機械生成ページの制約欄の正規表現 `[a-z](-*[a-z0-9])` 等をリンクと誤認した。
        # 2026-12-01、試行 PR の準備で 1,919 件の誤検出を確認して追加）
        # 2026-12-17（gen84）: インラインコードは CommonMark どおり同じ長さのバッククォートの並びで閉じる（gen71 の
        # `` ... `` のコードスパン。中に ` を含む正規表現 [a-z0-9](/[^...`...]) をリンクと誤認した: bedrock-data-automation-runtime）
        for link in re.findall(r'\]\(([^)#\s]+)', re.sub(r'(?<!`)(`+)(?!`)[^\n]*?(?<!`)\1(?!`)', '', re.sub(r'```.*?```', '', t, flags=re.S))):
            if link.startswith(('http://', 'https://', 'mailto:')):
                continue
            tgt = os.path.normpath(os.path.join(os.path.dirname(p), link))
            if not tgt.startswith(d + os.sep) and tgt != d:
                bad(f'{name}/{rel}: ルート外リンク {link}')
            elif not os.path.exists(tgt):
                bad(f'{name}/{rel}: リンク切れ {link}')
print('iam-actions pages checked:', iam_checked, 'without fence (with a "No policy example:" line):', iam_nofence)
if SELFTEST:
    # 合成した iam-actions ページで「fence も理由の行も無い → NG」を確かめる（prefix は NOEX にあるものを使う）
    _p = sorted(NOEX)[0] if NOEX else 'example'
    _base = ['---', 'source: https://docs.aws.amazon.com/service-authorization/latest/reference/', '---', '',
             f'# t (`{_p}`)', '', '## Signature / Usage', '', 'x', '', '## Notes', '', '- Source: https://example.com/']
    _cases = [('neither fence nor reason', _base + [''], True),
              ('reason line only', _base + ['- No policy example: none found.', ''], False),
              ('fence only', _base[:9] + ['```json', '{}', '```', ''] + _base[9:] + [''], False)]
    for k, L_, want_bad in _cases:
        got = iam_nofence_problem('aws-selftest', f'references/iam-actions/{_p}.md', '\n'.join(L_))
        ok = bool(got) == want_bad
        print(f'self-test iam no-fence ({k}):', 'NG' if got else 'OK', '-> as expected' if ok else '-> UNEXPECTED')
        if not ok:
            bad(f'self-test: iam no-fence case ({k}) gave {"NG" if got else "OK"}')
if MODELS:
    print('request-line fences checked:', rl_n, 'mismatches:', rl_bad)
if SELFTEST and rl_sample is None and MODELS:
    # 照合対象の木に要求行の fence が無い（試行 PR 1 の sts は公式例があるので要求行を置かない）ときは、pin したモデルの
    # 固定の operation（sts の GetCallerIdentity、awsQuery）から照合済みのページを組み立てて自己テストに使う
    _st = f'https://github.com/aws/api-models-aws/blob/{MODEL_PIN}/models/sts/service/2011-06-15/sts-2011-06-15.json'
    _w = rl_derive(os.path.join(MODELS, 'models/sts/service/2011-06-15/sts-2011-06-15.json'), 'GetCallerIdentity')
    if _w:
        rl_sample = '\n'.join(['---', f'source: {_st}', '---', '',
                                'Generated example (not in the official docs): the request line of `GetCallerIdentity`, '
                                'built from the `awsQuery` protocol; no values or body.', '', '```http'] + _w + ['```', ''])
        print('self-test: synthesized from the pinned sts model:', rl_check(rl_sample))
if SELFTEST:
    if rl_sample is None:
        bad('self-test: no page with a matching request-line fence to tamper')
    else:
        i = rl_sample.index('```http\n') + len('```http\n')
        j = rl_sample.index('\n```', i)
        first = rl_sample[i:j].split('\n')[0]
        cases = {
            'extra header': rl_sample[:j] + '\nHost: example.com' + rl_sample[j:],
            'method changed': rl_sample[:i] + ('GET' + first[first.index(' '):] if not first.startswith('GET') else
                                              'PUT' + first[3:]) + rl_sample[i + len(first):],
            'body added': rl_sample[:j] + '\n\n{"Value": "x"}' + rl_sample[j:],
        }
        for k, v in cases.items():
            n_, pr_ = rl_check(v)
            print(f'self-test {k}: checked {n_} problems {len(pr_)} ->', 'FAILS as expected' if pr_ else 'PASSED (bad)')
            if not pr_:
                bad(f'self-test: tampered fence ({k}) was not detected')
if '--self-test-type-defs' in sys.argv:
    for k_, b_, exp_ in (('prose option', '## Options / Props\n\n### w\n\n`--a` (string)\n\n> text\n\n## Notes\n', True),
                         ('table', '## Options / Props\n\n### w\n\n| Name | Type |\n| --- | --- |\n| `--a` | string |\n\n## Notes\n', False)):
        got_ = bool(options_prose(b_))
        print(f'self-test options table ({k_}):', 'NG' if got_ else 'OK', '-> as expected' if got_ == exp_ else '-> UNEXPECTED')
        if got_ != exp_:
            bad(f'self-test: options table case ({k_}) gave {"NG" if got_ else "OK"}')
    for k_, l_, exp_ in (('empty HTTP', '- Kind: structure (error, client, HTTP )', True),
                         ('no status digits', '- Kind: structure (error, server, HTTP x)', True),
                         ('empty fault', '- Kind: structure (error, , HTTP 400)', True),
                         ('with status', '- Kind: structure (error, client, HTTP 400)', False),
                         ('without trait', '- Kind: structure (error, client)', False)):
        got_ = bool(kind_problem(l_))
        print(f'self-test kind line ({k_}):', 'NG' if got_ else 'OK', '-> as expected' if got_ == exp_ else '-> UNEXPECTED')
        if got_ != exp_:
            bad(f'self-test: kind line case ({k_}) gave {"NG" if got_ else "OK"}')
print('type references checked:', TD_N, '| defined but not linked:', TD_UNLINKED)
if '--self-test-type-defs' in sys.argv:
    _ok = {'shapes-1.md': '### Foo\n\n| Name | Type | Required | Constraints | Description |\n|---|---|---|---|---|\n'
                          '| `a` | [Bar](shapes-1.md#bar) | no |  |  |\n\n### Bar\n\n- Kind: enum\n'}
    _cases = {
        'undefined type': {'shapes-1.md': _ok['shapes-1.md'] + '\n### Baz\n\n| Name | Type | Required | Constraints | Description |\n'
                                                               '|---|---|---|---|---|\n| `b` | list<Missing> | no |  |  |\n'},
        'broken anchor': {'shapes-1.md': _ok['shapes-1.md'].replace('#bar)', '#nope)')},
    }
    p0, _, _ = type_def_problems(_ok)
    print('self-test type-defs (valid page):', 'OK -> as expected' if not p0 else f'NG -> UNEXPECTED {p0}')
    if p0:
        bad('self-test: valid synthesized page flagged by the type-definition check')
    for k, v in _cases.items():
        pr_, _, _ = type_def_problems(v)
        print(f'self-test type-defs ({k}):', 'NG as expected' if pr_ else 'OK -> UNEXPECTED')
        if not pr_:
            bad(f'self-test: type-definition case ({k}) was not detected')
print('license/attribution checked:', lic_checked, '| count claims checked:', cnt_ok, 'not attributable:', cnt_skip)
print('skills checked:', len(dirs), 'pages:', pages, 'findings:', err)
sys.exit(1 if err else 0)
