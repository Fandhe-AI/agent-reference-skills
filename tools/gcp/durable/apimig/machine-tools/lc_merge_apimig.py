"""apimig 5 スキルの lifecycle 候補（apimig-lifecycle.json、lc_merge_aa.py の写し。選定エージェントが既存エントリへ統合済みの版）を data/lifecycle.json に反映する。
既存 svc: 同じ位置で候補に置き換える（status / url / quote が同じで、notes が既存 notes で始まることを確かめる。キー順は既存キー + 足されたキーを KEYS 順に）。
新規 svc: 末尾に足す（キー順は scope 付きの既存エントリと同じ）。notes 末尾の CAUTION（gen_index への注意書き）は外す（lc_update.py / lc_merge2.py と同じ）。
--skip svc,svc で足さない新規 svc を指定する。--correct svc,svc は既存エントリの status / url / quote の訂正を許す（選定エージェントが訂正候補とした servicebroker 用。notes が既存 notes で始まることは確かめる）。使い方: python3 -I lc_merge_aa.py <lifecycle.json> <candidates.json> <out.json> [--skip a,b]"""
import json, sys
lf, cf, outf = sys.argv[1:4]
skip = set(sys.argv[sys.argv.index('--skip') + 1].split(',')) if '--skip' in sys.argv else set()
correct = set(sys.argv[sys.argv.index('--correct') + 1].split(',')) if '--correct' in sys.argv else set()
s = open(lf, encoding='utf-8').read(); L = json.loads(s)
assert json.dumps(L, indent=1, ensure_ascii=False) == s
C = json.load(open(cf, encoding='utf-8'))
CAUTION = (' CAUTION: gen_index keys LIFE by svc; this scoped entry would label the whole product. '
           'Use only if the index can show `scope`; otherwise keep it as Notes text.')
KEYS = ['svc', 'status', 'scope', 'dates', 'successor', 'url', 'quote', 'notes', 'retrieved']
idx = {e['svc']: i for i, e in enumerate(L)}
replaced, added, skipped = [], [], []
for c in C:
    svc = c['svc']; c = dict(c)
    assert set(c) <= set(KEYS), (svc, set(c) - set(KEYS))
    if c['notes'].endswith(CAUTION): c['notes'] = c['notes'][:-len(CAUTION)]
    assert 'CAUTION' not in c['notes'], svc
    if svc in idx:
        o = L[idx[svc]]
        if svc in correct: print('corrected', svc, {k: (o.get(k), c.get(k)) for k in ('status', 'url', 'quote', 'dates', 'successor') if o.get(k) != c.get(k)})
        else: assert c['status'] == o['status'] and c['url'] == o['url'] and c['quote'] == o['quote'], svc
        assert c['notes'].startswith(o['notes']), svc
        assert c.get('scope') == o.get('scope'), svc
        L[idx[svc]] = {k: c[k] for k in KEYS if k in c}
        replaced.append(svc)
    elif svc in skip:
        skipped.append(svc)
    else:
        assert all(k in c for k in KEYS if k != 'scope'), svc
        L.append({k: c[k] for k in KEYS if k in c}); added.append(svc)
open(outf, 'w', encoding='utf-8').write(json.dumps(L, indent=1, ensure_ascii=False))
print('replaced', replaced); print('added', added); print('skipped', skipped); print('total', len(L))
