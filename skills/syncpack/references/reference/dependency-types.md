# Dependency Types

Source: https://syncpack.dev/dependency-types/

Dependency types refer to the various locations within `package.json` files where dependencies can be defined and managed by syncpack.

## Default Dependency Types

Syncpack recognizes seven standard dependency type locations defined by npm, pnpm, and yarn:

| Name | Source | Property |
|------|--------|----------|
| `dev` | `package.json` | `devDependencies` |
| `local` | `package.json` | `version` |
| `overrides` | `package.json` | `overrides` |
| `peer` | `package.json` | `peerDependencies` |
| `pnpmOverrides` | `pnpm-workspace.yaml` | `overrides` |
| `prod` | `package.json` | `dependencies` |
| `resolutions` | `package.json` | `resolutions` |

`pnpmOverrides` reads `overrides` from `pnpm-workspace.yaml`, not `pnpm.overrides` in `package.json` (v15 breaking change).

Keys in `pnpmOverrides`, such as `qar@1>zoo`, are read as the dependency they override. See [pnpm Override Keys](#pnpm-override-keys). The same applies to `resolutions` in a Yarn project, such as `qar/zoo`; elsewhere their keys are kept as written. See [Resolution Keys](#resolution-keys).

### pnpm Override Keys

In `pnpmOverrides`, and in a custom type which reads `pnpm.overrides` from `package.json` (see [Migrate to 15](../guide/migrate-v15.md)), syncpack reads each key as the dependency it overrides. These keys are all read as the dependency `zoo`:

| Key         | Overrides `zoo`                                                |
| :---------- | :------------------------------------------------------------- |
| `zoo`       | everywhere                                                     |
| `zoo:prod`  | only in `dependencies` (`:optional` and `:peer` work the same) |
| `qar@1>zoo` | only as a dependency of `qar@1`                                |
| `zoo@<2`    | only where its version matches `<2`                            |
| `zoo@`      | the convergence form, scoped like `zoo@<2`                     |

A key which names a parent or a range, or has a `:prod`, `:optional` or `:peer` suffix, is a scoped override, reported as [IsScopedOverride](./status.md), left out of version mismatch checks and never rewritten to match its siblings. A group or `--dependencies` selects it only by a pattern that matches its key, such as `qar@1>zoo`, `**>zoo`, `zoo@*`, `*>zoo@*` or `zoo:*`, never by the name `zoo`. A suffix is scoped because only newer pnpm reads it: older pnpm reads `zoo:prod` as a dependency of that name. An unscoped key is compared with the other instances of `zoo`. A key pnpm rejects, or a wildcard name such as `@babel/*`, is kept as written as the name.

Two values are valid wherever they appear in pnpm overrides, and are left out of version mismatch checks:

- `"-"` removes the dependency, reported as [IsOverrideRemoval](./status.md)
- `$zoo` uses the version the root `package.json` declares for `zoo`, reported as [IsOverrideReference](./status.md). This is also recognised in npm `overrides`.

`syncpack fix` does not overwrite either. A bare `$`, and these values in `dependencies` or `resolutions`, are treated as any other version.

### npm Override Keys

In the `overrides` of `package.json`, syncpack reads every string value, at any depth, as an instance of the dependency it overrides. Keys follow npm's rules: `name@range`, with no `>` syntax. A nested key is shown as its parents joined with `>`, in `lint` and `list` output and in the `key` field of [`json`](../commands/json.md).

```json
{
  "overrides": {
    "zoo": "1.0.0",
    "qar@1": { "zoo": "2.0.0" },
    "foo": { ".": "1.0.0", "bar": "2.0.0" }
  }
}
```

| Value | Dependency | Key         | Scoped |
| :---- | :--------- | :---------- | :----- |
| 1.0.0 | `zoo`      | `zoo`       | no     |
| 2.0.0 | `zoo`      | `qar@1>zoo` | yes    |
| 1.0.0 | `foo`      | `foo`       | no     |
| 2.0.0 | `bar`      | `foo>bar`   | yes    |

The `"."` value overrides the dependency named by its parent. `zoo@` and `zoo@*` apply to every `zoo`, so they are not scoped. A key with a range such as `zoo@^1`, and anything nested under another dependency, is a scoped override: reported as [IsScopedOverride](./status.md), left out of version mismatch checks and never rewritten to match its siblings. A group or `--dependencies` selects it only by a pattern that matches its key, such as `qar@1>zoo`, `**>zoo` or `zoo@*`, never by the name `zoo`. An unscoped value is compared and fixed like a dependency, and a `$zoo` value is reported as [IsOverrideReference](./status.md).

`syncpack fix` writes a nested value in place. A [banned](../version-groups/banned.md) group removes only that entry, and deletes any parent object it leaves empty, since an empty `"qar@1": {}` would still act as an override in npm. `overrides` itself is kept.

syncpack reads `overrides` in every package.json, although npm only uses the one in the root.

### Resolution Keys

In a Yarn project, syncpack reads each key in `resolutions` as the dependency it resolves. In any other project, each key is kept as written. See [how syncpack tells which package manager a project uses](../config/source.md).

#### In a Yarn project

Yarn 1 and Yarn 2+ read keys differently. syncpack treats a project as [Yarn 2+](../commands/update.md#registries) when its root has a `.yarnrc.yml`, `packageManager` names `yarn@2` or later, or the first line of `yarn.lock` which is not blank or a comment starts with `__metadata:`. Otherwise it is Yarn 1. These keys are read as the dependency `zoo`, unless marked as kept as written:

| Key             | Resolves `zoo`                               | Scoped in Yarn 1 | Scoped in Yarn 2+ |
| :-------------- | :------------------------------------------- | :--------------- | :---------------- |
| `zoo`           | everywhere                                   | no               | no                |
| `@s/zoo`        | everywhere (a scoped name, here `@s/zoo`)    | no               | no                |
| `**/zoo`        | everywhere (`**/**/zoo` works the same)      | no               | kept as written   |
| `qar/zoo`       | only as a dependency of `qar`                | yes              | yes               |
| `qar/**/zoo`    | only below `qar`, at any depth               | yes              | kept as written   |
| `a/b/zoo`       | only as a dependency of `b`, below `a`       | yes              | kept as written   |
| `@s/qar/@s/zoo` | only as a dependency of `@s/qar`             | yes              | yes               |
| `qar@1/zoo`     | only as a dependency of `qar@1`              | yes              | yes               |
| `zoo@^1`        | only where its version matches `^1`          | yes              | yes               |
| `zoo@npm:^1`    | only where its version matches `npm:^1`      | yes              | yes               |
| `zoo@*`         | scoped like any key with a range             | yes              | yes               |

A scoped key is reported as [IsScopedOverride](./status.md), left out of version mismatch checks and never rewritten to match its siblings. A group or `--dependencies` selects it only by a pattern that matches its key, such as `qar/zoo`, `*/zoo` or `zoo@*`, never by the name `zoo`. `*/zoo` also matches a dependency named `@scope/zoo`. An unscoped key joins the version group of `zoo` and is compared and fixed like a dependency. In Yarn 2+, a key which starts with `**/` or `*/`, or has more than one parent, is kept as written as its own dependency, because Yarn 2+ ignores it with a warning.

A key with a pnpm parent, such as `qar@1>zoo`, is read with the rules in [pnpm Override Keys](#pnpm-override-keys) and is always scoped. Other pnpm forms, such as `zoo:peer`, are read with Yarn's rules, because Yarn never applies them to `zoo`. A key which names no single dependency, such as `**`, `*`, `foo*bar`, `zoo@` or one with a malformed slash, is kept as written as the name. The `-` and `$zoo` values have no special meaning.

#### In any other project

In a project which does not use Yarn, such as one using pnpm, npm or Bun, each key is kept as written and is its own dependency. `**/zoo`, `qar@1>zoo` and `zoo:peer` are not compared with `zoo`, and `"-"` and `$zoo` are treated as any other version. npm has never read `resolutions`, and pnpm 11 reads neither `resolutions` nor `pnpm.overrides` from `package.json`.

#### Every project

The key as written is shown in `lint` and `list` output when it differs from the name, and in the `key` field of [`json`](../commands/json.md). `fix` writes to it.

syncpack reads `resolutions` in every package.json, although Yarn only uses the one in the root.

### Selecting Scoped Overrides

A `dependencies` pattern is matched against the dependency name and, for an override or a resolution, the key as written. A scoped override is only selected by a pattern that matches its key: `"zoo"` selects `zoo` and its unscoped overrides, but not `qar@1>zoo`. Its name is never used to select or exclude it: `"!zoo"` does not exclude `qar@1>zoo`, but `"!qar@1>zoo"` does. It is never selected by `"**"`, `"$LOCAL"`, `"!$LOCAL"` or `!` patterns alone.

To select every scoped override of `zoo`, match each form of its key:

| Dependency type | Patterns |
| :-------------- | :------- |
| [pnpm overrides](#pnpm-override-keys) | `"**>zoo"`, `"zoo@*"`, `"*>zoo@*"`, `"zoo:*"` |
| [npm overrides](#npm-override-keys) | `"**>zoo"`, `"zoo@*"` |
| [Yarn resolutions](#resolution-keys) | `"*/zoo"`, `"zoo@*"` |

`"*/zoo"` also matches a dependency named `@scope/zoo`.

## Catalog Names

Catalog dependency types are added automatically when syncpack detects [pnpm catalogs](https://pnpm.io/catalogs) in `pnpm-workspace.yaml` or [Bun catalogs](https://bun.sh/docs/install/catalogs) in the root `package.json`, or [Yarn catalogs](https://yarnpkg.com/features/catalogs) (Yarn 4.10+) in the root `.yarnrc.yml`.

| Name                 | Source                                                | When                                   |
| :------------------- | :---------------------------------------------------- | :------------------------------------- |
| `pnpmCatalog`        | `pnpm-workspace.yaml` `catalog` or `catalogs.default` | the pnpm default catalog has entries   |
| `pnpmCatalog:<name>` | `pnpm-workspace.yaml` `catalogs.<name>`               | one per named pnpm catalog             |
| `bunCatalog`         | root `package.json` `catalog` or `catalogs.default`   | the Bun default catalog is present     |
| `bunCatalog:<name>`  | root `package.json` `catalogs.<name>`                 | one per named Bun catalog              |
| `yarnCatalog`        | root `.yarnrc.yml` `catalog`                          | the Yarn top-level catalog has entries |
| `yarnCatalog:<name>` | root `.yarnrc.yml` `catalogs.<name>`                  | one per named Yarn catalog             |

Bun also recognises `workspaces.catalog` and `workspaces.catalogs.<name>`. These names work everywhere a dependency type is accepted.

In a Yarn project (detected from `yarn.lock`), syncpack reads the root `.yarnrc.yml` only, not parent or home rc files or `YARN_RC_FILENAME`. Versions are read as written, so `react: 18` is `18`. YAML aliases are resolved, as Yarn resolves them.

In Yarn, `catalog:` means the top-level `catalog` and `catalog:<name>` means `catalogs.<name>`. That includes `catalog:default`, which means `catalogs.default`. In pnpm and Bun, `catalog:` and `catalog:default` both mean the default catalog, whether it is written as `catalog` or `catalogs.default`.

If a pnpm or Bun file defines the default catalog both ways, every command stops with an error naming the file, as pnpm itself rejects it. An empty `catalog: {}` in `pnpm-workspace.yaml` is ignored, so it does not conflict.

If `.yarnrc.yml` is not valid YAML or UTF-8, repeats a key, or has a `catalog` or `catalogs` which does not map names to versions, every command stops with an error naming the file, line and column. The file is never quoted, as it can hold auth tokens. Yarn accepts repeated keys (last wins); syncpack does not, so fix the file.

```sh
syncpack lint --dependency-types pnpmCatalog
syncpack list --dependency-types 'pnpmCatalog:react18'
syncpack list --dependency-types yarnCatalog
```

## Custom Types

Users can extend the default list by defining custom types in configuration to handle additional `package.json` sections such as:

- Engine versions (`engines`)
- Package manager versions (`packageManager`)
- Any other nested property in `package.json`
- Properties in `pnpm-workspace.yaml` (via `source: "PnpmWorkspace"`)

See the custom types guide for implementation details.

## Command-Line Usage

Use `--dependency-types` to filter operations to specific types:

```sh
# Production dependencies only
syncpack lint --dependency-types prod

# Multiple types
syncpack lint --dependency-types prod,dev

# Exclude a type (prefix with !)
syncpack lint --dependency-types '!peer'
```

## Configuration Usage

Dependency types serve as filters in three configuration contexts:

| Context | Purpose |
|---------|---------|
| **Version Groups** | Establish specific versioning policies for targeted dependency categories |
| **Semver Groups** | Specify semver ranges for particular dependencies |
| **Dependency Groups** | Consolidate related dependencies under unified aliases |

## Notes

- The official Catalog Names text says a Yarn project is detected from `yarn.lock`, while [source](../config/source.md) says `packageManager` in the root `package.json` decides before lock files do
- Override key handling was added in 15.6.0; before, an override key was its own dependency and nested npm overrides were ignored
- "`syncpack fix` does not overwrite either" is conditional: the official [IsOverrideRemoval](https://syncpack.dev/status/is-override-removal/) and [IsOverrideReference](https://syncpack.dev/status/is-override-reference/) pages (tag `15.6.0`) say that pinned, banned and ignored version groups still apply: a pinned group overwrites the value, a banned group removes the instance and an ignored group ignores it
- Source: https://syncpack.dev/reference/dependency-types/ (tag `15.6.0`, retrieved 2026-12-23)
- Source for [Selecting Scoped Overrides](#selecting-scoped-overrides): https://github.com/JamieMason/syncpack/blob/15.6.0/site/src/_partials/group-config/dependencies.mdx (tag `15.6.0`, retrieved 2026-12-23)

## Related

- [Glossary](./glossary.md)
- [Specifier Types](./specifier-types.md)
