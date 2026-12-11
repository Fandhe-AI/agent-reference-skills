"""check_links.py / check_placeholders.py / check_gen_counts.py の自己テスト（注入した壊れを検出するか）。
GEN_ROOT の 1 スキル（azure-storage-account）を SCRATCH に複製して壊し、各検査の終了コードを確かめる。ファイルは消さない。
Usage: python3 -I selftest_gen_checks.py GEN_ROOT DATA_DIR SCRATCH_DIR
"""
import os
import re
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SK = "azure-storage-account"
SPEC_ROOT = "<SCRATCH>/azure/specs/specification"


def run(args):
    r = subprocess.run([sys.executable, "-I"] + args, capture_output=True, text=True)
    return r.returncode, (r.stdout.strip().splitlines() or [""])[0]


def setup(gen, dst):
    os.makedirs(dst, exist_ok=False)
    shutil.copytree(os.path.join(gen, SK), os.path.join(dst, SK))
    # placeholder 監査ファイルはこのスキルの分だけ写す
    with open(os.path.join(gen, "rest_placeholder_audit.jsonl"), encoding="utf-8") as f, \
            open(os.path.join(dst, "rest_placeholder_audit.jsonl"), "w", encoding="utf-8") as g:
        for l in f:
            if f'"skill": "{SK}"' in l:
                g.write(l)


def edit(path, fn):
    t = open(path, encoding="utf-8").read()
    t2 = fn(t)
    assert t2 != t, path
    open(path, "w", encoding="utf-8").write(t2)


def drop_examples(t):
    """例を持つ最初のコマンドの節で、例の fence をすべて text にする（その節から azurecli が無くなる）"""
    parts = re.split(r"(?m)^(?=### az )", t)
    for i, p_ in enumerate(parts):
        if p_.startswith("### az ") and "```azurecli" in p_:
            parts[i] = p_.replace("```azurecli", "```text")
            break
    return "".join(parts)


