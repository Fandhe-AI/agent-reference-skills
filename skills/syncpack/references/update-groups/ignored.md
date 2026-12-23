# ignored (Update Group)

Source: https://syncpack.dev/update-groups/ignored/

Exclude specific dependencies from registry update checks. Dependencies matching this group are marked as valid and won't be offered as update candidates, even when newer versions exist on the registry. When every instance of a dependency is matched, no registry request is made for it; if only some instances are matched, the dependency is still looked up for the rest.

## Usage

```json
{
  "updateGroups": [
    {
      "dependencyTypes": ["peer"],
      "isIgnored": true
    }
  ]
}
```

## Options

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `isIgnored` | `true` | Yes | Activates ignore behavior for the group |
| `dependencies` | `string[]` | No | Dependency names to ignore (exact or glob, e.g. `@aws-sdk/**`). Defaults to all except scoped overrides. |
| `dependencyTypes` | `string[]` | No | Locations in `package.json` to match. Supports negation (`["!dev", "!prod"]`). |
| `specifierTypes` | `string[]` | No | Version specifier formats to match. Supports negation (`["!latest", "!file"]`). |
| `label` | `string` | No | Display name shown in syncpack output. |
| `packages` | `string[]` | No | Monorepo package names to match (exact or glob). Supports negation. |

## Notes

- Particularly useful for peer dependencies, where the consuming project controls the version range rather than the publisher
- Added in v15.1.1
- Source: https://syncpack.dev/update-groups/ignored/ (tag `15.6.0`, retrieved 2026-12-23)
- A [scoped override](../reference/dependency-types.md#pnpm-override-keys) such as `qar@1>zoo` is only selected by a `dependencies` pattern that matches its key, such as `"qar@1>zoo"` or `"**>zoo"`; omitting `dependencies`, or naming only `zoo`, leaves it out (15.6.0)

## Related

- [targeted](./targeted.md)
- [update command](../commands/update.md)
