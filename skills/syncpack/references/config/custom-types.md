# customTypes

Source: https://syncpack.dev/config/custom-types/

Define custom package.json properties to manage beyond standard dependency types such as `prod`, `dev`, and `peer`.

## Property

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `customTypes` | `object` | No | Map of custom type name to type definition |
| `customTypes[name]` | `object` | — | Custom type definition identified by name |
| `customTypes[name].path` | `string` | Yes | Location within package.json where versions are stored |
| `customTypes[name].strategy` | `string` | Yes | How syncpack reads/writes dependency names and versions |
| `customTypes[name].source` | `string` | No | `"PackageJson"` (default) or `"PnpmWorkspace"`: which file the custom type reads from |
| `customTypes[name].namePath` | `string` | Only for `name~version` | Location of the dependency name. Absolute from the package.json root; must point to a string |

Required keys per strategy: `name@version`, `version` and `versionsByName` need `path` + `strategy`; `name~version` needs `path` + `namePath` + `strategy`.

## Strategies

| Strategy | Description | Example Value |
|----------|-------------|---------------|
| `name@version` | Name and version combined in a single string separated by `@` | `"pnpm@7.27.0"` |
| `name~version` | Name and version stored at separate paths (each pointing to a string value) | `devEngines.runtime.name` + `devEngines.runtime.version` |
| `version` | Bare version string; the custom type's key is used as the dependency name | `"engines": { "node": "22.11.0" }` |
| `versionsByName` | Standard dependency object with dependency names as keys | `{ "pnpm": "10.10.0" }` |

## Default Configuration

The built-in types are defined internally as:

```json
{
  "customTypes": {
    "dev": {
      "strategy": "versionsByName",
      "path": "devDependencies"
    },
    "local": {
      "strategy": "name~version",
      "namePath": "name",
      "path": "version"
    },
    "overrides": {
      "strategy": "versionsByName",
      "path": "overrides"
    },
    "peer": {
      "strategy": "versionsByName",
      "path": "peerDependencies"
    },
    "pnpmOverrides": {
      "strategy": "versionsByName",
      "path": "overrides",
      "source": "PnpmWorkspace"
    },
    "prod": {
      "strategy": "versionsByName",
      "path": "dependencies"
    },
    "resolutions": {
      "strategy": "versionsByName",
      "path": "resolutions"
    }
  }
}
```

## Example: name~version

Name and version live at two separate paths. Both must point directly to string values, not to a containing object.

```json
{
  "devEngines": {
    "runtime": {
      "name": "node",
      "version": "22.11.0"
    }
  }
}
```

```json
{
  "customTypes": {
    "devEnginesRuntime": {
      "strategy": "name~version",
      "namePath": "devEngines.runtime.name",
      "path": "devEngines.runtime.version"
    }
  }
}
```

A common mistake is pointing `path` at the containing object (`devEngines.runtime`) and `namePath` at `name` relative to it. Both paths are absolute from the package.json root and must resolve to strings.

## Example: version

A bare version string with no name in the data. The custom type's key is used as the dependency name.

```json
{
  "engines": {
    "node": "22.11.0"
  }
}
```

```json
{
  "customTypes": {
    "node": {
      "strategy": "version",
      "path": "engines.node"
    }
  }
}
```

Here the dependency is reported as `node` because that is the custom type's key.

## Example: engines and packageManager

```json
{
  "customTypes": {
    "engines": {
      "strategy": "versionsByName",
      "path": "engines"
    },
    "packageManager": {
      "strategy": "name@version",
      "path": "packageManager"
    }
  }
}
```

## Notes

- Custom types can be referenced by name in the `--dependency-types` CLI option
- Custom types work with `dependencyTypes` in Version Groups, Semver Groups, and Dependency Groups
- Nested paths use dot notation (e.g., `"some.nested.property"`)
- Only two locations have their keys read as [pnpm override keys](../reference/dependency-types.md#pnpm-override-keys), such as `qar@1>zoo`: `pnpm.overrides` in `package.json` and `overrides` in `pnpm-workspace.yaml`. Keys anywhere else are read as dependency names. pnpm 11 and later ignore `pnpm.overrides` in `package.json` and read overrides only from `pnpm-workspace.yaml`, which the default `pnpmOverrides` type reads, so a custom type for `pnpm.overrides` matters only to projects on older pnpm
- Source: https://syncpack.dev/config/custom-types/ (tag `15.6.0`, retrieved 2026-12-23)
- A `strategy` which is not one of the four above, or a `name~version` type without a `namePath`, is a configuration error and exits `1`, naming the entry (since 15.3.4; earlier versions crashed)
- Source inconsistency: the `schema.json` shipped in `syncpack@15.6.0` defines custom types with `additionalProperties: false` and no `source` property, while the 15.6.0 docs document `source`; `syncpack@15.5.0 format --check` accepts a config containing `source: "PnpmWorkspace"` without error (checked 2026-12-10), but IDE validation against `schema.json` may flag it
- `source: "PnpmWorkspace"` reads the custom type from `pnpm-workspace.yaml` instead of each `package.json`; this is how the built-in `pnpmOverrides` type is defined

### Reading from pnpm-workspace.yaml

```yaml
trustedDependencies:
  lodash: 4.17.21
```

```json
{
  "customTypes": {
    "trusted": {
      "strategy": "versionsByName",
      "path": "trustedDependencies",
      "source": "PnpmWorkspace"
    }
  }
}
```
