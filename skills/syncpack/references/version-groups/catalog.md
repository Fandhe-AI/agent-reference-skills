# catalog

Source: https://syncpack.dev/version-groups/catalog/

Enforce dependencies to be defined in pnpm, Bun or Yarn catalogs and consumed via the `catalog:` protocol. Establishes a single source of truth for dependency versions across the monorepo.

## Usage

```json
{
  "versionGroups": [
    {
      "policy": "catalog"
    }
  ]
}
```

## Options

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `policy` | `"catalog"` | Yes | Activates catalog enforcement |
| `dependencies` | `string[]` | No | Dependency names to match (exact or glob, e.g. `@aws-sdk/**`). Defaults to all except scoped overrides. |
| `dependencyTypes` | `string[]` | No | Locations in `package.json` to match. Supports negation. Defaults to all. |
| `specifierTypes` | `string[]` | No | Version specifier formats to match. Supports negation. Defaults to all. |
| `label` | `string` | No | Display name shown in output reports. |
| `packages` | `string[]` | No | Monorepo package names to match (exact or glob). Supports negation. |
| `severity` | `object` | No | Override alert levels for specific status codes. |

Permitted `severity` keys: `NotUsingCatalog`, `MissingFromCatalog`.

```json
{
  "versionGroups": [
    {
      "label": "All production deps must come from the catalog",
      "dependencyTypes": ["prod"],
      "policy": "catalog",
      "severity": {
        "NotUsingCatalog": "error",
        "MissingFromCatalog": "warn"
      }
    }
  ]
}
```

## Behavior

Catalog definitions live in `pnpm-workspace.yaml` at `/catalog` and `/catalogs/{name}` (pnpm), the root `package.json` at `/catalog`, `/catalogs/{name}`, `/workspaces/catalog` or `/workspaces/catalogs/{name}` (Bun), or the root `.yarnrc.yml` at `catalog` and `catalogs.{name}` (Yarn). Members of the group must either be a catalog definition or use `catalog:` / `catalog:{name}` to point at one.

When no catalog yet exists and the project uses pnpm or Bun, syncpack creates the implicit `default` catalog at fix time, as `catalog`. When `catalogs.default` already exists, entries are added to it instead; defining both is an error. In a Yarn project it adds entries to the top-level `catalog` in `.yarnrc.yml`, creating the file if needed, but only when the project is known to use Yarn 4.10.0 or later: the root `package.json` `packageManager` is `yarn@4.10.0` or later (not a prerelease), or `.yarnrc.yml` already has a `catalog` or `catalogs` key. For npm, Yarn classic, Yarn before 4.10, or unknown package managers there is no catalog system to write to and instances are flagged `CannotInferCatalogFile`.

Syncpack automatically:
- Flags dependencies using literal version specifiers instead of catalog references
- Replaces mismatched versions with appropriate `catalog:` pointers during `fix`
- Inserts missing dependencies into the catalog
- Creates the default catalog when none exists: the implicit `default` catalog, as `catalog`, for pnpm and Bun; the top-level `catalog` in `.yarnrc.yml` for Yarn (4.10.0 or later)

## Status Codes

| Category | Status codes |
|----------|--------------|
| Valid | `IsCatalog`, `IsCatalogDefinition`, `IsScopedOverride`, `IsOverrideRemoval`, `IsOverrideReference` |
| Fixable | `NotUsingCatalog`, `MissingFromCatalog` |
| Unfixable | `NotUsingCatalogAndCatalogUnknown`, `MissingFromCatalogAndNonSemverMismatch`, `CannotInferCatalogFile` |
| Suspect | `DependsOnMissingCatalogDefinition`, `RefuseToCatalogLocal` |

## Notes

- Added in v15.0.0 with full support for pnpm and Bun `catalog:` protocol; Yarn catalogs (Yarn 4.10+) added in 15.6.0
- Instances already using `catalog:` are not counted when choosing the version to add, and the version is chosen per package
- `pnpmOverrides` now reads from `pnpm-workspace.yaml` instead of `package.json` (v15 breaking change)
- A [scoped override](../reference/dependency-types.md#pnpm-override-keys) such as `qar@1>zoo` is only selected by a `dependencies` pattern that matches its key, such as `"qar@1>zoo"` or `"**>zoo"`; omitting `dependencies`, or naming only `zoo`, leaves it out (15.6.0)
- Source: https://syncpack.dev/version-groups/catalog/ (tag `15.6.0`, retrieved 2026-12-23)

## Related

- [pinned](./pinned.md)
- [snapped-to](./snapped-to.md)
- [source](../config/source.md)
