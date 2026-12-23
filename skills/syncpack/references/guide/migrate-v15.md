# Migrate to v15

Source: https://syncpack.dev/guide/migrate-v15/

Upgrade guide for Syncpack v15. The install step is unchanged.

```bash
npm install --save-dev syncpack
```

## Breaking Change: pnpmOverrides

`pnpmOverrides` now reads from `pnpm-workspace.yaml` instead of `package.json`. This aligns with current pnpm conventions: pnpm 11 and later ignore `pnpm.overrides` in `package.json`.

### Legacy compatibility

If your overrides remain in `package.json` under `pnpm.overrides`, add a custom type to maintain compatibility:

```json
{
  "customTypes": {
    "pnpmOverridesLegacy": {
      "strategy": "versionsByName",
      "path": "pnpm.overrides"
    }
  }
}
```

The standard `pnpmOverrides` type will continue to manage `pnpm-workspace.yaml` going forward.

Keys in `pnpmOverridesLegacy` are read as [pnpm override keys](../reference/dependency-types.md#pnpm-override-keys), the same as in `pnpmOverrides`: `qar@1>zoo` and `zoo@<2` are read as the dependency `zoo`. This applies to a custom type whose `path` is `pnpm.overrides`, whatever its name.

## New Features in v15

| Version | Feature |
|---------|---------|
| v15.0.0 | `catalog:` protocol support (pnpm/Bun), `minimumReleaseAge` |
| v15.1.1 | `updateGroups`, interactive `update` picker, registry caching |
| v15.2.0 | `severity` override map, `sourceMode: "extend"` |
| v15.3.0 | `semverRangeOnly` version group policy |

## Notes

- Since 15.3.2, fixes to `pnpmOverrides` are written to `pnpm-workspace.yaml` (CHANGELOG 15.3.2, closes #336).
- Source: https://syncpack.dev/guide/migrate-v15/ (tag `15.6.0`, retrieved 2026-12-23)

## Related

- [migrate-v14](./migrate-v14.md)
- [what's new](./whats-new.md)
- [catalog version group](../version-groups/catalog.md)
- [updateGroups config](../config/update-groups.md)
