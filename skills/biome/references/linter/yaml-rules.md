# YAML rules

## Signature / Usage

Enable a rule under `linter.rules.<group>.<rule>` in `biome.json`. From "How to configure" on the official rule pages:

```json title="biome.json"
{
	"linter": {
		"rules": {
			"nursery": {
				"noYamlBooleanKeys": "error"
			}
		}
	}
}
```

## Options / Props

### nursery

| Rule | Recommended | Description |
|------|-------------|-------------|
| noDuplicateMapKeys | — | Disallow two keys with the same name inside YAML maps. |
| noYamlBooleanKeys | — | Disallow boolean values as keys in YAML. |
| noYamlEmptyMapKeys | — | Disallow empty keys in YAML maps. |
| noYamlEmptyMapValues | — | Disallow keys without a value in YAML maps. |
| noYamlEmptySequenceEntries | — | Disallow empty items in YAML lists. |
| useGithubActionsWorkflowJobName | — | Require a `name` for the jobs of GitHub Actions workflows. |
| useGithubActionsWorkflowName | — | Require a `name` for GitHub Actions workflows. |
| useGithubActionsWorkflowStepName | — | Require a `name` for the steps of GitHub Actions workflows. |

### suspicious

| Rule | Recommended | Description |
|------|-------------|-------------|
| noEmptySource | — | Disallow empty sources. |

## Notes

- Source: https://biomejs.dev/linter/rules/ (biomejs/website commit b83164e00b, retrieved 2026-12-23)
- Targets Biome 2.6.12. The YAML section lists 9 rules: nursery 8 and suspicious 1 (9 per-rule pages `rules/*/yaml.mdx`). None is recommended.
- YAML rules were added in 2.6. The old site (2.5.15) had no YAML rule list under `linter/`; the 2.6.10 list was the first to have a YAML section (`noDuplicateMapKeys` is "available since" `v2.6.0`).
- The configuration schema has `yaml.linter.enabled`. With Biome 2.6.12, a minimal `biome.json` containing only `linter.rules.nursery.noDuplicateMapKeys` made `biome lint a.yaml` (two identical keys) report it (measured; the default value itself is not confirmed in the official docs).
- The three `useGithubActionsWorkflow*` rules were added in 2.6.12 ([#13255](https://github.com/biomejs/biome/pull/13255), [#13277](https://github.com/biomejs/biome/pull/13277), [#13278](https://github.com/biomejs/biome/pull/13278)) and belong to the `github` domain ([domains.md](./domains.md)). No domain rule is recommended, so enable each rule explicitly.
- Mapping to other tools (`eslint-plugin-yml`): [yaml-sources.md](./yaml-sources.md)

## Related

- [yaml-sources.md](./yaml-sources.md)
- [javascript-rules.md](./javascript-rules.md)
