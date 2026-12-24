#!/usr/bin/env python3
"""Service Authorization Reference（SAR）の Markdown から、IAM prefix ごとの iam-actions ページを機械生成する。

2026-12-01 改訂（ユーザー決定 6・7、aws-skills-phase0.md「試行前のユーザー決定」）:
- 公開する内容は SAR の Markdown（https://docs.aws.amazon.com/service-authorization/latest/reference/full.md、CC-BY-SA-4.0）
  だけから作る。SAR JSON は読まない（引数にも取らない）。JSON にだけあるもの（action・action × リソース型・リソース型・
  condition key）は sar_json_counts.py が数えた件数（data/not_published.tsv）だけを Notes に書く。名前は書かない。
- 同じ prefix が複数の節（apigateway / elasticloadbalancing / ses 等）に分かれるものは、表を節ごとの #### 小見出しに分けて
  節ごとの値で出す（併合しない。blocks()）。source: と Notes の Source 行にはすべての list_<x>.html ページを書く。
- fence: そのサービス自身の docs のポリシー例を `Snippet taken from <URL>` で借りる（iam_twins.py が選んだ picks.tsv。
  twin の該当行をそのまま写す）。見つからない prefix（iam-no-example.txt）は fence を置かない（aws-* の iam-actions ページ
  に限った免除）。分割したページでは各ページに同じ snippet を置く（各ページが単独で開かれても例があるように）。
  fence を置かないページは Notes に "- No policy example: ..." の行で理由を書く（noex_note()。picks.tsv と同じディレクトリの
  noex.tsv を読む。2026-12-01 コーディネーター指示）。
- ページ分割: 1 ページ 60,000 バイト以内（GCP の gen_machine.py の IAM_PAGE_BYTES と同じ）。超える prefix は
  <prefix>-1.md, <prefix>-2.md, ...。表の行の途中では切らない。

使い方:
  python3 -I gen_iam.py skills <full.md> <sar llms.txt> <picks.tsv> <twin dir> <not_published.tsv> <out root> --all|<prefix>...
  python3 -I gen_iam.py measure <full.md> <sar llms.txt> <picks.tsv> <twin dir> <not_published.tsv> <out tsv>
出力（skills）: <out>/<skill>/references/iam-actions/<prefix>.md（分割時は <prefix>-N.md）と README.md。担当は assign.tsv の
kind=prefix 行。"""
import sys, os, re, csv, collections, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sar_md import parse, parse_sections, unlink  # noqa: E402
from clean_twin import POLICY_WS  # noqa: E402

A = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SAR_DATE = '2026-12-23'      # data/sar_full.md と data/sar_llms.txt の取得日
TWIN_DATE = '2026-12-01'     # data/iam-twins/ の初回取得日。pick の取得日は picks.tsv の retrieved 列（pick_date()）


def pick_date(pick):
    """pick の twin の取得日（2026-12-14、PR #2930 で 2026-12-14 取得の twin を追加）。picks.tsv の retrieved 列
    （iam_twins.py が manifest.tsv から写す）。列が無い・空の行は初回取得日 TWIN_DATE。"""
    d = (pick or {}).get('retrieved') or TWIN_DATE
    if not re.fullmatch(r'\d{4}-\d{2}-\d{2}', d):
        raise SystemExit(f"bad retrieved date in picks.tsv: {d!r}")
    return d
PAGE_BYTES = 60000
FULL_MD_URL = 'https://docs.aws.amazon.com/service-authorization/latest/reference/full.md'


def level(p):
    """（照合用）SAR JSON の Annotations.Properties から access level を作る。measure_sar_md_iam.py が使う。公開物には使わない。"""
    out = []
    if p.get('IsPermissionManagement'):
        out.append('Permissions management')
    if p.get('IsTaggingOnly'):
        out.append('Tagging')
    if p.get('IsWrite'):
        out.append('Write')
    if p.get('IsList'):
        out.append('List')
    return ', '.join(out or ['Read'])


def cell(s):
    # SAR の必須印 `table*` 等の * は強調記号と解釈される（MD037）ので \* にする
    return (s or '').replace('|', '\\|').replace('*', '\\*')


MD_ESC = re.compile(r'\\([!-/:-@\[-`{-~])')


def code(s):
    """インラインコード（2026-12-14、PR #2943 の Codex P0）。SAR の Markdown の \\ エスケープ（`${DomainName}\\+` 等）は
    コードスパンの中では処理されず \\ がそのまま表示されるため、ASCII 記号のエスケープを外してから囲む（CommonMark）。
    ただし GFM の表ではコードスパンの中でも | が列区切りになるため、| だけは \\| にする。"""
    if not s:
        return ''
    t = MD_ESC.sub(r'\1', s).replace('|', '\\|')
    if '`' in t:
        raise SystemExit(f'backtick inside a code span: {s!r}')
    return f'`{t}`'


def slugs(llms):
    m = collections.defaultdict(list)
    for title, prefix, url in re.findall(r'^- \[(.+) \(([^()]+)\)\]\((https://[^)]+/list_[^)]+)\.md\)', open(llms, encoding='utf-8').read(), re.M):
        m[prefix].append((title, url + '.html'))
    return m


def load_np(path):
    np_ = collections.defaultdict(dict)
    for r in csv.DictReader(open(path, encoding='utf-8'), delimiter='\t'):
        np_[(r['scope'], r['name'])][r['metric']] = int(r['count'])
    return np_


def load_picks(path):
    return {r['prefix']: r for r in csv.DictReader(open(path, encoding='utf-8'), delimiter='\t')}


# 2026-12-14（gen68、PR #2980 の Codex P0 / P1、Amazon MQ）: Markdown twin はポリシー例の値を Markdown リンク
# （"[ec2:CreateNetworkInterface](https://docs.aws.amazon.com/...)"）として書くことがある（HTML 版はコード中のリンク）。
# そのまま写すと JSON ポリシーとして無効なので、リンク構文だけを除いてリンクの文字列を残す。リンク先が http(s) の
# `[text](url)` だけを対象にし（括弧を含む他の文字列は触らない）、除いたときは fence の直前に Adapted 行、前置きの
# "verbatim" を外した文、Notes の行を出す。Adapted 行の文は twin の行だけから決まる（verify_twin_snippets.py と
# fence_audit.py が独立に計算し直して照合する）。
MD_LINK = re.compile(r'\[([^\[\]\n]+)\]\(https?://[^\s)]+\)')


def link_adapted(n):
    return (f'Adapted (not in the official docs): the Markdown twin writes {n} value{"s" if n != 1 else ""} in this policy '
            'as Markdown links (`[text](url)`); the link syntax is removed and only the link text is kept, so that the '
            'policy is valid JSON.')


def brace_adapted(n):
    return (f'Adapted (not in the official docs): the Markdown twin wraps {n} placeholder value{"s" if n != 1 else ""} in this '
            'policy in double curly braces (`{{...}}`); the braces are removed and only the values are kept.')


# Markdown twin は HTML 版の置き換え用の値（replaceable）を {{...}} で囲む。同じ行で閉じる組だけを外す（"}}" だけの行は
# JSON の閉じ括弧のことがある: aco-automation）。行をまたぐ組・リンクとの併存は止める（現行の picks.tsv には無い）。
# Adapted 行の文は verify_twin_snippets.py と fence_audit.py が独立に計算し直して照合する。
BRACE = re.compile(r'\{\{([^{}\n]+)\}\}')


