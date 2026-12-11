# Value Groups

Keep `author`, `license`, `scripts` and other non-version values the same across packages (syncpack 15.5.0 or later).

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

```bash
# Check values without modifying files (exits with code 1 if issues found)
syncpack format --check

# Write the values to every matching package.json
syncpack format
```

## Notes

- Source: https://syncpack.dev/value-groups/ (tag `15.5.0`, retrieved 2026-12-10); the config is the official example
- Every value group which matches a package is applied in order; the last group to set a property wins; other scripts each package has are left alone
- `format --check` reports `PropertyDiffersFromValueGroup`, `PropertyIsBannedByValueGroup` or `PropertyIsNotInValueGroup`
- A value of `null` removes the property (and any object left empty by it)
- Checked with `syncpack@15.5.0 format --check` on a one-package workspace with `{"valueGroups":[{"values":{"license":"MIT"}}]}`: reported `PropertyDiffersFromValueGroup at .license "ISC" → "MIT"`

## Related

- [valueGroups reference](../references/config/value-groups.md)
- [Format package.json](./format-package-json.md)
