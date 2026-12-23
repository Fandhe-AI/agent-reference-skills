# Lowest Semver

Source: https://syncpack.dev/version-groups/lowest-semver/

Ensures all instances of a dependency across the monorepo align to the **lowest** semantic version found. When version discrepancies exist, syncpack updates them down to the minimum installed version.

## Usage

Set `preferVersion: "lowestSemver"` in a version group entry.

```json
{
  "versionGroups": [
    {
      "dependencies": ["swing", "low"],
      "preferVersion": "lowestSemver"
    }
  ]
}
```

## Options

| Property | Required | Description |
|----------|----------|-------------|
| `preferVersion` | Yes | Must be `"lowestSemver"` to activate this group type. |
| `dependencies` | No | Array of dependency names (exact or glob patterns). Omitting matches every dependency except scoped overrides. |
| `dependencyTypes` | No | Restricts to specific `package.json` locations. Supports negation. Omitting matches all locations. |
| `specifierTypes` | No | Filters by version specifier format. Supports negation. Omitting matches all. |
| `label` | No | Display name in syncpack output. Defaults to `"Version Group N"`. |
| `packages` | No | Array matching `package.json` `name` properties (exact or glob). Supports negation but not mixing specific and negated patterns. |
| `severity` | No | Overrides the default severity of status codes this group can produce. Permitted keys: `SemverRangeMismatch`, `DiffersToLocal`, `DiffersToCatalog`, `MissingFromCatalog`, `DiffersToHighestOrLowestSemver`. |

### `severity` example

```json
{
  "versionGroups": [
    {
      "dependencies": ["swing", "low"],
      "preferVersion": "lowestSemver",
      "severity": {
        "DiffersToHighestOrLowestSemver": "warn"
      }
    }
  ]
}
```

`DiffersToNpmRegistry` is not configurable via `severity`. Registry-update behaviour is controlled by `updateGroups`.

### `dependencyTypes` values

`prod`, `dev`, `peer`, `overrides`, `pnpmOverrides`, `resolutions`, `local`, plus catalog names and custom types (see the dependency-types reference page). `pnpmOverrides` reads `overrides` from `pnpm-workspace.yaml`.

Negation example: `["!dev", "!prod"]`

### `dependencies` glob examples

- `["react", "react-dom"]` — specific packages
- `["@aws-sdk/**"]` — scoped packages
- `["**"]` — all packages

## Status Codes

| Code | Category | Description |
|------|----------|-------------|
| `IsHighestOrLowestSemver` | Valid | This instance already has the lowest version |
| `SatisfiesHighestOrLowestSemver` | Valid | This range satisfies the lowest version |
| `DiffersToHighestOrLowestSemver` | Fixable | Version differs from the lowest; can be auto-corrected |
| `MatchConflictsWithHighestOrLowestSemver` | Conflict | Incompatible match — requires manual intervention |
| `MismatchConflictsWithHighestOrLowestSemver` | Conflict | Incompatible mismatch — requires manual intervention |

The 15.6.0 page additionally lists the codes any version group can produce for local, catalog and non-semver instances:

| Code | Category |
|------|----------|
| `IsIdenticalToLocal`, `SatisfiesLocal`, `IsLocalAndValid`, `IsNonSemverButIdentical`, `IsCatalog`, `IsCatalogDefinition`, `IsIgnored`, `IsScopedOverride`, `IsOverrideRemoval`, `IsOverrideReference` | Valid |
| `DiffersToLocal`, `DiffersToCatalog`, `MissingFromCatalog`, `DiffersToNpmRegistry`, `SemverRangeMismatch` | Fixable |
| `DependsOnInvalidLocalPackage`, `NonSemverMismatch`, `DiffersToCatalogAndCatalogsDisagree`, `MissingFromCatalogAndNonSemverMismatch`, `CannotInferCatalogFile` | Unfixable |
| `InvalidLocalVersion`, `DependsOnMissingCatalogDefinition` | Suspect |
| `MatchConflictsWithLocal`, `MismatchConflictsWithLocal` | Conflict |

## Notes

- A [scoped override](../reference/dependency-types.md#pnpm-override-keys) such as `qar@1>zoo` is only selected by a `dependencies` pattern that matches its key, such as `"qar@1>zoo"` or `"**>zoo"`; omitting `dependencies`, or naming only `zoo`, leaves it out (15.6.0)
- Source: https://syncpack.dev/version-groups/lowest-semver/ (tag `15.6.0`, retrieved 2026-12-23)

### The `catalog:` protocol

When no locally developed package decides first and any instance uses `catalog:`, the `catalog:` protocol wins over semver. Each `catalog:` instance's catalog is resolved first: pnpm and Bun treat `catalog:` and `catalog:default` as the same catalog, Yarn treats them as different ones.

- Every `catalog:` instance references one catalog which defines the dependency: the other instances are `DiffersToCatalog` and `fix` rewrites them to use it
- That catalog does not define the dependency: the `catalog:` instances are `DependsOnMissingCatalogDefinition` and the others are `MissingFromCatalog`, which `fix` resolves by adding the lowest version to the catalog
- The `catalog:` instances reference different catalogs: the others are `DiffersToCatalogAndCatalogsDisagree`
