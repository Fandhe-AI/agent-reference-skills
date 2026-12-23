# dependencyGroups

Source: https://syncpack.dev/config/dependency-groups/

Group multiple dependencies to be treated as a single entity for version management. Useful for package families such as `@aws-sdk/**` that should always share the same version.

## Properties

| Name | Type | Required | Default | Description |
|------|------|----------|---------|-------------|
| `aliasName` | `string` | Yes | — | Unified name used when referencing this group in version/semver group assignments |
| `dependencies` | `string[]` | No | All dependencies except scoped overrides | Package name patterns to include (supports exact names and glob patterns) |
| `dependencyTypes` | `string[]` | No | All locations | Locations in package.json (e.g., `"dev"`, `"prod"`). Supports `!` negation |
| `specifierTypes` | `string[]` | No | All specifiers | Filter by version specifier format. Supports `!` negation |
| `label` | `string` | No | Auto-generated | Display name shown in syncpack output |
| `packages` | `string[]` | No | All packages | Package names (from the `name` field) to include. Supports glob patterns |

## Dependency Pattern Examples

| Pattern | Matches |
|---------|---------|
| `["**"]` | Every dependency except scoped overrides |
| `["@aws-sdk/**"]` | All scoped `@aws-sdk` packages |
| `["react", "react-dom"]` | Exact name matches only |

## Example

```json
{
  "dependencyGroups": [
    {
      "dependencies": ["@aws-sdk/**"],
      "aliasName": "aws-sdk-dependencies"
    }
  ]
}
```

## Notes

- A pattern is matched against the dependency name and, for an override or a Yarn resolution, the key as written
- A [scoped override](../reference/dependency-types.md#pnpm-override-keys) joins the group only when `dependencies` matches its key, such as `qar@1>zoo` or `**>zoo`. Later groups can then select it through `dependencies` by the `aliasName`, but not with no `dependencies`. A group whose `dependencies` names only `zoo` leaves its scoped overrides out
- For catalogs, an alias decides which catalog the dependencies use, but each package still gets its own version. If the alias covers `react` and `react-dom`, `fix` adds each to the catalog with its own version
- Cannot mix specific and negated patterns in the same `dependencies` or `packages` array
- `packages` values reference the `name` field in package.json, not file paths
- The group alias is used in `versionGroups` and `semverGroups` configuration to apply rules to the entire group
- Source: https://syncpack.dev/config/dependency-groups/ (tag `15.6.0`, retrieved 2026-12-23)
