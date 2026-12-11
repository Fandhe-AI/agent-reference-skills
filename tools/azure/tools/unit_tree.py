#!/usr/bin/env python3
"""Assemble / check ONE machine-generated azure-* unit (out/units-v7/<skill>-m<n>.txt) inside a worktree
(2026-12-02, issue template $Z/out/units-v7/ISSUE_TEMPLATE.md). Azure edition of $A/tools/unit_tree.py.
Self-contained (stdlib only; `python3 -I` does not put the script directory on sys.path). Never deletes files.

Usage:
  python3 -I unit_tree.py build <unit> <worktree>
  python3 -I unit_tree.py check <unit> <worktree> [--base <rev>]      (default base: merge-base of origin/main and HEAD)
<unit> = `$Z/out/units-v7/azure-redis-m1.txt` or `azure-redis-m1`.

build:
  0. Refuses units listed in out/units-v7.held.txt (held_for_secret_review) or out/units-v7.held.blocked.txt (exit 3),
     and units whose predecessors are not in the worktree: every hand-written guide unit of the skill
     (out/guides-units-v8, all target_path pages) and the non-held machine units <skill>-m1 .. m<n-1>.
  1. Copies every listed page (not SKILL.md / README.md / LICENSE.md) byte for byte from out/gen7/<skill>/...;
     an existing page with other bytes is overwritten and reported as MODIFIED.
  2. LICENSE.md: written only if the worktree has none, from out/gen7/<skill>/LICENSE.md (make_license.py output,
     layout.md section 7). If a hand-written guide unit already added one, it must be byte-identical (else stop).
  3. Rebuilds every README.md of the skill from the gen7 README, keeping header lines and the table rows whose link
     target exists in the worktree (deepest first). State-based, as layout.md section 6 requires for later units.
     A README that has no gen7 counterpart (a hand-written guide category) is left untouched.
  4. SKILL.md: if absent, writes out/gen7/<skill>/SKILL.md with the directory-tree lines and mapping rows of the
     categories whose README is not in the worktree removed (partial version, layout.md section 6). If present (from
     an earlier unit or a guide unit), it is left for the agent to extend by hand (see the template).

check (fail-closed, exit 0 only if every item is OK): predecessors present; pages byte-identical to gen7; READMEs equal
the rebuild; LICENSE.md equal to gen7; SKILL.md has a mapping row for every machine category present
(`references/<cat>/README.md` link); only files under skills/<skill>/ changed; everything staged; check_skills.py with
the gen7 flags (--require-license, --doc-tiers, --old-names, --allow = data/check_allow.tsv + gen7
check_allow_generated.tsv fed through a pipe, and --specs / --rest-ops / --az-commands when the pinned spec copy
$Z/data/specs-pinned/specs exists); diff size <= 4,500 changed lines and <= 340,000 bytes; secret_gate.py on the staged diff via STDIN
(non-empty asserted; rc 0 clean, 1 review, >= 2 error; values never printed). markdownlint is run separately (npx).
"""
import os
import re
import subprocess
import sys

Z = "<REPO_ROOT>/_/tools/azure"
# 2026-12-02: gen7（アンカーの無い型ポインターを直した生成物）と units-v7 に切り替え（v6 の unit の中身は同じ、保留の印も同じ）
GEN = os.path.join(Z, "out", "gen7")
UNITS = os.path.join(Z, "out", "units-v7")
GUIDE_UNITS = os.path.join(Z, "out", "guides-units-v8", "_units.tsv")   # 現行の手書きガイドの unit（layout.md v1.7 §6）
HELD = [os.path.join(Z, "out", "units-v7.held.txt"), os.path.join(Z, "out", "units-v7.held.blocked.txt")]
# azure-rest-api-specs の pin（c3502379…）の恒久コピー（2026-12-02 コーディネーター決定 4。data/specs-pinned/PINS.txt）
SPECS = os.path.join(Z, "data", "specs-pinned", "specs", "specification")
LIM_LINES, LIM_BYTES = 4500, 340000


def die(msg, rc=2):
    print("ERROR " + msg)
    sys.exit(rc)


def read_list(path):
    out = []
    for l in open(path, encoding="utf-8"):
        l = l.strip()
        if l.startswith("skills/") and l not in out:
            out.append(l)
    return out