# 2026-12-24: 手で選んだ例（iam_twins.py --pinned の入力 pinned.tsv。picks.tsv と同じディレクトリ、無ければ空）。
# label = 例の種類の説明（空なら従来の "a policy example"。identity-based でない例・断片・CLI コマンドの一部はここに書く）、
# lang = fence の言語、strip = 'line-numbers' なら twin が各行の先頭に付けた行番号（" 1. "）だけを除く。
PINNED = {}   # main() で読む
LINE_NO = re.compile(r'^ ?\d{1,3}\. ')


def pin(pick):
    return PINNED.get(pick['prefix'], {})


def number_adapted(n):
    return (f'Adapted (not in the official docs): the Markdown twin numbers the {n} lines of this policy; only the line '
            'numbers are removed.')


def policy_json(pick, body):
    """括弧やリンクを除いた例が JSON として読めることを確かめる（label のある例は断片や CLI コマンドのことがあるので対象外）。"""
    if not pin(pick).get('label'):
        json.loads('\n'.join(body))


def snippet_body(pick, twin_dir):
    """(写す行, 除いた数, 最初の原文, 種類 None | 'link' | 'brace' | 'number')。"""
    if not pick:
        return [], 0, None, None
    L = open(os.path.join(twin_dir, pick['file']), encoding='utf-8').read().split('\n')
    a, b = int(pick['start']), int(pick['end'])
    # 2026-12-11: twin だけに入る "Version":"2012-10-17", 直後の空白列（\t\t \t \t。HTML 版には無い）を clean_twin.py の
    # 規則 3 と同じ正規表現で除く。picks.tsv の twin（data/iam-twins/tw/）は clean_twin.py を通していない生の twin のため、
    # 以前は 10 ページ（cloudformation / dynamodb / iam / s3 等）の fence に空白列が残っていた
    body = [POLICY_WS.sub(r'\1', ln) for ln in L[a - 1:b]]
    if pin(pick).get('strip') == 'line-numbers':
        nos = [LINE_NO.match(ln) for ln in body]
        if not all(nos) or [int(m.group(0).strip()[:-1]) for m in nos] != list(range(1, len(body) + 1)):
            raise SystemExit(f"lines of the snippet of {pick['prefix']} are not numbered 1..{len(body)}")
        body = [LINE_NO.sub('', ln) for ln in body]
        json.loads('\n'.join(body))
        return body, len(body), nos[0].group(0), 'number'
    links = [m.group(0) for ln in body for m in MD_LINK.finditer(ln)]
    braces = [m.group(0) for ln in body for m in BRACE.finditer(ln)]
    if links and braces:
        raise SystemExit(f"both Markdown links and {{{{ }}}} markers in the snippet of {pick['prefix']}")
    if links:
        body = [MD_LINK.sub(r'\1', ln) for ln in body]
        json.loads('\n'.join(body))  # Adapted 行の "valid JSON" を確かめる（失敗すれば生成を止める）
        if any(MD_LINK.search(ln) for ln in body):
            raise SystemExit(f"nested Markdown link left in the snippet of {pick['prefix']}")
        return body, len(links), links[0], 'link'
    if any('{{' in BRACE.sub('', ln) for ln in body):
        raise SystemExit(f"{{{{ marker not closed on its line in the snippet of {pick['prefix']}")
    if braces:
        if any('`' in x for x in braces):
            raise SystemExit(f"backtick inside a {{{{ }}}} marker in the snippet of {pick['prefix']}")
        body = [BRACE.sub(r'\1', ln) for ln in body]
        policy_json(pick, body)
        return body, len(braces), braces[0], 'brace'
    return body, 0, None, None


def snippet(pick, twin_dir):
    if not pick:
        return []
    a, b = int(pick['start']), int(pick['end'])
    body, n, _, kd = snippet_body(pick, twin_dir)
    how = {'link': 'verbatim except for the Markdown link syntax removed as noted below',
           'brace': 'verbatim except for the placeholder braces removed as noted below',
           'number': 'verbatim except for the line numbers removed as noted below'}.get(kd, 'verbatim')
    ad = {'link': link_adapted, 'brace': brace_adapted, 'number': number_adapted}[kd](n) if kd else None
    # 出典はコーディネーター指示どおり docs のページ（.html）。行番号はその Markdown twin（.md）の行で、照合はその twin で行う
    return ([f"Snippet taken from {html_of(pick['url'])} (lines {a}-{b} of its Markdown twin {pick['url']}, retrieved "
             f"{pick_date(pick)}, {how}: {origin_text(pick)}):", '']
            + ([ad, ''] if ad else []) + ['```' + (pin(pick).get('lang') or 'json')] + body + ['```', ''])


def origin_text(pick):
    """picks.tsv の origin（iam_twins.py: own = サービス自身の docs、iam-ug = IAM User Guide、successor = 後継サービスの
    ガイド。successor.tsv の行）に合わせた出典の説明。"""
    if pick.get('origin') == 'successor':
        return (f"a policy example from the {SUCC[pick['prefix']]['successor_guide']}, the guide of the successor service "
                'named by the service\'s own guide (see Notes)')
    return ('a policy example from the IAM User Guide' if pick.get('origin') == 'iam-ug'
            else f"{pin(pick).get('label') or 'a policy example'} from the service's own documentation")


def successor_note(pick):
    """origin successor の Notes の出典行の後半: 自前ガイドの移行の明記（逐語）と、その twin の取得日。"""
    s = SUCC[pick['prefix']]
    return (f"of the {s['successor_guide']}, the guide of the successor service: the service's own guide states the move on "
            f"{html_of(s['statement_url'])} (retrieved {SUCC_DATE[pick['prefix']]} as the Markdown twin {s['statement_url']}): "
            f"\"{s['statement']}\"")


def html_of(twin_url):
    """twin（.md）に対応する docs のページ URL（.html）。"""
    return twin_url[:-3] + '.html' if twin_url.endswith('.md') else twin_url


UNWORKABLE = '[exclude-fences] '   # iam_twins.py の同名の定数と同じ値（noex.tsv excluded_reasons の接頭辞）
NOEXT = {}   # iam_twins.py の noex.tsv（picks.tsv と同じディレクトリ）。main() で読む
SUCC, SUCC_DATE = {}, {}   # iam_twins.py --successor の入力 successor.tsv と statement_url の取得日（manifest.tsv）。main() で読む
UNPUB = {}   # iam_twins.py --unpublished の入力 unpublished.tsv（picks.tsv と同じディレクトリ、無ければ空）。main() で読む


NOEX_TEXT = {}   # 2026-12-24: noex-text.tsv（列 prefix / note。picks.tsv と同じディレクトリ、無ければ空）。確かめたガイドを名指しする文


