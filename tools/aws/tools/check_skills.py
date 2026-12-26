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
  規則（gen92 でプロトコル優先に変更）: サービスの aws.protocols#*（awsQueryCompatible を除く）が
  awsJson1_0 / awsJson1_1 なら "POST / HTTP/1.1" と "X-Amz-Target: <service shape 名>.<operation>"、awsQuery / ec2Query なら
  "POST / HTTP/1.1"・空行・"Action=<operation>&Version=<service の version>"、aws.protocols# が無く smithy.protocols#rpcv2Cbor
  なら "POST /service/<service shape 名>/operation/<operation> HTTP/1.1"。それ以外（restJson1 / restXml・宣言なし）で
  smithy.api#http があれば "<method> <uri> HTTP/1.1"（awsJson 等では http trait は送信に使われない）。fence の言語は http、本文はこの行だけで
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
  版（botocore 1.45.8 / 1.45.7 / 1.44.15）は references の api / iam-actions / cli-waiters / services のページ（pin の SHA・
  botocore の版・SAR の取得日）で決め、渡したフラグに依らない。これらのページが 1 つも無いスキルは references 全体の
  pin の SHA・botocore の版で決める（取得日は見ない。どれも無ければ 1.44.15）。全文は、その版の草案（--license-draft / --prev-license-draft / --prev2-license-draft）の {{SKILL}} を
  置き換えたものとバイト単位で比べる。その版の草案が渡されていなければ、別の版の草案で代用せず「草案との全文一致は未検査」を
  NG にする（黙って合格にしない）。SKILL.md に
  「## 出典・ライセンス・改変」節があり、その中に [LICENSE.md](LICENSE.md)・docs.aws.amazon.com・CC BY-SA 4.0・MIT-0・
  Apache-2.0・「改変内容」・"AWS does not endorse this skill" がある（試行 PR 1〜4 の SKILL.md の節の形）
- 草案との全文一致の例外は次の 2 つだけ（2026-12-27）。(1) 1.45.7 の版に限り、草案の 3 行（LIC_REWORDS）の "at that commit" を、
  行ごとに決めた言い換えにしてよい。(2) LIC_EXTRA の表にあるスキル（aws-cdk・aws-cli・aws-sdk-python）は、草案と完全一致する本体の
  後ろに、表の見出しの 6 章が必須（6 章が無い・見出しが違う・中身が空・後ろに別の章があれば NG）。6 章の中身は照合しない。
  表に無いスキルの余分な章は NG
- 型の定義（2026-12-02、試行 PR #1510 の Codex P2: エラー構造体からしか参照されない ValidationExceptionField や
  AccessDeniedReason 等の定義が無かった）: references/api/<model>/ の operations-*.md / shapes-*.md の表の Type 列に出る
  プリミティブ以外の型名は、同じモデルのページに "### <名前>" の定義があること（無ければ NG）。リンクされた型名は、
  リンク先ページにその見出しのアンカーがあること（無ければ NG）。定義があるのにリンクしていない型名は件数だけ出す。
  --self-test-type-defs で、定義の無い型名と壊れたアンカーを入れた合成ページが NG になることを確かめる
