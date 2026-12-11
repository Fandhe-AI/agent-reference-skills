# Brief: fix the AWS generator after trial PR reviews, regenerate durably (2026-12-02)

Read first: `$A/brief-phase0-common.md` (paths, hard rules — all apply), `$A/trial-prep.md` (esp. the last sections),
`$A/trial-rounds.md`, `$R/_/local-plans/aws-skills-phase0.md` (0-11 decisions), `$R/AGENTS.md` (the aws-* fence exception).
`R=<REPO_ROOT>`, `A=$R/_/tools/aws`,
`S=<SCRATCH>/aws`.
The previous scratch (`$S/api-models-aws`, `$S/gen13`, botocore data) was wiped. Re-create what you need in `$S` from the pins in
`aws-skills-phase0.md` (api-models-aws `5f67801665323ce243c208079783ed895324e99a`, botocore 1.44.15). Put the regenerated output
in a DURABLE dir: `$A/out/gen14/` (and later `gen15` … — never reuse a non-empty dir; `gen_all.sh` refuses).
Do not push, do not open PRs, no git in `$R`. Back up any generator file before editing it to `$A/tools/bak/<name>.<YYYYMMDD-HHMM>`.
Append your results to `$A/trial-prep.md` under a new dated section (Japanese, command evidence).

## Tasks (in this order)
1. **P0 from #1487 (s3-control)**: the generated `operations-2.md` maps operations to the wrong IAM actions —
   `PutPublicAccessBlock` → `s3:PutBucketPublicAccessBlock` (the SAR says `s3:PutAccountPublicAccessBlock`), and Outposts-only
   operations (`PutBucketReplication`, `PutBucketTagging`, … on lines ~315/333/352/370/388 of the trial tree) get `s3:` actions
   although they need `s3-outposts:`. Find the root cause in `gen_ops.py` / the op→action mapping (suspected: matching the model
   service to SAR sections by operation name only). Fix it so each operation maps only to actions the SAR documents for that
   operation (prefer an explicit API-operation → action link in the SAR data if one exists; otherwise a service-scoped rule with
   an explicit `not listed` fallback — never guess). Then write a checker (`$A/tools/check_op_actions.py`) that verifies every
   mapped action over ALL services against the SAR source, and report how many mappings changed across all services (by service),
   with 10 before/after examples. Any remaining ambiguous mapping must print the `not listed` form.
2. **#1486 (lambda)**: SKILL.md says 18 resource types but the table has 17 — find the cause (count vs rendered rows), fix the
   generator so the number and the table always agree, and add that check to `check_skills.py`.
3. **#1488 (dynamodb)**: the `iam-actions/README.md` description is Japanese (「Amazon DynamoDB の IAM actions」) — reference bodies and
   README descriptions must be English. Fix `gen_iam.py` (and grep all generators for other Japanese output strings in references).
4. **License / attribution check** (noted as unimplemented in Phase 0): add to `check_skills.py` a check that every aws-* skill dir
   has the LICENSE file and the SKILL.md attribution block defined in `$A/trial-prep.md` / `LICENSE.draft.md`. Self-test (exit 1 on
   a copy with the file removed, exit 0 on a clean tree).
5. **85 iam-actions pages** whose own guide's IAM page could not be fetched (`trial-prep.md`): retry fetching (rate limit as
   measured, generic UA), record which now succeed and which still fail and why.
6. **Full regeneration**: run `gen_all.sh` into `$A/out/gen14`, then `check_skills.py`, `check_operations.py`, the new
   `check_op_actions.py`, `secret_gate.py` (diff/text via STDIN — it ignores file arguments; confirm with its self-test first),
   and markdownlint on the output (copy `$R/.markdownlint.jsonc`). All must be 0 findings, or list what remains and why.
7. **Trial trees**: regenerate the exact file sets of the open trial PRs #1486 (aws-lambda / lambda-web), #1487 (aws-s3 /
   s3-control first half), #1488 (aws-dynamodb / dynamodb-streams) from `gen14` with `make_trial_trees_234.py` (or its successor)
   into `$A/out/trial-gen14/<pr>/`, and print per PR the file list, lines and bytes (must stay ≤ 1,500 lines? — use the split rule
   recorded in phase0; ≤ 340 KB). Use `gh pr diff <n> --repo Fandhe-AI/agent-reference-skills --name-only` (read-only) to compare file
   lists with the open PRs.
8. **Unit list for the issue tree (proposal only)**: with `gen14`, propose the PR units for the approved scope (index skill
   `aws-services-index` + wave 1 skills per `aws-skills.md`): one line per PR = skill, part n/m, file list path (write each list to
   `$A/out/units/<skill>-<n>.txt`), lines, bytes, and which are hand-written guide pages vs machine-generated. Keep units of one
   skill ordered (later parts depend on earlier ones). Summarize totals.

Report (Japanese, short): root cause + fix for each finding, mapping changes count, check / gate outputs, iam refetch result,
trial tree sizes, unit-list totals, files created/changed, anything that needs a user decision.
