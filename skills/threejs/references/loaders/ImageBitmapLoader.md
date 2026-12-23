# ImageBitmapLoader

Loads images as `ImageBitmap` objects, providing an asynchronous and resource-efficient path for preparing textures. Unlike `ImageLoader`, it does not use the HTML `Image` element.

## Signature / Usage

```js
const loader = new THREE.ImageBitmapLoader();
loader.setOptions( { imageOrientation: 'flipY', premultiplyAlpha: 'none' } );
const imageBitmap = await loader.loadAsync( 'image.png' );
const texture = new THREE.Texture( imageBitmap );
texture.needsUpdate = true;
```

## Properties

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `isImageBitmapLoader` | boolean | `true` | Read-only type flag |
| `options` | Object | `{ premultiplyAlpha: 'none' }` | Options passed to `createImageBitmap()` |

## Methods

| Method | Returns | Description |
|--------|---------|-------------|
| `load(url, onLoad, onProgress, onError)` | — | Load an image as ImageBitmap from URL |
| `loadAsync(url, onProgress)` | Promise\<ImageBitmap\> | Promise-based load |
| `setOptions(options)` | ImageBitmapLoader | Set `createImageBitmap()` options; replaces the current options (including the default `premultiplyAlpha: 'none'`), not merged. `colorSpaceConversion` is always `'none'` |
| `abort()` | ImageBitmapLoader | Abort ongoing fetch requests |

## Notes

- Since r184, `load()` has no return value; always retrieve the image bitmap through the `onLoad` callback (or use `loadAsync()`) (https://github.com/mrdoob/three.js/pull/33380).
- `Texture#flipY` and `Texture#premultiplyAlpha` are **ignored** with ImageBitmap in `WebGLRenderer` and the WebGL backend of `WebGPURenderer` (the WebGPU backend applies them). Configure these via `setOptions()` before loading instead.
- When Cache is enabled, different options for the same URL may return a stale cached result — the cache key is URL only.
- To match default `TextureLoader` behaviour, use `{ imageOrientation: 'flipY', premultiplyAlpha: 'none' }`.
- Source: https://threejs.org/docs/pages/ImageBitmapLoader.html (three.js r188, `src/loaders/ImageBitmapLoader.js`; JSDoc from tag r188 / commit ef8cc64)

## Related

- [Loader](./Loader.md)
- [ImageLoader](./ImageLoader.md)
- [TextureLoader](./TextureLoader.md)
