# Highest Semver

Source: https://syncpack.dev/version-groups/highest-semver/

Ensures all instances of a dependency across the monorepo align to the highest semantic version found. When version discrepancies exist, syncpack standardizes them upward to the maximum installed version.

## Usage

This is the **default** policy when no other policy property is specified in a version group. No special property is required, but you can also set `preferVersion: "highestSemver"` explicitly.

```json
{
  "versionGroups": [
    {
      "dependencies": ["react", "react-dom"],
      "preferVersion": "highestSemver"
    }
  ]
}
```

## Options

| Property | Required | Description |
|----------|----------|-------------|
| `preferVersion` | No | Set to `"highestSemver"` to explicitly activate. This is the default behavior. |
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
      "dependencies": ["legacy-pkg"],
      "severity": {
        "DiffersToHighestOrLowestSemver": "warn"
      }
    }
  ]
}
```

`DiffersToNpmRegistry` is not configurable via `severity`. Registry-update behaviour is controlled by `updateGroups`.

### `dependencyTypes` negation example

```json
["!dev", "!prod"]
```

Excludes `devDependencies` and `dependencies`, matching only the remaining locations.

### `specifierTypes` negation example

```json
["!latest", "!file"]
```

Excludes wildcard and file-path specifiers.

## Status Codes

| Code | Category | Description |
|------|----------|-------------|
| `IsHighestOrLowestSemver` | Valid | This instance already has the highest version |
| `SatisfiesHighestOrLowestSemver` | Valid | This range satisfies the highest version |
| `DiffersToHighestOrLowestSemver` | Fixable | Version differs from the highest; can be auto-corrected |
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

- A [scoped override](../reference/dependency-types.md#pnpm-override-keys) such as `qar@1>zoo` is only selected by a `dependencies` pattern that matches its key, such as `"qar@1>zoo"` or `"**>zoo"`; omitting `dependencies`, or naming only `zoo`, leaves it out (15.6.0). A scoped override no group selects this way goes to the default group, where syncpack reports it as `IsScopedOverride` and leaves it unchanged
- Source: https://syncpack.dev/version-groups/highest-semver/ (tag `15.6.0`, retrieved 2026-12-23)

### The `catalog:` protocol

When no locally developed package decides first and any instance uses `catalog:`, the `catalog:` protocol wins over semver. Each `catalog:` instance's catalog is resolved first: pnpm and Bun treat `catalog:` and `catalog:default` as the same catalog, Yarn treats them as different ones.

- Every `catalog:` instance references one catalog which defines the dependency: the other instances are `DiffersToCatalog` and `fix` rewrites them to use it
- That catalog does not define the dependency: the `catalog:` instances are `DependsOnMissingCatalogDefinition` and the others are `MissingFromCatalog`, which `fix` resolves by adding the highest version to the catalog
- The `catalog:` instances reference different catalogs: the others are `DiffersToCatalogAndCatalogsDisagree`
