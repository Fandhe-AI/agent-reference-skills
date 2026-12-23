# StorageBufferNode

Defines storage buffers for compute shader contexts: buffers are created, populated by compute shaders, and converted to attribute nodes for rendering. Extends `BufferNode`.

## Signature / Usage

```js
import { instancedArray } from 'three/tsl';

const positionBuffer = instancedArray( particleCount, 'vec3' ); // storage buffer node

const computeInit = Fn( () => {
	const position = positionBuffer.element( instanceIndex );
	position.x = 1;
	position.y = 1;
	position.z = 1;
} )().compute( particleCount );

const particleMaterial = new THREE.SpriteNodeMaterial();
particleMaterial.positionNode = positionBuffer.toAttribute();
renderer.computeAsync( computeInit );
```

```js
class StorageBufferNode extends BufferNode {
	constructor( value, bufferType = null ) {}
}
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `value` | `StorageBufferAttribute \| StorageInstancedBufferAttribute \| BufferAttribute` | — | The buffer data |
| `bufferType` | `string \| Struct` | `null` | Buffer type, e.g. `'vec3'` |
| `access` | `string` | `'readWrite'` | Buffer access mode |
| `isAtomic` | `boolean` | `false` | Whether the node is atomic |
| `isPBO` | `boolean` | `false` | Whether the node is a PBO (WebGL only) |
| `global` | `boolean` | `true` | Overrides `Node#global` |

## Methods

| Method | Returns | Description |
|--------|---------|-------------|
| `setAccess(value)` / `setAtomic(value)` / `setPBO(value)` | `StorageBufferNode` | Chainable configuration |
| `toAtomic()` / `toReadOnly()` | `StorageBufferNode` | Convenience access-mode helpers |

## Notes

- Typically created via the convenience functions `attributeArray()` or `instancedArray()` rather than the constructor directly.
- Convert to an attribute node with `.toAttribute()` before assigning to a material's `positionNode`/etc. for rendering.
- Source: https://threejs.org/docs/pages/StorageBufferNode.html (three.js r188, `src/nodes/accessors/StorageBufferNode.js`; JSDoc from tag r188 / commit ef8cc64)
- Migration (r186 → r187): TSL always treats struct storage buffers as arrays, even when they hold a single element. Replace direct member access such as `storage.get( 'member' )` with `storage.element( 0 ).get( 'member' )` when using `storage( buffer, StructType )` (https://github.com/mrdoob/three.js/pull/34807).
- The node type is inferred from the struct type if one is present; otherwise it follows the buffer attribute.
- Migration (r187 → r188): the `bufferCount` constructor argument and the class's own `element()` / `getHash()` were removed; element access uses the common node mechanism (https://github.com/mrdoob/three.js/pull/35656).

## Related

- [ComputeNode](./ComputeNode.md)
