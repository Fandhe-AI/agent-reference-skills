"""check_skills.py / check_coverage.py の自己テスト（Azure Phase 0-11 / 0-12）。合成スキルを OUT_DIR に作り、
正常系（終了コード 0）と注入した不良（終了コード 1、注入した種類ごとに検出されること）を確かめる。

Usage: python3 -I selftest_checks.py DATA_DIR OUT_DIR
OUT_DIR は scratch 配下の空ディレクトリ（ファイルは上書きするだけで消さない。不良版は別ディレクトリに作る）。
"""
import csv
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
D, OUT = sys.argv[1], sys.argv[2]
SK = "azure-governance-cost"  # 複数 unit（Operations_List が重複）を持つスキルで試す
DESC = ("Microsoft Azure (learn.microsoft.com/azure) の Azure Functions ホスティング (Flex Consumption / Premium / "
        "Dedicated)・トリガーとバインディング・host.json・Durable Functions・az functionapp。")
LIC = ("# License and attribution\n\nCC BY 4.0 ... MIT License ... Microsoft Corporation\n\n"
       "## 3. Microsoft Entra documentation: CC BY 4.0 and MIT\n\n## 4. MPL-2.0\n\nMozilla Public License Version 2.0\n")
# make_license.py の条件付きの節（2026-12-02 追加の検査）を欠いた LICENSE
LIC_NO_ENTRA = LIC.replace("Microsoft Entra documentation", "x")
LIC_NO_MPL = LIC.replace("Mozilla Public License Version 2.0", "x")


