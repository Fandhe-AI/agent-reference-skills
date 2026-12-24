#!/usr/bin/env python3
"""iam-actions ページの docs twin snippet が、取得した twin とバイト単位で一致するかを確かめる（2026-12-01、ユーザー決定 7）。
選んだコード（iam_twins.py / gen_iam.py）とは独立に、公開ページだけを読む: 「Snippet taken from <URL> (lines a-b of the
Markdown twin」の行の URL を manifest.tsv の実効 URL（HTTP 200・Markdown）で引き、保存した twin の a..b 行を
"\\n" で連結したものと、直後の fence の本文が完全に一致すること、twin の sha256 が manifest の記録と同じことを見る。
使い方: python3 -I verify_twin_snippets.py <生成物のルート> <data/iam-twins dir> [--dump <dir>]
--dump を渡すと、照合した snippet の本文を <dir>/<n>.md に書く（secret_gate.py --root で検査するため。値は出力しない）。
終了コード: 不一致・引けない URL が 1 件でもあれば 1。"""
import sys, os, re, glob, csv, hashlib
root, tw = sys.argv[1], sys.argv[2]
dump = sys.argv[sys.argv.index('--dump') + 1] if '--dump' in sys.argv else None
man = {}
for r in csv.DictReader(open(os.path.join(tw, 'manifest.tsv'), encoding='utf-8'), delimiter='\t'):
    if r['http_code'] == '200' and 'markdown' in r['content_type'].lower():
        man[r['effective_url']] = r
TWIN_WS = re.compile(r'(\b20(?:12|08)-10-17"?,?)[ \t\u00a0]*\t[ \t\u00a0]*')
PRE = re.compile(r'^Snippet taken from (https://docs\.aws\.amazon\.com/\S+)\.html \(lines (\d+)-(\d+) of its Markdown twin '
                 r'(https://docs\.aws\.amazon\.com/\S+)\.md, retrieved ')
LINKED = re.compile(r', retrieved \d{4}-\d\d-\d\d, verbatim except for the Markdown link syntax removed as noted below: ')
# 2026-12-14（gen68、PR #2980）: twin がポリシー例の値を Markdown リンク [text](http(s)://...) で書くもの（Amazon MQ）は、
# gen_iam.py がリンク構文だけを除いて写し、前置きを "verbatim except for ..." にして fence の直前に Adapted 行を置く。
# 独立性のため正規表現と Adapted の文はここに別に書く。その形のときだけ、twin の行にこの除去を当てたものを一致とみなし、
# 除いたリンクが 1 件以上で、Adapted 行の件数がその数と一致することを求める。それ以外の snippet は従来どおり verbatim
MDLINK = re.compile(r'\[([^\[\]\n]+)\]\(https?://[^\s)]+\)')


def adapted_line(n):
    return (f'Adapted (not in the official docs): the Markdown twin writes {n} value{"s" if n != 1 else ""} in this policy '
            'as Markdown links (`[text](url)`); the link syntax is removed and only the link text is kept, so that the '
            'policy is valid JSON.')
# 2026-12-15（gen72、PR #3001）: twin が置き換え用の値を {{...}} で囲むもの（41 prefix）は、gen_iam.py が同じ行で閉じる組の
# 括弧だけを外し、前置きを "verbatim except for the placeholder braces removed as noted below" にして Adapted 行を置く。
# 正規表現と文はここに別に書く。外した組が 1 件以上・件数が Adapted 行と一致・行をまたぐ {{ が無いことを求める
BRACED = re.compile(r', retrieved \d{4}-\d\d-\d\d, verbatim except for the placeholder braces removed as noted below: ')
BRACE = re.compile(r'\{\{([^{}\n]+)\}\}')


def brace_line(n):
    return (f'Adapted (not in the official docs): the Markdown twin wraps {n} placeholder value{"s" if n != 1 else ""} in this '
            'policy in double curly braces (`{{...}}`); the braces are removed and only the values are kept.')


# 2026-12-24: twin が各行の先頭に行番号（" 1. "）を付ける例は、行番号だけを除いて写し、前置きと Adapted 行に書く。正規表現と文は
# ここに別に書く。全行の番号が 1 からの連番で、Adapted 行の行数と本文が一致することを求める
NUMBERED = re.compile(r', retrieved \d{4}-\d\d-\d\d, verbatim except for the line numbers removed as noted below: ')
LINENO = re.compile(r'^\s?(\d+)\.\s', re.M)


