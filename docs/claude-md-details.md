# CLAUDE.md から移した詳細

`CLAUDE.md` から原文のまま移した内容。

## Adding a New Skill

Run `/create-skill <library> [base_url]` — it orchestrates the whole flow via delegation, so the main agent never crawls docs itself:

1. (optional) `skill-coverage-analyzer` confirms the skill is worth adding and scopes it
2. `create-plan` writes `_/local-plans/<library>-skill.md`
3. `reference-researcher` runs **in parallel per scope** → `references/`; `sample-curator` → `samples/`; `script-collector` → `scripts/`
4. `skill-author` writes `SKILL.md` (`description` refined by `description-optimizer` if needed)
5. `reference-linter` + `skill-structure-validator` validate; findings are handed back to the relevant agent
6. `update-docs` reflects the new skill into CLAUDE.md

`reference-researcher` takes four parameters: `library`, `base_url`, `scope`, `output_dir`, and never creates `SKILL.md` itself. To refresh an existing skill against the latest docs, run `/update-skill <library> [check|apply]` (driven by `reference-updater`).
