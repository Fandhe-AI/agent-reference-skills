# HIPRTC (Runtime Compilation)

HIPRTC compiles HIP kernel source strings at runtime, enabling portability across GPU targets unknown at build time (at the cost of some launch overhead).

## Signature / Usage

Snippet taken from https://rocm.docs.amd.com/projects/HIP/en/docs-10.2.0/how-to/hip_rtc.html (three consecutive steps joined)

```cpp
hiprtcCreateProgram(&prog,                 // HIPRTC program handle
                    kernel_source,         // HIP kernel source string
                    "vector_add.cpp",      // Name of the HIP program, can be null or an empty string
                    0,                     // Number of headers
                    NULL,                  // Header sources
                    NULL);                 // Name of header files

std::string sarg = std::string("-fgpu-rdc");
const char* options[] = {
    sarg.c_str() };
hiprtcCompileProgram(prog, // hiprtcProgram
                     1,    // Number of options
                     options);

size_t bitCodeSize;
hiprtcGetBitcodeSize(prog, &bitCodeSize);
vector<char> kernel_bitcode(bitCodeSize);
hiprtcGetBitcode(prog, kernel_bitcode.data());
```

## Options / Props

| Function | Description |
| --- | --- |
| `hiprtcCreateProgram(hiprtcProgram* prog, const char* src, const char* name, int numHeaders, const char* const* headers, const char* const* includeNames)` | Creates a program from kernel source text, with optional header inclusion |
| `hiprtcCompileProgram(hiprtcProgram prog, int numOptions, const char* const* options)` | Compiles the program; returns `HIPRTC_SUCCESS` on success |
| `hiprtcGetCode(hiprtcProgram prog, char* code)` / `hiprtcGetCodeSize(...)` | Retrieves compiled binary (ISA) and its size |
| `hiprtcGetBitcode(hiprtcProgram prog, char* bitcode)` / `hiprtcGetBitcodeSize(...)` | Retrieves LLVM bitcode when compiled with `-fgpu-rdc` |
| `hiprtcAddNameExpression(hiprtcProgram prog, const char* name_expression)` | Registers a function/variable name for mangling resolution before compilation |
| `hiprtcGetLoweredName(hiprtcProgram prog, const char* name_expression, const char** lowered_name)` | Retrieves the mangled name after compilation, used to look up `__global__` functions or `__device__`/`__constant__` variables |
| `hiprtcLinkCreate(unsigned int num_options, hiprtcJIT_option* option_ptr, void** option_vals_pptr, hiprtcLinkState* hip_link_state_ptr)` | Initializes a runtime linker instance |
| `hiprtcLinkAddData(hiprtcLinkState hip_link_state, hiprtcJITInputType input_type, void* image, size_t image_size, const char* name, unsigned int num_options, hiprtcJIT_option* options_ptr, void** option_values)` | Adds compiled bitcode/data to the linker |
| `hiprtcLinkComplete(hiprtcLinkState hip_link_state, void** bin_out, size_t* size_out)` | Finalizes linking, producing a loadable binary |
| `hiprtcLinkDestroy(hiprtcLinkState hip_link_state)` | Destroys the linker instance. Load the linked binary with `hipModuleLoadData` first |
| `hiprtcGetErrorString(hiprtcResult result)` | Returns the name of the `hiprtcResult` code as a string |
| `--gpu-architecture=<arch>` | Compile option targeting a GPU (e.g. `gfx906:sramecc+:xnack-`), equivalent to `--offload-arch`; compulsory when compiling on a system without a supported AMD GPU |
| `-fgpu-rdc` | Compile option producing bitcode instead of final ISA |
| `-mcumode` | Compile option enabling CU mode on RDNA GPUs (WGP mode is the default) |

## Notes

- Error codes include `HIPRTC_SUCCESS`, `HIPRTC_ERROR_COMPILATION`, among others; always check return codes from HIPRTC calls.
- For an executable binary instead of bitcode, compile without `-fgpu-rdc`, read it with `hiprtcGetCodeSize` / `hiprtcGetCode`, and load it with `hipModuleLoadData`. On failure read the log with `hiprtcGetProgramLogSize` / `hiprtcGetProgramLog`.
- Source: https://rocm.docs.amd.com/projects/HIP/en/docs-10.2.0/how-to/hip_rtc.html
- Source: https://github.com/ROCm/rocm-systems/blob/therock-10.2/projects/hip/include/hip/hiprtc.h

## Related

- [compilers-clr.md](./compilers-clr.md)
- [module-context-management.md](./module-context-management.md)
