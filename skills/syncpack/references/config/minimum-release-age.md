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
- When omitted from `.syncpackrc`, reads from `pnpm-workspace.yaml` if present
- Setting to `0` disables the filter entirely
- Added in v15.0.0
- Source: https://syncpack.dev/config/minimum-release-age/ (tag `15.5.0`)

### Registries that send no publish times

A version with no publish time is kept, as its age cannot be checked. GitHub Packages sends no publish times, and neither does GitLab by default. When a package comes back with no publish time for any of its versions, `update` prints one warning for that registry's host (with its port if it has one) before the update table, and prints nothing when `minimumReleaseAge` is `0`:

```text
! minimumReleaseAge is not enforced for packages from npm.pkg.github.com: it sends no publish times
```

Publish times must end in `Z`. A time with an offset, such as `2024-01-15T10:30:00+00:00`, counts as no time for that version, so it is kept without a warning.

## Related

- [update command](../commands/update.md)
- [updateGroups](./update-groups.md)
