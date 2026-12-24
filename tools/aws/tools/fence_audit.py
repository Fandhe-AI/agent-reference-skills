#!/usr/bin/env python3
"""機械生成ページの fence を全件分類する（試行 PR の準備、2026-12-01）。

使い方: python3 -I fence_audit.py <生成物のルート> [--show N] --models <api-models-aws dir> --twins <data/iam-twins dir>
2026-12-01 改訂（ユーザー決定 6・7）:
- 対象は references/ 配下のページだけ（LICENSE.md・SKILL.md は生成物ではないので数えない）。
- A に docs twin の snippet を追加: 「Snippet taken from https://docs.aws.amazon.com/...」は --twins の manifest.tsv で
  実効 URL から保存した twin を引き、前置きの行番号の範囲と本文がバイト単位で一致するときだけ A（引けなければ C）。
- SAR JSON（servicereference.us-east-1.amazonaws.com）を出典とする snippet は公開しない決定なので C。--sar は廃止。
- smithy.api#examples の判定: 例の開始行から上へ、8 空白の "smithy.api#examples": [ に、配列を閉じる 8 空白の ] や
  shape の開始行より先に当たるときだけ trait の中とする（以前は 400 行前までしか見ず、長い operation の後半の例を
  取りこぼした）。
fail-closed（2026-12-01 改訂）: 出典ファイルを解決できない fence、前置きの行番号と本文が一致しない fence は C。
B はモデルから要求行を独立に計算し直して（gen_ops.py を import しない）完全一致したときだけ B。
  <ルート> 配下の *.md（README.md を含む）の全 fence について、直前の非空行と本文を見て分類する。
分類（brief-trial-prep.md の Task 1）:
  A  公式例の verbatim。モデルの smithy.api#examples、または出典ファイルの連続行（Snippet taken from）。
     --models を渡すと、fence 本文の各行がモデルファイルの連続行として存在するか（verbatim か）も確かめる
  B  ユーザー決定の範囲内の要求行（Generated example (not in the official docs) + メソッド・URI・X-Amz-Target・
     query 系の Action / Version だけで、値・本文が無い）
  C  それ以外（値・本文・ヘッダー値・切り詰めた JSON・組み立てた行など）。理由のラベルを付ける
出力: 分類 × ページ種別（operations / shapes / iam / readme）の件数と、--show N 件の例。終了コードは C>0 で 1。"""
import sys, os, re, glob, collections, csv

root = sys.argv[1]
show = int(sys.argv[sys.argv.index('--show') + 1]) if '--show' in sys.argv else 0
models = sys.argv[sys.argv.index('--models') + 1] if '--models' in sys.argv else None
twins = sys.argv[sys.argv.index('--twins') + 1] if '--twins' in sys.argv else None
TWIN = {}
if twins:
    import csv
    for r in csv.DictReader(open(os.path.join(twins, 'manifest.tsv'), encoding='utf-8'), delimiter='\t'):
        if r['http_code'] == '200' and 'markdown' in r['content_type']:
            TWIN[r['effective_url']] = os.path.join(twins, 'tw', r['file'])
import json

# B として許す行（ユーザー決定 2026-12-01: method / URI / X-Amz-Target / query 系の Action・Version のみ、値なし）
B_LINE = [re.compile(r'^(GET|POST|PUT|DELETE|PATCH|HEAD) /\S*( HTTP/1\.1)?$'),   # gen120: 双方向ストリーミング operation は HTTP のバージョン無し（正誤は expected_request が決める）
          re.compile(r'^X-Amz-Target: [A-Za-z0-9_.]+$'),
          re.compile(r'^Action=[A-Za-z0-9]+&Version=[0-9-]+$'),
          re.compile(r'^$')]


TWIN_WS = re.compile(r'(\b20(?:12|08)-10-17"?,?)[ \t\u00a0]*\t[ \t\u00a0]*')

