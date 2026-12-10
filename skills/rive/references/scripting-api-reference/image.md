# Image / ImageSampler / ImageFilter / ImageWrap

`Image` is a drawable image resource (obtained via `context:image('name')`). `ImageSampler` configures the wrapping/filtering used when an `Image` is drawn or sampled.

## Signature / Usage

```lua
function init(self: DrawImage, context: Context): boolean
  self.myImage = context:image('myImage')
  self.sampler = ImageSampler('clamp', 'clamp', 'bilinear')
  return true
end

function draw(self: DrawImage, renderer: Renderer)
  renderer:drawImage(self.myImage, self.sampler, 'srcOver', 1)
end
```

## Options / Props

| Member | Description |
| --- | --- |
| `Image.width` / `Image.height` | Image dimensions; `0` until decoded (web runtimes and the CLI preview decode after `init`, so read them when used, not once in `init`) |
| `Image.fromPixels(width, height, data: buffer) -> Image?` | Static. Makes an image from `width * height` premultiplied RGBA8 pixels (the layout of `DecodedImage.data`); the runtime keeps its own copy and builds mipmaps on the GPU. Nil when `data` is not `width * height * 4` bytes or the renderer cannot make images from pixels. Sizes past the GPU texture limit are not always caught (on the web the image comes back but draws nothing); 4096 or less per side is safe on most devices |
| `Image:view() -> GPUTextureView` | GPU texture view for sampling in WGSL shaders (GPU-canvas contexts only). An image asset's view samples its pixels once decoded; on the web that is after `init`, so take the view once `width` is above 0 |
| `ImageSampler(wrapX: ImageWrap, wrapY: ImageWrap, filter: ImageFilter)` | Constructor: sampling parameters for drawing an image |
| `ImageWrap` (enum) | `clamp`, `repeat`, `mirror` — texture coordinate handling outside `[0,1]` |
| `ImageFilter` (enum) | `bilinear`, `nearest` — sampling filter used on scale/transform |

## Notes

- Source: https://rive.app/docs/scripting/api-reference/image/image.md (fetched 2026-12-10)

```lua
local pixels = buffer.create(4)
buffer.writeu32(pixels, 0, 0xFF0000FF) -- opaque red
local red = Image.fromPixels(1, 1, pixels)
```

## Related

- [renderer.md](./renderer.md)
- [interface-decoded-image.md](./interface-decoded-image.md)
- [gpu-textures.md](./gpu-textures.md)
