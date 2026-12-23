# CompressedTextureLoader

Abstract base class for loaders that handle compressed GPU texture formats (S3TC, ASTC, ETC, etc.). Concrete subclasses must implement `parse()`. Returns a `CompressedTexture`.

## Signature / Usage

```js
// Use a concrete subclass — e.g., DDSLoader
import { DDSLoader } from 'three/addons/loaders/DDSLoader.js';
const loader = new DDSLoader();
const texture = await loader.loadAsync( 'textures/compressed.dds' );
```

## Methods

| Method | Returns | Description |
|--------|---------|-------------|
| `load(url, onLoad, onProgress, onError)` | CompressedTexture | Load a compressed texture. `url` is a path/URL or data URI, or an array of six URLs (one per cube face) for a compressed cube texture |
| `loadAsync(url, onProgress)` | Promise\<CompressedTexture\> | Promise-based load |
| `parse(buffer)` | TexData | Abstract. Parse raw binary data into mipmap/format descriptor |

## TexData structure (returned by `parse()`)

| Field | Type | Description |
|-------|------|-------------|
| `width` | number | Width of base mip |
| `height` | number | Height of base mip |
| `format` | number | GPU texture format constant |
| `mipmaps` | Array | Array of `{data, width, height}` objects |
| `mipmapCount` | number | Total number of mipmaps |
| `isCubemap` | boolean | Whether the data represents a cubemap |

## Notes

- Source: https://threejs.org/docs/pages/CompressedTextureLoader.html (three.js r188, `src/loaders/CompressedTextureLoader.js`; JSDoc from tag r188 / commit ef8cc64)

## Related

- [Loader](./Loader.md)
- [DataTextureLoader](./DataTextureLoader.md)