def kind(p):
    b = os.path.basename(p)
    if '/iam-actions/' in p:
        return 'readme' if b == 'README.md' else 'iam'
    if b.startswith('operations-'):
        return 'operations'
    if b.startswith('shapes-'):
        return 'shapes'
    return 'readme' if b == 'README.md' else 'other'


_model_lines = {}
CUR_PAGE = ''


def model_lines(src_url):
    # GitHub URL（.../blob/<sha>/models/...）からローカルのモデルファイル、servicereference の URL から SAR JSON を引く
    m = re.search(r'/blob/[0-9a-f]+/(models/[^\s#)]+\.json)', src_url or '')
    if models and m:
        f = os.path.join(models, m.group(1))
    elif src_url and src_url.startswith('https://docs.aws.amazon.com/') and src_url in TWIN:
        f = TWIN[src_url]
    else:
        return None
    if f not in _model_lines:
        _model_lines[f] = open(f, encoding='utf-8').read().split('\n') if os.path.exists(f) else None
    return _model_lines[f]


def contiguous(body, lines):
    # body の行列が lines の連続部分列として（インデントを含め）そのまま現れるか
    if not lines or not body:
        return False
    n = len(body)
    first = body[0]
    for i, l in enumerate(lines):
        if l == first and lines[i:i + n] == body:
            return True
    return False


def expected_request(src, op):
    """モデルから要求行を独立に計算する（ユーザー決定の範囲: method・URI・X-Amz-Target・Action / Version）。"""
    ml = model_lines(src)
    if ml is None:
        return None
    d = json.loads('\n'.join(ml))
    sh = d['shapes']
    sid = next(k for k, v in sh.items() if v['type'] == 'service')
    tr = sh[sid].get('traits', {})
    o = next((k for k in sh if k.split('#')[1] == op and sh[k]['type'] == 'operation'), None)
    if o is None:
        return None
    t = sh[o].get('traits', {})
    # gen92: プロトコルの規則を先に見る（awsJson / awsQuery / ec2Query / rpcv2Cbor では smithy.api#http は送信に使われない）
    # gen120: 入力にも出力にもイベントストリーム（smithy.api#streaming の union を指すメンバー）がある operation は HTTP/2 専用で、
    # 要求行に " HTTP/1.1" を付けない（check_skills.py rl_bidi と同じ判定を、このファイルで独立に書いたもの）
    def _es(tid):
        st = sh.get(tid) if tid else None
        return bool(st) and any(sh.get(m['target'], {}).get('type') == 'union' and 'smithy.api#streaming' in sh[m['target']].get('traits', {})
                                for m in st.get('members', {}).values())
    ver = '' if _es(sh[o].get('input', {}).get('target')) and _es(sh[o].get('output', {}).get('target')) else ' HTTP/1.1'
    # gen129: 複数の aws.protocols#* を宣言するモデル（pin では cloudwatch の awsJson1_0 + awsQuery の 1 件だけ）は、gen_ops.py の proto・
    # check_skills.py の _rl_derive と同じく、trait の並びの先頭（awsQueryCompatible を除く）で決める
    _pr = [k.split('#')[1] for k in tr if k.startswith('aws.protocols#') and k != 'aws.protocols#awsQueryCompatible']
    if _pr and _pr[0].startswith('awsJson'):
        return [f'POST /{ver}', f"X-Amz-Target: {sid.split('#')[1]}.{op}"]
    if _pr and _pr[0] in ('awsQuery', 'ec2Query'):
        return [f'POST /{ver}', '', f"Action={op}&Version={sh[sid].get('version', '')}"]
    # gen125: rpcv2Cbor は AWS 独自プロトコル（aws.protocols#*。awsQueryCompatible は除く）を 1 つも宣言しないモデルだけ
    # （check_skills.py _rl_derive・gen_ops.py の proto と同じ条件。restJson1 等との併記は smithy.api#http へ進む）
    if 'smithy.protocols#rpcv2Cbor' in tr and not any(
            k.startswith('aws.protocols#') and k != 'aws.protocols#awsQueryCompatible' for k in tr):
        return [f"POST /service/{sid.split('#')[1]}/operation/{op}{ver}"]
    if 'smithy.api#http' in t:
        return [f"{t['smithy.api#http']['method']} {t['smithy.api#http']['uri']}{ver}"]
    return None


