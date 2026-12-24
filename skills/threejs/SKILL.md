---
name: threejs
description: >
  Three.js (three, WebGL / WebGPU 3D グラフィクス) r188 リファレンス。
  Scene, PerspectiveCamera, WebGLRenderer, WebGPURenderer, BufferGeometry,
  Mesh, InstancedMesh, SkinnedMesh, MeshStandardMaterial, MeshPhysicalMaterial,
  ShaderMaterial, node-materials (TSL), DirectionalLight, PMREMGenerator,
  GLTFLoader, AnimationMixer, AnimationClip, Vector3, Quaternion, Raycaster,
  OrbitControls, WebXRManager, JXLLoader。
user-invocable: false
---

# Three.js API リファレンス

Three.js — ブラウザ上で WebGL / WebGPU を活用する 3D グラフィクスライブラリ。
3D シーン構築・モデル読み込み・アニメーション・シェーダー実装時に参照する。

対象バージョン: r188 / three@0.188.0（タグ `r188`、commit `ef8cc64`）。r187 → r188 の差分は、タグ r187 / r188 の公式 docs・`src/` と Migration Guide を突き合わせて反映。版の記載が r187 / r186 のページは、その版で確認した記録。scripts のうち install・簡易サーバー・CDN の import map は r188 の manual、`setDecoderPath()` 周りは `DRACOLoader` のソース、`three/webgpu`・`three/tsl`・`three/addons/` は `package.json` の exports で確認済み（`@types/three` と CDN デコーダーの版は未確認）。`webgpu_postprocessing_bloom` 例と manual は r188 で差分なしを確認済み。

- `LightProbe` / `LightProbeGenerator` / `LightProbeHelper` は r188 で非推奨（ライティングに寄与しない）。代替は `Scene.environment` / `LightProbeGrid`。r188 で `SSAOPass` / `SAOPass` / `GTAOPass` / `SSRPass` などの addon と `ScreenNode` の export、`builtinGIContext()` を削除。AO は `GTAONode` / `SSAONode`（`WebGPURenderer`）。r188 で `MeshStandardMaterial` / `MeshPhysicalMaterial` の AO が multi-bounce になり、`AmbientLight` / `HemisphereLight` が鏡面反射も加える。GPU 時間計測は r188 追加の `GPUTimer`（`trackTimestamp` と `resolveTimestampsAsync()` は非推奨・廃止）。`Object3D.DEFAULT_MATRIX_AUTO_UPDATE` / `DEFAULT_MATRIX_WORLD_AUTO_UPDATE` は r188 で非推奨
- `PostProcessing` は r183 で deprecated の互換ラッパー。後継は `RenderPipeline`
- `PMREMGenerator` は r187 で cube render target ベースに変更（`CubeUVReflectionMapping` 削除）
- `NodeMaterialInstance` は r187 で追加（node-materials.md の Notes）。`MeshPhysicalMaterial.iridescenceThicknessRange` は r187 で非推奨（`iridescenceThicknessMinimum` / `iridescenceThicknessMaximum`）
- `Source` は r186 で deprecated。後継は `TextureSource`（旧ページは残置）
- `AmbientLightProbe` / `HemisphereLightProbe` は r157 で削除済み。旧コード参照用に removed ページとして残置

## ディレクトリ構成

