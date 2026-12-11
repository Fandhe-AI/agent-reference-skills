"""Azure RBAC の組み込みロールと resource provider operations の棚卸し（Azure Phase 0 / 0-11 の RBAC 照合の正）。

`az role definition list` / `az provider operation list` はログインが要るため使わない。代わりに公開 CC-BY-4.0 の
MicrosoftDocs/azure-docs（Learn の "Azure built-in roles" と "Azure resource provider operations" の原本、
`articles/role-based-access-control/`）を SHA pin で読む。

Usage:
  python3 -I rbac_inventory.py RBAC_DIR OUT_ROLES_TSV OUT_OPS_BY_PROVIDER_TSV [OUT_OPS_TSV]

RBAC_DIR = `articles/role-based-access-control`（built-in-roles.md / built-in-roles/*.md / permissions/*.md）
roles: built-in-roles/<category>.md の `## <role>` 節にある ```json の roleName / name(GUID) / permissions を読む。
ops:   permissions/<category>.md の `## <provider>` 節の表。見出し行 `| Action |` と `| **DataAction** |` で種別を切り替える。
"""
import json
import os
import re
import sys


def main():
    d, out_roles, out_prov = sys.argv[1:4]
    out_ops = sys.argv[4] if len(sys.argv) > 4 else None
    roles = []
    idx_n = len(re.findall(r"^> \| <a name=", open(os.path.join(d, "built-in-roles.md"), encoding="utf-8").read(), re.M))
    for fn in sorted(os.listdir(os.path.join(d, "built-in-roles"))):
        if not fn.endswith(".md"):
            continue
        cat = fn[:-3]
        txt = open(os.path.join(d, "built-in-roles", fn), encoding="utf-8").read()
        for sec in re.split(r"^## ", txt, flags=re.M)[1:]:
            title = sec.splitlines()[0].strip()
            if title.lower() in ("next steps", "related content"):
                continue
            m = re.search(r"```json\n(.*?)\n```", sec, re.S)
            if not m:
                roles.append([title, "-", cat, "-", "-", "-", "-", "-", "no-json"])
                continue
            j = json.loads(m.group(1))
            p = (j.get("permissions") or [{}])[0]
            acts = p.get("actions", []) + p.get("dataActions", [])
            provs = sorted({a.split("/")[0] for a in acts if "/" in a})
            roles.append([j.get("roleName", title), j.get("name", ""), cat, str(len(p.get("actions", []))),
                          str(len(p.get("notActions", []))), str(len(p.get("dataActions", []))),
                          str(len(p.get("notDataActions", []))), ",".join(provs), ""])
    with open(out_roles, "w", encoding="utf-8") as f:
        f.write("role\tid\tcategory\tn_actions\tn_not_actions\tn_data_actions\tn_not_data_actions\tproviders\tnote\n")
        for r in roles:
            f.write("\t".join(r) + "\n")
    prov = {}
    ops = []
    for fn in sorted(os.listdir(os.path.join(d, "permissions"))):
        if not fn.endswith(".md"):
            continue
        cat = fn[:-3]
        cur, kind, svc = None, "Action", ""
        for line in open(os.path.join(d, "permissions", fn), encoding="utf-8"):
            if line.startswith("## "):
                cur, kind, svc = line[3:].strip(), "Action", ""
                # permissions/<category>.md の末尾の `## Next steps` 等は provider 節ではない（18 ファイルに 1 つずつ。2026-12-02 part A の指摘）
                if cur.lower() in ("next steps", "related content"):
                    cur = None
                    continue
                prov.setdefault((cur, cat), {"svc": "", "a": 0, "da": 0})
                continue
            if cur is None:
                continue
            if line.startswith("Azure service:"):
                prov[(cur, cat)]["svc"] = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", line.split(":", 1)[1]).strip()
            if re.match(r"^> \| \*?\*?DataAction\*?\*? \|", line):
                kind = "DataAction"
            elif re.match(r"^> \| \*?\*?Action\*?\*? \|", line):
                kind = "Action"
            m = re.match(r"^> \| `([^`]+)` \|", line)
            if m:
                prov[(cur, cat)]["da" if kind == "DataAction" else "a"] += 1
                ops.append([cur, cat, kind, m.group(1)])
    with open(out_prov, "w", encoding="utf-8") as f:
        f.write("provider\tcategory\tazure_service\tn_actions\tn_data_actions\n")
        for (p, c), v in sorted(prov.items(), key=lambda x: x[0][0].lower()):
            f.write(f"{p}\t{c}\t{v['svc']}\t{v['a']}\t{v['da']}\n")
    if out_ops:
        with open(out_ops, "w", encoding="utf-8") as f:
            f.write("provider\tcategory\tkind\toperation\n")
            for r in ops:
                f.write("\t".join(r) + "\n")
    print(f"roles_index_rows={idx_n} role_sections={len(roles)} roles_with_json={sum(1 for r in roles if r[1] != '-')} "
          f"unique_role_ids={len({r[1] for r in roles if r[1] != '-'})} providers={len({p for p, _ in prov})} "
          f"provider_sections={len(prov)} actions={sum(v['a'] for v in prov.values())} "
          f"data_actions={sum(v['da'] for v in prov.values())} unique_operations={len({r[3].lower() for r in ops})}")


if __name__ == "__main__":
    main()
