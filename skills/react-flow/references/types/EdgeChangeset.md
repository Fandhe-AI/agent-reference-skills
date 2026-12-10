# EdgeChangeset

The object React Flow passes to `onEdgesChange` (v13; it was a plain `EdgeChange[]` array before). It holds the `EdgeChange` objects and applies them with `applyTo()`. It is iterable (`[...changes]`, `for...of`) and can be created with `new EdgeChangeset(changes?)`.

## Signature / Usage

```typescript
class EdgeChangeset<EdgeType extends EdgeBase = EdgeBase> {
  constructor(changes?: EdgeChange<EdgeType>[]);
  applyTo(edges: EdgeType[]): EdgeType[];
  getByType(type: EdgeChange['type']): EdgeChange<EdgeType>[];
  getForEdge(edgeId: string): EdgeChange<EdgeType>[];
  removeForEdge(edgeId: string): void;
  add(change: EdgeChange<EdgeType> | EdgeChange<EdgeType>[]): void;
  remove(change: EdgeChange<EdgeType>): void;
  toArray(): EdgeChange<EdgeType>[];
  readonly size: number;
  readonly version: number;
  [Symbol.iterator](): Iterator<EdgeChange<EdgeType>>;
}
```

### Example

Adapted (not in the official docs): the official page shows these snippets separately; they are combined here into one block.

```tsx
import type { Edge, EdgeChangeset } from '@xyflow/react';

function onEdgesChange(changes: EdgeChangeset<Edge>) {
  setEdges((items) => changes.applyTo(items));

  // every change, in order
  for (const change of changes) {
    console.log(change.type, change.id);
  }

  // just the removals
  if (changes.getByType('remove').length > 0) {
    saveUndoSnapshot();
  }

  // everything queued for one edge
  const changesForEdge = changes.getForEdge('e1-2');
}
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `applyTo` | `(edges: EdgeType[]) => EdgeType[]` | Applies every queued change and returns the next array |
| `add` | `(change: EdgeChange \| EdgeChange[]) => void` | Queues one or more changes |
| `remove` | `(change: EdgeChange) => void` | Removes a queued change by object reference |
| `getByType` | `(type: EdgeChange['type']) => EdgeChange[]` | Every queued change of that type, e.g. `'select'` or `'remove'` |
| `getForEdge` | `(edgeId: string) => EdgeChange[]` | Every queued change for one edge |
| `removeForEdge` | `(edgeId: string) => void` | Drops every queued change for one edge |
| `toArray` | `() => EdgeChange[]` | All queued changes as a flat array |
| `size` | `number` | How many edges the changeset touches |
| `version` | `number` | Bumped on every edit |

## Notes

- You only handle the changeset yourself in a controlled flow (`edges` + `onEdgesChange`); `useEdgesState` already calls `changes.applyTo()`.
- Because the changeset is a real object, changes can be dropped or added before applying (`changes.removeForEdge(...)`), e.g. to veto an update.
- The standalone `applyEdgeChanges(edgeChanges, edges)` util is removed; use `changes.applyTo(edges)`.
- The class signature above is a summary of the v13 source (`@xyflow/system`); the API page lists the members table only. The source also has `getNewEdges()` (elements added by the changeset).
- Source: https://reactflow.dev/api-reference/types/edge-changeset (fetched 2026-12-10); https://github.com/xyflow/xyflow/blob/%40xyflow/react%4013.0.3/packages/react/CHANGELOG.md (13.0.0)

## Related

- [EdgeChange](./EdgeChange.md)
- [OnEdgesChange](./OnEdgesChange.md)
