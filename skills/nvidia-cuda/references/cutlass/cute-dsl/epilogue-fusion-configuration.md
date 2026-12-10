# Epilogue Fusion Configuration (EFC)

## Signature / Usage

```python
def epilogue(efc_config, C, D, alpha, beta, X, x_factor, Y):
    # Store the accumulator A x B as is to Y.
    Y.store(efc_config.accum())
    # D = relu(acc * alpha + C * beta) + X * x_factor
    result = (
        efc_config.relu(efc_config.accum() * alpha + C.load() * beta)
        + X.load() * x_factor
    )
    D.store(result)
```

```bash
pip install nvidia-cutlass-dsl nvidia-cutlass-operators
```

```python
import cutlass
from cutlass.kernels.efc.dense_gemm.sm100 import DenseGemmEFC

cluster_shape_mn = (2, 1)
gemm = DenseGemmEFC(
    acc_dtype=cutlass.Float32,
    epi_dtype=cutlass.Float32,
    use_2cta_instrs=True,
    mma_tiler_mn=(128, 128),
    cluster_shape_mn=cluster_shape_mn,
    epilogue_function_configuration=epilogue,
)

# Raises ValueError when the tensors do not fit this configuration.
gemm.check_implementable(a_tensor, b_tensor, d_tensor)

max_active_clusters = cutlass.utils.HardwareInfo().get_max_active_clusters(
    cluster_shape_mn[0] * cluster_shape_mn[1]
)

# The supplemental arguments follow the order of the epilogue parameters.
compiled_gemm = gemm.compile(
    a_tensor, b_tensor, max_active_clusters, stream,
    c_tensor, d_tensor, alpha, beta, x_tensor, x_factor, y_tensor,
    options="--opt-level=3",
)
compiled_gemm(
    a_tensor, b_tensor, stream,
    c_tensor, d_tensor, alpha, beta, x_tensor, x_factor, y_tensor,
)
```

## Options / Props

