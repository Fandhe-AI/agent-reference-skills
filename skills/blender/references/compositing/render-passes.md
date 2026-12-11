---
name: Render Passes and AOVs
description: View Layer render pass configuration, Cryptomatte, custom AOVs, and their use in the compositor via Python.
---

# Render Passes and AOVs

Render passes split a render into individual shading components (diffuse, glossy, Z-depth, etc.) for flexible compositing. AOVs (Arbitrary Output Variables) add custom shader data as additional passes.

## Overview

Passes are enabled per View Layer in the Render Properties → View Layer panel. Once enabled, they appear as output sockets on the Render Layers compositor node and are accessible in `bpy.types.ViewLayer`.

## Standard Render Passes

### Combined and Utility

| Pass | `ViewLayer` Property | Description |
|------|---------------------|-------------|
| Combined | `use_pass_combined` (default True) | Full RGBA beauty render |
| Z (Depth) | `use_pass_z` | Distance to nearest surface (0.0–∞) |
| Normal | `use_pass_normal` | Surface normal direction |
| Position | `use_pass_position` | World-space surface position |
| UV | `use_pass_uv` | Texture UV coordinates |
| Vector (Motion) | `use_pass_vector` | Per-pixel motion vector |
| Mist | `use_pass_mist` | Distance-based mist factor (0.0–1.0) |
| Ambient Occlusion | `use_pass_ambient_occlusion` | AO contribution |
| Shadow | `use_pass_shadow` | Shadow contribution |
| Object Index | `use_pass_object_index` | Per-object integer mask |
| Material Index | `use_pass_material_index` | Per-material integer mask |
| Emission | `use_pass_emit` | Emissive light contribution |
| Grease Pencil | `use_pass_grease_pencil` | Grease Pencil render in separate pass |

### Diffuse, Glossy, Transmission, Subsurface

Each light interaction type has three sub-passes:

| Suffix | Meaning |
|--------|---------|
| `_direct` | Direct light contribution |
| `_indirect` | Indirect / bounce light contribution |
| `_color` | Albedo / base color |

Examples: `use_pass_diffuse_direct`, `use_pass_glossy_color`, `use_pass_transmission_indirect`, `use_pass_subsurface_direct`.

## Cryptomatte Passes

Cryptomatte encodes per-pixel object/material/asset IDs for accurate mattes in compositing.

| Property | Type | Default | Description |
|----------|------|---------|-------------|
| `use_pass_cryptomatte_object` | bool | False | Isolate individual objects |
| `use_pass_cryptomatte_material` | bool | False | Isolate individual materials |
| `use_pass_cryptomatte_asset` | bool | False | Isolate objects sharing a parent (asset groups) |
| `use_pass_cryptomatte_accurate` | bool | True | Higher-accuracy cryptomatte (slower) |
| `pass_cryptomatte_depth` | int [2, 16] | 6 | Max unique objects distinguishable per pixel |

Use the Cryptomatte compositor node (`CompositorNodeCryptomatteV2`) to pick mattes interactively from the passes.

## Custom AOVs (Arbitrary Output Variables)

AOVs let shader graphs write arbitrary color or scalar data into named render passes.

### Setup Steps

1. In the View Layer properties → Passes → Shader AOVs panel, click **+** to add an AOV and give it a name (e.g., `"MyColor"`).
2. In a material shader graph, add a **AOV Output** node (`ShaderNodeOutputAOV`), set its name to match, and route a Color or Value into it.
3. After rendering, the named pass appears as an output socket on the Render Layers compositor node.

## Python API Mapping

### Enabling Passes

```python
import bpy

scene = bpy.context.scene
vl = scene.view_layers["ViewLayer"]   # bpy.types.ViewLayer

# Utility passes
vl.use_pass_z            = True
vl.use_pass_normal       = True
vl.use_pass_mist         = True
vl.use_pass_ambient_occlusion = True

# Diffuse / Glossy
vl.use_pass_diffuse_direct   = True
vl.use_pass_diffuse_color    = True
vl.use_pass_glossy_direct    = True

# Emission
vl.use_pass_emit = True

# Cryptomatte
vl.use_pass_cryptomatte_object   = True
vl.use_pass_cryptomatte_material = True
vl.pass_cryptomatte_depth        = 6
```

### Adding an AOV via Python

```python
# Add a custom AOV named "MyColor" to the active view layer
vl = bpy.context.scene.view_layers["ViewLayer"]
aov = vl.aovs.add()
aov.name = "MyColor"
aov.type = 'COLOR'   # 'COLOR' or 'VALUE'
```