```text
skills/threejs/
  SKILL.md
  references/
    getting-started/
      README.md
      installation.md
      creating-a-scene.md
      webgl-compatibility-check.md
      drawing-lines.md
      creating-text.md
      loading-3d-models.md
      libraries-and-plugins.md
      faq.md
      useful-links.md
    core/
      README.md
      BufferAttribute.md
      BufferGeometry.md
      Clock.md
      EventDispatcher.md
      GLBufferAttribute.md
      InstancedBufferAttribute.md
      InstancedBufferGeometry.md
      InstancedInterleavedBuffer.md
      InterleavedBuffer.md
      InterleavedBufferAttribute.md
      Layers.md
      Object3D.md
      Raycaster.md
      RenderTarget.md
      RenderTarget3D.md
      Timer.md
      TypedBufferAttributes.md
      Uniform.md
      UniformsGroup.md
    scenes/
      README.md
      Scene.md
      Fog.md
      FogExp2.md
    cameras/
      README.md
      Camera.md
      PerspectiveCamera.md
      OrthographicCamera.md
      ArrayCamera.md
      CubeCamera.md
      StereoCamera.md
    geometries/
      README.md
      BoxGeometry.md
      CapsuleGeometry.md
      CircleGeometry.md
      ConeGeometry.md
      CylinderGeometry.md
      DodecahedronGeometry.md
      EdgesGeometry.md
      ExtrudeGeometry.md
      IcosahedronGeometry.md
      LatheGeometry.md
      OctahedronGeometry.md
      PlaneGeometry.md
      PolyhedronGeometry.md
      RingGeometry.md
      ShapeGeometry.md
      SphereGeometry.md
      TetrahedronGeometry.md
      TorusGeometry.md
      TorusKnotGeometry.md
      TubeGeometry.md
      WireframeGeometry.md
    materials/
      README.md
      material.md
      mesh-basic-material.md
      mesh-depth-material.md
      mesh-distance-material.md
      mesh-lambert-material.md
      mesh-matcap-material.md
      mesh-normal-material.md
      mesh-phong-material.md
      mesh-physical-material.md
      mesh-standard-material.md
      mesh-toon-material.md
      line-basic-material.md
      line-dashed-material.md
      points-material.md
      shader-material.md
      raw-shader-material.md
      shadow-material.md
      sprite-material.md
      node-materials.md
    lights/
      README.md
      Light.md
      AmbientLight.md
      AmbientLightProbe.md
      DirectionalLight.md
      HemisphereLight.md
      HemisphereLightProbe.md
      LightProbe.md
      PointLight.md
      RectAreaLight.md
      SpotLight.md
      DirectionalLightShadow.md
      PointLightShadow.md
      LightShadow.md
      SpotLightShadow.md
      IESSpotLight.md
      ProjectorLight.md
    helpers/
      README.md
      ArrowHelper.md
      AxesHelper.md
      BoxHelper.md
      Box3Helper.md
      CameraHelper.md
      DirectionalLightHelper.md
      GridHelper.md
      HemisphereLightHelper.md
      PlaneHelper.md
      PointLightHelper.md
      PolarGridHelper.md
      SkeletonHelper.md
      SpotLightHelper.md
    objects/
      README.md
      BatchedMesh.md
      Bone.md
      ClippingGroup.md
      Group.md
      InstancedMesh.md
      LOD.md
      Line.md
      LineLoop.md
      LineSegments.md
      Mesh.md
      Points.md
      Skeleton.md
      SkinnedMesh.md
      Sprite.md
    textures/
      README.md
      Texture.md
      CanvasTexture.md
      CompressedTexture.md
      CompressedArrayTexture.md
      CompressedCubeTexture.md
      CubeTexture.md
      CubeDepthTexture.md
      Data3DTexture.md
      DataArrayTexture.md
      DataTexture.md
      DepthTexture.md
      ExternalTexture.md
      FramebufferTexture.md
      HTMLTexture.md
      Source.md
      TextureSource.md
      StorageTexture.md
      VideoTexture.md
      VideoFrameTexture.md
    loaders/
      README.md
      Loader.md
      LoadingManager.md
      AnimationLoader.md
      AudioLoader.md
      BufferGeometryLoader.md
      Cache.md
      CompressedTextureLoader.md
      CubeTextureLoader.md
      DataTextureLoader.md
      FileLoader.md
      ImageBitmapLoader.md
      ImageLoader.md
      MaterialLoader.md
      ObjectLoader.md
      TextureLoader.md
      LoaderUtils.md
      NodeLoader.md
      NodeMaterialLoader.md
      NodeObjectLoader.md
    loaders-addons/
      README.md
      GLTFLoader.md
      DRACOLoader.md
      FBXLoader.md
      OBJLoader.md
      MTLLoader.md
      FontLoader.md
      SVGLoader.md
      EXRLoader.md
      HDRLoader.md
      JXLLoader.md
      KTX2Loader.md
      STLLoader.md
    animation/
      README.md
      AnimationAction.md
      AnimationClip.md
      AnimationMixer.md
      AnimationObjectGroup.md
      AnimationUtils.md
      KeyframeTrack.md
      PropertyBinding.md
      PropertyMixer.md
      tracks/
        README.md
        BooleanKeyframeTrack.md
        ColorKeyframeTrack.md
        NumberKeyframeTrack.md
        QuaternionKeyframeTrack.md
        StringKeyframeTrack.md
        VectorKeyframeTrack.md
    audio/
      README.md
      Audio.md
      AudioAnalyser.md
      AudioContext.md
      AudioListener.md
      PositionalAudio.md
    math/
      README.md
      Box2.md
      Box3.md
      Color.md
      Cylindrical.md
      Euler.md
      Frustum.md
      FrustumArray.md
      Interpolant.md
      BezierInterpolant.md
      CubicInterpolant.md
      DiscreteInterpolant.md
      LinearInterpolant.md
      QuaternionLinearInterpolant.md
      Line3.md
      MathUtils.md
      Matrix2.md
      Matrix3.md
      Matrix4.md
      Plane.md
      Quaternion.md
      Ray.md
      Sphere.md
      Spherical.md
      SphericalHarmonics3.md
      Triangle.md
      Vector2.md
      Vector3.md
      Vector4.md
    renderers/
      README.md
      Renderer.md
      WebGLRenderer.md
      WebGLRenderTarget.md
      WebGLCubeRenderTarget.md
      WebGL3DRenderTarget.md
      WebGLArrayRenderTarget.md
      WebGPURenderer.md
      WebXRManager.md
      WebXRDepthSensing.md
      Info.md
      GPUTimer.md
      PostProcessing.md
      RenderPipeline.md
      DirectRenderPipeline.md
      StandardDrawingPipeline.md
      CubeRenderTarget.md
      XRManager.md
      StorageBufferAttribute.md
      StorageInstancedBufferAttribute.md
      IndirectStorageBufferAttribute.md
      Storage3DTexture.md
      StorageArrayTexture.md
      BundleGroup.md
      QuadMesh.md
      ReadbackBuffer.md
      CanvasTarget.md
      UniformsUtils.md
    controls/
      README.md
      OrbitControls.md
      ArcballControls.md
      DragControls.md
      FirstPersonControls.md
      FlyControls.md
      MapControls.md
      PointerLockControls.md
      TrackballControls.md
      TransformControls.md
    extras/
      README.md
      Curve.md
      CurvePath.md
      Path.md
      Shape.md
      ShapePath.md
      ArcCurve.md
      CatmullRomCurve3.md
      CubicBezierCurve.md
      CubicBezierCurve3.md
      EllipseCurve.md
      LineCurve.md
      LineCurve3.md
      QuadraticBezierCurve.md
      QuadraticBezierCurve3.md
      SplineCurve.md
      PMREMGenerator.md
      Controls.md
      DataUtils.md
      ImageUtils.md
      ShapeUtils.md
      TextureUtils.md
      Earcut.md
      Interpolations.md
    nodes/
      README.md
      TSL.md
      Node.md
      NodeBuilder.md
      AttributeNode.md
      UniformNode.md
      VaryingNode.md
      TextureNode.md
      CubeTextureNode.md
      OperatorNode.md
      MathNode.md
      ConditionalNode.md
      LoopNode.md
      FunctionNode.md
      ComputeNode.md
      StorageBufferNode.md
      MaterialNode.md
      LightingModel.md
      PhysicalLightingModel.md
      PassNode.md
      MRTNode.md
      RenderOutputNode.md
      ToneMappingNode.md
      ColorSpaceNode.md
      ShadowNode.md
      PointShadowNode.md
      LightsNode.md
      EnvironmentNode.md
      PMREMNode.md
      AONode.md
      ReflectorNode.md
      ViewportTextureNode.md
      ViewportDepthTextureNode.md
      ViewportDepthNode.md
      ViewportSharedTextureNode.md
      ScreenNode.md
      StorageTextureNode.md
      StorageTexture3DNode.md
      Texture3DNode.md
      RTTNode.md
      ReferenceNode.md
      ReferenceAttributeNode.md
      MaterialReferenceNode.md
      BufferAttributeNode.md
      UniformArrayNode.md
      StructNode.md
      AtomicFunctionNode.md
      BarrierNode.md
      SubgroupFunctionNode.md
      WorkgroupInfoNode.md
      ComputeBuiltinNode.md
      NormalMapNode.md
      BumpMapNode.md
      ModelNode.md
      Object3DNode.md
      PropertyNode.md
      VarNode.md
      ContextNode.md
  samples/
    README.md
    basic-scene-setup.md
    load-gltf-model.md
    animating-with-animationmixer.md
    custom-buffer-geometry.md
    pbr-material-with-lights.md
    raycasting-mouse-interaction.md
    instanced-mesh.md
    post-processing-effect-composer.md
    post-processing-render-pipeline.md
  scripts/
    README.md
    install.md
    vite-setup.md
    imports.md
    dev-server.md
    version.md
    draco.md
```

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する:

1. 下記マッピング表でタスクに対応するカテゴリを探す
2. そのカテゴリの `references/{category}/README.md` を参照して目的のページを特定する
3. 該当ページの `.md` を Read して詳細を確認する

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|--------|---------|------------|
| プロジェクト初期設定、最初のシーン作成、インストール方法を知りたい | getting-started | [references/getting-started/README.md](references/getting-started/README.md) |
| WebGL 互換確認、モデル読み込みの基礎、テキスト表示方法を知りたい | getting-started | [references/getting-started/README.md](references/getting-started/README.md) |
| BufferGeometry / BufferAttribute の構築方法を知りたい | core | [references/core/README.md](references/core/README.md) |
| Object3D の階層操作、Raycaster でのマウスピッキング、Timer でのデルタ管理（Clock は r183 で非推奨）を知りたい | core | [references/core/README.md](references/core/README.md) |
| シェーダーの Uniform / UniformsGroup 設定を知りたい | core | [references/core/README.md](references/core/README.md) |
| Scene にオブジェクト・ライト・霧を追加したい | scenes | [references/scenes/README.md](references/scenes/README.md) |
| Fog / FogExp2 で遠景をぼかしたい | scenes | [references/scenes/README.md](references/scenes/README.md) |
| PerspectiveCamera / OrthographicCamera を設定したい | cameras | [references/cameras/README.md](references/cameras/README.md) |
| CubeCamera でリアルタイム反射マップを作りたい | cameras | [references/cameras/README.md](references/cameras/README.md) |
| BoxGeometry / SphereGeometry 等の組み込みジオメトリを使いたい | geometries | [references/geometries/README.md](references/geometries/README.md) |
| ExtrudeGeometry / LatheGeometry でカスタム形状を作りたい | geometries | [references/geometries/README.md](references/geometries/README.md) |
| MeshStandardMaterial / MeshPhysicalMaterial で PBR マテリアルを設定したい | materials | [references/materials/README.md](references/materials/README.md) |
| ShaderMaterial / RawShaderMaterial でカスタム GLSL を書きたい | materials | [references/materials/README.md](references/materials/README.md) |
| WebGPU 向けノードマテリアルクラス (node-materials) を使いたい | materials | [references/materials/README.md](references/materials/README.md) |
| DirectionalLight / PointLight / SpotLight でシーンを照らしたい | lights | [references/lights/README.md](references/lights/README.md) |
| AmbientLight で間接光を設定したい（LightProbe は r188 で非推奨） | lights | [references/lights/README.md](references/lights/README.md) |
| DirectionalLightShadow / PointLightShadow / SpotLightShadow で影の設定を調整したい | lights | [references/lights/README.md](references/lights/README.md) |
| IESSpotLight / ProjectorLight で特殊な投光パターンを扱いたい | lights | [references/lights/README.md](references/lights/README.md) |
| AxesHelper / GridHelper / CameraHelper でデバッグ補助を表示したい | helpers | [references/helpers/README.md](references/helpers/README.md) |
| SkeletonHelper / DirectionalLightHelper でアニメーションやライトを可視化したい | helpers | [references/helpers/README.md](references/helpers/README.md) |
| Mesh / Group / Sprite を配置・操作したい | objects | [references/objects/README.md](references/objects/README.md) |
| InstancedMesh で多数オブジェクトを1ドローコールで描画したい | objects | [references/objects/README.md](references/objects/README.md) |
| SkinnedMesh / Skeleton でスケルタルアニメーションを扱いたい | objects | [references/objects/README.md](references/objects/README.md) |
| Texture / CubeTexture / VideoTexture を設定したい | textures | [references/textures/README.md](references/textures/README.md) |
| DataTexture / DepthTexture でオフスクリーン処理をしたい | textures | [references/textures/README.md](references/textures/README.md) |
| StorageTexture でコンピュートシェーダーの書き込み先を用意したい | textures | [references/textures/README.md](references/textures/README.md) |
| TextureLoader / LoadingManager で読み込み進捗を管理したい | loaders | [references/loaders/README.md](references/loaders/README.md) |
| FileLoader / ObjectLoader / MaterialLoader を使いたい | loaders | [references/loaders/README.md](references/loaders/README.md) |
| GLTFLoader で .gltf / .glb モデルを読み込みたい | loaders-addons | [references/loaders-addons/README.md](references/loaders-addons/README.md) |
| DRACOLoader / KTX2Loader で圧縮アセットを扱いたい | loaders-addons | [references/loaders-addons/README.md](references/loaders-addons/README.md) |
| FBXLoader / OBJLoader / STLLoader で他形式モデルを読み込みたい | loaders-addons | [references/loaders-addons/README.md](references/loaders-addons/README.md) |
| AnimationMixer でアニメーションクリップを再生・フェード・クロスフェードしたい | animation | [references/animation/README.md](references/animation/README.md) |
| AnimationClip / KeyframeTrack でアニメーションを手動作成したい | animation | [references/animation/README.md](references/animation/README.md) |
| Vector3 / Matrix4 / Quaternion / Euler で座標変換を行いたい | math | [references/math/README.md](references/math/README.md) |
| Color / Box3 / Sphere / Frustum を使いたい | math | [references/math/README.md](references/math/README.md) |
| WebGLRenderer / WebGPURenderer を初期化・設定したい | renderers | [references/renderers/README.md](references/renderers/README.md) |
| WebGLRenderTarget でオフスクリーンレンダリング・ポストプロセスをしたい | renderers | [references/renderers/README.md](references/renderers/README.md) |
| WebXRManager で VR / AR セッションを管理したい | renderers | [references/renderers/README.md](references/renderers/README.md) |
| Renderer 基底クラスの共通 API を確認したい | renderers | [references/renderers/README.md](references/renderers/README.md) |
| Info でドローコール数・メモリ使用量を統計取得したい | renderers | [references/renderers/README.md](references/renderers/README.md) |
| GPUTimer で GPU 時間を計測したい | renderers | [references/renderers/README.md](references/renderers/README.md) |
| RenderPipeline でエフェクトチェーンを構築したい (PostProcessing は r183 で deprecated の互換ラッパー) | renderers | [references/renderers/README.md](references/renderers/README.md) |
| StorageBufferAttribute / StorageInstancedBufferAttribute / IndirectStorageBufferAttribute / Storage3DTexture で WebGPU コンピュート用バッファを用意したい | renderers | [references/renderers/README.md](references/renderers/README.md) |
| WebGPURenderer 用の CubeRenderTarget / CanvasTarget / ReadbackBuffer を使いたい | renderers | [references/renderers/README.md](references/renderers/README.md) |
| Audio / AudioListener / PositionalAudio で 3D サウンドを再生したい | audio | [references/audio/README.md](references/audio/README.md) |
| PMREMGenerator で環境マップを生成したい、DataUtils / TextureUtils を使いたい | extras | [references/extras/README.md](references/extras/README.md) |
| LightShadow でシャドウ共通設定を確認したい | lights | [references/lights/README.md](references/lights/README.md) |
| NodeObjectLoader / NodeMaterialLoader などノード系 Loader を使いたい | loaders | [references/loaders/README.md](references/loaders/README.md) |
| Interpolant 派生クラス / FrustumArray を使いたい | math | [references/math/README.md](references/math/README.md) |
| TextureSource でテクスチャのデータ共有を扱いたい (Source は r186 で deprecated) | textures | [references/textures/README.md](references/textures/README.md) |
| PassNode / MRTNode / ToneMappingNode / ShadowNode / Viewport*Node で TSL ポストプロセス・シャドウを組み立てたい | nodes | [references/nodes/README.md](references/nodes/README.md) |
| OrbitControls / TrackballControls でカメラを操作したい | controls | [references/controls/README.md](references/controls/README.md) |
| TransformControls / DragControls でオブジェクトをインタラクティブに操作したい | controls | [references/controls/README.md](references/controls/README.md) |
| Controls (抽象基底) の継承関係・独自コントロールを実装したい | extras | [references/extras/README.md](references/extras/README.md) |
| Curve / Shape / Path で 2D/3D 曲線・輪郭を扱いたい | extras | [references/extras/README.md](references/extras/README.md) |
| CatmullRomCurve3 / CubicBezierCurve でスプライン・ベジェ曲線を作りたい | extras | [references/extras/README.md](references/extras/README.md) |
| TSL (Three.js Shading Language) でノードベースシェーダーを構築したい | nodes | [references/nodes/README.md](references/nodes/README.md) |
| UniformNode / TextureNode / MathNode で TSL ノードを組み立てたい | nodes | [references/nodes/README.md](references/nodes/README.md) |
| ComputeNode / StorageBufferNode で WebGPU コンピュートシェーダーを書きたい | nodes | [references/nodes/README.md](references/nodes/README.md) |
| PhysicalLightingModel / LightingModel でカスタムライティングモデルを実装したい | nodes | [references/nodes/README.md](references/nodes/README.md) |
| 典型的な使い方・実装パターン (EffectComposer / RenderPipeline 含む) を確認したい | samples | [samples/README.md](samples/README.md) |
| インストール・Vite セットアップ・import パターン・Draco 設定を知りたい | scripts | [scripts/README.md](scripts/README.md) |
