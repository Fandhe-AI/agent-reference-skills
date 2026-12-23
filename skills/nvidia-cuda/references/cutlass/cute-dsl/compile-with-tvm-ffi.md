# Compile with TVM FFI

## Signature / Usage

```bash
pip install apache-tvm-ffi
pip install torch-c-dlpack-ext  # optional
export CUTE_DSL_ENABLE_TVM_FFI=1  # enable globally
```

Adapted (not in the official docs): two separate lines of the TVM FFI guide joined into one block; the surrounding code that defines `add`, the inputs and `n` is omitted.

```python
compiled_add = cute.compile(add, a_torch, b_torch, options="--enable-tvm-ffi")

a_cute = cute.runtime.make_fake_compact_tensor(cute.Float32, (n,))
```

## Options / Props

| Item | Description |
| --- | --- |
| Enable via option | `cute.compile(..., options="--enable-tvm-ffi")` |
| Enable via env var | `CUTE_DSL_ENABLE_TVM_FFI=1` — applies to all JIT compilations |
| Fake tensor | Placeholder mimicking a real tensor's interface without holding data or supporting indexing; use `cute.runtime.make_fake_compact_tensor()` to declare compile-time shape constraints |
| Supported runtime types | DLPack-compatible tensors (torch, JAX), scalar types, CuTe algebra types, CUDA streams, and tuples thereof |
| Module export | Compiled modules can be exported to object files and loaded as shared libraries across applications/languages |

## Notes

- TVM FFI speeds up JIT function invocation and improves framework interop (e.g. PyTorch); recommended pattern: compile with TVM FFI enabled, declare shapes via fake tensors, pass real PyTorch tensors directly, use environment streams (avoid explicit stream params), and rely on compiled argument validation.
- Calling from C++ (v4.8.0 wording): the object returned by `cute.compile(..., options="--enable-tvm-ffi")` is itself a `tvm_ffi.Function`. Publish it in TVM FFI's process-global function registry with `tvm_ffi.register_global_func(func_name, f=None, override=False)` (e.g. `tvm_ffi.register_global_func("CuTeDSL_add", compiled, override=True)`); C++ then looks it up with `tvm::ffi::Function::GetGlobal` (or `GetGlobalRequired`, which throws if not found), bypassing the Python interpreter at call time.
- Host cross-compilation is not supported on the TVM FFI path: `--host-target` cannot be combined with `--enable-tvm-ffi` (raises an error). Use the low-level CuTe ABI AOT path for AArch64 cross-compilation.

- Positional-only fast path (4.9.0): TVM FFI's native ABI accepts positional arguments only, so CuTe DSL returns a direct `tvm_ffi.Function` for a `@cute.jit` function whose runtime arguments are all positional-only (marked with `/`) and have no defaults, avoiding the Python keyword/defaults wrapper and its GIL overhead for Python and C++ callers. The official example signature is `def add_one(a: cute.Tensor, b: cute.Tensor, /):`.
- A signature with a positional-or-keyword parameter, a default value, a keyword-only parameter, or a top-level dataclass argument uses `TVMFFIJitCompiledFunctionWithKwargs` instead; it keeps calls such as `compiled_add_one(a=a_torch, b=b_torch)` and default handling but has wrapper overhead. A positional-only signature with a default (`def func(a, b=1, /)`) still uses the wrapper.
- 4.9.0 docs also changed the CUDA-launch-error example to catch `DSLCudaRuntimeError` (imported from `cutlass.base_dsl`) instead of `RuntimeError`, and `cute.runtime.load_module("./add_constant.so", enable_tvm_ffi=True)` now passes `enable_tvm_ffi=True`.
- Source: https://github.com/NVIDIA/cutlass/blob/v4.9.0/media/docs/pythonDSL/guides/tvm_ffi_compilation.rst (tag v4.9.0, retrieved 2026-12-10)

## Related

- [Framework Integration](./framework-integration.md)
- [JIT Compilation Options](./dsl-jit-compilation-options.md)
- [Ahead-of-Time Compilation](./dsl-ahead-of-time-compilation.md)
