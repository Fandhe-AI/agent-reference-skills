# Brief: prepare the AWS trial PRs (2026-12-01)

Read first: `$A/brief-phase0-common.md` (paths, hard rules — they all apply), `$R/_/local-plans/aws-skills.md` (the
「改訂（2026-12-01、0-11）」 row), `$R/_/local-plans/aws-skills-phase0.md` (esp. 「0-11 ゲートのユーザー決定」), `$A/phase0-B.md`.
`A=$R/_/tools/aws`, `R=<REPO_ROOT>`,
`S=<SCRATCH>/aws`.
Generator and data: `$A/tools/gen_ops.py`, `gen_iam.py`, `service_map.py`, models clone `$S/api-models-aws/`, SAR data `$A/data/`.
Do not push, do not open PRs, no git in `$R`. Write results to `$A/trial-prep.md` (Japanese, command evidence). Back up any
generator file before editing it to `$A/tools/bak/<name>.<YYYYMMDD-HHMM>`.

User decision being implemented: on aws-* machine-generated pages ONLY, an operation without an official example may carry a
fence that contains just the request line built from the model's protocol and `http` trait (method, URI, `X-Amz-Target`, and
for query protocols the `Action`/`Version` parameters), with NO values or bodies, preceded by
`Generated example (not in the official docs): ...`. Everything else on every page must be verbatim from a source or absent.

## Tasks
1. **Audit what the generator emits, per protocol and per page type.** Open one generated page each for restJson1 (lambda),
   awsJson1_0/1_1 (sqs, dynamodb), awsQuery (sts, iam), ec2Query (ec2), restXml (s3), rpcv2Cbor (one of the 5); plus one
   iam-actions page and one shapes page. For each, show every fence and the line before it. Classify each fence:
   (A) verbatim official example (from which model trait / source? quote the trait), (B) request line within the decision,
   (C) anything else (values, bodies, JSON policies, invented parameters). Count fences by class over ALL generated pages
   (script it). Class C must become 0: change the generator so C is removed or reduced to B, or, if a page type would then have
   no fence (iam-actions, shapes), propose the smallest option for that page type (e.g. a verbatim policy-example snippet from
   the IAM User Guide twin with `Snippet taken from <URL>`, or merging into the operations page) — list the options; do not
   pick one that needs a new rule exception.
2. **Derived fields without a source.** For the 912 operations without an IAM action mapping and the 290 CLI commands not in the
   CLI reference: show what the generated page prints (5 examples each). If it prints a name built by rule, change it to an
   explicit 「not listed」form (English, e.g. `IAM actions: not listed in the Service Authorization Reference`) and say so.
   Same for boto3 / CLI names derived by case conversion: are they verified against a list for all operations? Report counts.
3. **Licensing of each source.** Check `aws/api-models-aws` for NOTICE / per-file headers (Apache-2.0). Find the license of the
   SAR JSON (`servicereference.us-east-1.amazonaws.com`) — look for terms on the AWS page documenting it (search the IAM User
   Guide twin / llms.txt for the "service reference information" page) and quote it; if nothing states a separate license,
   say so. Draft the per-skill `LICENSE` text (or `LICENSE.md` / `NOTICE.md` — propose the name) that covers: CC-BY-SA-4.0 for
   content from docs.aws.amazon.com (with attribution and a statement of changes), MIT-0 for code from the docs, Apache-2.0 for
   content generated from api-models-aws (with NOTICE if any), and the SAR status. Save the draft as `$A/LICENSE.draft.md`.
   Check locally that an extra top-level file in a skill passes this repo's structure check (find the CI workflow in
   `$R/.github/workflows/` and run the same command locally on a temp copy under `$S`) and `npx skills add <temp repo path>
   --list` (sandbox-isolated as in phase0-A.md 0-10).
4. **Secret gate for AWS.** Copy `$R/_/tools/gcp/durable/bin-2026-12-01/secret_gate.py` to `$A/tools/secret_gate.py` and extend
   it: key names incl. `aws_access_key_id`, `aws_secret_access_key`, `aws_session_token`; value patterns `AKIA`/`ASIA` +16
   uppercase alnum and 40-char secret-like strings; allow ONLY the documented example values verbatim (find them in the docs
   twins, e.g. `AKIAIOSFODNN7EXAMPLE`, `wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY` — verify in a twin, quote the URL). Self-test 3
   cases (detect → exit 1, allowed example → exit 0, broken input/error → exit 2) and run it over all generated pages.
5. **Layout.** Make the generator write per skill (`<skill>/references/api/<service>/...`, `references/iam-actions/...`) using
   `service_map.py`. Fix: H2 order fixed to Signature / Usage → Options / Props → Notes → Related; `source:` frontmatter; Notes
   `- Source:` with the api-models-aws SHA `5f67801665323ce243c208079783ed895324e99a` and SAR retrieval date; README index
   (`| Name | Description | Path |`). Decide and implement how multi-paragraph / list documentation is rendered in a table cell
   (currently `Note: - … - …` on one line): propose a rendering that keeps lists readable (e.g. `<br>`-separated items or moving
   long docs below the table), show before/after for sqs AddPermission. Propose a page size limit (lines / KB) so one page never
   exceeds one PR. Run markdownlint on the output and `$A/tools/check_skills.py` / `check_operations.py`.
6. **Index skill generator (proposal).** Propose generating `aws-services-index` pages from `services.tsv`, `assign.tsv`,
   `guides.tsv` and SAR prefixes (one page per service: overview sentence verbatim from the model's service documentation trait
   or the guide's llms.txt summary, CLI namespace, IAM prefix, owner skill / 未収録（予定）/ 対象外, guide URLs). Prototype
   `$A/tools/gen_index.py` for 5 services into `$S/index-sample/` and show one page.
7. **Trial PR plan.** Propose the first 3–4 trial PRs (each one service of a wave-1 skill; together covering awsQuery, restJson1,
   restXml, awsJson) with the file list and size (lines / KB) of each, and what each trial verifies (CI structure check with LICENSE,
   codex on generated fences, secret gate, markdownlint).

Report (Japanese, short): fence class counts before/after, derived-field fixes, license findings + draft path, secret gate
self-test output, layout changes, index proposal, trial PR plan, files created/changed, anything that needs a user decision.