2026-12-18 追加（gen98、PR #3290 の Codex P2: bcm-data-exports の CreateExport の行に cur:PutReportDefinition が 2 回）:
- IAM action の並びの重複: references/api/<model>/operations-*.md の "- IAM actions:" 行と、references/iam-actions/*.md の
  "| Operation | SDK client | IAM actions |" 表の各行の IAM actions のセルで、同じ `action` が 2 回以上出れば NG。
  対象はこの 2 種類の並びだけ（説明文・Notes・shapes の表のバッククォートは見ない）。行ごとに数え、別の行に同じ action が
  あるのは正常。--self-test-dup-actions で合成ページ（operations の行の重複・表の行の重複・"(differs by API; see Notes)"
  付きの行の重複 → NG、別の行に同じ action・shapes の表の重複 → OK）を確かめる
2026-12-18 追加（gen99、PR #3296 の Codex P1: glacier の全 operation の error NoLongerSupportedException が「the API is no
longer supported for new customers」と述べるのに Notes に出ていない）:
- 新規受付終了の告知（--models が必要）: モデル全体にかかる 2 か所 = (a) service shape 自身の説明文、(b) 全 operation が errors
  に挙げる（または service の errors にある）error shape 自身の説明文、の段落に "no longer [be] available / open / supported
  to|for new customers" / "no longer accepts|accepting new customers" があれば、そのモデルの references/api/<model>/ の
  README.md と operations-*.md / shapes-*.md の ## Notes に "- Availability: the model description of the service|error
  `<名前>`" で始まり、段落の文（リンクはテキストだけにして比べる）と段落の全リンク先を含む行が要る（無ければ NG）。告知の
  無いモデルのページにこの形の行があれば NG。判定は gen_ops.py を import せずこのファイルの avail_expect() で作り直す。
  --self-test-availability で合成ページ（行なし → NG、行あり → OK、引用の改変 → NG、告知の無いモデル・行なし → OK、
  告知の無いモデルに行 → NG、README に行なし → NG）を確かめる
- 非推奨の Notes（gen100、--models が必要。PR #3301 の Codex P1 = organizations の Account.Status / AvailablePolicyTypes）:
  operations-*.md / shapes-*.md の ### 節の operation・data type について、smithy.api#deprecated trait（operation・data type
  自身、入力・出力のトップレベルのメンバー、data type のメンバー）と、trait の無いそれらの説明文の自己言及の段落、gen110 から
  deprecated / deprecation の語を含む段落（data type 自身の説明文も。名前が deprecat を含む節・メンバーは除く。dep_expect() の規則）を ## Notes の "- Deprecated:" 行に名前と verbatim の文で求める。--deprecation-pages <unit list> でそのページだけに
  限る（unit_tree.py check が unit の一覧を渡す。main に既にあるページで後の unit を止めない）。--self-test-deprecation
2026-12-20 追加（gen118、PR #3376 の Codex P0: lex-runtime-v2 の StartConversation の boto3 欄が `start_conversation`）:
- botocore がクライアントのメソッドを消す operation（--botocore-handlers <botocore/handlers.py の写し>、--models が必要）:
  handlers.py の ('creating-client-class.<ハイフン化した serviceId>', <関数>) の登録と、その関数の `del class_attributes['<メソッド>']`
  を gen_ops.py を import せずこのファイルで読む。references/api/<model>/operations-*.md の ### 節のうち、モデルの sdkId（ハイフン化）と
  operation 名の snake_case が一致するものは、"- boto3:" 行が "not listed (botocore 1.45.7 removes the client method" で始まり、
  ## Notes に `<Operation>`・関数名・botocore/handlers.py を含む "- boto3:" 行が要る（無ければ NG）。一致しない節の行が
  "removes the client method" を名乗れば NG。--self-test-botocore-handlers で合成ページを確かめる
2026-12-21 追加（gen123、PR #3397 の Codex P1: iam-actions/lex.md に Lex V1 のサポート終了情報がない）:
- iam-actions ページの Notes の行（--iam-notes <data/iam_notes.tsv>）: tsv の prefix（列 prefix / note / evidence。gen_iam.py の
  読み込みとは別にタブ区切りで読む）の iam-actions ページ（<prefix>.md / <prefix>-N.md の全部）の ## Notes（fence の外）に note の行が
  ちょうど 1 回、verbatim で要る（無い・書き換わっている・重複は NG）。tsv に行の無い prefix のページに "- End of support:" で始まる
  行があれば NG（手書きの注記を生成物の外に残さない）。どのページにも当たらない行は NG（全 skill を検査するとき）。evidence
  （` ||| ` 区切りの `<url> => <文字列>`）は tsv の隣の errata-src/ の保存した写しに verbatim であること。--self-test-iam-notes で合成ページを確かめる"""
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
BH_FILE = sys.argv[sys.argv.index('--botocore-handlers') + 1] if '--botocore-handlers' in sys.argv else None
DP_PAGES = None
if '--deprecation-pages' in sys.argv:
    DP_PAGES = {l.strip() for l in open(sys.argv[sys.argv.index('--deprecation-pages') + 1], encoding='utf-8') if l.strip()}
IAM_NOTES_FILE = sys.argv[sys.argv.index('--iam-notes') + 1] if '--iam-notes' in sys.argv else None
MODEL_PIN = '2db75858fb106a3570a7f936172e785c7b2f12c1'
# 2026-12-23: 内容差分のあるサービスだけを repin するため、直前の pin のページも許す（版の許容。全ページが新 pin に
# なったら、この定数・MODEL_PINS・operations ページの botocore 1.44.15 の boto3 行の許容・--prev-license-draft を消す）
PREV_MODEL_PIN = 'b62fee37db08daa9e8155b8217b59c755bf40ea0'
PREV2_MODEL_PIN = '5f67801665323ce243c208079783ed895324e99a'
MODEL_PINS = (MODEL_PIN, PREV_MODEL_PIN, PREV2_MODEL_PIN)
RL_PRE = re.compile(r'^Generated example \(not in the official docs\): the request line of `([^`]+)`, built from .+; '
                    r'no values or body\.( HTTP version omitted: this operation streams events in both directions, which requires HTTP/2\.)?$')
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


DUP_TOK = re.compile(r'`([^`]+)`')
OPTAB_HEAD = '| Operation | SDK client | IAM actions |'
AV_RX = re.compile(r'\bno longer (?:be )?(?:(?:available|open|supported) (?:to|for)|accept(?:s|ing)) new customers\b')
AV_BLOCK = re.compile(r'</?(?:p|note|important|li|ul|ol|dl|dt|dd|div|br)\b[^>]*>')
AV_LINE = re.compile(r'^- Availability: the model description of the (service|error) `([^`]+)`')
_AVCACHE = {}


def _av_plain(h):
    import html as _html
    return re.sub(r'\s+', ' ', _html.unescape(re.sub(r'<[^>]+>', '', h))).strip()


def avail_expect(model_file):
    """pin したモデルから、モデル全体の新規受付終了の告知を作り直す（gen_ops.availability_lines とは独立）。
    [(kind service|error, 名前, [(段落の文, [リンク先 ...]) ...])]。"""
    if model_file in _AVCACHE:
        return _AVCACHE[model_file]
    import json
    if model_file not in _MCACHE:
        _MCACHE[model_file] = json.load(open(model_file, encoding='utf-8'))
    sh = _MCACHE[model_file]['shapes']
    sid = [k for k, v in sh.items() if v['type'] == 'service'][0]
    ops, seen = set(), set()

    def walk(ref):
        if ref in seen:
            return
        seen.add(ref)
        t = sh[ref]
        for key in ('operations', 'collectionOperations'):
            ops.update(o['target'] for o in t.get(key, []))
        ops.update(t[k]['target'] for k in ('create', 'put', 'read', 'update', 'delete', 'list') if k in t)
        for r in t.get('resources', []):
            walk(r['target'])
    walk(sid)

    def paras(doc):
        return [(_av_plain(seg), re.findall(r'href="([^"]+)"', seg)) for seg in AV_BLOCK.split(doc or '')
                if AV_RX.search(_av_plain(seg))]
    out = []
    ps = paras(sh[sid].get('traits', {}).get('smithy.api#documentation', ''))
    if ps:
        out.append(('service', sid.split('#')[1], ps))
    se = {e['target'] for e in sh[sid].get('errors', [])}
    common = None
    for o in ops:
        es = {e['target'] for e in sh[o].get('errors', [])} | se
        common = es if common is None else common & es
    for e in sorted(common or ()):
        ps = paras(sh.get(e, {}).get('traits', {}).get('smithy.api#documentation', ''))
        if ps:
            out.append(('error', e.split('#')[1], ps))
    _AVCACHE[model_file] = out
    return out


def avail_problems(body, model_file):
    """ページ（README を含む）の ## Notes の Availability 行の照合。[問題の説明]。"""
    nm = re.search(r'^## Notes\n(.*?)(?=^## |\Z)', re.sub(r'```.*?```', '', body, flags=re.S), re.S | re.M)
    lines = [l for l in (nm.group(1).split('\n') if nm else []) if AV_LINE.match(l)]
    exp = avail_expect(model_file)
    probs, used = [], set()
    for kind, name, ps in exp:
        cand = [l for l in lines if AV_LINE.match(l).groups() == (kind, name)]
        ok = False
        for l in cand:
            flat = re.sub(r'\\([\\`*_{}\[\]()#+\-.!|])', r'\1', re.sub(r'\[([^\]]*)\]\(([^)\s]+)\)', r'\1', l))
            if all(t in flat and all(f']({u})' in l for u in us) for t, us in ps):
                ok = True
                used.add(l)
        if not ok:
            probs.append(f'## Notes に {kind} `{name}` の新規受付終了の告知（Availability 行、モデルの段落を verbatim）がない')
    for l in lines:
        if l not in used and not any(AV_LINE.match(l).groups() == (k, n) for k, n, _ in exp):
            probs.append(f'モデルに告知の無い Availability 行: {l[:80]}')
    return probs


# gen100（PR #3301 の Codex P1 = organizations Account.Status / Organization.AvailablePolicyTypes の非推奨が表にしか無い）:
# operations / shapes ページの節（### の operation・data type）ごとに、非推奨を ## Notes の "- Deprecated:" 行に出しているか。
# 期待はこのファイルで pin したモデルから作り直す（gen_ops.py を import しない）:
#   operation / data type 自身の smithy.api#deprecated trait、trait の無い operation の説明文の自己言及の段落、
#   operation の入力・出力のトップレベルのメンバーと data type のメンバーの trait、trait の無いそれらのメンバーの説明文の段落、
#   trait の無い data type 自身の説明文の段落（gen110）。
# 段落の規則（自己言及の文だけ）: 段落が "Deprecated." で始まる、または文頭が "This <名詞>" / "[The ]<自身の名前>[ <名詞>]
# [ in|of the <名前> object|structure|data type]" で、続きが "is|has been|will be deprecated|no longer supported|retired|removed"
# （"no longer supported for|to new ..." は除く）。gen110 から、段落が deprecated / deprecation の語（大文字小文字無視・単語境界）を含めば
# それも対象（節・メンバー自身の名前が deprecat を含むものは除く）。行の中に名前（`X`）と、trait の message / 段落の文が verbatim であること。
# --deprecation-pages <unit list> を付けると、その一覧（skills/<skill>/... の行）にあるページだけを見る（unit の検査。
# 規則より前に main へ入ったページで後の unit を止めないため）。付けなければ全ページ（生成物の検査）。
# gen124（PR #3405 のレビュー: 説明文に deprecated の語を含むだけの段落が "- Deprecated:" になっていた）: 段落は 2 種類に分けて期待する。
#   自己言及の段落 = 段落の先頭が標識（"Deprecated." / "DEPRECATED." / "(Deprecated)" / "[Deprecated]"）、または文頭の主語が
#   "This <名詞>" / "[The ]<自身の名前>[ <名詞>][ in|of the <名前> object|structure|data type]" で述語が "is|has been|will be" +
#   "deprecated|no longer supported（for|to new ... を除く）|retired|removed" → "- Deprecated:" 行
#   それ以外で deprecated / deprecation の語を含む段落（自身の名前に deprecat を含む節・メンバーは除く）→ "- Mentions deprecation:" 行
#   （"- Deprecated:" 行に出ていれば NG。要素が非推奨とは断定しないラベルのため）
DP_NOUN = r'(?:action|API|operation|parameter|member|field|property|attribute|target|data type|configuration|structure|object)'
DP_LINE = re.compile(r'^- (?:Deprecated|Mentions deprecation): ')
MENT = '- Mentions deprecation:'
_DPCACHE = {}


def _dp_plain(h):
    import html as _html
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', _html.unescape(h or ''))).strip()


def _dp_paras(doc, name):
    """-> (自己言及の段落, 語を含むだけの段落)（段落 = AV_BLOCK で分けてタグを除き空白を畳んだ文）。"""
    marker = re.compile(r'^(?:Deprecated\.|DEPRECATED\.|\(Deprecated\)|\[Deprecated\])')
    subj = (r'(?:This ' + DP_NOUN + r'|(?:The )?' + re.escape(name) + r'(?: ' + DP_NOUN + r')?'
            r'(?: (?:in|of) the \w+ (?:object|structure|data type))?)')
    pred = r'(?:is|has been|will be) (?:deprecated|no longer supported(?! (?:to|for) new\b)|retired|removed)\b'
    sent = re.compile(r'(?:^|(?<=[.!?] ))' + subj + ' ' + pred)
    word = None if 'deprecat' in name.lower() else re.compile(r'\bdeprecat(?:ed|ion)\b', re.I)
    selfp, mention = [], []
    for t in (_dp_plain(x) for x in AV_BLOCK.split(doc or '')):
        if not t:
            continue
        if marker.search(t) or sent.search(t):
            selfp.append(t)
        elif word and word.search(t):
            mention.append(t)
    return selfp, mention


def dep_expect(model_file):
    """{節の名前: [(行の頭, メンバー名 or None, [verbatim であるべき文 ...])]}。節 = operation と structure / union。"""
    if model_file in _DPCACHE:
        return _DPCACHE[model_file]
    import json
    if model_file not in _MCACHE:
        _MCACHE[model_file] = json.load(open(model_file, encoding='utf-8'))
    sh = _MCACHE[model_file]['shapes']

    def members(sid, head):
        out = []
        if sid.startswith('smithy.api#') or sid not in sh:
            return out
        for mn, m in (sh[sid].get('members') or {}).items():
            t = m.get('traits', {})
            if 'smithy.api#deprecated' in t:
                out.append((head, mn, [x for x in (t['smithy.api#deprecated'].get('message'),) if x]))
            else:
                ps, mps = _dp_paras(t.get('smithy.api#documentation', ''), mn)
                if ps:
                    out.append((head, mn, ps))
                if mps:
                    out.append((head.replace('- Deprecated:', MENT, 1), mn, mps))
        return out
    exp = {}
    for sid, v in sh.items():
        nm = sid.split('#')[1]
        t = v.get('traits', {})
        if v.get('type') == 'operation':
            e = []
            if 'smithy.api#deprecated' in t:
                e.append((f'- Deprecated: the operation `{nm}` is marked deprecated', None,
                          [x for x in (t['smithy.api#deprecated'].get('message'),) if x]))
            else:
                ps, mps = _dp_paras(t.get('smithy.api#documentation', ''), nm)
                if ps:
                    e.append((f'- Deprecated: the model description of the operation `{nm}` says', None, ps))
                if mps:
                    e.append((f'{MENT} the model description of the operation `{nm}` says', None, mps))
            if 'input' in v:
                e += members(v['input']['target'], f'- Deprecated: input members of the operation `{nm}`: ')
            if 'output' in v:
                e += members(v['output']['target'], f'- Deprecated: output members of the operation `{nm}`: ')
            exp.setdefault(('op', nm), []).extend(e)
        elif v.get('type') in ('structure', 'union', 'enum', 'intEnum', 'string', 'list', 'map', 'integer', 'long', 'blob',
                               'boolean', 'timestamp', 'double', 'float', 'document', 'bigInteger', 'bigDecimal', 'byte',
                               'short'):
            e = []
            if 'smithy.api#deprecated' in t:
                e.append((f'- Deprecated: the data type `{nm}` is marked deprecated', None,
                          [x for x in (t['smithy.api#deprecated'].get('message'),) if x]))
            else:
                ps, mps = _dp_paras(t.get('smithy.api#documentation', ''), nm)
                if ps:
                    e.append((f'- Deprecated: the model description of the data type `{nm}` says', None, ps))
                if mps:
                    e.append((f'{MENT} the model description of the data type `{nm}` says', None, mps))
            e += members(sid, f'- Deprecated: members of the data type `{nm}`: ')
            exp.setdefault(('dt', nm), []).extend(e)
    _DPCACHE[model_file] = exp
    return exp


MDL_CTL = re.compile(r'[ \t]*<!--[ \t]*markdownlint-(?:disable|enable)(?:-next-line|-line|-file)?(?:[ \t]+MD\d{3})*[ \t]*-->[ \t]*')


def notes_dup_problems(body):
    """gen126: ページの ## Notes（fence の外）に、空でない完全に同じ行が 2 本以上あれば NG。[問題の説明]。
    仕様: Notes は 1 つの事実を 1 行で述べる。同じ行を 2 本出すのは、別々の入力（手書きの TSV と自動の生成）が同じ事実を
    二重に出した状態で、読み手には 2 つの事実に見える。本文（Options / Props）の説明文の重複は対象外"""
    nm = re.search(r'^## Notes\n(.*?)(?=^## |\Z)', re.sub(r'```.*?```', '', body, flags=re.S), re.S | re.M)
    if not nm:
        return []
    seen, out = {}, []
    for l in nm.group(1).split('\n'):
        # markdownlint の制御コメントだけの行は事実ではなく、対象の行ごとに要るので重複に数えない
        if not l.strip() or MDL_CTL.fullmatch(l):
            continue
        seen[l] = seen.get(l, 0) + 1
        if seen[l] == 2:
            out.append(f'## Notes に同じ行が 2 本以上ある: {l[:100]}')
    return out


# gen129（PR #3402 の local-llm P2: gen_ops が出す "- End of support:" 行を検査が見ていなかった）: End of support の行の独立の期待。
# operation の説明文の段落のうち "End of support notice:" で始まるもの、data type の説明文の段落のうち文頭が "Support for <...> is
# scheduled to end" / "Support for <...> ended" の文を含むもの（gen_ops.py eos_paras / eos_dt_paras とは別に書いた規則）が、ページの
# ## Notes に "- End of support: the model description of the operation|data type `X` says "<段落>"" の行として verbatim で要る。
# 逆に、その形の行があるのにモデルに根拠の段落が無ければ NG。dep_problems の中で同じページ・同じ節に掛ける
EOS_OP_RX = re.compile(r'^End of support notice:')
EOS_DT_RX = re.compile(r'(?:^|(?<=[.!?] ))Support for [^.]+ (?:is scheduled to end|ended)\b')
EOS_LINE = re.compile(r'^- End of support: the model description of the (operation|data type) `([A-Za-z0-9_]+)` says ')
_EOSCACHE = {}


def eos_expect(model_file):
    """{('op'|'dt', 名前): [verbatim であるべき段落 ...]}。"""
    if model_file in _EOSCACHE:
        return _EOSCACHE[model_file]
    import json
    if model_file not in _MCACHE:
        _MCACHE[model_file] = json.load(open(model_file, encoding='utf-8'))
    exp = {}
    for sid, v in _MCACHE[model_file]['shapes'].items():
        if v.get('type') == 'operation':
            kind, rx = 'op', EOS_OP_RX
        elif v.get('type') in ('structure', 'union', 'enum', 'intEnum', 'string', 'list', 'map', 'integer', 'long', 'blob',
                               'boolean', 'timestamp', 'double', 'float', 'document', 'bigInteger', 'bigDecimal', 'byte', 'short'):
            kind, rx = 'dt', EOS_DT_RX
        else:
            continue
        ps = [t for t in (_dp_plain(x) for x in AV_BLOCK.split(v.get('traits', {}).get('smithy.api#documentation', '') or '')) if t and rx.search(t)]
        if ps:
            exp.setdefault((kind, sid.split('#')[1]), []).extend(ps)
    _EOSCACHE[model_file] = exp
    return exp


def eos_problems(kind, secs, notes_flat, model_file):
    """kind 'op' / 'dt'、secs = ページの節の名前、notes_flat = ## Notes の行（Markdown のエスケープを外したもの）。[問題の説明]"""
    exp, probs = eos_expect(model_file), []
    word = 'operation' if kind == 'op' else 'data type'
    # この形（"the model description of the operation|data type `X` says"）の行だけが対象。gen99 の "- End of support: neither the
    # service ..."（モデル全体について新規の顧客の受け付けを終えたと述べる行）は別の規則（README とページの Notes）で、ここでは見ない
    eos = [f for f in notes_flat if EOS_LINE.match(f)]
    for sec in secs:
        texts = exp.get((kind, sec))
        if texts and not any(f.startswith(f'- End of support: the model description of the {word} `{sec}` says ')
                             and all(x in f for x in texts) for f in eos):
            probs.append(f'## Notes に {sec} の "- End of support:" 行（モデルの段落を verbatim）がない')
    for f in eos:
        m = EOS_LINE.match(f)
        if ('op' if m.group(1) == 'operation' else 'dt') != kind or (kind, m.group(2)) not in exp:
            probs.append(f'## Notes の "- End of support:" 行に、モデルの説明文の根拠の段落がない: {f[:100]}')
    return probs


def dep_problems(rel, body, model_file):
    """operations-N / shapes-N ページの ## Notes の非推奨の行の照合。[問題の説明]。"""
    m = re.search(r'references/api/[^/]+/(operations|shapes)-\d+\.md$', rel.replace(os.sep, '/'))
    if not m:
        return []
    kind = 'op' if m.group(1) == 'operations' else 'dt'
    nb = re.sub(r'```.*?```', '', body, flags=re.S)
    nm = re.search(r'^## Notes\n(.*?)(?=^## |\Z)', nb, re.S | re.M)
    lines = [l for l in (nm.group(1).split('\n') if nm else []) if DP_LINE.match(l)]
    flat = [re.sub(r'\\([\\`*_{}\[\]()#+\-.!|])', r'\1', l) for l in lines]
    exp = dep_expect(model_file)
    probs = []
    for sec in dict.fromkeys(re.findall(r'^### `?([A-Za-z0-9_]+)`?\s*$', nb, re.M)):
        for head, mem, texts in exp.get((kind, sec), []):
            cand = [f for f in flat if f.startswith(head)]
            if mem is not None:
                cand = [f for f in cand if f'`{mem}` is marked deprecated' in f or f'the model description of `{mem}` says' in f]
            if not any(all(x in f for x in texts) for f in cand):
                probs.append(f'## Notes に {sec}' + (f'.{mem}' if mem else '') + ' の非推奨（'
                             + ('"- Mentions deprecation:" 行' if head.startswith(MENT) else '"- Deprecated:" 行')
                             + '、モデルの文を verbatim）がない')
            elif head.startswith(MENT):
                # 語を含むだけの段落が "- Deprecated:" の行にも出ていれば NG（要素が非推奨と断定するラベルになる）
                dh = head.replace(MENT, '- Deprecated:', 1)
                wrong = [f for f in flat if f.startswith(dh) and all(x in f for x in texts)
                         and (mem is None or f'`{mem}` is marked deprecated' in f or f'the model description of `{mem}` says' in f)]
                if wrong:
                    probs.append(f'## Notes の {sec}' + (f'.{mem}' if mem else '')
                                 + ' の引用が、非推奨と断定しない段落なのに "- Deprecated:" の行にある（"- Mentions deprecation:" が正）')
    # gen129: End of support の行（上の eos_expect）。節は上と同じ、Notes の行はエスケープを外して照合する
    probs += eos_problems(kind, list(dict.fromkeys(re.findall(r'^### `?([A-Za-z0-9_]+)`?\s*$', nb, re.M))),
                          [re.sub(r'\\([\\`*_{}\[\]()#+\-.!|])', r'\1', l) for l in (nm.group(1).split('\n') if nm else [])], model_file)
    return probs


def iam_notes_read(path):
    """data/iam_notes.tsv を読む（gen_iam.py とは別実装）。[(行番号, prefix, note, evidence)]。"""
    rows = []
    for i, l in enumerate(open(path, encoding='utf-8').read().split('\n'), 1):
        if i == 1 or not l.strip():
            continue
        c = l.split('\t')
        rows.append((i, c[0], c[1] if len(c) > 1 else '', c[2] if len(c) > 2 else ''))
    return rows


def iam_notes_row_problems(rows, src_dir):
    """tsv の行そのものの検査: note は "- " で始まる 1 行、evidence は src_dir（errata-src）の写しに verbatim。"""
    out = []
    norm = lambda t: re.sub(r'\s+', ' ', t).strip()
    for i, pre, note, ev in rows:
        if not pre or not note.startswith('- '):
            out.append(f'iam_notes.tsv:{i}: prefix / "- " で始まる note がない')
        ents = [x for x in ev.split(' ||| ') if x.strip()]
        if not ents:
            out.append(f'iam_notes.tsv:{i}: evidence が空（url => 引用 が 1 件以上必要）')
        for e in ents:
            # gen125: 区切り " => " の欠落と空の引用は、空文字列がどの写しにも含まれるため verbatim の検査を素通りする
            if len(e.split(' => ')) < 2 or not norm(e.split(' => ', 1)[1]):
                out.append(f'iam_notes.tsv:{i}: evidence に " => " の区切りまたは引用がない: {e.strip()[:60]}')
                continue
            url, _, q = e.partition(' => ')
            url = url.strip()
            if not url.startswith('https://docs.aws.amazon.com/') or url not in note:
                out.append(f'iam_notes.tsv:{i}: evidence の url が docs.aws.amazon.com でない、または note にない: {url}')
                continue
            f = os.path.join(src_dir, re.sub(r'\.html$', '.md', url[len('https://docs.aws.amazon.com/'):].split('#')[0]).replace('/', '__'))
            if not os.path.exists(f):
                out.append(f'iam_notes.tsv:{i}: 保存した写しがない: {os.path.basename(f)}')
            elif norm(q) not in norm(open(f, encoding='utf-8').read()):
                out.append(f'iam_notes.tsv:{i}: evidence が写しに verbatim でない: {q[:60]}')
    return out


def iam_notes_problems(rel, body, rows, hit=None):
    """iam-actions ページの ## Notes（fence の外）の照合。[問題の説明]。hit（set）には当たった行番号を足す。"""
    m = re.fullmatch(r'references/iam-actions/(.+)\.md', rel.replace(os.sep, '/'))
    if not m:
        return []
    stem = m.group(1)
    nb = re.sub(r'```.*?```', '', body, flags=re.S)
    nm = re.search(r'^## Notes\n(.*?)(?=^## |\Z)', nb, re.S | re.M)
    lines = nm.group(1).split('\n') if nm else []
    out, mine = [], set()
    for i, pre, note, _ev in rows:
        if re.fullmatch(re.escape(pre) + r'(-\d+)?', stem):
            mine.add(i)
            if hit is not None:
                hit.add(i)
            n = sum(1 for l in lines if l == note)
            if n != 1:
                out.append(f'## Notes に iam_notes.tsv:{i}（prefix {pre}）の note の行が {n} 件（ちょうど 1 件で verbatim が必要）')
    if not mine:
        for l in lines:
            if l.startswith('- End of support:'):
                out.append('## Notes に "- End of support:" の行があるが iam_notes.tsv に行がない（生成物にない手書きの注記）')
    return out


def page_model_file(path):
    """references/api/<model>/ のページ（README は同じディレクトリのページ）の source: 行から pin したモデルのファイル。"""
    for f in [path] + sorted(glob.glob(os.path.join(os.path.dirname(path), '*.md'))):
        if not os.path.isfile(f):
            continue
        m = re.search(r'^source: https://github\.com/aws/api-models-aws/blob/[0-9a-f]+/(models/\S+\.json)$',
                      open(f, encoding='utf-8').read(), re.M)
        if m:
            return os.path.join(MODELS, m.group(1))
    return None


def bh_removed(path):
    """botocore/handlers.py の写しから {(ハイフン化した serviceId, メソッド名): 関数名}（gen118）。
    ('creating-client-class.<id>', <関数>) の登録と、その関数の del class_attributes['<メソッド>'] を読む。"""
    src = open(path, encoding='utf-8').read()
    funcs = {}
    for m in re.finditer(r'^def (\w+)\(.*?(?=^def |\Z)', src, re.S | re.M):
        dels = re.findall(r"del class_attributes\['([a-z0-9_]+)'\]", m.group(0))
        if dels:
            funcs[m.group(1)] = dels
    out = {}
    for ev, fn in re.findall(r"\(\s*'creating-client-class\.([a-z0-9-]+)',\s*(\w+),?\s*\)", src):
        for mth in funcs.get(fn, []):
            out[(ev, mth)] = fn
    return out


def _snake(op):
    s1 = re.sub(r'(.)([A-Z][a-z]+)', r'\1_\2', op)
    return re.sub(r'([a-z0-9])([A-Z])', r'\1_\2', s1).lower()


def bh_page_problems(rel, body, model_file, table):
    """operations ページの boto3 欄と、botocore がメソッドを消す operation の対応（gen118）。[メッセージ ...]。"""
    if not re.fullmatch(r'references/api/[^/]+/operations-\d+\.md', rel.replace(os.sep, '/')):
        return []
    import json
    if model_file not in _MCACHE:
        _MCACHE[model_file] = json.load(open(model_file, encoding='utf-8'))
    svcs = [v for v in _MCACHE[model_file]['shapes'].values() if v['type'] == 'service']
    ev = svcs[0].get('traits', {}).get('aws.api#service', {}).get('sdkId', '').replace(' ', '-').lower() if len(svcs) == 1 else None
    notes = re.search(r'^## Notes\n(.*?)(?=^## |\Z)', body, re.S | re.M)
    nlines = [l for l in (notes.group(1) if notes else '').split('\n') if l.startswith('- boto3: ')]
    out = []
    for m in re.finditer(r'^### `([A-Za-z0-9]+)`\n(.*?)(?=^### |^## |\Z)', body, re.S | re.M):
        op, sec = m.groups()
        b = re.search(r'^- boto3: (.*)$', sec, re.M)
        if not b:
            continue
        line, fn = b.group(1), table.get((ev, _snake(op)))
        if fn:
            # 1.44.15 の表記は、直前の pin のままのページだけに許す
            old = (('not listed (botocore 1.45.7 removes the client method',) if re.search(r'^source: \S*/' + PREV_MODEL_PIN + '/', body, re.M) else
                   ('not listed (botocore 1.44.15 removes the client method',) if re.search(r'^source: \S*/' + PREV2_MODEL_PIN + '/', body, re.M) else ())
            if not line.startswith(('not listed (botocore 1.45.8 removes the client method',) + old):
                out.append(f'{op}: botocore deletes the client method `{_snake(op)}` ({fn}) but the boto3 line is "{line[:60]}"')
            if not any(f'`{op}`' in l and f'`{fn}`' in l and 'botocore/handlers.py' in l for l in nlines):
                out.append(f'{op}: no "- boto3:" Notes line naming `{op}`, `{fn}` and botocore/handlers.py')
        elif 'removes the client method' in line:
            out.append(f'{op}: the boto3 line says botocore removes the client method but handlers.py has no such deletion')
    return out


