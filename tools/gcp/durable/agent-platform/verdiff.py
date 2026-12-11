import json, sys, glob, os, collections
D = sys.argv[1]; apis = sys.argv[2:]
def methods(doc):
    out = {}
    def walk(res):
        for r in (res or {}).values():
            for m in (r.get('methods') or {}).values(): out[m['id']] = m
            walk(r.get('resources'))
    walk(doc.get('resources')); 
    for m in (doc.get('methods') or {}).values(): out[m['id']] = m
    return out
for api in apis:
    docs = {}
    for f in sorted(glob.glob(f'{D}/{api}.*.json')):
        v = os.path.basename(f)[len(api)+1:-5]; docs[v] = json.load(open(f))
    if len(docs) < 2: print(api, 'single', list(docs)); continue
    M = {v: methods(d) for v, d in docs.items()}
    common = collections.Counter(mid for v in M for mid in M[v])
    n = diffs = 0; ex = []
    for mid, c in common.items():
        if c < 2: continue
        n += 1
        sets = {}
        for v in docs:
            m = M[v].get(mid)
            if not m: continue
            ref = (m.get('request') or {}).get('$ref')
            sets[v] = frozenset((docs[v]['schemas'].get(ref, {}).get('properties') or {}).keys()) if ref else None
        vals = set(sets.values())
        if len(vals) > 1:
            diffs += 1
            if len(ex) < 3: ex.append((mid, {v: (len(s) if s is not None else None) for v, s in sets.items()}))
    print(api, 'versions', list(docs), 'shared methods', n, 'request-field diffs', diffs, ex)
