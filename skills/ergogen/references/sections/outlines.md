# Outlines

The `outlines` section builds 2D shapes from the points: select a subset of points, place shapes there to form a part, and combine parts with boolean operations into a final outline. Each outline is an ordered list (or object) of parts; the result is exported (DXF, optionally SVG) and is available to later outlines, cases, and PCBs by name.

## Signature / Usage

```yaml
outlines:
  _keys:                      # private building block (not exported outside debug mode)
    - what: rectangle
      where: true
      size: 18
      bound: true
  board:
    - _keys                   # string shorthand: add an existing outline
    - what: circle
      where: matrix_inner_top
      radius: 5
      operation: subtract
  as_object:                  # parts can be an object instead of an array
    part1: ...
    part2: ...
```

### Binding

Two keys 30 mm apart, each in a zone of its own (autobind only looks within a zone), bound by explicit `bind`. `bound` yields one 44x14 mm shape with no extra margin; `larger_tiles` leaves 8 mm margins instead:

```yaml
points.zones:
  a:
    key.bind: [0, 8, 0, 0]   # reach 8 mm to the right
  b:
    anchor.shift: [30, 0]
    key.bind: [0, 0, 0, 8]   # reach 8 mm to the left
outlines:
  separate:
    - what: rectangle
      where: true
      size: 14
  larger_tiles:
    - what: rectangle
      where: true
      size: 30
  bound:
    - what: rectangle
      where: true
      size: 14
      bound: true
```

Automatic binding on six staggered keys (`bound: true` grows only the sides that need it, giving one 52x40 mm shape):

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
  plain:
    - what: rectangle
      where: true
      size: 14
  bound:
    - what: rectangle
      where: true
      size: 14
      bound: true
```

### Filtering

The layout used by the following examples (3x2 `matrix` zone tagged `alpha`, two `thumbs` keys tagged `thumb`):

```yaml
points:
  zones:
    matrix:
      key.tags: [alpha]
      columns:
        pinky:
        ring.key.stagger: 5
        index.key.stagger: 2
      rows:
        bottom:
        home:
    thumbs:
      key.tags: [thumb]
      anchor:
        ref: matrix_index_bottom
        shift: [0, -u - 4]
      columns:
        tucky:
        reachy.key:
          spread: 21
          splay: -15
```

Filters on top of that layout (each `where` selects keys for a 14 mm square):

```yaml
outlines:
  tags:                       # both thumb keys
    - what: rectangle
      where: thumb
      size: 14
  regex:                      # the matrix home row
    - what: rectangle
      where: /matrix_.*_home/
      size: 14
  negation:                   # everything except keys with "pinky" in name or tags
    - what: rectangle
      where: -/pinky/
      size: 14
  by_row:                     # full form: attribute ~ value
    - what: rectangle
      where: meta.row ~ home
      size: 14
  by_column:
    - what: rectangle
      where: meta.col.name ~ /ring|index/
      size: 14
  either:                     # odd nesting = OR
    - what: rectangle
      where: [thumb, matrix_pinky_bottom]
      size: 14
  both:                       # even nesting = AND
    - what: rectangle
      where: [[alpha, /_home/]]
      size: 14
```

Object-form tags (`$unset` removes an inherited tag, `true` adds one):

```yaml
points:
  zones:
    matrix:
      key.tags: {alpha: true, cap_1u: true}
      columns:
        pinky:
        ring.key.stagger: 5
        index.key.stagger: 2
      rows:
        bottom:
        home:
    thumbs:
      key.tags: {thumb: true, cap_1u: true}
      anchor:
        ref: matrix_index_bottom
        shift: [0, -u - 4]
      columns:
        tucky:
        reachy.key:
          spread: 21
          splay: -15
          height: 1.5u - 1
          tags: {cap_1u: $unset, cap_1_5u: true}
