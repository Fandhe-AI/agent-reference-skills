"""読み取りのみ: scan_struct.py の blocks_of() で取り出した JSON の塊のうち json.loads が失敗したものを、同梱 gcloud 593.0.0 の
googlecloudsdk.core.yaml.load（datastream の --*-config / --*-objects のファイルを読む関数）でも読めるか確かめる。
使い方: yaml_gcloud_check.py <sdk lib> <gcloud dir>"""
import sys, os, re, glob, json, runpy
lib, root = sys.argv[1:3]
sys.path[:0] = [lib, os.path.join(lib, 'third_party')]
from googlecloudsdk.core import yaml as gy
g = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'scan_struct.py'), run_name='lib') if False else None
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'scan_struct.py')).read()
ns = {}
exec(compile(src.split('stats = {}')[0].replace("root = sys.argv[1]", "root = ''").replace("import yaml\n", ""), 'scan_struct', 'exec'), ns)
c = {}
for f in sorted(glob.glob(os.path.join(root, '**', '*.md'), recursive=True)):
    s = open(f).read(); rel = os.path.relpath(f, root)
    for m in re.finditer(r'^```text\n(.*?)\n```$', s, re.S | re.M):
        ln0 = s[:m.start(1)].count('\n')
        for kind, ln, t in ns['blocks_of'](m.group(1)):
            if kind != 'json': continue
            try:
                json.loads(t); continue
            except Exception as e:
                je = str(e).splitlines()[0]
            try:
                gy.load(t); r = 'gcloud-yaml OK'
            except Exception as e:
                r = 'gcloud-yaml ERR: ' + str(e).replace('\n', ' ')[:120]
            c[r.split(':')[0]] = c.get(r.split(':')[0], 0) + 1
            print(f'{rel}:{ln0 + ln} json-ERR({je[:50]}) | {r}')
print(c)
