# AWS Phase 0 — part A: docs side (items 0-1, 0-2, 0-3, 0-4, 0-7, 0-10, boundary skills)

Read `brief-phase0-common.md` in the same directory first. Write to `$A/phase0-A.md`.

1. **0-1 Index & twins**: download `https://docs.aws.amazon.com/llms.txt` and every guide-level `llms.txt` it lists (respecting
   the measured rate limit). Build `$A/guides.tsv`: guide URL, service/product, guide type (User Guide / Developer Guide / API
   Reference / CLI Reference / ...), number of pages listed, whether `full.md` exists (HEAD or small GET), and the total
   characters of the `llms.txt`. Check on a sample (≥ 20 pages across ≥ 10 guides, incl. an API Reference and the IAM User Guide)
   that `<page>.html` → `<page>.md` returns Markdown (status, content-type, first lines) and how it differs from the HTML
   (tables, code blocks, tabs, notes). Record 429 thresholds and the safe parallelism.
2. **0-2 Noise removal**: list the noise found in twins (navigation, breadcrumbs, "Did this page help", JSON-LD, footers, etc.)
   with examples, and write `$A/tools/clean_twin.py` (python3 -I, input path → cleaned output path, never edits in place) that
   removes it. Show before/after line counts for the sample.
3. **0-3 "Constraints (AI generated)"**: find pages with such sections (API Reference pages), show 2 examples, and propose how to
   treat them (do not transcribe / transcribe with an "AI generated" marker), with reasons.
4. **0-4 JS SDK v3 API reference**: check where per-command input/output types can be read verbatim: the
   `aws/aws-sdk-js-v3` repo (`clients/client-*/src/commands/*.ts` doc comments, models), the rendered API reference site, and
   the Developer Guide. Record the latest release tag and its commit SHA (`gh release view` / `git ls-remote --tags`), the number of
   clients, and the size of one large client (e.g. client-s3, client-ec2) in lines.
5. **0-7 AWS SDK for Rust**: sources (`awslabs/aws-sdk-rust` tags, docs.rs rendered pages — check that one crate page is
   fetchable, `smithy-rs`, the Developer Guide `llms.txt`), latest release tag/SHA, number of crates, and a proposal for how
   `aws-sdk-rust` should be split (common runtime/config/credentials vs per-service usage) and pinned.
   Also record the current versions of aws-cli v2, boto3/botocore, aws-sdk-js-v3, aws-cdk (tag + date) for SKILL.md pins.
6. **0-10 Three-tool install check procedure**: follow the precedent
   (scratch `npx -y skills add <local repo path> --skill <one existing skill> -a claude-code -a codex -a opencode -y` in an empty
   temp dir under `$S` with `DISABLE_TELEMETRY=1 DO_NOT_TRACK=1`; never `-g`; `HOME` / `CLAUDE_CONFIG_DIR` pointed inside `$S`;
   afterwards verify nothing was written outside `$S`), `codex debug prompt-input` and OpenCode `/api/skill` if those CLIs exist
   locally (if not, say so; do not install them globally). Record the exact commands and the built-in skill IDs of Codex /
   OpenCode if they can be listed.
7. **Boundary skills (re-grep)**: the plan's list was made at 152 skills; there are now 188 (`ls $R/skills`). Grep
   `$R/skills/*/` for AWS topics (Bedrock, Lambda, S3, EC2, EKS, IAM role/STS/OIDC with AWS, DynamoDB, CloudFront, SQS/SNS,
   RDS/Aurora, ECR/ECS, CloudFormation/CDK, "aws-sdk", boto3) and produce `$A/boundary.tsv`: skill, page path, topic, hit
   count. Summarize per skill (top files) and say which pages would need a distance line in Phase 4-3. Include gcp-* skills
   (e.g. gcp-hybrid-migration EC2/EKS migration, gcp-architecture multicloud, gcp-foundation/gcp-iam workload identity
   federation with AWS).

Report: the tables' row counts, the 429 threshold, the twin format verdict, the clean_twin.py result, the 0-3 proposal, SDK
sources and pins, the 0-10 procedure (worked / not available), the boundary summary, open questions.