def inside_examples(ml, start):
    """1 始まりの start 行が smithy.api#examples 配列の中か（上へ辿って trait の開始に、配列の終わりや shape の開始より先に当たるか）。"""
    for i in range(start - 2, -1, -1):
        l = ml[i]
        if l == '        "smithy.api#examples": [':
            return True
        if re.match(r'^        \](,)?$', l) or re.match(r'^    "[^"]+": \{$', l):
            return False
    return False


def stated_range(prev):
    m = re.search(r'lines (\d+)-(\d+) of (the|its)', prev)
    return (int(m.group(1)), int(m.group(2))) if m else None


# 2026-12-14（gen68、PR #2980）: iam-actions ページの docs twin の snippet で、twin がポリシー例の値を Markdown リンク
# [text](http(s)://...) で書くもの（Amazon MQ）は、gen_iam.py がリンク構文だけを除いて写し、前置きを
# "verbatim except for the Markdown link syntax removed as noted below" にして、fence の直前に Adapted 行を置く。
# 独立性のため正規表現と Adapted の文はここに別に書く（verify_twin_snippets.py にも別に書いてある）。A にするのは、
# 前置き・空行・Adapted 行・空行・fence の並びで、twin の行範囲に空白列の除去とリンク構文の除去を当てた結果が本文と一致し、
# 除いたリンクが 1 件以上で、Adapted 行が件数から計算し直した文と完全に一致するときだけ。それ以外の Adapted は C
MDLINK = re.compile(r'\[([^\[\]\n]+)\]\(https?://[^\s)]+\)')
LINK_PRE = ', verbatim except for the Markdown link syntax removed as noted below: '


def link_adapted_line(n):
    return (f'Adapted (not in the official docs): the Markdown twin writes {n} value{"s" if n != 1 else ""} in this policy '
            'as Markdown links (`[text](url)`); the link syntax is removed and only the link text is kept, so that the '
            'policy is valid JSON.')


def classify_link_adapted(before, head, adl, body):
    if '/references/iam-actions/' not in CUR_PAGE:
        return 'C', 'link-removal adapted snippet outside an iam-actions page'
    if LINK_PRE not in head:
        return 'C', 'adapted docs-twin snippet whose preface does not state the link-syntax removal'
    if len(before) < 4 or before[-1] != '' or before[-2] != adl or before[-3] != '' or before[-4] != head:
        return 'C', 'link-removal adapted snippet: preface / Adapted line / fence not adjacent'
    url = re.search(r'of its Markdown twin (https://\S+?),', head)
    ml = model_lines(url.group(1)) if url else None
    rg = stated_range(head)
    if ml is None or not rg:
        return 'C', 'link-removal adapted snippet: twin or line range not resolvable (fail-closed)'
    seg = [TWIN_WS.sub(r'\1', x) for x in ml[rg[0] - 1:rg[1]]]
    nl = sum(len(MDLINK.findall(x)) for x in seg)
    if nl == 0:
        return 'C', 'link-removal adapted snippet: the stated twin lines contain no Markdown link'
    if adl != link_adapted_line(nl):
        return 'C', 'link-removal adapted snippet: Adapted line differs from the one recomputed from the twin'
    if [MDLINK.sub(r'\1', x) for x in seg] != body:
        return 'C', 'link-removal adapted snippet: body differs from the twin lines with the link syntax removed'
    return 'A', 'snippet, docs twin lines with the Markdown link syntax removed (Adapted, stated range checked)'