def main():
    gen, data, scr = sys.argv[1:4]
    fails = 0
    ops = os.path.join(SK, "references", "rest", "storage", "operations-1.md")
    blob = os.path.join(SK, "references", "rest", "storage-blobstorage-data-plane", "operations-1.md")
    cli = os.path.join(SK, "references", "cli", "storage", "account-1.md")
    cases = [
        ("clean", None, None, 0),
        ("links_bad_anchor", ops, lambda t: re.sub(r"\(types-(\d+)\.md#([a-z0-9-]+)\)", r"(types-\1.md#\2-nope)", t, count=1), 1),
        ("links_missing_file", ops, lambda t: t.replace("(./README.md)", "(./README-x.md)", 1), 1),
        ("placeholder_raw", ops, lambda t: t.replace("\n## Notes\n", "\nraw <tag> here\n\n## Notes\n", 1), 1),
        ("placeholder_dropped", blob, lambda t: t.replace("\\<a href=", "a href=", 1), 1),
        # コマンド節（## Options / Props の後）のパラメーター行を 1 行消す（グローバル引数の表は数えない側なので避ける）
        ("counts_param_row", cli, lambda t: t.split("\n## Options / Props\n", 1)[0] + "\n## Options / Props\n" +
         re.sub(r"^\| `--[^\n]*\n", "", t.split("\n## Options / Props\n", 1)[1], count=1, flags=re.M), 1),
    ]
    # check_skills.py の fence の規則（decisions.md 2026-12-02、layout.md §5）
    types = os.path.join(SK, "references", "rest", "storage", "types-1.md")
    rbacp = os.path.join(SK, "references", "rbac", "microsoft-storage.md")
    specs, specroot = os.path.join(data, "rest_ops.tsv"), SPEC_ROOT
    fence_cases = [
        ("fence_clean", None, None, 0),
        ("fence_request_line_changed", ops, lambda t: re.sub(r"(```http\n)(\S+) ", lambda m: m.group(1) + ("GET" if m.group(2) != "GET" else "PUT") + " ", t, count=1), 1),
        ("fence_request_line_extra_header", ops, lambda t: re.sub(r"(```http\n[^\n]*\n)", r"\1Authorization: x\n", t, count=1), 1),
        ("fence_request_line_no_preamble", ops, lambda t: t.replace("Generated example (not in the official docs): ", "Example: ", 1), 1),
        ("fence_types_snippet_changed", types, lambda t: re.sub(r'(```json\n[^\n]*\n)(\s*)"', r'\1\2"x', t, count=1), 1),
        ("fence_az_example_removed", cli, drop_examples, 1),
        # 型の参照（check_skills.py の type_ref_problems）: リンクの型名と見出しの不一致・アンカーの無い指し先・リンクの無い型名
        ("typeref_link_name_mismatch", ops, lambda t: re.sub(r"\[`([A-Za-z]\w*)`\]\((types-\d+\.md#)", r"[`\1Zz`](\2", t, count=1), 1),
        ("typeref_pointer_no_anchor", types, lambda t: re.sub(r"(`[A-Za-z]\w*` \(types-\d+\.md)#[^)\s]+\)", r"\1)", t, count=1)
         if re.search(r"`[A-Za-z]\w*` \(types-\d+\.md#", t) else re.sub(r"\[(`[A-Za-z]\w*`)\]\((types-\d+\.md)#[^)]+\)", r"\1 (\2)", t, count=1), 1),
        ("typeref_unlinked_type_cell", ops, lambda t: re.sub(r"\[(`[A-Za-z]\w*`)\]\(types-\d+\.md#[^)]+\)", r"\1", t, count=1), 1),
        ("fence_rbac_no_reason", rbacp, lambda t: re.sub(r"^- No official example: [^\n]*\n", "", t, count=1, flags=re.M), 1),
    ]
    for name, rel, fn, want in fence_cases:
        d = os.path.join(scr, name)
        setup(gen, d)
        if rel:
            edit(os.path.join(d, rel), fn)
        rc, first = run([os.path.join(HERE, "check_skills.py"), d, "azure-*", "--specs", specroot, "--rest-ops", specs,
                         "--az-commands", os.path.join(data, "az_commands.tsv")])
        ok = rc == want
        fails += not ok
        print(f"{name}: expect exit {want} -> check_skills {rc}" + ("" if ok else "  <-- FAIL"))
    # fence を省ける範囲（AGENTS.md: references/rbac/・azure-services-index・Learn のガイド）の外にある fence の無いページは、
    # --allow に kind=nofence の行があっても落ちる（範囲外の個別許可は設けない。fence の無い rbac のページを references/docs-index/ に写す）
    for name, with_allow, want in (("fence_nofence_out_of_range", False, 1), ("fence_nofence_allow_ignored", True, 1)):
        d = os.path.join(scr, name)
        setup(gen, d)
        dd = os.path.join(d, SK, "references", "docs-index")
        os.makedirs(dd)
        shutil.copyfile(os.path.join(d, rbacp), os.path.join(dd, "probe.md"))
        with open(os.path.join(dd, "README.md"), "w", encoding="utf-8") as f:
            f.write("# docs-index\n\n| Name | Description | Path |\n| --- | --- | --- |\n| probe | probe | [probe.md](./probe.md) |\n")
        args = [os.path.join(HERE, "check_skills.py"), d, "azure-*", "--specs", specroot, "--rest-ops", specs,
                "--az-commands", os.path.join(data, "az_commands.tsv")]
        if with_allow:
            al = os.path.join(d, "allow.tsv")
            with open(al, "w", encoding="utf-8") as f:
                f.write(f"path\tkind\treason\n{SK}/references/docs-index/probe.md\tnofence\tselftest\n")
            args += ["--allow", al]
        r = subprocess.run([sys.executable, "-I"] + args, capture_output=True, text=True)
        hit = "範囲の外" in r.stdout
        ok = r.returncode == want and hit
        fails += not ok
        print(f"{name}: expect exit {want} -> check_skills {r.returncode} (out-of-range finding {hit})" + ("" if ok else "  <-- FAIL"))
    for name, rel, fn, want in cases:
        d = os.path.join(scr, name)
        setup(gen, d)
        if rel:
            edit(os.path.join(d, rel), fn)
        res = [("links",) + run([os.path.join(HERE, "check_links.py"), d]),
               ("placeholders",) + run([os.path.join(HERE, "check_placeholders.py"), d]),
               ("counts",) + run([os.path.join(HERE, "check_gen_counts.py"), d, data])]
        worst = max(r[1] for r in res)
        ok = worst == want
        fails += not ok
        print(f"{name}: expect exit {want} -> " + "; ".join(f"{k} {rc}" for k, rc, _ in res) + ("" if ok else "  <-- FAIL"))
    print("SELFTEST", "PASS" if not fails else f"FAIL ({fails})")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
