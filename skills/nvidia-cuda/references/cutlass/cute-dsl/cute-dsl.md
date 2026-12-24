# CuTe DSL (Index)

## Signature / Usage

Navigation page for the CuTe DSL documentation tree.

Adapted (not in the official docs): tree composed from the v4.9.0 toctrees.

```text
media/docs/pythonDSL/
├── cute_dsl.html                          (DSL Programming Model)
│   ├── cute_dsl_general/dsl_introduction.html
│   ├── cute_dsl_general/dsl_code_generation.html
│   ├── cute_dsl_general/dsl_control_flow.html
│   ├── cute_dsl_general/dsl_jit_arg_generation.html
│   ├── cute_dsl_general/dsl_dynamic_layout.html
│   ├── cute_dsl_general/dsl_struct_types.html
│   ├── cute_dsl_general/dsl_jit_caching.html
│   ├── cute_dsl_general/dsl_threading.html
│   └── cute_dsl_general/dsl_jit_compilation_options.html
└── guides.html                            (Guides)
    ├── guides/notebooks.html
    ├── guides/mma/index.html              (wmma / wgmma / tcgen05 programming)
    ├── guides/framework_integration.html
    ├── guides/debugging.html
    ├── guides/iket_profiling.html
    ├── guides/autotuning_gemm.html
    ├── guides/ahead_of_time_compilation.html
    ├── guides/tvm_ffi_compilation.html
    └── guides/epilogue_fusion_configuration.html
```

## Notes

- This is a navigation/index page; content lives in the linked pages. Companion sections (not part of this page's tree) are the CuTe DSL API reference, CUTLASS Operator API tutorials, and CUTLASS C++.
- The naming conventions page (`cute_dsl_general/naming_conventions.html`) is listed under the CuTe DSL API toctree.
- Source: https://github.com/NVIDIA/cutlass/blob/v4.9.0/media/docs/pythonDSL/cute_dsl.rst (tag v4.9.0, retrieved 2026-12-24)
- Source: https://github.com/NVIDIA/cutlass/blob/v4.9.0/media/docs/pythonDSL/guides.rst (tag v4.9.0, retrieved 2026-12-24)

## Related

- [DSL Introduction](./dsl-introduction.md)
- [Deprecation Policy](./deprecation-policy.md)
