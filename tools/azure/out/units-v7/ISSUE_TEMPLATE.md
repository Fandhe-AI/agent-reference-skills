feat({skill}): 機械生成リファレンスを追加する（unit m{n}/{of}）

<!--
Issue body template for ONE machine-generated unit of the azure-* skills (template m2, 2026-12-02: m1 switched to gen7 / units-v7 after the generator fixed anchor-less type
pointers; same unit file sets and held marks as v6; layout.md v1.7).
Units: $Z/out/units-v7/<skill>-m<n>.txt (503 units; plan $Z/out/units-v7.plan.tsv; filing index with status and
dependsOn: $Z/out/units-v7/FILING.tsv). Placeholders: {skill} {n} {of} {unit} (e.g. azure-redis-m1) {topic} (Japanese:
the REST unit / az group / RBAC provider of the unit, e.g. "Azure Managed Redis の REST・az・RBAC") {files} {lines} {bytes}
(plan row) {prev} (FILING.tsv `depends_on`) {Z} (= <REPO_ROOT>/_/tools/azure).
One issue = one unit = one PR. First line = issue / PR title = commit subject (<= 72 characters,
.claude/rules/conventional-commits.md; this fixed form is <= 64 for every azure-* skill, so {topic} goes into the body,
not the title).

Filing rules (coordinator):
- Do NOT file the 36 units whose FILING.tsv status is not `file`: 35 `held_for_secret_review` (azure-terraform-m6, m11-m15,
  m17-m19, m21-m23, m25, m28-m31, m34-m43, m45, m46, m48-m53; azurerm example values under the user's review,
  decisions.md 2026-12-02) and 1 `blocked_by_held` (azure-terraform-m32, links into held pages). unit_tree.py refuses
  them (exit 3).
- Order per skill (layout.md §6, coordinator decision 2026-12-02): the skill's hand-written guide units
  ($Z/out/guides-units-v8/, template there) first, then machine units m1..mN. Units of one skill are SERIAL:
  dependsOn = {prev} from FILING.tsv (m1 depends on the skill's last guide unit; 8 skills have no guide unit and start
  at m1; held / blocked units are skipped in the chain). Different skills may run in parallel. LICENSE.md and SKILL.md
  are normally already on main from guide unit 1 (gen5, gen6 and gen7 LICENSE.md are byte-identical, cmp 2026-12-02); the
  wrapper only writes them if absent.
-->

## Unit

| Field | Value |
| --- | --- |
| Skill | `{skill}` (machine-generated unit m{n} of {of}; after the skill's hand-written guide units) |
| Unit list | `{Z}/out/units-v7/{unit}.txt` |
| Topic | {topic} |
| Size (plan) | {files} files, {lines} lines, {bytes} bytes (pages + READMEs + LICENSE.md in m1; whole PR incl. SKILL.md ≤ 4,500 changed lines and ≤ 340,000 bytes) |
| Depends on | {prev} (must be merged to main first; the wrapper refuses to build otherwise) |

`Z=<REPO_ROOT>/_/tools/azure`. `_/` is gitignored and is **not** in your
worktree: every input and tool is read by its **absolute** path under `$Z`. Write only inside your worktree (`W`), only
under `skills/{skill}/`.

The pages are **final generator output** (`$Z/out/gen7`, checks in `$Z/out/gen7-checks/`; layout.md §2–§5). Do not edit,
regenerate, reformat or "fix" any generated page, README, LICENSE.md. If a check fails on generated content, stop and
report; do not patch it.

## Steps

Run from the worktree root, on a branch from current `origin/main`. Shell variables do not persist between tool calls:
every block below sets `Z` and `W` itself.

1. **Build the tree**:

   ```bash
   Z=<REPO_ROOT>/_/tools/azure; W="$(git rev-parse --show-toplevel)"
   python3 -I "$Z/tools/unit_tree.py" build {unit} "$W"
   ```

   It refuses (exit 2) until every hand-written guide unit of the skill (`$Z/out/guides-units-v8/`) and the previous
   machine units are in the branch. It copies the listed pages byte for byte from `$Z/out/gen7/{skill}/`, writes `LICENSE.md` from
   `$Z/out/gen7/{skill}/LICENSE.md` if the branch has none (an existing one must be identical, else it stops), rebuilds
   every generated README of the skill keeping only rows whose target is in the branch (hand-written guide READMEs are
   left alone), and writes a partial `SKILL.md` from `$Z/out/gen7/{skill}/SKILL.md` **only if the branch has none**
   (tree lines and mapping rows of categories not yet in the branch removed). It refuses held / blocked units (exit 3) and
   units whose predecessors are missing (exit 2).

2. **SKILL.md** (Japanese; layout.md §6):
   - Written by the wrapper (only when no guide unit created it): read it; keep the wording. The wrapper already removed the
     description / 探索手順 / 出典 phrases of categories not yet in the branch (REST / az / RBAC / azurerm).
   - Already present (the usual case: a guide unit or an earlier machine unit): extend it by hand to match `$Z/out/gen7/{skill}/SKILL.md`
     for the categories now in the branch: add the tree line (`    <cat>/README.md`) and the mapping row
     (`| ... | \`references/<cat>/\` | [references/<cat>/README.md](references/<cat>/README.md) |`) of every machine
     category (`rest` / `cli` / `rbac` / `azurerm` / index categories) that this unit adds, copied verbatim from that file;
     keep the 対象外 / 他スキルとの使い分け / 出典とライセンス sections. For each category this unit adds, put back the
     gen7 phrase verbatim: in the description (`REST API（azure-rest-api-specs の operation・型）` / `az CLI（全コマンド・全パラメーター・例）` /
     `組み込みロールと resource provider operations` / `Terraform AzureRM provider の docs（MPL-2.0）`, joined with `・` in that order),
     in 探索手順 step 2 and in the 出典 sentence (`REST は …` / `az は …` / `RBAC は …`, joined with `、` in that order).
     `check` fails if a present category's phrase is missing or an absent category's phrase is present.
   - description: keep **every keyword of the existing description**; add the gen7 description's keywords (REST API /
     az CLI / 組み込みロール …) when this unit brings the matching category; prefix `Microsoft Azure (learn.microsoft.com/azure) の`
     (Foundry skills: the Foundry prefix of check_skills.py PREFIXES); ≤ 400 characters after folding whitespace
     (`python3 -I -c 'import re,sys;t=open(sys.argv[1],encoding="utf-8").read();d=re.search(r"description: >\n(.*?)\nuser-invocable",t,re.S).group(1);print(len(" ".join(d.split())))' skills/{skill}/SKILL.md`);
     old names (`$Z/out/gen7/old_names_by_skill.tsv`) in the first 160 characters (check_skills.py checks it).
   - Mapping table: only categories present in the branch. ≤ 150 lines / 12,000 bytes. Other skills by plain name only.

