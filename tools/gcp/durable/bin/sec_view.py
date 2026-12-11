import sys, json, re
rows = [l.rstrip('\n').split('\t') for l in open(sys.argv[1])]
np = json.load(open(sys.argv[2]))
lo, hi = int(sys.argv[3]), int(sys.argv[4])
for i, fn, cmd, c, res in rows:
    if not lo <= int(i) <= hi: continue
    e = np[i]['err']; e = ' '.join(e.split())
    e = re.sub(r'WARNING: (Security Command Center Asset APIs are deprecated|This command is deprecated).*?(?=ERROR)', 'WARNING[dep] ', e)
    r = re.sub(r'WARNING: (Security Command Center Asset APIs are deprecated|This command is deprecated).*?(?=ERROR)', 'WARNING[dep] ', res)
    print(f'#{i} {fn}\n  EX: {c[:300]}\n  P : {r[4:260]}\n  NP: {np[i]["st"]} {e[:260] if np[i]["st"]!="OK-auth" else ""}')