outlines:
  one_unit:
    - what: rectangle
      where: cap_1u
      size: 14
  big_thumb:
    - what: rectangle
      where: [[thumb, cap_1_5u]]
      size: 14
  other_thumb:
    - what: rectangle
      where: [[thumb, -cap_1_5u]]
      size: 14
```

### Shapes

On the layout above (without tags), `rectangle` with `corner` / `bevel`, `circle`, and a `polygon` chain:

```yaml
outlines:
  shapes:
    - what: rectangle
      where: matrix_pinky_home
      size: [18, 14]
      corner: 2
    - what: rectangle
      where: matrix_ring_home
      size: 16
      bevel: 3
    - what: circle
      where: matrix_index_home
      radius: 7
    - what: polygon
      where: matrix_pinky_bottom
      points:
        - shift: [-7, -7]
        - shift: [14, 0]
        - shift: [-7, 14]
```

`path`: arcs and a line that give the 3x2 matrix smooth top and bottom edges (no `where`, so it is drawn once, where the keys are):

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
    - what: path
      segments:
        - type: arc
          points:
            - ref: matrix_pinky_home
              shift: [-9, 9]
            - ref: matrix_ring_home
              shift: [0, 11]
            - ref: matrix_index_home
              shift: [9, 9]
        - type: line
          points:
            - ref: matrix_index_bottom
              shift: [9, -9]
        - type: arc
          points:
            - ref: matrix_ring_bottom
              shift: [0, -15]
            - ref: matrix_pinky_bottom
              shift: [-9, -9]
```

`hull` around the edge keys of the layout (`extend: false` runs through key centers; a lower `concavity` also dips in between the pinky column and the thumbs):

```yaml
outlines:
  wrap:
    - what: hull
      points:
        - matrix_pinky_bottom
        - matrix_pinky_home
        - matrix_ring_home
        - matrix_index_home
        - matrix_index_bottom
        - thumbs_tucky
        - thumbs_reachy
  centers:
    - what: hull
      extend: false
      points:
        - matrix_pinky_bottom
        - matrix_pinky_home
        - matrix_ring_home
        - matrix_index_home
        - matrix_index_bottom
        - thumbs_tucky
        - thumbs_reachy
  tight:
    - what: hull
      concavity: 30
      points:
        - matrix_pinky_bottom
        - matrix_pinky_home
        - matrix_ring_home
        - matrix_index_home
        - matrix_index_bottom
        - thumbs_tucky
        - thumbs_reachy
```

`svg` (inline path data; on a mirrored point `flipped` gets a backwards "L" while `as_drawn` keeps it with `resist: true`; `origin: [4, -6]` centers the 8x12 mm drawing on each point):

```yaml
points:
  zones.matrix:
  mirror: 10
outlines:
  flipped:
    - what: svg
      where: true
      paths: M 0 0 H 2 V 10 H 8 V 12 H 0 Z
      origin: [4, -6]
  as_drawn:
    - what: svg
      where: true
      paths: M 0 0 H 2 V 10 H 8 V 12 H 0 Z
      origin: [4, -6]
      resist: true
```

### Operations and mirroring

Combining the same bound block (`_keys`, from `where: /matrix_/` squares with `bound: true`) with a second shape once per `operation`; `stack` keeps the six smaller squares as separate shapes on top of the block:

```yaml
outlines:
  _keys:
    - what: rectangle
      where: /matrix_/
      size: 18
      bound: true
  add:
    - _keys
    - what: circle
      where: matrix_ring_home
      radius: 16
  subtract:
    - _keys
    - what: circle
      where: matrix_ring_home
      radius: 6
      operation: subtract
  intersect:
    - _keys
    - what: circle
      where: matrix_ring_home
      radius: 24
      operation: intersect
  stack:
    - _keys
    - what: rectangle
      where: /matrix_/
      size: 14
      operation: stack
```

`asym` chooses which half of a mirrored board gets a shape (the layout above plus `mirror: {ref: matrix_index_bottom, distance: 4u}`):

