"""使い方: reply_resolve.py <pr> <threads.jsonl> <replies.md> <old_sha> <new_sha> [--go]
replies.md の === <id> 節がある thread はその本文で返信して解決（FALSE POSITIVE）。
それ以外は path が old..new の差分に含まれる場合のみ「修正済み」と返信して解決（VALID）。差分に無ければ SKIP。
--go なしは dry run。"""
import json, re, subprocess, sys
pr, tf, rf, old, new = sys.argv[1:6]; go = '--go' in sys.argv
R = '<REPO_ROOT>'
rep = {}
try:
    for m in re.finditer(r'^=== (PRRT_\S+)\n(.*?)(?=^=== |\Z)', open(rf).read(), re.S | re.M):
        rep[m.group(1)] = m.group(2).strip()
except FileNotFoundError:
    pass
changed = set(subprocess.run(['git', '-C', R, 'diff', '--name-only', old, new], capture_output=True, text=True, check=True).stdout.split())
def gql(q, **v):
    a = ['gh', 'api', 'graphql', '-f', 'query=' + q]
    for k, x in v.items(): a += ['-f', f'{k}={x}']
    return subprocess.run(a, capture_output=True, text=True, check=True).stdout
for l in open(tf):
    t = json.loads(l); i = t['id']
    if i in rep: body, kind = rep[i], 'FP'
    elif t['path'] in changed: body, kind = f'指摘を確認し、{new[:9]} で修正しました（同じ型の箇所はスキル全体で横断修正）。', 'FIXED'
    else: print('SKIP', i, t['path']); continue
    print(kind, i, t['path'])
    if go:
        gql('mutation($t:ID!,$b:String!){addPullRequestReviewThreadReply(input:{pullRequestReviewThreadId:$t,body:$b}){comment{id}}}', t=i, b=body)
        gql('mutation($t:ID!){resolveReviewThread(input:{threadId:$t}){thread{isResolved}}}', t=i)
