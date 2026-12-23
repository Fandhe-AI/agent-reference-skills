# VarNode

Represents shader variables as nodes. Variables are created from existing nodes.

## Signature / Usage

```js
const depth = sampleDepth( uvNode ).toVar( 'depth' );
```

```js
class VarNode extends Node {
	constructor( node, name = null, readOnly = false, addressSpace = null ) {}
}
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `node` | `Node` | — | The node for which a variable should be created |
| `name` | `string` | `null` | Variable name in the shader; auto-generated if not defined |
| `readOnly` | `boolean` | `false` | The read-only flag |
| `addressSpace` | `'private'` | `null` | A `'private'` variable is declared in module scope; by default the node system decides where it is declared |
| `global` | `boolean` | `true` | Overrides `Node#global` |
| `assignable` | `boolean` | `false` | Whether this node can be generated as an expression until it is assigned, at which point it is declared as a variable |
| `parents` | `boolean` | `true` | Indicates this node requires parents (overrides `Node#parents`) |
| `isVarNode` | `boolean` (readonly) | `true` | Type-testing flag |

## Methods

| Method | Returns | Description |
|--------|---------|-------------|
| `getAssignable()` | `boolean` | Returns the assignable flag |
| `setAssignable(value)` | `VarNode` | Sets the assignable flag: an assignable node is generated as an expression until it is assigned, then declared as a variable |

## Notes

- Source: https://threejs.org/docs/pages/VarNode.html (three.js r188, `src/nodes/core/VarNode.js`; JSDoc from tag r188 / commit ef8cc64)
- Migration (r186 → r187): `intent` / `getIntent()` / `isIntent()` / `setIntent()`, the `VarIntent()` TSL function and the `toVarIntent()` chaining method were removed; use `assignable` / `getAssignable()` / `setAssignable()` (https://github.com/mrdoob/three.js/pull/34815).
- Migration (r187 → r188): added `addressSpace` (also accepted by `toVar()`); only `'private'` is supported (https://github.com/mrdoob/three.js/pull/35934).

## Related

- [PropertyNode](./PropertyNode.md)
- [VaryingNode](./VaryingNode.md)
