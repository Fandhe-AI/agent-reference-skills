import sys, json, re
S = sys.argv[1]
rows = [l.rstrip('\n').split('\t') for l in open(S + '/gcp/sec-err.tsv')]
np = json.load(open(S + '/gcp/sec-noproj.json'))
lo, hi = int(sys.argv[2]), int(sys.argv[3])
def cl(e):
    e = ' '.join(e.split())
    e = re.sub(r'WARNING: (Security Command Center Asset APIs are deprecated|This command is deprecated).*?(?=ERROR)', '[dep] ', e)
    e = re.sub(r' Usage: .*', '', e)
    e = re.sub(r'^.*?ERROR: \(gcloud[^)]*\) ', '', e)
    return e
for i, fn, cmd, c, res in rows:
    if not lo <= int(i) <= hi or np[i]['st'] == 'OK-auth': continue
    p, n = cl(res[4:]), cl(np[i]['err'])
    print(f'#{i} {fn} | {c[:260]}\n   P: {p[:230]}' + ('' if n[:150] == p[:150] else f'\n   N: {n[:230]}'))
