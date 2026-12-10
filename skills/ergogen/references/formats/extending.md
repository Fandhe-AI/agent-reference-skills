# Extending Ergogen

Custom outlines, footprints, and PCB templates written in JavaScript, shipped in a bundle (or injected from your own JavaScript), without modifying Ergogen.

## Signature / Usage

Each one is a `.js` file in the `outlines/`, `footprints/`, or `templates/` folder of a bundle; the config uses it by name.

### Outlines

An outline exports a function that builds the shape with MakerJS. Saved as `outlines/oval.js`, this places a 24 by 12 mm ellipse on each point of a part with `what: oval` and `radius: [12, 6]`:

```js
const makerjs = require('makerjs')

module.exports = (config, name, points, outlines, units) => {
    // config holds only the part's own keys, such as radius
    const [rx, ry] = config.radius || [10, 5]
    return [point => {
        // draw around [0, 0]; Ergogen turns and moves it onto the point
        const model = new makerjs.models.Ellipse(rx, ry)
        const bbox = makerjs.measure.modelExtents(model)
        return [model, {low: bbox.low, high: bbox.high}]
    }, units]
}
```

### Footprints

An "Ergogen-ized" raw KiCad footprint: `params` (names with defaults; the default also fixes the param's type) plus a `body` function returning the KiCad module string.

```js
module.exports = {
  params: {
    designator: '_', // the only semi-required param, for naming components on the PCB
    // and now any other param names, with default values supplied
    // note that the default value also tells Ergogen the param's type
    bool_param: true,
    string_param: 'default',
    number_param: 42,
    array_param: ['a', 'b', 'c'], // regular array
    object_param: {a: 1, b: 2, c: 3}, // regular object
    required_net: undefined, // no default, so the config has to supply this net
    // Ergogen reads an object with just type and value as an explicit parameter definition
    // use this form for any anchor and for a net with a default
    net_param: {type: 'net', value: 'GND'},
    anchor_param: {type: 'anchor', value: 'existing_point_name'} // the body gets it with y flipped for KiCad
  },
  body: parsed_params => {
    // any procedural code returning "filled out" KiCad footprint
    return `
      (module something (layer something)
        ${parsed_params.at}
        // bla bla bla
        ${parsed_params.any_other_param}
        // bla bla bla
      )
    `
  }
}
```

### PCB templates

```js
module.exports = {
  // convert MakerJS shapes into KiCad shapes
  convert_outline: (model, layer) => {
    // ...
  },
  // create the final KiCad PCB from the precomputed parts
  body: parts => {
    // ...
  }
}
```

### Injection

When calling Ergogen from your own JavaScript instead of the CLI, register outlines, footprints, and templates without a bundle (before the `ergogen.process()` call that runs the config):

```js
const ergogen = require('ergogen')

ergogen.inject('outline', 'oval', require('./outlines/oval'))
ergogen.inject('footprint', 'my/switch', require('./footprints/my/switch'))
ergogen.inject('template', 'my_template', require('./templates/my_template'))
```

## Options / Props

### Outline function

| Item | Description |
|------|-------------|
| Outer function `(config, name, points, outlines, units)` | Called once per part. `config` holds only the part's own keys (such as `radius`). Returns `[innerFunction, units]` |
| Inner function `point => [model, {low, high}]` | Called for each point the part's `where` selects. Draw around `[0, 0]`; Ergogen turns and moves it onto the point. The bounding box tells `bound` where the edges are |

### Footprint `body` argument (`parsed_params`)

| Name | Description |
|------|-------------|
| *(declared params)* | Parsed, potentially user-overridden values. `net` params are objects with `name`, `index`, and `str` (`(net ${index} "${name}")`, also the default string form); `anchor` params are points with `x` / `y` / `r` plus `meta` |
| `ref` | Designator plus running number (the fourth diode is `D4` if the designator is `D`) |
| `ref_hide` | `hide` when `pcbs.<pcb_name>.references` is `false` (default), empty when `true`. Put it in the `fp_text reference` line right after the layer |
| `x` / `y` / `r` / `rot` | Point position and rotation as numbers, `y` already flipped for KiCad's downward Y axis. `rot` is a deprecated synonym for `r` |
| `xy` | `${x} ${y}` |
| `at` | `(at ${x} ${y} ${r})` |
| `point` | Full point used for placement after `adjust`: `x`, `y`, `r`, `meta` (`meta.name`, `meta.mirrored`). Its `y` has the opposite sign from the flipped `y` above |
| `isxy(x, y)` / `iaxy(x, y)` | Internal (inside the module) symmetric / asymmetric offsets. Symmetric inverts x on mirrored points |
| `esxy(x, y)` / `eaxy(x, y)` | External (outside the module: traces, vias, whole-PCB elements) symmetric / asymmetric offsets, with the module's shift and rotation context applied |
| `local_net(suffix)` | Net local to each footprint instance, named `<ref>_<suffix>` (`D1_trace`, `D2_trace`, ...) |

The four `[i/e][s/a]xy` helpers return an object with `x` / `y` and `str` (`${x} ${y}`, also the default string form).

### Template `body` argument (`parts`)

| Name | Description |
|------|-------------|
| `name` | PCB name from the config |
| `version` | From the `meta` block |
| `author` | From the `meta` block |
| `nets` | Every net on the PCB (same objects footprints get), starting with the empty net `""` at index `0` |
| `footprints` | Every precomputed footprint in final text form |
| `outlines` | `{name: text, ...}` of shapes precomputed via `convert_outline` |
| `custom` | Any other parameters set in `pcbs.<pcb_name>.params` |

## Notes

- Ergogen calls the outer outline function once per part, then the inner one per selected point. Unlike an SVG outline, a JavaScript shape does not flip on mirrored points by itself: check `point.meta.mirrored` and flip an asymmetric shape yourself.
- Only `designator` is shared among all footprint types (default `_`); it is a prefix that gets a number suffix to make each footprint's name unique. All other params are footprint-specific and optional.
- Use `isxy` / `iaxy` for a footprint's own pads and silkscreen inside `(module ...)` / `(footprint ...)`; use `esxy` / `eaxy` for whole-PCB elements (copper traces, vias) written outside the footprint's coordinate system, which KiCad reads in board coordinates. `iaxy` needs no function strictly speaking (hardcoded values inside a module behave the same); it exists to complete the pattern.
- `convert_outline(model, layer)` returns the shape as text in the PCB's language. Ergogen's outlines consist of MakerJS `line`, `arc`, and `circle` paths (fillets and other curves arrive as arcs), so those are the three path types to handle.
- When writing a footprint or template, start from an existing one: https://github.com/ergogen/ergogen/tree/v4.3.0/src/footprints and https://github.com/ergogen/ergogen/tree/v4.3.0/src/templates.
- In bundled JavaScript, `require()` can load only `makerjs` and the engine's own `package.json`. Bundle layout and naming rules: see `file-formats.md`.
- `ergogen.inject(type, name, value)`: `type` is `'outline'`, `'footprint'`, or `'template'`; confirmed in `src/ergogen.js` at tag `v4.3.0` (an unknown type throws).
- The official page also contains a worked "Pads inside, traces outside" bundle (`footprints/coords.js` plus a config) demonstrating the four coordinate helpers with offset `(6, -4)`; see the Source page.
- Source: https://docs.ergogen.xyz/extending (ergogen-docs commit `00c7367`, fetched 2026-12-10)
- Source: https://github.com/ergogen/ergogen/blob/v4.3.0/src/ergogen.js (tag `v4.3.0`, commit `a154acd`)

## Related

- [File Formats](./file-formats.md)
- [Outlines](../sections/outlines.md)
- [PCBs](../sections/pcbs.md)
