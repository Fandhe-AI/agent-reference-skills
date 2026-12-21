#!/usr/bin/env python3
"""Assemble / check ONE machine-generated aws-* unit inside a worktree (2026-12-02, issue template
$A/out/units-v9/ISSUE_TEMPLATE.md). Self-contained (stdlib only; nothing is imported from tools/ because `python3 -I`
does not put the script directory on sys.path). Never deletes files.

Usage:
  python3 -I unit_tree.py build <unit> <worktree>
  python3 -I unit_tree.py check <unit> <worktree> [--base <rev>]      (default base: merge-base of origin/main and HEAD)
  Options for both (2026-12-11, wave-2 pilot aws-cognito; wave-1 behaviour is unchanged without them):
    --units <dir>      read the unit lists <dir>/<skill>-<n>.txt instead of $A/out/units-v11. If <dir>/_known_review.tsv
                       exists (columns unit, path, line, rule; written only after the user approved the hits), its rows are
                       added to KNOWN_REVIEW. A file named _known_review.PROPOSED.tsv is never read.
    --max-bytes <n>    size cap of the staged diff in bytes (default 340,000; wave 2 uses 300,000). The review-diff check below
                       requires <= this value minus 10,000, i.e. 330,000 with the default and 290,000 with --max-bytes 300000.
                       The ai-review local-llm job refuses at 300,000, so run units with --max-bytes 300000 (gen129 note)
    --allow-claude-md  check only: CLAUDE.md may also change (the PR that first lands the skill adds it to Current Skills)
  Options added 2026-12-12 (waves 2/3, gen49 / units-v12; behaviour without them is unchanged):
    --gen <dir>        generated tree to copy / compare pages from instead of $A/out/gen38 (waves 2/3: $A/out/gen49).
                       If <units dir>/_gen.txt exists (a path relative to $A, e.g. out/gen49) it is used when --gen is
                       omitted, and a different --gen is an error.
    forward links      if <units dir>/_forward_links.tsv exists (columns unit, page, target, target_unit; written by
                       plan_units.py --allow-forward for the user-approved residual group only), a relative link that does
                       not resolve is accepted ONLY when its (page, target) pair is listed there AND the target's unit number
                       is greater than the unit being checked (same skill). The same pairs are the only `リンク切れ` findings of
                       check_skills.py that are accepted. Any other broken link stays NG; once the target's unit is merged
                       (target unit <= this unit) the link must resolve. While such an iam-actions group is incomplete,
                       check_skills.py's count claim of that prefix in iam-actions/README.md (totals of all parts vs the
                       partial tables) is also waived -- for that prefix only, and only until its last part is merged.
    staged links       (2026-12-16, gen80; user decision 2026-12-16 for the ec2 iam-actions group only) if
                       <units dir>/_staged_links.tsv exists (columns unit, page, target, restore_unit), the expected bytes of
                       `page` in `unit` (build and the byte-identity check) are the generated page with the link
                       `[<t>](<t>)` (t = basename of target) on its `- Other parts of this prefix:` line replaced by
                       `` `<t>` (not included) `` -- the target does not exist yet, so the link would be broken. Each link
                       must occur exactly once on that line (else error). `restore_unit` (later unit, same skill) must list
                       both `page` and `target`; it then expects the normal generated page again, so after it every page is
                       byte-identical to the generator output. While a staged iam-actions group is incomplete the README
                       count waiver above applies to it as well.

<unit> is either a unit list of units-v11 (`$A/out/units-v11/aws-iam-1.txt`, or just `aws-iam-1`) or a waiter unit id
(`cli-waiters-3`, split of $A/out/cli-waiters-v12/units-v3/_units.tsv).

build:
  1. Copies every listed page (not SKILL.md, not README.md) byte for byte from the generated tree
     (units-v11: $A/out/gen38/<skill>/...; cli-waiters: $A/out/cli-waiters-v12/skills/aws-cli/...). A page that already exists
     with different bytes is overwritten and reported as MODIFIED (aws-iam-7 updates sts/operations-1.md this way;
     units-v9 refresh pages: aws-lambda-1 lambda-web/operations-1.md, aws-s3-1 s3-control/shapes-1/2.md,
     aws-dynamodb-1 dynamodb-streams/shapes-1.md replace pages already on main -- expected).
  2. LICENSE.md: written only if the worktree has none, from the generated tree (= $A/LICENSE.draft.md with {{SKILL}}
     replaced; cli-waiters has no generated LICENSE.md, so the draft is used directly). An existing LICENSE.md that
     differs from that text is an error (stop and report).
  3. Rebuilds EVERY README.md of the skill (the ones already in the worktree and the ones the unit lists) from the
     generated README: the header lines are kept and a table row is kept only when the file it links to exists in the
     worktree after step 1. Deepest README first, so a model README exists before the README that links to it. This is
     state-based (what is in the branch), not unit-number-based, and also replaces stale rows that main still carries
     (for example the Japanese row of aws-iam references/iam-actions/README.md).
  4. Does NOT write SKILL.md (hand-written per unit; see the template).
  Refuses to run when a predecessor unit of the same skill (same list prefix with a smaller number) is not in the
  worktree yet (units are serial per skill).

check (fail-closed, exit 0 only if every item is OK):
  - predecessor units present; every listed page is byte-identical to the generated page; every README equals the
    rebuild of step 3; LICENSE.md equals the draft
  - only files under skills/<skill>/ differ from the base; nothing unstaged / untracked under skills/<skill>/
    (stage with `git add skills/<skill>` first; the checks read the index, so they work before and after the commit)
  - every relative link of every page of the skill resolves inside the skill (code spans / fences excluded)
  - check_skills.py on the skill (--expect-prefix, --license-draft, --iam-no-example; --models / --fence-audit only when
    the pinned copy $A/data/models-pinned/api-models-aws exists -- otherwise SKIPPED, the byte identity with gen38
    carries those audits because gen38 passed them, $A/out/gen38-checks/); since gen100 with --deprecation-pages <the
    unit's list>, so check_skills' deprecation-notes check looks only at this unit's pages (pages already on main that
    predate the rule do not fail later units)
  - size of `git diff --cached <base>`: added + deleted lines <= 4,500 and bytes of the diff text <= 340,000
    (gen98, 2026-12-18: the bytes are those of `git -c core.quotePath=false diff --cached --no-color --no-ext-diff
     --no-textconv --unified=10 <base>`, i.e. what the ai-review local-llm job measures against its max-diff-bytes, and
     must be <= --max-bytes minus 10,000 (default 340,000 -> 330,000; the working value is --max-bytes 300000 -> 290,000,
     which is what the ai-review job can accept). PR #3290 passed with the default 3-line context
     (294,475 B) and was refused by the reviewer at 300,868 B.)
  - secret_gate.py on the staged diff via STDIN (non-empty diff asserted; rc 0 = clean, 1 = review, >= 2 = error).
    Values are never printed.
markdownlint needs npx (network) and is run separately (see the template).
"""
import tempfile
import os
import re
import subprocess
import sys

