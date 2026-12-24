# Runtime and Compilers

The programming interfaces and compilation tools that let application code target AMD GPUs: the HIP language/runtime, the CUDA-to-HIP porting tool, and the underlying LLVM-based compiler and runtime layers.

## Signature / Usage

Convert a simple CUDA file to HIP:

```shell
hipify-perl square.cu -o square.cu.hip
```

## Options / Props

| Component | Role |
| --- | --- |
| HIP | C++ runtime API and kernel programming language designed for AMD GPUs |
| HIPIFY | Translates CUDA source code into portable HIP C++ |
| LLVM | AMD's LLVM-based compiler infrastructure, including the ROCm device compiler |
| ROCr Runtime | Low-level ROCm runtime that HIP and other language runtimes are built on top of |
| SPIRV-LLVM-Translator | Bidirectional translator between LLVM IR and SPIR-V, used in the ROCm compiler toolchain |

## Notes

- ROCm Core SDK 10.2.0 (HIP 7.17.0, HIPIFY 10.2.0; LLVM 24.0.0, ROCr Runtime 1.21.0, SPIRV-LLVM-Translator 24.0.0 unchanged). 10.1.0 shipped HIP 7.16.0 / HIPIFY 10.1.0
- 10.2.0: HIPIFY adds cuSparseLt 0.4.0 support and Cooperative Groups `reduce` / `scan` translation. The compiler moves LLVM runtime libraries to `lib/llvm/lib/x86_64-unknown-linux-gnu` (`-DLLVM_ENABLE_PER_TARGET_RUNTIME_DIR=On`); compatibility symbolic links are installed for older 10.x layouts and will be removed in the next major ROCm version
- Source: https://rocm.docs.amd.com/en/docs-10.2.0/about/release-notes.html, https://rocm.docs.amd.com/en/docs-10.2.0/components/runtimes-and-compilers.html, https://rocm.docs.amd.com/en/docs-10.2.0/about/transition-guide-TheRock.html and https://github.com/ROCm/HIPIFY/blob/therock-10.2/docs/how-to/hipify-perl.rst
- ROCr Runtime supports Linux only
- Package mapping: `amdrocm-llvm` (amdclang++, hipcc, flang) and `amdrocm-runtime` (HIP, ROCR, runtime compilation / comgr); `amdrocm-hipify` (HIPIFY)
- Since 10.1.0, ROCr Runtime virtual memory management APIs (`hsa_amd_vmem_handle_create`, `hsa_amd_vmem_map`, `hsa_amd_vmem_set_access`) support CPU memory pools in addition to GPU agents, including inter-process sharing of host-pool and device-pool handles. Source: https://rocm.docs.amd.com/en/docs-10.1.0/about/release-notes.html
- WSL2 support (Technical preview): TheRock artifacts now ship `librocdxg`; the ROCr runtime auto-detects WSL2 via `/dev/dxg`, and `HSA_ENABLE_DXG_DETECTION=0` disables auto-detection (default 1). Targets Ubuntu `.deb` packages and Python wheels; in 10.1.0 profiling, debugging, and KFD-dependent tooling are not supported. 10.2.0 ROCprofiler-SDK adds a technical preview of profiling on WSL2 for RDNA 3.5 gfx1150 only (rocprofv3 counter collection and `--att`); debugging (`rocgdb`, ROCr Debug Agent) and KFD-dependent tooling remain unsupported (see `profiling-debugging-tools.md`)
- HIP is the layer application/library code is written against; ROCr Runtime and LLVM sit underneath it and are not typically called directly by application authors
- HIPIFY is the standard entry point for porting existing CUDA codebases; the CUDA-side language it translates from belongs to the `nvidia-cuda` skill, not this one

## Related

- [Core SDK Overview](./core-sdk-overview.md)
- [Math and Compute Libraries](./math-compute-libraries.md)
