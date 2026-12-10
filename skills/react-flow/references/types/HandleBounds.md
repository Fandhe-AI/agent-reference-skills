# HandleBounds

Attributes of a measured handle (`id`, `nodeId`, `type`, `position`, dimensions). Found as `fromHandle` / `toHandle` on `ConnectionState`. v13 name of the type that was called `Handle` in v12 (renamed so it no longer collides with the `<Handle />` component).

## Signature / Usage

```typescript
type HandleBounds = {
  id: string | null;
  nodeId: string;
  x: number;
  y: number;
  position: Position;
  type: 'source' | 'target';
  width: number;
  height: number;
};
```

### Example

Adapted (not in the official docs): minimal example written for this skill; the official page has no code example.

```tsx
import { useConnection } from '@xyflow/react';

function ConnectionOrigin() {
  const fromHandle = useConnection((c) => c.fromHandle);

  return <div>{fromHandle ? `${fromHandle.nodeId} (${fromHandle.type})` : 'no connection'}</div>;
}
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `id` | `string \| null` | Handle ID |
| `nodeId` | `string` | ID of the parent node |
| `x` | `number` | Horizontal coordinate relative to the node |
| `y` | `number` | Vertical coordinate relative to the node |
| `position` | `Position` | Side of the node where the handle sits |
| `type` | `'source' \| 'target'` | Handle type |
| `width` | `number` | Handle width in pixels |
| `height` | `number` | Handle height in pixels |

## Notes

- Migration (v12 → v13): `Handle` (type) is renamed to `HandleBounds`; this only affects code that typed `fromHandle` / `toHandle` of the connection state. The `<Handle />` component is unchanged.
- Field list per the v13 API page; the `x` / `y` description follows the v12 page of this skill.
- The snippet is a minimal use of `useConnection` with a selector, written for this skill (the API page has no example for this type).
- Source: https://reactflow.dev/api-reference/types/handle-bounds (fetched 2026-12-10); https://github.com/xyflow/xyflow/blob/%40xyflow/react%4013.0.3/packages/react/CHANGELOG.md (13.0.0)

## Related

- [ConnectionState](./ConnectionState.md)
- [Handle](./Handle.md)
- [Position](./Position.md)