A = "<REPO_ROOT>/_/tools/aws"
# 2026-12-02: gen25（#1510 の Codex P2 = エラーからだけ参照される型の定義の欠落を直した生成物）と units-v8 に切り替え
# 2026-12-02: gen26（Kind 行の空の HTTP 状態を直した生成物）と units-v9 に切り替え
# 2026-12-03: gen30（#1528: main に入ったレビュー修正を生成器へ戻した = README の要約の lead()、errata の table_text、
# data/review_notes.tsv）。gen26 との差は README 19 件と、main と同じ内容になった 4 ページだけなので units-v9 のリストのまま。
# cli-waiters は cli-waiters-v10（#1769: Options / Props を表に。unit 分割は units-v3）
# 2026-12-03: gen31（#1758 の Codex P0 6 件を errata.tsv の 9 行で Notes に訂正）。merged の shapes-2.md にも 1 行増えるので
# units-v10（= units-v9 + aws-cloudformation-2 に shapes-2.md の差し替え）。cli-waiters-v12（RST のインラインリテラルを直した）
# 2026-12-03: gen32（#1791: GetBucketPolicy の公式例の混入トークンを data/example_fixes.tsv で直し Adapted、GetPart の
# s3:GetIncompleteUpload を review_notes.tsv の Notes に）。gen31 との差は aws-s3 の s3/operations-2.md だけ
# 2026-12-03: gen38（#1826: iam-actions の operation 表で、節の項目が別 API の同名 operation の action を畳んだ行を検証後の対応に、
# README の要約は <note> / <important> を除いて括弧内・略語の "." で切らない）。units-v11 = units-v10 と同じリスト
GEN = os.path.join(A, "out", "gen38")
UNITS = os.path.join(A, "out", "units-v11")
WAIT = os.path.join(A, "out", "cli-waiters-v12")
DRAFT = os.path.join(A, "LICENSE.draft.md")
# api-models-aws の pin（5f678016…）の恒久コピー（2026-12-02 コーディネーター決定 4。出典と pin は data/models-pinned/PINS.txt）
MODELS = os.path.join(A, "data", "models-pinned", "api-models-aws")
# cli-waiters の unit 分割は units-v2（2026-12-02 コーディネーターが再分割。旧 _units.tsv は cli-waiters-1 が上限超過）
WAIT_UNITS = os.path.join(WAIT, "units-v3", "_units.tsv")
LIM_LINES, LIM_BYTES = 4500, 340000
# gen98: AI レビュー（ai-review の diff-context-lines: 10）と同じ文脈行数で数え、上限から余裕を引く（check の size の行）
REVIEW_CONTEXT, REVIEW_MARGIN = 10, 10000
ALLOW_CLAUDE_MD = False
# (unit, path, line in the new file, rule): gate hits approved by the coordinator. Measured 2026-12-02 by scanning every
# unit's file set: only aws-lambda-2 has a hit, this one.
# gen25 で同じ行が 842 -> 973 行目に移動（行の内容は gen23 の 842 行目と同一、2026-12-02 確認）。gen26 / units-v9 でも
# aws-lambda-2 の 973 行目のまま（secret_gate で再計測、2026-12-02）。
KNOWN_REVIEW = {("aws-lambda-2", "skills/aws-lambda/references/api/lambda/shapes-2.md", 973, "key")}
# 2026-12-12: (page, target) -> target unit id, from <units>/_forward_links.tsv (see the docstring)
FWD_LINKS = {}
# 2026-12-16 (gen80): (unit, page) -> [(target, restore_unit)], from <units>/_staged_links.tsv (see the docstring)
STAGED = {}
OTHER_PARTS = "- Other parts of this prefix: "


