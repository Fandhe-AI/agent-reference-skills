# Config Overview

The heart of Ergogen is a single config file (YAML, JSON, or JavaScript). It is divided into six top-level sections that each handle a distinct phase of keyboard generation. Only `points` is required; all other sections are optional.

## Signature / Usage

```yaml
meta:
  # board metadata, author info, version requirements

units:
  # custom variables usable throughout the config

variables:
  # alias for units (its definitions are added after those from units)

points:
  # key positions and layout coordinates (required)

outlines:
  # plate, case, and PCB outline generation

cases:
  # 3D-printable case objects via extrusion

pcbs:
  # KiCAD PCB template configuration
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `meta` | object | Board metadata: author, version requirements, and other board-level info |
| `units` | object | Custom unit variables that can be referenced anywhere in the config |
| `variables` | object | Alias for `units`. Added after `units`; on a name clash the `variables` value wins |
| `points` | object | **Required.** Defines key positions, spacing, and layout coordinates |
| `outlines` | object | Generates plate, case, and PCB outlines derived from `points` |
| `cases` | object | Extrudes outlines into 3D-printable case objects |
| `pcbs` | object | Configures KiCAD PCB templates for circuit board generation |

## Notes

- YAML, JSON, and JavaScript config formats are all supported, as are Keyboard Layout Editor (KLE) JSON exports (converted to points, debug mode switched on) and bundles (`.zip` / `.ekb` / folder). The input type is detected from the content, not the extension. Any JSON document is valid YAML; when the input is not valid YAML, it is run as the body of a function, so JavaScript must `return` the config object.
- Extra top-level keys are accepted and left alone; keep reusable blocks there and pull them in with `$extends` (see preprocessing).
- If `points` is missing or produces no points, Ergogen stops with an error.
- `pcbs` templates: `kicad5` by default, `kicad8` selectable.
- `points` is the only required section — minimal configs can omit all others.
- `units` values defined here are available for use in every other section.
- For complex or repetitive configs, JavaScript-format configs allow branching, loops, and parametric functions.

- Source: https://docs.ergogen.xyz/config-overview (ergogen-docs commit `00c7367`, fetched 2026-12-10)

## Related

- [Preprocessing](./preprocessing.md)
