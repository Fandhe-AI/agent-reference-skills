"""azure-* の網羅照合（Azure Phase 0-11。AWS の check_operations.py / check_assign.py、GCP の check_gcp_coverage.py の Azure 版）。
受入基準「全 REST operation・全 az コマンド・RBAC の欠落 0、割り当ての孤児 0・重複 0」を機械で確かめる。

割り当て表 ASSIGN_TSV の列: kind, id, skill（kind は rest / az / rbac。part A の表を make_assign_from_a.py でこの形にする。
skill は担当スキル名か OUT。`a;b` は宣言した共有で重複に数えない）。`--provisional` を付けると ASSIGN_TSV の代わりに estimate.py の仮割り当て規則を使う。
id の形: rest = rest_providers.tsv の spec_path、az = トップレベルのグループ名（`storage`）、rbac = provider 名（大文字小文字無視）。

Usage:
  python3 -I check_coverage.py assign DATA_DIR (ASSIGN_TSV | --provisional)
      inventories（rest_providers / az_groups / rbac_ops_by_provider）の全 id がちょうど 1 回割り当てられているか（孤児・重複・余剰）
  python3 -I check_coverage.py rest DATA_DIR (ASSIGN_TSV | --provisional) SKILLS_ROOT SKILL
      担当 spec unit の収録 operation（rest_ops.tsv）が、`source:` に
      `https://github.com/Azure/azure-rest-api-specs/blob/<sha>/specification/<spec_path>/...` を持つページの
      `### `<operationId>`` 見出しで全件あるか（unit 単位。operationId は unit 間で重複するため）
  python3 -I check_coverage.py az DATA_DIR (ASSIGN_TSV | --provisional) SKILLS_ROOT SKILL [--core-only]
      担当グループの全コマンドが `### az <command>` 見出しで全件あるか（--core-only は拡張のみのコマンドを除外）
  python3 -I check_coverage.py rbac DATA_DIR (ASSIGN_TSV | --provisional) SKILLS_ROOT SKILL
      担当 provider の全 operation（rbac_ops.tsv）が references/rbac/ に `| `<op>` |` 行で全件あり、
      担当ロール（rbac_roles.tsv。ロールの先頭 provider で割り当て）の GUID が references/rbac/ に全件あるか
`az role definition list` / `az provider operation list` はログインが要るため使わない。RBAC の正は rbac_inventory.py の
出力（公開 CC-BY-4.0 の MicrosoftDocs/azure-docs、SHA pin）。終了コード: 欠落・孤児・重複が 1 件でもあれば 1。
"""
import collections
import csv
import glob
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def rows(d, fn):
    return list(csv.DictReader(open(os.path.join(d, fn), encoding="utf-8"), delimiter="\t"))


def load_assign(arg):
    """(kind, id) -> [skill, ...]（重複検出のため list）。--provisional は estimate.py の規則を関数として返す。"""
    if arg == "--provisional":
        src = open(os.path.join(HERE, "estimate.py"), encoding="utf-8").read().split("def main():")[0]
        ns = {"__name__": "estimate_rules"}
        saved = sys.argv
        sys.argv = ["estimate.py", "."]
        try:
            exec(compile(src, "estimate.py", "exec"), ns)
        finally:
            sys.argv = saved
        return None, ns["assign"]
    t = collections.defaultdict(list)
    for r in csv.DictReader(open(arg, encoding="utf-8"), delimiter="\t"):
        k = (r["kind"], r["id"].lower() if r["kind"] == "rbac" else r["id"])
        # skill 列の `a;b` は宣言した共有（part A の assign_rbac_ops.tsv の Microsoft.Authorization 等）。1 行に書かれた共有は
        # 重複に数えず、同じ id が別の行に現れたときだけ重複とする
        t[k].append(r["skill"])
    return t, None


def rest_ident(p):
    parts = p["spec_path"].split("/")
    return p["provider"] if p["plane"] == "resource-manager" else parts[0] + "/" + (parts[2] if len(parts) > 2 else "")


def owner(table, fn, kind, ident):
    """担当スキルの一覧。宣言した共有（`a;b`）は展開する。"""
    if table is None:
        return [fn(kind, ident, None)]
    key = ident.lower() if kind == "rbac" else ident
    return [x for v in table.get((kind, key), []) for x in v.split(";") if x]


def owner_rows(table, kind, ident):
    """割り当て表で同じ id を持つ行の数（宣言した共有は 1 行）。"""
    key = ident.lower() if kind == "rbac" else ident
    return table.get((kind, key), []) if table is not None else []


def skill_text(root, skill, sub=None):
    base = os.path.join(root, skill, *(sub or []))
    return "".join(open(p, encoding="utf-8").read() + "\n" for p in glob.glob(os.path.join(base, "**", "*.md"), recursive=True))