def _unit_no(uid):
    m = re.fullmatch(r"(aws-[a-z0-9-]+?)-(\d+)", uid)
    return (m.group(1), int(m.group(2))) if m else (uid, -1)


def fwd_allowed(uid, page, target):
    """True if page -> target is a listed forward link whose target unit comes after uid in the same skill."""
    tu = FWD_LINKS.get((page, target))
    if tu is None:
        return False
    (s1, n1), (s2, n2) = _unit_no(uid), _unit_no(tu)
    return s1 == s2 and n1 >= 1 and n2 > n1


def pending_iam_groups(uid):
    """iam-actions page-name stems (ec2 for ec2-1.md ...) whose split group still has parts in a later unit than uid.
    While a group is incomplete, check_skills.py's count claim for it (the README row states the totals of all parts)
    cannot match the partial tables; only that finding is waived, and only for these stems."""
    out = set()
    rows = list(FWD_LINKS.items()) + [((page, t), ru) for (_, page), lst in STAGED.items() for t, ru in lst]
    for (page, target), tu in rows:
        if "/references/iam-actions/" in target:
            (s1, n1), (s2, n2) = _unit_no(uid), _unit_no(tu)
            if s1 == s2 and n2 > n1:
                out.add(re.sub(r"-\d+\.md$", "", os.path.basename(target)))
    return out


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


