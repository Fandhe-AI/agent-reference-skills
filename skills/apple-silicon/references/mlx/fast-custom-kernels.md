# Fast and Custom Kernels

`mlx.core.fast` provides fused, hand-optimized implementations of performance-critical neural-network ops, plus `metal_kernel`/`cuda_kernel` for writing your own JIT-compiled GPU kernels when the built-in ops aren't enough.

## Signature / Usage

```python
import mlx.core as mx
import mlx.core.fast as fast

x = mx.random.normal((4, 128, 512))
normed = fast.rms_norm(x, weight, eps=1e-5)

out = fast.scaled_dot_product_attention(q, k, v, scale=1.0 / (dims ** 0.5))

q_rot = fast.rope(q, dims=head_dim, traditional=False, base=10000.0, scale=1.0, offset=0)

kernel = fast.metal_kernel(
    name="my_kernel",
    input_names=["x"],
    output_names=["y"],
    source="y[thread_position_in_grid.x] = x[thread_position_in_grid.x] * 2;",
    header="",
    ensure_row_contiguous=True,
)
```

## Options / Props

| Function | Description |
| --- | --- |
| `fast.rms_norm(x, weight, eps)` | Fused Root Mean Square normalization |
| `fast.layer_norm(x, weight, bias, eps)` | Fused layer normalization |
| `fast.rope(a, dims, *, traditional, base, scale, offset, freqs=None)` | Fused rotary positional encoding; `traditional`/`base`/`scale`/`offset` are keyword-only, and `base` and `freqs` are mutually exclusive |
| `fast.scaled_dot_product_attention(q, k, v, *, scale, window_size=-1, mask=None, sinks=None, force_fused=False, stream=None)` | Fused multi-head attention: `softmax(Q @ Kᵀ · scale) @ V`. `window_size` (0.32.5) is the sliding-window size: a query attends only to keys less than `window_size` positions away; `-1` (default) means no window, `0` is not allowed. `force_fused=True` uses a fused kernel regardless of the builtin heuristics and raises an error when no fused kernel is available; for certain configurations this can be slower but reduce memory consumption |
| `fast.cross_entropy(logits, targets, *, stream=None)` | Cross entropy loss with class indices as targets: `logsumexp(logits, axis=-1) - logits[..., target]` in a fused kernel with float32 accumulation. `targets` has the shape of `logits` without the last axis, indices in `[0, logits.shape[-1])`; returns the per-element float32 loss with the shape of `targets` |
| `fast.gated_delta_update(q, k, v, gamma, beta, initial_state=None, mask=None, state_at=None, intermediate_states=False, stream=None)` | Gated delta network forward pass (listed in `fast.rst` since 0.32.5). Shapes: `q`, `k` `[B, T, Hk, Dk]`; `v` `[B, T, Hv, Dv]`; `gamma` (decay rates in linear space) `[B, T, Hv]` or `[B, T, Hv, Dk]`; `beta` `[B, T, Hv]`; optional `initial_state` `[B, Hv, Dv, Dk]` (default zeros); optional boolean `mask` `[B, T]` (False entries leave the state unchanged and give zero output). `Hv` must be a multiple of `Hk`. Returns the output `[B, T, Hv, Dv]` and the final state `[B, Hv, Dv, Dk]` in `float32`. `state_at=c` (`0 < c < T`, 0.33.0) returns states of shape `[2, B, Hv, Dv, Dk]` (after `c` and after `T` steps); `intermediate_states=True` (0.33.0) returns `[T, B, Hv, Dv, Dk]` (after every step). Pass at most one of the two; neither is supported on CUDA yet |
| `fast.metal_kernel(name, input_names, output_names, source, header='', ensure_row_contiguous=True, atomic_outputs=False, compile_options=None)` | Define a custom, JIT-compiled Metal kernel from source |
| `fast.cuda_kernel(...)` | Define a custom, JIT-compiled CUDA kernel from source |

## Notes

- These are fused equivalents of ops you could otherwise compose from primitives (e.g. `rms_norm` vs. hand-rolled `mean`/`rsqrt`/multiply) — use `mlx.core.fast` when the fused kernel exists, since it reduces memory-bandwidth overhead versus the equivalent op composition.
- The `nn.RMSNorm`/`nn.LayerNorm` layer classes (see nn-layers.md) call into these same fused kernels internally; use the layer form when building a `Module`, the `fast` functions directly for custom forward passes.
- `fast.cross_entropy` is not present in the 0.32.0 sources and is listed in `fast.rst` at 0.32.4. The fused kernel is available on Metal and CUDA; the CPU falls back to the unfused version, which reduces in the dtype of the logits.
- The `gated_delta_update` binding declares no keyword-only marker, so `stream` is not keyword-only (unlike the other `fast` signatures with `*`).
- With `state_at` or `intermediate_states`, inputs that have a fused Metal kernel run the sequential kernel rather than the chunked one, and other inputs run the per-step fallback. `intermediate_states` allocates `T * B * Hv * Dv * Dk` float32 values.
- Source (0.32.5 and 0.33.0 additions): https://ml-explore.github.io/mlx/build/html/python/fast.html (pinned sources: https://github.com/ml-explore/mlx/blob/v0.33.0/docs/src/python/fast.rst, https://github.com/ml-explore/mlx/blob/v0.33.0/python/src/fast.cpp, retrieved 2026-12-23). The signature of `gated_delta_update` is from the `fast.cpp` binding (it has no `nb::sig`).
- Pass `verbose=True` when calling the kernel returned by `fast.metal_kernel` to print the full generated source code of the kernel when it is run (default `False`).
- Custom `metal_kernel`/`cuda_kernel` source strings are compiled and executed on-device — treat kernel source the same as any other code you run: don't build kernel source from unsanitized/untrusted external input.
- `fast.metal_kernel` writes and JIT-compiles raw Metal shading language for MLX's own dispatch, a different workflow from this skill's `msl` category, which documents the Metal Shading Language itself for hand-authored `.metal` compute pipelines outside of MLX.

## Related

- [nn Layers](./nn-layers.md)
- [Compilation](./compilation.md)
