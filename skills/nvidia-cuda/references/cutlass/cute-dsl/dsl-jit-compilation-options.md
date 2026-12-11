# JIT Compilation Options

## Signature / Usage

```python
# string-based options (argparse-compatible syntax)
jit_executor_opt2 = cute.compile(add, 1, 2, options="--opt-level 2")
jit_executor_dbg  = cute.compile(add, 1, 2, options="--enable-assertions")

# Python type-based options
from cutlass.cute import OptLevel, EnableAssertions, GenerateLineInfo, KeepCUBIN, KeepPTX

my_debugging_options = (OptLevel(1), EnableAssertions, GenerateLineInfo, KeepCUBIN, KeepPTX)
compiled_kernel = cute.compile[my_debugging_options](my_kernel, ...)

# v4.8.0 option types for SASS dumping and ptxas flags
from cutlass.cute import KeepSASS, NvdisasmOptions, PtxasOptions
cute.compile[KeepSASS, NvdisasmOptions("-c")](add, 1, 2)
cute.compile[PtxasOptions("--opt-level=2")](add, 1, 2)

# 4.9.0: random-delay option and explicit compiler-stage forwarding
cute.compile(add, 1, 2, options="insert-random-delay{max-ns=500}")
cute.compile(add, 1, 2, options="cute{opt-level=2}")
```

## Options / Props

| Option | Description | Default |
| --- | --- | --- |
| `opt-level` | Optimization intensity, 0–3 | 3 |
| `enable-assertions` | Activate assertions in host/device code | `False` |
| `keep-cubin` | Retain generated CUBIN file | `False` |
| `keep-ptx` | Retain generated PTX file | `False` |
| `keep-sass` | Keep the generated SASS disassembly file | `False` |
| `nvdisasm-options` | Flags passed to `nvdisasm` when disassembling the CUBIN to SASS | `"-g -c"` |
| `ptxas-options` | Extra PTX Compiler parameters (Python type: `PtxasOptions`) | `""` |
| `generate-line-info` | Produce debugging line information | `False` |
| `gpu-arch` | Target GPU architecture | `""` |
| `host-target` | Target spec for AOT host cross-compilation; empty targets the build host; non-empty cross-compiles the exported AOT host object (AArch64 only); accepts a preset tag (`linux-aarch64`) or `llvm -mtriple=<triple> [-mcpu=<cpu>] [-mattr=<features>]` | `""` |
| `enable-tvm-ffi` | Enable Apache TVM FFI | `False` |
| `insert-random-delay{max-ns=<N>}` | Inject a random `nanosleep` before synchronization primitives to help surface concurrency bugs. The bare form enables unbounded jitter; the optional `{max-ns=<N>}` bounds each injected delay to `N` nanoseconds (`0` or omitting it leaves the delay unbounded) | disabled (flag) |

## Notes

- String options are parsed with `argparse`, which accepts only the documented driver options and raises an error for any invalid option. The Python type form (`cute.compile[...]`) raises on invalid options immediately and converts boolean option types to `True` instances. Compile option classes: `OptLevel`, `EnableAssertions`, `GenerateLineInfo`, `KeepCUBIN`, `KeepPTX`, `KeepSASS`, `NvdisasmOptions`, `PtxasOptions`.
- CHANGELOG 4.8.0: `nvidia-cuda-nvdisasm` is now an optional dependency of `nvidia-cutlass-dsl` via the optional `[sass]` extra. SASS dumping (`CUTE_DSL_KEEP=sass` / `KeepSASS`) resolves `nvdisasm` from the bundled wheel (recommended, since its version matches the DSL toolchain) or from a local CUDA Toolkit (`CUDA_HOME` / `CUDA_PATH`); a locally provided `nvdisasm` must come from a CUDA Toolkit at least as new as the toolchain that produced the CUBIN. Installations that never dump SASS are unaffected.

- Advanced compiler-stage forwarding (4.9.0 docs): the options string also accepts `cute{...}` and `cute_ext{...}` groups that explicitly forward options to a logical compiler stage; `cute{...}` targets CuTe-to-NVVM lowering and `cute_ext{...}` targets the compiler-managed extension lowering stage. Compiler pass options are not a stable public interface unless separately documented and may change without notice; prefer the documented driver options unless explicit stage routing is required. Example: `options="cute{opt-level=2}"`.
- CHANGELOG 4.9.0: CuTe DSL extension APIs can now be used directly with `@cute.jit`, `@cute.kernel` and `cute.compile` without an opt-in flag. To select the previous compiler path use the environment variable `CUTE_DSL_USE_EXTENSION_COMPILER=0` or, per compilation, `cute.compile[cute.DisableCuteExtCompile](...)`.
- CHANGELOG 4.9.0: the `%` and `//` operators are migrating toward Python semantics. Use `options="--divmod-semantics=python"` for Python floor-division and modulo semantics or `options="--divmod-semantics=legacy"` to retain the previous behavior. Legacy semantics remain the default, with migration warnings for potentially affected code; Python semantics are planned as a future default. The `--divmod-semantics` option is not in the 4.9.0 options table of this page; it is taken from the CHANGELOG only.
- CHANGELOG 4.9.0: experimental LTOIR-based linking in CuTe DSL is supported in the 12.9 and 13.4 wheels for Linux; not supported on Windows.
- Source: https://github.com/NVIDIA/cutlass/blob/v4.9.0/media/docs/pythonDSL/cute_dsl_general/dsl_jit_compilation_options.rst (tag v4.9.0, retrieved 2026-12-10)
- Source: https://github.com/NVIDIA/cutlass/blob/v4.9.0/CHANGELOG.md (tag v4.9.0, retrieved 2026-12-10)

## Related

- [JIT Caching](./dsl-jit-caching.md)
- [Debugging](./debugging.md)
