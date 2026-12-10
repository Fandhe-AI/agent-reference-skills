# Metadata

The `meta` top-level key stores keyboard documentation. Most fields are arbitrary, but Ergogen interprets three specific fields: `engine`, `version`, and `author`.

## Signature / Usage

```yaml
meta:
  engine: 4.3.0
  version: v0.2
  author: Jane Doe
  url: https://example.com/my-board   # ignored by Ergogen
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `engine` | semver string | Ergogen version the config was written for, as `[major].[minor].[patch]`. Checked for compatibility, not equality: `4.3.0` means `>=4.3.0 <5.0.0`. |
| `version` | string | Becomes the revision (`rev`) in the title block of each generated KiCad PCB. Defaults to `v1.0.0`. |
| `author` | string | Ends up in the title block's `company` field. Defaults to `Unknown`. |
| *(any)* | any | Additional arbitrary fields are stored but not processed by Ergogen. |

## Notes

- `engine` spelling is lenient: a leading `v` is fine (`v4.3.0`), `-` and everything after it is ignored (`4.3.0-beta` counts as `4.3.0`), and missing parts are filled with zeros (`"4.3"` becomes `4.3.0`, `"4"` becomes `4.0.0`).
- Quote the shorter forms: YAML reads unquoted `engine: 4.3` and `engine: 5` as numbers, and `engine` has to be a string. A full `4.3.0` is safe without quotes.
- `version` differs from `engine`: it is a plain string passed through to KiCad output, not a version constraint.
- The PCB's name (its key under `pcbs`) is used for the title block's `title`. The `kicad8` template also adds the date of the run and records the Ergogen version as `generator_version`.
- Source: https://docs.ergogen.xyz/metadata (ergogen-docs commit `00c7367`, fetched 2026-12-10)

## Related

- [PCBs](./pcbs.md)
