# Install

Theatre.js パッケージのインストールコマンド集。

## @theatre/core と @theatre/studio のインストール（npm）

```sh
npm install --save @theatre/core @theatre/studio
```

## @theatre/core と @theatre/studio のインストール（yarn）

```sh
yarn add @theatre/core @theatre/studio
```

## バージョン固定インストール — 0.7.2（npm）

Adapted (not in the official docs): version pins are updated to 0.7.2.

```sh
npm install --save @theatre/core@0.7.2 @theatre/studio@0.7.2
```

## バージョン固定インストール — 0.7.2（yarn）

Adapted (not in the official docs): version pins are updated to 0.7.2.

```sh
yarn add @theatre/core@0.7.2 @theatre/studio@0.7.2
```

## React Three Fiber 統合パッケージのインストール（npm）

Adapted (not in the official docs): `react@18`, `react-dom@18` and `@react-three/fiber@8` are pinned and `@theatre/*` is set to 0.7.2.

```sh
npm install --save react@18 react-dom@18 three @react-three/fiber@8
npm install --save @theatre/core@0.7.2 @theatre/studio@0.7.2 @theatre/r3f@0.7.2
npm install --save-dev @types/three
```

## React Three Fiber 統合パッケージのインストール（yarn）

Adapted (not in the official docs): `react@18`, `react-dom@18` and `@react-three/fiber@8` are pinned and `@theatre/*` is set to 0.7.2.

```sh
yarn add react@18 react-dom@18 three @react-three/fiber@8
yarn add @theatre/core@0.7.2 @theatre/studio@0.7.2 @theatre/r3f@0.7.2
yarn add --dev @types/three
```

`@theatre/r3f` 0.7.2 の peer 依存は `react` / `react-dom >=17.0.2`、`three >=0.155.0`、`@react-three/fiber ^8.13.6`、`@theatre/core`、`@theatre/studio`。`@react-three/fiber` 8.13.6 は `react >=18.0` を要求するため、React 18 を使う。

## theatric（React 向けコントロール UI）のインストール

```sh
npm install theatric
```

## CDN 経由での読み込み（バンドラー不使用・開発用）

Adapted (not in the official docs): the version is updated to 0.7.2.

```html
<script type="module">
  import 'https://cdn.jsdelivr.net/npm/@theatre/browser-bundles@0.7.2/dist/core-and-studio.js'
</script>
```

## CDN 経由での読み込み（バンドラー不使用・本番用）

Adapted (not in the official docs): the version is updated to 0.7.2.

```html
<script type="module">
  import 'https://cdn.jsdelivr.net/npm/@theatre/browser-bundles@0.7.2/dist/core-only.min.js'
</script>
```

`core-only.min.js` は Studio UI を含まない本番向けビルド。アニメーション再生のみ必要な場合に使用する。

## Three.js スターターリポジトリのクローンと起動

```sh
git clone https://github.com/fulopkovacs/vanilla-threejs-project
cd vanilla-threejs-project
npm install
npm run dev
```

## Notes

- Adapted: the version pins are updated to 0.7.2, and React 18 and `@react-three/fiber` 8 are pinned to match the peer dependencies of `@theatre/r3f` 0.7.2.
- Source: https://www.theatrejs.com/docs/latest/getting-started/with-react-three-fiber, https://www.theatrejs.com/docs/latest/getting-started/with-html-svg, https://registry.npmjs.org/@theatre/r3f/0.7.2 (fetched 2026-12-24) and https://registry.npmjs.org/@react-three/fiber/8.13.6
