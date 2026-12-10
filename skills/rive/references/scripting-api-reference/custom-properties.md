# Custom Properties

Tag objects on an artboard with named values that scripts read while drawing.

## Signature / Usage

```lua
-- In init: self.glow = artboard:propertyKey("glow")
-- Among objects with custom properties, draw only those tagged with a true `glow`.
-- Objects without custom properties still draw normally.
artboard:draw(renderer, function(context, drawable, renderer)
  if drawable:boolean(self.glow) then
    drawable:draw(renderer)
  end
end)
```

## Notes

- In the Editor: select one or more objects (shapes, images, text, component instances; layouts cannot have custom properties), click **+** in the **Custom Properties** section of the Inspector, choose a type (**Number**, **String**, **Boolean**, **Color**, **Trigger** or **Enum**), then name the property and set its value. With several objects selected the property is added to each.
- Scripts read custom properties only when drawing an artboard with a visitor: Rive hands each object that has custom properties to the visitor instead of drawing it, and the visitor decides whether to call `drawable:draw(renderer)` and under what renderer state. Objects without custom properties draw as usual.
- Get a `PropertyKey` once in `init` with `artboard:propertyKey`, then read values in the visitor with `number`, `string`, `boolean` or `color`; each returns `nil` when the object lacks the property.
- Member details are in [artboard-drawable.md](./artboard-drawable.md).
- Source: https://rive.app/docs/scripting/custom-properties.md (fetched 2026-12-10)

## Related

- [artboard-drawable.md](./artboard-drawable.md)
- [artboard-artboard.md](./artboard-artboard.md)
