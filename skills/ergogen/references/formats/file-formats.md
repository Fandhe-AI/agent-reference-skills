# File Formats

Ergogen accepts configuration input in multiple formats and produces output files for outlines, cases, PCBs, and visualization.

## Signature / Usage

### Input

The same minimal config (one key in the `matrix` zone) in each format:

```yaml
points:
  zones:
    matrix:
```

```json
{"points": {"zones": {"matrix": {}}}}
```

```js
const zones = {matrix: {}}
return {points: {zones}}
```

JavaScript configs must `return` the config object; an assignment to `module.exports` does not work. The CLI prints `Interpreting format: YAML` (YAML and JSON), `Interpreting format: JS`, or `Interpreting format: KLE (Auto-debug)`.

### Bundles

Pass a folder, or a `.zip` / `.ekb` archive, instead of a config file when the board needs a custom footprint, PCB template, or outline:

```shell
ergogen my-board -o output_folder
ergogen my-board.zip -o output_folder
```

```text
my-board/
├── config.yaml          # or config.yml, config.json, config.js (just one)
├── footprints/          # optional, *.js
│   └── my/switch.js     # used as what: my/switch
├── templates/           # optional, *.js
│   └── my_template.js   # used as template: my_template
└── outlines/            # optional, *.svg and *.js
    └── brand/logo.svg   # used as what: brand/logo
```

### Output

A normal run of a config with a `plate` outline, a `tray` case, and a `main` PCB:

```text
output/
├── outlines/
│   └── plate.dxf
├── cases/
│   └── tray.jscad
└── pcbs/
    └── main.kicad_pcb
```

## Options / Props

### Input formats

| Format | Description |
|--------|-------------|
| YAML | `.yaml` / `.yml`, recognized by content rather than extension |
| JSON | Any JSON document is valid YAML and is read the same way |
| JavaScript | Used when the input is not valid YAML; run as a function body that must `return` the config |
| Keyboard Layout Editor (KLE) | JSON from **Download JSON** (not the **Raw data** tab). Converted to `points`; debug mode is switched on |
| ZIP / EKB / folder | Bundle; may hold custom footprints, templates, and outlines |

### Output files per mode

| File | Default | `--svg` | `--debug` |
|------|---------|---------|-----------|
| `outlines/<name>.dxf` | yes | yes | yes |
| `outlines/<name>.svg` | no | yes | yes |
| `outlines/<name>.yaml` (MakerJS model) | no | no | yes |
| `cases/<name>.jscad` | yes | yes | yes |
| `pcbs/<name>.kicad_pcb` | yes | yes | yes |
| `source/raw.txt`, `source/canonical.yaml` | no | no | yes |
| `points/units.yaml`, `points/points.yaml` | no | no | yes |
| `points/demo.dxf`, `points/demo.svg`, `points/demo.yaml` (points drawing) | no | no | yes |
| "Private" outlines, cases, and PCBs (names starting with `_`) | no | no | yes |

### Output file characteristics

| Output | Notes |
|--------|-------|
| DXF / SVG | All 2D output is in millimeters. DXF keeps Ergogen's coordinates (a square centered on a key at `[0, 19]` stays there in CAD); SVG shifts the outline to fit its frame but keeps it right side up |
| JSCAD | An OpenJSCAD v1-style script per case, not a ready-to-print mesh |
| KiCad PCB | Just the `.kicad_pcb` (footprints, nets, outlines in place), no schematic or project file; unrouted |

## Notes

- **Keyboard Layout Editor import**: keys keep their positions, sizes, and rotations, but each key becomes a zone of its own (`key1`, `key2`, ...), so there are no shared columns to `stagger` or `splay`; treat the import as a head start on coordinates. The converted config is in `source/canonical.yaml`, a drawing in `points/demo.svg`.
- KLE matrix nets: a legend of two numbers joined by an underscore (such as `2_3`) sets the key's `row_net` to `row_2` and `column_net` to `col_3`, readable in footprints as `{{row_net}}` / `{{column_net}}`. Only one legend per key is read: put it in the first **Top Legend** box or make it the only legend. A key without such a legend gets its zone's name as `row_net` and `GND` as `column_net`.
- KLE fields for every key: extra YAML or JSON fields in **Notes** (**Keyboard Properties** tab) are copied to every key, useful for `bind`. Autobinding only looks within a zone, so it cannot join imported keys, but `bind: 3` in **Notes** makes every key reach 3 mm out on each side. Leave **Notes** empty if there are no fields to add.
- Bundle config names: `config.yaml`, `config.yml`, `config.json` or `config.js` (just one); zip the contents of the folder so the config sits at the top of the archive.
- Bundle names in the config come from the path inside `footprints/`, `templates/`, or `outlines/`: for outlines drop the file extension; for footprints and templates stop at the first dot (`footprints/my/switch.v2.js` becomes `my/switch`). A bundled file with the same name as a built-in one wins (`footprints/mx.js` replaces `what: mx`).
- In bundled JavaScript, `require()` can load only `makerjs` and the engine's own `package.json`. When the bundle is a folder, Ergogen follows symbolic links to other folders (a symlink cycle is rejected).
- Writing custom footprints, templates, and JavaScript outlines: see `extending.md`; SVG outlines from a bundle: see `../sections/outlines.md`.
- If a normal run would write no files, Ergogen prints a message and tries again in debug mode instead of stopping.
- PCB output is **unrouted** and contains no `.kicad_sch` or `.kicad_pro`; create them in KiCad if needed.
- Source: https://docs.ergogen.xyz/formats (ergogen-docs commit `00c7367`, fetched 2026-12-10)
- Source: https://github.com/ergogen/ergogen/blob/v4.3.0/src/io.js (tag `v4.3.0`, commit `a154acd`)

## Related

- [Extending Ergogen](./extending.md)
- [PCBs](../sections/pcbs.md)
- [Outlines](../sections/outlines.md)
- [Cases](../sections/cases.md)
