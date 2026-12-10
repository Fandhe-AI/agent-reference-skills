# RiveFile / BindableArtboard (scripting)

`RiveFile` is a Rive file decoded with `context:decodeFile`. `BindableArtboard` is an artboard that can be assigned to a view model artboard property.

## Signature / Usage

```lua
local game = file:artboard("Game")
if game then
  game.width = 400
  game.height = 300
  local data = game.data
  local finished = if data then data:getTrigger("finished") else nil
  if finished then
    finished:addListener(function()
      print("game over")
    end)
  end
  self.game = game
end
```

## Options / Props

### RiveFile

| Member | Description |
| --- | --- |
| `artboardNames` | Names of the file's artboards, in file order |
| `bindableArtboard(name: string?) -> BindableArtboard?` | The named artboard, or the default artboard when `name` is nil; nil when there is none |
| `artboard(name: string?) -> Artboard<ViewModel?>?` | A new instance of the named (or default) artboard for the script to own, advance, draw and forward input to; nil when there is none. Its default state machine runs on new instances of the artboard's view model (`data`) and of the file's global view models, never the script's own. It plays as part of the script's content from its first frame, with no Rive splash screen, and keeps the file loaded |

### BindableArtboard

| Member | Description |
| --- | --- |
| `name` | The artboard's name |
| `data` | The instance of the artboard's own view model that it is bound to, or nil when it has none. Changes show in the artboard. An artboard of the script's own file has none here: a host binds it to its own data |

## Notes

- A `BindableArtboard` comes from `context:decodeFile` (via `RiveFile:bindableArtboard`) or from `context:bindableArtboard` for the script's own file. Assign it to a view model artboard property (`ViewModel:getArtboard`) and whatever is bound to that property shows it.
- Only assets embedded in a decoded file load, and its scripts run only if Rive signed them (see [security.md](./security.md) for `decodeFile` and script fetch). `context:decodeFile` itself is not described on the Context page of the source; see the security page.
- Source: https://rive.app/docs/scripting/api-reference/interfaces/rive-file.md, https://rive.app/docs/scripting/api-reference/interfaces/bindable-artboard.md (fetched 2026-12-10)

## Related

- [interface-context.md](./interface-context.md)
- [interface-view-model.md](./interface-view-model.md)
- [security.md](./security.md)
