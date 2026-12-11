"""agent-platform-ml の lifecycle 候補（選定エージェントが既存 notebooks / aiplatform エントリへ統合済みの版、2026-11-28 11:54）で
data/lifecycle.json の同じ svc のエントリを置き換える（新しいエントリは作らない。位置とキー順は既存のまま）。
notes 末尾の CAUTION（gen_index への注意書きで、データではない）だけを外す。既存の notes・quote が候補に残っていること（統合済み）を確かめる。
使い方: python3 -I lc_merge2.py <lifecycle.json> <agent-platform-ml-lifecycle.json>"""
import json, sys
lf, cf = sys.argv[1:3]
s = open(lf, encoding='utf-8').read(); L = json.loads(s)
assert json.dumps(L, indent=1, ensure_ascii=False) == s
C = {e['svc']: e for e in json.load(open(cf, encoding='utf-8'))}
assert set(C) == {'notebooks', 'aiplatform'}, set(C)
CAUTION = (' CAUTION: gen_index keys LIFE by svc; this scoped entry would label the whole product. '
           'Use only if the index can show `scope`; otherwise keep it as Notes text.')
KEYS = ['svc', 'status', 'scope', 'dates', 'successor', 'url', 'quote', 'notes', 'retrieved']
for svc, c in C.items():
    i = [k for k, e in enumerate(L) if e['svc'] == svc]; assert len(i) == 1, (svc, i); i = i[0]
    o = L[i]
    assert list(o) == KEYS and set(c) == set(KEYS), (svc, list(o), set(c))
    assert c['notes'].endswith(CAUTION), svc
    n = {k: c[k] for k in KEYS}; n['notes'] = c['notes'][:-len(CAUTION)]
    # 既存エントリの内容が候補に引き継がれていること（統合済みの確認）
    assert n['status'] == o['status'] and n['url'] == o['url'] and n['quote'] == o['quote'], svc
    assert n['notes'].startswith(o['notes']), svc
    L[i] = n
assert 'The gen-AI items were retrieved on 2026-11-21' in L[[e['svc'] for e in L].index('aiplatform')]['notes']
open(lf, 'w', encoding='utf-8').write(json.dumps(L, indent=1, ensure_ascii=False))
print('replaced', sorted(C), 'total', len(L))
