"""Azure SDK（JS / Python / Rust）のパッケージ棚卸し（Azure Phase 0-8）。azure-sdk-* スキルの分割と pin の根拠を作る。

Usage:
  python3 -I sdk_inventory.py JS_ROOT PY_FILELIST RUST_ROOT RUST_CRATESIO_DIR TAGS_DIR OUT_TSV

JS_ROOT            sparse checkout of Azure/azure-sdk-for-js（`sdk/*/*/package.json` のみ）
PY_FILELIST        `git ls-tree -r --name-only HEAD` of Azure/azure-sdk-for-python
RUST_ROOT          sparse checkout of Azure/azure-sdk-for-rust（`sdk/*/*/Cargo.toml`）
RUST_CRATESIO_DIR  crates.io API JSON（<crate>.json）
TAGS_DIR           tags-js.txt / tags-python.txt / tags-rust.txt（`git ls-remote --tags` の出力）
出力列: lang, package, service_dir, plane（mgmt / data）, repo_version, latest_tag, latest_stable_tag, status, note
plane: JS は `@azure/arm-*`、Python は `azure-mgmt-*`、Rust は `azure_resourcemanager_*` を mgmt とする。
status: JS は package.json の版に `-beta` があれば preview（最新 stable タグがあれば GA）、Python は stable タグの有無、
        Rust は crates.io の max_stable_version（1.0 未満は pre-1.0）。private / publish=false / テスト・perf 用は除外して note に書く。
"""
import json
import os
import re
import sys


def tagmap(path, sep):
    m = {}
    for line in open(path, encoding="utf-8"):
        ref = line.split("\t")[1].strip().replace("refs/tags/", "")
        if sep not in ref:
            continue
        name, ver = ref.rsplit(sep, 1)
        m.setdefault(name, []).append(ver)
    return m


def vk(v):
    return [int(x) for x in re.findall(r"\d+", v)]


def is_pre(v):
    return bool(re.search(r"(beta|alpha|preview|b\d|a\d|rc)", v))


def latest(vers):
    if not vers:
        return "-", "-"
    allv = max(vers, key=vk)
    st = [v for v in vers if not is_pre(v)]
    return allv, (max(st, key=vk) if st else "-")


def main():
    js_root, py_list, rs_root, cio, tags_dir, out = sys.argv[1:7]
    rows = []
    jt = tagmap(os.path.join(tags_dir, "tags-js.txt"), "_")
    for svc in sorted(os.listdir(os.path.join(js_root, "sdk"))):
        sd = os.path.join(js_root, "sdk", svc)
        if not os.path.isdir(sd):
            continue
        for pk in sorted(os.listdir(sd)):
            pj = os.path.join(sd, pk, "package.json")
            if not os.path.isfile(pj):
                continue
            j = json.load(open(pj, encoding="utf-8"))
            name, ver = j.get("name", ""), j.get("version", "")
            note = "private" if j.get("private") else ""
            # `test` を部分一致にすると attestation / loadtesting / devtestlabs を誤って除外する（2026-12-02 確認）
            if re.search(r"(^@azure-tools/test-|(^|[-/])perf([-/]|$)|-tests?$|dev-tool|eslint)", name):
                note = (note + " test/perf/tool").strip()
            plane = "mgmt" if name.startswith("@azure/arm-") else "data"
            lt, ls = latest(jt.get(name, []))
            status = "GA" if ls != "-" else ("preview" if lt != "-" else "unreleased")
            rows.append(["js", name, svc, plane, ver, lt, ls, status, note])
    pt = tagmap(os.path.join(tags_dir, "tags-python.txt"), "_")
    seen = set()
    for line in open(py_list, encoding="utf-8"):
        m = re.match(r"^sdk/([^/]+)/([^/]+)/(setup\.py|pyproject\.toml)$", line.strip())
        if not m or (m.group(1), m.group(2)) in seen:
            continue
        seen.add((m.group(1), m.group(2)))
        name = m.group(2)
        note = "test/perf/tool" if re.search(r"(perf|tests?$|-scripts|tools|devtools|stress|samples)", name) else ""
        plane = "mgmt" if name.startswith("azure-mgmt-") else "data"
        lt, ls = latest(pt.get(name, []))
        status = "GA" if ls != "-" else ("preview" if lt != "-" else "unreleased")
        rows.append(["python", name, m.group(1), plane, "-", lt, ls, status, note])
    rt = tagmap(os.path.join(tags_dir, "tags-rust.txt"), "@")
    for svc in sorted(os.listdir(os.path.join(rs_root, "sdk"))):
        sd = os.path.join(rs_root, "sdk", svc)
        if not os.path.isdir(sd):
            continue
        for pk in sorted(os.listdir(sd)):
            ct = os.path.join(sd, pk, "Cargo.toml")
            if not os.path.isfile(ct):
                continue
            t = open(ct, encoding="utf-8").read()
            name = re.search(r'^name\s*=\s*"([^"]+)"', t, re.M).group(1)
            vm = re.search(r'^version\s*=\s*"([^"]+)"', t, re.M)
            ver = vm.group(1) if vm else "-"
            note = "publish=false" if re.search(r"^publish\s*=\s*false", t, re.M) else ""
            plane = "mgmt" if name.startswith("azure_resourcemanager_") else "data"
            lt, ls = latest(rt.get(name, []))
            cj = os.path.join(cio, name + ".json")
            status = "unpublished"
            if os.path.isfile(cj):
                c = json.load(open(cj, encoding="utf-8")).get("crate") or {}
                mx = c.get("max_stable_version")
                if mx:
                    status = "GA" if vk(mx)[:1] >= [1] else "pre-1.0"
                    ls = mx
                elif c:
                    status = "preview"
            if name.startswith("azure_canary"):
                note = (note + " canary").strip()
            rows.append(["rust", name, svc, plane, ver, lt, ls, status, note])
    with open(out, "w", encoding="utf-8") as f:
        f.write("lang\tpackage\tservice_dir\tplane\trepo_version\tlatest_tag\tlatest_stable\tstatus\tnote\n")
        for r in rows:
            f.write("\t".join(r) + "\n")
    for lang in ("js", "python", "rust"):
        rs = [r for r in rows if r[0] == lang]
        pub = [r for r in rs if not r[8]]
        cnt = lambda pl, st=None: sum(1 for r in pub if r[3] == pl and (st is None or r[7] == st))
        print(f"{lang}: dirs={len(rs)} excluded={len(rs)-len(pub)} mgmt={cnt('mgmt')} (GA {cnt('mgmt','GA')}) "
              f"data={cnt('data')} (GA {cnt('data','GA')}, preview {cnt('data','preview')}, pre-1.0 {cnt('data','pre-1.0')}, "
              f"unreleased/unpublished {cnt('data','unreleased')+cnt('data','unpublished')})")


if __name__ == "__main__":
    main()