# 2026-12-15（gen72、PR #3001）: twin が置き換え用の値を {{...}} で囲むものは、gen_iam.py が同じ行で閉じる組の括弧だけを
# 外し、前置きを "verbatim except for the placeholder braces removed as noted below" にして Adapted 行を置く。正規表現と
# 文はここに別に書く。A は並び・件数から計算し直した Adapted 行・外した結果と本文の一致・行をまたぐ {{ が無いときだけ
BRACE = re.compile(r'\{\{([^{}\n]+)\}\}')
BRACE_PRE = ', verbatim except for the placeholder braces removed as noted below: '


def brace_adapted_line(n):
    return (f'Adapted (not in the official docs): the Markdown twin wraps {n} placeholder value{"s" if n != 1 else ""} in this '
            'policy in double curly braces (`{{...}}`); the braces are removed and only the values are kept.')


def classify_brace_adapted(before, head, adl, body):
    if '/references/iam-actions/' not in CUR_PAGE:
        return 'C', 'brace-removal adapted snippet outside an iam-actions page'
    if len(before) < 4 or before[-1] != '' or before[-2] != adl or before[-3] != '' or before[-4] != head:
        return 'C', 'brace-removal adapted snippet: preface / Adapted line / fence not adjacent'
    url = re.search(r'of its Markdown twin (https://\S+?),', head)
    ml = model_lines(url.group(1)) if url else None
    rg = stated_range(head)
    if ml is None or not rg:
        return 'C', 'brace-removal adapted snippet: twin or line range not resolvable (fail-closed)'
    seg = [TWIN_WS.sub(r'\1', x) for x in ml[rg[0] - 1:rg[1]]]
    nb = sum(len(BRACE.findall(x)) for x in seg)
    if nb == 0 or any('{{' in BRACE.sub('', x) or MDLINK.search(x) for x in seg):
        return 'C', 'brace-removal adapted snippet: no same-line {{ }} pair, an unclosed {{ or a Markdown link in the twin lines'
    if adl != brace_adapted_line(nb):
        return 'C', 'brace-removal adapted snippet: Adapted line differs from the one recomputed from the twin'
    if [BRACE.sub(r'\1', x) for x in seg] != body:
        return 'C', 'brace-removal adapted snippet: body differs from the twin lines with the placeholder braces removed'
    return 'A', 'snippet, docs twin lines with the placeholder braces removed (Adapted, stated range checked)'


# 2026-12-24: twin が各行の先頭に行番号（" 1. "）を付ける例は、行番号だけを除いて写す。正規表現と文はここに別に書く
NUMBER_PRE = ', verbatim except for the line numbers removed as noted below: '
LINENO = re.compile(r'^ {0,2}(\d+)\. ')


def number_adapted_line(n):
    return (f'Adapted (not in the official docs): the Markdown twin numbers the {n} lines of this policy; only the line '
            'numbers are removed.')


def classify_number_adapted(before, head, adl, body):
    if '/references/iam-actions/' not in CUR_PAGE:
        return 'C', 'line-number adapted snippet outside an iam-actions page'
    if len(before) < 4 or before[-1] != '' or before[-2] != adl or before[-3] != '' or before[-4] != head:
        return 'C', 'line-number adapted snippet: preface / Adapted line / fence not adjacent'
    url = re.search(r'of its Markdown twin (https://\S+?),', head)
    ml = model_lines(url.group(1)) if url else None
    rg = stated_range(head)
    if ml is None or not rg:
        return 'C', 'line-number adapted snippet: twin or line range not resolvable (fail-closed)'
    seg = ml[rg[0] - 1:rg[1]]
    nos = [LINENO.match(x) for x in seg]
    if not all(nos) or [int(m.group(1)) for m in nos] != list(range(1, len(seg) + 1)):
        return 'C', 'line-number adapted snippet: the twin lines are not numbered from 1'
    if adl != number_adapted_line(len(seg)):
        return 'C', 'line-number adapted snippet: Adapted line differs from the one recomputed from the twin'
    if [TWIN_WS.sub(r'\1', x[m.end():]) for x, m in zip(seg, nos)] != body:
        return 'C', 'line-number adapted snippet: body differs from the twin lines with the line numbers removed'
    return 'A', 'snippet, docs twin lines with the line numbers removed (Adapted, stated range checked)'


