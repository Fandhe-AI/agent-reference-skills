# Texture and Surface Objects

Texture objects provide cached, read-only memory access with hardware filtering/addressing; surface objects are the read-write counterpart. Both operate over HIP arrays, including mipmapped arrays.

## Signature / Usage

Snippet taken from https://github.com/ROCm/rocm-examples/blob/therock-10.2/HIP-Basic/texture_management/main.hip

```cpp
hipChannelFormatDesc channel_desc = hipCreateChannelDesc(
    sizeof(unsigned char) * 8, 0, 0, 0, hipChannelFormatKindUnsigned);
hipArray_t d_array;
HIP_CHECK(hipMallocArray(&d_array, &channel_desc, size_x, size_y));

// The pitch of the source memory, which is the width in memory in bytes of
// the 2D array pointed to by h_data, including padding. We don't have any
// padding.
const size_t spitch = size_x * sizeof(unsigned char);
// Copy the data located at address h_data in host memory to device memory.
HIP_CHECK(hipMemcpy2DToArray(d_array, 0, 0, h_data.data(), spitch,
                             size_x * sizeof(unsigned char), size_y,
                             hipMemcpyHostToDevice));

// Specify the texture resource.
hipResourceDesc res_desc{};
res_desc.resType = hipResourceTypeArray;
res_desc.res.array.array = d_array;

// Specify the texture object parameters.
hipTextureDesc tex_desc{};
tex_desc.addressMode[0] = hipAddressModeWrap;
tex_desc.addressMode[1] = hipAddressModeWrap;
tex_desc.filterMode = hipFilterModePoint;
tex_desc.readMode = hipReadModeElementType;
tex_desc.normalizedCoords = 1;

// Create the texture object.
hipTextureObject_t tex_obj{};
HIP_CHECK(hipCreateTextureObject(&tex_obj, &res_desc, &tex_desc, nullptr));
```

## Options / Props

| Function | Description |
| --- | --- |
| `hipCreateTextureObject(...)` / `hipTexObjectCreate(...)` | Creates a texture object from resource/texture/resource-view descriptors; 3D linear filtering is unsupported on GFX90A (returns `hipErrorNotSupported`) |
| `hipDestroyTextureObject(...)` / `hipTexObjectDestroy(...)` | Destroys a texture object |
| `hipGetTextureObjectResourceDesc(...)` / `hipTexObjectGetResourceDesc(...)` | Retrieves the resource descriptor of a texture object |
| `hipGetTextureObjectTextureDesc(...)` / `hipTexObjectGetTextureDesc(...)` | Retrieves the texture descriptor |
| `hipGetTextureObjectResourceViewDesc(...)` / `hipTexObjectGetResourceViewDesc(...)` | Retrieves the resource view descriptor |
| `hipGetChannelDesc(...)` | Retrieves the channel descriptor of an array in device memory |
| `hipMallocMipmappedArray(...)` / `hipMipmappedArrayCreate(...)` | Allocates a mipmapped array |
| `hipFreeMipmappedArray(...)` / `hipMipmappedArrayDestroy(...)` | Frees a mipmapped array |
| `hipGetMipmappedArrayLevel(...)` / `hipMipmappedArrayGetLevel(...)` | Accesses a specific mipmap level as an array |
| `hipCreateSurfaceObject(...)` | Creates a surface object for read-write array access |
| `hipDestroySurfaceObject(hipSurfaceObject_t surfaceObject)` | Destroys a surface object |

## Notes

- This is the AMD HIP API (`hip*` prefix), not the CUDA runtime API (`cuda*` prefix). HIP and CUDA are source-portable but not source-identical; see `porting-cuda-to-hip.md` and `hipify.md`. CUDA equivalents are covered by the separate `nvidia-cuda` skill.
- Mipmapped array support is implemented on Linux; Windows support is under development.
- Changes written to a surface cannot be observed in the same kernel (surfaces are cached in the read-only texture cache); launch a new kernel to see the updated surface.
- Source: https://rocm.docs.amd.com/projects/HIP/en/docs-10.2.0/reference/hip_runtime_api/modules/memory_management/texture_management.html
- Source: https://rocm.docs.amd.com/projects/HIP/en/docs-10.2.0/reference/hip_runtime_api/modules/memory_management/surface_object.html
- Source: https://rocm.docs.amd.com/projects/HIP/en/docs-10.2.0/how-to/hip_runtime_api/memory_management/device_memory.html

## Related

- [device-memory.md](./device-memory.md)
- [interop.md](./interop.md)
