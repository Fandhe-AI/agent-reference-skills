"""機械生成ページの試作と実測（Azure Phase 0-5 の見積もり用。本番の生成器ではない）。

REST（spec unit ごと）・az（トップレベルグループごと）・RBAC（provider ごと / ロールごと）のページを計画の書式
（frontmatter `source:` → H1 → `## Signature / Usage` → `## Options / Props` → `## Notes` → `## Related`）で OUT_DIR に書き、
部品ごとの行数・バイト数を測る。部品を分けて測るのは、見積もりの案（例あり / 例なし / 表のみ）を再生成せずに組み替えるため。

Usage:
  python3 -I gen_sample.py SPEC_ROOT CLI_YAML_ROOT DATA_DIR OUT_DIR MEASURE_TSV

MEASURE_TSV の列: kind（rest / az / rbac_ops / rbac_role）, id, part, n_items, lines, bytes
  rest  の part: ops（operation 表と説明。例なし）/ examples（先頭 x-ms-examples の JSON、operation ごと 1 件）/ defs（型の表）/ ops_table（縮退: 1 operation 1 行）
  az    の part: full（説明・構文・フラグ表・例）/ sig（縮退: 構文とフラグ表のみ）/ full_core・sig_core（sourceType=Core のコマンドだけ）
  rbac_ops の part: ops（provider の operation 表）; rbac_role の part: full（権限表 + JSON）/ list（縮退: 索引表の 1 行）
共通の枠（frontmatter・H1・H2・Notes・Related）は 1 ページ 1 回分を各 part に按分せず ops / full に入れる。
説明文は spec / YAML の文をそのまま 1 行に畳んで入れる（短縮しない）。外部ファイルへの $ref（common-types）は解決せず名前だけ書く
（common-types は sparse checkout の対象外）。
"""
import csv
import json
import os
import re
import sys

import yaml

SHA = "c3502379990ac2bf75ebc51f71327a817efa3f39"
CLI_SHA = "e3f9c4ae51ac3f475479deb861b387b115ef43ae"
DOCS_SHA = "4609470fe77f0ccb730b4f23af2aa6fb40fc9ea0"
METHODS = ("get", "put", "post", "patch", "delete", "head", "options")


def one(t):
    return re.sub(r"\s+", " ", str(t or "")).strip().replace("|", "\\|")


def frame(src, title):
    return [f"---\nsource: {src}\n---", "", f"# {title}", "", "## Signature / Usage", ""]


def tail(src):
    return ["## Notes", "", f"- Source: {src} (retrieved 2026-12-02, commit {SHA[:12]})", "",
            "## Related", "", "- [README](README.md)", ""]


def measure(lines):
    t = "\n".join(lines) + "\n"
    return t.count("\n"), len(t.encode("utf-8")), t


