# AriaLabelConfig

Configuration object for customizing all ARIA labels used throughout React Flow, enabling localization and domain-specific accessibility text.

## 型定義

```typescript
export declare const defaultAriaLabelConfig: {
  'node.a11yDescription.default': string;
  'node.a11yDescription.keyboardDisabled': string;
  'node.a11yDescription.ariaLiveMessage': ({ direction, x, y }: {
    direction: string;
    x: number;
    y: number;
  }) => string;
  'edge.a11yDescription.default': string;
  'controls.ariaLabel': string;
  'controls.zoomIn.ariaLabel': string;
  'controls.zoomOut.ariaLabel': string;
  'controls.fitView.ariaLabel': string;
  'controls.interactive.ariaLabel': string;
  'minimap.ariaLabel': string;
  'handle.ariaLabel': string;
};

export type AriaLabelConfig = typeof defaultAriaLabelConfig;
```

## プロパティ

| Name | Type | Description |
|------|------|-------------|
| `node.a11yDescription.default` | `string` | Node description used when keyboard support is on |
| `node.a11yDescription.keyboardDisabled` | `string` | Node description used when `disableKeyboardA11y` is set |
| `node.a11yDescription.ariaLiveMessage` | `(params) => string` | Dynamic message announced when a node is moved |
| `edge.a11yDescription.default` | `string` | Instructions for edge selection and removal |
| `controls.ariaLabel` | `string` | Label for the controls panel |
| `controls.zoomIn.ariaLabel` | `string` | Label for the zoom-in button |
| `controls.zoomOut.ariaLabel` | `string` | Label for the zoom-out button |
| `controls.fitView.ariaLabel` | `string` | Label for the fit-view button |
| `controls.interactive.ariaLabel` | `string` | Label for the interactivity toggle button |
| `minimap.ariaLabel` | `string` | Label for the MiniMap component |
| `handle.ariaLabel` | `string` | Label for connection handles |

## 使用例

Passing custom labels to `<ReactFlow />`:

```tsx
const ariaLabels = {
  'node.a11yDescription.default': 'Press [Enter] to select this node',
  'node.a11yDescription.keyboardDisabled': 'Keyboard navigation is disabled',
};

<ReactFlow nodes={nodes} edges={edges} ariaLabelConfig={ariaLabels}>
  <MiniMap />
  <Controls />
</ReactFlow>;
```

Default config (`@xyflow/system`):

```ts
export const defaultAriaLabelConfig = {
  'node.a11yDescription.default':
    'Press enter or space to select a node. You can then use the arrow keys to move the node around. Press delete to remove it and escape to cancel.',
  'node.a11yDescription.keyboardDisabled':
    'Press enter or space to select a node. Press delete to remove it and escape to cancel.',
  'node.a11yDescription.ariaLiveMessage': ({ direction, x, y }: { direction: string; x: number; y: number }) =>
    `Moved selected node ${direction}. New position, x: ${x}, y: ${y}`,
  'edge.a11yDescription.default':
    'Press enter or space to select an edge. You can then press delete to remove it or escape to cancel.',

  // Control elements
  'controls.ariaLabel': 'Control Panel',
  'controls.zoomIn.ariaLabel': 'Zoom In',
  'controls.zoomOut.ariaLabel': 'Zoom Out',
  'controls.fitView.ariaLabel': 'Fit View',
  'controls.interactive.ariaLabel': 'Toggle Interactivity',

  // Mini map
  'minimap.ariaLabel': 'Mini Map',

  // Handle
  'handle.ariaLabel': 'Handle',
};
```

## 注意点

- ライブラリはデフォルトで英語のラベルを提供する
- 日本語化などローカライズが必要な場合にこの型を使用する
- `ariaLiveMessage` はノード移動時に動的に生成されるスクリーンリーダー向けメッセージ
- The `ariaLabelConfig` prop is typed as `Partial<AriaLabelConfig>`, so you can pass only the keys you want to change.
- 13.1.0 ([xyflow/xyflow#6200](https://github.com/xyflow/xyflow/pull/6200)): `node.a11yDescription.default` is used when keyboard support is on, and `node.a11yDescription.keyboardDisabled` only when `disableKeyboardA11y` is set. If you set your node description on `node.a11yDescription.keyboardDisabled` to work around this, move it to `node.a11yDescription.default`. Source: https://github.com/xyflow/xyflow/blob/%40xyflow/react%4013.1.0/packages/react/CHANGELOG.md (fetched 2026-12-23)
- The default strings above come from the 13.1.0 source. The API reference page still showed the two `node.a11yDescription` strings the other way around on 2026-12-23. Source: https://github.com/xyflow/xyflow/blob/%40xyflow/react%4013.1.0/packages/system/src/utils/constants.ts, https://reactflow.dev/api-reference/types/aria-label-config (fetched 2026-12-23)
- Source: https://unpkg.com/@xyflow/system@1.0.2/dist/index.d.ts (type declaration, fetched 2026-12-23)
- Source: https://reactflow.dev/learn/advanced-use/accessibility (`ariaLabelConfig` usage example, fetched 2026-12-23)

## 関連

- [../learn/accessibility.md](../learn/accessibility.md)
