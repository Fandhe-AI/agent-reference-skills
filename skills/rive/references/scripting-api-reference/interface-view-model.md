# ViewModel (interfaces.ViewModel)

Access to named properties used for data binding between application state and a Rive file. Returned by `context:viewModel()` / `context:rootViewModel()` (see [data-binding.md](./data-binding.md)).

## Signature / Usage

```lua
local vmi = context:viewModel()
if vmi then
  local score = vmi:getNumber('score')
  local nested = vmi:getViewModel('character')
  local list = vmi:getList('items')
end
```

## Options / Props

| Member | Description |
| --- | --- |
| `name` | View model name (coming soon) |
| `getNumber(name) -> Property?` | Numeric property |
| `getString(name) -> Property?` | String property |
| `getBoolean(name) -> Property?` | Boolean property |
| `getColor(name) -> Property?` | Color property |
| `getImage(name) -> Property?` | Image property |
| `getFont(name) -> Property?` | Font property |
| `getBlob(name) -> Property?` | Blob property |
| `getArtboard(name) -> Property<BindableArtboard?>?` | Artboard property: assign a `BindableArtboard` (from `context:bindableArtboard`, or `RiveFile:bindableArtboard` for another file's artboard) or nil to clear it. An artboard chosen in the editor reads back as nil |
| `getList(name) -> PropertyList?` | List property |
| `getViewModel(name) -> PropertyViewModel?` | Nested view model property |
| `getEnum(name) -> PropertyEnum?` | Enum property |
| `getTrigger(name) -> PropertyTrigger?` | Trigger property, fireable with `:fire()` |
| `instance(instanceName?) -> ViewModel` | Creates a new instance of the view model, optionally from a named template |
| `getIndex() -> number` | Index in the list that holds the view model, counting from 0. Needs a List Index property (`ViewModelPropertySymbolListIndex`) declared on the view model; without one every instance returns `-1`. Written as the list changes, so it is already right in the callback that pushed or moved the view model |

List properties (`getList`) return a `PropertyList`, which also has `removeAllOf(viewModel: ViewModel)`: removes every list entry that references the given view model instance (alongside `remove(viewModel)` and 1-based `removeAt(index)`). See interface-misc.md.

## Notes

- All getters return `nil` if the property isn't found — always guard with `if property then ... end`.
- This is `interfaces.ViewModel` (the read/write property-access object). It is distinct from `artboard-view-model.md` (`artboards.ViewModel`, constructing/attaching a VM instance to an Artboard input) and from `references/concepts/view-models.md` (the editor concept).

- Source: https://rive.app/docs/scripting/api-reference/interfaces/view-model.md (fetched 2026-12-10)

## Related

- [data-binding.md](./data-binding.md)
- [property.md](./property.md)
- [interface-misc.md](./interface-misc.md)