3. **Stage and check** (fail-closed; every line `OK`, last line `RESULT {unit}: PASS`):

   ```bash
   Z=<REPO_ROOT>/_/tools/azure; W="$(git rev-parse --show-toplevel)"; cd "$W"
   git add "skills/{skill}"
   python3 -I "$Z/tools/unit_tree.py" check {unit} "$W"; echo "unit_tree rc=$? (0 = pass)"
   set -o pipefail; npx -y markdownlint-cli2 --config "$W/.markdownlint.jsonc" "skills/{skill}/**/*.md"; echo "markdownlint rc=$?"
   ```

   `check` verifies: predecessors present; pages byte-identical to gen7; LICENSE.md equal to gen7; READMEs equal to the
   state-based rebuild; SKILL.md maps and names (description / 出典) exactly the machine categories present; links resolve inside the skill; only
   `skills/{skill}/` changed and everything is staged; `check_skills.py` with the gen7 flags (`--require-license`,
   `--doc-tiers data/services.tsv`, `--old-names`, `--allow` = `data/check_allow.tsv` + `gen7/check_allow_generated.tsv`,
   and the spec / az re-derivation `--specs --rest-ops --az-commands` against the pinned copy
   `$Z/data/specs-pinned/` (PINS.txt)); diff of
   `git diff --cached <merge-base>` ≤ 4,500 changed lines and ≤ 340,000 bytes; `$Z/tools/secret_gate.py` on that diff via
   **STDIN** (non-empty asserted; rc 0 clean / 1 review / ≥ 2 error; values never printed). Every fileable unit is expected
   to be `review 0` (mark_held_units.py put all review hits into held units). Read the added SKILL.md lines yourself
   (`.claude/rules/security.md`). Any NG after fixing SKILL.md: stop and report with the output.

4. **Commit** (Conventional Commits; never `--no-verify`; HEREDOC): subject = the title line (≤ 72 characters, Japanese),
   body lines ≤ 100 characters, ending with `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`. Re-run step 3
   after the commit and quote both outputs in the PR body.

5. **PR**: one PR for this unit, title = the title line. Body: Summary (REST units / az groups / RBAC pages added,
   READMEs rebuilt, SKILL.md changes), `unit_tree.py check` and markdownlint output verbatim, diff size
   (`git diff --numstat origin/main...HEAD | awk '{s+=$1+$2} END{print s}'`, `git diff origin/main...HEAD | wc -c`),
   `Refs #<this issue>`, and end with: `🤖 Generated with [Claude Code](https://claude.com/claude-code)`

## Review rounds

- The recurring P2 "CLAUDE.md skill list not updated": answer with the split-PR precedent (the family line is updated by
  the last PR) and resolve.
- Findings on generated content (request lines, parameter tables, az examples, role JSON, the `Caution:` / `No official
  example:` lines, azurerm text) are not fixed in the PR: report file + line to the coordinator (generator fix and new
  gen). Findings on SKILL.md are fixed in the PR. Resolve every thread before merge; stop after 5 rounds.

## Standing rules

- Never delete files with any tool (no `rm`, `git rm`, `git clean`, `os.remove`); never `sed -i`. Overwrite instead.
- No Azure sign-in, Azure APIs, credentials or subscriptions. No network except `git` / `gh` / `npx markdownlint-cli2`.
- Never fabricate: nothing in SKILL.md that is not in the branch's pages or in `$Z/out/gen7/{skill}/SKILL.md`.
- Do not touch other skills, `CLAUDE.md`, `.claude/`, `AGENTS.md` or `_/`.

## Verification (2026-12-02, gen7 / units-v7, fresh shallow clone of main 55324535 — not pushed)

- azure-ai-search-services-m1 (first FILING.tsv row; the skill has no guide unit): `build` wrote 26 pages, LICENSE.md,
  READMEs and a partial SKILL.md; `check` all OK, `check_skills.py ... findings: 0` with the spec / az re-derivation
  against `$Z/data/specs-pinned/`, `secret_gate ... review 0` rc 0, 4,193 changed lines / 284,387 bytes; markdownlint
  0 issues.
- azure-aks-m1 (first row whose dependsOn is a guide unit, azure-aks-3): `build` on main refuses (exit 2) because the
  pages of guide units azure-aks-1..3 are not in the branch (the wrapper reads every guide unit of the skill from
  `$Z/out/guides-units-v8/` and requires all their `target_path` pages).