def dup_action_problems(rel, body):
    """IAM action の並び（operations ページの "- IAM actions:" 行、iam-actions ページの operation 表の IAM actions のセル）で
    同じ action が 2 回以上出る行。[(本文の行番号, [重複した action ...])]。それ以外のページ・行は見ない（gen98）。"""
    r = rel.replace(os.sep, '/')
    is_ops = re.fullmatch(r'references/api/[^/]+/operations-\d+\.md', r) is not None
    is_iam = re.fullmatch(r'references/iam-actions/[^/]+\.md', r) is not None and not r.endswith('/README.md')
    if not (is_ops or is_iam):
        return []
    out, intab, infence = [], False, False
    for n, l in enumerate(body.split('\n'), 1):
        if l.startswith(('```', '~~~')):
            infence = not infence
            continue
        if infence:
            continue
        cell = None
        if is_ops and l.startswith('- IAM actions:'):
            cell = l[len('- IAM actions:'):]
        if is_iam:
            if l.strip() == OPTAB_HEAD:
                intab = True
                continue
            if intab:
                if not l.startswith('|'):
                    intab = False
                elif not l.startswith('|---'):
                    cell = _cells(l)[-1]
        if cell is None:
            continue
        acts = DUP_TOK.findall(cell)
        dup = [a for a in dict.fromkeys(acts) if acts.count(a) > 1]
        if dup:
            out.append((n, dup))
    return out


