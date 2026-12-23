# Texture3DNode

A uniform node that represents a 3D texture.

## Signature / Usage

```js
class Texture3DNode extends TextureNode {
	constructor( value, uvNode = null, levelNode = null ) {}
}
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `value` | `Data3DTexture` | — | The 3D texture |
| `uvNode` | `Node<vec3>` | `null` | The uv node |
| `updateMatrix` | `boolean` (readonly) | `false` | Always `false`: 3D texture coordinates do not use the 2D UV matrix |
| `levelNode` | `Node<int>` | `null` | The level node |
| `isTexture3DNode` | `boolean` (readonly) | `true` | Type-testing flag |

## Methods

| Method | Returns | Description |
|--------|---------|-------------|
| `generateOffset(builder, offsetNode)` | `string` | Generates the offset code snippet |
| `generateUV(builder, uvNode)` | `string` | Generates the uv code snippet |
| `getDefaultUV()` | `Node<vec3>` | Default uv node; three-dimensional for 3D textures |
| `getInputType(builder)` | `string` | Fixed value `'texture3D'` |
| `normal(uvNode)` | `Node<vec3>` | Normal for the given uv: the slope/gradient of scalar data inside the 3D texture, not a geometric normal |

## Notes

- Source: https://threejs.org/docs/pages/Texture3DNode.html (three.js r188, `src/nodes/accessors/Texture3DNode.js`; JSDoc from tag r188 / commit ef8cc64)
- Migration (r187 → r188): `updateMatrix` is a read-only `false` (https://github.com/mrdoob/three.js/pull/35669).

## Related

- [TextureNode](./TextureNode.md)
- [StorageTexture3DNode](./StorageTexture3DNode.md)
