"""Azure RBAC の機械生成ページ（layout.md §3.3）。MicrosoftDocs/azure-docs（CC BY 4.0、SHA pin）の
`articles/role-based-access-control/permissions/<category>.md`（provider operations）と `built-in-roles/<category>.md`（組み込みロール）から、
各スキルの `references/rbac/{README.md,<provider-slug>.md,roles-N.md}` を書く。ログイン（az role definition list 等）は使わない。

- provider の担当は assign_rbac_ops.tsv（`a;b` は共有で全員に書く、OUT は書かない）、ロールの担当は assign_rbac_roles.tsv
  （ユーザー決定: 各スキルに載せる）。
- 原文の表・説明・ロール定義 JSON は verbatim。変換は 2 点だけ: サイト相対リンク（/azure/...）を https://learn.microsoft.com/en-us/ の
  絶対 URL にする、ページ間の相対リンク（../permissions/x.md#y）をリンクでなくコードにする（スキル外を指して壊れるため）。
- provider ページには原典にコードが無い。--ops-fence az-example（既定）は az リファレンスの `az provider operation show` の例を
  `Snippet taken from` 付きで借りる。none なら fence なし（report に列挙）。

Usage:
  python3 -I gen_rbac.py RBAC_DIR CLI_YAML_ROOT DATA_DIR OUT_DIR [--ops-fence az-example|none] [--skills a,b] [--allow-existing]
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
from gen_common import (CLI_DOCS_SHA, RBAC_DOCS_SHA, RETRIEVED, code, page, pack, readme, require_empty, write)  # noqa: E402

BLOB = f"https://github.com/MicrosoftDocs/azure-docs/blob/{RBAC_DOCS_SHA}/articles/role-based-access-control/"
LEARN = "https://learn.microsoft.com/en-us"


def fix_links(s):
    s = re.sub(r"\]\((/[^)\s]*)\)", lambda m: f"]({LEARN}{m.group(1)})", s)
    # ../permissions/storage.md#microsoftstorage のような相対リンクは、リンクを外してコードにする（[Microsoft.Storage](..)/x → `Microsoft.Storage/x`）
    s = re.sub(r"\[([^\]]+)\]\((?!https?:)[^)\s]*\)(\S*)", lambda m: f"`{m.group(1)}{m.group(2)}`", s)
    return s


def star(l):
    """operation 表の説明セルの単独の `*`（"models.* Get ...*" のような原文）を `\\*` にする。原文どおりだと強調の区切りになり
    MD037 になる（Learn でも強調として描画される箇所で、文字としての `*` を残すための最小の変更）。`**` とコードスパンは触らない。"""
    if not l.startswith("| `"):
        return l
    parts = re.split(r"(`[^`]*`)", l)
    return "".join(x if i % 2 else re.sub(r"(?<![*\\])\*(?!\*)", r"\\*", x) for i, x in enumerate(parts))


def unquote(lines):
    return [re.sub(r"^>\s?", "", l) for l in lines if not re.match(r"^>\s*\[!div", l)]


def parse_permissions(d):
    res = {}
    for fn in sorted(os.listdir(os.path.join(d, "permissions"))):
        txt = open(os.path.join(d, "permissions", fn), encoding="utf-8").read()
        for sec in re.split(r"^## ", txt, flags=re.M)[1:]:
            lines = sec.split("\n")
            prov = lines[0].strip()
            if prov.lower() in ("next steps", "related content"):
                continue
            res[prov] = {"file": "permissions/" + fn, "lines": lines[1:], "anchor": prov.lower().replace(".", "")}
    return res


def parse_roles(d):
    res = {}
    for fn in sorted(os.listdir(os.path.join(d, "built-in-roles"))):
        txt = open(os.path.join(d, "built-in-roles", fn), encoding="utf-8").read()
        for sec in re.split(r"^## ", txt, flags=re.M)[1:]:
            lines = sec.split("\n")
            title = lines[0].strip()
            m = re.search(r"```json\n(.*?)\n```", sec, re.S)
            if not m:
                continue
            j = json.loads(m.group(1))
            res[j["name"]] = {"title": title, "file": "built-in-roles/" + fn, "body": sec[len(lines[0]) + 1:], "json": j}
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("rbac_dir")
    ap.add_argument("cli_root")
    ap.add_argument("data")
    ap.add_argument("out")
    ap.add_argument("--ops-fence", default="none", choices=["az-example", "none"])
    ap.add_argument("--skills", default="")
    ap.add_argument("--allow-existing", action="store_true")
    a = ap.parse_args()
    if not a.allow_existing:
        require_empty(a.out)
    want = set(x for x in a.skills.split(",") if x)
    perms = parse_permissions(a.rbac_dir)
    roles = parse_roles(a.rbac_dir)
    # 借用する az の例（provider/operation.yml の az provider operation show の examples[0]）
    ex = None
    yml = os.path.join(a.cli_root, "provider", "operation.yml")
    for c in (yaml.safe_load(open(yml, encoding="utf-8")) or {}).get("directCommands") or []:
        if c["name"] == "az provider operation show" and c.get("examples"):
            ex = (c["examples"][0]["summary"], c["examples"][0]["syntax"])
    ex_src = f"https://github.com/MicrosoftDocs/azure-docs-cli/blob/{CLI_DOCS_SHA}/docs-ref-autogen/Latest-version/latest/provider/operation.yml"
    # decisions.md（2026-12-02 コーディネーター決定）: 担当の無いロール（Phase 0 の表で ORPHAN、または OUT だけ）は azure-rbac-identity
    ORPHAN_TO = "azure-rbac-identity"
    rep = open(os.path.join(a.out, "rbac_report.txt"), "w", encoding="utf-8")
    orphans = []
    pown = collections.defaultdict(list)
    for r in csv.DictReader(open(os.path.join(a.data, "assign_rbac_ops.tsv"), encoding="utf-8"), delimiter="\t"):
        pown[r["provider"]] = [s for s in r["skills"].split(";") if s and s not in ("OUT", "ORPHAN")]
    rown = {}
    for r in csv.DictReader(open(os.path.join(a.data, "assign_rbac_roles.tsv"), encoding="utf-8"), delimiter="\t"):
        sk_ = [s for s in r["skills"].split(";") if s and s not in ("OUT", "ORPHAN")]
        if not sk_:
            if ORPHAN_TO not in sk_:
                sk_.append(ORPHAN_TO)
            orphans.append((r["id"], r["role"]))
        rown[r["id"]] = sk_
    tot = collections.Counter()
    rows = collections.defaultdict(list)
    missing_prov = [p for p in pown if p not in perms]
    for p in missing_prov:
        rep.write(f"ASSIGNED PROVIDER NOT IN DOCS {p}\n")
    no_fence = []
    for prov in sorted(perms, key=str.lower):
        sk = [s for s in pown.get(prov, []) if not want or s in want]
        if prov not in pown:
            rep.write(f"UNASSIGNED PROVIDER {prov}\n")
        if not sk:
            continue
        P = perms[prov]
        body = [star(l) for l in fix_links("\n".join(unquote(P["lines"]))).strip("\n").split("\n")]
        n_ops = sum(1 for l in body if re.match(r"^\| `[^`]+` \|", l))
        # 表を区切り（Action / DataAction）の直前で分けられるよう、本文を「表の前の文」と行に分ける
        intro, table = [], []
        for l in body:
            (table if (l.startswith("|") or table) else intro).append(l)
        slug = prov.lower().replace(".", "-")
        chunks = pack([(i, l + "\n") for i, l in enumerate(table)], frame=(60, 6000)) if table else [[]]
        src = BLOB + P["file"]
        for ci, ch in enumerate(chunks, 1):
            tl = [l.rstrip("\n") for _, l in ch]
            if ci > 1 and tl and not tl[0].startswith("| ---"):
                # 続きのページにも表の見出しを付ける（直前の見出し行を探す）
                hdr = next((table[i - 1], table[i]) for i in range(len(table) - 1, 0, -1) if table[i].startswith("| ---") and i <= ch[0][0])
                if tl[0].startswith("| **"):
                    tl = list(hdr) + tl
                else:
                    tl = list(hdr) + tl
            usage = "\n".join(intro).strip("\n").split("\n") if ci == 1 else [f"Continuation of the `{prov}` operations table."]
            if a.ops_fence == "az-example" and ex:
                usage += ["", f"Snippet taken from {ex_src} (the `az provider operation show` example of the Azure CLI reference; "
                          "the example names `Microsoft.Storage`, replace it with the namespace of this page):", "",
                          "```azurecli", ex[1].rstrip("\n"), "```"]
            else:
                no_fence.append(f"{slug}")
                # decisions.md（2026-12-02、AWS と同じ例外）: 原典に例が無い provider ページは fence を省き、その理由を Notes に書く
            notes = [f"- Source: {src} (MicrosoftDocs/azure-docs commit {RBAC_DOCS_SHA}, section `{prov}`, retrieved {RETRIEVED})",
                     "- Generated from the Azure resource provider operations article (CC BY 4.0) by a script: the operation tables are copied "
                     "verbatim; site-relative links were made absolute (https://learn.microsoft.com/en-us/...), and a lone `*` in a "
                     "description is escaped so that it is shown as a character."]
            if not (a.ops_fence == "az-example" and ex):
                notes.append("- No official example: the resource provider operations article lists operations and descriptions only, "
                             "without code.")
            name = f"{slug}.md" if len(chunks) == 1 else f"{slug}-{ci}.md"
            title = f"{prov} permissions" + (f" (part {ci}/{len(chunks)})" if len(chunks) > 1 else "")
            t = page(src, title, usage, tl, notes, ["- [README](./README.md)"])
            for s in sk:
                write(os.path.join(a.out, s, "references", "rbac", name), t)
                rows[s].append((code(prov) + (f" (part {ci})" if len(chunks) > 1 else ""),
                                f"Resource provider operations ({n_ops} in total)", name))
        tot["providers"] += 1
        tot["provider_ops"] += n_ops
        tot["provider_pages"] += len(chunks) * len(sk)
    # ロール
    by_skill = collections.defaultdict(list)
    for rid, R in roles.items():
        sk = [s for s in rown.get(rid, []) if not want or s in want]
        if rid not in rown:
            rep.write(f"ROLE NOT IN assign_rbac_roles.tsv {rid} {R['title']}\n")
        if not rown.get(rid):
            rep.write(f"ROLE WITHOUT SKILL {rid} {R['title']}\n")
            tot["roles_without_skill"] += 1
        for s in sk:
            by_skill[s].append(rid)
        tot["roles"] += 1 if sk else 0
    for s, rids in sorted(by_skill.items()):
        items = []
        for rid in sorted(rids, key=lambda x: roles[x]["title"].lower()):
            R = roles[rid]
            b = fix_links("\n".join(unquote(R["body"].split("\n")))).strip("\n")
            items.append((rid, f"### {R['title']}\n\n- ID: `{rid}`\n\n{b}\n\n"))
        parts = pack(items, frame=(40, 3000))
        for i, pg in enumerate(parts, 1):
            files = sorted({roles[r]["file"] for r, _ in pg})
            src = BLOB + files[0]
            notes = [f"- Source: {BLOB}{f} (MicrosoftDocs/azure-docs commit {RBAC_DOCS_SHA}, retrieved {RETRIEVED})" for f in files]
            notes.append("- Generated from the Azure built-in roles articles (CC BY 4.0) by a script: each role's description, permission table "
                         "and role definition JSON are copied verbatim; site-relative links were made absolute, and links to the "
                         "permissions articles were replaced with inline code.")
            first, last = roles[pg[0][0]]["title"], roles[pg[-1][0]]["title"]
            usage = [f"Azure built-in roles assigned to this skill, `{first}` to `{last}`. Each role ends with its role definition JSON as published."]
            name = f"roles-{i}.md"
            write(os.path.join(a.out, s, "references", "rbac", name),
                  page(src, "Azure built-in roles" + (f" (part {i}/{len(parts)})" if len(parts) > 1 else ""), usage, ["".join(t for _, t in pg)],
                       notes, ["- [README](./README.md)"]))
            rows[s].append((f"Built-in roles (part {i})" if len(parts) > 1 else "Built-in roles",
                            f"{len(pg)} roles: {', '.join(roles[r]['title'] for r, _ in pg[:4])}" + (" …" if len(pg) > 4 else ""), name))
            tot["role_pages"] += 1
        tot["role_entries"] += len(rids)
    for s, rr in rows.items():
        write(os.path.join(a.out, s, "references", "rbac", "README.md"), readme("rbac", rr))
    for rid, rn in orphans:
        rep.write(f"ORPHAN ROLE -> {ORPHAN_TO}: {rid} {rn}\n")
    rep.write(f"TOTAL {dict(tot)}\npages without a fence {len(no_fence)} {no_fence[:20]}\n")
    rep.close()
    print(f"rbac: {dict(tot)} provider pages without fence={len(no_fence)} roles parsed={len(roles)} providers parsed={len(perms)}")


if __name__ == "__main__":
    main()
