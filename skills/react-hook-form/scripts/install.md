# Install

react-hook-form および関連パッケージのインストール。

## react-hook-form のインストール（npm）

```sh
npm install react-hook-form
```

## react-hook-form のインストール（yarn）

```sh
yarn add react-hook-form
```

## react-hook-form のインストール（pnpm）

```sh
pnpm add react-hook-form
```

## react-hook-form のインストール（bun）

```sh
bun add react-hook-form
```

## バリデーションリゾルバーのインストール（npm）

`@hookform/resolvers` は zod / yup / joi 等の外部バリデーションライブラリを接続するためのパッケージ。

```sh
npm install @hookform/resolvers
```

## バリデーションリゾルバーのインストール（yarn）

```sh
yarn add @hookform/resolvers
```

## バリデーションリゾルバーのインストール（pnpm）

```sh
pnpm add @hookform/resolvers
```

## バリデーションリゾルバーのインストール（bun）

```sh
bun add @hookform/resolvers
```

## zod と合わせてインストール（npm）

```sh
npm install react-hook-form zod @hookform/resolvers
```

## yup と合わせてインストール（npm）

```sh
npm install @hookform/resolvers yup
```

## DevTools

DevTools は react-hook-form v7.93.0 以降に組み込み済み。追加パッケージは不要で、`react-hook-form/devtools` から import する（`react-hook-form` のインストールのみ）。

```sh
npm install react-hook-form
```

```tsx
import { DevTool } from "react-hook-form/devtools"
```

## 旧 DevTools パッケージ（v7.92 以前、npm）

v7.93.0 より前は別パッケージ `@hookform/devtools` を開発依存として追加していた。v7.93.0 以降は削除してよい（公式）。

```sh
npm install @hookform/devtools -D
```

## 旧 DevTools パッケージ（v7.92 以前、yarn）

```sh
yarn add @hookform/devtools -D
```

## 旧 DevTools パッケージ（v7.92 以前、pnpm）

```sh
pnpm add @hookform/devtools -D
```