def held_units():
    s = set()
    for p in HELD:
        for l in open(p, encoding="utf-8"):
            l = l.strip()
            if l and not l.startswith("#"):
                s.add(l)
    return s


def resolve(unit):
    base = os.path.basename(unit)
    base = base[:-4] if base.endswith(".txt") else base
    m = re.fullmatch(r"(azure-[a-z0-9-]+?)-m(\d+)", base)
    if not m:
        die(f"cannot parse unit {unit!r}")
    skill, n = m.group(1), int(m.group(2))
    if base in held_units():
        die(f"{base} is held (secret review) or blocked by a held unit; do not file / build it", 3)
    lp = os.path.join(UNITS, base + ".txt")
    if not os.path.exists(lp):
        die(f"no unit list {lp}")
    files = read_list(lp)
    preds = []
    held = held_units()
    for k in range(1, n):
        # 保留・ブロック中の unit は後から起票するので前提にしない（リンクの閉包は mark_held_units.py が blocked_by_held で保証）
        if f"{skill}-m{k}" in held:
            continue
        pp = os.path.join(UNITS, f"{skill}-m{k}.txt")
        if not os.path.exists(pp):
            die(f"missing predecessor list {pp}")
        preds.append((f"{skill}-m{k}", read_list(pp)))
    # layout.md §6 / コーディネーター決定（2026-12-02）: スキルの手書きガイドの unit が先。guides-units-v8 の全 unit の
    # target_path（Azure のガイドの行は統合・省略が無く、すべてページになる）を前提に加え、ガイドが main に入るまで作らせない。
    import csv
    gl = sorted((int(r["part"]), r["unit"]) for r in csv.DictReader(open(GUIDE_UNITS, encoding="utf-8"), delimiter="\t")
                if r["skill"] == skill)
    for _, gu in gl:
        rows = csv.DictReader(open(os.path.join(os.path.dirname(GUIDE_UNITS), gu + ".tsv"), encoding="utf-8"), delimiter="\t")
        preds.insert(len([p for p in preds if p[0].startswith("guide ")]), (f"guide {gu}", [r["target_path"] for r in rows]))
    bad = [f for f in files if not f.startswith(f"skills/{skill}/")]
    if bad:
        die(f"unit lists files outside skills/{skill}/: {bad[:3]}")
    return base, skill, files, preds


def is_page(rel):
    return os.path.basename(rel) not in ("README.md", "SKILL.md", "LICENSE.md")


def gen_path(rel):
    return os.path.join(GEN, rel[len("skills/"):])


def license_bytes(skill):
    p = os.path.join(GEN, skill, "LICENSE.md")
    if not os.path.exists(p):
        die(f"no generated LICENSE.md for {skill} ({p}); stop and report")
    return open(p, "rb").read()


def readme_rebuild(wt, rel):
    g = gen_path(rel)
    if not os.path.exists(g):
        return None, 0, 0
    keep, kept, dropped = [], 0, 0
    d = os.path.dirname(os.path.join(wt, rel))
    for l in open(g, encoding="utf-8").read().split("\n"):
        m = re.search(r"\]\(([^)#\s]+)", l) if l.startswith("| ") else None
        if m and not m.group(1).startswith(("http://", "https://")):
            if not os.path.exists(os.path.join(d, m.group(1))):
                dropped += 1
                continue
            kept += 1
        keep.append(l)
    return "\n".join(keep).encode("utf-8"), kept, dropped


def skill_readmes(wt, skill, files):
    out = set(f for f in files if os.path.basename(f) == "README.md")
    for d, _, fs in os.walk(os.path.join(wt, "skills", skill)):
        if "README.md" in fs:
            out.add(os.path.relpath(os.path.join(d, "README.md"), wt))
    return sorted(out, key=lambda r: (-r.count("/"), r))


def gen_categories(skill):
    """Top-level categories whose README the generator owns (references/<cat>/README.md in gen7)."""
    root = os.path.join(GEN, skill, "references")
    return sorted(c for c in os.listdir(root) if os.path.exists(os.path.join(root, c, "README.md")))


