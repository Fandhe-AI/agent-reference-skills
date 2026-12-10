# useNode

Returns the node with the given ID. The component re-renders whenever that node changes (selection, position, data, ...). New in v13.

## Signature / Usage

```ts
useNode<NodeType extends Node = Node>(id: string): NodeType | undefined
```

### Example

```tsx
import { useNode } from '@xyflow/react';

export default function ({ id }) {
  const node = useNode(id);

  return <div>The current node ID is {node?.id}</div>;
}
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `id` | `string` | ID of the node to return |

### Returns

`NodeType | undefined`

## Notes

- Accepts a generic type argument of a custom node type: `useNode<CustomNodeType>(id)`.
- v13: subscribing to one node (`useNode`) or one edge (`useEdge`) re-renders only when that element changes, which is the fine-grained alternative to `useNodes`.
- Source: https://reactflow.dev/api-reference/hooks/use-node (fetched 2026-12-10); https://github.com/xyflow/xyflow/blob/%40xyflow/react%4013.0.3/packages/react/CHANGELOG.md (13.0.0)

## Related

- [useNodes.md](./useNodes.md)
- [useEdge.md](./useEdge.md)
- [useInternalNode.md](./useInternalNode.md)
- [useNodesData.md](./useNodesData.md)
