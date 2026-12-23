# useEdge

Returns the edge with the given ID. The component re-renders whenever that edge changes. New in v13.

## Signature / Usage

```ts
useEdge<EdgeType extends Edge = Edge>(id: string): EdgeType | undefined
```

### Example

```tsx
import { useEdge } from '@xyflow/react';

export default function ({ id }) {
  const edge = useEdge(id);

  return <div>The current edge ID is {edge?.id}</div>;
}
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `id` | `string` | ID of the edge to return |

### Returns

`EdgeType | undefined`

## Notes

- Accepts a generic type argument of a custom edge type: `useEdge<CustomEdgeType>(id)`.
- Source: https://reactflow.dev/api-reference/hooks/use-edge (fetched 2026-12-10); https://github.com/xyflow/xyflow/blob/%40xyflow/react%4013.0.3/packages/react/CHANGELOG.md (13.0.0)

## Related

- [useEdges.md](./useEdges.md)
- [useNode.md](./useNode.md)
- [useEdgesData.md](./useEdgesData.md)
