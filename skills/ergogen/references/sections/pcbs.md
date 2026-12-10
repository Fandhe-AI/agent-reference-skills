# PCBs

The `pcbs` section places footprints at key positions, assigns nets, and adds an edge cut (or other markings) to produce un-routed KiCad PCB files (`.kicad_pcb`). Only the routing is left to do in KiCad (or an auto-router).

## Signature / Usage

```yaml
pcbs:
  <pcb_name>:
    outlines:
      - outline: <reference to existing outline> # required
        layer: <which KiCad layer to draw on> # default = Edge.Cuts
      ...
    footprints:
      - where: <filter> # same as for outlines
        asym: source | clone | both # same as for outlines, default = source
        adjust: <anchor> # same as for outlines
        what: <footprint to use> # required
        params: <param object for the footprint>
      ...
    references: <boolean, whether to show component references on the pcb> # default = false
    template: kicad5 | kicad8 | <bundled template name> # default = kicad5
    params: <anything, pcb-level custom parameters passed to the template>
```

`pcbs.<pcb_name>.outlines` and `pcbs.<pcb_name>.footprints` can each be an array or an object, just like outline or case parts.

Passing key-level attributes to a footprint through templating, so a single declaration places every key (custom `from_net` / `to_net` attributes assumed in the points section):

```yaml
pcbs.<pcb_name>.footprints:
  - where: true # everywhere
    what: mx # Cherry MX type switches
    params:
      from: "{{from_net}}" # double curly braces means templating...
      to: "{{to_net}}" # so, reading from the point's key-level attributes
```

A footprint's `params` can hold a `mirror` object whose values override the normal ones whenever the footprint lands on a mirrored point. A Pro Micro face up on the left and face down on the right (`asym: both` also places the footprint at the mirrored copy of the left `controller` point):

```yaml
points:
  zones.controller: # a single point for the left controller
  mirror: 50 # mirror axis at x = 50
pcbs.main.footprints:
  mcu:
    what: promicro
    where: controller
    asym: both
    params:
      orientation: up # face up on the left
      mirror:
        orientation: down # flipped face down on the right
```

A switch and a diode at every key of a small mirrored board plus a Pro Micro between the halves (`adjust` turns the controller 90° clockwise so the USB port faces the top edge; the diodes use the same points as the switches and are shifted 4.7 mm down; the right half gets its own column nets through `mirror`; both halves share the row nets):

```yaml
points:
  zones:
    matrix:
      columns:
        pinky:
        ring.key.stagger: 5
        index.key.stagger: 2
      rows:
        bottom:
        home:
  mirror:
    ref: matrix_index_bottom
    distance: 3u
outlines:
  _keys:
    - what: rectangle
      where: true
      size: 18
      bound: true
  _bridge:
    - what: rectangle
      where:
        aggregate.parts: [matrix_index_home, mirror_matrix_index_home]
      size: [3u, 36]
  board:
    - _keys
    - _bridge
pcbs:
  main:
    outlines:
      edge:
        outline: board
    footprints:
      keys:
        what: mx
        where: /matrix_/
        params:
          from: "{{colrow}}"
          to: "{{col.name}}"
          mirror:
            to: "mirror_{{col.name}}"
      diodes:
        what: diode
        where: /matrix_/
        adjust:
          shift: [0, -4.7]
        params:
          from: "{{colrow}}"
          to: "{{row}}"
      mcu:
        what: promicro
        where:
          aggregate.parts: [matrix_index_home, mirror_matrix_index_home]
        adjust:
          rotate: -90
        params:
          P21: pinky
          P20: ring
          P19: index
          P18: mirror_index
          P15: mirror_ring
          P14: mirror_pinky
          P16: bottom
          P10: home
```

## Options / Props

### Top-level PCB options

| Name | Type | Description |
|------|------|-------------|
| `outlines` | object / array | Edge cut and layer markings. |
| `footprints` | object / array | Footprint placement configurations. |
| `references` | boolean | Show (`true`) or hide (`false`, default) component references (`D1`, ...) on the silkscreen. |
| `template` | string | `kicad5` (default), `kicad8`, or the name of a bundled template. |
| `params` | any | PCB-level custom parameters passed to the template (`parts.custom`). |

### Outlines

| Name | Type | Description |
|------|------|-------------|
| `outline` | string | Reference to an existing (previously defined) outline. Required. |
| `layer` | string | KiCad layer to draw on (default `Edge.Cuts`); send marks to silk or user-defined layers by setting it. |

