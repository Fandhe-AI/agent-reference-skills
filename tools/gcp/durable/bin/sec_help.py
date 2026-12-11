"""ページ内の GA ブロック（### gcloud <cmd>）の節を表示。使い方: sec_help.py <page.md> '<gcloud cmd>' [SECTION|--flag ...]"""
import re, sys
s = open(sys.argv[1]).read(); cmd = sys.argv[2]
m = re.search(r'^### ' + re.escape(cmd) + r'\n\n```text\n(.*?)\n```', s, re.S | re.M)
if not m: print('NO BLOCK', [x for x in re.findall(r'^### (gcloud [^\n]+)', s, re.M)]); sys.exit()
b = m.group(1)
for want in sys.argv[3:]:
    if want.startswith('--'):
        mm = re.search(r'^( +)(\[?' + re.escape(want) + r'\b[^\n]*\n(?:\1 +[^\n]*\n|\n)*)', b, re.M)
        print(f'--- {want}\n' + (mm.group(0).rstrip() if mm else 'NOT FOUND'))
    else:
        mm = re.search(r'^' + want + r'\n(.*?)(?=^[A-Z][A-Z /-]+\n|\Z)', b, re.S | re.M)
        print(f'--- {want}\n' + (mm.group(1).rstrip() if mm else 'NOT FOUND'))
