# Points

The `points` section defines the 2D key positions `[x, y, r°]` that form the keyboard layout. A point is a 2D position `[x, y]` with a rotation `r` and extra metadata (names, row/column info, custom variables). It is built from zones (column/row grids), optionally anchored to existing points, with post-layout adjustments (rotation, mirroring).

## Signature / Usage

Coordinates work like math workbooks: X is positive to the right, Y is positive upward. Rotation is the direction of the Y axis and works counter-clockwise (+90° turns left, -90° turns right).

```yaml
points:
  key:                        # key-level defaults for ALL zones
    padding: u
  zones:
    matrix:
      anchor:                 # optional, default [0, 0, 0°]
        shift: [0, 0]
      columns:
        outer:
          rows:
            bottom:           # key-level attributes here apply to this key alone
            top:
          key:                # ... here to the whole column
            stagger: 5
      rows:
        bottom:               # ... here to the whole row
        top:
      key:                    # ... here to the whole zone
        spread: u
      rotate: -10             # zone-level rotation
      mirror:                 # zone-level mirror
        ref: matrix_outer_top
        distance: 250
  rotate: -10                 # global rotation
  mirror: 100                 # global mirror (x coordinate of the axis)
```

### Anchors

An anchor computes a point from an existing starting point through translation, rotation, and adjustment. It can be a string (reference to an existing point), an array (multi-anchor: each sub-anchor starts from the previous result), or an object. Basic example (orient 45°, shift one to the right along the diagonal, rotate another 135° to face down):

```yaml
anchor:
  orient: 45
  shift: [1, 0]
  rotate: 135
```

Follow-the-dots, with `center` an existing point at `[0, 0]` (result `[-0.293, 0.707, -157.5°]`):

```yaml
anchor:
  - orient: 45
    shift: [1, 0]
    rotate: 135
  - shift: [1, 0]
    rotate: center
```

Averaging two existing points (rotation is averaged too); `left` at `[-1, 0, -90°]` and `right` at `[1, 0, 90°]` average to `[0, 0, 0°]`:

```yaml
anchor:
  aggregate.parts:
    - left
    - right
  shift: [0, 1]
  rotate: 180
```

Intersecting the lines two parts point along (the lines cross at `[0, 10, 0°]`; result `[0, 20, 180°]`):

```yaml
anchor:
  aggregate:
    method: intersect
    parts:
      - shift: [-10, 0]
        rotate: -45
      - shift: [10, 0]
        rotate: 45
  shift: [0, 10]
  rotate: 180
```

Copying only the rotation of an existing point with `affect` (`existing` at `[-1, 0, -45°]`; result `[0, 1, 135°]`):

```yaml
anchor:
  - shift: [0, 1]
  - ref: existing
    rotate: 180
    affect: r
```

Resisting the mirrored treatment (`left` at `[-1,0,-90°]`, `mirror_left` at `[1,0,90°]`; ends at `[-1, -1, -45°]`, `[1, -1, 45°]` and with `resist` `[1, 1, 135°]`):

```yaml
anchor_1:
  ref: left
  shift: [1, 0]
  rotate: 45
anchor_2:
  ref: mirror_left
  shift: [1, 0]
  rotate: 45
anchor_3:
  ref: mirror_left
  shift: [1, 0]
  rotate: 45
  resist: true
```

### Zones

Ergogen lays zones out columns first, left to right by default, and rows within a column bottom to top. Zones are laid out in declaration order, so a later zone can anchor to any point of an earlier one. Thumb fan anchored below the matrix' inner bottom key (a zone without declared rows holds one key per column in the implicit `default` row; `default` suffixes are trimmed from names, so the first key is `thumbfan_near`):

