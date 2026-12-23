# Post-Processing with RenderPipeline

WebGPURenderer で RenderPipeline・`pass()`・`bloom()` を組み合わせてポストプロセスを適用する。

```javascript
import * as THREE from 'three/webgpu';
import { pass } from 'three/tsl';
import { bloom } from 'three/addons/tsl/display/BloomNode.js';

const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera( 40, window.innerWidth / window.innerHeight, 1, 100 );
camera.position.set( - 5, 2.5, - 3.5 );

const renderer = new THREE.WebGPURenderer( { antialias: true } );
renderer.setPixelRatio( window.devicePixelRatio );
renderer.setSize( window.innerWidth, window.innerHeight );
renderer.setAnimationLoop( animate );
document.body.appendChild( renderer.domElement );

const renderPipeline = new THREE.RenderPipeline( renderer );

const scenePass = pass( scene, camera );
const scenePassColor = scenePass.getTextureNode( 'output' );

const bloomPass = bloom( scenePassColor );

renderPipeline.outputNode = scenePassColor.add( bloomPass );

function animate() {

	renderPipeline.render(); // renderer.render( scene, camera ) の代わり

}
```

## Notes

- 出典は r186 の `webgpu_postprocessing_bloom` 例と Post-Processing with WebGPURenderer マニュアル。例のページ https://threejs.org/examples/#webgpu_postprocessing_bloom 、r186 のソース https://github.com/mrdoob/three.js/blob/r186/examples/webgpu_postprocessing_bloom.html 、マニュアル https://github.com/mrdoob/three.js/blob/r186/manual/pages/webgpu-postprocessing.html （公開 URL は https://threejs.org/manual/#en/webgpu-postprocessing ）。例中の `Inspector` / `toInspector()` / MSAA 用 `config` は省略している。r187 のタグ（https://github.com/mrdoob/three.js/blob/r187/examples/webgpu_postprocessing_bloom.html と同マニュアル）で r186 と差分が無いことを確認済み（取得日 2026-11-14）。r188 のタグ（commit ef8cc64）でも例 https://github.com/mrdoob/three.js/blob/r188/examples/webgpu_postprocessing_bloom.html は r187 と差分が無いことを確認済み（取得日 2026-12-23）
- `RenderPipeline` は `EffectComposer` を置き換える。import は `three/webgpu`（`three` ではない）で、`pass` は `three/tsl`、エフェクトノードは `three/addons/tsl/display/` から読み込む
- `bloomPass.threshold.value` / `.strength.value` / `.radius.value` で実行時にパラメーターを変更できる
- `PostProcessing` は r183 で `RenderPipeline` に改名（Migration Guide 182 → 183）。WebGLRenderer 向けは `post-processing-effect-composer` を参照
- ポストプロセス使用時、トーンマッピングと色空間変換はチェーン末尾で自動適用される（無効化は `renderPipeline.outputColorTransform = false`）
