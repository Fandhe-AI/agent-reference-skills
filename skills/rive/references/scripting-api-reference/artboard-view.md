# ArtboardView / NodeRef

`ArtboardView` is the artboard a script's object lives in (from `context:artboard()`) or a transition child's (from `TransitionChild.artboard`); the script does not own it. `NodeRef` is a node in the script's own artboard picked in the editor's inspector as an input.

## Signature / Usage

```lua
local artboard = context:artboard()
local hand = if artboard then artboard:node('Hand') else nil
if hand then
  hand.rotation = math.pi / 4
end
```

## Options / Props

### ArtboardView

| Member | Description |
| --- | --- |
| `width` / `height` | The artboard's width / height |
| `children` | The artboard's top level nodes |
| `bounds() -> (Vector, Vector)` | Bounding box of the artboard as minimum and maximum points |
| `node(name: string) -> NodeData?` | The node with this exported name, or nil when there is none |

### NodeRef

| Member | Description |
| --- | --- |
| `get() -> NodeData?` | The node, or nil when none is picked or it was deleted. The same node each call, so it can be kept; it reads empty once the scripted object is gone |

```lua
type Outline = {
  caster: Input<NodeRef>,
}

function draw(self: Outline, renderer: Renderer)
  local node = self.caster:get()
  if node then
    for _, child in node.children do
      local path = child:asPath()
    end
  end
end
```

## Notes

- A script can walk and move an `ArtboardView`'s nodes but not draw, advance or instance it. Once the object is gone, or the transition that lent it ends, it reads as empty and its nodes as the identity.
- `NodeRef`: a write made in `advance` shows the same frame; one made in `draw` shows from the next. A shape keeps its geometry in path children, so walk `children` to reach paths. Exporting the file keeps the reference.
- Distinct from [artboard-artboard.md](./artboard-artboard.md) (`Artboard`, an instance the script owns, draws and advances).
- Source: https://rive.app/docs/scripting/api-reference/artboards/artboard-view.md, https://rive.app/docs/scripting/api-reference/artboards/node-ref.md (fetched 2026-12-10)

## Related

- [artboard-node-data.md](./artboard-node-data.md)
- [artboard-artboard.md](./artboard-artboard.md)
- [interface-context.md](./interface-context.md)
- [script-inputs.md](./script-inputs.md)