def w(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def page(title, heads, src="https://learn.microsoft.com/en-us/azure/azure-functions/functions-overview",
         fence=True, notes=True, extra="", note_extra=""):
    body = [f"---\nsource: {src}\n---\n", f"# {title}\n", "## Signature / Usage\n"]
    for h in heads:
        body.append(h + "\n")
    if fence:
        body.append("```bash\naz functionapp list\n```\n")
    body.append(extra)
    if notes:
        body.append("## Notes\n\n- Source: https://learn.microsoft.com/en-us/azure/azure-functions/functions-overview "
                    + ("(retrieved 2026-12-02)\n" if notes == "no_ident" else
                       "(retrieved 2026-12-02, git_commit_id 9298d458ee874966f4d2b0570adfc1d051246b8e)\n") + note_extra)
    body.append("## Related\n\n- [README](README.md)\n")
    return "\n".join(body)


AKS = "https://learn.microsoft.com/en-us/azure/aks/what-is-aks"
ENTRA = "https://learn.microsoft.com/en-us/entra/identity/managed-identities-azure-resources/overview"
AZRM = "https://github.com/hashicorp/terraform-provider-azurerm/blob/v5.15.0/website/docs/r/storage_account.html.markdown"
# 注入名 → source（decisions.md の tier 決定の検査用）
SRC = {"tier2_source": AKS, "tier2_marker_ok": AKS, "tier2_long_prose": AKS, "tier3_no_attr": ENTRA, "tier3_ok": ENTRA,
       "azurerm_no_mpl": AZRM, "azurerm_ok": AZRM, "lic_no_mpl": AZRM, "lic_no_entra": ENTRA}
NOT_TR = "- Not transcribed: the Microsoft Learn page has no explicit license (tier 2); only its URL and headings are listed.\n"
NOTE_EXTRA = {"tier2_marker_ok": NOT_TR, "tier2_long_prose": NOT_TR,
              "tier3_ok": "- License: CC BY 4.0 (text) and MIT (code), Microsoft Corporation (entra-docs).\n",
              "azurerm_ok": "- License: MPL-2.0 (hashicorp/terraform-provider-azurerm v5.15.0).\n",
              "lic_no_mpl": "- License: MPL-2.0 (hashicorp/terraform-provider-azurerm v5.15.0).\n",
              "lic_no_entra": "- License: CC BY 4.0 (text) and MIT (code), Microsoft Corporation (entra-docs).\n"}


def build(root, inject=()):
    d = os.path.join(root, SK)
    desc = DESC
    if "desc_banned" in inject:
        desc = "Microsoft Azure (learn.microsoft.com/azure) の Functions ホスティング。"
    if "desc_long" in inject:
        desc = DESC + "x" * 400
    keys = "name: %s\ndescription: >\n  %s\nuser-invocable: false\n" % (SK, desc)
    if "fm_extra_key" in inject:
        keys += "model: sonnet\n"
    w(os.path.join(d, "SKILL.md"), f"---\n{keys}---\n\n# {SK}\n\n出典とライセンスは [LICENSE.md](LICENSE.md)。\n")
    w(os.path.join(d, "LICENSE.md"), LIC_NO_MPL if "lic_no_mpl" in inject else LIC_NO_ENTRA if "lic_no_entra" in inject else LIC)
    # REST / az / RBAC の見出しを inventories から作る（仮割り当て）
    sys.path.insert(0, HERE)
    src = open(os.path.join(HERE, "estimate.py"), encoding="utf-8").read().split("def main():")[0]
    ns = {"__name__": "rules"}
    saved, sys.argv = sys.argv, ["estimate.py", D]
    exec(compile(src, "estimate.py", "exec"), ns)
    sys.argv = saved
    assign = ns["assign"]
    prov = {r["spec_path"]: r for r in csv.DictReader(open(os.path.join(D, "rest_providers.tsv")), delimiter="\t")}

    def ident(p):
        parts = p["spec_path"].split("/")
        return p["provider"] if p["plane"] == "resource-manager" else parts[0] + "/" + (parts[2] if len(parts) > 2 else "")
    ops = [(r["spec_path"], r["operationId"]) for r in csv.DictReader(open(os.path.join(D, "rest_ops.tsv")), delimiter="\t")
           if assign("rest", ident(prov[r["spec_path"]]), None) == SK]
    cmds = sorted({r["command"] for r in csv.DictReader(open(os.path.join(D, "az_commands.tsv")), delimiter="\t")
                   if assign("az", r["group"], None) == SK})
    rops = [r["operation"] for r in csv.DictReader(open(os.path.join(D, "rbac_ops.tsv")), delimiter="\t")
            if assign("rbac", r["provider"], None) == SK]
    roles = []
    for r in csv.DictReader(open(os.path.join(D, "rbac_roles.tsv")), delimiter="\t"):
        ps = [p for p in r["providers"].split(",") if p and p.lower() not in (
            "microsoft.authorization", "microsoft.resources", "microsoft.insights", "microsoft.support",
            "microsoft.resourcehealth", "microsoft.features")]
        if assign("rbac", ps[0] if ps else "Microsoft.Authorization", None) == SK:
            roles.append(r["id"])
    if "missing_rest" in inject:
        ops = ops[1:]
    if "missing_rest_dup" in inject:
        # 同じ operationId が別 unit にあるもの（Operations_List 等）を 1 unit からだけ消す。全体集合で照合すると見逃す
        cnt = {}
        for sp, o in ops:
            cnt[o] = cnt.get(o, 0) + 1
        dup = next(x for x in ops if cnt[x[1]] > 1)
        ops = [x for x in ops if x != dup]
    if "missing_az" in inject:
        cmds = cmds[1:]
    if "missing_rbac" in inject:
        rops = rops[1:]
    readme = "# REST\n\n| Name | Description | Path |\n| --- | --- | --- |\n| ops | ops | [ops.md](ops.md) |\n"
    rest_readme = "# REST\n\n| Name | Description | Path |\n| --- | --- | --- |\n" + "".join(
        f"| unit{i} | unit | [unit{i}.md](unit{i}.md) |\n" for i in range(len({sp for sp, _ in ops})))
    w(os.path.join(d, "references", "rest", "README.md"), rest_readme)
    byunit = {}
    for sp, o in ops:
        byunit.setdefault(sp, []).append(o)
    for i, (sp, os_) in enumerate(sorted(byunit.items())):
        w(os.path.join(d, "references", "rest", f"unit{i}.md"),
          page("REST operations", [f"### `{o}`\n" for o in os_],
               src=f"https://github.com/Azure/azure-rest-api-specs/blob/c3502379990ac2bf75ebc51f71327a817efa3f39/"
                   f"specification/{sp}/readme.md"))
    w(os.path.join(d, "references", "cli", "README.md"), readme.replace("REST", "CLI"))
    w(os.path.join(d, "references", "cli", "ops.md"), page("az commands", [f"### {c}\n" for c in cmds]))
    w(os.path.join(d, "references", "rbac", "README.md"), readme.replace("REST", "RBAC"))
    w(os.path.join(d, "references", "rbac", "ops.md"),
      page("RBAC", ["| Operation | Description |\n| --- | --- |\n" + "".join(f"| `{o}` | x |\n" for o in rops)
                    + "\nRole IDs: " + ", ".join(roles) + "\n"]))
    extra = ""
    if "moniker" in inject:
        extra += "::: moniker range=\"azure-cli-latest\"\n\n# [Bicep](#tab/bicep)\n"
    for k, txt in (("tabs_end", "<!-- tabs-end -->\n"), ("pivot_marker", "<!-- pivot: programming-language-python -->\n"),
                   ("moniker_marker", "<!-- moniker: doc-intel-4.0.0 -->\n"), ("end_marker", "<!-- end -->\n"),
                   ("zone", "::: zone pivot=\"programming-language-python\"\n"),
                   ("accept_query", "See https://learn.microsoft.com/en-us/azure/storage/?accept=text/markdown for details.\n")):
        if k in inject:
            extra += txt
    if "tier2_long_prose" in inject:
        extra += "AKS " + "is a managed Kubernetes service that simplifies deploying and operating clusters. " * 4 + "\n"
    if "jajp" in inject:
        extra += "See https://learn.microsoft.com/ja-jp/azure/azure-functions/ for details.\n"
    if "outside_link" in inject:
        extra += "See [hono](../../../hono/SKILL.md).\n"
    if "japanese_body" in inject:
        extra += "これは日本語。\n"
    w(os.path.join(d, "references", "guides", "README.md"), readme.replace("REST", "Guides"))
    w(os.path.join(d, "references", "guides", "ops.md"),
      page("Overview | Microsoft Learn" if "h1_learn_suffix" in inject else "Overview", [],
           note_extra=NOTE_EXTRA.get(next((i for i in inject if i in NOTE_EXTRA), ""), ""), fence="no_fence" not in inject,
           notes=False if "no_source_note" in inject else ("no_ident" if "source_no_ident" in inject else True), extra=extra,
           src=SRC.get(next((i for i in inject if i in SRC), ""),
                       "https://learn.microsoft.com/en-us/azure/azure-functions/functions-overview")))
    return len(ops), len(cmds), len(rops), len(roles)


def run(args):
    r = subprocess.run([sys.executable, "-I"] + args, capture_output=True, text=True)
    if r.stderr.strip():
        print("  stderr:", r.stderr.strip().splitlines()[-1])
    return r.returncode, (r.stdout.strip() or r.stderr.strip()).splitlines()


def main():
    fails = 0
    tiers = os.path.join(D, "services.tsv")  # part A の services.tsv（docs_path, license_tier）で tier を引く
    clean = os.path.join(OUT, "clean")
    counts = build(clean)
    print("synthetic", SK, "rest ops / az cmds / rbac ops / roles =", counts)
    cs = [os.path.join(HERE, "check_skills.py"), clean, "azure-*", "--require-license", "--doc-tiers", tiers]
    rc, out = run(cs)
    print("check_skills clean -> exit", rc, "|", out[-1])
    fails += rc != 0
    # services.tsv に docs_path が "/" だけの行（Learn のルートへ転送された退役サービス）があっても、全 URL の接頭辞にして
    # tier "?" で落とさない（2026-12-02、/kusto の 1,106 ページが落ちた件）。空欄 tier の "/" 行を足した表で clean が通ること
    catch = os.path.join(OUT, "services-catchall.tsv")
    rows_ = open(tiers, encoding="utf-8").read().rstrip("\n").split("\n")
    hdr_ = rows_[0].split("\t")
    row_ = ["" for _ in hdr_]
    row_[hdr_.index("service")], row_[hdr_.index("docs_path")] = "catch-all-probe", "/"
    with open(catch, "w", encoding="utf-8") as f:
        # 見出し + "/" の行だけ（他の接頭辞が無いので、"/" を接頭辞にすると clean の Learn ページ 3 件が tier "?" で落ちる）
        f.write("\n".join([rows_[0], "\t".join(row_)]) + "\n")
    rc, out = run([os.path.join(HERE, "check_skills.py"), clean, "azure-*", "--require-license", "--doc-tiers", catch])
    print("check_skills clean with a bare '/' docs_path row -> exit", rc, "|", out[-1])
    fails += rc != 0
    for mode in ("rest", "az", "rbac"):
        rc, out = run([os.path.join(HERE, "check_coverage.py"), mode, D, "--provisional", clean, SK])
        print(f"check_coverage {mode} clean -> exit {rc} | {out[-1]}")
        fails += rc != 0
    cases = ["desc_banned", "desc_long", "fm_extra_key", "moniker", "jajp", "outside_link", "japanese_body", "no_fence",
             "no_source_note", "source_no_ident", "tier2_source", "tabs_end", "pivot_marker", "moniker_marker", "end_marker",
             "zone", "accept_query", "h1_learn_suffix", "tier2_long_prose", "tier3_no_attr", "azurerm_no_mpl", "lic_no_mpl", "lic_no_entra"]
    for c in ("tier2_marker_ok", "tier3_ok", "azurerm_ok"):
        root = os.path.join(OUT, "ok-" + c)
        build(root, inject=(c,))
        rc, out = run([os.path.join(HERE, "check_skills.py"), root, "azure-*", "--require-license", "--doc-tiers", tiers])
        ng = [l for l in out if l.startswith("NG")]
        print(f"check_skills allowed {c} -> exit {rc} | {ng[0] if ng else out[-1]}")
        fails += rc != 0
    # 旧名: 合成の (skill, old_name) 表。description に無い旧名を要求して NG、含む旧名なら OK
    on = os.path.join(OUT, "old-names.tsv")
    with open(on, "w", encoding="utf-8") as f:
        f.write("skill\told_name\n" + SK + "\tAzure Migrate\n")
    rc, out = run([os.path.join(HERE, "check_skills.py"), clean, "azure-*", "--old-names", on])
    ng = [l for l in out if l.startswith("NG")]
    print(f"check_skills inject old_name_missing -> exit {rc} | {ng[0] if ng else out[-1]}")
    fails += rc != 1
    with open(on, "w", encoding="utf-8") as f:
        f.write("skill\told_name\n" + SK + "\tFlex Consumption\n")
    rc, out = run([os.path.join(HERE, "check_skills.py"), clean, "azure-*", "--old-names", on])
    print(f"check_skills old_name_present -> exit {rc} | {out[-1]}")
    fails += rc != 0
    for c in cases:
        root = os.path.join(OUT, "bad-" + c)
        build(root, inject=(c,))
        rc, out = run([os.path.join(HERE, "check_skills.py"), root, "azure-*", "--require-license", "--doc-tiers", tiers])
        ng = [l for l in out if l.startswith("NG")]
        print(f"check_skills inject {c} -> exit {rc} | {ng[0] if ng else out[-1]}")
        fails += rc != 1
    for c, mode in (("missing_rest", "rest"), ("missing_rest_dup", "rest"), ("missing_az", "az"), ("missing_rbac", "rbac")):
        root = os.path.join(OUT, "bad-" + c)
        build(root, inject=(c,))
        rc, out = run([os.path.join(HERE, "check_coverage.py"), mode, D, "--provisional", root, SK])
        print(f"check_coverage {mode} inject {c} -> exit {rc} | {out[-1]}")
        fails += rc != 1
    # 割り当て: 仮割り当てでは孤児が出る（UNASSIGNED）ため exit 1 が期待値。重複注入は合成 assign.tsv で確かめる
    rc, out = run([os.path.join(HERE, "check_coverage.py"), "assign", D, "--provisional"])
    print("check_coverage assign provisional -> exit", rc, "|", out[0][:200])
    fails += rc != 1
    syn = os.path.join(OUT, "assign-dup.tsv")
    with open(syn, "w", encoding="utf-8") as f:
        f.write("kind\tid\tskill\n")
        for r in csv.DictReader(open(os.path.join(D, "rest_providers.tsv")), delimiter="\t"):
            f.write(f"rest\t{r['spec_path']}\tOUT\n")
        for r in csv.DictReader(open(os.path.join(D, "az_groups.tsv")), delimiter="\t"):
            f.write(f"az\t{r['group']}\tOUT\n")
        seen = set()
        for r in csv.DictReader(open(os.path.join(D, "rbac_ops_by_provider.tsv")), delimiter="\t"):
            if r["provider"].lower() not in seen:
                seen.add(r["provider"].lower())
                f.write(f"rbac\t{r['provider']}\tOUT\n")
    rc, out = run([os.path.join(HERE, "check_coverage.py"), "assign", D, syn])
    print("check_coverage assign complete table -> exit", rc, "|", out[0][:160])
    fails += rc != 0
    with open(syn, "a", encoding="utf-8") as f:
        f.write("az\tstorage\tazure-storage-account\n")
    rc, out = run([os.path.join(HERE, "check_coverage.py"), "assign", D, syn])
    print("check_coverage assign inject duplicate -> exit", rc, "|", out[0][:200])
    fails += rc != 1
    ak = os.path.join(D, "assign_kind.tsv")
    if os.path.isfile(ak):
        rc, out = run([os.path.join(HERE, "check_coverage.py"), "assign", D, ak])
        print("check_coverage assign part A table (declared shares) -> exit", rc, "|", out[0][:220])
        fails += rc != 0
    print("SELFTEST", "PASS" if not fails else f"FAIL ({fails})")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