def rl_bidi(sh, o):
    """gen120: operation の入力にも出力にもイベントストリーム（smithy.api#streaming が付いた union を指すメンバー）があるか。
    HTTP/2 専用の双方向ストリーミングなので要求行に HTTP のバージョンを書かない。gen_ops.py を import せず独立に書いた判定。"""
    def has_es(tid):
        st = sh.get(tid) if tid else None
        return bool(st) and any(sh.get(m['target'], {}).get('type') == 'union'
                                and 'smithy.api#streaming' in sh[m['target']].get('traits', {})
                                for m in st.get('members', {}).values())
    return has_es(sh[o].get('input', {}).get('target')) and has_es(sh[o].get('output', {}).get('target'))


def rl_derive(model_file, op):
    """pin したモデル（JSON AST）から要求行を作り直す（gen_ops.request_line とは独立に書いたもの）。None は作れない。
    gen120: 双方向ストリーミング operation（rl_bidi）は " HTTP/1.1" を付けない。"""
    r = _rl_derive(model_file, op)
    if r is None:
        return None
    sh = _MCACHE[model_file]['shapes']
    o = next(k for k, v in sh.items() if v['type'] == 'operation' and k.split('#')[1] == op)
    return [re.sub(r' HTTP/1\.1$', '', l) for l in r] if rl_bidi(sh, o) else r


def rl_is_bidi(model_file, op):
    sh = _MCACHE[model_file]['shapes']
    return rl_bidi(sh, next(k for k, v in sh.items() if v['type'] == 'operation' and k.split('#')[1] == op))


def _rl_derive(model_file, op):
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
    pr = [k.split('#')[1] for k in st if k.startswith('aws.protocols#') and k != 'aws.protocols#awsQueryCompatible']
    if pr and pr[0] in ('awsJson1_0', 'awsJson1_1'):
        return ['POST / HTTP/1.1', f'X-Amz-Target: {sname}.{op}']
    if pr and pr[0] in ('awsQuery', 'ec2Query'):
        return ['POST / HTTP/1.1', '', f"Action={op}&Version={svc.get('version', '')}"]
    if not pr and 'smithy.protocols#rpcv2Cbor' in st:
        return [f'POST /service/{sname}/operation/{op} HTTP/1.1']
    # gen92: smithy.api#http は HTTP バインディングのプロトコル（restJson1 / restXml）と宣言なしのときだけ使う
    if 'smithy.api#http' in ot:
        return [f"{ot['smithy.api#http']['method']} {ot['smithy.api#http']['uri']} HTTP/1.1"]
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
        if not src or src.group(1) not in MODEL_PINS:
            probs.append(f'line {i + 1}: source is not the pinned api-models-aws model'); continue
        if i + 2 >= len(L) or L[i + 1] != '' or L[i + 2] != '```http':
            probs.append(f'line {i + 1}: preface not followed by a blank line and ```http'); continue
        j = i + 3
        while j < len(L) and L[j] != '```':
            j += 1
        want = rl_derive(os.path.join(MODELS, src.group(2)), m.group(1))
        if want is None:
            probs.append(f'line {i + 1}: cannot re-derive `{m.group(1)}` from the model')
            continue
        # gen120: 双方向ストリーミング operation だけが HTTP バージョン省略の 1 文を持つ（付いていれば NG、無くても NG）
        if m.group(2) is not None and not rl_is_bidi(os.path.join(MODELS, src.group(2)), m.group(1)):
            probs.append(f'line {i + 1}: `{m.group(1)}` is not a bidirectional-stream operation but the preface says the HTTP version is omitted')
        elif m.group(2) is None and rl_is_bidi(os.path.join(MODELS, src.group(2)), m.group(1)):
            probs.append(f'line {i + 1}: `{m.group(1)}` is a bidirectional-stream operation but the preface lacks the HTTP-version-omitted sentence')
        if L[i + 3:j] != want:
            probs.append(f'line {i + 1}: `{m.group(1)}` fence differs from the model ({len(L[i + 3:j])} vs {len(want)} lines)')
    return n, probs


LIC_DRAFT = open(sys.argv[sys.argv.index('--license-draft') + 1], encoding='utf-8', newline='').read() \
    if '--license-draft' in sys.argv else None
PREV_LIC_DRAFT = open(sys.argv[sys.argv.index('--prev-license-draft') + 1], encoding='utf-8', newline='').read() \
    if '--prev-license-draft' in sys.argv else None
# 2026-12-26: 2 世代前の pin（5f67801・botocore 1.44.15）のページだけのスキルに求める草案
PREV2_LIC_DRAFT = open(sys.argv[sys.argv.index('--prev2-license-draft') + 1], encoding='utf-8', newline='').read() \
    if '--prev2-license-draft' in sys.argv else None
JA = re.compile(r'[\u3040-\u30ff\u3400-\u9fff\uff01-\uff60]')
# SKILL.md が 30KB を超えるとき探索ガイドの節を移すスキル直下の補助ファイル（skill-anatomy.md「補助ファイル」）。日本語の検査から外す。references/ 配下の同名ファイルは外さない
COMPANION_MD = ('coverage.md', 'layout.md', 'task-map.md', 'freshness.md')
LIC_HEADS = ['## 1. AWS documentation text: CC BY-SA 4.0', '## 2. Code from the AWS documentation: MIT-0',
             '## 3. Content generated from aws/api-models-aws: Apache-2.0',
             '## 4. boto3 method names from boto/botocore 1.45.8: Apache-2.0',
             '## 5. Service Authorization Reference JSON: not used']
