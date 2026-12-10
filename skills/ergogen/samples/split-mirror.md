# Split Keyboard Mirror

Generate both halves of a split keyboard from a single-hand zone definition using `mirror`.

```yaml
points:
  zones:
    matrix:
      anchor:
        rotate: 5
      columns:
        pinky:
        ring:
          key:
            stagger: 12
            splay: -5
            origin: [-u/2, -u/2]
        middle:
          key:
            stagger: 5
        index:
          key:
            stagger: -6
        inner:
          key:
            stagger: -2
      rows:
        bottom:
        home:
        top:
      key:
        spread: u
        padding: u
  mirror:
    ref: matrix_inner_top
    distance: 250
```

## Notes

- `mirror.ref` specifies a reference point; `mirror.distance` is how far that point is from its mirror image, so the vertical axis lands at the point's x plus half the `distance` (the point's y does not matter)
- A numeric `mirror: <x>` (or a formula with units, such as `4u`) is the x coordinate of the axis itself
- Points mirrored from source get the prefix `mirror_` added to their names (e.g., `mirror_matrix_pinky_home`)
- `rotate: 5` at the zone anchor tilts the entire half; adjust for your desired tenting angle
- Omit `mirror` to produce only the source (left) half
