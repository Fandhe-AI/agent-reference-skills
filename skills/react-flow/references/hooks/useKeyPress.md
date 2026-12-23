# useKeyPress

指定したキーコードが現在押下されているかどうかを返すフック。

## Signature

```ts
useKeyPress(
  keyCode: KeyCode | KeyCode[] | null,
  options?: {
    target?: Window | Document | HTMLElement | ShadowRoot | null;
    actInsideInputWithModifier?: boolean;
    preventDefault?: boolean;
  }
): boolean
```

## Parameters

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `keyCode` | `KeyCode \| KeyCode[] \| null` | — | 監視するキー。単一キー (`'a'`)、`+` 区切りの組み合わせ (`'Meta+s'`)、または配列 (`['a', 'd+s']`) を指定 |
| `options.target` | `Window \| Document \| HTMLElement \| ShadowRoot \| null` | `document` | キーイベントを監視する対象要素 |
| `options.actInsideInputWithModifier` | `boolean` | `true` | input フォーカス中にフックを動作させるか |
| `options.preventDefault` | `boolean` | — | デフォルトのキーボード動作を抑制するか |

## Returns

`boolean` — 指定したキー（の組み合わせ）が現在押されていれば `true`

## 使用例

```tsx
import { useKeyPress } from '@xyflow/react';

export default function Demo() {
  const spacePressed = useKeyPress('Space');
  const savePressed = useKeyPress(['Meta+s', 'Strg+s']);

  return (
    <div>
      {spacePressed && <p>Space is pressed!</p>}
      {savePressed && <p>Cmd/Ctrl + S pressed!</p>}
    </div>
  );
}
```

## 注意点

- `ReactFlowInstance` に依存しないため、フロー外の任意のコンポーネントで使用可能
- キー組み合わせは `+` で区切る（例: `'Shift+a'`、`'Meta+Shift+z'`）
- 配列を渡すと「いずれかのキー/組み合わせが押された場合」を検出できる
- 13.1.0 ([xyflow/xyflow#6203](https://github.com/xyflow/xyflow/pull/6203)): key combinations are fixed: a combination triggers again when its key is pressed again (e.g. `z` while holding `Control` or `Meta`); key presses are no longer missed when the key codes are passed as an inline array (e.g. `useKeyPress(['Shift+Z', 'Control+z'])`); the hook no longer gets stuck when the value of a held key changes (e.g. a held `z` that repeats as `Z` after pressing `Shift`); only the keys and combinations that contain the released key are released (e.g. releasing `Meta` keeps `useKeyPress('Shift')` pressed). Source: https://github.com/xyflow/xyflow/blob/%40xyflow/react%4013.1.0/packages/react/CHANGELOG.md (fetched 2026-12-23)
- 13.1.0 ([xyflow/xyflow#6203](https://github.com/xyflow/xyflow/pull/6203)): modifier keys like `Shift` or `Meta` that got stuck because the browser never sent their `keyup` event (e.g. after using the macOS screenshot shortcuts in Chrome) are released. Source: https://github.com/xyflow/xyflow/blob/%40xyflow/react%4013.1.0/packages/react/CHANGELOG.md (fetched 2026-12-23)

## 関連

- [useReactFlow.md](./useReactFlow.md)