def resolve(unit):
    """-> (unit id, skill, gen root that holds <skill>/..., list of skills/... paths, [predecessor (id, paths)])."""
    base = os.path.basename(unit)
    if base.endswith(".txt"):
        base = base[:-4]
    m = re.fullmatch(r"cli-waiters-(\d+)", base)
    if m:
        n = int(m.group(1))
        rows = {}
        for l in open(WAIT_UNITS, encoding="utf-8").read().split("\n")[1:]:
            if l.strip():
                c = l.split("\t")
                rows[c[0]] = c[4].split()
        if base not in rows:
            die(f"unknown waiter unit {base}")
        mk = lambda u: ["skills/aws-cli/references/cli-waiters/" + f for f in rows[u]] + \
            ["skills/aws-cli/references/cli-waiters/README.md", "skills/aws-cli/LICENSE.md", "skills/aws-cli/SKILL.md"]
        preds = [(f"cli-waiters-{k}", mk(f"cli-waiters-{k}")) for k in range(1, n)]
        return base, "aws-cli", os.path.join(WAIT, "skills"), mk(base), preds
    m = re.fullmatch(r"(aws-[a-z0-9-]+?)-(\d+)", base)
    if not m:
        die(f"cannot parse unit {unit!r}")
    skill, n = m.group(1), int(m.group(2))
    lp = os.path.join(UNITS, base + ".txt")
    if not os.path.exists(lp):
        die(f"no unit list {lp}")
    files = read_list(lp)
    preds = []
    for k in range(1, n):
        pp = os.path.join(UNITS, f"{skill}-{k}.txt")
        if not os.path.exists(pp):
            die(f"missing predecessor list {pp}")
        preds.append((f"{skill}-{k}", read_list(pp)))
    bad = [f for f in files if not f.startswith(f"skills/{skill}/")]
    if bad:
        die(f"unit lists files outside skills/{skill}/: {bad[:3]}")
    return base, skill, GEN, files, preds


def expected_page(uid, gen, rel):
    """Bytes the unit `uid` must carry for page `rel`: the generated page, with the staged links of _staged_links.tsv
    (only for this unit and page) written as `` `<t>` (not included) `` on the "Other parts of this prefix" line."""
    data = open(gen_path(gen, rel), "rb").read()
    rows = STAGED.get((uid, rel))
    if not rows:
        return data
    lines = data.decode("utf-8").split("\n")
    idx = [i for i, l in enumerate(lines) if l.startswith(OTHER_PARTS)]
    if len(idx) != 1:
        die(f"staged page {rel}: {len(idx)} '{OTHER_PARTS.strip()}' lines in the generated page (need exactly 1)")
    line = lines[idx[0]]
    for target, _ru in rows:
        t = os.path.basename(target)
        link = f"[{t}]({t})"
        if line.count(link) != 1 or data.decode("utf-8").count(link) != 1:
            die(f"staged page {rel}: link {link} must occur exactly once, on the Other parts line")
        line = line.replace(link, f"`{t}` (not included)")
    lines[idx[0]] = line
    return "\n".join(lines).encode("utf-8")


def is_page(rel):
    b = os.path.basename(rel)
    return b not in ("README.md", "SKILL.md", "LICENSE.md")


def gen_path(gen, rel):
    return os.path.join(gen, rel[len("skills/"):])


def license_text(gen, skill):
    g = os.path.join(gen, skill, "LICENSE.md")
    if os.path.exists(g):
        return open(g, "rb").read()
    return open(DRAFT, encoding="utf-8").read().replace("{{SKILL}}", skill).encode("utf-8")


def readme_rebuild(gen, wt, rel):
    """Return the partial README bytes for skills/... README rel, or None when the generated README is missing."""
    g = gen_path(gen, rel)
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
    root = os.path.join(wt, "skills", skill)
    for d, _, fs in os.walk(root):
        for f in fs:
            if f == "README.md":
                out.add(os.path.relpath(os.path.join(d, f), wt))
    return sorted(out, key=lambda r: (-r.count("/"), r))


def missing_preds(wt, preds):
    miss = []
    for uid, fl in preds:
        n = [f for f in fl if is_page(f) and not os.path.exists(os.path.join(wt, f))]
        if n:
            miss.append(f"{uid} ({len(n)} pages missing, e.g. {n[0]})")
    return miss