### Footprints

| Name | Type | Description |
|------|------|-------------|
| `what` | string | Footprint to instantiate: the basename of a built-in footprint file or a bundled footprint. Required. |
| `where` | filter / anchor | Point(s) at which to place the footprint (same as for outlines). `where: true` matches the mirrored points too, so one declaration fills both halves of a split board. |
| `asym` | string | Mirror treatment: `source` (default), `clone`, or `both`. |
| `adjust` | anchor | Additional positional offset relative to each placement point. |
| `params` | object | Footprint-specific parameters; see the footprint file's top comment or its `params` export. May contain a `mirror` object, merged onto the rest of `params` with the inheritance rules when the footprint lands on a mirrored point. |

Built-in footprints at v4.3.0 (basenames in `src/footprints/`): `alps`, `button`, `choc`, `chocmini`, `diode`, `jstph`, `jumper`, `mx`, `oled`, `omron`, `pad`, `promicro`, `rgb`, `rotary`, `scrollwheel`, `slider`, `trrs`, `via`.

### Footprint parameter types

Each parameter's default value in the footprint also sets its type.

| Type | Description |
|------|-------------|
| boolean / number / string / array / object | Passed through to the footprint. |
| net | Unique string naming an electrical net, indexed internally. Some (such as `from` and `to` on `mx` and `diode`) have no default, so the config has to set them. A net name that reads as a number (`"1"`, or the unit `u`) is rejected. |
| anchor | A point passed to the footprint, resolved starting from the footprint's own point (a `shift` without `ref` lands relative to the footprint). |

### Templating of parameters

Templates are filled in as text from each point's own attributes; the parameter type decides how the text is read:

| Type | Reading |
|------|---------|
| string / net | Kept as is. A template with an unknown name fills in as empty text (for a net: no net, so a typo like `{{form_net}}` leaves the pad unconnected without an error). |
| number | Evaluated like any number in the config (units and math: `2u`, `"{{width}} / 2"`). |
| boolean | `true` for the text `true` or anything evaluating to `1`; other evaluable text (`false`, `0`, empty) is `false`. |
| array / object / anchor | Read as YAML (`"[{{row}}, 2]"` becomes a list). |

Numbers, booleans, lists, and objects written directly (`10`, `true`, `[1, 2]`) skip templating and conversion; write a boolean as `true` / `false` and a number as the number itself, without quotes.

### Nets

| Field | Description |
|-------|-------------|
| `name` | Unique string identifier. |
| `index` | Numeric KiCad index (the empty net `""` is at index `0`). |
| `str` | Full representation: `(net ${index} "${name}")`. |

## Notes

- Generated `.kicad_pcb` files are **un-routed**: every pad knows which net it should connect to, but no traces are drawn. Routing is manual or via an auto-router.
- After placing outlines and footprints, Ergogen shows or hides references per `references`, fills the metadata (name from `<pcb_name>`; version and author from `meta.version` and `meta.author`, see Metadata), and pastes everything into the template.
- Footprint authoring (`parsed_params`: `ref`, `ref_hide`, `point`, `x` / `y` / `r`, `rot`, `xy`, `at`, `local_net`, and the `isxy` / `iaxy` / `esxy` / `eaxy` helpers) and the template `body(parts)` contract (`name`, `version`, `author`, `nets`, `footprints`, `outlines`, `custom`): see `../formats/extending.md`. Custom footprints and templates live in a bundle's `footprints/` and `templates/` folders (`templates/my_template.js` is selected with `template: my_template`).
- `kicad5` writes KiCad 5's format, `kicad8` KiCad 8's; the `kicad8` template also adds the run date and `generator_version` to the file.
- Matrix wiring background (official page links): https://komar.blog/posts/how-to-make-a-keyboard-the-matrix/ and https://www.dairequinlan.com/2020/12/the-keyboard-part-2-the-matrix/.
- Source: https://docs.ergogen.xyz/pcbs (ergogen-docs commit `00c7367`, fetched 2026-12-10)
- Source: https://github.com/ergogen/ergogen/blob/v4.3.0/src/pcbs.js (tag `v4.3.0`, commit `a154acd`; top-level options and defaults confirmed)

## Related

- [Metadata](./metadata.md)
- [Outlines](./outlines.md)
- [Points](./points.md)
- [Extending Ergogen](../formats/extending.md)
