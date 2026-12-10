# Font

An immutable font resource, obtained from a host and assignable to view model font properties.

## Signature / Usage

```lua
function init(self: FontBinder, context: Context, viewModel: ViewModelInstance): boolean
  local myFont = context:font('myFont')
  viewModel.myFontProperty = myFont
  return true
end
```

## Options / Props

| Member | Description |
| --- | --- |
| `ascent` | Distance from the baseline to the top of the em box for a 1 point font, negative |
| `descent` | Distance from the baseline to the bottom of the em box for a 1 point font |
| `capHeight` | Baseline to the top of capital letters, negative |
| `xHeight` | Baseline to the top of lowercase letters, negative |
| `isItalic` | Whether the font is italic |
| `hasGlyph(codepoint: number) -> boolean` | Whether the font has a glyph for the unicode codepoint |
| `axisValue(tag: string) -> number` | Current value of a variable axis, by tag |
| `withOptions(axes: {[string]: number}?, features: {[string]: number}?) -> Font` | A new font at the given axis values and feature settings, e.g. `font:withOptions({ wght = 700 }, { liga = 0 })` |

## Notes

- Source: https://rive.app/docs/scripting/api-reference/text/font.md (fetched 2026-12-10)

- Retrieved similarly to other named assets via `context`, then assigned where a view model exposes a font property.

## Related

- [image.md](./image.md)
- [data-binding.md](./data-binding.md)