ATTR_NEED = ['[LICENSE.md](LICENSE.md)', 'docs.aws.amazon.com', 'CC BY-SA 4.0', 'MIT-0', 'Apache-2.0', '改変内容',
             'AWS does not endorse this skill']
# 1.45.7 の草案の "at that commit" はどの commit か曖昧なので、レビューで明確にした 3 行。(草案の行全体, 許す言い換え)。
# ここに無い行・言い換えは不一致
_BC_HEAD = ('`5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`). botocore is '
            'licensed under the Apache License, Version 2.0 (its `LICENSE.txt` at ')
_BC_PHRASES = ('the `1.45.7` commit', 'the commit of the tag named on each page')
LIC_REWORDS = [
    ('- License text (the `LICENSE` file of aws/api-models-aws at that commit, verbatim):',
     ('- License text (the `LICENSE` file of aws/api-models-aws at the commit named on each page, verbatim):',)),
    (_BC_HEAD + 'that commit is the', tuple(_BC_HEAD + p + ' is the' for p in _BC_PHRASES)),
    ('- NOTICE file of boto/botocore at that commit (verbatim):',
     tuple(f'- NOTICE file of boto/botocore at {p} (verbatim):' for p in _BC_PHRASES)),
]
# 草案の 1〜5 章の後ろに、別の出典の帰属表示の 6 章が要るスキルと、その見出し
LIC_EXTRA = {
    'aws-cdk': '## 6. AWS CDK construct library READMEs from aws-cdk-lib 2.278.0 and 2.279.0: Apache-2.0',
    'aws-cli': '## 6. Text and commands from aws/credential-daemon: Apache-2.0',
    'aws-sdk-python': '## 6. boto3 user guide from boto/boto3 1.45.7: Apache-2.0',
}


def license_text_problem(t, body, name, ver):
    """LICENSE.md の全文 t と草案 body（{{SKILL}} 置換済み）の照合。問題の説明（問題が無ければ None）。"""
    head = LIC_EXTRA.get(name)
    if head is not None:
        pre = body + '\n' + head + '\n'
        if not t.startswith(pre):
            return f'草案と完全一致する本体の後ろに 6 章 {head!r} が必要'
        rest = t[len(pre):]
        bare = re.sub(r'^(`{3,})[^\n]*\n.*?^\1[ \t]*$', '', rest, flags=re.S | re.M)
        if not rest.strip():
            return '6 章の中身が空'
        if re.search(r'^ {0,3}#{1,2}(?:[ \t]|$)', bare, re.M):
            return '6 章の後ろに別の章がある'
        return None
    accepted = [body]
    if ver == '1.45.7':
        for orig, news in LIC_REWORDS:
            n = body.split('\n').count(orig)
            if n != 1:
                return f'言い換えを許す行が草案に {n} 件（1 件が必要）: {orig[:60]}'
            accepted = [a for x in accepted for a in
                        [x] + [x.replace(f'\n{orig}\n', f'\n{new}\n') for new in news]]
    return None if t in accepted else '全文が一致しない'


def license_problems(d, name):
    """LICENSE.md と SKILL.md の帰属表示の問題の一覧（aws-* のみ。問題が無ければ空）。"""
    out = []
    lp = os.path.join(d, 'LICENSE.md')
    if not os.path.exists(lp):
        return ['LICENSE.md なし']
    t = open(lp, encoding='utf-8', newline='').read()
    if not t.startswith(f'# License and attribution ({name})\n'):
        out.append('LICENSE.md の 1 行目が "# License and attribution (<skill>)" でない')
    # 版はページの中身だけで決める（渡した草案のフラグで変えない）。
    # 新 pin の SHA がどの references ページにも無いスキル（未追従）は、直前の草案と botocore 版の見出しを要求する
    # SAR の取得日だけが新しいページは、モデルと botocore の版が変わらないので直前の草案のままにする
    gen = [open(f, encoding='utf-8').read() for g_ in ('api', 'iam-actions', 'cli-waiters', 'services')
           for f in glob.glob(os.path.join(d, 'references', g_, '**', '*.md'), recursive=True)]
    dates = ('retrieved 2026-12-23', 'retrieved 2026-12-26')
    if not gen:
        # 生成ページの無いスキル（手書きガイドだけ）は references 全体の pin の SHA・botocore の版で決める。手書きガイドの取得日は
        # SAR の取得日ではないので見ない
        gen = [open(f, encoding='utf-8').read() for f in glob.glob(os.path.join(d, 'references', '**', '*.md'), recursive=True)]
        dates = ()
    if any(m_ in t_ for t_ in gen for m_ in (MODEL_PIN, 'botocore 1.45.8')):
        ver = '1.45.8'
    elif any(m_ in t_ for t_ in gen for m_ in (PREV_MODEL_PIN, 'botocore 1.45.7') + dates):
        ver = '1.45.7'
    else:
        ver = '1.44.15'
    draft, flag = {'1.45.8': (LIC_DRAFT, '--license-draft'), '1.45.7': (PREV_LIC_DRAFT, '--prev-license-draft'),
                   '1.44.15': (PREV2_LIC_DRAFT, '--prev2-license-draft')}[ver]
    for h in [x.replace('1.45.8', ver) for x in LIC_HEADS]:
        if not re.search('^' + re.escape(h) + '$', t, re.M):
            out.append(f'LICENSE.md に見出し {h!r} なし')
    if 'AWS does not endorse this skill.' not in t:
        out.append('LICENSE.md に "AWS does not endorse this skill." なし')
    if draft is None:
        out.append(f'LICENSE.md と botocore {ver} の草案との全文一致は未検査（{flag} が無い）')
    else:
        why = license_text_problem(t, draft.replace('{{SKILL}}', name), name, ver)
        if why:
            out.append(f'LICENSE.md が botocore {ver} の草案（{flag}。{{{{SKILL}}}} を置換）と一致しない（{why}）')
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
dup_n = dup_lines = 0
nd_bad = 0
av_n = av_bad = 0
bh_n = bh_bad = 0
BH_TABLE = bh_removed(BH_FILE) if BH_FILE else {}
dp_n = dp_bad = 0
in_n = in_bad = 0
IN_ROWS = iam_notes_read(IAM_NOTES_FILE) if IAM_NOTES_FILE else None
IN_HIT = set()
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
                for x_ in notes_dup_problems(body):
                    nd_bad += 1
                    bad(f'{name}/{rel}: {x_}')
                for n_, dup_ in dup_action_problems(rel, body):
                    bad(f'{name}/{rel}: IAM action の並びに重複（本文 {n_} 行目）: {", ".join(dup_)}')
                    dup_n += 1
                dup_lines += sum(1 for l_ in body.split('\n') if l_.startswith('- IAM actions:')) if '/operations-' in '/' + rel else 0
                if IN_ROWS is not None and rel.replace(os.sep, '/').startswith('references/iam-actions/'):
                    in_n += 1
                    for x_ in iam_notes_problems(rel, body, IN_ROWS, IN_HIT):
                        in_bad += 1
                        bad(f'{name}/{rel}: {x_}')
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
        if MODELS and re.fullmatch(r'references/api/[^/]+/(?:README|operations-\d+|shapes-\d+)\.md', rel.replace(os.sep, '/')):
            mf_ = page_model_file(p)
            if mf_ and os.path.exists(mf_):
                if BH_FILE:
                    for x in bh_page_problems(rel, t, mf_, BH_TABLE):
                        bh_bad += 1
                        bad(f'{name}/{rel}: {x}')
                    bh_n += 1 if re.search(r'/operations-\d+\.md$', '/' + rel.replace(os.sep, '/')) else 0
                av_n += 1
                for x in avail_problems(t, mf_):
                    av_bad += 1
                    bad(f'{name}/{rel}: {x}')
                if DP_PAGES is None or f'skills/{name}/' + rel.replace(os.sep, '/') in DP_PAGES:
                    pr_ = dep_problems(rel, t, mf_)
                    dp_n += 1 if re.search(r'/(operations|shapes)-\d+\.md$', '/' + rel.replace(os.sep, '/')) else 0
                    for x in pr_:
                        dp_bad += 1
                        bad(f'{name}/{rel}: {x}')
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


def noex_consistency_problems(noex, picks, noex_tsv):
    """--iam-no-example の prefix の集合 noex が、picks.tsv（fence を借りる prefix）・noex.tsv（fence を置かない prefix と理由）と
    食い違う点の説明。免除の一覧が古いまま（fence のある prefix を免除したまま・免除が足りない）なのを検出する（PR #3410）。"""
    out = []
    both = sorted(noex & picks)
    if both:
        out.append(f'--iam-no-example の prefix が picks.tsv にもある（fence を置けるのに免除している）: {" ".join(both)}')
    extra = sorted(noex - noex_tsv - picks)
    if extra:
        out.append(f'--iam-no-example の prefix が noex.tsv に無い: {" ".join(extra)}')
    miss = sorted(noex_tsv - noex)
    if miss:
        out.append(f'noex.tsv の prefix が --iam-no-example に無い（fence も免除も無くなる）: {" ".join(miss)}')
    return out


def _tsv_prefixes(path):
    return {l.split('\t')[0] for i, l in enumerate(open(path, encoding='utf-8').read().split('\n')) if i and l.strip()}


if NOEX and FA:
    for _m in noex_consistency_problems(NOEX, _tsv_prefixes(os.path.join(FA[1], 'picks.tsv')),
                                        _tsv_prefixes(os.path.join(FA[1], 'noex.tsv'))):
        bad(_m)