def build(unit, wt):
    uid, skill, gen, files, preds = resolve(unit)
    if not os.path.isdir(os.path.join(wt, ".git")) and not os.path.isfile(os.path.join(wt, ".git")):
        die(f"{wt} is not a git worktree")
    miss = missing_preds(wt, preds)
    if miss:
        die("predecessor units are not in this branch yet (merge them first): " + "; ".join(miss))
    new = mod = same = 0
    for rel in files:
        if not is_page(rel):
            continue
        src = gen_path(gen, rel)
        if not os.path.exists(src):
            die(f"generated page missing: {src}")
        data = expected_page(uid, gen, rel)
        dst = os.path.join(wt, rel)
        if os.path.exists(dst):
            if open(dst, "rb").read() == data:
                same += 1
                continue
            print(f"MODIFIED {rel} (exists in the branch with different bytes; replaced by the generated page)")
            mod += 1
        else:
            new += 1
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        open(dst, "wb").write(data)
    lic = os.path.join(wt, "skills", skill, "LICENSE.md")
    want = license_text(gen, skill)
    if os.path.exists(lic):
        if open(lic, "rb").read() != want:
            die(f"{lic} differs from the license draft; stop and report")
        print("LICENSE.md: already present and equal to the draft")
    else:
        open(lic, "wb").write(want)
        print("LICENSE.md: written from the draft")
    for rel in skill_readmes(wt, skill, files):
        data, kept, dropped = readme_rebuild(gen, wt, rel)
        if data is None:
            print(f"README {rel}: no generated README, left as is")
            continue
        if kept == 0:
            print(f"README {rel}: no row would remain, not written")
            continue
        dst = os.path.join(wt, rel)
        old = open(dst, "rb").read() if os.path.exists(dst) else None
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        open(dst, "wb").write(data)
        state = "created" if old is None else ("unchanged" if old == data else "updated")
        print(f"README {rel}: {state}, rows kept {kept}, dropped {dropped}")
    print(f"unit {uid} skill {skill}: pages new {new} modified {mod} unchanged {same}")
    print("NEXT: edit skills/%s/SKILL.md by hand (template section 'SKILL.md'), then "
          "`git add skills/%s` and run the check subcommand." % (skill, skill))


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
    uid, skill, gen, files, preds = resolve(unit)
    ng = []
    ok = lambda m: print("OK " + m)
    bad = lambda m: (ng.append(m), print("NG " + m))
    miss = missing_preds(wt, preds)
    (bad if miss else ok)("predecessor units present" + (": " + "; ".join(miss) if miss else f" ({len(preds)})"))
    diffp = [rel for rel in files if is_page(rel)
             and (not os.path.exists(os.path.join(wt, rel))
                  or open(os.path.join(wt, rel), "rb").read() != expected_page(uid, gen, rel))]
    nst = sum(1 for rel in files if (uid, rel) in STAGED)
    (bad if diffp else ok)(f"listed pages byte-identical to the generated tree ({sum(map(is_page, files))})"
                           + (f" [{nst} with staged links per _staged_links.tsv]" if nst else "")
                           + (f": differ/missing {diffp[:5]}" if diffp else ""))
    lic = os.path.join(wt, "skills", skill, "LICENSE.md")
    (ok if os.path.exists(lic) and open(lic, "rb").read() == license_text(gen, skill) else bad)("LICENSE.md == draft")
    rbad = []
    for rel in skill_readmes(wt, skill, files):
        data, kept, _ = readme_rebuild(gen, wt, rel)
        if data is None or kept == 0:
            continue
        p = os.path.join(wt, rel)
        if not os.path.exists(p) or open(p, "rb").read() != data:
            rbad.append(rel)
    (bad if rbad else ok)("READMEs equal the state-based rebuild" + (f": {rbad}" if rbad else ""))
    sk = os.path.join(wt, "skills", skill, "SKILL.md")
    (ok if os.path.exists(sk) else bad)("SKILL.md present")
    # links
    root = os.path.join(wt, "skills", skill)
    broken = []
    fwd_ok = set()   # (skill-relative page, link) accepted as forward links (also used for the check_skills findings)
    for d, _, fs in os.walk(root):
        for f in fs:
            if not f.endswith(".md"):
                continue
            p = os.path.join(d, f)
            for l in links(p):
                t = os.path.normpath(os.path.join(d, l))
                if t.startswith(root + os.sep) and not os.path.exists(t) and \
                        fwd_allowed(uid, os.path.relpath(p, wt), os.path.relpath(t, wt)):
                    fwd_ok.add((os.path.relpath(p, root), l))
                    continue
                if not t.startswith(root + os.sep) or not os.path.exists(t):
                    broken.append(f"{os.path.relpath(p, wt)} -> {l}")
    (bad if broken else ok)(f"relative links resolve inside the skill" + (f": {len(broken)} broken, e.g. {broken[:3]}" if broken else "")
                            + (f" (plus {len(fwd_ok)} listed forward links to later units of the same model, "
                               f"_forward_links.tsv)" if fwd_ok else ""))
    # git state
    if base is None:
        base = git(wt, "merge-base", "origin/main", "HEAD").strip()
    st = [l for l in git(wt, "status", "--porcelain", "--untracked-files=all").splitlines() if l.strip()]
    unstaged = [l for l in st if l[1] != " " or l.startswith("??")]
    (bad if unstaged else ok)("everything staged (no unstaged / untracked changes)" + (f": {unstaged[:3]}" if unstaged else ""))
    names = [l for l in git(wt, "diff", "--cached", "--name-only", base).splitlines() if l]
    outside = [n for n in names if not n.startswith(f"skills/{skill}/") and not (ALLOW_CLAUDE_MD and n == "CLAUDE.md")]
    (bad if outside else ok)(f"changed files only under skills/{skill}/ ({len(names)} files)" + (f": {outside[:3]}" if outside else ""))
    num = git(wt, "diff", "--cached", "--numstat", base)
    lines = sum(int(a) + int(b) for a, b, *_ in (l.split("\t") for l in num.splitlines() if l) if a != "-")
    diff = git(wt, "diff", "--cached", base, binary=True)
    # gen98（PR #3290: unit check は既定の文脈 3 行の差分 294,475 B で通ったが、local-llm の AI レビューは
    # `git -c core.quotePath=false diff --no-color --no-ext-diff --no-textconv --unified=10 <merge-base> <head>` を
    # max-diff-bytes 300,000 と比べ、300,868 B で拒否した）: バイト数はレビュー側と同じオプションの差分で数え、上限から
    # REVIEW_MARGIN を引いた値以下を求める（既定 LIM_BYTES 340,000 - 10,000 = 330,000。運用は --max-bytes 300000 を渡して
    # 300,000 - 10,000 = 290,000。gen129: 既定値の説明が 290,000 になっていたのを実際の挙動に直した、挙動は同じ）。
    # secret_gate には従来どおり diff を渡す。
    rdiff = git(wt, "-c", "core.quotePath=false", "diff", "--cached", "--no-color", "--no-ext-diff", "--no-textconv",
                f"--unified={REVIEW_CONTEXT}", base, binary=True)
    cap = LIM_BYTES - REVIEW_MARGIN
    (ok if lines <= LIM_LINES and len(rdiff) <= cap else bad)(
        f"size: {lines} changed lines (<= {LIM_LINES}), review diff (--unified={REVIEW_CONTEXT}) {len(rdiff)} bytes "
        f"(<= {cap} = {LIM_BYTES} - margin {REVIEW_MARGIN}); default-context diff {len(diff)} bytes")
    # check_skills
    cmd = [sys.executable, "-I", os.path.join(A, "tools", "check_skills.py"), os.path.join(wt, "skills"), skill,
           "--expect-prefix", "AWS (Amazon Web Services) の", "--license-draft", DRAFT,
           "--iam-no-example", os.path.join(A, "iam-no-example.txt")]
    if skill == "aws-cli":
        # cli-waiters のページは AWS CLI リファレンスの verbatim の fence で、fence_audit.py の A / B（モデル・SAR 由来）の
        # 分類の対象外（手書きガイドの guide_check_unit.py も --fence-audit を付けない）。
        note = "--models / --fence-audit not applicable to aws-cli (CLI reference fences)"
    elif os.path.isdir(os.path.join(MODELS, "models")):
        cmd += ["--models", MODELS, "--fence-audit", MODELS, os.path.join(A, "data", "iam-twins")]
        # gen100: check_skills の非推奨の Notes の検査（dep_problems）は、この unit の一覧にあるページだけに掛ける。
        # 規則より前に main へ入ったページ（再生成 PR 待ち）で、後の unit の検査を止めないため
        dpf = tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False, encoding="utf-8")
        dpf.write("".join(f + "\n" for f in files))
        dpf.close()
        cmd += ["--deprecation-pages", dpf.name]
        note = "with --models / --fence-audit, deprecation notes on the unit's pages only"
    else:
        note = "--models / --fence-audit SKIPPED (pinned model copy missing; byte identity with gen38 stands in)"
    cp = subprocess.run(cmd, capture_output=True, text=True)
    if "--deprecation-pages" in cmd:
        os.unlink(cmd[cmd.index("--deprecation-pages") + 1])
    last = (cp.stdout.strip().splitlines() or [""])[-1]
    ngs, waived = [], []
    pend = pending_iam_groups(uid)
    for l in cp.stdout.splitlines():
        if l.startswith("NG"):
            m = re.fullmatch(r"NG " + re.escape(skill) + r"/(\S+): リンク切れ (\S+)", l)
            if m and (m.group(1), m.group(2)) in fwd_ok:
                waived.append(l)
                continue
            m = re.fullmatch(r"NG " + re.escape(skill) + r": iam-actions/README\.md の `([^`]+)` の "
                             r"(actions|resource types|condition keys) \d+ が表の \d+ 行と不一致", l)
            if m and m.group(1) in pend:
                waived.append(l)
                continue
            ngs.append(l)
            print("   " + l)
    rc_ok = cp.returncode == 0 or (cp.returncode == 1 and waived and not ngs)
    (ok if rc_ok else bad)(f"check_skills.py rc={cp.returncode} [{note}] {last}"
                           + (f" -- {len(waived)} finding(s) waived (listed forward links / count claim of an incomplete forward or staged "
                              f"iam-actions group), other findings "
                              f"{len(ngs)}" if waived else ""))
    # secret gate
    if not diff.strip():
        bad("secret_gate: staged diff is empty (nothing to scan)")
    else:
        cp = subprocess.run([sys.executable, "-I", os.path.join(A, "tools", "secret_gate.py")], input=diff,
                            capture_output=True)
        summ = [l for l in cp.stdout.decode(errors="replace").splitlines() if not l.lstrip().startswith("REVIEW")]
        rev = [l for l in cp.stdout.decode(errors="replace").splitlines() if l.lstrip().startswith("REVIEW")]
        for l in rev:
            print("   " + l)
        msg = f"secret_gate rc={cp.returncode} (0 clean, 1 review, >=2 error) {' / '.join(summ)[-200:]}"
        # 承認済みの要確認（trial-rounds.md「gen-fix の判断事項」4: lambda/shapes-2.md:842 はモデルの記入例 ARN の誤検出）。
        # rc=1 かつ REVIEW 行がこの組だけのときに限り通す。それ以外の REVIEW・rc>=2 は従来どおり NG（fail-closed）。
        known = {(u, p, n, r) for u, p, n, r in KNOWN_REVIEW if u == uid}
        got = set()
        for l in rev:
            m = re.match(r"\s*REVIEW (?:b/)?(\S+):(\d+) (\S+)$", l)
            got.add((uid, m.group(1), int(m.group(2)), m.group(3)) if m else (uid, l, -1, ""))
        if cp.returncode == 1 and rev and got == known:
            ok(msg + " -- the only hit is the approved one (trial-rounds.md, gen-fix decision 4); say so in the PR body")
        else:
            (ok if cp.returncode == 0 else bad)(msg)
    print(f"RESULT {uid}: {'PASS' if not ng else 'FAIL'} ({len(ng)} NG)")
    sys.exit(0 if not ng else 1)


