"""az リファレンス YAML（azure-docs-cli）の全キーを階層つきで数える（gen_az.py の取りこぼし検出用）。
Usage: python3 -I gen_az_census.py CLI_YAML_ROOT"""
import collections, os, sys
import yaml
root = sys.argv[1]
c = collections.Counter(); mimes = collections.Counter()
def walk(x, path):
    if isinstance(x, dict):
        for k, v in x.items():
            c[path + "/" + str(k)] += 1
            walk(v, path + "/" + str(k))
    elif isinstance(x, list):
        for v in x:
            walk(v, path + "[]")
for dp, _, fns in os.walk(root):
    for fn in fns:
        if not fn.endswith(".yml"):
            continue
        t = open(os.path.join(dp, fn), encoding="utf-8").read()
        mimes[t.splitlines()[0] if t else ""] += 1
        walk(yaml.load(t, Loader=getattr(yaml, "CSafeLoader", yaml.SafeLoader)), "")
print(dict(mimes))
for k, v in sorted(c.items()):
    print(v, k)
