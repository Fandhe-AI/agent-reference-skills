"""Azure CLI（az）の機械生成ページ（layout.md §3.2）。MicrosoftDocs/azure-docs-cli（SHA pin、コア 2.94.0 + 拡張）の
リファレンス YAML から `references/cli/<group>/{README.md,<page>.md}` と各スキルの `references/cli/README.md` を書く。

- 担当は assign_kind.tsv（kind=az、id はトップレベルグループ）。OUT は書かない。
- ページはサブグループ単位（`az <group> <sub> ...` → `<sub>.md`、直下のコマンド → `<group>.md`）。上限を超えたら 3 語目で分け、
  それでも超えたら連番。コアと拡張の同名コマンド（extensionSuffix）は `### az <command>` の下に `#### Core ...` / `#### Extension ...`。
- YAML のキーは全件を「出す」か「意図して捨てる」に分類し、未知のキーがあれば止める（取りこぼし防止。gen_az_census.py 参照）。
- 拡張の版は YAML に無い（最低 az 版のみ）。参考として Azure/azure-cli-extensions の src/index.json（SHA pin）の最新版を
  data/az_extension_versions.tsv に書く（docs の YAML がその版から作られたことは確認できない旨を Notes に書く）。

Usage:
  python3 -I gen_az.py CLI_YAML_ROOT DATA_DIR OUT_DIR [--ext-index INDEX_JSON --ext-sha SHA] [--skills a,b] [--allow-existing]
"""
import argparse
import collections
import csv
import json
import os
import re
import sys

import yaml

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen_common import (CLI_DOCS_SHA, CLI_VERSION, RETRIEVED, code, esc, one, page, pack, readme, require_empty, size,  # noqa: E402
                        write, CAP_LINES, CAP_BYTES)

BLOB = f"https://github.com/MicrosoftDocs/azure-docs-cli/blob/{CLI_DOCS_SHA}/docs-ref-autogen/Latest-version/latest/"
LEARN = "https://learn.microsoft.com/en-us/cli/azure/"
GROUP_KEYS_OUT = {"uid", "name", "summary", "status", "sourceType", "description", "deprecateInfo", "previewOrExperimentalInfo",
                  "extensionInformation", "importantNote", "breakingChangeInfo", "isPreview", "isExperimental", "isDeprecated",
                  "isBreakingChange", "directCommands"}
GROUP_KEYS_IGNORED = {"commands", "metadata"}          # commands = 子の uid 一覧（directCommands と子グループのファイルで全件出る）、metadata = ms.date 等
CMD_KEYS_OUT = {"uid", "name", "summary", "status", "sourceType", "description", "syntax", "examples", "requiredParameters",
                "optionalParameters", "globalParameters", "deprecateInfo", "previewOrExperimentalInfo", "breakingChangeInfo",
                "isPreview", "isExperimental", "isDeprecated", "isBreakingChange", "extensionSuffix"}
CMD_KEYS_IGNORED = {"editLink"}                          # azure-cli の _help.py への dev ブランチのリンク（版が固定されないため載せない）
PARAM_KEYS_OUT = {"name", "summary", "description", "defaultValue", "acceptedValues", "groupName", "isRequired", "deprecateInfo",
                  "isDeprecated", "isPreview", "isExperimental", "isBreakingChange", "valueFrom"}


# 破壊的・権限の広い例の検出（layout.md §3.2）。キーは Notes に出す英語の説明
RISK = collections.OrderedDict([
    ("skips confirmation with `--yes`", r"(?:^|\s)(?:--yes|-y)(?:\s|$)"),
    ("deletes a resource group", r"\baz group delete\b"),
    ("enables public blob access", r"--public-access\s+(?:blob|container)\b|--allow-blob-public-access\s+true\b"),
    ("assigns the Owner or Contributor role", r"az role assignment create\b[^\n]*\b(?:Owner|Contributor)\b"),
])


def vkey(v):
    m = re.match(r"^(\d+(?:\.\d+)*)(?:(a|b|rc|dev)(\d+))?", v or "")
    if not m:
        return ((), 0, 0)
    return (tuple(int(x) for x in m.group(1).split(".")), 0 if m.group(2) else 1, int(m.group(3) or 0))


