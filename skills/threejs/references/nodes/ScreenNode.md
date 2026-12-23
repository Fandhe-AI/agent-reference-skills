# ScreenNode

**Removed in r188** (PR https://github.com/mrdoob/three.js/pull/35445). The `ScreenNode` class is no longer exported and its docs page is gone. Kept here as a legacy page for code written against r187 or earlier; use the TSL objects `screenUV`, `screenSize`, `screenCoordinate`, `screenDPR`, `viewport`, `viewportSize`, `viewportCoordinate` and `viewportUV` instead (see [TSL](./TSL.md)).

Provided a collection of screen related metrics. Depending on `scope`, the node represented resolution or viewport data as well as fragment or uv coordinates.

## Signature / Usage

```js
class ScreenNode extends Node {
	constructor( scope ) {}
}
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `scope` | `'coordinate' \| 'viewport' \| 'size' \| 'uv'` | Selects the metric the node represents |
| `isViewportNode` | `boolean` (readonly) | Type-testing flag, `true` |

Scopes:

- `ScreenNode.COORDINATE`: window-relative coordinates of the current fragment according to WebGPU standards.
- `ScreenNode.VIEWPORT`: the current viewport as a four-dimensional vector.
- `ScreenNode.SIZE`: the dimensions of the current bound framebuffer.
- `ScreenNode.UV`: normalized coordinates.

## Methods

| Method | Returns | Description |
|--------|---------|-------------|
| `generateNodeType()` | `'vec2' \| 'vec4'` | Overridden since the node type depends on the scope |
| `update(frame)` | `void` | Retrieves viewport and size information from the current renderer |

## Notes

- Migration (r187 → r188): import the TSL objects above (from `three/tsl`) instead of referencing the `ScreenNode` class or its scope constants (https://github.com/mrdoob/three.js/pull/35445).
- The sections above describe the class as documented at r186.
- Source: https://github.com/mrdoob/three.js/blob/r188/src/nodes/display/ScreenNode.js (three.js r188, commit ef8cc64; only the TSL objects are exported)

## Related

- [ViewportTextureNode](./ViewportTextureNode.md)
