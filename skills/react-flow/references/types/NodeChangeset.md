# NodeChangeset

The object React Flow passes to `onNodesChange` (v13; it was a plain `NodeChange[]` array before). It holds the `NodeChange` objects and applies them with `applyTo()`. It is iterable (`[...changes]`, `for...of`) and can be created with `new NodeChangeset(changes?)`.

## Signature / Usage

```typescript
class NodeChangeset<NodeType extends NodeBase = NodeBase> {
  constructor(changes?: NodeChange<NodeType>[]);
  applyTo(nodes: NodeType[]): NodeType[];
  getByType(type: NodeChange['type']): NodeChange<NodeType>[];
  getForNode(nodeId: string): NodeChange<NodeType>[];
  removeForNode(nodeId: string): void;
  add(change: NodeChange<NodeType> | NodeChange<NodeType>[]): void;
  remove(change: NodeChange<NodeType>): void;
  toArray(): NodeChange<NodeType>[];
  readonly size: number;
  readonly version: number;
  [Symbol.iterator](): Iterator<NodeChange<NodeType>>;
}
```

### Example

Adapted (not in the official docs): the official page shows these snippets separately; they are combined here into one block.

```tsx
import type { Node, NodeChangeset } from '@xyflow/react';

function onNodesChange(changes: NodeChangeset<Node>) {
  setNodes((items) => changes.applyTo(items));

  // every change, in order
  for (const change of changes) {
    console.log(change.type, change.id);
  }

  // just the removals
  if (changes.getByType('remove').length > 0) {
    saveUndoSnapshot();
  }

  // everything queued for one node
  const changesForNode = changes.getForNode('node-1');
}
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `applyTo` | `(nodes: NodeType[]) => NodeType[]` | Applies every queued change and returns the next array |
| `add` | `(change: NodeChange \| NodeChange[]) => void` | Queues one or more changes |
| `remove` | `(change: NodeChange) => void` | Removes a queued change by object reference |
| `getByType` | `(type: NodeChange['type']) => NodeChange[]` | Every queued change of that type, e.g. `'position'` or `'remove'` |
| `getForNode` | `(nodeId: string) => NodeChange[]` | Every queued change for one node |
| `removeForNode` | `(nodeId: string) => void` | Drops every queued change for one node |
| `toArray` | `() => NodeChange[]` | All queued changes as a flat array |
| `size` | `number` | How many nodes the changeset touches |
| `version` | `number` | Bumped on every edit |

## Notes

- You only handle the changeset yourself in a controlled flow (`nodes` + `onNodesChange`); `useNodesState` already calls `changes.applyTo()`.
- Because the changeset is a real object, changes can be dropped or added before applying (`changes.removeForNode(...)`), e.g. to veto an update.
- The standalone `applyNodeChanges(nodeChanges, nodes)` util is removed; use `changes.applyTo(nodes)`.
- The class signature above is a summary of the v13 source (`@xyflow/system`); the API page lists the members table only. The source also has `getNewNodes()` (elements added by the changeset).
- Source: https://reactflow.dev/api-reference/types/node-changeset (fetched 2026-12-10); https://github.com/xyflow/xyflow/blob/%40xyflow/react%4013.0.3/packages/react/CHANGELOG.md (13.0.0)

## Related

- [NodeChange](./NodeChange.md)
- [OnNodesChange](./OnNodesChange.md)
