# ColorMode

Union type controlling the color theme of the React Flow diagram.

## 型定義

```typescript
type ColorMode = 'light' | 'dark';
```

## 値一覧

| Value | Description |
|-------|-------------|
| `'light'` | Light theme |
| `'dark'` | Dark theme |

## 使用例

```tsx
<ReactFlow nodes={nodes} edges={edges} forceColorMode="dark" />
```

## 注意点

- v13: React Flow はサイトのカラーモードを `data-theme` 属性または上位 DOM の `dark` / `light` クラス名から自動検出する。固定したいときのみ `forceColorMode` を使う
- CSS カスタムプロパティを使ってテーマをカスタマイズできる
- Migration (v12 → v13): the `'system'` value and the `colorMode` prop are removed; use `forceColorMode` to force a mode. Source: https://reactflow.dev/learn/troubleshooting/migrate-to-v13 (fetched 2026-12-10), https://reactflow.dev/api-reference/types/color-mode (fetched 2026-12-10)

## 関連

- [BackgroundVariant](./BackgroundVariant.md)
