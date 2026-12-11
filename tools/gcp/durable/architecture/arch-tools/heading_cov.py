"""Twin H2/H3 headings not found (normalized substring) in the pages that cite that twin.
usage: python3 -I heading_cov.py <references dir> <twin dir> [category ...]"""
import os, re, sys
ref, twin = sys.argv[1], sys.argv[2]
cats = sys.argv[3:] or sorted(d for d in os.listdir(ref) if os.path.isdir(os.path.join(ref, d)))
norm = lambda s: re.sub(r'[^a-z0-9]+', ' ', s.lower()).strip()
SKIP = {'what s next', 'contributors', 'next steps', 'before you begin', 'overview', 'introduction', 'summary'}
tot = miss = 0
for c in cats:
    by_src = {}
    for f in sorted(os.listdir(os.path.join(ref, c))):
        if not f.endswith('.md') or f == 'README.md':
            continue
        t = open(os.path.join(ref, c, f), encoding='utf-8').read()
        m = re.search(r'^source:\s*(\S+)', t, re.M)
        if not m:
            print(f'NOSRC {c}/{f}'); continue
        by_src.setdefault(m.group(1), []).append(t)
    for src, texts in by_src.items():
        tw = os.path.join(twin, src.replace('https://docs.cloud.google.com/', '').strip('/').replace('/', '__') + '.md')
        if not os.path.exists(tw):
            print(f'NOTWIN {c} {src}'); continue
        body = norm(' '.join(texts))
        for line in open(tw, encoding='utf-8'):
            m = re.match(r'^(#{2,3})\s+(.*)', line)
            if not m: continue
            h = norm(re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', m.group(2)))
            if not h or h in SKIP: continue
            tot += 1
            if h not in body:
                miss += 1
                print(f'MISS {c}\t{os.path.basename(tw)}\t{m.group(1)} {m.group(2).strip()}')
print(f'headings {tot} missing {miss}')
