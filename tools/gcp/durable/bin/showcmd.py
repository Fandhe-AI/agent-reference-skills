"""showcmd.py <page> <command substring> [sections...] : GA ブロックの指定節を表示"""
import sys, re, glob
page, sub = sys.argv[1], sys.argv[2]
secs = sys.argv[3:] or ['SYNOPSIS', 'EXAMPLES']
f = glob.glob(f'_/tools/gcp/out/gcp-networking/references/gcloud/**/{page}', recursive=True)[0]
s = open(f).read()
for m in re.finditer(r'^### (gcloud (?!alpha |beta )[^\n]+)\n\n```text\n(.*?)\n```', s, re.S | re.M):
    if not m.group(1).endswith(sub): continue
    print('###', m.group(1))
    body = m.group(2)
    for sec in secs:
        mm = re.search(r'^' + sec + r'\n(.*?)(?=^[A-Z][A-Z /-]+\n|\Z)', body, re.S | re.M)
        if mm: print(sec); print(mm.group(1).rstrip())
