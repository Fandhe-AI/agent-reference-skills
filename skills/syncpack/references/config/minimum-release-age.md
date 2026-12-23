# minimumReleaseAge

Source: https://syncpack.dev/config/minimum-release-age/

Minimum age in minutes a published package version must reach before syncpack considers it for updates. Reduces supply chain attack risk by filtering out very recently published versions.

## Property

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `minimumReleaseAge` | `number` | `1440` | Minimum age in minutes. Set to `0` to disable. |

## Usage

```json
{
  "minimumReleaseAge": 10080
}
```

## Notes

- Applies to the `update` command only
- Default is 1440 minutes (24 hours); "Most malicious releases are detected and unpublished within an hour"
- When omitted from the rcfile, syncpack reads the setting from your package manager's config, then defaults to `1440`. Values round up to whole minutes (inheritance from `.npmrc`, `.yarnrc.yml` and `bunfig.toml` added in 15.6.0; before, only `pnpm-workspace.yaml` was read)
- Setting to `0` disables the filter entirely
- Added in v15.0.0
- Source: https://syncpack.dev/config/minimum-release-age/ (tag `15.6.0`, retrieved 2026-12-23)

### Inherited values

Only the detected package manager's files are read, and only values set explicitly there are inherited. Per setting, the first of these wins:

1. The [rcfile](./syncpackrc.md)
2. The package manager's project file
3. The package manager's user or global file
4. `1440`

| Package manager | Key                                         | Unit                                                      | Files                                                                                         |
| --------------- | ------------------------------------------- | --------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| npm             | `min-release-age`                           | days, fractions allowed                                   | project `.npmrc`, then user `.npmrc` (`NPM_CONFIG_USERCONFIG` or `~/.npmrc`)                  |
| pnpm            | `minimumReleaseAge`                         | minutes                                                   | `pnpm-workspace.yaml`                                                                         |
| Yarn Berry      | `npmMinimalAgeGate`                         | bare number is minutes, or `ms`, `s`, `m`, `h`, `d`, `w`  | nearest `.yarnrc.yml`: project, its ancestors, then `~/.yarnrc.yml`                           |
| Bun             | `minimumReleaseAge` under `[install]`       | number is seconds, or a string such as `"3d"`, `"1 week"` | project `bunfig.toml`, then global `$XDG_CONFIG_HOME/.bunfig.toml` or `~/.bunfig.toml`        |

- Bun duration units are `s`/`sec`/`second(s)`, `m`/`min`/`minute(s)`, `h`/`hr`/`hour(s)`, `d`/`day(s)` and `w`/`week(s)`, in lower case.
- `${VAR}` is expanded only in the user `.npmrc` and in `~/.yarnrc.yml`. It is refused in a project `.yarnrc.yml`, and Bun does not expand variables.
- Environment variables such as `npm_config_*`, `YARN_NPM_*` and `BUN_CONFIG_*`, the global npmrc, and Yarn's `npmScopes.<scope>.npmMinimalAgeGate` are not read.
- Yarn classic is not supported.
- An unknown package manager uses the rcfile or the default only.
- A very large value in the rcfile or `pnpm-workspace.yaml` filters every version which has a publish time. From `.npmrc`, `.yarnrc.yml` or `bunfig.toml`, a value too large to convert to minutes is invalid.

An invalid value fails [update](../commands/update.md) with `Invalid <key> in <source>`, where the source is a file path or `rcfile`. A bad inherited value is ignored when the rcfile sets `minimumReleaseAge`. Other commands are unaffected.

Inherit a three day gate from npm, which counts in days:

`.npmrc`:

```ini
min-release-age=3
```

### Registries that send no publish times

A version with no publish time is kept, as its age cannot be checked. GitHub Packages sends no publish times, and neither does GitLab by default. When a package comes back with no publish time for any of its versions, `update` prints one warning for that registry's host (with its port if it has one) before the update table, and prints nothing when `minimumReleaseAge` is `0`:

```text
! minimumReleaseAge is not enforced for packages from npm.pkg.github.com: it sends no publish times
```

Publish times must end in `Z`. A time with an offset, such as `2024-01-15T10:30:00+00:00`, counts as no time for that version, so it is kept without a warning.

## Related

- [minimumReleaseAgeExclude](./minimum-release-age-exclude.md)
- [update command](../commands/update.md)
- [updateGroups](./update-groups.md)
