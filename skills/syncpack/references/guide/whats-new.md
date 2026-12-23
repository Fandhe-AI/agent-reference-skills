# What's New

Source: https://syncpack.dev/guide/whats-new/

Summary of notable features added in recent Syncpack releases. Applies to syncpack 15.6.0 (the official page is a high-level summary of API and documentation changes since v15.0.0; the 15.3.4 to 15.6.0 entries below also draw on CHANGELOG.md at tag `15.6.0`).

## v15.6.0

**Release age settings are inherited** by `update` from `.npmrc`, `pnpm-workspace.yaml`, `.yarnrc.yml` or `bunfig.toml` when the rcfile does not set `minimumReleaseAge`; the new `minimumReleaseAgeExclude` exempts packages from it. Before, only `pnpm-workspace.yaml` was read, and not the exclude list. An invalid value fails `update` with `Invalid <key> in <source>`. See [minimumReleaseAge](../config/minimum-release-age.md) and [minimumReleaseAgeExclude](../config/minimum-release-age-exclude.md).

**Override keys are read as the dependency they override**: `qar@1>zoo`, `zoo@<2`, `zoo:prod` and `qar/zoo` are all instances of `zoo`. An override which applies only to some dependents is a scoped override (`IsScopedOverride`): valid, left out of version mismatch checks, and selected only by a `dependencies` pattern that matches its key. See [dependency types](../reference/dependency-types.md#pnpm-override-keys).

**Behaviour changes from 15.5.0**:

- An override key is no longer its own dependency. The pnpm override `qar@1>zoo`, the npm override `zoo@^1` and the Yarn resolution `qar/zoo` were dependencies with those names; they are now scoped overrides of `zoo`. Nested npm overrides were ignored; they are now read.
- The Yarn 1 resolution `**/zoo`, and the npm overrides `zoo@` and `zoo@*`, now join the version group of `zoo`, so a mismatch with `zoo` is reported and fixed.
- In `json` output, `dependency` and `dependencyGroup` hold the dependency name, and the key is in `key`. Before, `dependency` was `qar@1>zoo`.
- Three statuses are new, all valid: `IsScopedOverride`, `IsOverrideRemoval` and `IsOverrideReference`. `"-"` and `$zoo` were compared as versions, so `fix` could overwrite them.
- A group with no `dependencies` no longer selects a scoped override, so a catch-all semver group no longer applies its range to one, and plain `update` no longer offers it updates.
- `packageManager` decides which package manager a project uses before its lock files do.
- A `dependencies` or `packages` pattern which starts with `**/`, such as `**/zoo`, matches `zoo`, `@scope/zoo` and `qar/zoo` but no longer `kazoo`.

**Packages are found where your package manager finds them**: `packages` in `pnpm-workspace.yaml` for pnpm, `workspaces` in `package.json` for npm, Yarn and Bun. See [source](../config/source.md).

**`catalog:` is checked in Highest Semver and Lowest Semver groups**, adding the status `DiffersToCatalogAndCatalogsDisagree`. A `catalog:` reference to a definition which does not exist is now reported as `DependsOnMissingCatalogDefinition` (before, it passed silently in these groups). Whether a catalog defines a dependency is judged against every catalog in the project, even when `--dependency-types` or other filters leave the definitions out of the run; this applies to Catalog groups too. `severity` accepts `MissingFromCatalog` on these groups. See [highest-semver](../version-groups/highest-semver.md).

**Yarn catalogs** (Yarn 4.10+) are read from the root `.yarnrc.yml`; use `yarnCatalog` and `yarnCatalog:<name>`. See [dependency types](../reference/dependency-types.md). Catalog fixes no longer count instances already using `catalog:`, and choose the version per package. Catalog files are written before `package.json` files, so a catalog file which cannot be written leaves every `package.json` untouched. An empty `catalog:` key is filled in; any other non-mapping value is left alone and reported.

**Other fixes** (CHANGELOG 15.6.0): a `package.json` which is a link to a file is found; `workspace` and `git` versions keep their short format; catalogs whose names contain `/` or `~` are read; YAML files with a BOM or only comments are handled. Writing a `pnpm-workspace.yaml` entry whose key contains `:`, such as `zoo:prod`, no longer fails or rewrites the key, and the spacing and trailing comment of an edited value are kept.

## v15.5.0

**Value groups** (`valueGroups`): keep any package.json value that is not a version (`author`, `license`, `repository`, `scripts`, ...) the same across packages. `format --check` reports `PropertyDiffersFromValueGroup`, `PropertyIsBannedByValueGroup` or `PropertyIsNotInValueGroup`; `format` writes them. Every matching group is applied in order. See [valueGroups](../config/value-groups.md).

**Unloadable config is an error**: a config file which is found but cannot be read, parsed or imported, or fails validation, now exits `1` with `Could not load config from <file>:`. Before, syncpack ignored it and used the defaults. See [.syncpackrc](../config/syncpackrc.md).

**`formatBugs` keeps other properties**: only a `bugs` object whose sole property is `url` is shortened; before, properties such as `email` were lost. See [formatBugs](../config/format-bugs.md).

## v15.4.0

**`update` uses your package manager's registries**: it looks each package up on the registry your npm, Yarn, Bun or pnpm config names, with that config's credentials (`.npmrc`, `.yarnrc.yml`, `bunfig.toml`, and for pnpm also `auth.ini`, `config.yaml` and `pnpm-workspace.yaml`). A package whose registry cannot be resolved now fails instead of falling back to the public registry. See [update](../commands/update.md).

**Failed registry requests are listed**: `update` lists each package it could not look up after the update table and exits `1` when a registry answers `401` or `403` (or credentials could not be sent); `--check` also exits `1` when every lookup failed.

**Missing publish times**: when a registry sends none, `update` warns that `minimumReleaseAge` is not enforced for its packages. See [minimumReleaseAge](../config/minimum-release-age.md).

## v15.3.4 – v15.3.5

- `formatRepository` shortens bare `github.com/foo/bar` URLs to `foo/bar`.
- An invalid `customTypes` entry (unknown `strategy`, or `name~version` without `namePath`) exits `1` naming the entry instead of crashing.
- Complex ranges with prerelease versions such as `>=1.0.0-rc.1 <2.0.0` parse as `range-complex` instead of `unsupported`.
- `update` makes no registry request for local packages or fully ignored dependencies; the registry cache moves to `$XDG_CACHE_HOME/syncpack/cache.json` (else `<home>/.cache/syncpack/cache.json`).
- Failed writes are listed and exit `1` while the other files are still written; `fix` removes banned pnpm `overrides`; files keep their line endings.
- 15.3.5 (CHANGELOG): reports an invalid `pnpm-workspace.yaml`, does not panic on a specifier which cannot take a range, and exits `1` when the npm binary cannot be spawned or is killed.

## v15.3.1 – v15.3.3

15.3.2 fixes `pnpmOverrides` not being written to `pnpm-workspace.yaml` (closes #336). 15.3.1 (TypeScript types update) and 15.3.3 (Cargo dependencies, Rust 1.97) are type and dependency updates only.

## v15.3.0

**Range Only Version Group** (`semverRangeOnly`): Enforces consistent semver range prefixes (`^`, `~`, or exact) across instances without syncing actual version numbers. See [range-only](../version-groups/range-only.md).

**Update Summary**: The interactive `update` command now displays only the updates actually applied, rather than all candidates found.

## v15.2.0

**Severity Override**: The `severity` map on version groups lets you disable autofixes for specific status codes, or escalate to errors. See [severity](../config/severity.md).

**sourceMode**: New `sourceMode: "extend"` option appends custom `source` patterns to workspace-discovered patterns instead of replacing them. See [sourceMode](../config/source-mode.md).

**Non-package.json Support**: The `source` option now accepts other JSON filenames when explicitly specified; improved glob and gitignore matching.

## v15.1.1

**Update Groups**: Control how and whether monorepo sections receive npm updates, with options for patch/minor targeting and ignoring peer dependencies. See [updateGroups](../config/update-groups.md).

**Interactive Picker**: The `update` command gains a keyboard-driven interface (`--interactive`): space toggles, `a` toggles all, enter confirms.

**Registry Caching**: registry responses cache locally for 30 minutes by default. Pass `--no-cache` to bypass.

## v15.0.0

**Catalog Protocol**: Full support for pnpm and Bun catalogs with the `catalog:` protocol. See [catalog version group](../version-groups/catalog.md).

- Define a dependency's version once and have every package consume it via `catalog:` or `catalog:{name}`.
- Syncpack writes catalog entries to `pnpm-workspace.yaml` (pnpm) or the root `package.json` (Bun), creating the implicit `default` catalog at fix time when one does not yet exist.
- Filter updates by catalog: `syncpack update --dependency-types pnpmCatalog`, or by named catalog: `pnpmCatalog:react18`.

**Minimum Release Age**: `minimumReleaseAge` (default: 1440 minutes) excludes recently-published versions for supply-chain security. Inherits from `pnpm-workspace.yaml` when unset; set `0` to disable. See [minimumReleaseAge](../config/minimum-release-age.md).

**Breaking Change**: `pnpmOverrides` now reads from `pnpm-workspace.yaml` instead of `package.json`. The legacy behaviour can be restored with a `pnpmOverridesLegacy` custom type. See [migrate-v15](./migrate-v15.md).

## Related

- [migrate-v15](./migrate-v15.md)
- [migrate-v14](./migrate-v14.md)
