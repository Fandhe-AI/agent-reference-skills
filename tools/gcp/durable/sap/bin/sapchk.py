"""gcp-sap / gcp-sap-apps の手書きカテゴリを機械検査する。
使い方: python3 -I sapchk.py <hand-skill-dir> <category>...
各ページ: fence が twin（sap-twin 全件）に verbatim で含まれるか（Adapted 行が直前なら ADAPTED）、
gcloud help 借用（直前の Snippet taken from .../gcloud/reference/...）は help593 の該当ファイルと照合、
fence 0 件、行数（>250）、H2 の順序、source: frontmatter、README の索引と実ファイルの突合。"""
import sys, glob, os, re
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HELP = os.path.join(os.path.dirname(D), 'help593')
def norm(s): return '\n'.join(l.rstrip() for l in s.strip('\n').split('\n'))
def variants(t):
    bq = '\n'.join(re.sub(r'^\s*(?:> ?)+', '', l) for l in t.split('\n'))
    out = [t, bq, '\n'.join(l.lstrip() for l in t.split('\n'))]
    for base in (t, bq):
        for k in range(2, 17):
            out.append('\n'.join(l[k:] if l.startswith(' ' * k) else l for l in base.split('\n')))
    return out
TW = variants('\n'.join(norm(open(p, encoding='utf-8').read()) for p in sorted(glob.glob(D + '/sap-twin/*.md'))))
ORDER = ['## Signature / Usage', '## Options / Props', '## Notes', '## Related']
skill, cats = sys.argv[1], sys.argv[2:]
if not cats:
    sys.exit('sapchk: no categories given (pass category names; zero categories would check nothing)')
tot = 0
for c in cats:
    d = os.path.join(skill, 'references', c)
    pages = sorted(p for p in glob.glob(d + '/*.md') if not p.endswith('README.md'))
    issues = []; nf = 0; lines = 0
    for p in pages:
        t = open(p, encoding='utf-8').read(); L = t.split('\n'); b = os.path.basename(p)
        n = t.count('\n'); lines += n
        if n > 250: issues.append(f'{b}: {n} lines > 250')
        if not re.match(r'---\n(?:.*\n)*?source: https://', t): issues.append(f'{b}: no source frontmatter')
        h2 = [l for l in L if l.startswith('## ')]
        if [h for h in h2 if h not in ORDER] or h2 != [h for h in ORDER if h in h2]: issues.append(f'{b}: H2 {h2}')
        k = 0
        # リスト項目の中のフェンス（字下げあり）も拾い、フェンス自身の字下げ分だけ各行を戻して照合する
        for m in re.finditer(r'^( *)```[^\n]*\n(.*?)^\1```', t, re.S | re.M):
            ind = len(m.group(1))
            body = '\n'.join(l[ind:] if l.startswith(' ' * ind) else l for l in m.group(2).split('\n'))
            k += 1; blk = norm(body); ln = t[:m.start()].count('\n') + 1
            prev = '\n'.join(l.strip() for l in L[max(0, ln - 4):ln - 1])
            if any(blk in x for x in TW): continue
            ok = False
            for g in re.findall(r'Snippet taken from https://docs\.cloud\.google\.com/sdk/gcloud/reference/([^\s)`]+)', t):
                hp = os.path.join(HELP, *g.rstrip('.,;').strip('/').split('/'))
                if os.path.isfile(hp) and any(blk in x for x in variants(norm(open(hp, encoding='utf-8').read()))): ok = True; break
            if ok: continue
            if re.search(r'^Adapted \(not in the official docs\)', prev, re.M): issues.append(f'{b} L{ln}: ADAPTED'); continue
            if '<!-- certification table' in prev: continue
            issues.append(f'{b} L{ln}: NOT VERBATIM {blk[:90]!r}')
        nf += k
        if k == 0: issues.append(f'{b}: NOFENCE')
    rd = os.path.join(d, 'README.md')
    if os.path.isfile(rd):
        idx = set(re.findall(r'\]\(\./([^)]+\.md)\)', open(rd, encoding='utf-8').read()))
        have = {os.path.basename(p) for p in pages}
        if idx != have: issues.append(f'README mismatch: missing {sorted(have - idx)} extra {sorted(idx - have)}')
    else: issues.append('no README')
    bad = sum(not i.endswith(': ADAPTED') for i in issues)
    tot += bad
    print(f'{c}: pages {len(pages)} lines {lines} fences {nf} problems {bad}')
    for i in issues: print('   ', i)
print('TOTAL problems', tot)