if SELFTEST:
    # 免除の一覧と picks.tsv / noex.tsv の整合（合成した集合）。一覧が古いと免除と fence が両立してしまう
    for _k, _a, _want in [('consistent', ({'a', 'b'}, {'c'}, {'a', 'b'}), 0),
                          ('exempt prefix has a pick', ({'a', 'c'}, {'c'}, {'a'}), 1),
                          ('noex.tsv prefix not exempt', ({'a'}, {'c'}, {'a', 'b'}), 1),
                          ('exempt prefix not in noex.tsv', ({'a', 'z'}, {'c'}, {'a'}), 1)]:
        _got = noex_consistency_problems(*_a)
        print(f'self-test iam no-example vs picks/noex ({_k}):', f'{len(_got)} problem(s)',
              '-> as expected' if len(_got) == _want else '-> UNEXPECTED')
        if len(_got) != _want:
            bad(f'self-test: iam no-example consistency case ({_k}) gave {len(_got)} problem(s), expected {_want}')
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
if SELFTEST and MODELS:
    # gen120: 双方向ストリーミング operation（pin したモデルの sagemaker-runtime-http2）の要求行の自己テスト。
    # 正: HTTP のバージョン無し + 説明の 1 文。誤: " HTTP/1.1" 付き、1 文の欠落、双方向でない operation（sts）への 1 文
    _bm = 'models/sagemaker-runtime-http2/service/2025-10-01/sagemaker-runtime-http2-2025-10-01.json'
    _bs = f'https://github.com/aws/api-models-aws/blob/{MODEL_PIN}/{_bm}'
    _bp = ('Generated example (not in the official docs): the request line of `InvokeEndpointWithBidirectionalStream`, built from '
           'the `smithy.api#http` trait; no values or body.')
    _bn = ' HTTP version omitted: this operation streams events in both directions, which requires HTTP/2.'
    _bl = 'POST /endpoints/{EndpointName}/invocations-bidirectional-stream'
    _sts = f'https://github.com/aws/api-models-aws/blob/{MODEL_PIN}/models/sts/service/2011-06-15/sts-2011-06-15.json'
    def _pg(src_, pre_, line_):
        return '\n'.join(['---', f'source: {src_}', '---', '', pre_, '', '```http', line_, '```', ''])
    for k_, txt_, want_bad in (
            ('bidi, no HTTP version + sentence', _pg(_bs, _bp + _bn, _bl), False),
            ('bidi, HTTP/1.1 kept', _pg(_bs, _bp + _bn, _bl + ' HTTP/1.1'), True),
            ('bidi, sentence missing', _pg(_bs, _bp, _bl), True),
            ('non-bidi (sts) with the sentence', _pg(_sts, 'Generated example (not in the official docs): the request line of `GetCallerIdentity`, '
                                                     'built from the `awsQuery` protocol; no values or body.' + _bn,
                                                     'POST / HTTP/1.1\n\nAction=GetCallerIdentity&Version=2011-06-15'), True)):
        n_, pr_ = rl_check(txt_)
        ok_ = (len(pr_) > 0) == want_bad
        print(f'self-test bidi request line ({k_}): checked {n_} problems {len(pr_)} ->', 'as expected' if ok_ else 'UNEXPECTED')
        if not ok_:
            bad(f'self-test: bidi request line case ({k_}) problems={len(pr_)} {pr_}')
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
print('pages whose ## Notes repeat a line:', nd_bad)
print('IAM action lists with a duplicated action:', dup_n, '| operations "- IAM actions:" lines read:', dup_lines)
if '--self-test-notes-dup' in sys.argv:
    # gen126: 合成ページ。Notes に同じ行が 2 本 → NG、別の行・本文の同じ文・fence の中の同じ行・別ページ → OK
    _nh = ['---', 'source: x', '---', '', '# t', '', '## Signature / Usage', '', 'x', '', '## Options / Props', '']
    _cases = [
        ('same Deprecated line twice', _nh + ['- same text.', '## Notes', '', '- Source: https://a', '- Deprecated: a `X`.',
                                              '- Source: https://b', '- Deprecated: a `X`.', '', '## Related'], True),
        ('same Source line twice', _nh + ['## Notes', '', '- Source: https://a', '- Source: https://a', '', '## Related'], True),
        ('three copies', _nh + ['## Notes', '', '- Deprecated: z.', '- Deprecated: z.', '- Deprecated: z.', '', '## Related'], True),
        ('different lines', _nh + ['## Notes', '', '- Source: https://a', '- Source: https://b', '- Deprecated: a `X`.',
                                   '- Deprecated: a `Y`.', '', '## Related'], False),
        ('same line in the body only', _nh + ['- Deprecated: This API is deprecated.', '- Deprecated: This API is deprecated.',
                                              '## Notes', '', '- Source: https://a', '', '## Related'], False),
        ('same line inside a fence in Notes', _nh + ['## Notes', '', '- Source: https://a', '```', '- x', '- x', '```', '',
                                                      '## Related'], False),
        ('no Notes section', _nh + ['## Related'], False),
        ('markdownlint comment twice', _nh + ['## Notes', '', '<!-- markdownlint-disable-next-line MD037 -->', '- a',
                                              '<!-- markdownlint-disable-next-line MD037 -->', '- b', '', '## Related'], False),
        ('other HTML comment twice', _nh + ['## Notes', '', '<!-- x -->', '- a', '<!-- x -->', '- b', '', '## Related'], True),
    ]
    for k_, L_, exp_ in _cases:
        got_ = bool(notes_dup_problems('\n'.join(L_)))
        print(f'self-test notes dup ({k_}):', 'NG' if got_ else 'OK', '-> as expected' if got_ == exp_ else '-> UNEXPECTED')
        if got_ != exp_:
            bad(f'self-test: notes dup case ({k_}) gave {"NG" if got_ else "OK"}')
if '--self-test-dup-actions' in sys.argv:
    _h = ['## Options / Props', '']
    _cases = [
        ('operations line', 'references/api/m/operations-1.md', _h + ['- IAM actions: `a:X`, `b:Y`, `a:X`'], True),
        ('operation table row', 'references/iam-actions/p.md',
         _h + [OPTAB_HEAD, '|---|---|---|', '| `Op` | not listed | `p:Op`, `c:Z`, `c:Z` |'], True),
        ('table row with differs suffix', 'references/iam-actions/p-2.md',
         _h + [OPTAB_HEAD, '|---|---|---|', '| `Op` | `p` | `p:Op`, `p:Op` (differs by API; see Notes) |'], True),
        ('same action on two rows', 'references/iam-actions/p.md',
         _h + [OPTAB_HEAD, '|---|---|---|', '| `A` | not listed | `p:A`, `p:T` |', '| `B` | not listed | `p:B`, `p:T` |'], False),
        ('operations line without duplicate', 'references/api/m/operations-1.md', _h + ['- IAM actions: `a:X`, `b:Y`'], False),
        ('shapes table with repeated values', 'references/api/m/shapes-1.md',
         _h + ['| `f` | string | no | one of `ON`, `OFF`, `ON` | x |'], False),
        ('description line naming an action twice', 'references/api/m/operations-1.md',
         _h + ['- Needs `a:X` and again `a:X`.', '- IAM actions: `a:X`'], False),
    ]
    for k_, r_, L_, exp_ in _cases:
        got_ = bool(dup_action_problems(r_, '\n'.join(L_)))
        print(f'self-test dup actions ({k_}):', 'NG' if got_ else 'OK', '-> as expected' if got_ == exp_ else '-> UNEXPECTED')
        if got_ != exp_:
            bad(f'self-test: dup actions case ({k_}) gave {"NG" if got_ else "OK"}')
