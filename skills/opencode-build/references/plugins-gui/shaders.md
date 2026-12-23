---
source: https://opencode.ai/docs/build/plugins/gui/#wgsl-shaders-and-colormatrix-filters
---

# Shaders and filters

Apply color filters and custom WGSL fragment shaders to a subtree or a region of the window.

## Signature / Usage

`ui.shader({ filter })` and `Shaders.SetWindowFilter` run composable zero-layer sRGB `ColorMatrix` adjustments on both
desktop and `wasm32`. Subtree filters and the `content`, `sidebar`, and `timeline` targets need no capability. Targeting
the whole `window` requires `shaders` so a plugin cannot black out the window chrome and Settings.

For custom WGSL fragment shaders on desktop, declare `capabilities = ["shaders"]` and put a `.wgsl` file in your plugin
folder.

```wgsl title="gui/crt.wgsl"
@fragment
fn fs_main(in: RuneShaderIn) -> @location(0) vec4<f32> {
  let strength = rune_param(0u);
  let scan = 1.0 - 0.12 * strength * (0.5 + 0.5 * sin(in.pos.y * 3.14159));
  let rgb = rune_sample_srgb(in.uv).rgb * scan;
  return rune_from_srgb(vec4<f32>(rgb, 1.0));
}
```

Load the shader, allocate a live uniform block when you want smooth updates without rebuilding the UI tree, and attach
it to a target or pass it to `ui.shader`.

```ts title="gui/init.ts"
const Shaders = ctx.GetService("Shaders")
const crt = Shaders.Load("crt.wgsl")
const uniforms = Shaders.Uniforms([0.8])
const handle = crt ? Shaders.SetWindowShader("window", { shader: crt, uniformId: uniforms }) : null
if (uniforms) Shaders.SetUniforms(uniforms, [0.5])
```

- The injected `u_rune` uniform exposes `size`, `pixel_size`, `layer_offset`, `layer_size`, `scale`, `time`,
  `param_count`, `srgb_blend`, `params`, and `tex`.
- Prelude helpers include `rune_sample`, `rune_sample_srgb`, `rune_to_srgb`, `rune_from_srgb`, `rune_param(0..63)`,
  `rune_tex0` through `rune_tex3`, `rune_tex0_srgb` through `rune_tex3_srgb`, and `rune_tex_size`.
- Limits per plugin are 64 KiB of WGSL source, 16 live shaders, 64 live uniform blocks of 64 floats each, 16 active
  window shaders, 16 active window filters, and 4 indexed auxiliary textures. `ColorFilterSpec.matrix` must contain
  exactly 20 finite numbers.
- `clock` defaults to `false` so static shaders let the window go idle. The highest `order` wins per target, and pointer
  hit-testing stays in unwarped layout coordinates.
- On `wasm32`, `ui.shader` renders children unshaded while still applying `filter`. Active window shaders and filters
  are removed on `Withdraw()`, `Release()`, reload, disable, or window close.

## Options / Props

### Shaders service

Custom WGSL fragment shaders (desktop, requires the high-impact `shaders` capability) and zero-layer `ColorMatrix` filters (desktop and `wasm32`). Active window shaders and filters survive dormant VM sleep and are automatically reaped on reload, disable, or window close. Halves: window. Since 1.22.

| Member | Type | Description |
| --- | --- | --- |
| `.Create` | `(source: string, entryPoint?: string) => string \| null` | Registers a WGSL fragment shader (max 64 KiB; `entryPoint` ASCII identifier <= 128 chars, default `"fs_main"`; max 16 per plugin). Returns `null` if rejected or on `wasm32`. Since 1.22. Requires capability: `"shaders"`. Desktop only. |
| `.Load` | `(relPath: string, entryPoint?: string) => string \| null` | Loads a bundled `.wgsl` file from this plugin's own folder/archive and registers it with the same limits as `Create`. Since 1.22. Requires capability: `"shaders"`. Desktop only. |
| `.Release` | `(id: string) => boolean` | Releases a shader owned by this plugin and withdraws any active `SetWindowShader` referencing it. Since 1.22. Requires capability: `"shaders"`. Desktop only. |
| `.Status` | `(id: string) => ShaderStatus` | Returns the shader's asynchronous GPU compilation status (`"pending"`, `"ready"`, `"failed"`, or `"missing"`), recording a reactive dependency during renders. Since 1.22. Requires capability: `"shaders"`. Desktop only. |
| `.Uniforms` | `(values?: number[]) => string \| null` | Allocates a live 64-float uniform block (16 `vec4<f32>` slots, max 64 blocks per plugin) for zero-rebuild GPU updates. Non-finite values become `0`. Since 1.22. Desktop only. |
| `.SetUniforms` | `(id: string, values: number[], offset?: number) => boolean` | Updates floats in a live uniform block starting at `offset` (default `0`, clamped to 64 floats) with zero view rebuilds. Since 1.22. Desktop only. |
| `.ReleaseUniforms` | `(id: string) => boolean` | Releases a live uniform block owned by this plugin. Since 1.22. Desktop only. |
| `.SetWindowShader` | `(target: ShaderTarget, spec: WindowShaderSpec) => Contribution` | Attaches a custom WGSL shader to a shell region (`window`, `content`, `sidebar`, or `timeline`). Highest `order` wins per target; no-op on `wasm32`. Since 1.22. Requires capability: `"shaders"`. Desktop only. |
| `.SetWindowFilter` | `(target: ShaderTarget, filter: ColorFilterSpec, order?: number) => Contribution` | Attaches a zero-layer `ColorMatrix` filter to a shell region on desktop and `wasm32`. Targeting `"content"`, `"sidebar"`, or `"timeline"` requires no capability; targeting `"window"` requires `shaders` so an untrusted plugin cannot obscure the full window and Settings chrome. Multiple filters compose in ascending `order`. Since 1.22. |

