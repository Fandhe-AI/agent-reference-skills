# Banned

Source: https://syncpack.dev/version-groups/banned/

Prevent dependencies you've decided should never be used. Flags them as issues requiring removal — useful for enforcing policies against legacy packages, conflicting libraries, or security/licensing violations.

## Usage

Set `isBanned: true` in a version group entry.

```json
{
  "versionGroups": [
    {
      "dependencies": ["never-gonna"],
      "isBanned": true
    }
  ]
}
```

## Options

| Property | Required | Description |
|----------|----------|-------------|
| `isBanned` | Yes | Activates banned behavior for this version group. Must be `true`. |
| `dependencies` | No | Array of dependency names (exact or glob patterns). Omitting matches every dependency except scoped overrides. |
| `dependencyTypes` | No | Restricts to specific `package.json` locations. Supports negation. Omitting matches all locations. |
| `specifierTypes` | No | Filters by version specifier format. Supports negation. Omitting matches all. |
| `label` | No | Display name in syncpack output. Defaults to `"Version Group N"`. |
| `packages` | No | Array matching `package.json` `name` properties (exact or glob). Supports negation but not mixing specific and negated patterns. |
| `severity` | No | Overrides the default severity of status codes this group can produce. Permitted key: `IsBanned`. |

### `severity` example

```json
{
  "versionGroups": [
    {
      "dependencies": ["never-gonna"],
      "isBanned": true,
      "severity": {
        "IsBanned": "error"
      }
    }
  ]
}
```

### `dependencyTypes` values

`prod`, `dev`, `peer`, `overrides`, `pnpmOverrides`, `resolutions`, `local`, plus catalog names and custom types (see the dependency-types reference page). `pnpmOverrides` reads `overrides` from `pnpm-workspace.yaml`.

Negation example: `["!dev", "!prod"]`

### `dependencies` glob examples

- `["**"]` — all dependencies except scoped overrides
- `["@aws-sdk/**"]` — scoped packages
- `["react", "react-dom"]` — specific packages

### `packages` glob examples

- `["**"]` — all packages
- `["@my-repo/**"]` — scoped packages
- `["my-server", "my-client"]` — specific packages

## Status Codes

| Code | Category | Description |
|------|----------|-------------|
| `IsBanned` | Fixable | Detected a banned dependency that requires removal |
| `RefuseToBanLocal` | Suspect | Attempted to ban a local (workspace) package |

## Notes

- Local packages cannot be banned; syncpack will flag `RefuseToBanLocal` instead of `IsBanned`.
- `fix` deletes a banned dependency from package.json files (including npm `overrides`, where parent objects left empty are removed too) and from `pnpm-workspace.yaml` catalogs and `overrides` (15.6.0 docs; `overrides` removal since 15.3.4, which fixed `IsBanned` being reported as fixed while the pnpm override stayed in the file). This replaces the earlier text of this page that said syncpack does not auto-remove entries
- Source: https://syncpack.dev/version-groups/banned/ (tag `15.6.0`, retrieved 2026-12-23)
- A [scoped override](../reference/dependency-types.md#pnpm-override-keys) such as `qar@1>zoo` is only selected by a `dependencies` pattern that matches its key, such as `"qar@1>zoo"` or `"**>zoo"`; omitting `dependencies`, or naming only `zoo`, leaves it out (15.6.0)