### Accessing Pass Sockets in Compositor

Use `get_compositor_tree()` from [compositor-nodes.md](./compositor-nodes.md) to obtain the tree in a version-safe, idempotent way. After clearing existing nodes, create a Render Layers node explicitly.

```python
import bpy

scene = bpy.context.scene
tree, links = get_compositor_tree(scene)
nodes = tree.nodes
nodes.clear()

# Always create Render Layers explicitly — never assume default nodes exist
rl = nodes.new("CompositorNodeRLayers")
rl.scene = scene

# Access enabled pass outputs by name (not by index — enabled passes shift indices)
z_socket      = rl.outputs["Depth"]
normal_socket = rl.outputs["Normal"]
diffuse_dir   = rl.outputs["Diffuse Direct"]   # 5.0+ name; 'DiffDir' before 5.0
aov_socket    = rl.outputs["MyColor"]   # custom AOV
```

## Render pass names (RE_PASSNAME_*, DNA_scene_enums.h v5.2.5)

These are the internal render pass names from the `RE_PASSNAME_*` defines in `DNA_scene_enums.h` (v5.2.5). They are not a definition of Render Layers node socket names. Except for the Combined and Cryptomatte rows below, the Render Layers socket name matches the pass name.

| Pass | Pass name / Render Layers socket |
|------|-------------|
| Combined | pass `Combined` -> Render Layers sockets `Image` and `Alpha` (use `rl.outputs["Image"]`) |
| Depth / Vector / Position / Normal / UV | `Depth`, `Vector`, `Position`, `Normal`, `UV` |
| Emission / Shadow / Ambient Occlusion / Environment | `Emission`, `Shadow`, `Ambient Occlusion`, `Environment` |
| Object / Material Index | `Object Index`, `Material Index` |
| Mist | `Mist` |
| Diffuse | `Diffuse Direct`, `Diffuse Indirect`, `Diffuse Color` |
| Glossy | `Glossy Direct`, `Glossy Indirect`, `Glossy Color` |
| Transmission | `Transmission Direct`, `Transmission Indirect`, `Transmission Color` |
| Subsurface | `Subsurface Direct`, `Subsurface Indirect`, `Subsurface Color` |
| Other | `Freestyle`, `Volume Direct`, `Transparent`, `Grease Pencil` |
| Cryptomatte | passes `CryptoObject` / `CryptoAsset` / `CryptoMaterial` -> sockets are numbered per layer, e.g. `CryptoObject00`, `CryptoObject01`, ... |

## Notes

- Source: `DNA_scene_enums.h` at tag v5.2.5 (https://raw.githubusercontent.com/blender/blender/v5.2.5/source/blender/makesdna/DNA_scene_enums.h, retrieved 2026-12-10). The same file at tag v5.2.2 is identical (`diff` of the two raw files, 245 lines each, no differences).
- Renamed (5.0): many pass names were expanded to avoid obscure abbreviations, e.g. `'DiffCol'` -> `'Diffuse Color'`, `'IndexMA'` -> `'Material Index'`, `'Z'` -> `'Depth'` (PR#141675, PR#142731). This breaks scripts and compositing setups that rely on the old names. The Python property stays `use_pass_z` (PR#141675).
- Removed (5.0): the deprecated render pass `find_by_type`, replaced by `find_by_name` (PR#142731).
- Pass socket names on the Render Layers node match Blender UI labels, not Python property names (e.g., property `use_pass_z` → socket `"Depth"`); exceptions are Combined (socket `Image`, plus `Alpha`) and Cryptomatte (numbered sockets such as `CryptoObject00`).
- Enabling many passes increases render time and memory usage.
- Cryptomatte passes require Cycles or a renderer that supports them; EEVEE support varies by version.
- AOV type must match the shader AOV Output node's data type (Color vs. Value).
- The Denoising Data passes (`use_pass_denoising_data`) enable Albedo and Normal inputs for the Denoise compositor node.
- Source (5.0 changes): https://developer.blender.org/docs/release_notes/5.0/rendering/ and https://developer.blender.org/docs/release_notes/5.0/python_api/
- **Blender 5.0+:** Access the compositor tree via `scene.compositing_node_group` instead of `scene.node_tree`. See [compositor-nodes.md](./compositor-nodes.md) for the cross-version helper pattern.

## Related

- [compositor-nodes.md](./compositor-nodes.md)
- [common-setups.md](./common-setups.md)
