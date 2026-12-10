# valueGroups

Source: https://syncpack.dev/value-groups/

Keep values in package.json files which are not versions, such as `author`, `license`, `repository` or `scripts`, the same across your packages. Each group selects packages by name and gives them `values`. They are checked by `format --check` and written by `format`. Added in 15.5.0.

## Usage

```json
{
  "valueGroups": [
    {
      "label": "Every package has the same author, license and build script, and no prepublish script",
      "values": {
        "author": "Jo Bloggs <jo@example.com>",
        "license": "MIT",
        "scripts": {
          "build": "tsc",
          "prepublish": null
        }
      }
    },
    {
      "label": "Apps build with Vite instead, and are never published",
      "packages": ["@my-repo/app-*"],
      "values": {
        "private": true,
        "scripts.build": "vite build"
      }
    }
  ]
}
```

Any other scripts each package has are left alone.

## Options / Props

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `valueGroups` | `object[]` | No | Array of value group definitions; every group that matches a package is applied in order |
| `valueGroups[].label` | `string` | No | Short name or description of the group, for your own reference |
| `valueGroups[].packages` | `string[]` | No | Package-name glob patterns the group applies to (negation with `!`, e.g. `["!my-package"]`); omitted matches every package |
| `valueGroups[].strategy` | `"merge" \| "replace"` | No | How the group gives each value to a package; defaults to `"merge"` |
| `valueGroups[].severity` | `object` | No | Only permitted key: `PropertyIsNotInValueGroup` (`"fix"`, `"warn"` or `"error"`) |
| `valueGroups[].values` | `object` | Yes | The values each matched package must have, written as in package.json |

### How groups are applied

Unlike other groups, a package is not limited to the first value group it matches. **Every** value group which matches a package is applied to it, in the order they are written. When two groups give a value to the same property, the group written last wins. Broad defaults can therefore be followed by more specific groups.

A package without a `name` is never given values by a value group.

Values are expected as the rest of `format` would leave them: when `sortExports`, `sortAz`, `formatBugs` or `formatRepository` would change a value, the changed value is the one expected.

### `strategy`

- `"merge"` (default) deeply merges each value into what the package has. Objects are merged key by key, so keys the group does not mention are left alone. Arrays, strings, numbers and booleans replace what was there.
- `"replace"` makes each value exactly what the package has, removing keys of an object which the group does not mention. Each removed key is reported as `PropertyIsNotInValueGroup`. The keys of an object are also put in the order the group writes them, unless `format` sorts them afterwards.

```json
{
  "strategy": "replace",
  "values": {
    "scripts": {
      "build": "tsc"
    }
  }
}
```

Given `scripts` of `{ "build": "babel", "lint": "eslint" }`, a `"merge"` group with `scripts.build: "tsc"` results in `{ "build": "tsc", "lint": "eslint" }`; the `"replace"` group above results in `{ "build": "tsc" }`.

### `severity`

How `format --check` treats a property which a `"replace"` group removes because it does not list it. `format` removes the property whatever its severity.

```json
{
  "valueGroups": [
    {
      "label": "Remove scripts we do not use, but do not fail CI over them",
      "strategy": "replace",
      "severity": {
        "PropertyIsNotInValueGroup": "warn"
      },
      "values": {
        "scripts": {
          "build": "tsc",
          "test": "vitest"
        }
      }
    }
  ]
}
```

| Value | Effect on `format --check` |
|-------|----------------------------|
| `"fix"` | Default. Show as error; exits 1 |
| `"warn"` | Show as warning; does not affect exit code |
| `"error"` | Show as error; exits 1 |

`strict` does not change it. When more than one value group removes the property, the severity of the last of them is used.

### `values`

- A value of `null` means the property must **not** exist, and `format` removes it. When that leaves an object with nothing in it, such as `scripts` once its only script is removed, the empty object is removed too. An object which was already empty is left alone.
- Merging an object into a property which is not an object, such as `{ "repository": { "directory": "packages/a" } }` into `"repository": "User/repo"`, replaces it.
- A key of `values` can be a dotted path to a nested property, such as `"scripts.build"`. This lets a later group change one nested property without repeating the rest.
- To use a dot within a key, write a backslash before it. In JSON a backslash is itself written as `\\`, so `"scripts.build\\.esm"` means the `build.esm` property of `scripts`. A backslash within a key is written `\\\\`.
- Only the keys of `values` itself are dotted paths. Keys of the objects within it are used as written, so `{ "exports": { "./utils.js": "./dist/utils.js" } }` needs no backslashes.

```jsonc
// valid: the build script, leaving other scripts alone
"values": { "scripts.build": "tsc" }

// valid: no "private" property
"values": { "private": null }

// valid: the "build.esm" script
"values": { "scripts.build\\.esm": "tsc -p tsconfig.esm.json" }

// invalid: an empty key
"values": { "scripts..build": "tsc" }
```

### Status codes

`format --check` reports one of these for each property, with the value it has and the value it should have:

| Status code | Meaning |
|-------------|---------|
| `PropertyDiffersFromValueGroup` | The property is missing or does not have the value it is given |
| `PropertyIsBannedByValueGroup` | The property exists, but a value group gives it the value `null` |
| `PropertyIsNotInValueGroup` | The property is within an object a `"replace"` group gives, but the group does not list it |

## Notes

- These mistakes in `valueGroups` stop syncpack with an error instead of being ignored: a group without `values` or with an empty `values` object; a key of `values` (or of any object within a value) which is an empty string, or a dotted path with an empty key; a backslash in a key of `values` not followed by `.` or `\`; a `severity` key other than `PropertyIsNotInValueGroup`; any property other than `label`, `packages`, `severity`, `strategy` and `values`
- Value groups select packages by name, so `dependencies`, `dependencyTypes`, `specifierTypes` and `isIgnored` are not supported; use a negated pattern in `packages` to leave a package out
- Distinct from `versionGroups` (dependency versions, written by `fix`) and `dependencyGroups` (aliases for sets of dependencies)
- Source: https://syncpack.dev/value-groups/ (tag `15.5.0`, retrieved 2026-12-10)

## Related

- [format command](../commands/format.md)
- [severity](./severity.md)
- [status codes](../reference/status.md)