def main():
    mode, d, asg = sys.argv[1], sys.argv[2], sys.argv[3]
    table, fn = load_assign(asg)
    prov = rows(d, "rest_providers.tsv")
    # rest は spec_path 単位で割り当てる（assign.tsv）。仮割り当てでは provider 名の規則で決める
    rest_key = (lambda p: p["spec_path"]) if table is not None else rest_ident
    if mode == "assign":
        orphans, dups, shared, n = [], [], [], 0
        inv = [("rest", rest_key(p)) for p in prov] + [("az", r["group"]) for r in rows(d, "az_groups.tsv")] + \
              [("rbac", r["provider"]) for r in rows(d, "rbac_ops_by_provider.tsv")]
        seen = set()
        for kind, ident in inv:
            k = (kind, ident.lower() if kind == "rbac" else ident)
            if k in seen:
                continue
            seen.add(k)
            n += 1
            o = owner(table, fn, kind, ident)
            if not o or o == ["UNASSIGNED"]:
                orphans.append(f"{kind}:{ident}")
            elif table is not None and len(set(owner_rows(table, kind, ident))) > 1:
                dups.append(f"{kind}:{ident} -> {sorted(set(owner_rows(table, kind, ident)))}")
            elif table is None and len(set(o)) > 1:
                dups.append(f"{kind}:{ident} -> {sorted(set(o))}")
            elif len(set(o)) > 1:
                shared.append(f"{kind}:{ident} -> {';'.join(o)}")
        extra = []
        if table is not None:
            extra = [f"{k[0]}:{k[1]}" for k in table if k not in seen]
        by = collections.Counter(owner(table, fn, k, i)[0] if owner(table, fn, k, i) else "-" for k, i in seen)
        print(f"ids {n} orphans {len(orphans)} {orphans[:8]} duplicates {len(dups)} {dups[:5]} extra {len(extra)} {extra[:5]} "
              f"declared_shared {len(shared)} {shared[:5]}")
        print("per skill:", dict(sorted(by.items())))
        sys.exit(1 if orphans or dups or extra else 0)
    root, skill = sys.argv[4], sys.argv[5]
    miss, n = [], 0
    if mode == "rest":
        # operationId はスキル内の unit 間で重複する（Operations_List 等。2026-12-02 実測で同一スキル内の重複 1,202 種）。
        # そのため見出しは「source: に spec_path を含むページ」単位で集め、(spec_path, operationId) で照合する。
        mine = {p["spec_path"] for p in prov if skill in owner(table, fn, "rest", rest_key(p))}
        heads = collections.defaultdict(set)
        for pth in glob.glob(os.path.join(root, skill, "**", "*.md"), recursive=True):
            t = open(pth, encoding="utf-8").read()
            src = re.search(r"^source:\s*(\S+)", t[:2000], re.M)
            if not src:
                continue
            hs = set(re.findall(r"^### `([^`]+)`\s*$", t, re.M))
            # source: の spec_path は完全一致で取る（前方一致だと .../Inventory が .../Inventory/preview/2026-03-19-preview の
            # ページを自分の分として数えてしまう。2026-12-02 に修正）。readme の無い unit は tree URL
            mm = re.search(r"/specification/(.+?)(?:/readme\.md)?$", src.group(1))
            if mm and mm.group(1) in mine:
                heads[mm.group(1)] |= hs
        for r in rows(d, "rest_ops.tsv"):
            if r["spec_path"] in mine:
                n += 1
                if r["operationId"] not in heads[r["spec_path"]]:
                    miss.append(f'{r["spec_path"]}:{r["operationId"]}')
        print(f"{skill}: rest units {len(mine)} operations {n} missing={len(miss)} {miss[:5]}")
    elif mode == "az":
        core_only = "--core-only" in sys.argv
        heads = set(re.findall(r"^### `?(az [^`\n]+?)`?\s*$", skill_text(root, skill), re.M))
        names = collections.defaultdict(set)
        for r in rows(d, "az_commands.tsv"):
            names[r["command"]].add(r["source"])
            names[r["command"]].add("@" + r["group"])
        for c, s in sorted(names.items()):
            g = next(x[1:] for x in s if x.startswith("@"))
            if skill not in owner(table, fn, "az", g) or (core_only and "Core" not in s):
                continue
            n += 1
            if c not in heads:
                miss.append(c)
        print(f"{skill}: az commands {n}{' (core only)' if core_only else ''} missing={len(miss)} {miss[:5]}")
    elif mode == "rbac":
        txt = skill_text(root, skill, ["references", "rbac"])
        ops_have = set(x.lower() for x in re.findall(r"^\| `([^`]+)` \|", txt, re.M))
        nr = mr = 0
        for r in rows(d, "rbac_ops.tsv"):
            if skill in owner(table, fn, "rbac", r["provider"]):
                n += 1
                if r["operation"].lower() not in ops_have:
                    miss.append(r["operation"])
        # ロールの担当は part A の assign_rbac_roles.tsv（ロールの providers の担当スキルの集合）があればそれを使う。
        # 見積もり（estimate2.py）と同じ規則。無い（仮割り当て）ときだけ先頭 provider の規則
        role_owner = {}
        if table is not None and os.path.isfile(os.path.join(d, "assign_rbac_roles.tsv")):
            # decisions.md（2026-12-02）: 担当の無いロール（ORPHAN、または OUT だけ）は azure-rbac-identity（gen_rbac.py と同じ規則）
            for r in rows(d, "assign_rbac_roles.tsv"):
                sk_ = [x for x in r["skills"].split(";") if x and x not in ("OUT", "ORPHAN")]
                if not sk_:
                    sk_.append("azure-rbac-identity")
                role_owner[r["id"]] = sk_
        for r in rows(d, "rbac_roles.tsv"):
            ps = [p for p in r["providers"].split(",") if p and p.lower() not in (
                "microsoft.authorization", "microsoft.resources", "microsoft.insights", "microsoft.support",
                "microsoft.resourcehealth", "microsoft.features")]
            owners = role_owner.get(r["id"]) if role_owner else owner(table, fn, "rbac", ps[0] if ps else "Microsoft.Authorization")
            if skill in (owners or []):
                nr += 1
                if r["id"] not in txt:
                    mr += 1
                    miss.append("role:" + r["role"])
        print(f"{skill}: rbac operations {n} roles {nr} missing={len(miss)} (roles {mr}) {miss[:5]}")
    else:
        sys.exit(f"unknown mode {mode}")
    sys.exit(1 if miss or n == 0 else 0)


if __name__ == "__main__":
    main()
