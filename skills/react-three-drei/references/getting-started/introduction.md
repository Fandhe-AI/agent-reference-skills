---
source: https://drei.docs.pmnd.rs/getting-started/introduction
---

# Introduction

A growing collection of useful helpers and fully functional, ready-made abstractions for
[@react-three/fiber](https://github.com/pmndrs/react-three-fiber).

## Signature / Usage

### Install

```bash
npm install @react-three/drei
```

### Basic usage

```jsx
import { PerspectiveCamera, PositionalAudio, ... } from '@react-three/drei'
```

### React Native

```jsx
import { PerspectiveCamera, PositionalAudio, ... } from '@react-three/drei/native'
```

The `native` route of the library **does not** export `Html` or `Loader`. The default export of the library is `web` which **does** export `Html` and `Loader`.

## Notes

- this package is using the stand-alone [`three-stdlib`](https://github.com/pmndrs/three-stdlib) instead of [`three/examples/jsm`](https://github.com/mrdoob/three.js/tree/master/examples/jsm).
- In v10.7.9 `src/native/index.ts` re-exports `core` only, so besides `Html` and `Loader` the components implemented under `src/web/` are not available from `/native` either, including `DragControls`, `PivotControls`, `FaceControls`, `KeyboardControls`, `PresentationControls` and `ScrollControls`.
- Peer dependencies in v10.7.9: `@react-three/fiber ^9.0.0`, `react ^19`, `react-dom ^19` (optional), `three >=0.159`.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/native/index.ts>, <https://github.com/pmndrs/drei/blob/v10.7.9/src/web/index.ts>, <https://github.com/pmndrs/drei/blob/v10.7.9/package.json>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/getting-started/introduction.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [Text](../abstractions/text.md)
- [Controls](../controls/introduction.md)