def classify_adapted(before, adl, body, src):
    """公式例を直した fence（2026-12-03、data/example_fixes.tsv）: 直前の Adapted 行の前が「Example from the model」の見出しで、
    その行範囲のモデルの行に example_fixes.tsv の行（Adapted の文が一致するもの）の置き換えを当てた結果が本文と一致するときだけ A。"""
    ne = [x for x in before if x.strip()]
    head = ne[-2] if len(ne) >= 2 else ''
    if head.startswith('Snippet taken from https://docs.aws.amazon.com/'):
        if BRACE_PRE in head:
            return classify_brace_adapted(before, head, adl, body)
        if NUMBER_PRE in head:
            return classify_number_adapted(before, head, adl, body)
        return classify_link_adapted(before, head, adl, body)
    if not head.startswith('Example from the model (`smithy.api#examples`'):
        return 'C', 'adapted fence without an Example from the model heading'
    ml = model_lines(src)
    rg = stated_range(head)
    if ml is None or not rg:
        return 'C', 'adapted example: model file or line range not resolvable (fail-closed)'
    path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'data', 'example_fixes.tsv')
    rows = [r for r in csv.DictReader(open(path, encoding='utf-8'), delimiter='\t')] if os.path.exists(path) else []
    rows = [r for r in rows if adl == 'Adapted (not in the official docs): ' + r['adapted']]
    if len(rows) != 1:
        return 'C', 'adapted example: no single matching row in data/example_fixes.tsv'
    r0 = rows[0]
    cnt = int(r0.get('count') or 1)
    seg = ml[rg[0] - 1:rg[1]]
    # 列 scope（2026-12-13）: last は最後の行だけに置き換えを当てる（gen_ops.example_fix_apply と同じ規則）
    if (r0.get('scope') or '') == 'last':
        got = seg[:-1] + [seg[-1].replace(r0['old'], r0['new'])] if seg and seg[-1].count(r0['old']) == cnt else None
    elif (r0.get('scope') or '') == '':
        orig = '\n'.join(seg)
        got = orig.replace(r0['old'], r0['new']).split('\n') if orig.count(r0['old']) == cnt else None
    else:
        got = None
    if got != body:
        return 'C', 'adapted example: body differs from the model lines with the example_fixes.tsv replacement'
    if not inside_examples(ml, rg[0]):
        return 'C', 'adapted example: lines are not inside a smithy.api#examples trait'
    return 'A', 'smithy.api#examples, model lines with the data/example_fixes.tsv replacement (Adapted)'


_waiter_src = {}


