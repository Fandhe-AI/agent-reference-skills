# useEdgesData

This hook lets you subscribe to changes of a specific edges `data` object. New in v13.1.

## Signature / Usage

```ts
useEdgesData<EdgeType extends Edge = Edge>(
  edgeId: string
): DistributivePick<EdgeType, 'id' | 'type' | 'data'> | null

useEdgesData<EdgeType extends Edge = Edge>(
  edgeIds: string[]
): DistributivePick<EdgeType, 'id' | 'type' | 'data'>[]
```

### Example

```jsx
import { useEdgesData } from '@xyflow/react';

export default function() {
  const edgeData = useEdgesData('edgeId-1');
  const edgesData = useEdgesData(['edgeId-1', 'edgeId-2']);

  return null;
}
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `edgeId` | `string` | The id of the edge to get the data from |
| `edgeIds` | `string[]` | The ids of the edges to get the data from |

### Returns

- Single id: an object with `id`, `type` and `data`, or `null` if the edge does not exist
- Array of ids: an array with an entry for every edge that was found

## Notes

- Added in @xyflow/react 13.1.0 ([xyflow/xyflow#6194](https://github.com/xyflow/xyflow/pull/6194)).
- Accepts a generic type argument of a custom edge type: `useEdgesData<CustomEdgeType>(id)`.
- The API reference site had no page for this hook on 2026-12-23, so this page is based on the source and the CHANGELOG.
- Source: https://github.com/xyflow/xyflow/blob/%40xyflow/react%4013.1.0/packages/react/src/hooks/useEdgesData.ts, https://github.com/xyflow/xyflow/blob/%40xyflow/react%4013.1.0/packages/system/src/utils/elements-data.ts, https://github.com/xyflow/xyflow/blob/%40xyflow/react%4013.1.0/packages/react/CHANGELOG.md (fetched 2026-12-23)

## Related

- [useEdge.md](./useEdge.md)
- [useEdges.md](./useEdges.md)
- [useNodesData.md](./useNodesData.md)
