"""読み取りのみ: rest / rest-schemas ページの本文に出てくる API の版（`Version: v1`、`same fields in v1beta, v1alpha`、`Versions: ...`、見出しの `(v1beta)`）と、
Notes の "Generated from the Discovery document(s) ..." の版・固定リンク・frontmatter の source の版を突き合わせる。使い方: ver_check.py <dir>..."""
import sys, re, glob, os, collections
V = r'(?:v\d+b\d+|v\d+p\d+(?:alpha|beta)\d*|v\d+(?:alpha|beta)\d*a?|v\d+)(?![\w])'
bad = collections.Counter(); pages = collections.defaultdict(list); total = 0
for d in sys.argv[1:]:
    for f in sorted(glob.glob(os.path.join(d, '**', 'references', 'rest*', '**', '*.md'), recursive=True)):
        if f.endswith('README.md'): continue
        t = open(f).read(); total += 1
        api = re.search(r'\$discovery/rest\?version=', t) and re.search(r'https://([a-z0-9]+)\.googleapis\.com/\$discovery', t).group(1)
        fm = set(re.findall(r'\$discovery/rest\?version=(' + V + r')', t.split('\n---\n', 1)[0]))
        gm = re.search(r'- Generated from the Discovery document\(s\) (.*?) of `', t)
        gen = set(x.strip() for x in gm.group(1).split(',')) if gm else set()
        pins = set(re.findall(r'discovery_cache/documents/[a-z0-9]+\.(' + V + r')\.json', t))
        body = t.split('\n## Notes\n')[0]
        bv = set()
        for m in re.finditer(r'- Version: (' + V + r')', body): bv.add(m.group(1))
        for m in re.finditer(r'same fields in ((?:' + V + r')(?:, (?:' + V + r'))*)', body): bv |= set(x.strip() for x in m.group(1).split(','))
        for m in re.finditer(r'(?:^|\n)- Versions?: ((?:' + V + r')(?:, (?:' + V + r'))*)', body): bv |= set(x.strip() for x in m.group(1).split(','))
        for m in re.finditer(r'^#{3,4} `[^`]+` \((' + V + r')\)', body, re.M): bv.add(m.group(1))
        for m in re.finditer(r'\[`[A-Za-z0-9]+` \(((?:' + V + r')(?:, (?:' + V + r'))*)\)\]', body): bv |= set(x.strip() for x in m.group(1).split(','))
        miss = {k: sorted(bv - s) for k, s in (('generated', gen), ('pins', pins), ('source', fm)) if bv - s}
        extra = sorted(gen - bv) if bv else []
        if miss:
            bad[f.split('/references/')[0].split('/')[-1]] += 1
            pages[f.split('/references/')[0].split('/')[-1]].append((f.split('/references/')[1], miss))
for sk, ps in pages.items():
    for p_, m in ps: print(sk, p_, m)
print('pages checked', total, 'mismatch pages', sum(bad.values()), dict(bad))