def classify_waiter(prev, body):
    """cli-waiters ページ（gen_cli_waiters.py）: fence は、そのページの Notes が挙げる CLI reference の Markdown twin
    （data/guides/cli/raw）の連続行と一致するときだけ A（箇条書き内の字下げは両側で除いて比べる）。一致しないものは、
    直前の Adapted 行と fence の本文が、waiters-review.tsv のそのページの行の new 列にある Adapted 行と直後の fence に
    一致するときだけ A（行頭末の空白は除いて比べる）。引けなければ C（fail-closed）。"""
    here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    raw = os.path.join(here, 'data', 'guides', 'cli', 'raw')
    if CUR_PAGE not in _waiter_src:
        t = open(CUR_PAGE, encoding='utf-8').read()
        srcs = []
        for u in re.findall(r'\(Markdown twin (https://docs\.aws\.amazon\.com/cli/latest/reference/\S+?\.md);', t):
            f = os.path.join(raw, u.split('://', 1)[1].replace('/', '__'))
            if os.path.isfile(f):
                srcs.append([x.strip() for x in open(f, encoding='utf-8').read().split('\n')])
        _waiter_src[CUR_PAGE] = srcs
    want = [x.strip() for x in body]
    while want and not want[-1]:
        want.pop()
    n = len(want)
    for ls in _waiter_src[CUR_PAGE]:
        if n and any(ls[i:i + n] == want for i in range(len(ls) - n + 1) if ls[i] == want[0]):
            return 'A', 'CLI reference twin, contiguous lines (indentation ignored)'
    if prev.startswith('Adapted (not in the official docs)'):
        rv = os.path.join(here, 'data', 'guides', 'cli', 'waiters-review.tsv')
        if not os.path.isfile(rv):
            return 'C', 'cli-waiters: data/guides/cli/waiters-review.tsv is missing'
        for r in open(rv, encoding='utf-8').read().split('\n'):
            c = r.split('\t')
            if len(c) < 3 or c[0] != os.path.basename(CUR_PAGE):
                continue
            new = [x.strip() for x in c[2].split('\\n')]
            for i, x in enumerate(new):
                if x != prev.strip():
                    continue
                j = i + 1
                while j < len(new) and not new[j]:
                    j += 1
                if j < len(new) and new[j].startswith('```'):
                    k = j + 1
                    while k < len(new) and not new[k].startswith('```'):
                        k += 1
                    fence = new[j + 1:k]
                    while fence and not fence[-1]:
                        fence.pop()
                    if k < len(new) and n and fence == want:
                        return 'A', 'adapted CLI example, same as the fence in waiters-review.tsv'
    return 'C', 'cli-waiters fence not contiguous in any twin named by the page'


def classify(prev, lang, body, src):
    if '/references/cli-waiters/' in CUR_PAGE:
        return classify_waiter(prev, body)
    if prev.startswith('Generated example (not in the official docs)'):
        bad = [l for l in body if not any(r.match(l) for r in B_LINE)]
        if not bad:
            mo = re.search(r'the request line of `([A-Za-z0-9_]+)`', prev)
            exp = expected_request(src, mo.group(1)) if mo else None
            if exp is None:
                return 'C', 'request line not recomputable from the model (fail-closed)'
            return ('B', '') if exp == body else ('C', 'request line differs from the one recomputed from the model')
        lab = []
        for l in bad:
            if l.startswith('Content-Type:'):
                lab.append('header Content-Type (value)')
            elif l.startswith('Smithy-Protocol:'):
                lab.append('header Smithy-Protocol (value)')
            else:
                lab.append('other line: ' + l[:40])
        return 'C', '; '.join(sorted(set(lab)))
    if prev.startswith('Example from the model (`smithy.api#examples`'):
        ml = model_lines(src)
        if ml is None:
            return 'C', 'examples: model file not resolvable (fail-closed)'
        rg = stated_range(prev)
        if rg and ml[rg[0] - 1:rg[1]] != body:
            return 'C', 'examples: stated line range does not match the body'
        if not contiguous(body, ml):
            return 'C', 'examples re-serialized (wrapper {input, output} built by the generator, not contiguous in the model)'
        if not rg or not inside_examples(ml, rg[0]):
            return 'C', 'examples: lines are not inside a smithy.api#examples trait'
        return 'A', 'smithy.api#examples, contiguous lines of the model (stated range checked)'
    if prev.startswith('Snippet taken from'):
        url = re.search(r'of its Markdown twin (https://\S+?),', prev) or re.search(r'https://\S+', prev)
        if url and 'servicereference.us-east-1.amazonaws.com' in url.group(0):
            return 'C', 'snippet from the SAR JSON (not published, user decision 6)'
        ml = model_lines((url.group(1) if url.re.groups else url.group(0)).split('#')[0] if url else None)
        if ml is None:
            return 'C', 'snippet: source not resolvable to a local copy (fail-closed)'
        rg = stated_range(prev)
        if not rg:
            return 'C', 'snippet: no stated line range (fail-closed)'
        seg = ml[rg[0] - 1:rg[1]]
        if seg != body:
            # 2026-12-11: docs twin の snippet は、twin だけに入る "Version":"2012-10-17", 直後の空白列（clean_twin.py の規則 3、
            # HTML 版には無い）を除いて写したものも一致とみなす（gen_iam.py がそう写す）。除去以外の違いは従来どおり C
            if [TWIN_WS.sub(r'\1', x) for x in seg] != body:
                return 'C', 'snippet: stated line range does not match the body'
            ml = [TWIN_WS.sub(r'\1', x) for x in ml]
        if not contiguous(body, ml):
            return 'C', 'snippet not contiguous in the source'
        kindsrc = 'docs twin' if (url.group(1) if url.re.groups else url.group(0)).startswith('https://docs.aws.amazon.com/') else 'model'
        return 'A', f'snippet, contiguous lines of the {kindsrc} (stated range checked)'
    if prev.startswith('Shape definition from the model'):
        return 'C', 'shape JSON re-serialized without traits and cut at 1500 chars'
    if prev.startswith('Use `') and 'Resource ARN formats' in prev:
        return 'C', 'ARN list assembled as "<resource>: <ARN>" lines (and invented text when no resources)'
    return 'C', 'unknown preface: ' + prev[:60]


