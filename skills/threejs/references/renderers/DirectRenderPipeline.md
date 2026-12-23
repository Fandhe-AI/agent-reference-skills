# DirectRenderPipeline

An alternative render pipeline (extends `RenderPipeline`) that applies output processing directly in material shaders. This avoids the intermediate framebuffer and output pass used by `Renderer`.

## Signature / Usage

```js
const renderPipeline = new DirectRenderPipeline( renderer );
renderPipeline.render( scene, camera );
```

```js
new DirectRenderPipeline( renderer: Renderer, outputNode: Node<vec4> )
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| renderer | Renderer | A reference to the renderer (constructor parameter). |
| outputNode | Node<vec4> | Optional output node (constructor parameter). |
| isDirectRenderPipeline | boolean (readonly) | Type-test flag. Default `true`. |

## Methods

| Name | Description |
|------|-------------|
| `.render( scene: Object3D, camera: Camera )` | Renders the scene with output processing applied directly in material shaders. Overrides `RenderPipeline#render`. |

## Notes

- This module can only be used with `WebGPURenderer`.
- Inherits from `RenderPipeline`.
- Limitation: blending of transparent materials is incorrect since it happens after output processing.
- Limitation: materials that sample the framebuffer, such as transmissive materials, are not supported.
- Limitation: with the WebGL backend, `antialias` has no effect.
- Limitation: `Renderer#compileAsync` does not compile the pipelines used by this module.
- Source: https://threejs.org/docs/pages/DirectRenderPipeline.html (three.js r188, `src/renderers/common/DirectRenderPipeline.js`; JSDoc from tag r188 / commit ef8cc64)

## Related

- [RenderPipeline](./RenderPipeline.md)
- [Renderer](./Renderer.md)
- [WebGPURenderer](./WebGPURenderer.md)