def partial_skill_md(wt, skill):
    t = open(os.path.join(GEN, skill, "SKILL.md"), encoding="utf-8").read().split("\n")
    present = lambda c: os.path.exists(os.path.join(wt, "skills", skill, "references", c, "README.md"))
    out = []
    for l in t:
        m = re.fullmatch(r"    ([a-z0-9-]+)/README\.md", l)
        if m and not present(m.group(1)):
            continue
        m = re.search(r"\]\(references/([a-z0-9-]+)/README\.md\)", l) if l.startswith("| ") else None
        if m and not present(m.group(1)):
            continue
        out.append(l)
    text = "\n".join(out)
    # gen7 の SKILL.md は全カテゴリがそろった完成版の文言なので、部分版では枝にまだ無いカテゴリの語を外す
    # （description・探索手順 2・出典の文。layout.md §6 の「その時点のカテゴリだけ」）。後の unit は同じ語を gen7 から戻す。
    desc = re.search(r"description: >\n(.*?)\nuser-invocable", text, re.S).group(1)
    segs = [p for c, p in DESC_PHRASES if p in desc]
    keep = [p for c, p in DESC_PHRASES if p in desc and present(c)]
    if segs and keep != segs:
        nd = desc.replace("・".join(segs), "・".join(keep)) if keep else desc
        if nd == desc and keep:
            die(f"cannot trim the description of {skill}: unexpected wording")
        text = text.replace(desc, nd)
    m = re.search(r"（REST は unit の README → `operations-N\.md` / `types-N\.md`、az はグループの README → サブグループのページ）", text)
    if m:
        parts = [p for c, p in (("rest", "REST は unit の README → `operations-N.md` / `types-N.md`"),
                                ("cli", "az はグループの README → サブグループのページ")) if present(c)]
        text = text.replace(m.group(0), "（" + "、".join(parts) + "）" if parts else "")
    for l in text.split("\n"):
        if l.startswith("REST は Azure/azure-rest-api-specs"):
            parts = [p for c, p in SRC_PHRASES if present(c)]
            nl = ("、".join(parts) + "から生成（取得日 2026-12-02）。" if parts else "") + "詳細と全文は [LICENSE.md](LICENSE.md)。"
            text = text.replace(l, nl)
    return text.encode("utf-8")


DESC_PHRASES = (("rest", "REST API（azure-rest-api-specs の operation・型）"),
                ("cli", "az CLI（全コマンド・全パラメーター・例）"),
                ("rbac", "組み込みロールと resource provider operations"),
                ("azurerm", "Terraform AzureRM provider の docs（MPL-2.0）"))
SRC_PHRASES = (("rest", "REST は Azure/azure-rest-api-specs（MIT、commit `c3502379990a`）"),
               ("cli", "az は MicrosoftDocs/azure-docs-cli（Azure CLI 2.94.0、文は CC BY 4.0・コードは MIT、commit `e3f9c4ae51ac`）"),
               ("rbac", "RBAC は MicrosoftDocs/azure-docs（CC BY 4.0、commit `4609470fe77f`）"))


def missing_preds(wt, preds):
    miss = []
    for uid, fl in preds:
        n = [f for f in fl if is_page(f) and not os.path.exists(os.path.join(wt, f))]
        if n:
            miss.append(f"{uid} ({len(n)} pages missing, e.g. {n[0]})")
    return miss


def build(unit, wt):
    uid, skill, files, preds = resolve(unit)
    if not os.path.exists(os.path.join(wt, ".git")):
        die(f"{wt} is not a git worktree")
    miss = missing_preds(wt, preds)
    if miss:
        die("predecessor units are not in this branch yet (merge them first): " + "; ".join(miss))
    new = mod = same = 0
    for rel in files:
        if not is_page(rel):
            continue
        src = gen_path(rel)
        if not os.path.exists(src):
            die(f"generated page missing: {src}")
        data, dst = open(src, "rb").read(), os.path.join(wt, rel)
        if os.path.exists(dst):
            if open(dst, "rb").read() == data:
                same += 1
                continue
            print(f"MODIFIED {rel} (replaced by the generated page)")
            mod += 1
        else:
            new += 1
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        open(dst, "wb").write(data)
    lic = os.path.join(wt, "skills", skill, "LICENSE.md")
    if os.path.exists(lic):
        if open(lic, "rb").read() != license_bytes(skill):
            die(f"{lic} differs from out/gen7/{skill}/LICENSE.md; stop and report")
        print("LICENSE.md: already present and equal to gen7")
    else:
        open(lic, "wb").write(license_bytes(skill))
        print("LICENSE.md: written from gen7")
    for rel in skill_readmes(wt, skill, files):
        data, kept, dropped = readme_rebuild(wt, rel)
        if data is None:
            print(f"README {rel}: no gen7 README (hand-written category), left as is")
            continue
        if kept == 0:
            print(f"README {rel}: no row would remain, not written")
            continue
        dst = os.path.join(wt, rel)
        old = open(dst, "rb").read() if os.path.exists(dst) else None
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        open(dst, "wb").write(data)
        print(f"README {rel}: {'created' if old is None else ('unchanged' if old == data else 'updated')}, "
              f"rows kept {kept}, dropped {dropped}")
    sk = os.path.join(wt, "skills", skill, "SKILL.md")
    if os.path.exists(sk):
        print("SKILL.md: exists -> extend it by hand (template section 'SKILL.md')")
    else:
        open(sk, "wb").write(partial_skill_md(wt, skill))
        print("SKILL.md: written from gen7 (categories not yet in the branch removed); review it")
    print(f"unit {uid} skill {skill}: pages new {new} modified {mod} unchanged {same}")


