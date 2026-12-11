# Brief: Azure machine-generated pages — generators, full generation, unit plan (2026-12-02)

Read first: `brief-phase0-common.md` (paths, hard rules — all apply), `decisions.md` (ALL user decisions — binding),
`phase0-summary.md`, `phase0-A.md`, `phase0-B.md`, and `$R/_/local-plans/azure-skills.md`. Precedents to copy, not reinvent:
AWS `$R/_/tools/aws/tools/` (`gen_ops.py`, `gen_iam.py`, `gen_index.py`, `md_ops.py`, `check_skills.py`, `check_op_actions.py`,
`plan_units.py`, `simulate_units.py`, `make_license_draft.py`, `secret_gate.py`) and their latest outputs under `$R/_/tools/aws/out/`
(look at one generated `operations-*.md`, `shapes-*.md`, `iam-actions/*.md`, `README.md`, `SKILL.md`, `LICENSE.md`), plus the merged
`$R/skills/aws-iam/` and GCP machine pages (`$R/skills/gcp-*/references/{rest,rest-schemas,iam,gcloud}/`). Codex reviews every PR
with these rules: `$R/AGENTS.md`, `$R/.claude/rules/reference-template.md`, `$R/.claude/rules/skill-update-pitfalls.md` — read them.

Another agent builds the hand-written guide pipeline in parallel (`brief-guides.md`); do not touch its files
(`tools/guide_*`, `data/guides/`, `out/guides*`). You own `tools/gen_*`, `tools/plan_units.py`, `out/gen*`, `out/units*`, `layout.md`.

## Tasks
1. **Layout (`$Z/layout.md`, write first)**: per skill `skills/azure-<x>/` with `SKILL.md`, `LICENSE.md`,
   `references/rest/<provider-or-unit>/{README.md,operations-N.md,types-N.md}`, `references/cli/<group>/…`,
   `references/rbac/<provider>.md` (+ READMEs), `azure-services-index/…`. H2 order Signature / Usage → Options / Props → Notes →
   Related; `source:` frontmatter; Notes `- Source:` with spec commit SHA / az version / retrieval date; README `| Name | Description |
   Path |`; English bodies. Decide page size caps so no page exceeds one PR (4,350 lines / 328,000 bytes). Fence rule: Azure machine
   pages have NO rule exception yet — every page needs ≥ 1 fenced code block from a source (REST: the request line `METHOD path?api-version=…`
   is NOT an official example; propose options (e.g. the operation's `x-ms-examples` request only — note the user chose "no REST examples",
   so ask before including; az: the official `examples` from the command help/`_help.py` verbatim; RBAC: the role definition JSON as
   published on the built-in roles page) and list which page types would lack a fence. Do not invent; report options for the user.
2. **REST generator** (`tools/gen_rest.py`): from `Azure/azure-rest-api-specs` at the pinned SHA, per the version rule in phase0-B
   (readme tag based; stable latest + preview-only operations), emit operation tables (path, method, api-version, parameters with
   required/type/constraints, responses, long-running, pageable, x-ms-* flags) and type tables. Verbatim descriptions from the spec;
   escape `<placeholders>` and `|`; keep `<...>` text (AWS lost placeholders in HTML conversion — add a check that every `<...>` token in a
   spec description survives). No `x-ms-examples` JSON (user decision b).
3. **az generator** (`tools/gen_az.py`): all core + extension commands (decision b) for az 2.94.0 and the extension versions you pin
   (record them): synopsis, every parameter (name/aliases, required, default, allowed values, help), examples verbatim from help, preview /
   experimental / deprecated flags with the deprecation message. Split huge groups (network 1,447 commands) into sub-pages by subgroup.
4. **RBAC generator** (`tools/gen_rbac.py`): per decision, each skill gets the built-in roles of its services (role name, id,
   description, actions / notActions / dataActions / notDataActions) and provider operations; source = public azure-docs pages (tier 1).
5. **Index skill** (`tools/gen_index.py`): `azure-services-index` — one row/page per service: name, status (GA / preview / retiring with
   date + official sentence + migration target / retired → out of scope), owner skill, REST providers, az groups, SDK packages, RBAC
   provider, old names (`old_names.tsv`), docs URL. Retiring services (13) appear here only.
6. **LICENSE.md per skill** (`tools/make_license.py`): CC BY 4.0 (docs, with attribution + statement of changes) + MIT (code, specs,
   az, SDK) + MPL-2.0 for azurerm pages where applicable; SKILL.md attribution block. Extend `check_skills.py` accordingly.
7. **Generate everything** into `$Z/out/gen1/` (never reuse a non-empty dir). Run `check_skills.py`, `check_coverage.py` (orphans /
   duplicates 0, every operationId / az command / role covered), markdownlint (copy `$R/.markdownlint.jsonc`), a secret gate (copy
   `$R/_/tools/aws/tools/secret_gate.py`, extend for Azure key / SAS / connection-string patterns, allow only documented example values;
   self-test 3 cases; input via STDIN), and a link check. All 0, or list what remains and why.
8. **Unit plan** (`tools/plan_units.py`, `out/units-v1/`): one line per PR = skill, part n/m, file list path, lines, bytes, kind
   (machine-generated). Units of one skill are ordered; leave room for hand-written guide units (the other agent produces those lists;
   you only plan machine units). Totals vs the estimate.

Report (Japanese, short): layout, fence-gap options needing a user decision, generator coverage + check outputs, unit totals, pins,
files created, open questions.
