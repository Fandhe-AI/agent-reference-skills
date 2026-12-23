---
name: react-three-drei
description: >
  Drei (@react-three/drei v10, React Three Fiber 用ヘルパー集) のリファレンス。CameraControls,
  ScrollControls / useScroll, KeyboardControls, PresentationControls, PerspectiveCamera makeDefault,
  PivotControls, TransformControls, GizmoHelper, useHelper, Text, Text3D, Image, Decal, Clone,
  Billboard, Outlines, useAnimations。
user-invocable: false
---

# Drei (@react-three/drei)

対象バージョン: `@react-three/drei` 10.7.9（GitHub tag `v10.7.9`、commit `66b9bda91eee0ae98837e16c053888c34341421e`、npm latest）。peer は `@react-three/fiber ^9.0.0` / `react ^19` / `react-dom ^19`（任意）/ `three >=0.159`。取得日 2026-12-23。v11 alpha は対象外。

分割追加の途中のため、このスキルが収録するのは下記の 5 カテゴリのみ。

## 使い分け

- `Canvas` / `useFrame` / `useThree` などの本体は react-three-fiber スキル
- geometry / material / loader などの three.js のクラス API は threejs スキル
- `@theatre/r3f` は theatrejs スキル

## 出典とライセンス

`references/` は `pmndrs/drei`（MIT License、Copyright (c) 2020 react-spring）の tag `v10.7.9` の `docs/` と `src/` を基に改変して収録（サイト専用の装飾の削除、props 型の表への変換、一部のコード例の修正）。全文は [LICENSE.md](LICENSE.md)。

## ディレクトリ構成

```text
skills/react-three-drei/
  SKILL.md
  LICENSE.md
  references/
    getting-started/
      README.md
      introduction.md
    abstractions/
      README.md
      ascii-renderer.md
      billboard.md
      clone.md
      computed-attribute.md
      decal.md
      edges.md
      effects.md
      gradient-texture.md
      image.md
      marching-cubes.md
      outlines.md
      positional-audio.md
      sampler.md
      screen-sizer.md
      screen-space.md
      splat.md
      svg.md
      text.md
      text3d.md
      trail.md
      use-animations.md
    cameras/
      README.md
      cube-camera.md
      orthographic-camera.md
      perspective-camera.md
    controls/
      README.md
      camera-controls.md
      face-controls.md
      introduction.md
      keyboard-controls.md
      motion-path-controls.md
      presentation-controls.md
      scroll-controls.md
    gizmos/
      README.md
      drag-controls.md
      gizmo-helper.md
      grid.md
      helper-use-helper.md
      pivot-controls.md
      transform-controls.md
```

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する:

1. 下記マッピング表でタスクに対応するカテゴリを探す
2. そのカテゴリの `references/{category}/README.md` を参照して目的のページを特定する
3. 該当ページの `.md` を Read して詳細を確認する

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
| --- | --- | --- |
| Drei の概要・インストール・React Native の入口を知りたい | getting-started | [references/getting-started/README.md](references/getting-started/README.md) |
| テキスト、画像、SVG、splat、複製、輪郭線、サンプリング、アニメーションなどの部品を使いたい | abstractions | [references/abstractions/README.md](references/abstractions/README.md) |
| 宣言的なカメラ（makeDefault、render-prop による撮影）を使いたい | cameras | [references/cameras/README.md](references/cameras/README.md) |
| カメラ操作、キーボード入力、スクロール連動、顔追従を組み込みたい | controls | [references/controls/README.md](references/controls/README.md) |
| ドラッグ・変形ギズモ、視点ウィジェット、グリッド、helper を使いたい | gizmos | [references/gizmos/README.md](references/gizmos/README.md) |