def number_line(n):
    return (f'Adapted (not in the official docs): the Markdown twin numbers the {n} lines of this policy; only the line '
            'numbers are removed.')


n = bad = 0
pages = set()
for p in sorted(glob.glob(os.path.join(root, '**', 'references', 'iam-actions', '*.md'), recursive=True)):
    L = open(p, encoding='utf-8').read().split('\n')
    for i, l in enumerate(L):
        m = PRE.match(l)
        if not m:
            continue
        n += 1
        pages.add(p)
        url, a, b = m.group(4) + '.md', int(m.group(2)), int(m.group(3))
        if m.group(1) != m.group(4):  # docs ページと twin が同じページを指すこと
            bad += 1; print('NG page and twin URLs differ', p, i + 1); continue
        linked = bool(LINKED.search(l))
        braced = bool(BRACED.search(l))
        numbered = bool(NUMBERED.search(l))
        adapted = linked or braced or numbered
        k = i + 4 if adapted else i + 2   # fence の開始行
        if k >= len(L) or L[i + 1] != '' or not L[k].startswith('```') or (adapted and L[i + 3] != ''):
            bad += 1; print('NG fence not after preface', p, i + 1); continue
        j = k + 1
        while j < len(L) and L[j] != '```':
            j += 1
        body = '\n'.join(L[k + 1:j])
        r = man.get(url)
        if not r:
            bad += 1; print('NG url not in manifest', p, i + 1); continue
        raw = open(os.path.join(tw, 'tw', r['file']), 'rb').read()
        if hashlib.sha256(raw).hexdigest() != r['sha256']:
            bad += 1; print('NG twin sha256 differs from manifest', p, i + 1); continue
        src = '\n'.join(raw.decode('utf-8').split('\n')[a - 1:b])
        # 2026-12-11: gen_iam.py は twin だけに入る "Version":"2012-10-17", 直後の空白列（\t\t \t \t。HTML 版には無い。
        # clean_twin.py の規則 3）を除いて写す。独立性のため正規表現はここに別に書き、生の行のままか、その除去だけをした
        # ものを一致とみなす（除去前に生成した main のページも通す）
        if linked:
            nl = len(MDLINK.findall(src))
            if nl == 0 or L[i + 2] != adapted_line(nl):
                bad += 1; print('NG link-removal Adapted line missing or not matching the twin', p, i + 1); continue
            if MDLINK.sub(r'\1', TWIN_WS.sub(r'\1', src)).encode() != body.encode():
                bad += 1; print('NG body differs from twin lines with the link syntax removed', p, i + 1); continue
        elif braced:
            nb = len(BRACE.findall(src))
            if nb == 0 or L[i + 2] != brace_line(nb) or '{{' in BRACE.sub('', src) or MDLINK.search(src):
                bad += 1; print('NG brace-removal Adapted line missing or not matching the twin', p, i + 1); continue
            if BRACE.sub(r'\1', TWIN_WS.sub(r'\1', src)).encode() != body.encode():
                bad += 1; print('NG body differs from twin lines with the placeholder braces removed', p, i + 1); continue
        elif numbered:
            nos = [int(x) for x in LINENO.findall(src)]
            if nos != list(range(1, src.count('\n') + 2)) or L[i + 2] != number_line(len(nos)):
                bad += 1; print('NG line-number Adapted line missing or not matching the twin', p, i + 1); continue
            if TWIN_WS.sub(r'\1', LINENO.sub('', src)).encode() != body.encode():
                bad += 1; print('NG body differs from twin lines with the line numbers removed', p, i + 1); continue
        elif src.encode() != body.encode() and TWIN_WS.sub(r'\1', src).encode() != body.encode():
            bad += 1; print('NG body differs from twin lines', p, i + 1); continue
        if dump:
            os.makedirs(dump, exist_ok=True)
            open(os.path.join(dump, f'{n}.md'), 'w', encoding='utf-8').write(body + '\n')
print(f'twin snippets checked {n} on {len(pages)} pages, mismatches {bad}')
sys.exit(1 if bad else 0)
