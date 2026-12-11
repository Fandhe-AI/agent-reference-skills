"""パース検査結果の分類。使い方: pc_classify.py <cmds.txt> <raw.res.jsonl> <post.res.jsonl>
NOTES の "These variants are also available" 行（コマンド名だけの `$ gcloud ...`）は例ではないので除く。
apimig 版（pc_classify.py の写し）: extract_cmds.py は NOTES の行を kind=text で出すため、kind を問わずコマンド名だけの行を除き、行の途中の `$ gcloud`（kind=text-inline、"Run $ gcloud help for details." 等）も例ではないので除く。"""
import json, sys, re, collections
cmds = {l.strip() for l in open(sys.argv[1]) if l.strip()}
def load(f):
    out = []
    for l in open(f):
        j = json.loads(l)
        if j['page'] == 'CONTROL': continue
        if j['kind'] == 'text-inline' or j['cmd'].strip() in cmds: continue
        out.append(j)
    return out
raw, post = load(sys.argv[2]), load(sys.argv[3])
rawres = {j['cmd']: j['res'] for j in raw}
c = collections.Counter(); groups = collections.defaultdict(list)
for j in post:
    origin = 'verbatim' if j['cmd'] in rawres else 'generated'
    c[(j['kind'], origin, j['res'])] += 1
    if j['res'] != 'OK':
        m = j.get('msg', '')
        k = re.sub(r'\(gcloud[^)]*\)', '(CMD)', m)
        k = re.sub(r'unrecognized arguments: .*', 'unrecognized arguments: ...', k)
        k = re.sub(r'\[[^\]]*\]', '[..]', k)[:140]
        groups[(origin, j['res'], k)].append(j)
print('post totals:', dict(collections.Counter(j['res'] for j in post)))
print('raw totals :', dict(collections.Counter(j['res'] for j in raw)))
for k, v in sorted(c.items()): print(' ', k, v)
print()
for k, v in sorted(groups.items(), key=lambda kv: (-len(kv[1]), kv[0])):
    print(len(v), k)
    for j in v[:40]: print('    ', j['page'], '|', j['kind'], '|', j['cmd'][:230].replace('\n', ' '), '||', j.get('msg', '')[:160])
