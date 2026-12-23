---
name: react-three-drei
description: >
  Drei (@react-three/drei v10、React Three Fiber ヘルパー)。useGLTF、useTexture、Environment、Html、View、MeshTransmissionMaterial、shaderMaterial、Instances、CameraControls、ScrollControls/useScroll、KeyboardControls、PresentationControls、PerspectiveCamera makeDefault、PivotControls、TransformControls、GizmoHelper、useHelper、Text、Text3D、Image、Decal、Clone、Billboard、Outlines、useAnimations、CurveModifier、PerformanceMonitor
user-invocable: false
---

# Drei (@react-three/drei)

対象バージョン: `@react-three/drei` 10.7.9（GitHub tag `v10.7.9`、commit `66b9bda91eee0ae98837e16c053888c34341421e`、npm latest）。peer は `@react-three/fiber ^9.0.0` / `react ^19` / `react-dom ^19`（任意）/ `three >=0.159`。取得日 2026-12-23。v11 alpha は対象外。

公式ドキュメントの全 13 カテゴリを収録する。公式に個別ページが無い API（`OrbitControls` などの controls）は対象外。

`Environment` / `Stage` の preset、`Cloud` の既定テクスチャ、`useMatcapTexture` / `useNormalTexture` は第三者 CDN から読み込む。本番では自前で配信する（各ページの Notes と [scripts/self-host-assets.md](scripts/self-host-assets.md)）。

## 使い分け

- `Canvas` / `useFrame` / `useThree` などの本体は react-three-fiber スキル
- geometry / material / loader などの three.js のクラス API は threejs スキル
- `@theatre/r3f` は theatrejs スキル

## 出典とライセンス

`references/`、`samples/`、`scripts/` は `pmndrs/drei`（MIT License、Copyright (c) 2020 react-spring）の tag `v10.7.9` の `docs/`、`src/`、`test/`、`.storybook/` などを基に改変して収録（サイト専用の装飾の削除、props 型の表への変換、一部のコード例の修正）。全文は [LICENSE.md](LICENSE.md)。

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
    loaders/
      README.md
      cube-texture-use-cube-texture.md
      fbx-use-fbx.md
      gltf-use-gltf.md
      ktx2-use-ktx2.md
      loader.md
      progress-use-progress.md
      screen-video-texture.md
      texture-use-texture.md
      trail-texture-use-trail-texture.md
      use-font.md
      use-sprite-loader.md
      video-texture-use-video-texture.md
      webcam-video-texture.md
    misc/
      README.md
      cube-camera-use-cube-camera.md
      cycle-raycast.md
      detect-gpu-use-detect-gpu.md
      example.md
      face-landmarker.md
      fbo-use-fbo.md
      html.md
      select.md
      sprite-animator.md
      stats-gl.md
      stats.md
      trail-use-trail.md
      use-aspect.md
      use-box-projected-env.md
      use-camera.md
      use-context-bridge.md
      use-cursor.md
      use-depth-buffer.md
      use-intersect.md
      use-surface-sampler.md
      wireframe.md
    modifiers/
      README.md
      curve-modifier.md
    performances/
      README.md
      adaptive-dpr.md
      adaptive-events.md
      bake-shadows.md
      bvh.md
      detailed.md
      instances.md
      merged.md
      mesh-bounds.md
      performance-monitor.md
      points.md
      preload.md
      segments.md
    portals/
      README.md
      fisheye.md
      hud.md
      mask.md
      mesh-portal-material.md
      render-cube-texture.md
      render-texture.md
      view.md
    shaders/
      README.md
      mesh-discard-material.md
      mesh-distort-material.md
      mesh-reflector-material.md
      mesh-refraction-material.md
      mesh-transmission-material.md
      mesh-wobble-material.md
      point-material.md
      shader-material.md
      soft-shadows.md
    shapes/
      README.md
      catmull-rom-line.md
      cubic-bezier-line.md
      facemesh.md
      line.md
      mesh.md
      quadratic-bezier-line.md
      rounded-box.md
      screen-quad.md
    staging/
      README.md
      accumulative-shadows.md
      backdrop.md
      bb-anchor.md
      bounds.md
      camera-shake.md
      caustics.md
      center.md
      cloud.md
      contact-shadows.md
      environment.md
      float.md
      lightformer.md
      matcap-texture-use-matcap-texture.md
      normal-texture-use-normal-texture.md
      randomized-light.md
      resize.md
      shadow-alpha.md
      shadow.md
      sky.md
      sparkles.md
      spot-light-shadow.md
      spot-light.md
      stage.md
      stars.md
      use-environment.md
  samples/
    README.md
    environment-lit-scene.md
    fading-object-shadow.md
    keyboard-controlled-object.md
    loading-progress.md
    volumetric-spotlights.md
  scripts/
    README.md
    install.md
    self-host-assets.md
```

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する:

1. 下記マッピング表でタスクに対応するカテゴリを探す
2. そのカテゴリの `references/{category}/README.md`（実例は `samples/README.md`、コマンドは `scripts/README.md`）を参照して目的のページを特定する
3. 該当ページの `.md` を Read して詳細を確認する

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
| --- | --- | --- |
| Drei の概要・インストール・React Native の入口を知りたい | getting-started | [references/getting-started/README.md](references/getting-started/README.md) |
| テキスト、画像、SVG、splat、複製、輪郭線、サンプリング、アニメーションなどの部品を使いたい | abstractions | [references/abstractions/README.md](references/abstractions/README.md) |
| 宣言的なカメラ（makeDefault、render-prop による撮影）を使いたい | cameras | [references/cameras/README.md](references/cameras/README.md) |
| カメラ操作、キーボード入力、スクロール連動、顔追従を組み込みたい | controls | [references/controls/README.md](references/controls/README.md) |
| ドラッグ・変形ギズモ、視点ウィジェット、グリッド、helper を使いたい | gizmos | [references/gizmos/README.md](references/gizmos/README.md) |
| モデル・テクスチャ・フォント・動画の読み込み、進捗表示を行いたい | loaders | [references/loaders/README.md](references/loaders/README.md) |
| DOM の重ね合わせ、FBO、選択、スプライト、統計表示、視界判定などの補助を使いたい | misc | [references/misc/README.md](references/misc/README.md) |
| 曲線に沿ってメッシュを変形・移動したい | modifiers | [references/modifiers/README.md](references/modifiers/README.md) |
| インスタンス化、LOD、BVH、解像度の自動調整、影の固定、事前コンパイルを行いたい | performances | [references/performances/README.md](references/performances/README.md) |
| 別シーンをテクスチャ・ポータル・HUD・マスクで描く、1 つの Canvas を複数の View に分けたい | portals | [references/portals/README.md](references/portals/README.md) |
| ガラス・屈折・反射・歪みなどのマテリアル、独自シェーダー、ソフトシャドウを使いたい | shaders | [references/shaders/README.md](references/shaders/README.md) |
| 線・曲線、基本形状、角丸ボックス、全画面三角形、顔メッシュを描きたい | shapes | [references/shapes/README.md](references/shapes/README.md) |
| 環境マップ・空・雲・星、ライト、接地影・ソフトシャドウ・コースティクス、中央寄せ・サイズ調整・カメラの自動フィット、浮遊・カメラの揺れで場面を整えたい | staging | [references/staging/README.md](references/staging/README.md) |
| 典型的な使い方の実例を見たい | samples | [samples/README.md](samples/README.md) |
| インストール、CDN アセットの自前配信のコマンドを知りたい | scripts | [scripts/README.md](scripts/README.md) |