def rest(spec_root, ops_rows, out_dir, w):
    by = {}
    for r in ops_rows:
        by.setdefault(r["spec_path"], []).append(r)
    cache = {}

    def load(rel):
        if rel not in cache:
            try:
                cache[rel] = json.load(open(os.path.join(spec_root, rel), encoding="utf-8-sig"))
            except Exception:
                cache[rel] = {}
        return cache[rel]

    def ptype(p, doc):
        if "$ref" in p:
            ref = p["$ref"]
            if ref.startswith("#/parameters/"):
                q = (doc.get("parameters") or {}).get(ref.split("/")[-1], {})
                return q.get("name", ref.split("/")[-1]), q.get("in", ""), q.get("type") or (
                    q.get("schema", {}).get("$ref", "").split("/")[-1] or "object"), q.get("required", False), q.get("description", "")
            return ref.split("/")[-1], "(common)", "—", "—", ""
        sch = p.get("schema") or {}
        return p.get("name", ""), p.get("in", ""), p.get("type") or sch.get("$ref", "").split("/")[-1] or sch.get("type", "object"), \
            p.get("required", False), p.get("description", "")

    for sp, rs in sorted(by.items()):
        src = f"https://github.com/Azure/azure-rest-api-specs/blob/{SHA}/specification/{sp}/readme.md"
        L = frame(src, f"REST operations ({sp})")
        E, T = [], []
        defs = {}
        for r in rs:
            doc = load(r["file"])
            item = (doc.get("paths") or {}).get(r["path"]) or (doc.get("x-ms-paths") or {}).get(r["path"]) or {}
            op = item.get(r["method"].lower(), {})
            L += [f"### `{r['operationId']}`", "", f"- `{r['method']} {r['path']}`",
                  f"- api-version: `{r['api_version']}`" + (" (preview-only)" if r["kind"] == "preview-only" else ""),
                  f"- {one(op.get('summary') or op.get('description') or '—')}"]
            if op.get("description") and op.get("summary"):
                L.append(f"- {one(op['description'])}")
            L += ["", "| Parameter | In | Type | Required | Description |", "| --- | --- | --- | --- | --- |"]
            for p in list(item.get("parameters", [])) + list(op.get("parameters", [])):
                n, i, ty, req, de = ptype(p, doc)
                L.append(f"| `{n}` | {i} | {one(ty)} | {req} | {one(de)} |")
            resp = ", ".join(f"{c} `{(v.get('schema') or {}).get('$ref', '').split('/')[-1] or '—'}`"
                             for c, v in (op.get("responses") or {}).items() if isinstance(v, dict))
            L += ["", f"- Responses: {resp or '—'}", ""]
            T.append(f"| `{r['operationId']}` | `{r['method']} {r['path']}` | `{r['api_version']}` |")
            ex = op.get("x-ms-examples") or {}
            if ex:
                k, v = next(iter(ex.items()))
                ref = v.get("$ref") if isinstance(v, dict) else None
                if ref:
                    try:
                        j = json.load(open(os.path.join(spec_root, os.path.dirname(r["file"]), ref), encoding="utf-8-sig"))
                        E += [f"Example `{one(k)}` for `{r['operationId']}` (x-ms-examples, verbatim):", "", "```json"] + \
                             json.dumps(j, indent=2, ensure_ascii=False).splitlines() + ["```", ""]
                    except Exception:
                        pass
            for name, d in (doc.get("definitions") or {}).items():
                defs.setdefault(name, d)
        D = ["## Options / Props", ""]
        for name, d in sorted(defs.items()):
            if not isinstance(d, dict):
                continue
            D += [f"### `{name}`", ""]
            if d.get("description"):
                D += [one(d["description"]), ""]
            props = d.get("properties") or {}
            req = set(d.get("required") or [])
            if props:
                D += ["| Field | Type | Required | Description |", "| --- | --- | --- | --- |"]
                for pn, pv in props.items():
                    pv = pv if isinstance(pv, dict) else {}
                    ty = pv.get("type") or pv.get("$ref", "").split("/")[-1] or "object"
                    D.append(f"| `{pn}` | {one(ty)} | {pn in req} | {one(pv.get('description'))} |")
                D.append("")
            if d.get("enum"):
                D += ["Values: " + ", ".join(f"`{one(x)}`" for x in d["enum"]), ""]
        for part, lines, n in (("ops", L + tail(src), len(rs)), ("examples", E, len(rs)), ("defs", D, len(defs)),
                               ("ops_table", ["| Operation | Request | api-version |", "| --- | --- | --- |"] + T, len(rs))):
            ln, by_, txt = measure(lines)
            w.writerow(["rest", sp, part, n, ln, by_])
            if part == "ops":
                fn = os.path.join(out_dir, "rest", sp.replace("/", "__") + ".md")
                os.makedirs(os.path.dirname(fn), exist_ok=True)
                open(fn, "w", encoding="utf-8").write("\n".join(L + E + D + tail(src)) + "\n")


def az(cli_root, out_dir, w):
    # ページはトップレベルグループ（コマンド名の 2 語目）単位。YAML のファイル配置（サブディレクトリ）とは一致しないものがあるため
    # （ファイル基準だと 280、コマンド基準だと 290 グループ）、コマンド名で束ねる
    pages = {}
    for dp, _, fns in os.walk(cli_root):
        for fn in sorted(fns):
            if not fn.endswith(".yml") or fn == "TOC.yml":
                continue
            doc = yaml.load(open(os.path.join(dp, fn), encoding="utf-8"),
                            Loader=getattr(yaml, "CSafeLoader", yaml.SafeLoader)) or {}
            for c in doc.get("directCommands") or []:
                g = c["name"].split()[1] if len(c["name"].split()) > 1 else c["name"]
                src = f"https://github.com/MicrosoftDocs/azure-docs-cli/blob/{CLI_SHA}/docs-ref-autogen/Latest-version/latest/{g}.yml"
                P = pages.setdefault(g, {"F": frame(src, f"az {g}"), "S": frame(src, f"az {g}"), "FC": frame(src, f"az {g}"),
                                        "SC": frame(src, f"az {g}"), "n": 0, "nc": 0, "src": src})
                P["n"] += 1
                head = [f"### {c['name']}", ""]
                syn = ["```text"] + str(c.get("syntax", "")).splitlines() + ["```", ""]
                tab = ["| Parameter | Required | Default | Description |", "| --- | --- | --- | --- |"]
                for p in (c.get("requiredParameters") or []):
                    tab.append(f"| `{p.get('name')}` | yes | {one(p.get('defaultValue'))} | {one(p.get('summary'))} {one(p.get('description'))} |")
                for p in (c.get("optionalParameters") or []):
                    tab.append(f"| `{p.get('name')}` | no | {one(p.get('defaultValue'))} | {one(p.get('summary'))} {one(p.get('description'))} |")
                ex = []
                for e in c.get("examples") or []:
                    ex += [one(e.get("summary")), "", "```azurecli"] + str(e.get("syntax", "")).splitlines() + ["```", ""]
                P["F"] += head + [f"- {one(c.get('summary'))}", f"- Status: {c.get('status', '')}; source: {c.get('sourceType', '')}", ""] + \
                    ([one(c.get("description")), ""] if c.get("description") else []) + syn + tab + [""] + ex
                P["S"] += head + syn + tab + [""]
                if c.get("sourceType") == "Core":
                    # コアのみの案（拡張を収録しない）用。同名のコマンドが拡張にもある場合はコア版だけ数える
                    P["nc"] += 1
                    P["FC"] += P["F"][len(P["F"]) - (len(head) + 3 + (2 if c.get("description") else 0) + len(syn) + len(tab) + 1 + len(ex)):]
                    P["SC"] += head + syn + tab + [""]
    for g, P in sorted(pages.items()):
        for part, lines, n in (("full", P["F"] + tail(P["src"]), P["n"]), ("sig", P["S"] + tail(P["src"]), P["n"]),
                               ("full_core", P["FC"] + tail(P["src"]), P["nc"]), ("sig_core", P["SC"] + tail(P["src"]), P["nc"])):
            ln, by_, txt = measure(lines)
            w.writerow(["az", g, part, n, ln, by_])
            if part == "full":
                fn = os.path.join(out_dir, "az", g + ".md")
                os.makedirs(os.path.dirname(fn), exist_ok=True)
                open(fn, "w", encoding="utf-8").write(txt)


