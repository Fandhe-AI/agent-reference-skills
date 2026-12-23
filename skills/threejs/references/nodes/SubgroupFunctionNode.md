# SubgroupFunctionNode

Represents a set of built-in WGSL shader functions that synchronously execute an operation across a subgroup (or "warp") of compute or fragment shader invocations within a workgroup. They typically execute an operation using data from all active invocations in the subgroup, then broadcast the result to all active invocations. In other graphics APIs these are called wave intrinsics (DirectX/HLSL) or warp intrinsics (CUDA).

## Signature / Usage

```js
class SubgroupFunctionNode extends Node {
	constructor( method, aNode = null, bNode = null ) {}
}
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `method` | `string` | — | The subgroup/wave intrinsic method to construct |
| `aNode` | `Node` | `null` | The method's first argument |
| `bNode` | `Node<uint\|int>` | `null` | The method's second argument |

## Notes

- Source: https://threejs.org/docs/pages/SubgroupFunctionNode.html (three.js r188, `src/nodes/gpgpu/SubgroupFunctionNode.js`; JSDoc from tag r188 / commit ef8cc64)
- Migration (r186 → r187): extends `Node` instead of `TempNode`; `TempNode` is deprecated in r187 ("Extend Node instead").

## Related

- [ComputeBuiltinNode](./ComputeBuiltinNode.md)
- [WorkgroupInfoNode](./WorkgroupInfoNode.md)