def links(path):
    t = open(path, encoding="utf-8").read()
    t = re.sub(r"```.*?```", "", t, flags=re.S)
    t = re.sub(r"`[^`\n]*`", "", t)
    return [l for l in re.findall(r"\]\(([^)#\s]+)", t) if not l.startswith(("http://", "https://", "mailto:"))]


def git(wt, *args, binary=False):
    cp = subprocess.run(["git", "-C", wt] + list(args), capture_output=True)
    if cp.returncode != 0:
        die(f"git {' '.join(args)} failed rc={cp.returncode}: {cp.stderr.decode(errors='replace')[:200]}")
    return cp.stdout if binary else cp.stdout.decode("utf-8", errors="replace")


def check(unit, wt, base):
    uid, skill, files, preds = resolve(unit)
    ng = []
    ok = lambda m: print("OK " + m)
    bad = lambda m: (ng.append(m), print("NG " + m))
    miss = missing_preds(wt, preds)
    (bad if miss else ok)("predecessor units present" + (": " + "; ".join(miss) if miss else f" ({len(preds)})"))
    diffp = [r for r in files if is_page(r) and (not os.path.exists(os.path.join(wt, r))
                                                  or open(os.path.join(wt, r), "rb").read() != open(gen_path(r), "rb").read())]
    (bad if diffp else ok)(f"listed pages byte-identical to gen7 ({sum(map(is_page, files))})"
                           + (f": {diffp[:5]}" if diffp else ""))
    lic = os.path.join(wt, "skills", skill, "LICENSE.md")
    (ok if os.path.exists(lic) and open(lic, "rb").read() == license_bytes(skill) else bad)("LICENSE.md == gen7")
    rbad = []
    for rel in skill_readmes(wt, skill, files):
        data, kept, _ = readme_rebuild(wt, rel)
        if data is not None and kept and open(os.path.join(wt, rel), "rb").read() != data:
            rbad.append(rel)
    (bad if rbad else ok)("READMEs equal the state-based rebuild" + (f": {rbad}" if rbad else ""))
    skp = os.path.join(wt, "skills", skill, "SKILL.md")
    if not os.path.exists(skp):
        bad("SKILL.md present")
    else:
        st = open(skp, encoding="utf-8").read()
        lack = [c for c in gen_categories(skill)
                if os.path.exists(os.path.join(wt, "skills", skill, "references", c, "README.md"))
                and f"](references/{c}/README.md)" not in st]
        (bad if lack else ok)("SKILL.md maps every machine category present" + (f": missing {lack}" if lack else ""))
        gd = open(os.path.join(GEN, skill, "SKILL.md"), encoding="utf-8").read()
        pres = lambda c: os.path.exists(os.path.join(wt, "skills", skill, "references", c, "README.md"))
        want = [p for c, p in DESC_PHRASES if p in gd and pres(c)] + [p for c, p in SRC_PHRASES if p in gd and pres(c)]
        over = [p for c, p in DESC_PHRASES + SRC_PHRASES if p in st and not pres(c)]
        lackp = [p for p in want if p not in st]
        (bad if lackp or over else ok)("SKILL.md names exactly the machine categories present (description / 出典)"
                                       + (f": missing {lackp[:2]}" if lackp else "") + (f": not in branch {over[:2]}" if over else ""))
    root = os.path.join(wt, "skills", skill)
    broken = []
    for d, _, fs in os.walk(root):
        for f in fs:
            if f.endswith(".md"):
                for l in links(os.path.join(d, f)):
                    t = os.path.normpath(os.path.join(d, l))
                    if not t.startswith(root + os.sep) or not os.path.exists(t):
                        broken.append(f"{os.path.relpath(os.path.join(d, f), wt)} -> {l}")
    (bad if broken else ok)("relative links resolve inside the skill" + (f": {len(broken)}, e.g. {broken[:3]}" if broken else ""))
    if base is None:
        base = git(wt, "merge-base", "origin/main", "HEAD").strip()
    stl = [l for l in git(wt, "status", "--porcelain", "--untracked-files=all").splitlines() if l.strip()]
    unstaged = [l for l in stl if l[1] != " " or l.startswith("??")]
    (bad if unstaged else ok)("everything staged" + (f": {unstaged[:3]}" if unstaged else ""))
    names = [l for l in git(wt, "diff", "--cached", "--name-only", base).splitlines() if l]
    outside = [n for n in names if not n.startswith(f"skills/{skill}/")]
    (bad if outside else ok)(f"changed files only under skills/{skill}/ ({len(names)} files)" + (f": {outside[:3]}" if outside else ""))
    num = git(wt, "diff", "--cached", "--numstat", base)
    lines = sum(int(a) + int(b) for a, b, *_ in (l.split("\t") for l in num.splitlines() if l) if a != "-")
    diff = git(wt, "diff", "--cached", base, binary=True)
    (ok if lines <= LIM_LINES and len(diff) <= LIM_BYTES else bad)(
        f"size: {lines} changed lines (<= {LIM_LINES}), diff {len(diff)} bytes (<= {LIM_BYTES})")
    allow = open(os.path.join(Z, "data", "check_allow.tsv"), encoding="utf-8").read()
    gal = os.path.join(GEN, "check_allow_generated.tsv")
    if os.path.exists(gal):
        allow = allow.rstrip("\n") + "\n" + "".join(open(gal, encoding="utf-8").readlines()[1:])
    cmd = [sys.executable, "-I", os.path.join(Z, "tools", "check_skills.py"), os.path.join(wt, "skills"), skill,
           "--old-names", os.path.join(GEN, "old_names_by_skill.tsv"), "--require-license",
           "--doc-tiers", os.path.join(Z, "data", "services.tsv"), "--allow", "/dev/stdin"]
    if os.path.isdir(SPECS):
        cmd += ["--specs", SPECS, "--rest-ops", os.path.join(Z, "data", "rest_ops.tsv"),
                "--az-commands", os.path.join(Z, "data", "az_commands.tsv")]
        note = "with --specs / --rest-ops / --az-commands"
    else:
        note = "--specs SKIPPED (pinned spec copy missing; byte identity with gen7 stands in)"
    cp = subprocess.run(cmd, input=allow, capture_output=True, text=True)
    for l in cp.stdout.splitlines():
        if l.startswith("NG"):
            print("   " + l)
    last = (cp.stdout.strip().splitlines() or [""])[-1]
    (ok if cp.returncode == 0 else bad)(f"check_skills.py rc={cp.returncode} [{note}] {last}")
    if not diff.strip():
        bad("secret_gate: staged diff is empty")
    else:
        cp = subprocess.run([sys.executable, "-I", os.path.join(Z, "tools", "secret_gate.py")], input=diff,
                            capture_output=True)
        out = cp.stdout.decode(errors="replace").splitlines()
        for l in out:
            if "REVIEW" in l:
                print("   " + l)
        summ = " / ".join(l for l in out if "REVIEW" not in l)[-200:]
        (ok if cp.returncode == 0 else bad)(f"secret_gate rc={cp.returncode} (0 clean, 1 review, >=2 error) {summ}")
    print(f"RESULT {uid}: {'PASS' if not ng else 'FAIL'} ({len(ng)} NG)")
    sys.exit(0 if not ng else 1)


def main():
    if len(sys.argv) < 4 or sys.argv[1] not in ("build", "check"):
        print(__doc__)
        sys.exit(2)
    unit, wt = sys.argv[2], os.path.abspath(sys.argv[3])
    if sys.argv[1] == "build":
        build(unit, wt)
    else:
        check(unit, wt, sys.argv[sys.argv.index("--base") + 1] if "--base" in sys.argv else None)


if __name__ == "__main__":
    main()