def ext_versions(index_json, sha, out_tsv):
    d = json.load(open(index_json, encoding="utf-8"))["extensions"]
    res = {}
    with open(out_tsv, "w", encoding="utf-8") as f:
        f.write("extension\tlatest_version\tlatest_is_preview\tlatest_stable_version\tmin_cli_core_version\tindex_commit\n")
        for name, vs in sorted(d.items()):
            vs = [v for v in vs if isinstance(v, dict) and v.get("metadata")]
            if not vs:
                continue
            lat = max(vs, key=lambda v: vkey(v["metadata"].get("version")))
            st = [v for v in vs if not v["metadata"].get("azext.isPreview") and vkey(v["metadata"].get("version"))[1] == 1]
            ls = max(st, key=lambda v: vkey(v["metadata"].get("version")))["metadata"]["version"] if st else "-"
            m = lat["metadata"]
            res[name] = (m.get("version"), bool(m.get("azext.isPreview")), ls)
            f.write(f"{name}\t{m.get('version')}\t{str(bool(m.get('azext.isPreview'))).lower()}\t{ls}\t{m.get('azext.minCliCoreVersion', '-')}\t{sha}\n")
    return res


def note_block(s):
    """YAML の `> [!NOTE]\\n> ...` 形式の注記を 1 行の本文にする（verbatim、`> [!NOTE]` の印だけ外す）。"""
    s = re.sub(r"^>\s?\[!NOTE\]\s*$", "", str(s or ""), flags=re.M)
    s = re.sub(r"^>\s?", "", s, flags=re.M)
    return esc(s)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cli_root")
    ap.add_argument("data")
    ap.add_argument("out")
    ap.add_argument("--ext-index")
    ap.add_argument("--ext-sha", default="")
    ap.add_argument("--skills", default="")
    ap.add_argument("--allow-existing", action="store_true")
    a = ap.parse_args()
    if not a.allow_existing:
        require_empty(a.out)
    want = set(x for x in a.skills.split(",") if x)
    extv = ext_versions(a.ext_index, a.ext_sha, os.path.join(a.out, "az_extension_versions.tsv")) if a.ext_index else {}
    owners = collections.defaultdict(list)
    for r in csv.DictReader(open(os.path.join(a.data, "assign_kind.tsv"), encoding="utf-8"), delimiter="\t"):
        if r["kind"] == "az":
            owners[r["id"]] += [s for s in r["skill"].split(";") if s and s != "OUT"]
    unknown = collections.Counter()
    unnamed_ext = []
    groups = {}            # "az storage account" -> group doc（ファイル）
    cmds = collections.defaultdict(list)   # name -> [(variant dict, yml relpath, extension name or None)]
    for dp, _, fns in os.walk(a.cli_root):
        for fn in sorted(fns):
            # reference-index.yml はルート（`az`）のグループで、`az configure` 等のトップレベルのコマンドを持つ
            if not fn.endswith(".yml") or fn == "TOC.yml":
                continue
            rel = os.path.relpath(os.path.join(dp, fn), a.cli_root).replace(os.sep, "/")
            doc = yaml.load(open(os.path.join(dp, fn), encoding="utf-8"), Loader=getattr(yaml, "CSafeLoader", yaml.SafeLoader))
            if not isinstance(doc, dict):
                unknown[f"non-dict file {rel}"] += 1
                continue
            for k in doc:
                if k not in GROUP_KEYS_OUT | GROUP_KEYS_IGNORED:
                    unknown[f"group key {k}"] += 1
            groups[doc["name"]] = (doc, rel)
            m = re.search(r"part of the \*\*([^*]+)\*\* extension", doc.get("extensionInformation") or "")
            fext = m.group(1) if m else None
            for c in doc.get("directCommands") or []:
                for k in c:
                    if k not in CMD_KEYS_OUT | CMD_KEYS_IGNORED:
                        unknown[f"command key {k}"] += 1
                for pk in ("requiredParameters", "optionalParameters", "globalParameters"):
                    for p in c.get(pk) or []:
                        for k in p:
                            if k not in PARAM_KEYS_OUT:
                                unknown[f"param key {k}"] += 1
                ext = c.get("extensionSuffix") or (fext if c.get("sourceType") == "Extension" else None)
                if c.get("sourceType") == "Extension" and not ext:
                    # 原典が拡張名を書いていない（2026-12-02 時点で 7 件）。名前は推測しない
                    ext = ""
                    unnamed_ext.append(c["name"])
                cmds[c["name"]].append((c, rel, ext))
    if unknown:
        for k, v in unknown.most_common():
            print("UNKNOWN", v, k)
        sys.exit("unknown YAML keys: update gen_az.py (emit or ignore explicitly)")

    rep = open(os.path.join(a.out, "az_report.txt"), "w", encoding="utf-8")
    tot = collections.Counter()

    def status_lines(c, kind):
        L = []
        st = c.get("status") or ""
        flags = [x for x, k in (("Preview", "isPreview"), ("Experimental", "isExperimental"), ("Deprecated", "isDeprecated"),
                                ("Breaking change", "isBreakingChange")) if c.get(k)]
        L.append(f"- Status: {esc(st)}" + (f" ({', '.join(flags)})" if flags else ""))
        if c.get("previewOrExperimentalInfo"):
            L.append(f"- Preview / experimental: {esc(c['previewOrExperimentalInfo'])}")
        if c.get("deprecateInfo"):
            L.append(f"- Deprecation: {esc(c['deprecateInfo'])}")
        if c.get("breakingChangeInfo"):
            L.append(f"- Breaking change: {esc(c['breakingChangeInfo'])}")
        return L

    def ptable(c):
        L = ["| Name | Required | Default | Accepted values | Group | Description |", "| --- | --- | --- | --- | --- | --- |"]
        for req, pk in ((True, "requiredParameters"), (False, "optionalParameters")):
            for p in c.get(pk) or []:
                d = esc(p.get("summary"))
                if p.get("description"):
                    d += " " + esc(p["description"])
                ex = []
                for lab, k in (("Preview", "isPreview"), ("Experimental", "isExperimental"), ("Breaking change", "isBreakingChange")):
                    if p.get(k):
                        ex.append(lab + ".")
                if p.get("isDeprecated") or p.get("deprecateInfo"):
                    ex.append("Deprecated" + (f": {esc(p['deprecateInfo'])}" if p.get("deprecateInfo") else "."))
                if p.get("valueFrom"):
                    ex.append(f"Value from: {esc(p['valueFrom'])}.")
                if ex:
                    d = (d + " " if d else "") + " ".join(ex)
                L.append(f"| {code(p.get('name', ''))} | {'yes' if req or p.get('isRequired') else 'no'} | "
                         f"{code(p['defaultValue']) if p.get('defaultValue') not in (None, '') else ''} | "
                         f"{esc(p.get('acceptedValues') or '')} | {esc(p.get('groupName') or '')} | {d} |")
        return L

    def render(name):
        L = [f"### {name}", ""]
        vs = cmds[name]
        multi = len(vs) > 1
        for c, rel, ext in sorted(vs, key=lambda x: (x[2] is not None, x[2] or "")):
            if multi:
                L += [f"#### Core (Azure CLI {CLI_VERSION})" if ext is None else (f"#### Extension `{ext}`" if ext else "#### Extension"), ""]
            L.append(f"- Summary: {esc(c.get('summary'))}")
            L += status_lines(c, "command")
            if ext == "":
                L.append("- Source: an Azure CLI extension (the reference YAML does not name the extension)")
            elif ext:
                v = extv.get(ext)
                L.append(f"- Source: extension `{ext}`" + (f" (latest in the extension index: {v[0]}{', preview' if v[1] else ''})" if v else ""))
            else:
                L.append(f"- Source: Azure CLI core ({CLI_VERSION})")
            if c.get("description"):
                L += ["", esc(c["description"])]
            L += ["", "```text"] + str(c.get("syntax") or "").rstrip("\n").split("\n") + ["```", ""]
            L += ptable(c) + [""]
            for e in c.get("examples") or []:
                L += [esc(e.get("summary")) or "Example", "", "```azurecli"] + str(e.get("syntax") or "").rstrip("\n").split("\n") + ["```", ""]
                tot["examples"] += 1
            tot["params"] += len(c.get("requiredParameters") or []) + len(c.get("optionalParameters") or [])
            tot["variants"] += 1
        return "\n".join(L) + "\n"

    by_group = collections.defaultdict(list)
    for n in cmds:
        by_group[n.split()[1]].append(n)
    per_skill = collections.defaultdict(list)
    for g in sorted(by_group):
        sk = [s for s in owners.get(g, []) if not want or s in want]
        if not sk:
            continue
        names = sorted(by_group[g])
        texts = {n: render(n) for n in names}
        globs = set()
        for n in names:
            for c, _, _ in cmds[n]:
                globs.add(json.dumps(c.get("globalParameters") or [], sort_keys=True))

        # ページ割り当て: 2 語目（サブグループ）→ 大きければ 3 語目 → それでも大きければ連番
        def key2(n, depth):
            w = n.split()[2:]
            return "-".join(w[:min(depth, len(w) - 1)]) or g
        pages = []

        def split(ns, depth):
            buckets = collections.OrderedDict()
            for n in ns:
                buckets.setdefault(key2(n, depth), []).append(n)
            for k, b in buckets.items():
                sz = sum(size(texts[n])[0] for n in b) + 80, sum(size(texts[n])[1] for n in b) + 6000
                if (sz[0] > CAP_LINES or sz[1] > CAP_BYTES) and depth < 3 and any(len(n.split()) > 3 + depth for n in b) and k != g:
                    split(b, depth + 1)
                elif sz[0] > CAP_LINES or sz[1] > CAP_BYTES:
                    parts = pack([(n, texts[n]) for n in b], frame=(80, 6000))
                    for i, p in enumerate(parts, 1):
                        pages.append((f"{k}-{i}" if len(parts) > 1 else k, [n for n, _ in p]))
                else:
                    pages.append((k, b))
        split(names, 1)
        fnames = collections.Counter(k for k, _ in pages)
        assert all(v == 1 for v in fnames.values()), fnames
        out_files = {}
        rows = []
        for k, ns in pages:
            # コマンドの親グループと、その上位のグループ（`az` 自身を除く）。中間グループの summary / status / description も
            # どこかのページに必ず出るようにする（グループの README は索引表だけのため）
            gnames = sorted({" ".join(n.split()[:i]) for n in ns for i in range(2, len(n.split()))} or {"az"})
            usage = []
            for gn in gnames:
                gd = groups.get(gn)
                if not gd:
                    continue
                gdoc = gd[0]
                gflags = [x for x, kk in (("Preview", "isPreview"), ("Experimental", "isExperimental"), ("Deprecated", "isDeprecated"),
                                          ("Breaking change", "isBreakingChange")) if gdoc.get(kk)]
                usage.append(f"- `{gn}`: {esc(gdoc.get('summary'))}")
                usage.append(f"  - Status: {esc(gdoc.get('status') or '')}" + (f" ({', '.join(gflags)})" if gflags else "")
                             + (f"; source: {esc(gdoc['sourceType'])}" if gdoc.get("sourceType") else ""))
                if gdoc.get("description"):
                    usage.append(f"  - Description: {esc(gdoc['description'])}")
                for lab, kk in (("Preview / experimental", "previewOrExperimentalInfo"), ("Deprecation", "deprecateInfo"),
                                ("Breaking change", "breakingChangeInfo")):
                    if gdoc.get(kk):
                        usage.append(f"  - {lab}: {esc(gdoc[kk])}")
                if gdoc.get("extensionInformation"):
                    usage.append(f"  - Extension: {note_block(gdoc['extensionInformation'])}")
                if gdoc.get("importantNote"):
                    usage.append(f"  - Note: {note_block(gdoc['importantNote'])}")
            gp = None
            gps = {json.dumps(c.get("globalParameters") or [], sort_keys=True) for n in ns for c, _, _ in cmds[n]}
            if len(gps) == 1:
                gp = json.loads(next(iter(gps)))
            usage += ["", "Global arguments (accepted by every command on this page):", "",
                      "| Name | Default | Accepted values | Description |", "| --- | --- | --- | --- |"]
            if gp is not None:
                for p in gp:
                    usage.append(f"| {code(p.get('name'))} | {code(p['defaultValue']) if p.get('defaultValue') else ''} | "
                                 f"{esc(p.get('acceptedValues') or '')} | {esc(p.get('summary'))}{(' ' + esc(p['description'])) if p.get('description') else ''} |")
            else:
                rep.write(f"GLOBALS differ within page {g}/{k}\n")
                for gpx in sorted(gps):
                    for p in json.loads(gpx):
                        usage.append(f"| {code(p.get('name'))} | {code(p['defaultValue']) if p.get('defaultValue') else ''} | "
                                     f"{esc(p.get('acceptedValues') or '')} | {esc(p.get('summary'))}{(' ' + esc(p['description'])) if p.get('description') else ''} |")
            yml = sorted({rel for n in ns for _, rel, _ in cmds[n]})
            src = BLOB + yml[0]
            exts = sorted({e for n in ns for _, _, e in cmds[n] if e})
            notes = [f"- Source: {BLOB}{y} (azure-docs-cli commit {CLI_DOCS_SHA}, Azure CLI {CLI_VERSION} reference, retrieved {RETRIEVED})" for y in yml]
            notes.append("- Generated from the Azure CLI reference YAML in MicrosoftDocs/azure-docs-cli (CC BY 4.0 for text, MIT for code) by a script: "
                         "command summaries, status, syntax, parameters (with aliases, defaults, accepted values and groups) and examples are copied "
                         "verbatim; long texts are joined into one line. The YAML's `editLink` (a link to the `dev` branch) is not included.")
            if exts:
                notes.append("- Extensions on this page: " + ", ".join(
                    f"`{e}`" + (f" (latest {extv[e][0]}{' preview' if extv[e][1] else ''}, stable {extv[e][2]})" if e in extv else " (not in the extension index)")
                    for e in exts) + f". Versions are from Azure/azure-cli-extensions `src/index.json` at commit {a.ext_sha} (retrieved {RETRIEVED}); "
                    "the reference YAML does not state which extension version it was generated from.")
            if any(len(cmds[n]) > 1 for n in ns):
                notes.append("- Commands with both a `Core` and an `Extension` section are defined both in the Azure CLI and in an extension; "
                             "the reference describes both variants (see the group's note under Signature / Usage).")
            # decisions.md（2026-12-02）: 破壊的・権限の広い help の例は verbatim のまま、該当コマンドを Notes に 1 行で示す
            risk = collections.OrderedDict((k, []) for k in RISK)
            for n in ns:
                for c, _, _ in cmds[n]:
                    for e in c.get("examples") or []:
                        sx = str(e.get("syntax") or "")
                        for rk, rx in RISK.items():
                            if re.search(rx, sx) and n not in risk[rk]:
                                risk[rk].append(n)
            if any(risk.values()):
                notes.append("- Caution: some examples on this page are destructive or grant broad access and are kept as published: " +
                             "; ".join(f"{rk}: " + ", ".join(f"`{n}`" for n in v) for rk, v in risk.items() if v) +
                             ". Run them only in a disposable subscription and against the intended resources.")
                tot["pages_with_caution"] += 1
            body = "".join(texts[n] for n in ns)
            title = f"az {g}" + (f" {k.replace('-', ' ')}" if k != g and not re.search(r"-\d+$", k) else "")
            if re.search(r"-\d+$", k):
                title = f"az {g} " + (k.rsplit('-', 1)[0].replace('-', ' ') if k.rsplit('-', 1)[0] != g else "") + f" (part {k.rsplit('-', 1)[1]})"
                title = re.sub(r"\s+", " ", title)
            out_files[f"{k}.md"] = page(src, title, usage, [body], notes, ["- [README](./README.md)"])
            rows.append((code(title.split(" (part")[0]) + (f" (part {k.rsplit('-', 1)[1]})" if re.search(r"-\d+$", k) else ""),
                         f"{len(ns)} commands: {esc(', '.join((n.split(' ', 2) + [n])[2] for n in ns[:6]))}" + (" …" if len(ns) > 6 else ""), f"{k}.md"))
            tot["pages"] += 1
        out_files["README.md"] = readme(f"az {g}", rows)
        for s in sk:
            for fn, t in out_files.items():
                write(os.path.join(a.out, s, "references", "cli", g, fn), t)
            gd = groups.get(f"az {g}")
            per_skill[s].append((code(f"az {g}"), esc(gd[0].get("summary")) if gd else "", f"{g}/README.md"))
        tot["groups"] += 1
        tot["commands"] += len(names)
    for s, rr in per_skill.items():
        write(os.path.join(a.out, s, "references", "cli", "README.md"), readme("cli", sorted(rr, key=lambda x: x[2])))
    rep.write(f"TOTAL {dict(tot)}\n")
    rep.write(f"extension commands whose YAML does not name the extension: {len(unnamed_ext)} {unnamed_ext}\n")
    rep.close()
    print(f"az: {dict(tot)}")


if __name__ == "__main__":
    main()
