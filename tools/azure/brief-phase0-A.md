# Azure Phase 0 — part A: docs side (plan items 1, 2, 3, 4, 6, 7, 13)

Read `brief-phase0-common.md` in the same directory first. Write to `$Z/phase0-A.md`. Part B (REST specs, az CLI, SDKs, RBAC,
license, estimate, check scripts) runs in parallel in another agent; share data through `$Z/data/` (write your tables there with
the file names below so B can join them).

1. **Item 1 — fetch method**: measure `?accept=text/markdown` and `Accept: text/markdown` on learn.microsoft.com en-us pages
   (status, content-type, first lines; compare with HTML: tables, code blocks, tabs, notes, monikers) on ≥ 20 pages across ≥ 10
   services incl. one REST reference page, one `az` reference page, one conceptual page with tabs, one SDK reference page. Check
   `toc.json` for a service (e.g. `/en-us/azure/storage/toc.json`) and whether there is an `llms.txt`. Measure rate limits and the
   safe parallelism (common rules). Record the chosen fetch method.
2. **Item 2 — noise removal**: list noise patterns (moniker blocks, `#tab/` headings, `[!NOTE]` / `[!TIP]` / `[!IMPORTANT]`
   callouts, feedback blocks, breadcrumbs, "In this article", JSON-LD, etc.) with examples, and write `$Z/tools/clean_page.py`
   (python3 -I, input path → output path, never edits in place; keep Important / Warning callouts as plain text). Show before/after
   line counts on the sample.
3. **Item 3 — long pages**: determine how to fetch / split very long pages (REST `Storage Accounts - Create`, `az storage account`)
   — e.g. per-heading sections — and record the procedure with evidence.
4. **Item 4 — service inventory and assignment**: build the service list from the docs hub (`/en-us/azure/` product directory or
   its toc / JSON source) and each service's `toc.json` (node counts). Write `$Z/data/services.tsv` (service, docs path, toc nodes,
   status: GA / preview / retiring) and propose `$Z/data/assign.tsv` mapping each service to a planned skill from the plan's
   「スキル構成」 (or OUT with a reason). Coordinate with B by reading `$Z/data/rest_providers.tsv`, `$Z/data/az_groups.tsv`,
   `$Z/data/sdk_packages.tsv` if B has written them; if not yet, leave those columns for B and say so. Orphans 0 / duplicates 0 for
   services. Produce `$Z/data/old_names.tsv` (old name → current name, with the docs sentence that states the rename and URL).
   Decide the ambiguous owners the plan names (Defender for Cloud, Azure Policy, …) with reasons.
5. **Item 6 — retiring services**: for the plan's list (Media Services, Database for MariaDB, Data Lake Analytics, Azure Blueprints,
   Spring Apps, Playwright Testing, …) and any other retirement notice you see in the hub, quote the official retirement sentence +
   URL + date and propose include / exclude.
6. **Item 7 — naming collisions**: list all skill names in `microsoft/azure-skills` and `microsoft/skills` (via `gh api`, sandbox
   disabled) and the built-in skill IDs of Codex / OpenCode (see `$R/CLAUDE.md` and memory precedent in AWS phase0-A 0-10), and
   check the planned `azure-*` names for collisions mechanically. Also grep `$R/skills/*/SKILL.md` descriptions for keyword
   collisions the plan lists (Functions / Storage / Queue / Key Vault / AKS …) — the repo now has 191 skills.
7. **Item 13 — three-tool install check**: reuse the AWS phase0-A 0-10 procedure (sandbox-isolated `npx -y skills add <local repo
   path> --skill <one existing skill> -a claude-code -a codex -a opencode -y` in an empty temp dir under `$S`, `HOME` /
   `CLAUDE_CONFIG_DIR` inside `$S`, never `-g`; verify nothing was written outside `$S`). If the result is identical to AWS's,
   say so and quote both.

Report (Japanese, short): fetch method + safe parallelism, noise tool, long-page procedure, service count + assignment summary
(orphans / duplicates), retiring decisions, naming check result, install-check result, open questions, files created.
