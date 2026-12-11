"""gen_sqlref.py の 3 回目の修正（1 回だけ実行）: タイトル・索引ページ・借用スニペット・lint 抑止・関数 README。"""
import sys

p = sys.argv[1]
s = open(p, encoding='utf-8').read()


def rep(old, new):
    global s
    assert s.count(old) == 1, old[:80]
    s = s.replace(old, new)


rep('''LANG = {''', '''# 索引・案内だけのページ（本文に固有の内容が無い）。functions-all は googlesql-functions/README.md の行になる
SKIP = {'bigquery/docs/reference/standard-sql/functions-all',
        'bigquery/docs/reference/standard-sql/window-functions',
        'bigquery/docs/reference/standard-sql/graph-conditional-expressions'}
INDEX_PAGE = 'bigquery/docs/reference/standard-sql/functions-all'
# 公式ページにコードが無いページへ、同じリファレンス群の関連ページから verbatim で借りるコード
BORROW = {
    'bigquery/docs/reference/standard-sql/conversion_rules': (
        'https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/conversion_functions#cast',
        'sql', 'CAST(expression AS typename [format_clause])'),
    'dataform/docs/reference/dataform-cli-reference': (
        'https://docs.cloud.google.com/dataform/docs/use-dataform-cli#install_dataform_cli',
        'sh', 'npm i -g @dataform/cli'),
}
# 原文の文字列が markdownlint の誤検出になるファイル（本文は変えず、ファイル単位で規則を止める）
#  MD011: 表のセル内の正規表現 `(\\+|\\-| )[0-9]{2}` を逆向きリンクと誤認
#  MD037: `_PARTITIONTIME or _PARTITIONDATE` 等の先頭 `_` を強調と誤認
LINT_DISABLE = {'googlesql-syntax/format-elements.md': 'MD011',
                'information-schema/columns.md': 'MD037',
                'legacy-sql/migrating-from-legacy-sql.md': 'MD037'}
LANG = {''')

rep('''    return out, s


def html_title''', '''    return out, full


def html_title''')
rep('''    s = open(p, encoding='utf-8').read()
    a = s.find('devsite-article-body')''', '''    s = full = open(p, encoding='utf-8').read()
    a = s.find('devsite-article-body')''')
rep('''    m = re.search(r'<h1[^>]*class="devsite-page-title"[^>]*>(.*?)</h1>', s_full, re.S)
    if not m:
        return None
    return H.unescape(re.sub(r'<[^>]+>', '', m.group(1))).strip()''',
    '''    m = re.search(r'<title>(.*?)</title>', s_full, re.S)
    if not m:
        return None
    t = H.unescape(m.group(1)).replace('\\xa0', ' ')
    return t.split(' | ')[0].strip() or None''')

rep('''        pages[path] = nm
    report = {}''', '''        pages[path] = nm
    index_twin = None
    if INDEX_PAGE in pages:
        index_twin = open(os.path.join(TW, pages[INDEX_PAGE] + '.md'), encoding='utf-8').read()
    for sp in SKIP:
        pages.pop(sp, None)
    report = {}''')

rep('''            text = ''.join(s if k % 2 else relink(s, path, fname) for k, s in enumerate(segs))''',
    '''            text = ''.join(s if k % 2 else relink(s, path, fname) for k, s in enumerate(segs))
            if path in BORROW and i == n:
                url, lang, code = BORROW[path]
                text += f'\\n\\nSnippet taken from {url}\\n\\n```{lang}\\n{code}\\n```'
            ld = LINT_DISABLE.get(f'{b["group"]}/{fname}')
            lint = f'<!-- markdownlint-disable {ld} -->\\n\\n' if ld else \'\'''')
rep('''            if n > 1:
                notes.append(f'- The official page is split into {n} files at section boundaries; this is part {i}.')''',
    '''            if n > 1:
                notes.append(f'- The official page is split into {n} files at section boundaries; this is part {i}.')
            if path in BORROW and i == n:
                notes.append('- The official page has no code example; the snippet is taken verbatim from a related '
                             f'page of the same reference ({BORROW[path][0]}).')
            if ld:
                notes.append(f'- `{ld}` is disabled for this file because a verbatim string in the official text '
                             'is a false positive for that rule.')''')
rep('''            out = (f'---\\nsource: {BASE}{path}\\n---\\n\\n# {h1}\\n\\n## Signature / Usage\\n\\n{text}\\n\\n\'''',
    '''            out = (f'---\\nsource: {BASE}{path}\\n---\\n\\n{lint}# {h1}\\n\\n## Signature / Usage\\n\\n{text}\\n\\n\'''')
rep('''    segs = re.split(r'(^\\s*(?:```|~~~)[^\\n]*\\n.*?^\\s*(?:```|~~~)\\s*$)', text, flags=re.S | re.M)''',
    '''    segs = re.split(r'(^\\s*(?:`{3,}|~{3,})[^\\n]*\\n.*?^\\s*(?:`{3,}|~{3,})\\s*$)', text, flags=re.S | re.M)''')

# 関数 README は functions-all の表から作る
rep('''        readme = f'# {GT.get(g, g)}\\n\\n| Name | Description | Path |\\n| --- | --- | --- |\\n' + '\\n'.join(rows) + '\\n\'''',
    '''        if g == 'googlesql-functions' and index_twin:
            rows = function_rows(index_twin, built) + rows
        readme = f'# {GT.get(g, g)}\\n\\n| Name | Description | Path |\\n| --- | --- | --- |\\n' + '\\n'.join(rows) + '\\n\'''')

rep('''def main():''', '''def function_rows(index_twin, built):
    """functions-all の `| [`NAME`](URL#anchor) | Summary |` 行を README の行にする。
    Path はローカルの生成ページ（アンカーが実在するときだけアンカー付き）、無ければ公式 URL。"""
    rows = []
    for m in re.finditer(r'^\\| \\[`([^`]+)`\\]\\(' + re.escape(BASE) + r'([^)#\\s]+)(?:#([^)\\s]*))?\\) \\| (.*) \\|\\s*$',
                         index_twin, re.M):
        name, p, a, summ = m.group(1), m.group(2).rstrip('/'), m.group(3) or '', m.group(4)
        summ = re.sub(r'\\[([^\\]]*)\\]\\([^)]*\\)', r'\\1', summ)  # 説明文中のリンクは文字だけ残す
        b = built.get(p)
        tf = (b['anchors'].get(a) if a else b['files'][0][0]) if b else None
        if tf:
            rel = tf if b['group'] == 'googlesql-functions' else f'../{b["group"]}/{tf}'
            path = f'[{tf}]({rel}' + (f'#{a}' if a else '') + ')'
        else:
            path = f'[official]({BASE}{p}' + (f'#{a}' if a else '') + ')'
        rows.append(f'| `{name}` | {summ} | {path} |')
    return rows


def main():''')
open(p, 'w', encoding='utf-8').write(s)
print('ok')