| Item | Description |
| --- | --- |
| Purpose | Fuses post-GEMM work into the epilogue of a persistent, warp-specialized dense GEMM written in CuTe DSL; the epilogue is a plain Python function analysed once to learn how each argument is used, then generated as device code, and evaluable with PyTorch as a reference |
| Access paths | (1) CUTLASS Operator API: pass an ordinary Python function to `EpilogueArguments` and discovery picks a fusing GEMM operator (no EFC-specific parameter); (2) directly from CuTe DSL: write an epilogue whose first parameter is `efc_config` and instantiate the EFC dense GEMM operation (this page) |
| Package | `cutlass.kernels.efc` in the `nvidia-cutlass-operators` wheel (contributes to the `cutlass` namespace next to `nvidia-cutlass-dsl`) |
| `cutlass.kernels.efc.dense_gemm.sm100` (Blackwell) | `DenseGemmEFC`; block-scaled (MXFP8): `DenseGemmEFCBlockScaled` |
| `cutlass.kernels.efc.dense_gemm.sm107` (Rubin) | `DenseGemmEFCSm107`; block-scaled: `DenseGemmEFCBlockScaledSm107` |
| Block-scaled operations | fp8 `A` / `B` with E8M0 scale factors passed as extra mainloop inputs right after `A` and `B`; the epilogue sees the dequantized accumulator |
| `efc_config` | First epilogue parameter; every other parameter is a supplemental tensor or scalar, identified by name and passed to `compile` and the compiled kernel in the same order |
| `efc_config.accum()` | Accumulator tile (result of `A x B`) |
| `tensor.load()` / `tensor.store(value)` | Read or write a supplemental tensor; input / output / both follows from these calls |
| Operators | `+`, `-`, `*`, `/` element-wise |
| Built-in activations | `identity`, `relu`, `leaky_relu(x, slope)`, `tanh`, `sigmoid`, `silu`, `hardswish`, `gelu` |
| `tensor.remap_modes[...]` | One subscript entry per output mode: an integer selects the source mode that supplies it, `:` broadcasts along that mode; at most as many integers as the source has modes; the same view may be loaded and stored; an all-`:` subscript on a 0-d tensor passes the value as a scalar |
| `reduce(value, op=...)` | On a remapped view, folds `value` along the `:` modes and combines into the destination with atomic operations; `efc_config.ADD`, `MAX`, `MIN` (aliases of `cute.ReductionOp` members); destination has a 32-bit type and is combined on top of its existing content (caller fills with the operator's identity for a fresh reduction) |
| `efc_config.accum_split(n)` | Returns `n` parts, part `i` holding accumulator columns whose index is `i` modulo `n`; a tensor written from a part is `n` times narrower along N than the GEMM |
| `swiglu()`, `geglu()`, `reglu()`, `gated(name)` | Two-way shorthands for `up * activation(gate)` (gate is column `2j`, up is column `2j + 1` of `B` interleaved along N); a part combines with another part or a scalar, not with a loaded full-width tensor |
| `load(via=...)` / `store(via=...)` | Per-tensor data transport (`from cutlass.kernels.efc import Transport`): `TMA` (default, read/write, TMA bulk-tensor copy through shared memory), `SYNC_GMEM_LOAD` (read, per-thread copy from global memory into registers), `SYNC_GMEM_STORE` (write, registers to global memory), `ASYNC_GMEM_LOAD` (read, per-thread `cp.async` through shared memory); also `efc_config.SYNC_GMEM_LOAD` etc.; optional `num_bits_per_copy=` (default widest allowed by alignment, up to 256 bits); a tensor uses the same `via` on every access |
| `gemm.evaluate_on_cpu(a, b, epi_dtype, ...)` | Evaluates the same epilogue on CPU tensors with PyTorch for a reference |
| Tensor shapes | `A` is `(M, K, L)`, `B` is `(N, K, L)`, supplemental tensors `(M, N, L)` unless remapped (`L` is the batch mode); they share the output's major mode and their contiguous mode is 16-byte aligned; a 0-d tensor keeps a static layout (`is_dynamic_layout=False`) |
| Data types | `A` and `B` share a type among `Float16`, `BFloat16`, `TFloat32`, `Int8`, `Uint8`, `Float8E4M3FN`, `Float8E5M2`; `Float32` accumulates any floating-point type, `Float16` accumulates `Float16` and the fp8 types, `Int32` accumulates the integer types |
| Tiler / cluster | MMA tiler M is 64 or 128 with one-CTA instructions and 128 or 256 with two-CTA (`use_2cta_instrs`); tiler N is a multiple of 32 up to 256; cluster sides are powers of two, at most 16 CTAs, and the M side is even with two-CTA instructions; block-scaled operations use the block-scaled instruction's M and a tiler N of 64, 128, 192 or 256 |
| Debugging | `CUTE_DSL_EFC_LOG_LEVEL=INFO` or `DEBUG` logs the parameter analysis, tensor layouts and shared-memory budget of every step |

## Notes

- The epilogue function is invoked several times with different `efc_config` implementations (parameter discovery at compile time, device code generation, optional CPU PyTorch reference), so it must be pure: no side effects, no branching on element values. An epilogue that writes nothing (neither `store` nor `reduce`) is rejected.
- `compile` runs the parameter analysis and then `cute.compile`, forwarding the `options` string; the compiled function is called with the same arguments minus `max_active_clusters`. `epi_dtype` is the type the epilogue computes in; each written tensor converts to its own type on store.
- Tensors are ordinary `cute.Tensor` objects (for example from `cute.runtime.from_dlpack`, or `cutlass.torch.cute_tensor_like(t, dtype, is_dynamic_layout=True, assumed_align=16)` as in the examples); `stream` is a `cuda.CUstream`.
- `remap_modes` example from the page: `Y.remap_modes[1, 0, 2]` reads/writes a transposed `(N, M, L)` tensor in place; `C.remap_modes[:, 0, 1].load()` broadcasts an `(N, L)` tensor along M; `X.remap_modes[0, :, 1].load()` broadcasts an `(M, L)` tensor along N; `x_factor.remap_modes[:, :, :].load()` broadcasts a 0-d tensor to the whole output. Reduction examples: `sum_sq.remap_modes[:, :, :].reduce(acc * acc, op=efc_config.ADD)` and `col_sum.remap_modes[:, 0, :].reduce(acc, op=efc_config.ADD)`.
- Gated example from the page: `D.store(efc_config.swiglu())` and `gate, up = efc_config.accum_split(2); D.store(up * efc_config.silu(gate) * alpha)`. Transport example: `v = efc_config.accum() + bias.load(via=Transport.SYNC_GMEM_LOAD)` and `D.store(v, via=Transport.SYNC_GMEM_STORE)`.
- `check_implementable(a, b, d)` raises `ValueError` before any compilation when the tensors cannot use the configuration.
- Examples referenced by the page (Blackwell CuTe DSL `efc/` directory, `main` branch): `custom_epilogue_dense_gemm.py`, `activation_custom_epilogue_dense_gemm.py`, `broadcast_custom_epilogue_dense_gemm.py`, `scalar_reduction_dense_gemm.py`, `synthetic_custom_epilogue_dense_gemm.py`; design notes in `operators/cutlass/kernels/efc/DESIGN.md`.
- CHANGELOG 4.9.0 (EFC for dense GEMM, `examples/python/CuTeDSL/helpers/efc`): gated linear units fused onto a single MMA (`accum_split`, `swiglu()`, `geglu()`, `reglu()`, `gated(name)`); block-scaled MXFP8 operands on Blackwell with `DenseGemmEFCBlockScaled` (fp8 A/B, E8M0 scale factors per 32 K elements, Float32 accumulator, tile N of 64, 128, 192 or 256); Rubin support with `DenseGemmEFCSm107` and `DenseGemmEFCBlockScaledSm107`; `DenseGemmEFC` takes `swizzle_size` and `raster_along` for the persistent tile scheduler (the examples expose `--swizzle_size` and `--raster_order`); tensors using direct global-memory transport no longer require the problem size to be a multiple of the tile shape; shared-memory and tensor-memory capacities are queried for the compilation target.
- CHANGELOG 4.9.0 behavior changes: EFC `gelu` now uses the erf form and matches `torch.nn.functional.gelu` (previously the tanh approximation); `silu` and `gelu` evaluate narrow inputs in Float32 and round once; EFC reductions now fold and accumulate in the destination tensor's data type, which must be 32-bit wide.
- Operator API route: see the CUTLASS Operator API pages of this skill (operator-api category) and the tutorial `001_gemm_with_fused_epilogue` on docs.nvidia.com.
- Source: https://github.com/NVIDIA/cutlass/blob/v4.9.0/media/docs/pythonDSL/guides/epilogue_fusion_configuration.rst (tag v4.9.0, retrieved 2026-12-10)
- Source: https://github.com/NVIDIA/cutlass/blob/v4.9.0/CHANGELOG.md (tag v4.9.0, retrieved 2026-12-10)

## Related

- [Framework Integration](./framework-integration.md)
- [Task Scheduling](./task-scheduling.md)
- [Autotuning GEMM](./autotuning-gemm.md)
