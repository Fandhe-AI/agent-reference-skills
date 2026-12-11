# NodeData / NodeReadData

Node types representing a node within an [Artboard](./artboard-artboard.md)'s hierarchy: transform properties and parent-child relationships. `NodeData` is the writable transform-decompose form; `NodeReadData` is the general read/write node returned by `artboard:node(name)`.

## Signature / Usage

```lua
local node = self.instance:node('Root')
if node then
  local m = Mat2D.withTranslation(100, 100)
  node:decompose(m) -- updates position, rotation, scale from a world transform
end

-- NodeReadData fields
print(node.position.x, node.position.y, node.rotation, node.scaleX, node.scaleY)
local path = node:asPath()   -- PathData? if this node is a Path
local paint = node:asPaint() -- Paint? (path effect `update` only)
local min, max = node:worldBounds()
```

## Options / Props

| Member | Type | Description |
| --- | --- | --- |
| `children` | `{ NodeReadData }` | Child nodes (NodeData) |
| `parent` | `NodeReadData?` | Parent node, nil if at root |
| `decompose(worldTransform: Mat2D)` | — | Updates position, rotation, and scale from a world transform (NodeData) |
| `position` | `Vector` | Local position (NodeReadData) |
| `rotation` | `number` | Local rotation in radians |
| `scale` | `Vector` | Local scale |
| `x` / `y` | `number` | Local position components |
| `scaleX` / `scaleY` | `number` | Local scale components |
| `worldTransform` | read-only | World transform matrix (`xx, xy, yx, yy, tx, ty`) |
| `paint` | `Paint?` | The stroke or fill a path effect applies to, on the node its `update` receives; otherwise nil. Same as `asPaint()` |
| `asPath() -> PathData?` | — | This node as PathData, if it is a Path |
| `asPaint() -> Paint?` | — | The stroke or fill a path effect applies to, on the node its `update` receives; otherwise nil |
| `bounds() -> (Vector, Vector)` | — | The node's own box in its local space as minimum and maximum points (layout box, shape / path / image extent, text layout box, shown nested artboard); both zero for a node with no size such as a group or bone |
| `worldBounds() -> (Vector, Vector)` | — | The node's box in its artboard's space: `bounds` through the world transform, as the min and max points of the area it covers; a node with no size covers just its origin |

## Notes

- `paint` / `asPaint()` were "coming soon" in earlier docs; the current page describes them as returning the stroke or fill a path effect applies to.
- See [artboard-view.md](./artboard-view.md) for `ArtboardView` and `NodeRef`, which hand out `NodeData`.
- Source: https://rive.app/docs/scripting/api-reference/artboards/node-read-data.md (fetched 2026-12-10)

## Related

- [artboard-artboard.md](./artboard-artboard.md)
- [mat2d.md](./mat2d.md)
- [path.md](./path.md)