def load_noex_text(path):
    for i, r in enumerate(csv.DictReader(open(path, encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE), 2):
        if not r['note'].startswith('- No policy example: ') or re.search(r'\]\((?!https?://)', r['note']) or r['prefix'] in NOEX_TEXT:
            raise SystemExit(f'noex-text.tsv:{i}: needs one "- No policy example: " note per prefix, without relative links')
        if r['prefix'] not in NOEXT:
            raise SystemExit(f"noex-text.tsv:{i}: {r['prefix']} is not in noex.tsv")
        NOEX_TEXT[r['prefix']] = r['note']


def noex_note(p):
    """fence を置かない prefix の Notes 行（2026-12-01 コーディネーター指示: 理由を英語で、場合ごとに事実どおり書く）。
    理由は iam_twins.py pick が noex.tsv に書いた kind（none / unreachable / unpublished / no-link / gated / excluded）で決まる。
    noex.tsv に無い prefix は止める（fence も理由も無いページを出さない。check_skills.py も同じ条件で NG にする）。"""
    r = NOEXT.get(p)
    if r is None:
        raise SystemExit(f'{p}: no policy example and no row in noex.tsv')
    if p in NOEX_TEXT:
        return NOEX_TEXT[p]
    act = f'a JSON policy example whose `Action` or `NotAction` names `{p}:`'
    ug = f"{r['iamug_pages']} pages of the IAM User Guide"
    if r['kind'] == 'none':
        # gen86: own の twin に初回取得日以外のもの（links-extra.tsv で後から取得したページ）があれば、その日付を書く
        # （noex.tsv の own_retrieved 列。列が無い・空・初回取得日だけなら従来の文のまま）
        od = sorted({d or TWIN_DATE for d in (r.get('own_retrieved') or '').split()} or {TWIN_DATE})
        if od != [TWIN_DATE]:
            return (f"- No policy example: none of the searched AWS documentation pages ({r['own_pages']} page(s) of the "
                    f"service's own guide, Markdown twins retrieved {' and '.join(od)}, and {ug}, Markdown twins retrieved "
                    f"{TWIN_DATE}) contains {act}.")
        return (f"- No policy example: none of the searched AWS documentation pages ({r['own_pages']} page(s) of the "
                f"service's own guide and {ug}, Markdown twins retrieved {TWIN_DATE}) contains {act}.")
    if r['kind'] == 'unreachable':
        return (f'- No policy example: the IAM page of the service\'s own guide linked from the Service Authorization '
                f'Reference could not be retrieved as a Markdown twin, and none of the {ug} searched (Markdown twins '
                f'retrieved {TWIN_DATE}) contains {act}.')
    if r['kind'] == 'unpublished':
        # gen83: サービス自身のガイドが公開されなくなった prefix（iam_twins.py --unpublished、picks.tsv と同じディレクトリの
        # unpublished.tsv）。取得の失敗ではなく、確かめた URL がすべて HTTP 404 であることを書く
        u = UNPUB[p]
        if (u.get('wording') or 'retired') == 'not-found':
            # gen86: 公開をやめたと確かめられない prefix（SAR のリンク先が 404 で、ガイドの索引・目次も 404）。
            # 「公開されなくなった」とは書かず、確かめた事実だけを書く
            return (f"- No policy example: the service's own guide is not published at the address that the Service "
                    f"Authorization Reference links: that IAM page ({u['guide_url']}), its Markdown twin, the guide's index "
                    f"and its table of contents all return HTTP 404 (checked {u['checked']}), so no page of the service's "
                    f"own guide could be searched; none of the {ug} searched (Markdown twins retrieved {TWIN_DATE}) "
                    f"contains {act}.")
        if (u.get('wording') or 'retired') != 'retired':
            raise SystemExit(f"{p}: unknown wording {u.get('wording')!r} in unpublished.tsv")
        return (f"- No policy example: the service's own guide is no longer published: the IAM page that the Service "
                f"Authorization Reference links ({u['guide_url']}), its Markdown twin, the guide's index and its table of "
                f"contents all return HTTP 404 (checked {u['checked']}), so no page of the service's own guide exists to "
                f"search; none of the {ug} searched (Markdown twins retrieved {TWIN_DATE}) contains {act}.")
    if r['kind'] == 'no-link':
        return (f'- No policy example: the Service Authorization Reference links no IAM page of the service\'s own guide, '
                f'and none of the {ug} searched (Markdown twins retrieved {TWIN_DATE}) contains {act}.')
    if r['kind'] == 'gated':
        return (f"- No policy example: the {r['gated']} policy example(s) naming `{p}:` found in the AWS documentation "
                'contain values that look like credentials (matched by the secret-pattern check of this repository and '
                'neither a documented AWS example credential nor marked `EXAMPLE`), so none is shown.')
    if r['kind'] == 'excluded':
        urls = ', '.join(html_of(u) for u in r['excluded_urls'].split())
        reasons = r['excluded_reasons'].split(' | ')
        flagged = [x for x in reasons if not x.startswith(UNWORKABLE)]
        if not flagged:
            # gen130: exclude-fences.tsv で除いた例（公式の例が SAR と合わず動かない）だけが残らなかった prefix。ページの
            # 警告ではないので "the page says" とは書かない。reason 末尾の作業用の注記（"(gen112 inspection)"）は書かない
            why = re.sub(r'\s*\(gen\d+ inspection\)\s*$', '', reasons[0][len(UNWORKABLE):])
            one = r['excluded'] == '1'
            return (f"- No policy example: the {'only example' if one else 'examples'} found in the AWS documentation ({urls}) "
                    f"{'was' if one else 'were'} left out because {'it does' if one else 'they do'} not work as written: "
                    f"{why}. No example is shown.")
        why = flagged[0]
        return (f'- No policy example: the only examples found in the AWS documentation ({urls}) illustrate policies '
                f'that are flagged as problematic (the page says: "{why}"), so none is shown.')
    raise SystemExit(f'{p}: unknown kind {r["kind"]} in noex.tsv')


def np_note(p, np_):
    c = np_.get(('prefix', p), {})
    parts = []
    for k, lab in (('json_only_actions', 'actions'), ('action_resource_pairs', 'action/resource-type pairs'),
                   ('resource_types', 'resource types'), ('condition_keys', 'condition keys')):
        if c.get(k):
            parts.append(f'{c[k]} {lab}')
    if not parts:
        return ('- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, '
                'not published) lists nothing for this prefix that the documentation page lacks.')
    return ('- Not published: the Service Authorization Reference JSON lists ' + ', '.join(parts) + ' for this prefix '
            'that the documentation page does not list. They are not on this page: the JSON states no license, so it '
            'is used only for a local cross-check (counts only).')


SAR_BASE = 'https://docs.aws.amazon.com/service-authorization/latest/reference/'


def blocks(p, m, secs=None):
    """表の行の単位 (H, 行) を返す。H = (### 見出し, #### 見出し | None, 表の前の行)。
    secs（sar_md.parse_sections の 2 節以上）があれば、各表を節ごとの #### 小見出しに分け、行は節ごとの値で出す
    （同名の action 等は節ごとに 1 行。併合しない）。### の見出しは check_skills.py の件数照合が名前で引くので変えない。"""
    if secs and len(secs) > 1:
        def sub(ti, an):
            return (f'#### {ti} (`{an}`)', [f'Section of the Service Authorization Reference: {SAR_BASE}{an}.html', ''])
        out = []
        for k in range(4):
            for ti, an, s in secs:
                h4, pre = sub(ti, an)
                out += [((h3, h4, pre + hdr), row) for (h3, _, hdr), row in _blocks(p, s) if h3 == HEADS[k]]
        return out
    return _blocks(p, m)


HEADS = ('### Actions', '### Resource types', '### Condition keys', '### API operations and the actions they authorize')


def _blocks(p, m):
    out = []
    H = (HEADS[0], None, ['| Action | Description | Access level | Resource types (*required) | Condition keys |',
                          '|---|---|---|---|---|'])
    for an, a in m['actions'].items():
        sc = a.get('scenarios')
        # gen105（PR #3317 の P1、devicefarm:ScheduleRun）: SCENARIO の行を持つ action は、SAR の表の行のとおり、SCENARIO 以外の行の
        # 集計 1 行と、シナリオごとの行（Action と Access level のセルは空 = 上の行の続き）に分ける。1 つの表の単位（改行入りの
        # 文字列）なのでページ分割で離れない。行頭が "| `" の行は action ごとに 1 行のまま（件数照合は変わらない）
        d_, rl_, cl_ = ((a['base_description'], a['base_resource_list'], a['base_condkey_list']) if sc else
                        (a['description'], a['resource_list'], a['condkey_list']))
        row = (f"| {code(f'{p}:{an}')} | {cell(d_) or 'not listed'} | {cell(a['access']) or 'not listed'} | "
               f"{cell(', '.join(rl_)) or 'not listed'} | "
               f"{', '.join(code(x) for x in cl_) or 'not listed'} |")
        for sd, srl, scl in sc or []:
            row += (f"\n|  | {cell(sd)} |  | {cell(', '.join(srl)) or 'not listed'} | "
                    f"{', '.join(code(x) for x in scl) or 'not listed'} |")
        out.append((H, row))
    H = (HEADS[1], None, ['| Resource type | ARN | Condition keys |', '|---|---|---|'])
    for rn, r in m['resources'].items():
        arns = [x.strip() for x in unlink(r['arn']).split('<br />') if x.strip()]
        arns = [y for x in arns for y in x.split('<br>') if y]
        out.append((H, f"| {code(rn)} | {'<br>'.join(code(x.strip('`')) for x in arns) or 'not listed'} | "
                       f"{', '.join(code(x) for x in r['condkey_list']) or 'not listed'} |"))
    H = (HEADS[2], None, ['| Condition key | Description | Type |', '|---|---|---|'])
    for cn, c in m['condkeys'].items():
        out.append((H, f"| {code(cn)} | {cell(c['description']) or 'not listed'} | {cell(c['type']) or 'not listed'} |"))
    H = (HEADS[3], None, ['| Operation | SDK client | IAM actions |', '|---|---|---|'])
    for op, sdk, acts in m['opitems']:
        out.append((H, f"| {code(op)} | {', '.join(code(x) for x in sdk) or 'not listed'} | {op_cell(p, op, sdk, acts)} |"))
    return out


def head_lines(h):
    """新しい表の単位の前に置く行（ページ分割の見積もり用。単一節では従来の [### 見出し, '', 表の見出し行] と同じ）。"""
    return [h[0], ''] + ([h[1], ''] if h[1] else []) + h[2]


def op_cell(p, op, sdk, acts):
    """operation 表の IAM actions のセル（2026-12-03、#1826 の Codex P1）。節の項目が別 API の同名 operation の action を
    畳んでいる行（gen_ops.py の md_ops.refine が <out>.refined.tsv に書いた行）は、項目が 1 つのモデルにしか割り当たらなければ
    検証後の対応（API reference ページと同じ。action 表のリンクで決めたもの）に置き換え、何も残らなければ "not listed"。
    複数のモデルに割り当たり、モデルごとに対応が違う項目は節のとおり写し、行に "differs by API; see Notes" を付ける。"""
    def _j(lst):
        # gen98（PR #3290 の Codex P2）: 節の項目が同じ action を 2 回挙げることがある（bcm-data-exports の CreateExport の
        # cur:PutReportDefinition、kinesis の ReceiveQueueRecords）。セルは最初の出現順で 1 回ずつ（md_ops.opmap と同じ）
        return ', '.join(code(x) for x in dict.fromkeys(lst)) or 'not listed'
    k = (op, ','.join(sdk) or '-')
    r = REF_ITEMS.get(p, {}).get(k)
    ad = ADD_ITEMS.get(p, {}).get(k)
    if r is not None and ad is not None:
        raise SystemExit(f'row in both refined.tsv and added.tsv: {p} {k}')
    if ad is not None:
        per = added_per_model(acts, ad)
        if per is None:
            return _j(acts) + ' (differs by API; see Notes)'
        return _j(per)
    if r is None:
        return _j(acts)
    models, shown = r
    if len(models) == 1 and models[0] in shown:
        return _j(shown[models[0]])
    return _j(acts) + ' (differs by API; see Notes)'


def added_per_model(acts, ad):
    """added.tsv の行で表示する action（節の action の後に足した同名 action。gen_ops.py の API ページと同じ並び）。
    項目が割り当たる全モデルで同じ並びならそれ、違えば None（differs by API）。"""
    models, sh = ad
    lists = {tuple(list(acts) + [a for a, _u in sh.get(mid, []) if a not in acts]) for mid in models}
    return list(next(iter(lists))) if len(lists) == 1 else None


def gen(p, m, pages, pick, twin_dir, np_, secs=None):
    """prefix p のページ（分割時は複数）を [(ファイル名, 行のリスト)] で返す。"""
    title = ' / '.join(dict.fromkeys(m['titles']))
    src = pages[0][1] if pages else FULL_MD_URL
    snip = snippet(pick, twin_dir)

    def head(i, n):
        return ['---', f'source: {src}', '---', '',
                f"# {title} IAM actions, resources and condition keys (`{p}`)" + (f' (part {i}/{n})' if n > 1 else ''), '',
                '## Signature / Usage', '',
                f"Use `{p}:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource "
                f"types, condition keys and API operations of `{p}` from the Service Authorization Reference."
                + (f' This prefix is split into {n} pages; each page continues the tables of the previous one.' if n > 1 else ''),
                ''] + snip + ['## Options / Props', '']

    # 2026-12-03（#1826 の Codex P1）: 検証後の対応で足した別 prefix の action（s3 の節の s3control の行の s3-outposts:*）は、
    # その prefix の節（list_s3-outposts.html）から来るので出典に足す（gen_ops.py の OPPREF と同じ扱い）
    extra = []
    for op, sdk, acts in m['opitems']:
        r = REF_ITEMS.get(p, {}).get((op, ','.join(sdk) or '-'))
        if r and len(r[0]) == 1 and r[0][0] in r[1]:
            for a in r[1][r[0][0]]:
                q = a.partition(':')[0]
                if a not in acts and q != p and q not in extra:
                    extra.append(q)
        ad = ADD_ITEMS.get(p, {}).get((op, ','.join(sdk) or '-'))
        for a in (added_per_model(acts, ad) or []) if ad else []:
            q = a.partition(':')[0]
            if a not in acts and q != p and q not in extra:
                extra.append(q)
    srcs = ', '.join([u for _, u in pages] + [u for q in sorted(extra) for _, u in SL.get(q, [])]) or FULL_MD_URL
    tail = ['## Notes', '',
            f'- Source: {srcs} (Service Authorization Reference, retrieved {SAR_DATE} as the Markdown twin {FULL_MD_URL}; '
            'CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the '
            'operation-to-action mapping are as written there'
            + (', except the rows of "API operations and the actions they authorize" named under "Checked against the '
               'actions table" below' if REF_ITEMS.get(p) and not ADD_ITEMS.get(p) else '')
            + (', except the rows of "API operations and the actions they authorize" named under "Added from the '
               'actions table" below' if ADD_ITEMS.get(p) and not REF_ITEMS.get(p) else '')
            + (', except the rows of "API operations and the actions they authorize" named under "Checked against the '
               'actions table" and "Added from the actions table" below' if ADD_ITEMS.get(p) and REF_ITEMS.get(p) else '')
            + '. "not listed" means the documentation has no value.']
    if pick:
        _, nl, first, kd = snippet_body(pick, twin_dir)
        tail.append(f"- Source: {html_of(pick['url'])} (retrieved {pick_date(pick)} as the Markdown twin {pick['url']}). "
                    'The policy example in Signature / Usage ' + (f"({pin(pick)['label'].rstrip(',')}) " if pin(pick).get('label') else '')
                    + 'is copied from this page '
                    + ('of the IAM User Guide' if pick.get('origin') == 'iam-ug' else successor_note(pick)
                       if pick.get('origin') == 'successor' else 'of the service\'s own documentation')
                    + (' with the change described in the next line' if nl else '')
                    + ' (code in the AWS documentation: MIT-0).')
        if kd == 'link':
            tail.append(f"- Adapted from the official docs: in lines {pick['start']}-{pick['end']} the Markdown twin writes {nl} "
                        f"value{'s' if nl != 1 else ''} of the policy example as Markdown links (for example `{first}`); only "
                        'the link syntax was removed, leaving the link text unchanged, so that the policy is valid JSON.')
        elif kd == 'brace':
            tail.append(f"- Adapted from the official docs: in lines {pick['start']}-{pick['end']} the Markdown twin wraps {nl} "
                        f"placeholder value{'s' if nl != 1 else ''} of the policy example in double curly braces (for example "
                        f"`{first}`); only the braces were removed, leaving the values unchanged.")
        elif kd == 'number':
            tail.append(f"- Adapted from the official docs: in lines {pick['start']}-{pick['end']} the Markdown twin starts each "
                        f"line of the policy example with a line number (for example `{first.strip()}`); only the line numbers "
                        'were removed.')
    else:
        tail.append(noex_note(p))
    if secs and len(secs) > 1:
        tail.append(f'- The documentation lists this prefix in {len(secs)} sections (separate pages of the Service '
                    'Authorization Reference). This page does not merge them: each table has one sub-table per section, '
                    'headed by the section title and followed by the URL of its page, so an action, resource type or '
                    'condition key that appears in several sections has one row per section with that section\'s own '
                    'description, access level, resource types and condition keys.')
    elif len(m['titles']) > 1:
        raise SystemExit(f'{p}: several SAR sections but no per-section data')
    for r_ in IAM_NOTES:
        if r_['prefix'] == p:
            r_['_used'] = True
            tail.append(r_['note'])
    tail.append(np_note(p, np_))
    if REF_ITEMS.get(p):
        # 2026-12-03（#1826 の Codex P1）: 節の項目が別 API の同名 operation の action を畳んでいる行は、表で検証後の対応を
        # 出す（op_cell）。以前は表を節のとおり写して Notes で説明するだけで、s3control の CreateBucket に s3:CreateBucket が
        # 載っていた（API reference の s3-control ページでは s3-outposts:CreateBucket）
        def _row(op, sdk):
            return f'`{op}` (SDK client {", ".join(f"`{x}`" for x in sdk.split(",")) if sdk != "-" else "not listed"})'
        one = [(op, sdk) for (op, sdk), (ms, sh) in REF_ITEMS[p].items() if len(ms) == 1 and ms[0] in sh]
        multi = [(op, sdk, ms, sh) for (op, sdk), (ms, sh) in REF_ITEMS[p].items() if not (len(ms) == 1 and ms[0] in sh)]
        if one:
            tail.append('- Checked against the actions table: the "API operations defined by" entry of the reference lists '
                        'same-named operations of several APIs under one item. For the rows of '
                        + ', '.join(_row(op, sdk) for op, sdk in one) + ', the entry lists actions whose own entries in the '
                        'actions table link to an operation of another API. Those actions are left out of these '
                        'rows, the other actions of the entry are kept, and actions whose entries in the actions table link '
                        'to this API\'s operation are added (the same mapping as the API reference pages generated from the '
                        'service models). "not listed" in these rows means that no action remains.')
            # gen97（PR #3280、Lex V1 StartImport / DeleteBot）: 同じ prefix の別の節の action 表にだけある action（リンクが
            # operation ページでないもの）も外れている（md_ops.refine の UNATTR）。節ごとの表から同じ判定で名前を出す
            from op_links import link_of
            un = []
            for op, sdk in one:
                ms, sh = REF_ITEMS[p][(op, sdk)]
                for t_, an_, s_ in (secs or []):
                    for o_, sdk_, acts_ in s_['opitems']:
                        if o_ != op or (','.join(sdk_) or '-') != sdk:
                            continue
                        for a in acts_:
                            pa, _, na = a.partition(':')
                            if (pa != p or a in sh[ms[0]] or na in s_['actions']
                                    or any(link_of(u) for u in m['actions'].get(na, {}).get('doc_urls', []))):
                                continue
                            oth = [t2 for t2, an2, s2 in secs if an2 != an_ and na in s2['actions']]
                            if oth:
                                un.append((op, a, t_, oth))
            if un:
                tail.append('- Also left out of these rows: actions of such an entry that have no entry in the actions table of '
                            'the section that lists the operation and are defined only in the actions table of another '
                            'section of this prefix, so they cannot be attributed to this API: '
                            + '; '.join(f'`{op}` (section {t_}): `{a}` (defined only in {" / ".join(oth)})'
                                        for op, a, t_, oth in un) + '.')
        if multi:
            parts = []
            for op, sdk, ms, sh in multi:
                per = '; '.join(f"`{mid}`: {', '.join(code(a) for a in sh[mid]) or 'not listed'}" for mid in ms if mid in sh)
                rest = [f'`{mid}`' for mid in ms if mid not in sh]
                parts.append(f"{_row(op, sdk)} applies to the APIs {', '.join(f'`{x}`' for x in ms)}; checked mapping: {per}"
                             + (f"; {', '.join(rest)}: as written" if rest else ''))
            tail.append('- Checked against the actions table: the rows marked "differs by API" are copied as written because '
                        'the entry applies to several APIs whose actions differ; the actions table links some of the listed '
                        'actions to an operation of another API. ' + ' | '.join(parts) + '. The API reference '
                        'pages generated from the service models show the checked mapping for each API.')
    tail += added_notes(p, m)
    tail += added_drop_notes(p, m)
    if NO_ITEM.get(p):
        k = len(NO_ITEM[p])
        tail.append(f'- API operations without an entry: the "API operations defined by" section of the reference has '
                    f'{len(m["opitems"])} entr{"y" if len(m["opitems"]) == 1 else "ies"} for this prefix (the rows of "API '
                    f'operations and the actions they authorize"). For {k} further operation{"s" if k != 1 else ""} of '
                    'the service API, the actions table links a same-named action to the operation\'s API Reference page; '
                    'the section has no entry for them, so they have no row here. The API reference pages generated from '
                    'the service models show those actions on the operation\'s `IAM actions` line.')
    units = blocks(p, m, secs)
    over = len('\n'.join(head(9, 9) + tail).encode()) + 200
    parts, cur, size = [], [], 0
    for h, row in units:
        c = len(row.encode()) + 1 + (len('\n'.join(head_lines(h)).encode()) + 3 if not cur or cur[-1][0] != h else 0)
        if cur and size + c + over > PAGE_BYTES:
            parts.append(cur); cur, size = [], 0
            c = len(row.encode()) + 1 + len('\n'.join(head_lines(h)).encode()) + 3
        cur.append((h, row)); size += c
    if cur or not parts:
        parts.append(cur)
    n = len(parts)
    out = []
    for i, pu in enumerate(parts, 1):
        L = head(i, n)
        prev = parts[i - 2][-1][0] if i > 1 and parts[i - 2] else None  # 前のページの最後の節（続きなら (continued)）
        first = True
        for h, row in pu:
            if first or h != prev:
                if not first:
                    L.append('')
                if first or h[0] != prev[0]:
                    L += [h[0] + (' (continued)' if first and prev and h[0] == prev[0] else ''), '']
                if h[1]:
                    L += [h[1] + (' (continued)' if first and h == prev else ''), '']
                L += h[2]
                prev, first = h, False
            L.append(row)
        L.append('')
        # gen105: シナリオの行（Action セルが空の行）があるページだけ、その読み方を SAR の Source 行の次に 1 行足す
        sc_note = ['- A row with an empty Action cell continues the action above it: SCENARIO rows of the Service '
                   'Authorization Reference (no Access level of their own).'] if any('\n|  |' in r_ for _, r_ in pu) else []
        L += tail[:3] + sc_note + tail[3:]
        if n > 1:
            others = ', '.join(f'[{p}-{k}.md]({p}-{k}.md)' for k in range(1, n + 1) if k != i)
            L.append(f'- Other parts of this prefix: {others}.')
        L += ['', '## Related', '', '- [README](README.md)', '']
        out.append((f'{p}.md' if n == 1 else f'{p}-{i}.md', L))
    return out


def added_notes(p, m):
    """added.tsv の行の Notes（gen_ops.py の API ページの "Added from the actions table" と同じ根拠）。"""
    def _row(op, sdk):
        return f'`{op}` (SDK client {", ".join(f"`{x}`" for x in sdk.split(",")) if sdk != "-" else "not listed"})'

    def _lst(lst):
        return ', '.join(f'`{a}` (linked to {u})' for a, u in dict.fromkeys(lst))
    acts_of = {(op, ','.join(sdk) or '-'): acts for op, sdk, acts in m['opitems']}
    rows = [(op, sdk, ms, sh) for (op, sdk), (ms, sh) in sorted(ADD_ITEMS.get(p, {}).items())]
    miss = [(op, sdk) for op, sdk, _ms, _sh in rows if (op, sdk) not in acts_of]
    if miss:
        raise SystemExit(f'added.tsv rows without a row in the table of {p}: {miss}')
    one = [r for r in rows if added_per_model(acts_of[r[:2]], r[2:]) is not None]
    multi = [r for r in rows if added_per_model(acts_of[r[:2]], r[2:]) is None]
    out = []
    if one:
        out.append('- Added from the actions table: the "API operations defined by" entry of the reference does not list '
                   'the following actions for these rows, but their own entries in the actions table link to the '
                   'operation\'s API Reference page, so they are added to the row (the same mapping as the API reference '
                   'pages generated from the service models). ' + ' | '.join(
                       f"{_row(op, sdk)}: {_lst([x for mid in ms for x in sh.get(mid, [])])}" for op, sdk, ms, sh in one)
                   + '.')
    if multi:
        parts = []
        for op, sdk, ms, sh in multi:
            per = '; '.join(f"`{mid}`: {_lst(sh[mid]) if mid in sh else 'none'}" for mid in ms)
            parts.append(f"{_row(op, sdk)} applies to the APIs {', '.join(f'`{x}`' for x in ms)}; added: {per}")
        out.append('- Added from the actions table: the rows marked "differs by API" are copied as written because the '
                   'entry applies to several APIs and the actions table links the following same-named actions to the '
                   'API Reference page of only some of them. ' + ' | '.join(parts) + '. The API reference pages generated '
                   'from the service models show the added actions for each API.')
    return out


# gen85: SAR prefix -> [<added>.added_drop.tsv の行]（gen_ops.py が data/added_drop.tsv で足さなかった同名 action）
ADD_DROP_ROWS = collections.defaultdict(list)
ADD_DROP_SRC = {}   # (モデル, 外した action の prefix) -> data/added_drop.tsv の行


def added_drop_notes(p, m):
    rows = ADD_DROP_ROWS.get(p, [])
    if not rows:
        return []
    acts_of = {(op, ','.join(sdk) or '-') for op, sdk, _a in m['opitems']}
    miss = [(r['operation'], r['sdk_client']) for r in rows if (r['operation'], r['sdk_client']) not in acts_of]
    if miss:
        raise SystemExit(f'added_drop rows without a row in the table of {p}: {miss}')
    parts, src = [], None
    for r in rows:
        lst = [tuple(x.split('|', 1)) for x in r['dropped'].split(';')]
        src = src or ADD_DROP_SRC[(r['model'], lst[0][0].partition(':')[0])]
        sdk = ', '.join(f'`{x}`' for x in r['sdk_client'].split(',')) if r['sdk_client'] != '-' else 'not listed'
        parts.append(f"`{r['operation']}` (SDK client {sdk}): " + ', '.join(f'`{a}` (linked to {u})' for a, u in lst))
    return ['- Not added from the actions table: the actions table links the following actions to the operation\'s API '
            'Reference page, but they are not permissions for this API, so the rows do not show them (the same mapping as '
            'the API reference pages generated from the service models). ' + ' | '.join(parts)
            + f'. The {src["guide"]} ({src["url"]}, retrieved {src["retrieved"]}) states "{src["quote"]}"; {src["comment"]}.']


# SAR prefix -> {(operation, SDK client): ([項目が割り当たるモデル], {モデル: [(足す同名 action, リンク)]})}（--added <tsv>）
ADD_ITEMS = collections.defaultdict(dict)
# SAR prefix -> {(operation, SDK client): ([項目が割り当たるモデル], {検証で変わったモデル: [載せる action]})}（--refined <tsv>）
REF_ITEMS = collections.defaultdict(dict)
SL = {}                                   # SAR prefix -> [(題名, 節の URL)]（main() の slugs(llms)）
# SAR prefix -> {(モデル, operation)}: 節に項目が無く、action 表のリンクだけで対応が決まる operation（added.tsv の sdk_client '!'）
NO_ITEM = collections.defaultdict(set)


# 2026-12-17（gen84）: data/sar_fixes.tsv（列 prefix / old / new / note）。Service Authorization Reference の表の誤りを wave 1 の
# PR（#1786 = iam の assumed-role / federated-user の ARN の `iam` を `sts` に）で main を手で直したものを生成器へ移した。
# old はその prefix のページの行にちょうど 1 回現れること（0 回・2 回以上は止める。使われない行も止める）。new に置き換え、
# Notes の Source / Adapted の行の後に note（verbatim）を置き、SAR の Source 行に訂正の例外を書き添える。
SAR_FIXES = []


def load_sar_fixes():
    path = os.path.join(A, 'data', 'sar_fixes.tsv')
    if os.path.exists(path):
        for i, r in enumerate(csv.DictReader(open(path, encoding='utf-8'), delimiter='\t'), 2):
            if not (r['prefix'] and r['old'] and r['new'] and r['note'].startswith('- Corrected from the source: ')):
                raise SystemExit(f'sar_fixes.tsv:{i}: needs prefix, old, new and a note starting with "- Corrected from the source: "')
            r['_line'] = i
            SAR_FIXES.append(r)


# 2026-12-21（gen123、PR #3397 の Codex P1 = Lex V1 のサポート終了情報が iam-actions/lex.md に無い）: data/iam_notes.tsv（列 prefix /
# note / evidence）。prefix のページ（分割時は全パート）の ## Notes に、"- Not published:" の行の前へ note を 1 行置く。note は
# "- " で始まる 1 行の英語。evidence（` ||| ` 区切りの `<url> => <文字列>`）は gen_ops.py の data/model_notes.tsv と同じ規則: url は
# docs.aws.amazon.com で note に含まれ、data/errata-src/ に保存した写しがあり、文字列がその写しに verbatim で在る（確かめられなければ
# 止める）。どの prefix のページにも当たらない行も止める（全件生成のとき）。
IAM_NOTES = []


def _iam_twin_path(url):
    rel = re.sub(r'\.html$', '.md', url.split('https://docs.aws.amazon.com/', 1)[-1].split('#')[0])
    return os.path.join(A, 'data', 'errata-src', rel.replace('/', '__'))


def load_iam_notes():
    path = os.path.join(A, 'data', 'iam_notes.tsv')
    if not os.path.exists(path):
        return
    norm = lambda s: re.sub(r'\s+', ' ', s).strip()
    for i, r in enumerate(csv.DictReader(open(path, encoding='utf-8'), delimiter='\t'), 2):
        r['_line'] = i
        if not r['prefix'] or not r['note'].startswith('- ') or '\n' in r['note']:
            raise SystemExit(f'iam_notes.tsv:{i}: needs a prefix and a one-line note starting with "- "')
        if re.search(r'\]\((?!https?://)', r['note']):
            raise SystemExit(f'iam_notes.tsv:{i}: note must not contain relative links')
        evs = [x for x in r['evidence'].split(' ||| ') if x.strip()]
        if not evs:
            raise SystemExit(f'iam_notes.tsv:{i}: evidence is empty (needs one or more "url => quote")')
        for ev in evs:
            url, sep, q = ev.partition(' => ')
            # gen125: 区切りの欠落と空の引用は、空文字列がどの写しにも含まれるため verbatim の検査を素通りしていた
            if not sep or not norm(q):
                raise SystemExit(f'iam_notes.tsv:{i}: evidence needs " => " followed by a quote: {ev.strip()[:60]}')
            src = _iam_twin_path(url.strip())
            if not url.startswith('https://docs.aws.amazon.com/') or url.strip() not in r['note']:
                raise SystemExit(f'iam_notes.tsv:{i}: evidence url must be a docs.aws.amazon.com URL named in the note: {url}')
            if not os.path.exists(src):
                raise SystemExit(f'iam_notes.tsv:{i}: no saved copy of {url} ({os.path.basename(src)})')
            if norm(q) not in norm(open(src, encoding='utf-8').read()):
                raise SystemExit(f'iam_notes.tsv:{i}: evidence not verbatim in {os.path.basename(src)}: {q[:60]}')
        IAM_NOTES.append(r)


def check_iam_notes_used():
    unused = [r['_line'] for r in IAM_NOTES if not r.get('_used')]
    if unused:
        raise SystemExit(f'iam_notes.tsv lines did not match any page: {unused}')


def apply_sar_fixes(p, res):
    rows = [r for r in SAR_FIXES if r['prefix'] == p]
    if not rows:
        return res
    for r in rows:
        hits = [(k, j) for k, (_, L) in enumerate(res) for j, l in enumerate(L) if r['old'] in l]
        if len(hits) != 1 or res[hits[0][0]][1][hits[0][1]].count(r['old']) != 1:
            raise SystemExit(f'sar_fixes.tsv:{r["_line"]}: old occurs {len(hits)} time(s) in the lines of {p} (need exactly 1)')
        k, j = hits[0]
        res[k][1][j] = res[k][1][j].replace(r['old'], r['new'])
        r['_used'] = True
    notes = list(dict.fromkeys(r['note'] for r in rows))
    tail = '. "not listed" means the documentation has no value.'
    for _, L in res:
        n0 = L.index('## Notes')
        src = L[n0 + 2]
        if not (src.startswith('- Source: ') and src.endswith(tail)):
            raise SystemExit(f'{p}: unexpected Service Authorization Reference Source line')
        ex = (' and the correction under "Corrected from the source" below' if ', except ' in src
              else ', except the correction under "Corrected from the source" below')
        L[n0 + 2] = src[:-len(tail)] + ex + tail
        j = n0 + 2
        while j < len(L) and L[j].startswith(('- Source: ', '- Adapted from the official docs: ')):
            j += 1
        L[j:j] = notes
    return res


def check_sar_fixes_used():
    unused = [r['_line'] for r in SAR_FIXES if not r.get('_used')]
    if unused:
        raise SystemExit(f'sar_fixes.tsv lines not used: {unused}')


def succ_retrieved(q, r, man):
    """successor.tsv の行 r（prefix q）の statement_url の取得日（manifest.tsv の retrieved）。manifest.tsv に無い URL は
    他の入力の検査と同じく SystemExit で止める（gen130: KeyError の素の traceback を避ける。PR #3410 の local-llm P3）。"""
    m = man.get(r['statement_url'])
    if m is None:
        raise SystemExit(f"successor.tsv: {q}: statement_url is not in manifest.tsv: {r['statement_url']}")
    return m['retrieved']


def self_test_successor():
    """--self-test-successor: manifest.tsv に無い statement_url で SystemExit（prefix と URL を含む）、ある URL は取得日を返す。"""
    row, bad = {'statement_url': 'https://docs.aws.amazon.com/x/latest/g/a.md'}, 0
    try:
        succ_retrieved('xx', row, {})
        got = 'no error'
    except SystemExit as e:
        got = str(e)
    ok = 'xx' in got and row['statement_url'] in got and 'manifest.tsv' in got
    print('self-test successor.tsv statement_url absent from manifest.tsv:', 'SystemExit' if ok else got, '-> as expected' if ok else '-> UNEXPECTED')
    bad += not ok
    ok = succ_retrieved('xx', row, {row['statement_url']: {'retrieved': '2026-12-17'}}) == '2026-12-17'
    print('self-test successor.tsv statement_url present in manifest.tsv: date', '-> as expected' if ok else '-> UNEXPECTED')
    bad += not ok
    sys.exit(1 if bad else 0)


def main():
    if '--refined' in sys.argv:
        i = sys.argv.index('--refined')
        for r in csv.DictReader(open(sys.argv[i + 1], encoding='utf-8'), delimiter='\t'):
            if not r.get('item_models'):
                raise SystemExit('refined tsv without item_models (regenerate with gen_ops.py of 2026-12-03 or later)')
            ms, sh = REF_ITEMS[r['prefix']].setdefault((r['operation'], r['sdk_client']), (r['item_models'].split(','), {}))
            sh[r['model']] = [] if r['shown'] == '-' else r['shown'].split(',')
        del sys.argv[i:i + 2]
    if '--added' in sys.argv:
        i = sys.argv.index('--added')
        for r in csv.DictReader(open(sys.argv[i + 1], encoding='utf-8'), delimiter='\t'):
            lst = [tuple(x.split('|', 1)) for x in r['added'].split(';')]
            if r['sdk_client'] == '!':
                NO_ITEM[r['prefix']].add((r['model'], r['operation']))
                continue  # 節に項目が無い operation（表に行が無い）。API ページだけが載せる。Notes に件数だけ書く
            ms, sh = ADD_ITEMS[r['prefix']].setdefault((r['operation'], r['sdk_client']), (r['item_models'].split(','), {}))
            sh[r['model']] = lst
        dpath = sys.argv[i + 1][:-len('.added.tsv')] + '.added_drop.tsv' if sys.argv[i + 1].endswith('.added.tsv') else ''
        if dpath and os.path.exists(dpath):
            for r in csv.DictReader(open(dpath, encoding='utf-8'), delimiter='\t'):
                ADD_DROP_ROWS[r['prefix']].append(r)
            for r in csv.DictReader(open(os.path.join(A, 'data', 'added_drop.tsv'), encoding='utf-8'), delimiter='\t'):
                ADD_DROP_SRC[(r['model'], r['prefix'])] = r
        del sys.argv[i:i + 2]
    mode, full, llms, picks_tsv, twin_dir, np_tsv = sys.argv[1:7]
    full_text = open(full, encoding='utf-8').read()
    md = parse(full_text)
    secs = parse_sections(full_text)
    sl = slugs(llms)
    SL.update(sl)
    picks = load_picks(picks_tsv)
    NOEXT.update({r['prefix']: r for r in csv.DictReader(
        open(os.path.join(os.path.dirname(os.path.abspath(picks_tsv)), 'noex.tsv'), encoding='utf-8'), delimiter='\t')})
    pp = os.path.join(os.path.dirname(os.path.abspath(picks_tsv)), 'pinned.tsv')
    if os.path.exists(pp):
        PINNED.update({r['prefix']: r for r in csv.DictReader(open(pp, encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE)})
        for q, r in PINNED.items():
            k = picks.get(q) or {}
            if (r['url'], r['start'], r['end']) != (k.get('url'), k.get('start'), k.get('end')):
                raise SystemExit(f'{q}: pinned.tsv and picks.tsv name different examples')
    nt = os.path.join(os.path.dirname(os.path.abspath(picks_tsv)), 'noex-text.tsv')
    if os.path.exists(nt):
        load_noex_text(nt)
    up = os.path.join(os.path.dirname(os.path.abspath(picks_tsv)), 'unpublished.tsv')
    if os.path.exists(up):
        UNPUB.update({r['prefix']: r for r in csv.DictReader(open(up, encoding='utf-8'), delimiter='\t')})
    sp = os.path.join(os.path.dirname(os.path.abspath(picks_tsv)), 'successor.tsv')
    if os.path.exists(sp):
        SUCC.update({r['prefix']: r for r in csv.DictReader(open(sp, encoding='utf-8'), delimiter='\t')})
        man = {r['url']: r for r in csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(picks_tsv)),
               'manifest.tsv'), encoding='utf-8'), delimiter='\t')}
        for q, r in SUCC.items():
            SUCC_DATE[q] = succ_retrieved(q, r, man)
            if (picks.get(q) or {}).get('origin') != 'successor':
                raise SystemExit(f'{q}: successor.tsv row but picks.tsv origin is not successor')
    for q, r in picks.items():
        if r.get('origin') == 'successor' and q not in SUCC:
            raise SystemExit(f'{q}: picks.tsv origin successor without a successor.tsv row')
    for q, r in NOEXT.items():
        if (r['kind'] == 'unpublished') != (q in UNPUB):
            raise SystemExit(f'{q}: noex.tsv kind {r["kind"]} does not match unpublished.tsv')
    np_ = load_np(np_tsv)
    load_sar_fixes()
    load_iam_notes()
    if mode == 'skills':
        owner = {}
        for r in csv.DictReader(open(os.path.join(A, 'assign.tsv'), encoding='utf-8'), delimiter='\t'):
            if r['kind'] == 'prefix':
                owner[r['name']] = r['skill']
        root = sys.argv[7]
        prefixes = sorted(md) if sys.argv[8:] == ['--all'] else sys.argv[8:]
        missing = [p for p in prefixes if p not in owner]
        if missing:
            raise SystemExit(f'prefixes without an owner in assign.tsv: {missing}')
        readme = collections.defaultdict(list)
        for p in prefixes:
            out = os.path.join(root, owner[p], 'references', 'iam-actions')
            os.makedirs(out, exist_ok=True)
            res = apply_sar_fixes(p, gen(p, md[p], sl.get(p, []), picks.get(p), twin_dir, np_, secs.get(p)))
            title = ' / '.join(dict.fromkeys(md[p]['titles']))
            for k, (fn, L) in enumerate(res, 1):
                t = '\n'.join(L)
                open(os.path.join(out, fn), 'w', encoding='utf-8').write(t)
                # 説明は英語（参照本文と README の説明は英語。試行 PR #1488 の P1、2026-12-02）
                # 件数は表に書き出す行と同じ集合（blocks() が全件を 1 行ずつ出す）から数える。SKILL.md の件数はここから写す
                # （試行 PR #1486 の P2: SKILL.md の「リソース型 18 件」が表の 17 行と食い違った。check_skills.py が照合する）
                # 複数の節に分かれる prefix は表を節ごとに出すので、件数も節ごとの行の合計（表の行数と一致させる）
                ss = [x[2] for x in secs.get(p, [])] if len(secs.get(p, [])) > 1 else [md[p]]
                readme[out].append(f"| `{p}`{f' (part {k}/{len(res)})' if len(res) > 1 else ''} | IAM actions of {cell(title)}"
                                   f"{', one table row per documentation section' if len(ss) > 1 else ''} "
                                   f"({sum(len(x['actions']) for x in ss)} actions, {sum(len(x['resources']) for x in ss)} "
                                   f"resource types, {sum(len(x['condkeys']) for x in ss)} condition keys) | [{fn}]({fn}) |")
                print(p, fn, 'lines', len(L), 'bytes', len(t.encode()), 'fence', 'yes' if p in picks else 'no')
        if sys.argv[8:] == ['--all']:
            check_sar_fixes_used()
            check_iam_notes_used()
        for out, rows in readme.items():
            open(os.path.join(out, 'README.md'), 'w', encoding='utf-8').write(
                '\n'.join(['# IAM actions', '', '| Name | Description | Path |', '|---|---|---|'] + rows) + '\n')
    else:
        with open(sys.argv[7], 'w', encoding='utf-8') as w:
            w.write('prefix\tactions\tpages\tmax_bytes\tfence\n')
            for p in sorted(md):
                res = gen(p, md[p], sl.get(p, []), picks.get(p), twin_dir, np_, secs.get(p))
                w.write(f"{p}\t{len(md[p]['actions'])}\t{len(res)}\t{max(len(chr(10).join(L).encode()) for _, L in res)}\t"
                        f"{'yes' if p in picks else 'no'}\n")
        print('measured', len(md))


if __name__ == '__main__':
    if '--self-test-successor' in sys.argv:
        self_test_successor()
    main()
