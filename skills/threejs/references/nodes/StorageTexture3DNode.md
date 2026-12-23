# StorageTexture3DNode

A special texture node used to write data into a 3D storage texture with a compute shader.

## Signature / Usage

```js
class StorageTexture3DNode extends StorageTextureNode {
	constructor( value, uvNode, storeNode = null ) {}
}
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `value` | `Storage3DTexture` | — | The 3D storage texture |
| `uvNode` | `Node<uvec3>` | — | Integer texel coordinates (not normalized UVs) |
| `storeNode` | `Node` | `null` | The value node to store in the texture |
| `isStorageTexture3DNode` | `boolean` (readonly) | `true` | Type-testing flag |

## Methods

| Method | Returns | Description |
|--------|---------|-------------|
| `generateOffset(builder, offsetNode)` | `string` | Generates the offset code snippet |
| `generateUV(builder, uvNode)` | `string` | Generates the uv code snippet |
| `getDefaultUV()` | `Node<vec3>` | Default uv node; three-dimensional for 3D textures |

## Notes

- Source: https://threejs.org/docs/pages/StorageTexture3DNode.html (three.js r188, `src/nodes/accessors/StorageTexture3DNode.js`; JSDoc from tag r188 / commit ef8cc64)
- Inheritance: ... > TextureNode > StorageTextureNode > StorageTexture3DNode.
- `updateMatrix` is always `false` (inherited from `StorageTextureNode`).
- Migration (r187 → r188): coordinates are integer texels (`uvec3`) and the `setUpdateMatrix()` override was removed (https://github.com/mrdoob/three.js/pull/35669).

## Related

- [StorageTextureNode](./StorageTextureNode.md)
- [Texture3DNode](./Texture3DNode.md)
