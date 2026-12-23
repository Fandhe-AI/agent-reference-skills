# GraphQL ルールのソース

## Signature / Usage

Mapping between Biome rules and rules of other tools. Rules are enabled with `linter.rules` in `biome.json`. The following is from "How to configure" on the official rule page:

```json title="biome.json"
{
	"linter": {
		"rules": {
			"correctness": {
				"noDuplicateFieldDefinitionNames": "error"
			}
		}
	}
}
```

## Options / Props

### Biome's own rules

- noEmptySource
- noExcessiveLinesPerFile

### ESLint mappings

| ESLint rule | Biome rule |
|---|---|
| unicode-bom | useConsistentUnicodeBom |

### GraphQL-ESLint mappings

| GraphQL-ESLint ルール | Biome ルール |
|---|---|
| description-style | useConsistentGraphqlDescriptions |
| input-name | useInputName |
| lone-anonymous-operation | useLoneAnonymousOperation |
| lone-executable-definition | useLoneExecutableDefinition |
| no-anonymous-operations | useGraphqlNamedOperations |
| no-duplicate-fields | noDuplicateFields |
| no-root-type | noRootType |
| require-deprecation-date | useDeprecatedDate |
| require-deprecation-reason | useDeprecatedReason |
| unique-argument-names | noDuplicateArgumentNames |
| unique-enum-value-names | noDuplicateEnumValueNames |
| unique-field-definition-names | noDuplicateFieldDefinitionNames |
| unique-input-field-names | noDuplicateInputFieldNames |
| unique-operation-name | noDuplicateGraphqlOperationName (inspired) |
| unique-variable-names | noDuplicateVariableNames |

### graphql-schema-linter mappings

| graphql-schema-linter ルール | Biome ルール |
|---|---|
| enum-values-all-caps | useGraphqlNamingConvention (inspired) |

## Notes

- Source: https://biomejs.dev/linter/rules/#rule-sources (biomejs/website commit b83164e00b, retrieved 2026-12-23). The old URL (`/linter/graphql/sources/`) redirects to `/linter/rules/#graphql` on the new site. The 2.6 official page is a single table shared by all languages; this page extracts only the GraphQL-related entries from the "Sources" line of each rule page (`rules/<kebab>/graphql.mdx`)
- Targets Biome 2.6.12. 17 mapping rows (ESLint 1, GraphQL-ESLint 15, graphql-schema-linter 1), 2 own rules
- Some Biome rules have fewer options than the original rules. `(inspired)` means inspired by the original rule, with behavior that does not match exactly ("Inspired from" on the rule page). No mark means "Same as"
- Differences from the old page as of 2.5.15 (additions): ESLint `unicode-bom` → `useConsistentUnicodeBom`

## Related

- [graphql-rules.md](./graphql-rules.md)
- [javascript-sources.md](./javascript-sources.md)
