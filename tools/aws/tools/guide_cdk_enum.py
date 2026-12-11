#!/usr/bin/env python3 -I
"""aws-cdk-lib の jsii アセンブリ（npm tarball 内の .jsii.gz）からモジュール単位の型数と README の大きさを数える
（brief-guides.md task 4b、CDK コンストラクトの粒度案の材料。2026-12-02）。

jsii アセンブリは tarball の版（2.278.0）に固定でき、各サブモジュールの README（submodules[*].readme.markdown）を
含む。docs.aws.amazon.com/cdk/api/v2/ の twin は "latest" で版を固定できないため、L2 の解説の出典候補として大きさを測る。
入力は信頼しないデータ（JSON として読むだけ）。
Usage: python3 -I guide_cdk_enum.py <.jsii.gz> <out.tsv>
出力列: module, types, cfn_l1, l2_classes, interfaces, enums, readme_lines, readme_bytes, readme_fences
"""
import collections
import gzip
import json
import re
import sys


def main():
    src, out = sys.argv[1], sys.argv[2]
    d = json.load(gzip.open(src, "rt", encoding="utf-8"))
    if "schema" in d and d.get("schema") == "jsii/file-redirect":
        print("redirect assembly:", d.get("filename"))
        return 1
    types = d.get("types", {})
    per = collections.defaultdict(collections.Counter)
    for fqn, t in types.items():
        mod = ".".join(fqn.split(".")[:2]) if fqn.count(".") >= 2 else "aws-cdk-lib"
        sub = fqn.split(".")[1] if fqn.count(".") >= 2 else "(root)"
        if not re.match(r"^[a-z]", sub):
            sub = "(root)"
        name = fqn.rsplit(".", 1)[1]
        k = t.get("kind")
        per[sub]["types"] += 1
        if k == "class":
            if name.startswith("Cfn"):
                per[sub]["cfn_l1"] += 1
            else:
                per[sub]["l2_classes"] += 1
        elif k == "interface":
            per[sub]["interfaces"] += 1
        elif k == "enum":
            per[sub]["enums"] += 1
    subs = d.get("submodules", {})
    readme = {}
    for name, s in subs.items():
        md = (s.get("readme") or {}).get("markdown", "")
        readme[name.split(".", 1)[1] if "." in name else name] = md
    root_md = (d.get("readme") or {}).get("markdown", "")
    readme["(root)"] = root_md
    keys = sorted(set(per) | set(readme))
    tot = collections.Counter()
    with open(out, "w", encoding="utf-8") as f:
        f.write("module\ttypes\tcfn_l1\tl2_classes\tinterfaces\tenums\treadme_lines\treadme_bytes\treadme_fences\n")
        for k in keys:
            c = per[k]
            md = readme.get(k, "")
            fl = len(re.findall(r"^```", md, re.M)) // 2
            row = [k, c["types"], c["cfn_l1"], c["l2_classes"], c["interfaces"], c["enums"], md.count("\n"),
                   len(md.encode("utf-8")), fl]
            for n, v in zip(["types", "cfn_l1", "l2_classes", "interfaces", "enums", "readme_lines", "readme_bytes",
                             "readme_fences"], row[1:]):
                tot[n] += v
            f.write("\t".join(str(x) for x in row) + "\n")
    print("version", d.get("version"), "modules", len(keys), dict(tot))
    with_l2 = sum(1 for k in keys if per[k]["l2_classes"] > 0)
    print("modules with L2 classes", with_l2, "modules with only L1", sum(1 for k in keys if per[k]["cfn_l1"] and not per[k]["l2_classes"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