def _opt(name):
    if name in sys.argv:
        i = sys.argv.index(name)
        v = sys.argv[i + 1]
        del sys.argv[i:i + 2]
        return v
    return None


def main():
    global UNITS, LIM_BYTES, ALLOW_CLAUDE_MD, GEN
    g = _opt("--gen")
    if g:
        GEN = os.path.abspath(g)
        if not os.path.isdir(GEN):
            die(f"--gen {GEN} is not a directory")
    if "--allow-claude-md" in sys.argv:
        sys.argv.remove("--allow-claude-md")
        ALLOW_CLAUDE_MD = True
    u = _opt("--units")
    if u:
        UNITS = os.path.abspath(u)
        kr = os.path.join(UNITS, "_known_review.tsv")
        if os.path.exists(kr):
            for l in open(kr, encoding="utf-8").read().split("\n")[1:]:
                if l.strip():
                    c = l.split("\t")
                    KNOWN_REVIEW.add((c[0], c[1], int(c[2]), c[3]))
        fl = os.path.join(UNITS, "_forward_links.tsv")
        if os.path.exists(fl):
            for l in open(fl, encoding="utf-8").read().split("\n")[1:]:
                if l.strip():
                    c = l.split("\t")
                    # only links between parts of the same split page group (same directory, same name before -<n>.md)
                    stem = lambda x: (os.path.dirname(x), re.sub(r"-\d+\.md$", "", os.path.basename(x)))
                    if len(c) != 4 or stem(c[1]) != stem(c[2]) or not re.fullmatch(r".+-\d+\.md", os.path.basename(c[2])):
                        die(f"_forward_links.tsv row is not a link between parts of one page group: {c}")
                    FWD_LINKS[(c[1], c[2])] = c[3]
        sl = os.path.join(UNITS, "_staged_links.tsv")
        if os.path.exists(sl):
            rows = open(sl, encoding="utf-8").read().split("\n")
            if rows[0].split("\t") != ["unit", "page", "target", "restore_unit"]:
                die(f"{sl}: unexpected header {rows[0]!r}")
            for l in rows[1:]:
                if not l.strip():
                    continue
                c = l.split("\t")
                stem = lambda x: (os.path.dirname(x), re.sub(r"-\d+\.md$", "", os.path.basename(x)))
                if len(c) != 4 or stem(c[1]) != stem(c[2]) or not re.fullmatch(r".+-\d+\.md", os.path.basename(c[2])):
                    die(f"_staged_links.tsv row is not a link between parts of one page group: {c}")
                (s1, n1), (s2, n2) = _unit_no(c[0]), _unit_no(c[3])
                if s1 != s2 or n1 < 1 or n2 <= n1:
                    die(f"_staged_links.tsv: restore_unit must be a later unit of the same skill: {c}")
                for u, need in ((c[0], [c[1]]), (c[3], [c[1], c[2]])):
                    lp = os.path.join(UNITS, u + ".txt")
                    have = read_list(lp) if os.path.exists(lp) else []
                    if any(x not in have for x in need):
                        die(f"_staged_links.tsv: {lp} must list {need}: {c}")
                STAGED.setdefault((c[0], c[1]), []).append((c[2], c[3]))
        # <units>/_gen.txt pins the generated tree of these unit lists (units-v12 / v13 -> out/gen49); --gen must match
        gp = os.path.join(UNITS, "_gen.txt")
        if os.path.exists(gp):
            pinned = os.path.abspath(os.path.join(A, open(gp, encoding="utf-8").read().strip()))
            if g and os.path.abspath(g) != pinned:
                die(f"--gen {os.path.abspath(g)} differs from {gp} ({pinned})")
            GEN = pinned
    mb = _opt("--max-bytes")
    if mb:
        LIM_BYTES = int(mb)
    if len(sys.argv) < 4 or sys.argv[1] not in ("build", "check"):
        print(__doc__)
        sys.exit(2)
    unit, wt = sys.argv[2], os.path.abspath(sys.argv[3])
    if sys.argv[1] == "build":
        build(unit, wt)
    else:
        base = sys.argv[sys.argv.index("--base") + 1] if "--base" in sys.argv else None
        check(unit, wt, base)


if __name__ == "__main__":
    main()