### ShaderTarget

Shell region a plugin window shader or color filter attaches to.

| Value | Meaning |
| --- | --- |
| `"window"` | The entire window root. Since 1.22. |
| `"content"` | The main content column (excluding `window.top`/`bottom`/`right` slots). Since 1.22. |
| `"sidebar"` | The navigation sidebar surface when mounted. Since 1.22. |
| `"timeline"` | The active session's timeline container. Since 1.22. |

### WindowShaderSpec

Configuration passed to `Shaders.SetWindowShader`.

| Field | Type | Description |
| --- | --- | --- |
| `shader` | `string` | Shader id returned by `Shaders.Create` or `Shaders.Load` (must belong to this plugin). Since 1.22. |
| `uniforms` | `number[] \| undefined` | Up to 64 static float parameters packed into `u_rune.params` (`rune_param(k)`). Non-finite values become `0`. Since 1.22. |
| `uniformId` | `string \| undefined` | Live uniform block id from `Shaders.Uniforms` (takes precedence over `uniforms` for zero-rebuild GPU updates). Since 1.22. |
| `textures` | `(ImageId \| string \| ShaderTextureRef)[] \| undefined` | Up to 4 auxiliary `Images` handles bound to `t_tex0`..`t_tex3`. Since 1.22. |
| `clock` | `boolean \| undefined` | Enable the runtime animation clock (`u_rune.time`). Defaults to `false` so static shaders let the window go idle. Since 1.22. |
| `pending` | `ShaderPending \| undefined` | Display mode while compiling (`"unshaded"` default or `"hidden"`). Since 1.22. |
| `order` | `number \| undefined` | Priority when multiple plugins target the same region. Highest `order` wins. Since 1.22. |

### ColorFilterSpec

Composable sRGB color-matrix filter (zero offscreen layer; works on desktop and `wasm32`).

| Field | Type | Description |
| --- | --- | --- |
| `grayscale` | `number \| undefined` | Grayscale amount in `0..=1`. Since 1.22. |
| `sepia` | `number \| undefined` | Sepia amount in `0..=1`. Since 1.22. |
| `saturate` | `number \| undefined` | Saturation multiplier (`1` = unchanged, `>= 0`). Since 1.22. |
| `contrast` | `number \| undefined` | Contrast multiplier (`1` = unchanged, `>= 0`). Since 1.22. |
| `brightness` | `number \| undefined` | Brightness multiplier (`1` = unchanged, `>= 0`). Since 1.22. |
| `invert` | `number \| undefined` | Inversion amount in `0..=1`. Since 1.22. |
| `hueRotate` | `number \| undefined` | Hue rotation angle in degrees. Since 1.22. |
| `opacity` | `number \| undefined` | Opacity multiplier in `0..=1`. Since 1.22. |
| `matrix` | `number[] \| undefined` | Raw 20-element 4x5 row-major sRGB color matrix (must contain exactly 20 finite numbers; applied after named adjustments). Since 1.22. |

### UiShaderProps

`ui.shader` props: wraps children in a custom WGSL fragment shader (desktop, requires `shaders`) and/or a `ColorMatrix` filter (desktop and `wasm32`).

Also takes every field of `UiBoxProps`.

| Field | Type | Description |
| --- | --- | --- |
| `shader` | `string \| undefined` | Shader id owned by this plugin (from `Shaders.Create` or `Shaders.Load`). Requires `shaders` capability; ignored on `wasm32`. Since 1.22. |
| `uniforms` | `number[] \| undefined` | Up to 64 static float parameters packed into `u_rune.params`. Since 1.22. |
| `uniformId` | `string \| undefined` | Live uniform block id from `Shaders.Uniforms` (takes precedence over `uniforms`). Since 1.22. |
| `textures` | `(ImageId \| string \| ShaderTextureRef)[] \| undefined` | Up to 4 auxiliary `Images` handles bound to `t_tex0`..`t_tex3`. Since 1.22. |
| `clock` | `boolean \| undefined` | Enable `u_rune.time`. Defaults to `false`. Since 1.22. |
| `pending` | `ShaderPending \| undefined` | Fallback while compiling (`"unshaded"` or `"hidden"`). Since 1.22. |
| `filter` | `ColorFilterSpec \| undefined` | Optional `ColorMatrix` filter applied on both desktop and `wasm32` without requiring `shaders`. Since 1.22. |

## Notes

- `Shaders.Uniforms` can return `null`, but `uniformId` accepts only a string or `undefined`. Under `strict`, pass `uniformId: uniforms ?? undefined`.
- A slow or infinite fragment loop can stall or reset the GPU driver.
- Experimental: the GUI plugin API may change between releases.
- Source: https://opencode.ai/docs/build/plugins/gui/#wgsl-shaders-and-colormatrix-filters (OpenCode v2.6.7, tag `v2.6.7`, commit e78283a, retrieved 2026-12-23)
- Source: https://github.com/anomalyco/opencode/blob/v2.6.7/packages/desktop/crates/opencode-plugin-spec/docs/api.md (OpenCode v2.6.7, tag `v2.6.7`, commit e78283a, retrieved 2026-12-23)
- Source: https://github.com/anomalyco/opencode/blob/v2.6.7/packages/desktop/crates/opencode-plugin-spec/docs/writing-a-plugin.md (OpenCode v2.6.7, tag `v2.6.7`, commit e78283a, retrieved 2026-12-23)
- OpenCode GUI plugins are distinct from Claude Code plugins (anthropic-claude-code-extend).

## Related

- [Build UI](./build-ui.md)
- [Capabilities](./capabilities.md)
