# FitViewOptions

Options for customizing the behavior of the `fitView` method, including animation, zoom constraints, and target nodes.

## 型定義

```typescript
type FitViewOptions = {
  padding?: Padding;
  includeHiddenNodes?: boolean;
  minZoom?: number;
  maxZoom?: number;
  duration?: number;
  ease?: (t: number) => number;
  interpolate?: 'smooth' | 'linear';
  nodes?: (NodeType | { id: string })[];
};
```

## プロパティ

| Name | Type | Description |
|------|------|-------------|
| `padding` | `Padding` | Spacing around nodes when fitting view; a unitless number is pixels (v13), strings such as `'10%'` / `'20px'` or a per-side object are accepted |
| `includeHiddenNodes` | `boolean` | Whether to include hidden nodes in the calculation |
| `minZoom` | `number` | Minimum zoom level constraint |
| `maxZoom` | `number` | Maximum zoom level constraint |
| `duration` | `number` | Animation duration in milliseconds |
| `ease` | `(t: number) => number` | Easing function for the viewport animation |
| `interpolate` | `'smooth' \| 'linear'` | Interpolation method for viewport transition |
| `nodes` | `(NodeType \| { id: string })[]` | Specific nodes to fit the view around |

## 使用例

```tsx
import { useReactFlow } from '@xyflow/react';

function FitButton() {
  const { fitView } = useReactFlow();

  const handleFit = () => {
    fitView({
      padding: 0.2,
      duration: 800,
      maxZoom: 1,
    });
  };

  return <button onClick={handleFit}>Fit View</button>;
}
```

## 注意点

- `duration` を指定するとビューポートがスムーズにアニメーションする
- `nodes` を指定すると特定ノードのみにフィットする（全ノードではなく）
- `ease` 関数は `t` が 0〜1 の範囲で呼ばれ、0〜1 の値を返す必要がある
- Migration (v12 → v13): the default padding of `fitView` / `fitBounds` is 5%, and numbers passed to `padding` are interpreted as pixels instead of the legacy relative units (old `0.1` ≈ 4.5%, `0.5` ≈ 16.7%, `1` ≈ 25%, `2` ≈ 33%; use percentage strings instead). Source: https://reactflow.dev/learn/troubleshooting/migrate-to-v13 (fetched 2026-12-10), https://github.com/xyflow/xyflow/blob/%40xyflow/react%4013.0.3/packages/react/CHANGELOG.md (fetched 2026-12-10)
- `Padding` is a single value or an object with `top` / `right` / `bottom` / `left` (and axis shorthands), each a number (px) or a `${number}px` / `${number}%` string (plus `x` / `y` axis shorthands): `{ top: '10px', right: '5%', bottom: 20, left: '15px' }`. Source: https://reactflow.dev/api-reference/types/padding (fetched 2026-12-10)

## 関連

- [Viewport](./Viewport.md)
- [ReactFlowInstance](./ReactFlowInstance.md)
