# minimumReleaseAgeExclude

Source: https://syncpack.dev/config/minimum-release-age-exclude/

## Signature / Usage

When using the [update](../commands/update.md) command, a list of packages exempt from the [minimumReleaseAge](./minimum-release-age.md) filter. Each entry is one of:

- an exact name, such as `left-pad`
- a glob, such as `@myorg/*`
- `name@<versions>`, where versions are exact versions joined by `||`, or a semver range

A versioned entry exempts only the matching versions. Exempt versions skip the age filter. A package exempted entirely, by an entry with no versions, also gets no warning when its registry sends no publish times. Entries match the registry package name, so for an `npm:@jsr/...` alias it is the registry name which counts. `!` negation is not supported.

Exempt a scope, one package, and specific versions:

`.syncpackrc.json`:

```json
{
  "minimumReleaseAgeExclude": ["@myorg/*", "left-pad", "react@18.3.1 || 18.3.0", "typescript@^5.4.0"]
}
```

Ignore the list inherited from your package manager and exempt nothing:

`.syncpackrc.json`:

```json
{
  "minimumReleaseAgeExclude": []
}
```

Inherit the list from pnpm by omitting it from the rcfile:

`pnpm-workspace.yaml`:

```yaml
minimumReleaseAgeExclude:
  - "@myorg/*"
  - left-pad
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `minimumReleaseAgeExclude` | `string[]` | `[]`, or the list inherited from your package manager | Packages exempt from `minimumReleaseAge` |

`.syncpackrc.json`:

```json
{
  "minimumReleaseAgeExclude": []
}
```

When omitted, the list inherited from your package manager is used, which is empty if none is set.

### Inherited lists

When the [rcfile](./syncpackrc.md) sets this list, even to `[]`, it replaces the inherited list. Otherwise it is inherited from the detected package manager, in the same way as [minimumReleaseAge](./minimum-release-age.md):

| Package manager | Key                                           | Notes                                                                                                                                          |
| --------------- | --------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------- |
| pnpm            | `minimumReleaseAgeExclude`                    | in `pnpm-workspace.yaml`                                                                                                                       |
| npm             | `min-release-age-exclude`                     | in `.npmrc`, one `min-release-age-exclude[]=` line per entry. A plain `min-release-age-exclude=` names one package, and when repeated only the last counts, as in npm. The project list replaces the user list                                               |
| Yarn Berry      | `npmPreapprovedPackages`                      | merged across every `.yarnrc.yml`, as Yarn does. `{onConflict}` markers are rejected, and `name@npm:...` is an error as Yarn never matches it |
| Bun             | `minimumReleaseAgeExcludes` under `[install]` | exact names and exact versions only. A glob or range is an error. An empty project array keeps the global list                                 |

An invalid entry fails [update](../commands/update.md) with `Invalid <key> in <source>`, where the key is the package manager's own name for the list (such as `npmPreapprovedPackages`) and the source is a file path, unless the rcfile sets the list. Other commands are unaffected.

## Notes

- Applies to the `update` command only
- Added in 15.6.0
- Source: https://syncpack.dev/config/minimum-release-age-exclude/ (tag `15.6.0`, retrieved 2026-12-23)

## Related

- [minimumReleaseAge](./minimum-release-age.md)
- [update command](../commands/update.md)
