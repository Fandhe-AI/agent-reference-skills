# Brief: AWS wave-1 hand-written guide pipeline — inventory, fetch, units, issue template, pilot (2026-12-02)

Read first: `$A/brief-phase0-common.md` (paths, hard rules — all apply), `$R/_/local-plans/aws-skills.md` (IN FULL),
`$R/_/local-plans/aws-skills-phase0.md` (esp. "0-11 ゲートのユーザー決定" and "試行前のユーザー決定" — binding), `$A/phase0-A.md`,
`$A/phase0-B.md`, `$A/trial-prep.md` (last sections), `$A/trial-rounds.md` (what Codex flagged on the trial PRs), `$R/AGENTS.md`,
`$R/.claude/rules/reference-template.md`, `$R/.claude/rules/skill-update-pitfalls.md`.
`R=<REPO_ROOT>`, `A=$R/_/tools/aws`,
`S=<SCRATCH>/aws`.

Precedent to copy, not reinvent: the Azure guide pipeline built today, `$R/_/tools/azure/tools/guide_*.py` (inventory, fetch,
clean, units, `guide_check_unit.py`, `guide_issue_template.md`) and its outputs `$R/_/tools/azure/out/guides-units-v7/`. Read
them; do not edit anything under `$R/_/tools/azure/`. AWS tools you may reuse: `$A/tools/clean_twin.py`, `fetch_twins.sh`,
`check_skills.py`, `secret_gate.py`, `plan_units.py`, `make_license_draft.py`. Back up any existing `$A/tools/*` file before
editing it to `$A/tools/bak/<name>.<YYYYMMDD-HHMM>`. You own new files `$A/tools/guide_*`, `$A/data/guides/`, `$A/out/guides*`.
Do not touch `$A/out/gen*`, `$A/out/units*` (machine pages are final: `out/gen23`, `out/units-v7`, 29 PRs).

Status: the 3 trial PRs (#1486–#1488) are merged; aws-iam is on main. Machine pages (API operations / shapes / iam-actions /
CloudFormation resource types / index) are generated. What is missing is every hand-written guide page of wave 1
(`aws-iam` / `aws-cli` / `aws-sdk-js` / `aws-sdk-python` / `aws-sdk-rust` / `aws-cloudformation` / `aws-cdk` / `aws-lambda` /
`aws-s3` / `aws-dynamodb`), plus the SKILL.md / LICENSE parts those need. Goal: everything needed so that hand-written pages can
be written later by agents in separate git worktrees, one issue = one PR, reading inputs by ABSOLUTE path from `$A` (worktrees
do not contain the gitignored `_/`).

## Tasks
1. **Page inventory per wave-1 skill**: from `guides.tsv` / `assign.tsv` and each guide's `llms.txt`, list the transcribable
   English pages of the guides owned by the skill (exclude API References (machine-generated), CFN TemplateReference (decision 3-3),
   SDK for Python v4 Developer Preview (3-2), release notes / document history lists, AI-generated sections that `clean_twin.py`
   removes). For `aws-cli` / `aws-sdk-*` / `aws-cdk` also find the sources the plan names (aws-cli User Guide and v2 command
   reference for the 197 CLI-specific commands; SDK developer guides; JS SDK v3 API reference alternative per plan item 4; Rust SDK
   per plan item 7 (`awslabs/aws-sdk-rust` tag, docs.rs, developer guide); CDK developer guide + `aws/aws-cdk` tag for the 23,390
   types / L1 14,447 = 1:1 with CFN). Assign each page a reference category (`references/<category>/`, ≤ 22 per skill).
   Write `$A/data/guides/<skill>.tsv`. Report page counts per skill vs the Phase 0 estimate (per skill ~15k lines assumption).
2. **Fetch + clean all inventoried pages** into `$A/data/guides/pages/<skill>/…` (durable — issue agents read these): the
   `.md` twin / full.md per Phase 0 (A), HTML only for the 10 Important / Warning cases (decision 3-1), 4 parallel max
   (decision 3-5), generic UA, back off on 429. Record URL, retrieval date and Document history date (if available) per page in
   an index TSV; list un-restorable spots for manual review. Long pages get a section index.
3. **Code-less pages**: count pages per skill whose source has no code block. The AWS guides have NO fence exception (only
   machine pages do; `AGENTS.md`). The normal rule applies: borrow a verbatim snippet from a related page within the skill's scope
   with `Snippet taken from <URL>`, never fabricate, merge pages when nothing related exists. Report the counts and, if large, the
   options (e.g. the `gcp-architecture` / `azure-*` style exception, which needs a user decision and a rule PR) — do not decide.
4. **CLI / CDK granularity proposals** (open items from 0-11): give concrete options with page / line / PR counts for (a) the 197
   CLI-specific commands (`aws s3`, `aws configure`, … — per command vs per group), and (b) CDK constructs (L2/L3 per module;
   L1 handled by pointing to aws-cloudformation's machine pages?). Do not decide; these go to the user.
5. **Unit lists** (`$A/out/guides-units-v1/<skill>-<n>.tsv` + summary): PR-sized units (≤ 4,350 lines / 328,000 bytes of OUTPUT,
   output size estimated from cleaned input with a ratio you measure on merged GCP / AWS hand pages vs their twins), keeping a
   category together where possible, ordered per skill after that skill's machine units (`out/units-v7`). Each unit self-contained:
   target paths, category README entries, partial-SKILL.md rule (description extended cumulatively, existing keywords kept),
   LICENSE.md / SKILL.md attribution block per `trial-prep.md`. For aws-cli / aws-cdk, make units only for the parts that do not
   depend on task 4's open decisions, and say which.
6. **Issue body template** (`$A/out/guides-units-v1/ISSUE_TEMPLATE.md`, English instructions + Japanese title line) for one unit:
   read inputs by absolute path; write pages per the template (verbatim code; `Adapted (not in the official docs): …` before a
   changed fence; Notes `- Source:` with URL + retrieval date; English bodies; `source:` frontmatter); update category README and
   the partial SKILL.md; run the checks by absolute path (`$A/tools/check_skills.py`, `secret_gate.py` via STDIN, markdownlint with
   `$R/.markdownlint.jsonc`); the standing rules (no deletes, no AWS APIs/credentials, English sources only, no fabrication); and a
   pre-check list of what Codex repeatedly flagged (skill-update-pitfalls.md, trial-rounds.md: safety of examples, unverified
   claims, cross-page contradictions, guide vs product-doc inconsistencies as `Source inconsistency:` Notes).
7. **Pilot**: do ONE unit yourself into `$S/pilot-guides/skills/…` (not the repo), run the checks, and report the result and what
   the template needed to change.

Report (Japanese, short): page counts per skill vs estimate, fetch results (pages, failures, manual-review spots), code-less page
counts + options, CLI / CDK options, unit totals, pilot result, files created, open questions for the user.
