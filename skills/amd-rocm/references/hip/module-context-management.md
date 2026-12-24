# Module and Context Management

Functions to load compiled code objects (modules/libraries) at runtime, extract kernels/globals from them, and link binaries dynamically.

## Signature / Usage

Snippet taken from https://github.com/ROCm/rocm-systems/blob/therock-10.2/projects/hip/docs/tools/example_codes/load_module.cpp (`HIP_CHECK` is the error-check macro defined there)

```cpp
hipModule_t Module;
// For AMD the module file has to contain architecture specific object code
// For NVIDIA the module file has to contain PTX, found in e.g. "vcpy_isa.ptx"
#ifdef __HIP_PLATFORM_AMD__
HIP_CHECK(hipModuleLoad(&Module, "vcpy_isa.hsaco"));
#elif defined(__HIP_PLATFORM_NVIDIA__)
HIP_CHECK(hipModuleLoad(&Module, "vcpy_isa.ptx"));
#endif
// Get kernel function from the module via its name
hipFunction_t Function;
HIP_CHECK(hipModuleGetFunction(&Function, Module, "hello_world"));
```

## Options / Props

| Function | Description |
| --- | --- |
| `hipModuleLoad(hipModule_t* module, const char* fname)` | Loads a code object from file into a module in the current context |
| `hipModuleLoadData(hipModule_t* module, const void* image)` | Builds a module from in-memory code object data or a fatbin |
| `hipModuleLoadFatBinary(...)` | Loads a fatbin object specifically |
| `hipModuleUnload(hipModule_t module)` | Frees a module and destroys its associated code object |
| `hipModuleGetFunction(hipFunction_t* function, hipModule_t module, const char* kname)` | Extracts a named function from a module |
| `hipModuleGetGlobal(hipDeviceptr_t* dptr, size_t* bytes, hipModule_t hmod, const char* name)` | Returns the device pointer and size of a global variable |
| `hipModuleGetFunctionCount(...)` | Reports the number of functions contained in a module |
| `hipModuleGetTexRef(...)` | Returns a texture reference handle from a module (texture references are deprecated; see `deprecated-apis.md`) |
| `hipLibraryLoadFromFile` / `hipLibraryLoadData` | Loads a library object from a file or from memory; the header marks the JIT options as CUDA only |
| `hipLibraryUnload(hipLibrary_t library)` | Unloads a library |
| `hipLibraryGetKernel(...)` | Retrieves a kernel object by name from a library |
| `hipLibraryGetGlobal(...)` / `hipLibraryGetManaged(...)` | Accesses device globals / host-accessible managed variables in a library |
| `hipLibraryEnumerateKernels(...)` | Lists all kernels contained in a library |
| `hipModuleEnumerateFunctions(hipFunction_t* functions, unsigned int numFunctions, hipModule_t mod)` | Returns the function handles defined in a loaded module (HIP 7.17.0) |
| `hipLibraryGetModule(hipModule_t* pMod, hipLibrary_t library)` | Returns the module handle backing a library (HIP 7.17.0). The library owns it: valid until `hipLibraryUnload()`, and `hipModuleUnload()` on it returns `hipErrorNotPermitted` |
| `hipKernelGetAttribute(...)` | Returns kernel attributes (thread limits, memory usage, register counts) |
| `hipKernelGetName(...)` | Retrieves a kernel's name |
| `hipKernelGetParamInfo(...)` | Returns parameter offsets and sizes for a kernel |
| `hipLinkCreate` / `hipLinkAddFile` / `hipLinkAddData` / `hipLinkComplete` / `hipLinkDestroy` | Runtime linker workflow for combining bitcode/binaries into a loadable module |

## Notes

- HIP 7.17.0 (ROCm Core SDK 10.2.0) added `hipModuleEnumerateFunctions` and `hipLibraryGetModule`; the release notes state they match the corresponding CUDA APIs.
- A registered `__device__` global that is absent from the loaded code object no longer aborts the process in 7.17.0: `hipGetSymbolAddress` and `hipLibraryGetGlobal` return `hipErrorInvalidSymbol`, while `hipModuleGetGlobal` still reports `hipErrorNotFound` for a missing name.
- Source: https://rocm.docs.amd.com/en/docs-10.2.0/about/release-notes.html
- Source: https://rocm.docs.amd.com/projects/HIP/en/docs-10.2.0/reference/hip_runtime_api/modules/module_management.html
- Source: https://github.com/ROCm/rocm-systems/blob/therock-10.2/projects/hip/include/hip/hip_runtime_api.h

## Related

- [hiprtc.md](./hiprtc.md)
- [execution-control-launch.md](./execution-control-launch.md)
