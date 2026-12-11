"""gen_sqlref.py: 変換の Notes をページごとの実際の変換内容（統計）に合わせて書き分ける。"""
import sys

p = sys.argv[1]
t = open(p, encoding='utf-8').read()


def rep(old, new):
    global t
    assert t.count(old) == 1, old[:80]
    t = t.replace(old, new)


rep('''def function_rows(index_twin, built):''', '''def conversion_note(st):
    """そのページで実際に行った変換だけを列挙する Notes 行。"""
    did = ['headings are one level lower than on the page' +
           (' (level-6 headings become bold lines)' if st.get('h6') else '')]
    if st.get('dl'):
        did.append('definition-list bodies are un-indented by four spaces so that they are not read as code; '
                   'the `:` markers of the twin are kept, since GitHub Markdown has no definition lists')
    if st.get('indented_twin'):
        did.append('indented code blocks are fenced')
    m = st.get('matched', 0)
    u = st.get('unmatched_fenced', 0) + st.get('unmatched_indented', 0)
    if m and not u:
        did.append('the text of each code block is taken from the rendered page, because the twin shortens '
                   'the dashes in result-table borders')
    elif m:
        did.append(f'the text of {m} of the {m + u} code blocks is taken from the rendered page, because the twin '
                   f'shortens the dashes in result-table borders; the other {u} have no matching block on the '
                   'rendered page and are kept as in the twin')
    elif u:
        did.append('the code blocks have no matching block on the rendered page and are kept as in the twin')
    if st.get('hr'):
        did.append('horizontal rules inside table cells are written as `<hr>`')
    return ('- Converted mechanically from the official Markdown twin: ' + ', '.join(did[:-1]) +
            (', and ' if len(did) > 1 else '') + did[-1] + '. The prose is otherwise unchanged.')


def function_rows(index_twin, built):''')

rep('''        body, st = convert(path, twin, pres)''', '''        body, st = convert(path, twin, pres)
        st['h6'] = len(re.findall(r'^###### ', re.sub(r'^\\s*(`{3,}|~{3,}).*?^\\s*\\1\\s*$', '', twin,
                                                       flags=re.S | re.M), re.M))''')

rep('''                     '- Converted mechanically from the official Markdown twin: headings are one level lower than on '
                     'the page, indented code blocks are fenced, and the text of each code block is taken from the '
                     'rendered page, because the twin shortens the dashes in result-table borders. The prose is '
                     'otherwise unchanged.',''', '''                     conversion_note(b['stats']),''')
open(p, 'w', encoding='utf-8').write(t)
print('ok')