```yaml
points.zones:
  matrix:
    # we skew left a bit by default
    anchor.rotate: 5
    columns:
      pinky:
      ring.key:
        # inter-column splay resets subsequent columns to "upright"
        splay: -5
        stagger: 12
        # hinge at the bottom left corner of the key
        origin: [-u/2, -u/2]
      middle.key.stagger: 5
      index.key.stagger: -6
      inner.key.stagger: -2
    rows:
      bottom:
      home:
      top:
  thumbfan:
    anchor:
      ref: matrix_inner_bottom
      shift: [-7, -19]
    columns:
      near:
      home.key:
        spread: 21.25
        splay: -28
        origin: [-11.75, -9]
      far.key:
        spread: 21.25
        splay: -28
        origin: [-9.5, -9]
```

Choc spacing for every key via the global `points.key`:

```yaml
points:
  key:
    spread: cx
    padding: cy
    width: cx - 1
    height: cy - 1
  zones.matrix:
    columns:
      pinky:
      ring:
      middle:
    rows:
      bottom:
      home:
```

Row overrides (`padding` row-wide, `width` / `shift` key-specific, `$unset` to drop a key):

```yaml
points.zones.matrix:
  columns:
    pinky.rows:
      home:
        width: 1.5u - 1
        shift: [-0.25u, 0]
      top: $unset
    ring:
    middle:
  rows:
    bottom:
    home.padding: u + 3
    top:
```

Column arcs (`orient` accumulates within a column, so each key turns 6° further than the one below it; 1 mm added to `padding` and `spread` keeps the usual gap):

```yaml
points.zones.arc:
  key:
    orient: -6
    padding: u + 1
    spread: u + 1
  columns:
    left:
    right:
  rows:
    bottom:
    home:
    top:
```

### Adjustments

Zone-level `rotate` and `mirror` lay out both halves of an angled board from one zone; the `mirror` anchor then finds `matrix_inner_bottom` at its rotated position and puts the axis half the `distance` (`1.5u`) to its right:

```yaml
points:
  zones:
    matrix:
      columns:
        outer:
        inner:
      rows:
        bottom:
        top:
      rotate: -20
      mirror:
        ref: matrix_inner_bottom
        distance: 3u
```