```yaml
outlines:
  source:                     # original half only (default)
    - what: circle
      where: matrix_pinky_home
      radius: 5
      asym: source
  clone:                      # mirrored half only
    - what: circle
      where: matrix_pinky_home
      radius: 5
      asym: clone
  both:                       # one on each half
    - what: circle
      where: matrix_pinky_home
      radius: 5
      asym: both
```

### Library outlines and building a PCB outline

On the layout above, step by step: `controller`, a scaled `ergogen_logo` placed on a key, `joined` with filler rectangles, an `expand`, and finally a `fillet`:

```yaml
outlines:
  _keys:
    - what: rectangle
      where: true
      size: 18
      bound: true
  controller:
    - what: rectangle
      where: matrix_index_home
      size: [18, 33]
      adjust.shift: [9 + 3 + 0.5 sx, 9 - 0.5 sy]
  _logo:
    - what: ergogen_logo
      scale: 0.8
  logo:
    - what: outline
      name: _logo
      where: thumbs_tucky
      adjust.shift: [-u, 0]
  joined:
    - what: outline
      name: _keys
    - what: outline
      name: controller
    - what: rectangle
      where: matrix_index_home
      size: [18, 12]
      adjust.shift: [9 + 3 + 0.5 sx, 9 - 33 - 0.5 sy]
    - what: rectangle
      where: thumbs_tucky
      size: [20, 18]
      adjust.shift: [-u, 0]
  expanded:
    - what: outline
      name: joined
      expand: 3
  pcb:
    - what: outline
      name: expanded
      fillet: 1.5
```

## Options / Props

### Common part attributes

