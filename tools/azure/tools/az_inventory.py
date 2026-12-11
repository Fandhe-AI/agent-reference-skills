"""az コマンドの棚卸し（Azure Phase 0-9）。MicrosoftDocs/azure-docs-cli の reference YAML（CC-BY-4.0、
`docs-ref-autogen/Latest-version/latest/**.yml`）を読み、コア / 拡張別にコマンドを数える。

Usage:
  python3 -I az_inventory.py YAML_ROOT OUT_GROUPS_TSV OUT_COMMANDS_TSV [CORE_DUMP_TSV]

CORE_DUMP_TSV を渡すと、venv の azure-cli から取ったコマンド表（az_dump.py の出力）と docs のコア分を突合して差を出す。
az_groups.tsv の列: group（トップレベル `az <group>`）, n_commands（重複除去後の名前数）, n_core, n_extension,
n_preview, n_experimental, n_deprecated, source（core / extension / core+extension）, extensions（拡張名）。
同名のコマンドがコアと拡張の両方にある場合（拡張が上書き）は名前 1 件として数え、n_core と n_extension の両方に入る。
"""
import os
import re
import sys

import yaml


def fallback(txt):
    """YAML として読めないファイル用の行ベース抽出（directCommands の name / status / sourceType だけ）。"""
    doc = {"extensionInformation": "", "directCommands": []}
    m = re.search(r"^extensionInformation: [|>]-?\n((?:  .*\n)+)", txt, re.M)
    if m:
        doc["extensionInformation"] = m.group(1)
    sec = re.search(r"^directCommands:\n(.*?)(?=^\S|\Z)", txt, re.M | re.S)
    if sec:
        for blk in re.split(r"^- uid: ", sec.group(1), flags=re.M)[1:]:
            c = {}
            for k in ("name", "status", "sourceType"):
                mm = re.search(r"^  %s: (.+)$" % k, blk, re.M)
                if mm:
                    c[k] = mm.group(1).strip()
            mm = re.search(r"^  extensionInformation: [|>]-?\n((?:    .*\n)+)", blk, re.M)
            if mm:
                c["extensionInformation"] = mm.group(1)
            if "name" in c:
                doc["directCommands"].append(c)
    return doc


def main():
    root, og, oc = sys.argv[1], sys.argv[2], sys.argv[3]
    core_dump = sys.argv[4] if len(sys.argv) > 4 else None
    cmds = {}  # name -> list of (status, sourceType, ext)
    nfiles = 0
    bad = []
    for dp, _, fns in os.walk(root):
        for fn in fns:
            if not fn.endswith(".yml") or fn == "TOC.yml":
                continue
            nfiles += 1
            with open(os.path.join(dp, fn), encoding="utf-8") as f:
                txt = f.read()
            try:
                doc = yaml.load(txt, Loader=getattr(yaml, "CSafeLoader", yaml.SafeLoader))
            except yaml.YAMLError:
                # タブ混入等で YAML として読めないファイルは、行頭の固定インデントで directCommands を拾う
                bad.append(os.path.join(dp, fn))
                doc = fallback(txt)
            if not isinstance(doc, dict):
                continue
            gext = ""
            m = re.search(r"part of the \*\*([^*]+)\*\* extension", doc.get("extensionInformation") or "")
            if m:
                gext = m.group(1)
            for c in doc.get("directCommands") or []:
                ext = gext
                m = re.search(r"part of the \*\*([^*]+)\*\* extension", c.get("extensionInformation") or "")
                if m:
                    ext = m.group(1)
                npar = len(c.get("requiredParameters") or []) + len(c.get("optionalParameters") or [])
                nex = len(c.get("examples") or [])
                cmds.setdefault(c["name"], []).append((c.get("status", ""), c.get("sourceType", ""), ext, npar, nex))
    groups = {}
    with open(oc, "w", encoding="utf-8") as f:
        f.write("command\tgroup\tstatus\tsource\textension\tn_params\tn_examples\n")
        for name in sorted(cmds):
            g = name.split()[1] if len(name.split()) > 1 else name
            for st, src, ext, npar, nex in cmds[name]:
                f.write(f"{name}\t{g}\t{st}\t{src}\t{ext}\t{npar}\t{nex}\n")
            d = groups.setdefault(g, {"n": 0, "core": 0, "ext": 0, "pre": 0, "exp": 0, "dep": 0, "exts": set()})
            d["n"] += 1
            srcs = {s for _, s, _, _, _ in cmds[name]}
            sts = " ".join(s for s, _, _, _, _ in cmds[name])
            d["core"] += "Core" in srcs
            d["ext"] += "Extension" in srcs
            d["pre"] += "Preview" in sts
            d["exp"] += "Experimental" in sts
            d["dep"] += "Deprecated" in sts
            d["exts"] |= {e for _, _, e, _, _ in cmds[name] if e}
    with open(og, "w", encoding="utf-8") as f:
        f.write("group\tn_commands\tn_core\tn_extension\tn_preview\tn_experimental\tn_deprecated\tsource\textensions\n")
        for g, d in sorted(groups.items()):
            src = "core+extension" if d["core"] and d["ext"] else ("core" if d["core"] else "extension")
            f.write(f"{g}\t{d['n']}\t{d['core']}\t{d['ext']}\t{d['pre']}\t{d['exp']}\t{d['dep']}\t{src}\t{','.join(sorted(d['exts']))}\n")
    names = set(cmds)
    core = {n for n in names if any(x[1] == "Core" for x in cmds[n])}
    ext = {n for n in names if any(x[1] == "Extension" for x in cmds[n])}
    allext = {x[2] for v in cmds.values() for x in v if x[2]}
    print(f"yaml_fallback_files={len(bad)}", *[os.path.relpath(b, root) for b in bad[:5]])
    print(f"yml_files={nfiles} command_names={len(names)} entries={sum(len(v) for v in cmds.values())} "
          f"core={len(core)} extension={len(ext)} both={len(core & ext)} ext_only={len(ext - core)} "
          f"top_groups={len(groups)} core_groups={sum(1 for d in groups.values() if d['core'])} "
          f"extension_only_groups={sum(1 for d in groups.values() if not d['core'])} extensions={len(allext)} "
          f"preview={sum(d['pre'] for d in groups.values())} experimental={sum(d['exp'] for d in groups.values())} "
          f"deprecated={sum(d['dep'] for d in groups.values())}")
    if core_dump:
        dump = set()
        for line in open(core_dump, encoding="utf-8").read().splitlines()[1:]:
            dump.add("az " + line.split("\t")[0])
        print(f"core_dump={len(dump)} docs_core={len(core)} in_dump_not_docs={len(dump - core)} in_docs_not_dump={len(core - dump)}")
        for n in sorted(dump - core)[:15]:
            print("  dump-only:", n)
        for n in sorted(core - dump)[:15]:
            print("  docs-only:", n)


if __name__ == "__main__":
    main()