cnt = collections.Counter()
reasons = collections.Counter()
examples = collections.defaultdict(list)
pages_without = collections.Counter()
pages = collections.Counter()
for p in sorted(glob.glob(os.path.join(root, '**', '*.md'), recursive=True)):
    if os.sep + 'references' + os.sep not in p:
        continue
    t = open(p, encoding='utf-8').read()
    CUR_PAGE = p
    k = kind(p)
    pages[k] += 1
    src = (re.search(r'^source:\s*(\S+)', t, re.M) or [None, None])[1]
    L = t.split('\n')
    i, nf = 0, 0
    while i < len(L):
        m = re.match(r'^(```+|~~~+)(\S*)\s*$', L[i])
        if not m:
            i += 1
            continue
        fence, lang = m.group(1), m.group(2)
        j = i + 1
        while j < len(L) and L[j].strip() != fence:
            j += 1
        prev = next((x for x in reversed(L[:i]) if x.strip()), '')
        body = L[i + 1:j]
        if prev.startswith('Adapted (not in the official docs): ') and '/references/cli-waiters/' not in CUR_PAGE:
            c, why = classify_adapted(L[:i], prev, body, src)
        else:
            c, why = classify(prev, lang, body, src)
        cnt[(c, k)] += 1
        reasons[(c, k, why)] += 1
        if len(examples[(c, k, why)]) < max(show, 1):
            examples[(c, k, why)].append((os.path.relpath(p, root), prev, lang, body[:8]))
        nf += 1
        i = j + 1
    if nf == 0 and k in ('operations', 'shapes', 'iam'):
        pages_without[k] += 1

print('pages', dict(pages))
print('pages without fence', dict(pages_without))
for c in 'ABC':
    tot = sum(v for (cc, _), v in cnt.items() if cc == c)
    print(f'class {c}: {tot}', {k: v for (cc, k), v in sorted(cnt.items()) if cc == c})
for (c, k, why), v in sorted(reasons.items()):
    print(f'  {c} {k:10} {v:6}  {why}')
    for rel, prev, lang, body in examples[(c, k, why)][:show]:
        print(f'      e.g. {rel}\n        prev: {prev[:150]}\n        ```{lang}')
        for l in body:
            print('        ' + l[:150])
sys.exit(1 if any(c == 'C' for (c, _) in cnt) else 0)
