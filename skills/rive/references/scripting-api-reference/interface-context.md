# Context (interfaces.Context)

Bridges a script and the Rive runtime: view model access, asset retrieval, rendering surfaces, and update scheduling. Passed as the second argument to `init(self, context)` and other lifecycle functions across all protocols.

## Signature / Usage

```lua
function init(self: MyNode, context: Context): boolean
  local vmi = context:viewModel()
  self.myImage = context:image('myImage')
  self.myBlob = context:blob('myBlob')
  return true
end

function update(self: MyNode, context: Context)
  context:markNeedsUpdate()
end
```

## Options / Props

| Member | Description |
| --- | --- |
| `markNeedsUpdate()` | Flags the node for re-evaluation next frame; ignored if called from `update()` |
| `viewModel() -> ViewModel?` | ViewModel bound to the node's immediate data context |
| `rootViewModel() -> ViewModel?` | ViewModel attached to the root artboard |
| `globalViewModel(name: string) -> ViewModel?` | The global ViewModel with the given name, or nil if there is none by that name or none is currently bound. Global view models are shared, singleton-like view models addressed by name rather than through the node's data context |
| `globalViewModelNames() -> {string}` | Names of all global view models defined in the file; pass any to `globalViewModel` |
| `dataContext() -> DataContext?` | DataContext for the node, for navigating parent contexts |
| `image(name) -> Image?` | Fetches a named image asset |
| `blob(name) -> Blob?` | Fetches a named raw binary data asset |
| `audio(name) -> AudioSource?` | Fetches a named audio asset |
| `canvas(desc?) -> Canvas` | Creates a 2D canvas for Renderer drawing |
| `gpuCanvas(desc?) -> GPUCanvas` | Creates a GPU presentation target for custom render passes / MSAA |
| `shader(name) -> Shader?` | Fetches a compiled shader asset for a `GPUPipeline` |
| `gpuTarget() -> GPUTarget?` | Rive's render target: passes into it land under all of Rive's content. Cannot be sampled and starts each frame undefined, so the first pass must clear or cover it; with a sampleCount of 1 it can resolve a script's MSAA texture. On a frame the host hides it, `view` is nil and passes into it drop. Nil where the host can never expose one; keep a `gpuCanvas` and draw its image instead |
| `features() -> GPUFeatures` | Queries GPU capabilities/limits for the current backend |
| `decodeImage(data: buffer) -> Promise` | Decodes PNG/JPEG/WebP data into a `DecodedImage` |
| `loadImage(data: buffer) -> Promise<Image>` | Decodes PNG/JPEG/WebP data into an `Image`, the same kind an image asset gives: draw it with `drawImage` or assign it to a view model image property. Native runtimes decode on the calling thread and the Promise rejects with "failed to decode image data" on bad bytes; web runtimes, the editor and the CLI preview decode in the background, so the `Image` has width and height 0 until decoded and undecodable bytes give an `Image` that never draws |
| `artboard() -> ArtboardView?` | The artboard this script's object lives in, to walk and move its nodes; nil for converters, interpolators, listener actions and transition conditions. Kept nodes read as the identity and take no writes once the object is gone. See [artboard-view.md](./artboard-view.md) |
| `node() -> NodeData?` | This script's object as a node, to reach its parent and siblings; nil when the object is not a transform (path effects and objects without an artboard) |
| `bindableArtboard(name: string?) -> BindableArtboard?` | One of this file's own artboards (the default artboard when `name` is nil; nil if none). Assign it to a view model artboard property (`ViewModel:getArtboard`); for an artboard of another file use `decodeFile` and `RiveFile:bindableArtboard`. See [interface-rive-file.md](./interface-rive-file.md) |

## Notes

- `context:log(message)` logs through the host (CLI watch log and problems surface, editor console) and is available on both script backends. `context.log('hello')` in the official snippet is the dot form; the other members are called with `:`.
- `canvas(desc?)` / `gpuCanvas(desc?)`: omitting the descriptor (or passing width/height `0`) creates a deferred canvas with no backing texture; call `canvas:resize(w, h)` once the size is known. While deferred, `canvas.image` is nil and `width` / `height` report 0, and `beginFrame()` (or `colorView()` on a GPU canvas) raises an error pointing to `resize()`.
- Source: https://rive.app/docs/scripting/api-reference/interfaces/context.md (fetched 2026-12-10)

## Related

- [data-binding.md](./data-binding.md)
- [interface-view-model.md](./interface-view-model.md)
- [gpu-core.md](./gpu-core.md)
- [interface-decoded-image.md](./interface-decoded-image.md)
- [artboard-view.md](./artboard-view.md)
- [interface-rive-file.md](./interface-rive-file.md)
