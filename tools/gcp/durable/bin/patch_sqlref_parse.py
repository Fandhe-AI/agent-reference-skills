"""gen_sqlref.py の parse_blocks / convert をリスト文脈対応版に差し替える（1 回だけ実行）。"""
import re
import sys

p = sys.argv[1]
s = open(p, encoding='utf-8').read()
a = s.index('def parse_blocks(lines):')
b = s.index('def shift_headings(lines):')
NEW = '''def parse_blocks(lines):
    """twin を ('text', line) / ('code', {...}) の列にする。

    インデントのコードブロックの判定は CommonMark に合わせ、直前のリスト項目の本文インデント（list_ci）
    + 4 以上をコードとみなす（それ未満はリストの継続段落）。fence は list_ci の位置に置く。"""
    out = []
    i = 0
    n = len(lines)
    list_ci = 0
    mk = re.compile(r'^(\\s*)([-*+]|\\d+[.)])( +|$)')
    while i < n:
        l = lines[i]
        fm = re.match(r'^(\\s*)(`{3,}|~{3,})(.*)$', l)
        if fm:
            ind, fch, lang = fm.group(1), fm.group(2), fm.group(3).strip()
            j = i + 1
            while j < n and not re.match(r'^\\s*' + re.escape(fch[0]) + '{' + str(len(fch)) + r',}\\s*$', lines[j]):
                j += 1
            body = [x[len(ind):] if x.startswith(ind) else x.lstrip() for x in lines[i + 1:j]]
            out.append(('code', {'lines': body, 'indent': len(ind), 'fence': True, 'lang': lang,
                                 'raw': lines[i:j + 1], 'pre': ind}))
            i = j + 1
            continue
        prev_blank = i == 0 or lines[i - 1].strip() == ''
        ind = len(l) - len(l.lstrip(' '))
        th = list_ci + 4
        if prev_blank and l.strip() and ind >= th:
            j = i
            while j < n and (lines[j].strip() == '' or lines[j].startswith(' ' * th)):
                j += 1
            while j > i and lines[j - 1].strip() == '':
                j -= 1
            blk = lines[i:j]
            out.append(('code', {'lines': [x[th:] for x in blk], 'indent': th, 'fence': False, 'lang': '',
                                 'raw': blk, 'pre': ' ' * list_ci}))
            i = j
            continue
        if l.strip():
            m = mk.match(l)
            if m:
                sp = m.group(3)
                list_ci = len(m.group(1)) + len(m.group(2)) + (len(sp) if 0 < len(sp) <= 4 else 1)
            elif l.startswith('#') or (prev_blank and ind < list_ci):
                list_ci = 0
        out.append(('text', l))
        i += 1
    return out


def convert(path, twin_text, pres):
    """本文を変換し、(行のリスト, 統計) を返す。コードブロックはすべて fence にする。
    HTML の <pre> と一致したものは本文を HTML から取り、一致しないものは twin の本文のまま fence にする。"""
    lines = twin_text.split('\\n')
    blocks = parse_blocks(lines)
    used = [False] * len(pres)
    pn = [norm(t) for t, _ in pres]
    cur = 0
    st = {'fenced_twin': 0, 'indented_twin': 0, 'matched': 0, 'unmatched_fenced': 0, 'unmatched_indented': 0,
          'restored': 0, 'html_pres': len(pres)}
    res = []

    def emit(pre, lang, txt):
        fch = '~~~' if '```' in txt else '```'
        res.append(pre + fch + lang)
        res.extend((pre + x) if x.strip() else '' for x in txt.split('\\n'))
        res.append(pre + fch)

    for kind, v in blocks:
        if kind == 'text':
            res.append(v)
            continue
        st['fenced_twin' if v['fence'] else 'indented_twin'] += 1
        key = norm('\\n'.join(v['lines']))
        hit, span = -1, 1
        order = list(range(cur, min(len(pres), cur + 80))) + list(range(0, len(pres)))
        for k in order:
            if not used[k] and pn[k] == key and key:
                hit = k
                break
        if hit < 0 and key:
            # twin は連続する <pre> を空行区切りの 1 つのインデントブロックに連結することがある
            for k in order:
                if used[k] or not key.startswith(pn[k]):
                    continue
                acc = pn[k]
                for m in range(k + 1, min(len(pres), k + 12)):
                    if used[m]:
                        break
                    acc = acc + ' ' + pn[m]
                    if acc == key:
                        hit, span = k, m - k + 1
                        break
                    if not key.startswith(acc):
                        break
                if hit >= 0:
                    break
        if hit < 0:
            if v['fence']:
                st['unmatched_fenced'] += 1
                res.extend(v['raw'])
            else:
                st['unmatched_indented'] += 1
                emit(v['pre'], 'text', '\\n'.join(v['lines']).strip('\\n'))
            continue
        st['matched'] += 1
        if span > 1:
            st['merged'] = st.get('merged', 0) + 1
        joined = '\\n\\n'.join(pres[k][0] for k in range(hit, hit + span))
        if joined != '\\n'.join(v['lines']).strip('\\n'):
            st['restored'] += 1
        for k in range(hit, hit + span):
            used[k] = True
            txt, lang = pres[k]
            if k > hit:
                res.append('')
            emit(v['pre'], v['lang'] or lang or 'text', txt)
        cur = hit + span
    return res, st


'''
s = s[:a] + NEW + s[b:]
open(p, 'w', encoding='utf-8').write(s)
print('ok')
