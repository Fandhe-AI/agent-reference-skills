# Interop (Graphics and External Resources)

Functions to register external/graphics API resources (e.g. OpenGL buffers/textures) with HIP, map them for device access, and retrieve device pointers or arrays.

## Signature / Usage

Snippet taken from https://github.com/ROCm/rocm-systems/blob/therock-10.2/projects/hip/docs/tools/example_codes/opengl_interop.hip

```cpp
HIP_CHECK(hipGraphicsGLRegisterBuffer(
    &this->hip_height_buffer,
    renderer.height_buffer,
    // We are going to write to this buffer from HIP,
    // but we do not need to read from it.
    // As an optimization we can pass hipGraphicsRegisterFlagsWriteDiscard,
    // so that the driver knows that we do not need the old values of
    // the buffer.
    hipGraphicsRegisterFlagsWriteDiscard));
HIP_CHECK(hipGraphicsMapResources(1, &this->hip_height_buffer, this->hip_stream));
size_t size;
HIP_CHECK(
    hipGraphicsResourceGetMappedPointer(reinterpret_cast<void**>(&this->hip_height_ptr),
                                        &size,
                                        this->hip_height_buffer));
HIP_CHECK(hipStreamSynchronize(this->hip_stream));
HIP_CHECK(hipGraphicsUnmapResources(1, &this->hip_height_buffer, this->hip_stream));
HIP_CHECK(hipGraphicsUnregisterResource(this->hip_height_buffer));
```

## Options / Props

| Function | Description |
| --- | --- |
| `hipGraphicsGLRegisterBuffer(hipGraphicsResource** resource, GLuint buffer, unsigned int flags)` | Registers an OpenGL buffer and returns its graphics resource |
| `hipGraphicsGLRegisterImage(hipGraphicsResource** resource, GLuint image, GLenum target, unsigned int flags)` | Registers an OpenGL image and returns its graphics resource |
| `hipGraphicsMapResources(int count, hipGraphicsResource_t* resources, hipStream_t stream)` | Maps registered graphics resources for device access, synchronized on a stream |
| `hipGraphicsSubResourceGetMappedArray(...)` | Retrieves an array interface to a mapped resource subregion (`arrayIndex > 0` is currently unsupported) |
| `hipGraphicsResourceGetMappedPointer(void** devPtr, size_t* size, hipGraphicsResource_t resource)` | Retrieves the device pointer and size of a mapped resource |
| `hipGraphicsUnmapResources(int count, hipGraphicsResource_t* resources, hipStream_t stream)` | Releases resources after device access completes |
| `hipGraphicsUnregisterResource(hipGraphicsResource_t resource)` | Fully deregisters a graphics resource from the HIP runtime |
| External resource interop | Import external memory/semaphore handles (`hipImportExternalMemory`, `hipImportExternalSemaphore`) for cross-API sharing; the official guide demonstrates Vulkan, and the handle type enums also list D3D11/D3D12 handles |

## Notes

- This is the AMD HIP API (`hip*` prefix), not the CUDA runtime API (`cuda*` prefix). HIP and CUDA are source-portable but not source-identical; see `porting-cuda-to-hip.md` and `hipify.md`. CUDA equivalents are covered by the separate `nvidia-cuda` skill.
- Resources must be mapped before device access and unmapped before the owning graphics API uses them again.
- Source: https://rocm.docs.amd.com/projects/HIP/en/docs-10.2.0/how-to/hip_runtime_api/opengl_interop.html
- Source: https://rocm.docs.amd.com/projects/HIP/en/docs-10.2.0/how-to/hip_runtime_api/external_interop.html
- Source: https://github.com/ROCm/rocm-systems/blob/therock-10.2/projects/clr/hipamd/include/hip/amd_detail/amd_hip_gl_interop.h

## Related

- [texture-surface.md](./texture-surface.md)
- [multi-device-peer-to-peer.md](./multi-device-peer-to-peer.md)