def rbac(rbac_dir, out_dir, w):
    src0 = f"https://github.com/MicrosoftDocs/azure-docs/blob/{DOCS_SHA}/articles/role-based-access-control/"
    for fn in sorted(os.listdir(os.path.join(rbac_dir, "permissions"))):
        cur, rows_ = None, []
        for line in open(os.path.join(rbac_dir, "permissions", fn), encoding="utf-8"):
            if line.startswith("## "):
                if cur and rows_:
                    _emit_ops(w, cur, rows_, src0 + "permissions/" + fn, out_dir)
                cur = line[3:].strip()
                rows_ = []
                if cur.lower() in ("next steps", "related content"):
                    cur = None
            elif cur and line.startswith("> | `"):
                rows_.append(line[2:].rstrip("\n"))
        if cur and rows_:
            _emit_ops(w, cur, rows_, src0 + "permissions/" + fn, out_dir)
    for fn in sorted(os.listdir(os.path.join(rbac_dir, "built-in-roles"))):
        txt = open(os.path.join(rbac_dir, "built-in-roles", fn), encoding="utf-8").read()
        for sec in re.split(r"^## ", txt, flags=re.M)[1:]:
            title = sec.splitlines()[0].strip()
            if title.lower() in ("next steps", "related content"):
                continue
            m = re.search(r"```json\n(.*?)\n```", sec, re.S)
            if not m:
                continue
            j = json.loads(m.group(1))
            body = [l[2:] for l in sec.splitlines() if l.startswith("> | ")]
            full = [f"### {title}", "", one(j.get("description")), "", f"- ID: `{j.get('name')}`", ""] + body + \
                   ["", "```json"] + m.group(1).splitlines() + ["```", ""]
            ln, by_, _ = measure(full)
            w.writerow(["rbac_role", j.get("name"), "full", 1, ln, by_])
            ln, by_, _ = measure([f"| {title} | {one(j.get('description'))} | `{j.get('name')}` |"])
            w.writerow(["rbac_role", j.get("name"), "list", 1, ln, by_])


def _emit_ops(w, prov, rows_, src, out_dir):
    L = frame(src, f"{prov} permissions") + ["| Operation | Description |", "| --- | --- |"] + rows_ + [""] + tail(src)
    ln, by_, _ = measure(L)
    w.writerow(["rbac_ops", prov, "ops", len(rows_), ln, by_])


def main():
    spec_root, cli_root, data, out_dir, mt = sys.argv[1:6]
    rbac_dir = sys.argv[6] if len(sys.argv) > 6 else None
    ops_rows = list(csv.DictReader(open(os.path.join(data, "rest_ops.tsv"), encoding="utf-8"), delimiter="\t"))
    with open(mt, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(["kind", "id", "part", "n_items", "lines", "bytes"])
        rest(spec_root, ops_rows, out_dir, w)
        az(cli_root, out_dir, w)
        if rbac_dir:
            rbac(rbac_dir, out_dir, w)
    tot = {}
    for r in csv.DictReader(open(mt, encoding="utf-8"), delimiter="\t"):
        k = (r["kind"], r["part"])
        a = tot.setdefault(k, [0, 0, 0, 0])
        a[0] += 1
        a[1] += int(r["n_items"])
        a[2] += int(r["lines"])
        a[3] += int(r["bytes"])
    for (k, p), (n, it, ln, by_) in sorted(tot.items()):
        print(f"{k:9s} {p:9s} pages={n:5d} items={it:6d} lines={ln:8d} bytes={by_:10d} "
              f"lines/item={ln / max(it, 1):6.1f} bytes/line={by_ / max(ln, 1):6.1f}")


if __name__ == "__main__":
    main()
