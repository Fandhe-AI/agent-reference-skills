# Handle

> **Renamed in v13**: this type was renamed to `HandleBounds` (to avoid a clash with the `<Handle />` component). This page is kept as the v12 and earlier documentation.

Type representing the attributes of a connection handle on a node, including its position, dimensions, and connection type.

## 型定義

```typescript
type Handle = {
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

## プロパティ

| Name | Type | Description |
|------|------|-------------|
| `id` | `string \| null` | Optional identifier for the handle |
| `nodeId` | `string` | ID of the parent node |
| `x` | `number` | Horizontal position coordinate (relative to the node) |
| `y` | `number` | Vertical position coordinate (relative to the node) |
| `position` | `Position` | The side of the node where the handle is placed |
| `type` | `'source' \| 'target'` | Whether the handle is for outgoing (`source`) or incoming (`target`) edges |
| `width` | `number` | Width of the handle in pixels |
| `height` | `number` | Height of the handle in pixels |

## 使用例

```tsx
import { useConnection } from '@xyflow/react';

function ConnectionOrigin() {
  const fromHandle = useConnection((c) => c.fromHandle);

  return <div>{fromHandle ? `${fromHandle.nodeId} (${fromHandle.type})` : 'no connection'}</div>;
}
```

## 注意点

- `x`, `y` はノード内の相対座標（ページ座標ではない）
- `type: 'source'` は接続の始点、`type: 'target'` は終点を表す
- このデータ型は `<Handle />` コンポーネントとは別物（コンポーネントの設定型ではなく、内部データの型）
- Migration (v12 → v13): renamed to `HandleBounds`; it affects code that typed `fromHandle` / `toHandle` of `ConnectionState`. See HandleBounds.md. Source: https://reactflow.dev/learn/troubleshooting/migrate-to-v13 (fetched 2026-12-10), https://reactflow.dev/api-reference/types/handle-bounds (fetched 2026-12-10)
- The previous example called `getHandleConnections`, which is removed in v13 and is unrelated to this type; it is replaced by a minimal `useConnection` example written for this skill (not from the official docs).

## 関連

- [HandleBounds](./HandleBounds.md)
- [Position](./Position.md)
- [ReactFlowInstance](./ReactFlowInstance.md)
