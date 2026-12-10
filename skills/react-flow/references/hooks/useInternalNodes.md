# useInternalNodes

Returns the internal node objects for the given node IDs. The component re-renders whenever any of the selected nodes changes. Plural counterpart of `useInternalNode`.

## Signature / Usage

```ts
useInternalNodes<NodeType extends Node = Node>(ids: readonly string[]): InternalNode<NodeType>[]
```

### Example

```tsx
import { useInternalNodes } from '@xyflow/react';

export default function () {
  const internalNodes = useInternalNodes(['node-1', 'node-2']);
  const absolutePosition = internalNodes[0].internals.positionAbsolute;

  return (
    <div>
      The absolute position of node-1 is at:
      <p>x: {absolutePosition.x}</p>
      <p>y: {absolutePosition.y}</p>
    </div>
  );
}
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `ids` | `readonly string[]` | IDs of the nodes to observe; an empty array returns no nodes |

### Returns

`InternalNode<NodeType>[]`

## Notes

- Accepts a generic type argument of a custom node type: `useInternalNodes<CustomNodeType>([...])`.
- Source: https://reactflow.dev/api-reference/hooks/use-internal-nodes (fetched 2026-12-10); https://github.com/xyflow/xyflow/blob/%40xyflow/react%4013.0.3/packages/react/CHANGELOG.md (13.0.0)

## Related

- [useInternalNode.md](./useInternalNode.md)
- [useNode.md](./useNode.md)
