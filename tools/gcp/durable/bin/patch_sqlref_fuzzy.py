"""gen_sqlref.py:
1. <pre> のタグ除去を小文字の HTML 要素名だけにする（生 HTML に `ARRAY<FLOAT64>` がエスケープされずに残っているため）
2. 照合の正規化で `…` を `...` と同一視する
3. 完全一致しない twin のブロックは、未使用の直近 4 個の <pre> から類似度 0.6 以上の最良のものを採用する（fuzzy）。
   twin がコード内のリンクを URL に展開したり `<...>` を落としたりして壊れている場合、本文は HTML 側が正しい。
   採用した組は sqlref-fuzzy.json に書き出して目視で確認する。"""
import sys

p = sys.argv[1]
t = open(p, encoding='utf-8').read()


def rep(old, new):
    global t
    assert t.count(old) == 1, old[:80]
    t = t.replace(old, new)


rep('''        txt = H.unescape(re.sub(r'</?[A-Za-z][^<>]*>', '', body))''',
    '''        # 小文字の要素名だけをタグとして外す（生 HTML に `ARRAY<FLOAT64>` 等がエスケープされずに残るため）
        txt = H.unescape(re.sub(r'</?[a-z][a-z0-9-]*(?:\\s[^<>]*)?/?>', '', body))''')

rep('''    s = re.sub(r'-{2,}', '-', code)''', '''    s = re.sub(r'-{2,}', '-', code.replace('\\u2026', '...'))''')

rep('''def convert(path, twin_text, pres):''', '''FUZZY = []  # (path, ratio, twin 先頭行, html 先頭行)


def fz(s):
    """fuzzy 照合用: URL・バッククォート・罫線記号・空白を除く。"""
    s = re.sub(r'https?://\\S+', '', s)
    return re.sub(r'[`+\\-|\\s]', '', s)


def convert(path, twin_text, pres):''')

rep('''        if hit < 0:
            if v.get('tentative'):''', '''        if hit < 0 and key and not v.get('tentative'):
            import difflib
            best, br = -1, 0.0
            for k in [k for k in range(cur, len(pres)) if not used[k]][:4]:
                r = difflib.SequenceMatcher(None, fz(key), fz(pn[k]), autojunk=False).ratio()
                if r > br:
                    best, br = k, r
            if br >= 0.6:
                hit = best
                st['fuzzy'] = st.get('fuzzy', 0) + 1
                FUZZY.append((path, round(br, 3), v['lines'][0][:100] if v['lines'] else '', pres[best][0].split('\\n')[0][:100]))
        if hit < 0:
            if v.get('tentative'):''')

rep('''    json.dump(report, open(os.path.join(OUT, 'sqlref-report.json'), 'w'), indent=1, ensure_ascii=False)''',
    '''    json.dump(report, open(os.path.join(OUT, 'sqlref-report.json'), 'w'), indent=1, ensure_ascii=False)
    json.dump(FUZZY, open(os.path.join(OUT, 'sqlref-fuzzy.json'), 'w'), indent=1, ensure_ascii=False)''')
open(p, 'w', encoding='utf-8').write(t)
print('ok')
