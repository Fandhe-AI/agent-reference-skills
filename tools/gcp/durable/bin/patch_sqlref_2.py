"""gen_sqlref.py の 2 回目の修正（1 回だけ実行）:
- 定義リスト（`term` の次行が `:`）の本文の 4 字下げを外す前処理 dedent_dl
- リスト継続の字下げ（4 以上、list_ci+4 未満）のブロックは HTML の <pre> と一致したときだけコードにする（tentative）
- fence の字下げが list_ci+4 以上のときは list_ci の位置に置き直す
- tidy の行単位 MD011 抑止を外す（表の行末に付けると MD055 になる。ファイル単位の抑止は lint_disable.py）"""
import sys

p = sys.argv[1]
s = open(p, encoding='utf-8').read()


def rep(old, new):
    global s
    assert s.count(old) == 1, old[:80]
    s = s.replace(old, new)


rep('''def parse_blocks(lines):''', '''def dedent_dl(lines, st):
    """定義リストの本文（`:` だけの行に続く、`:` より 4 字以上深い行）の字下げを 4 字外す。
    twin の定義リストは GitHub では本文がインデントのコードブロックになるため。"""
    out = []
    i, n = 0, len(lines)
    while i < n:
        l = lines[i]
        m = re.match(r'^(\\s*):\\s*$', l)
        out.append(l)
        i += 1
        if not m:
            continue
        base = len(m.group(1)) + 4
        st['dl'] = st.get('dl', 0) + 1
        while i < n:
            x = lines[i]
            if x.strip() == '':
                # 次の非空行がまだ本文の深さなら本文の続き
                j = i
                while j < n and lines[j].strip() == '':
                    j += 1
                if j < n and lines[j].startswith(' ' * base):
                    out.extend(lines[i:j])
                    i = j
                    continue
                break
            if not x.startswith(' ' * base):
                break
            out.append(x[4:])
            i += 1
    return out


def parse_blocks(lines):''')

rep('''            body = [x[len(ind):] if x.startswith(ind) else x.lstrip() for x in lines[i + 1:j]]
            out.append(('code', {'lines': body, 'indent': len(ind), 'fence': True, 'lang': lang,
                                 'raw': lines[i:j + 1], 'pre': ind}))''',
    '''            body = [x[len(ind):] if x.startswith(ind) else x.lstrip() for x in lines[i + 1:j]]
            moved = len(ind) >= list_ci + 4
            out.append(('code', {'lines': body, 'indent': len(ind), 'fence': True, 'lang': lang,
                                 'raw': lines[i:j + 1], 'pre': ' ' * list_ci if moved else ind, 'moved': moved}))''')

rep('''        if prev_blank and l.strip() and ind >= th:
            j = i
            while j < n and (lines[j].strip() == '' or lines[j].startswith(' ' * th)):
                j += 1
            while j > i and lines[j - 1].strip() == '':
                j -= 1
            blk = lines[i:j]
            out.append(('code', {'lines': [x[th:] for x in blk], 'indent': th, 'fence': False, 'lang': '',
                                 'raw': blk, 'pre': ' ' * list_ci}))
            i = j
            continue''',
    '''        if prev_blank and l.strip() and ind >= 4:
            # ind >= th は CommonMark 上のコード。4 <= ind < th はリストの継続段落だが、
            # twin がコードの字下げを浅くしていることがあるので HTML と一致したときだけコードにする
            w = th if ind >= th else ind
            j = i
            while j < n and (lines[j].strip() == '' or lines[j].startswith(' ' * w)):
                j += 1
            while j > i and lines[j - 1].strip() == '':
                j -= 1
            blk = lines[i:j]
            out.append(('code', {'lines': [x[w:] for x in blk], 'indent': w, 'fence': False, 'lang': '',
                                 'raw': blk, 'pre': ' ' * (list_ci if ind >= th else min(list_ci, w)),
                                 'tentative': ind < th}))
            i = j
            continue''')

rep('''        if hit < 0:
            if v['fence']:
                st['unmatched_fenced'] += 1
                res.extend(v['raw'])
            else:
                st['unmatched_indented'] += 1
                emit(v['pre'], 'text', '\\n'.join(v['lines']).strip('\\n'))
            continue''',
    '''        if hit < 0:
            if v.get('tentative'):
                st['indented_twin'] -= 1
                res.extend(v['raw'])
            elif v['fence']:
                st['unmatched_fenced'] += 1
                if v.get('moved'):
                    emit(v['pre'], v['lang'], '\\n'.join(v['lines']).strip('\\n'))
                else:
                    res.extend(v['raw'])
            else:
                st['unmatched_indented'] += 1
                emit(v['pre'], 'text', '\\n'.join(v['lines']).strip('\\n'))
            continue
        if v.get('tentative'):
            st['tentative_code'] = st.get('tentative_code', 0) + 1''')

rep('''    lines = twin_text.split('\\n')
    blocks = parse_blocks(lines)
    used = [False] * len(pres)''', '''    st0 = {}
    lines = dedent_dl(twin_text.split('\\n'), st0)
    blocks = parse_blocks(lines)
    used = [False] * len(pres)''')
rep('''          'restored': 0, 'html_pres': len(pres)}
    res = []''', '''          'restored': 0, 'html_pres': len(pres)}
    st.update(st0)
    res = []''')

rep('''            if l.startswith('|') and re.search(r'\\([^)]*\\)\\[[^\\]]*\\]', l):
                l = l + ' <!-- markdownlint-disable-line MD011 -->'
''', '')
rep('''    - 表のセル内の正規表現 `(...)[...]` は MD011 の誤検出になるため、その行だけ MD011 を止める"""''',
    '''    （原文由来の lint の誤検出は lint_disable.py がファイル単位で止める）"""''')
open(p, 'w', encoding='utf-8').write(s)
print('ok')
