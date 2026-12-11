# AWS Phase 0 — part B: models, IAM, machine generation, assignment, checks, estimate (items 0-5, 0-8, 0-9 + revisions)

Read `brief-phase0-common.md` in the same directory first. Write to `$A/phase0-B.md`.

1. **API models (0-5)**: clone `aws/api-models-aws` (depth 1) into `$S`, record the commit SHA and date. Count services and
   operations per service (Smithy JSON AST: shapes of type `service` / `operation`; read the actual layout first). Record the
   service ID, sdkId, `arnNamespace`, `endpointPrefix`, CLI namespace (`cliName`/endpoint prefix convention — verify on a few
   against the CLI reference), and doc title. Save `$A/services.tsv` (one row per service: id, sdkId, title, ops, shapes,
   cli namespace, iam prefix if derivable).
2. **Machine generation feasibility (most important)**: GCP showed machine-generated pages need 0–1 review rounds while
   hand-written ones need 2–8+. Decide whether operation tables (Request members with type / required / docs, Response members,
   Errors, nested structures as separate tables, pagination, the related CLI command name) can be generated from the Smithy AST
   alone. Prototype `$A/tools/gen_ops.py` (python3 -I) for 2 services (one small, e.g. `sqs`; one large, e.g. `s3` or `dynamodb`)
   into `$S/gen-sample/`, and show 1 generated page excerpt. Measure lines per service and estimate total lines for all in-scope
   services. Note doc-string quirks (HTML in `documentation` traits, `@required`, deprecated, examples traits).
3. **IAM actions (Service Authorization Reference)**: find a machine-readable source (e.g. the programmatic service reference
   JSON published by AWS, if any — verify; otherwise the SAR HTML/`.md` twin). Record URL, format, number of services, and
   whether actions / resource types / condition keys are all present. Prototype the `iam-actions` page for the same 2 services.
4. **Assignment (0-5)**: using the plan's skill list (index + wave 1/2/3, out-of-scope list), assign every service in
   `services.tsv` to exactly one skill or OUT (with a reason). Put the mapping in `$A/tools/service_map.py` (data only, like
   `$R/_/tools/gcp/product_map.py`). Report orphans 0 / duplicates 0 with the check output. Flag the debatable ones
   (Aurora / Aurora DSQL, Step Functions, Organizations, SageMaker, CloudFront Functions, Lambda@Edge, ECR, Secrets Manager,
   EventBridge Scheduler/Pipes, Bedrock AgentCore, etc.) with your proposal.
5. **Checks (0-8, 0-9)**: write `$A/tools/check_operations.py` (operations in the model vs operations present in skill pages;
   assignment orphans/duplicates; index coverage) and `$A/tools/check_skills.py` (description length/prefix/forbidden lead
   words, frontmatter keys, `source:`, ≥1 fence, links leaving the skill root), modelled on `$R/_/tools/gcp/check_gcp_skills.py`
   / `check_gcp_coverage.py`. Run them against the prototypes. For the non-model areas (hand-written CLI commands such as
   `aws s3` / `aws configure`, CloudFormation resource types, CDK constructs, SDK common features) find the enumeration source
   and show it can be fetched (counts).
6. **Estimate with GCP actuals**: measure from GitHub (`gh pr list --repo Fandhe-AI/agent-reference-skills --state merged
   --search "gcp- in:title" --limit 1000 --json number,title,additions,deletions,createdAt,mergedAt`, and review threads per PR
   for a sample of ~30 PRs split hand/machine) the actual lines per PR, PRs per skill, rounds per PR (hand vs machine), and
   elapsed days per skill. Then estimate AWS: total lines, PRs (≤ ~4.5k lines and ≤ ~340KB each), rounds, and duration, for
   (a) the plan as written and (b) a machine-generated variant, and (c) a reduced variant if (a)/(b) look too large. Show the
   arithmetic.

Report: SHA, service/operation counts, feasibility verdict with the sample excerpt, SAR source, assignment check output, check
script runs, the estimate table, open questions.
