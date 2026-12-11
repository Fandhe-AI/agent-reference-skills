# Azure Phase 0 — part B: specs / CLI / SDK / RBAC / license / estimate / checks (plan items 10, 5, 8, 9, 11, 12)

Read `brief-phase0-common.md` in the same directory first. Write to `$Z/phase0-B.md`. Part A (docs fetch, service inventory,
assignment, naming) runs in parallel; it writes `$Z/data/services.tsv` and `$Z/data/assign.tsv`. Write your tables with the
file names below so A can join them.

1. **Item 10 — license (do this first)**: find and quote the terms under which learn.microsoft.com docs content and code samples
   may be redistributed (e.g. the `MicrosoftDocs/azure-docs` / `azure-docs-cli` / `azure-rest-api-specs` repo LICENSE files —
   CC-BY-4.0 / MIT? — and the Microsoft Learn terms of use page). Record each source's license with URL, retrieval date and the
   quoted sentence, and copies in `$Z/lic/`. Compare with the AWS decision (`$R/_/local-plans/aws-skills-phase0.md` 0-6) and
   propose what each azure-* skill must carry (LICENSE file / attribution in SKILL.md). If redistribution is not allowed, stop
   and report.
2. **REST specs**: shallow-clone `Azure/azure-rest-api-specs` (pin: record the commit SHA of `main` you used, and whether release
   tags exist). Enumerate resource providers under `specification/`, and per provider the latest stable api-version and the
   operationIds (stable latest + preview-only operations, per the plan's rule; propose the exact rule for dropping old versions by
   operationId). Write `$Z/data/rest_providers.tsv` (provider, spec path, latest stable api-version, #operations, #preview-only
   operations, #definitions) and a script `$Z/tools/rest_inventory.py`.
3. **Item 9 — az CLI / tools**: get the latest azure-cli release tag + SHA, and enumerate all `az` command groups and commands
   (from `Azure/azure-cli` sources / `az` help in a venv under `$S` — see common rules — or the `azure-docs-cli` reference toc).
   Include extensions only if the plan says so; report the count both ways. Write `$Z/data/az_groups.tsv` (group, #commands,
   #preview/experimental, core vs extension). Record versions + tag/SHA + date for az CLI, Bicep, azd, Terraform azurerm provider.
4. **Item 8 — SDKs**: for Azure SDK for JS, Python and Rust (`Azure/azure-sdk-for-js`, `-python`, `-rust`), record the latest
   release tags/SHAs (or per-package tags), the number of management vs data-plane packages, Rust maturity (preview / GA per
   crate, docs.rs fetchable?), and propose how `azure-sdk-*` skills are split and pinned. Write `$Z/data/sdk_packages.tsv`.
5. **RBAC**: find a public, login-free source for built-in roles and provider operations (e.g. the docs page "Azure built-in
   roles" and "Azure resource provider operations" and their sources in `MicrosoftDocs/azure-docs`), count roles and operations,
   and write `$Z/data/rbac_roles.tsv` / `$Z/data/rbac_ops_by_provider.tsv`. State that `az role definition list` needs login and is
   not used.
6. **Item 5 — estimate**: using A's `assign.tsv` (if present; otherwise a provisional mapping by provider name, stated as
   provisional) estimate per planned skill: hand-written guide pages / lines, machine-generated REST / CLI / RBAC pages / lines,
   number of PRs at ≤ 1,500 lines and ≤ 340 KB per PR (GCP / AWS rule; measure a sample of generated pages to get lines per
   operation), total lines, total PRs, and a duration estimate assuming 2–5 AI review rounds per PR. Propose degraded options if
   the total is far beyond AWS's 358–480 PRs. Write `$Z/estimate.txt` and script `$Z/tools/estimate.py`.
7. **Items 11–12 — check scripts**: write `$Z/tools/check_skills.py` (frontmatter 3 keys, description length / lead / banned lead
   words / old names, `source:` + fenced code, Notes `- Source:` lines, moniker / `#tab/` leftovers, links outside the skill root,
   ja-jp URLs) and `$Z/tools/check_coverage.py` (REST operationIds / az commands / RBAC roles vs a skill's pages, assignment orphans
   / duplicates), modelled on the AWS / GCP ones. Self-test each with injected failures (exit 1) and a clean sample (exit 0).

Report (Japanese, short): license result + proposal, spec pin + counts, az / tool versions + counts, SDK pins + split proposal,
RBAC source + counts, estimate (total lines / PRs / duration) + degraded options, check-script self-test output, open questions,
files created.