if '--self-test-deprecation' in sys.argv and MODELS:
    # gen100: 合成ページ（operations / shapes）。行あり → OK、行なし・引用の改変・メンバー名の取り違え → NG、非推奨の無い節・行なし → OK
    _org = os.path.join(MODELS, 'models/organizations/service/2016-11-28/organizations-2016-11-28.json')
    _cwl = os.path.join(MODELS, 'models/cloudwatch-logs/service/2014-03-28/cloudwatch-logs-2014-03-28.json')
    _apt = ('- Deprecated: members of the data type `Organization`: the model description of `AvailablePolicyTypes` says "Do '
            'not use. This field is deprecated and doesn\'t provide complete information about the policies in your organization.".')
    _st = ('- Deprecated: members of the data type `Account`: the model description of `Status` says "The Status parameter in the '
           'Account object will be retired on September 9, 2026. Although both the account State and account Status parameters '
           'are currently available in the Organizations APIs (DescribeAccount, ListAccounts, ListAccountsForParent), we '
           'recommend that you update your scripts or other code to use the State parameter instead of Status before September 9, '
           '2026.".')
    _nst = ('- Deprecated: output members of the operation `PutLogEvents`: the model description of `nextSequenceToken` says '
            '"This field has been deprecated.".')
    _tlg = ('- Deprecated: the operation `TagLogGroup` is marked deprecated in the Smithy model (`smithy.api#deprecated`, '
            'message "Please use the generic tagging API TagResource").')
    _ssm = os.path.join(MODELS, 'models/ssm/service/2014-11-06/ssm-2014-11-06.json')
    _swf = glob.glob(os.path.join(MODELS, 'models/swf/service/*/*.json'))[0]
    _ssh = 'references/api/ssm/shapes-3.md'
    _pf = ('- Deprecated: the model description of the data type `ParametersFilter` says "This data type is deprecated. Instead, '
           'use ParameterStringFilter.".')
    _ping = ('- Deprecated: members of the data type `InstanceInformation`: the model description of `PingStatus` says "The '
             'status Inactive has been deprecated and is no longer in use.".')
    # gen124: 自己言及でなく語を含むだけの段落は "- Mentions deprecation:"（末尾の注意書きは検査の対象外、引用だけを見る）
    _tail = ' (no `smithy.api#deprecated` trait; the text may refer to another item or to a status value, so read it for what is deprecated).'
    _ping_m = _ping.replace('- Deprecated:', '- Mentions deprecation:')[:-1] + _tail
    _bdk = os.path.join(MODELS, 'models/bedrock/service/2023-04-20/bedrock-2023-04-20.json')
    _fml = ('- Mentions deprecation: the model description of the data type `FoundationModelLifecycle` says "Details about whether a '
            'model version is available or deprecated."' + _tail)
    _fml_dep = _fml.replace('- Mentions deprecation:', '- Deprecated:')
    _fml_st = ('- Mentions deprecation: members of the data type `FoundationModelLifecycle`: the model description of `status` says '
               '"Specifies whether a model version is available (ACTIVE) or deprecated (LEGACY."'
               + _tail.replace('trait;', 'trait on these members;').replace('the text may', 'each text may'))
    _pin = os.path.join(MODELS, 'models/pinpoint/service/2016-12-01/pinpoint-2016-12-01.json')
    _chid = ('- Deprecated: members of the data type `ChannelResponse`: the model description of `Id` says "(Deprecated) An identifier '
             'for the channel. This property is retained only for backward compatibility.".')
    _chid_m = _chid.replace('- Deprecated:', '- Mentions deprecation:')
    _opn = os.path.join(MODELS, 'models/opensearch/service/2021-01-01/opensearch-2021-01-01.json')
    _atm = ('- Deprecated: the model description of the data type `AutoTuneMaintenanceSchedule` says "This object is deprecated. Use the '
            'domain\'s off-peak window to schedule Auto-Tune optimizations. For migration instructions, see Migrating from Auto-Tune '
            'maintenance windows.".')
    _ath = os.path.join(MODELS, 'models/athena/service/2017-05-18/athena-2017-05-18.json')
    _sce = ('- Mentions deprecation: the model description of the operation `StartCalculationExecution` says "The request syntax '
            'requires the StartCalculationExecutionRequest$CodeBlock parameter or the CalculationConfiguration$CodeBlock parameter, '
            'but not both. Because CalculationConfiguration$CodeBlock is deprecated, use the StartCalculationExecutionRequest$CodeBlock '
            'parameter instead."' + _tail)
    _sce_dep = _sce.replace('- Mentions deprecation:', '- Deprecated:')
    _sce_cc = ('- Deprecated: input members of the operation `StartCalculationExecution`: `CalculationConfiguration` is marked '
               'deprecated in the Smithy model (`smithy.api#deprecated`, message "Structure is deprecated.").')
    _sce_cb = ('- Mentions deprecation: input members of the operation `StartCalculationExecution`: the model description of `CodeBlock` '
               'says "A string that contains the code of the calculation. Use this parameter instead of CalculationConfiguration$CodeBlock, '
               'which is deprecated."' + _tail.replace('trait;', 'trait on these members;').replace('the text may', 'each text may'))
    _pg = lambda secs, notes: '\n'.join(['---', 'source: x', '---', '', '# t', '', '## Options / Props', ''] + [f'### {x}\n' for x in secs]
                                         + ['## Notes', '', '- Source: https://example.invalid'] + notes + ['', '## Related', ''])
    _sh, _op = 'references/api/organizations/shapes-1.md', 'references/api/cloudwatch-logs/operations-2.md'
    for k_, rel_, mf_, b_, exp_ in [
            ('shapes: both lines', _sh, _org, _pg(['Account', 'Organization'], [_st, _apt]), False),
            ('shapes: Organization line missing', _sh, _org, _pg(['Account', 'Organization'], [_st]), True),
            ('shapes: quote altered', _sh, _org, _pg(['Organization'], [_apt.replace('Do not use. ', '')]), True),
            ('shapes: member name swapped', _sh, _org, _pg(['Organization'], [_apt.replace('`AvailablePolicyTypes`', '`Arn`')]), True),
            ('shapes: no deprecation, no line', _sh, _org, _pg(['Root'], []), False),
            ('ops: output member + operation trait lines', _op, _cwl, _pg(['`PutLogEvents`', '`TagLogGroup`'], [_tlg, _nst]), False),
            ('ops: output member line missing', _op, _cwl, _pg(['`PutLogEvents`'], []), True),
            ('ops: operation trait line missing', _op, _cwl, _pg(['`TagLogGroup`'], []), True),
            ('ops: trait message altered', _op, _cwl, _pg(['`TagLogGroup`'], [_tlg.replace('TagResource"', 'Tag"')]), True),
            # gen110: 別の機能・値の非推奨を述べる文（ssm）と、名前が deprecat を含む節の除外（swf DeprecateDomain）
            ('ssm: data type line (ParametersFilter)', _ssh, _ssm, _pg(['ParametersFilter'], [_pf]), False),
            ('ssm: data type line missing (ParametersFilter)', _ssh, _ssm, _pg(['ParametersFilter'], []), True),
            ('ssm: data type line quote altered', _ssh, _ssm, _pg(['ParametersFilter'], [_pf.replace('Instead, use', 'Use')]), True),
            ('ssm: member line (PingStatus)', _ssh, _ssm, _pg(['InstanceInformation'], [_ping_m]), False),
            ('ssm: member line under the Deprecated label (PingStatus)', _ssh, _ssm, _pg(['InstanceInformation'], [_ping]), True),
            ('ssm: member line under both labels (PingStatus)', _ssh, _ssm, _pg(['InstanceInformation'], [_ping, _ping_m]), True),
            ('ssm: member line missing (PingStatus)', _ssh, _ssm, _pg(['InstanceInformation'], []), True),
            # gen124: 語を含むだけ → Mentions、標識 "(Deprecated)" / "This object is deprecated" → Deprecated
            ('bedrock: Mentions line (FoundationModelLifecycle)', 'references/api/bedrock/shapes-2.md', _bdk, _pg(['FoundationModelLifecycle'], [_fml, _fml_st]), False),
            ('bedrock: Deprecated label on a mention-only paragraph', 'references/api/bedrock/shapes-2.md', _bdk, _pg(['FoundationModelLifecycle'], [_fml_dep, _fml_st]), True),
            ('bedrock: Mentions line quote altered', 'references/api/bedrock/shapes-2.md', _bdk, _pg(['FoundationModelLifecycle'], [_fml.replace('available or', 'available and'), _fml_st]), True),
            ('pinpoint: "(Deprecated)" marker keeps the Deprecated label', 'references/api/pinpoint/shapes-1.md', _pin, _pg(['ChannelResponse'], [_chid]), False),
            ('pinpoint: "(Deprecated)" marker under the Mentions label', 'references/api/pinpoint/shapes-1.md', _pin, _pg(['ChannelResponse'], [_chid_m]), True),
            ('opensearch: "This object is deprecated" keeps the Deprecated label', 'references/api/opensearch/shapes-1.md', _opn, _pg(['AutoTuneMaintenanceSchedule'], [_atm]), False),
            ('athena: operation + member lines (StartCalculationExecution)', 'references/api/athena/operations-2.md', _ath, _pg(['`StartCalculationExecution`'], [_sce, _sce_cc, _sce_cb]), False),
            ('athena: operation line under the Deprecated label', 'references/api/athena/operations-2.md', _ath, _pg(['`StartCalculationExecution`'], [_sce_dep, _sce_cc, _sce_cb]), True),
            ('athena: operation Mentions line missing', 'references/api/athena/operations-2.md', _ath, _pg(['`StartCalculationExecution`'], [_sce_cc, _sce_cb]), True),
            ('athena: CodeBlock mention under the Deprecated label', 'references/api/athena/operations-2.md', _ath, _pg(['`StartCalculationExecution`'], [_sce, _sce_cc, _sce_cb.replace('- Mentions deprecation:', '- Deprecated:')]), True),
            ('ssm: LoggingInfo data type line missing', _ssh, _ssm, _pg(['LoggingInfo'], []), True),
            ('swf: operation named Deprecate* needs no line', 'references/api/swf/operations-1.md', _swf, _pg(['`DeprecateDomain`'], []), False)]:
        got_ = bool(dep_problems(rel_, b_, mf_))
        print(f'self-test deprecation ({k_}):', 'NG' if got_ else 'OK', '-> as expected' if got_ == exp_ else '-> UNEXPECTED')
        if got_ != exp_:
            bad(f'self-test: deprecation case ({k_}) gave {"NG" if got_ else "OK"}')
    # gen129: End of support の行（dms の operation、kendra の data type）。行あり → OK、行なし・引用の改変・根拠の無い行・種類違い → NG
    _dms = os.path.join(MODELS, 'models/database-migration-service/service/2016-01-01/database-migration-service-2016-01-01.json')
    _kdr = glob.glob(os.path.join(MODELS, 'models/kendra/service/*/*.json'))[0]
    _dop, _dsh = 'references/api/database-migration-service/operations-2.md', 'references/api/kendra/shapes-1.md'
    _eo = eos_expect(_dms)[('op', 'DescribeFleetAdvisorCollectors')]
    _ed = eos_expect(_kdr)[('dt', 'FsxConfiguration')]
    _eol = lambda w, n, ps: f'- End of support: the model description of the {w} `{n}` says ' + ' and '.join(f'"{x}"' for x in ps) + '.'
    for k_, rel_, mf_, b_, exp_ in [
            ('eos ops: DescribeFleetAdvisorCollectors line', _dop, _dms,
             _pg(['`DescribeFleetAdvisorCollectors`'], [_eol('operation', 'DescribeFleetAdvisorCollectors', _eo)]), False),
            ('eos ops: line missing', _dop, _dms, _pg(['`DescribeFleetAdvisorCollectors`'], []), True),
            ('eos ops: quote altered', _dop, _dms,
             _pg(['`DescribeFleetAdvisorCollectors`'], [_eol('operation', 'DescribeFleetAdvisorCollectors', _eo).replace('End of support notice: ', '')]), True),
            ('eos ops: line for an operation whose description has no notice', _dop, _dms,
             _pg(['`DescribeFleetAdvisorCollectors`', '`DescribeEndpoints`'],
                 [_eol('operation', 'DescribeFleetAdvisorCollectors', _eo), _eol('operation', 'DescribeEndpoints', _eo)]), True),
            ('eos ops: data type wording on an operations page', _dop, _dms,
             _pg(['`DescribeFleetAdvisorCollectors`'], [_eol('data type', 'DescribeFleetAdvisorCollectors', _eo)]), True),
            ('eos ops: operation without a notice needs no line', _dop, _dms, _pg(['`DescribeEndpoints`'], []), False),
            ('eos shapes: FsxConfiguration line', _dsh, _kdr, _pg(['FsxConfiguration'], [_eol('data type', 'FsxConfiguration', _ed)]), False),
            ('eos shapes: line missing', _dsh, _kdr, _pg(['FsxConfiguration'], []), True),
            ('eos shapes: quote altered', _dsh, _kdr, _pg(['FsxConfiguration'], [_eol('data type', 'FsxConfiguration', _ed).replace('Support for', 'Help for')]), True),
            ('eos shapes: line for a data type with no notice', _dsh, _kdr,
             _pg(['FsxConfiguration', 'Principal'], [_eol('data type', 'FsxConfiguration', _ed), _eol('data type', 'Principal', _ed)]), True)]:
        got_ = bool(dep_problems(rel_, b_, mf_))
        print(f'self-test deprecation ({k_}):', 'NG' if got_ else 'OK', '-> as expected' if got_ == exp_ else '-> UNEXPECTED')
        if got_ != exp_:
            bad(f'self-test: deprecation case ({k_}) gave {"NG" if got_ else "OK"}')
if BH_FILE:
    print('botocore removed client methods (handlers.py):', len(BH_TABLE), sorted(BH_TABLE), '| operations pages checked:', bh_n, 'problems', bh_bad)