| Name | Type | Description |
|------|------|-------------|
| `what` | string | Shape: `rectangle`, `circle`, `polygon`, `outline` (default, so a part with only a `name` reuses an existing outline), `path`, `hull`, `svg`, a built-in library outline name, or an outline from a bundle. |
| `where` | filter / anchor | Point(s) at which to place the shape (see Filters). |
| `operation` | string | `add` (union, default), `subtract`, `intersect`, `stack` (draws the part on top of the result without merging; a cheaper `subtract` in some cases, mostly for debugging). |
| `bound` | boolean | `true` adds the binding rectangles (from `bind` / `autobind`) to each relevant side of each shape and unions the results. Default `false`. |
| `asym` | string | How `where` treats mirrored points: `source` (default, points as matched), `clone` (mirror images; if both halves of a pair match, only the source half is cloned), `both`. For an anchor filter the mirror check is strict (error if the mirror image does not exist); for regular filters it is permissive. |
| `adjust` | anchor | Relative anchor evaluated once per matched point, starting from that point (a shift follows each point's rotation); places shapes below or next to points. |
| `scale` | number | Multiplies the size of the whole outline built so far, earlier parts included (default `1`). Scales about `[0, 0]`, so shapes away from it move as well. |
| `expand` | number | Grows the outline by mm after any `scale` (negative shrinks), drawing a new boundary. |
| `joints` | number / string | Joint treatment for `expand`: `0`/`round`, `1`/`pointy`, `2`/`beveled`. |
| `fillet` | number | Corner rounding radius (default `0`), applied last, after `scale` and `expand`. |

### Filters (`where`)

| Value | Behavior |
|-------|----------|
| undefined | Default origin `[0, 0, 0°]` |
| `true` / `false` | All points / no points |
| string | Exact match against name and `tags`; `/regex/flags` for pattern matching; `-` prefix negates |
| object, or array containing an object | Parsed as an anchor, returning a single point |
| array with no objects | Complex filter: odd nesting levels are OR, even levels are AND (`[a, b]` is a OR b; `[[a, b]]` is a AND b) |
| `attributes operator value` | Full form, space-separated: `meta.name,meta.tags ~ something` (what a plain `something` means); attributes are dotted paths separated by commas only; only the similarity operator `~` exists |

### Shapes

| Shape | Attributes | Units introduced |
|-------|------------|------------------|
| `rectangle` | `size` (number or `[x, y]`, mandatory), `bevel` (default 0), `corner` (default 0). `size` is the final size, so `bevel` / `corner` are subtracted from it; an error if too small. Corner radii apply after beveling | `sx`, `sy` (width, height) |
| `circle` | `radius` (mandatory) | `r` |
| `polygon` | `points` (mandatory array of anchors; a missing `ref` means the previous point, the first starts at `[0, 0, 0°]`; the shape closes automatically; on mirrored points each vertex's `shift` flips horizontally unless the vertex has `resist: true`) | |
| `outline` | `name` (mandatory, must come earlier in the config), `origin` (anchor: which point of the existing outline lands on each point; unlike `adjust`, which moves it afterwards) | |
| `path` | `segments` (mandatory), each with `type` and `points` (anchors; chain like polygon points, each later segment starts where the previous ends); `bezier` also takes `accuracy`. Closed with a straight line if the last point does not land on the first | |
| `hull` | `points` (mandatory anchors, chained like polygon), `concavity` (default `50`: tries to dig inward along edges at least that many mm long; at or below the key size `18` it can cut into keys), `extend` (default `true`: wraps each key at its full `width` x `height`, adds points along sides longer than 18 mm), `symmetric` (default `true`: the hull depends only on relative positions, so mirrored points give a mirrored hull) | |
| `svg` | `paths` (mandatory: one string or a list of `d` data strings; every path must be closed; a list is merged into one shape, sub-paths of one string stay as drawn so holes can be cut; 1 unit = 1 mm), `origin` (default `[0, 0]`; y has the opposite sign of SVG's y axis), `flip_horizontally`, `flip_vertically` (default `false`), `resist` (default `false`: flips left to right on mirrored points; `true` keeps it as drawn), `accuracy` (positive mm distance for Bézier / elliptical arc fit; scales with curve size by default) | |

`path` segment types:

| `type` | Points (first segment) | Points (later segment) | Draws |
|--------|------------------------|------------------------|-------|
| `line` | 2 or more | 1 or more | straight lines through the points |
| `arc` | 3 | 2 | an arc from the start through the middle point to the end |
| `s_curve` | 2 | 1 | an S-shaped curve between two points that differ in both x and y |
| `bezier` | 3 or 4 | 2 or 3 | a Bézier curve from start to end, bending toward the points between |

### Library outlines

Parts can place outlines of common keyboard components by name in `what`. They take the same options as an `svg` part, apart from `paths`. Names in v4.3.0 (one file each in `src/outlines/`):

| Name | Name | Name |
|------|------|------|
| `alps` | `choc_hotswap_socket` | `choc_v1` |
| `choc_v2` | `debug` | `ergogen_logo` |
| `jstph` | `mx` | `mx_hotswap_socket` |
| `oled` | `promicro` | `rgb` |
| `rotary` | `scrollwheel` | `trrs` |

### Syntactic sugar

| Shorthand | Equivalent |
|-----------|------------|
| `+name` or `name` | add an existing outline (a part with `what: outline`, `name`, no `where`) |
| `-name` | `subtract` |
| `~name` | `intersect` |
| `^name` | `stack` |
| `expand: 3]` | `expand: 3` with `joints: beveled` (`)` round, `>` pointy, `]` beveled) |

## Notes

- **Binding**: `bind` is a key-level attribute (see Points): a number (all directions), `[x, y]`, or `[top, right, bottom, left]`, CSS-like. `autobind` (default `10` mm) works out directions from the key's place in its column and the neighboring columns: a key binds up / down if a key sits above / below it, and sideways towards a neighboring column (the ones declared right before and after) when its `y` falls within that column's range. It compares `y` on the finished board but grows along each key's own sides, so in rotated zones or splayed columns keys can grow on the wrong sides or not at all. Only columns within one zone are compared (a mirrored zone counts as its own), so a separate thumb zone or the two halves of a mirrored board will not autobind to each other; use explicit `bind` there. Autobinding fills only the directions `bind` leaves at `-1`; set `autobind: 0` to turn it off for a key.
- **Filters**: tags merge position by position when arrays (`[cap_1_5u]` in a zone tagged `[thumb, cap_1u]` gives `[cap_1_5u, cap_1u]`, `thumb` is gone); objects merge key by key (`cap_1u: $unset` removes, `cap_1_5u: true` adds; a bare `cap_1_5u:` is dropped while merging; filters ignore values, so `cap_1u: false` removes nothing). A `where` anchor-like array must contain an object at some depth.
- Full-form filters: a space that slips into the attribute list, or is missing around `~` (`meta.row~home`), makes Ergogen read the whole string as one plain name or tag, matching nothing without an error. Values are compared as text after units are worked out (`stagger: u` matches `meta.stagger ~ 19`, not `~ u`); units in custom fields are not worked out. A value starting with `-` is always negation (`meta.splay ~ -15` selects keys whose splay is not `15`; use a regex such as `/-15/` for negative numbers). With several attributes a filter matches if any match; a negated filter matches only if none do.
- Parts may be an array or an object (useful with inheritance); operations run in order. A name starting with `_` makes an outline "private": usable by other outlines and cases, but only written to the output in debug mode (`-d`).
- Fillet: a corner stays sharp if an edge has too little length left (keep the radius under half the length of a short edge); filleting again with a smaller radius is safe. To round, scale, or expand just one part, build it in its own (private) outline first.
- `hull` points and `polygon` points chain with an omitted `ref` meaning the previous point. `path` point counts per segment: see the table above; an `s_curve` cannot have both points on the same X or the same Y coordinate.
- Shape-specific units (`sx`, `sy`, `r`) can be used in `adjust` (`adjust.shift: [.5 sx, 0]`).
- Library outlines line up with the built-in footprint of the same name when sharing a `where`; on a mirrored point the outline flips and the footprint does not, so set `resist: true` to keep them aligned. `ergogen_logo` is 15 mm wide.
- **Outlines from a bundle**: `.svg` files in a bundle's `outlines/` folder are placed by name like a built-in shape (name = path without extension) and take the same options as an `svg` part, apart from `paths`. Ergogen reads the `d` data of each `<path>` as millimeters; export with the document size in millimeters and every object converted to a path. It ignores whether a path is visible (paths in a hidden layer come along), and reads every SVG file while loading the bundle, so an unreadable file stops the run even if no part places it. JavaScript outlines (`.js`) only flip on mirrored points if their code does so; see `../formats/extending.md`.
- `what` accepts any key of the outline registry at v4.3.0 (`rectangle`, `circle`, `polygon`, `outline`, `path`, `hull`, `svg`, plus the library names); injected outlines extend or override that registry (`ergogen.inject('outline', name, fn)`).
- Changed since v4.2.1: `what: svg` and the library outlines, the `svg` options (`resist`, `accuracy`, `flip_*`), `hull.symmetric`, and the registry-based `what` check are new in 4.3.0 (v4.2.1 knew only the six basic shapes); `asym: clone` no longer clones both halves of a pair that the filter matched twice.
- Source: https://docs.ergogen.xyz/outlines (ergogen-docs commit `00c7367`, fetched 2026-12-10)
- Source: https://github.com/ergogen/ergogen/blob/v4.3.0/src/outlines.js (tag `v4.3.0`, commit `a154acd`; `hull` options, `svg` registry entry, library outline index confirmed). SVG options confirmed in `src/svg.js` (`accuracy`, `flip_horizontally`, `flip_vertically`, `origin`, `resist`).

## Related

- [Points](./points.md)
- [Cases](./cases.md)
- [PCBs](./pcbs.md)
- [Extending Ergogen](../formats/extending.md)
