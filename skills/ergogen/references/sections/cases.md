# Cases

The `cases` section extrudes 2D outlines and composes them in 3D space to produce JSCAD solid geometry (`.jscad` output).

## Signature / Usage

```yaml
cases:
  top_plate:
    - what: outline
      name: board
      extrude: 1.5
  _wall:
    - what: outline
      name: board
      extrude: 12
    - what: outline
      name: board
      extrude: 11
      operation: subtract
  assembled:
    - what: case
      name: top_plate
    - what: case
      name: _wall
      shift: [0, 0, 1.5]
```

A single extruded outline (for example the flat bottom plate) needs only `name` and `extrude`, since `what: outline` is the default:

```yaml
points.zones.matrix:
  columns:
    pinky:
    ring.key.stagger: 5
    index.key.stagger: 2
  rows:
    bottom:
    home:
outlines:
  board:
    - what: rectangle
      where: true
      size: 18
      bound: true
cases:
  plate:
    - name: board
      extrude: 1.6
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `what` | string | `outline` | Component type: `outline` (import 2D outline onto XY plane) or `case` (reference a previously defined case). |
| `name` | string | — | Name of the outline or case to use. |
| `extrude` | number | 1 | Extrusion depth along the Z axis, in mm. Only applies when `what: outline` (not allowed for `what: case`). |
| `shift` | [x, y, z] | [0, 0, 0] | 3D translation of the part, in mm. Accepts units and formulas (`shift: [1u, 0, 2]`). |
| `rotate` | [ax, ay, az] | [0, 0, 0] | Rotation angles around each axis, in degrees. Accepts units and formulas. |
| `operation` | string | `add` | Boolean operation: `add` (union), `subtract` (difference), `intersect` (intersection). |

## Notes

- Parts accept both array and object formats (like outlines, handy for inheritance/reuse).
- Outlines imported here may be "private" ones (names starting with `_`). Prefix a case name with `_` to make it private as well: it can be referenced by other cases but is only written to the output folder in debug mode (`-d`).
- Shorthand notation `[+, -, ~]` followed by a name is also accepted; Ergogen looks up cases first, then outlines. Stacking is not available.
- With `what: case`, `name` reuses another case, which has to appear earlier in the config (Ergogen builds cases top to bottom). It is already a 3D object, so there is nothing to extrude.
- For each part Ergogen first `rotate`s, then `shift`s, and finally combines it with the solid so far according to `operation`. The first part's `operation` is ignored: that part is the starting solid.
- Rotation is relative: the part turns around the center of its own bounding box in x and y, at z = 0, so `rotate: [0, 0, 90]` spins a part in place instead of swinging it around the origin.
- Each case is written as a JSCAD script (OpenJSCAD v1 style), not a mesh, so a slicer cannot open it as is. The web UI (https://ergogen.xyz) converts each case and lists `<name>.stl` for download while its STL Preview setting is on (default); with the CLI, open the `.jscad` file in OpenJSCAD v1 (https://neorama.de) and export STL from there.
- Source inconsistency: the official page says an `extrude` of `0` is not a valid height; the v4.3.0 source (`src/cases.js`) reads `part.extrude || 1`, so `0` silently falls back to the default `1`. Remove or comment out a part instead of using `0`.
- Typical building blocks: a tray is a solid `_wall` block (`expand` of the board outline), minus the board outline extruded and shifted up (leaves floor and wall), minus a switch-hole outline extruded through the floor; the pocket ends exactly at the top of the block so the tray is open on top.
- Source: https://docs.ergogen.xyz/cases (ergogen-docs commit `00c7367`, fetched 2026-12-10)
- Source: https://github.com/ergogen/ergogen/blob/v4.3.0/src/cases.js (tag `v4.3.0`, commit `a154acd`)

## Related

- [Outlines](./outlines.md)
- [Units](./units.md)