if '--self-test-botocore-handlers' in sys.argv and MODELS and BH_FILE:
    _lx = os.path.join(MODELS, 'models/lex-runtime-v2/service/2020-08-07/lex-runtime-v2-2020-08-07.json')
    _qb = os.path.join(MODELS, 'models/qbusiness/service/2023-11-27/qbusiness-2023-11-27.json')
    _ln = ('not listed (botocore 1.45.8 removes the client method `start_conversation` (client `lexv2-runtime`); see Notes)')
    _nt = ('- boto3: `StartConversation`: botocore 1.45.8 `botocore/handlers.py` (https://example.invalid) deletes the client method '
           '`start_conversation` when the client class is created (`remove_lex_v2_start_conversation`)')
    _pg = lambda sec, notes: '\n'.join(['## Options / Props', ''] + sec + ['', '## Notes', ''] + notes + ['', '## Related', ''])
    _rp = 'references/api/lex-runtime-v2/operations-1.md'
    _cs = [('lex: not listed + Notes line', _rp, _lx, _pg(['### `StartConversation`', '', f'- boto3: {_ln}'], [_nt]), False),
           ('lex: method still listed', _rp, _lx, _pg(['### `StartConversation`', '', '- boto3: `start_conversation` (client `lexv2-runtime`)'], [_nt]), True),
           ('lex: not listed, Notes line missing', _rp, _lx, _pg(['### `StartConversation`', '', f'- boto3: {_ln}'], []), True),
           ('lex: other operation keeps its method', _rp, _lx, _pg(['### `RecognizeText`', '', '- boto3: `recognize_text` (client `lexv2-runtime`)'], []), False),
           ('lex: removal claimed for another operation', _rp, _lx, _pg(['### `RecognizeText`', '', f'- boto3: {_ln}'], []), True),
           ('qbusiness: Chat still listed', 'references/api/qbusiness/operations-1.md', _qb,
            _pg(['### `Chat`', '', '- boto3: `chat` (client `qbusiness`)'], []), True),
           ('qbusiness: ChatSync keeps its method', 'references/api/qbusiness/operations-1.md', _qb,
            _pg(['### `ChatSync`', '', '- boto3: `chat_sync` (client `qbusiness`)'], []), False)]
    for k_, r_, mf_, b_, exp_ in _cs:
        got_ = bool(bh_page_problems(r_, b_, mf_, BH_TABLE))
        print(f'self-test botocore handlers ({k_}):', 'NG' if got_ else 'OK', '-> as expected' if got_ == exp_ else '-> UNEXPECTED')
        if got_ != exp_:
            bad(f'self-test: botocore handlers case ({k_}) gave {"NG" if got_ else "OK"}')
print('availability notices: pages checked', av_n, 'problems', av_bad)
print('deprecation notes: pages checked', dp_n, 'problems', dp_bad,
      '(scope: --deprecation-pages, %d listed)' % len(DP_PAGES) if DP_PAGES is not None else '(scope: all pages)')
if '--self-test-availability' in sys.argv and MODELS:
    _g = glob.glob(os.path.join(MODELS, 'models/glacier/service/*/*.json'))[0]
    _n = glob.glob(os.path.join(MODELS, 'models/sts/service/*/*.json'))[0]
    _c = glob.glob(os.path.join(MODELS, 'models/cloud9/service/*/*.json'))[0]
    _q = ('Returned if the request was made by a customer with no Amazon Glacier storage. The request is denied as the API '
          'is no longer supported for new customers. Please use Amazon S3 Glacier storage classes instead.')
    _gl = f'- Availability: the model description of the error `NoLongerSupportedException`, which all 33 operations of this model list, says "{_q}".'
    _cl = ('- Availability: the model description of the service `AWSCloud9WorkspaceManagementService` says "Cloud9 is no longer '
           'available to new customers. Existing customers of Cloud9 can continue to use the service as normal. [Learn more"]'
           '(http://aws.amazon.com/blogs/devops/how-to-migrate-from-aws-cloud9-to-aws-ide-toolkits-or-aws-cloudshell/)".')
    _pg = lambda notes: '\n'.join(['## Options / Props', '', 'x', '', '## Notes', ''] + notes + ['- Source: https://example.com/', '', '## Related', ''])
    _rd = lambda notes: '\n'.join(['# t', '', '| Name | Description | Path |', '|---|---|---|', '| `A` | a | [o](o.md) |']
                                   + (['', '## Notes', ''] + notes if notes else []) + [''])
    _cases = [('model text, no line', _pg([]), _g, True),
              ('line present', _pg([_gl]), _g, False),
              ('quote altered', _pg([_gl.replace('no longer supported', 'not supported')]), _g, True),
              ('no model text, no line', _pg([]), _n, False),
              ('line on a model without the text', _pg([_gl]), _n, True),
              ('README without the line', _rd([]), _g, True),
              ('README with the line', _rd([_gl]), _g, False),
              ('service notice with its link', _pg([_cl]), _c, False),
              ('service notice, link dropped', _pg([_cl.replace('](http://aws.amazon.com/blogs/devops/how-to-migrate-from-aws-cloud9-to-aws-ide-toolkits-or-aws-cloudshell/)', ']')]), _c, True)]
    for k_, b_, mf_, exp_ in _cases:
        got_ = bool(avail_problems(b_, mf_))
        print(f'self-test availability ({k_}):', 'NG' if got_ else 'OK', '-> as expected' if got_ == exp_ else '-> UNEXPECTED')
        if got_ != exp_:
            bad(f'self-test: availability case ({k_}) gave {"NG" if got_ else "OK"}')
if IN_ROWS is not None:
    for x_ in iam_notes_row_problems(IN_ROWS, os.path.join(os.path.dirname(os.path.abspath(IAM_NOTES_FILE)), 'errata-src')):
        in_bad += 1
        bad(x_)
    for i_, pre_, _n, _e in IN_ROWS:
        if i_ not in IN_HIT:
            in_bad += 1
            bad(f'iam_notes.tsv:{i_}（prefix {pre_}）はどの iam-actions ページにも当たらない')
    print('iam-actions notes (iam_notes.tsv): rows', len(IN_ROWS), 'pages checked', in_n, 'problems', in_bad)
if '--self-test-iam-notes' in sys.argv:
    _nt = '- End of support: x (https://docs.aws.amazon.com/a/b.html) says "y".'
    _rows = [(2, 'lex', _nt, '')]
    _pg = lambda notes: '\n'.join(['## Options / Props', '', 'x', '', '## Notes', '', '- Source: https://example.invalid'] + notes
                                    + ['- Not published: none.', '', '## Related', ''])
    _fenced = '\n'.join(['## Options / Props', '', 'x', '', '## Notes', '', '- Source: https://example.invalid', '```', _nt, '```', '', '## Related', ''])
    for k_, rel_, b_, exp_ in [
            ('line present', 'references/iam-actions/lex.md', _pg([_nt]), False),
            ('line present on a part page', 'references/iam-actions/lex-2.md', _pg([_nt]), False),
            ('line missing', 'references/iam-actions/lex.md', _pg([]), True),
            ('line altered', 'references/iam-actions/lex.md', _pg([_nt.replace('says', 'said')]), True),
            ('line twice', 'references/iam-actions/lex.md', _pg([_nt, _nt]), True),
            ('line only inside a fence', 'references/iam-actions/lex.md', _fenced, True),
            ('other prefix, no line', 'references/iam-actions/lex-v2.md', _pg([]), False),
            ('other prefix with a hand-written End of support line', 'references/iam-actions/lex-v2.md', _pg([_nt]), True),
            ('not an iam-actions page', 'references/api/lex/operations-1.md', _pg([]), False)]:
        got_ = bool(iam_notes_problems(rel_, b_, _rows))
        print(f'self-test iam notes ({k_}):', 'NG' if got_ else 'OK', '-> as expected' if got_ == exp_ else '-> UNEXPECTED')
        if got_ != exp_:
            bad(f'self-test: iam notes case ({k_}) gave {"NG" if got_ else "OK"}')
    _bad_ev = iam_notes_row_problems([(2, 'lex', '- x https://docs.aws.amazon.com/connect/latest/adminguide/amazon-lex.html', 'https://docs.aws.amazon.com/connect/latest/adminguide/amazon-lex.html => no such sentence')],
                                     os.path.join(os.path.dirname(os.path.abspath(IAM_NOTES_FILE)), 'errata-src') if IAM_NOTES_FILE else '.')
    print('self-test iam notes (evidence not verbatim):', 'NG' if _bad_ev else 'OK', '-> as expected' if (_bad_ev or not IAM_NOTES_FILE) else '-> UNEXPECTED')
    if IAM_NOTES_FILE and not _bad_ev:
        bad('self-test: iam notes evidence case gave OK')
    # gen125: evidence の区切り " => " の欠落・空の引用・空の evidence は、空文字列がどの写しにも含まれるため verbatim の検査を素通りしていた
    _u = 'https://docs.aws.amazon.com/connect/latest/adminguide/amazon-lex.html'
    _src = os.path.join(os.path.dirname(os.path.abspath(IAM_NOTES_FILE)), 'errata-src') if IAM_NOTES_FILE else '.'
    _cases = [('evidence without the " => " separator', _u, True),
              ('evidence with an empty quote', _u + ' => ', True),
              ('evidence with a blank quote', _u + ' =>   ', True),
              ('empty evidence', '', True),
              ('evidence of only a separator', ' ||| ', True)]
    if IN_ROWS:
        _cases.append(('real evidence plus one element without a quote', IN_ROWS[0][3] + ' ||| ' + _u, True))
    for k_, ev_, exp_ in _cases:
        got_ = bool(iam_notes_row_problems([(2, 'lex', '- x ' + _u, ev_)], _src))
        print(f'self-test iam notes ({k_}):', 'NG' if got_ else 'OK', '-> as expected' if got_ == exp_ else '-> UNEXPECTED')
        if got_ != exp_:
            bad(f'self-test: iam notes evidence case ({k_}) gave {"NG" if got_ else "OK"}')
    if IN_ROWS:
        _ok = iam_notes_row_problems([IN_ROWS[0]], _src)
        print('self-test iam notes (the real first row):', 'NG' if _ok else 'OK', '-> as expected' if not _ok else '-> UNEXPECTED')
        if _ok:
            bad('self-test: the real iam_notes.tsv row 1 gave NG')
print('license/attribution checked:', lic_checked, '| count claims checked:', cnt_ok, 'not attributable:', cnt_skip)
print('skills checked:', len(dirs), 'pages:', pages, 'findings:', err)
sys.exit(1 if err else 0)
