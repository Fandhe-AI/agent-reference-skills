#!/usr/bin/env python3
"""使い方: pr_status.py <pr番号...>  各 PR の checks 要約と未解決スレッドを表示。終了コード 0=全て settled"""
import sys, subprocess, json
R = 'Fandhe-AI/agent-reference-skills'
def sh(*a):
    r = subprocess.run(a, capture_output=True, text=True); return r.stdout
pending = False
for n in sys.argv[1:]:
    ck = sh('gh', 'pr', 'checks', n, '--repo', R)
    rows = [l.split('\t') for l in ck.strip().split('\n') if l.strip()]
    st = {}
    for r in rows: st[r[0]] = r[1]
    pend = [k for k, v in st.items() if v == 'pending'] or (not rows)
    fails = [k for k, v in st.items() if v == 'fail']
    q = 'query{repository(owner:"Fandhe-AI",name:"agent-reference-skills"){pullRequest(number:%s){state mergeable reviewThreads(first:100){nodes{id isResolved path comments(first:1){nodes{body}}}}}}}' % n
    d = json.loads(sh('gh', 'api', 'graphql', '-f', f'query={q}'))['data']['repository']['pullRequest']
    un = [t for t in d['reviewThreads']['nodes'] if not t['isResolved']]
    if d['state'] != 'OPEN': print(n, d['state']); continue
    if pend: pending = True
    print(f'#{n} pending={bool(pend)} fails={fails} unresolved={len(un)} mergeable={d["mergeable"]}')
    for t in un: print('   -', t['id'], t['path'].split('skills/')[-1][:80], '|', t['comments']['nodes'][0]['body'][:160].replace('\n', ' '))
sys.exit(1 if pending else 0)
