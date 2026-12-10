# Units

The `units` section defines named numeric variables (usable as math formulas) throughout the rest of the config. Built-in units cover standard MX and Choc key spacings.

## Signature / Usage

```yaml
units:
  # override or extend built-in units
  a: cy - 7   # 10
  b: a * 1.5  # 15
```

## Options / Props

### Built-in Units

| Name | Value (mm) | Description |
|------|-----------|-------------|
| `U` | 19.05 | MX spacing (exact) |
| `u` | 19 | MX spacing (rounded) |
| `cx` | 18 | Choc X spacing |
| `cy` | 17 | Choc Y spacing |

### Internal Default Variables

These variables set default values for key-level attributes and can be overridden in `units`:

| Name | Default | Description |
|------|---------|-------------|
| `$default_stagger` | 0 | Default column stagger |
| `$default_spread` | `u` | Default column spread |
| `$default_splay` | 0 | Default column splay angle |
| `$default_height` | `u-1` | Default key height |
| `$default_width` | `u-1` | Default key width |
| `$default_padding` | `u` | Default row padding |
| `$default_autobind` | 10 | Default autobind reach |

### Functions

Formulas are mathjs expressions (https://mathjs.org/docs/reference/functions.html), so they can use its functions such as `sqrt` or `max`. Trigonometry uses radians: `sin(90)` gives `0.894`, `sin(90 deg)` gives `1`.

Ergogen adds two triangle solvers, usable in any formula (a unit, an anchor, an outline field). Angles are in degrees, going in and coming out.

| Function | Description |
|----------|-------------|
| `triangle_sss(opposite_side, side, other_side)` | Takes the three sides of a triangle, returns the angle opposite the first one. `triangle_sss(3, 4, 5)` is about `36.87` |
| `triangle_asa(opposite_angle, side, other_angle)` | Takes two angles and the `side` between them, returns the length of the side opposite the first angle. `triangle_asa(30, 10, 60)` is `5` |

Example: the `splay` between thumb keys 21 mm apart on an 80 mm radius pivot (about `15.08`):

```yaml
units:
  pitch: 21
  radius: 80
  # splay between thumb keys 21 mm apart on an 80 mm radius
  step: triangle_sss(pitch, radius, radius)
points:
  zones:
    thumb:
      key:
        # pivot each key around a point one radius below it
        spread: 0
        origin: [0, -radius]
      columns:
        inner:
        home.key.splay: -step
        outer.key.splay: -step
```

Both functions take exactly three positive, finite numbers; otherwise (or if they cannot form a triangle) Ergogen stops with an error. Inside a YAML flow array (`[...]`), quote formulas that contain commas: `shift: ["triangle_asa(75, 30, 75)", 0]`.

## Notes

- Every value in `units` is evaluated as a math formula (see preprocessing), e.g. `double: 2 u`.
- The alias `variables` works the same way; if the same name appears in both, the value in `variables` wins.
- Ergogen works through units top to bottom: predefined ones first, then yours in the order written. A formula can only use names that come before it. Overriding a predefined unit keeps it in its original place, so everything computed from it picks up the new value.
- `U` (uppercase) and `u` (lowercase) are distinct: 19.05 vs 19.
- To see resolved values, run with `-d` and open `points/units.yaml` in the output folder.
- Four internal variables are built on `u`, so `u: 20` alone also turns `$default_spread` and `$default_padding` into `20`, and `$default_height` and `$default_width` into `19`. They are worked out before your own units, so a default cannot use one of yours: to space columns by your own `kx`, set `points.key.spread: kx` instead.
- Example: Choc spacing for the whole board by overriding the defaults; the resolved units then show `$default_spread: 18`, `$default_height: 16`, `$default_width: 17`, `$default_padding: 17`:

```yaml
units:
  $default_spread: cx
  $default_padding: cy
  $default_width: cx - 1
  $default_height: cy - 1
points.zones.matrix:
  columns:
    pinky:
    ring:
    middle:
  rows:
    bottom:
    home:
```

- Source: https://docs.ergogen.xyz/units (ergogen-docs commit `00c7367`, fetched 2026-12-10)

## Related

- [Points](./points.md)
