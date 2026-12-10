# useEdge

Returns the edge with the given ID. The component re-renders whenever that edge changes. New in v13.

## Signature

```ts
useEdge<EdgeType extends Edge = Edge>(id: string): EdgeType | undefined
```

## Parameters

| Name | Type | Description |
|------|------|-------------|
| `id` | `string` | ID of the edge to return |

## Returns

`EdgeType | undefined`

## 使用例

```tsx
import { useEdge } from '@xyflow/react';

export default function ({ id }) {
  const edge = useEdge(id);

  return <div>The current edge ID is {edge?.id}</div>;
}
```

## 注意点

- Accepts a generic type argument of a custom edge type: `useEdge<CustomEdgeType>(id)`.
- Source: https://reactflow.dev/api-reference/hooks/use-edge (fetched 2026-12-10); https://github.com/xyflow/xyflow/blob/%40xyflow/react%4013.0.3/packages/react/CHANGELOG.md (13.0.0)

## 関連

- [useEdges.md](./useEdges.md)
- [useNode.md](./useNode.md)