A later zone can anchor to the adjusted points, mirror copies included (`center` averages the inner keys and gets no `mirror_center` twin, since the zone-level `mirror` only copies that zone's keys):

```yaml
    center:
      anchor:
        aggregate.parts:
          - matrix_inner_bottom
          - mirror_matrix_inner_bottom
        shift: [0, -u]
```

Asymmetry: `key.asym: source` keeps a single `encoder` key on the mirror axis; per-column nets are stored in a custom `column_net` field and the key-level `mirror` override gives the mirrored copy a different pin:

```yaml
points:
  zones:
    matrix:
      columns:
        pinky.key:
          column_net: P21
          mirror.column_net: P14
        ring.key:
          stagger: 5
          column_net: P20
          mirror.column_net: P15
        index.key:
          stagger: 2
          column_net: P19
          mirror.column_net: P18
      rows:
        bottom.row_net: P16
        home.row_net: P10
    encoder:
      anchor:
        ref: matrix_index_bottom
        shift: [1.5u, -7]
      key.asym: source
  mirror:
    ref: matrix_index_bottom
    distance: 3u
```

(In the official page the same example continues with `outlines` and `pcbs` that read `{{column_net}}` / `{{row_net}}` in the `mx`, `diode`, `rotary` and `promicro` footprints.)

### Templating

In a string attribute, wrap a key-level attribute's path in `{{` `}}`, using dots for nested fields; Ergogen replaces it with the field's value per point. A path that does not exist becomes empty text instead of an error (`'{{col.nmae}}_{{row}}'` gives `_home`).

```yaml
points.zones.matrix.key:
  foo: bar
  answer: 42
```

## Options / Props

### Anchor attributes

| Name | Type | Description |
|------|------|-------------|
| `ref` | string / anchor | Starting point; parsed recursively (a name or a nested anchor). Mutually exclusive with `aggregate`. |
| `aggregate` | object | Combines several locations as the starting point. `parts` (array of anchors) and `method` (`average`, the default, averages x/y and r; `intersect` takes exactly two parts and draws a line through each along its facing direction, the result being where they cross, facing up at 0°; each line reaches only 1000 mm either way). |
| `orient` | number / anchor | Pre-rotation, before `shift`. A number is added to the current rotation; an anchor makes the point turn towards the referenced point. Only affects `r`. |
| `shift` | [x, y] / number | Translation on the XY plane, respecting the current rotation (at r=90° a positive x moves it upward). A single number becomes `[n, n]`. |
| `rotate` | number / anchor | Post-rotation after `shift`; otherwise like `orient`. |
| `affect` | string / array | Restricts which fields the anchor modifies: a string or array with a subset of `x`, `y`, `r`. |
| `resist` | boolean | Opts out of the special mirrored treatment (shifts and rotations are mirrored for mirrored points: `[1, 1]` becomes `[-1, 1]`, rotations go clockwise). |

### Key-level attributes

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `stagger` | number | `0` (`$default_stagger`) | Extra vertical shift of a whole column's starting point relative to the previous one (cumulative). |
| `spread` | unit | `u` (`$default_spread`) | Horizontal space between columns, applied before the next column's layout. Does not apply to the first column of a zone. |
| `splay` | number | `0` (`$default_splay`) | Rotation of a new column's starting point around `origin`. |
| `origin` | [x, y] | `[0, 0]` | Pivot for `splay` (relative to the center of where the column's first key goes). |
| `padding` | unit | `u` (`$default_padding`) | Vertical gap between a point and the next row. |
| `orient` / `shift` / `rotate` | number / [x, y] / number | `0` / `[0, 0]` / `0` | Like the anchor fields, but cumulative within a column: they position the key and give the starting point for the next row. |
| `adjust` | anchor | `{}` | Adjusts only the current key independently of the cumulative column layout. |
| `bind` | number / array | `-1` (no bind) | Directional reach for outline binding: a number (all directions), two numbers (horizontal / vertical) or four (top, right, bottom, left). |
| `autobind` | number | `10` (`$default_autobind`) | Automatically assigned binding reach within a zone. |
| `tags` | array / object | none | Labels a group of keys so one filter can select them (see Outlines). Objects merge by key across inheritance levels; a more specific level can add a tag (value such as `true`) or remove one with `$unset`. Tags never change a key's position. |
| `skip` | boolean | `false` | Marks a "stepping stone" point that is not included in the output. |
| `asym` | string | `both` | Which side the key belongs to: `source`, `clone`, or `both`. |
| `mirror` | object | `{}` | Overrides key-level attributes for the mirrored copy; applied after placing the copy, so layout attributes like `shift` or `splay` do not move it. Custom fields and `width` / `height` (units and variables allowed) work. |
| `colrow` | string | `{{col.name}}_{{row}}` | Uniquely identifies a key within a zone. |
| `name` | string | `{{zone.name}}_{{colrow}}` | Globally unique key name; `default` suffixes are trimmed, so a single-key zone's key is named like the zone. |
| `width` / `height` | unit | `u - 1` (`$default_width` / `$default_height`) | Intended keycap size; used for drawing the demo keycaps and by the `hull` outline shape (wraps each covered key's rectangle). |

### Adjustments

| Name | Type | Scope | Description |
|------|------|-------|-------------|
| `rotate` | number | zone or global | Rotates all relevant points around `[0, 0]` (simulates the inter-half angle of one-piece boards). Global rotation includes copies a zone-level `mirror` already made, which turn in the opposite direction. |
| `mirror` | number / anchor | zone or global | Mirrors along a vertical axis. A number or formula with units is the x coordinate of the axis (`mirror: 4u` puts it at `x = 76`); an anchor object sets a reference point plus `distance` (default `0`): the axis is at the anchor's x plus half the `distance`, the anchor's y does not matter. |

### `asym` values

| Value | Effect |
|-------|--------|
| `both` (default) | Key appears on both original and mirrored side. |
| `source` | Mirroring skips this key; it exists only on the original side. |
| `clone` | The source point is marked as skipped; only the mirrored copy remains. |

Aliases: `origin`/`image`, `base`/`derived`, `primary`/`secondary`, `left`/`right`.

### Templating expressions

| Expression | Resolves to |
|------------|-------------|
| `{{col.name}}` | Column name of the point |
| `{{row}}` | Row name of the point |
| `{{zone.name}}` | Zone name of the point |
| `{{colrow}}` | `{{col.name}}_{{row}}` |
| `{{name}}` | `{{zone.name}}_{{colrow}}` |

## Notes

- **Inheritance order** of key-level attributes (generic to specific, each level extends the previous): (1) built-in hardcoded defaults, (2) global `points.key`, (3) `points.zones.<zone>.key`, (4) `points.zones.<zone>.columns.<col>.key`, (5) `points.zones.<zone>.rows.<row>`, (6) `points.zones.<zone>.columns.<col>.rows.<row>`. Levels 2 to 4 carry a `.key` suffix, levels 5 and 6 do not (their parents hold only key-level attributes).
- Collisions: simple values replace the old ones; arrays and objects extend recursively, element-wise (`{a: 1}` extended by `{b: 2}` gives `{a: 1, b: 2}`; `$unset` removes an inherited value, e.g. `pinky.rows.top: $unset` removes a pinky key while the zone-wide rows still apply to the other columns). See preprocessing.
- **Reserved names**: custom key-level attributes may hold any value, but `key`, `zones`, `columns`, and `rows` structure the higher levels, and `zone`, `col`, and `row` are filled in by Ergogen as metadata. Using any of the seven at levels 2 to 6 stops Ergogen with an error. The usual trip-up is `key` inside a row: `rows.home.key.width: 2u` errors, `rows.home.width: 2u` works.
- Mirrored copies are named with a `mirror_` prefix (`matrix_pinky_home` becomes `mirror_matrix_pinky_home`), their `colrow` gets the same prefix, and `meta.mirrored` is `true` (`false` on the source). The mirror axis is always vertical.
- A global `mirror` skips every point of a zone that has its own `mirror`, so nothing gets mirrored twice. Adjustments are applied in a fixed order: per zone (layout, then the zone's `rotate`, then its `mirror`), then the global `rotate`, then the global `mirror`. The rotation origin is always `[0, 0]`; during a global rotation, a zone with its own `mirror` only stays symmetric if that axis is at `x = 0`.
- The `mirror` field means different things by location: `points.mirror` and `points.zones.<zone>.mirror` declare the axis, whereas the key-level `mirror` attribute (levels 2 to 6) overrides attributes for mirrored points.
- Layout algorithm: the zone's `anchor` gives the first column anchor; each key is the middle point of its keycap (not the square itself); `padding` plus cumulative `orient` / `shift` / `rotate` gives the next row; the next column applies `spread`, `stagger`, then cumulative `splay` (around `origin`).
- Run with `-d` and open `points/points.yaml` to see the point metadata; `points/units.yaml` shows resolved units.
- v4.3.0 source: key-level `mirror` overrides may relabel `zone` / `col` / `row` but cannot restructure the hierarchy (`key`, `zones`, `columns`, `rows` are rejected inside them).
- Source: https://docs.ergogen.xyz/points (ergogen-docs commit `00c7367`, fetched 2026-12-10)
- Source: https://github.com/ergogen/ergogen/blob/v4.3.0/src/points.js (tag `v4.3.0`, commit `a154acd`)

## Related

- [Units](./units.md)
- [Outlines](./outlines.md)
- [Preprocessing](../config/preprocessing.md)
