# Draco

Draco コンプレッサー用デコーダーのセットアップと DRACOLoader の設定

## デコーダーファイルを public ディレクトリにコピー

```sh
cp -r node_modules/three/examples/jsm/libs/draco/ public/draco/
```

`public/draco/` に配置することで、Vite 開発サーバーおよびビルド後の本番環境から `/draco/` としてアクセスできる。

## DRACOLoader のセットアップ（ローカルデコーダー使用）

```js
import { DRACOLoader } from 'three/addons/loaders/DRACOLoader.js';

const dracoLoader = new DRACOLoader();
dracoLoader.setDecoderPath('/draco/');
```

`setDecoderPath()` はパス文字列のほか、各デコーダーファイルの URL を持つオブジェクト `{ js, wasm }` も受け取る（JSDoc の型は `string|{js:string, wasm:string}`）。オブジェクトで渡すと JS 版デコーダーへのフォールバックは無く、WebAssembly が必須。呼ばない場合は、three に同梱の `examples/jsm/libs/draco/` を `import.meta.url` からの相対で参照する。

## DRACOLoader のセットアップ（CDN デコーダー使用）

```js
import { DRACOLoader } from 'three/addons/loaders/DRACOLoader.js';

const dracoLoader = new DRACOLoader();
dracoLoader.setDecoderPath('https://www.gstatic.com/draco/versioned/decoders/1.4.3/');
```

## GLTFLoader と組み合わせた使用例

```js
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { DRACOLoader } from 'three/addons/loaders/DRACOLoader.js';

const loader = new GLTFLoader();
const dracoLoader = new DRACOLoader();
dracoLoader.setDecoderPath('/draco/');
loader.setDRACOLoader(dracoLoader);

const gltf = await loader.loadAsync('models/gltf/duck/duck.gltf');
scene.add(gltf.scene);
```

`KHR_draco_mesh_compression` 拡張で圧縮された glTF アセットをデコードするには `setDRACOLoader()` が必要。`/draco/` は冒頭でコピーした `public/draco/` を指す。

## DRACOLoader 単体での .drc ファイル読み込み

```js
import { DRACOLoader } from 'three/addons/loaders/DRACOLoader.js';

const loader = new DRACOLoader();
loader.setDecoderPath('/draco/');
const geometry = await loader.loadAsync('models/draco/bunny.drc');
geometry.computeVertexNormals(); // 法線が含まれない場合に計算
loader.dispose();
```

## リソースの解放

```js
dracoLoader.dispose();
```

デコーダーの使用終了後に呼び出す。

## Notes

- `setDecoderConfig()` は r185 で deprecated（Migration Guide 184 → 185）。r188 のソースの警告文では r194 で削除予定。将来 `DRACOLoader` は WASM のみを使用する予定。
- Source: https://github.com/mrdoob/three.js/blob/r188/examples/jsm/loaders/DRACOLoader.js（タグ r188、2026-12-24 取得）
