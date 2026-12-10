# Profiler

## Signature / Usage

```bash
# build
make cutlass_profiler -j
cmake .. -DCUTLASS_NVCC_ARCHS="70;75;80" -DCUTLASS_LIBRARY_KERNELS=all -DCUTLASS_UNITY_BUILD_ENABLED=ON

# profile a specific problem
cutlass_profiler --operation=Gemm --m=1024 --n=1024 --k=128

# search for the best-performing kernel matching a pattern
cutlass_profiler --kernels=*gemm* --enable-kernel-performance-search --sort-results-flops-per-sec

# sweep K and write a CSV report
cutlass_profiler --kernels=cutlass_simt_sgemm_128x128_nn --m=3456 --n=4096 --k=8:4096:8 --output=report.csv
```

```bash
cutlass_profiler --operation=block_scaled_gemm --A=fe2m1 --B=fe2m1 --dist-A=uniform_bits --dist-B=uniform_bits --dist-SFA=uniform,min:0.1,max:10,scale:-1 --dist-SFB=uniform,min:0.1,max:10,scale:-1
```

## Options / Props

| Flag | Description |
| --- | --- |
| `--operation` | Operation kind: `Gemm`, sparse GEMM, `Conv2d`, `Conv3d` |
| `--m` / `--n` / `--k` | Problem size (supports ranges, e.g. `8:4096:8`) |
| `--kernels` | Glob filter over kernel names |
| `--enable-kernel-performance-search` | Exhaustive search across candidate kernels |
| `--sort-results-flops-per-sec` | Sort results by measured GFLOP/s |
| `--output` | Write results to CSV |
| `--dist=<distribution>` | Data distribution of input tensors: `uniform*`, `gaussian`, `identity`, `sequential`, `uniform_bits` (v4.9.0). `uniform_bits` draws random bits instead of random values, so every bit pattern of the element type is equally likely |
| `--dist-<tensor>=<distribution>` | Data distribution of one input tensor, named as the operation names it (`A`, `B`, `C`, `SFA`, `SFB`, ...); overrides `--dist` and the element type defaults for that tensor only (v4.9.0) |
| `--epsilon=<error>` | Floating-point error threshold (default `0.05` as of v4.9.0); `--epsilon=0` requires element-wise equality (`==`) |
| `--nonzero-floor=<floor>` | Near-zero comparison scale (default `1/256` as of v4.9.0); used with a nonzero epsilon to scale the absolute tolerance near zero |
| `CUTLASS_LIBRARY_INSTANTIATION_LEVEL` | Four-digit instantiation-level control (instruction shapes, MMA shape multipliers, cluster shapes, schedule pruning) — required to manage the combinatorial kernel space on Hopper (SM90) and Blackwell (SM100) |

## Notes

- `emit_kernel_listing.py` lets you emit and test a custom subset of profiler kernels with specific runtime arguments.
- Hopper/Blackwell kernel spaces are large enough that the profiler needs `CUTLASS_LIBRARY_INSTANTIATION_LEVEL` to bound how many instruction-shape/cluster-shape/schedule combinations get instantiated.
- v4.9.0 floating-point verification: equal values (`a == b`) pass immediately. Otherwise a strict inequality is used. If either value is zero, or `abs(a) + abs(b) < nonzero_floor`, it requires `abs(a - b) < epsilon * nonzero_floor`; otherwise it requires `abs(a - b) < epsilon * (abs(a) + abs(b))`. The floor scales the absolute tolerance near zero; it does not replace small values with zero. With the defaults, `a=0.001` and `b=0.002` fail (difference 0.001 exceeds `epsilon * nonzero_floor = 0.0001953125`). The default epsilon is not a 5% bound relative to the reference value, and a `Passed` result does not imply exact equality. `--epsilon=0` selects element-wise equality (`==`, not a bit-pattern comparison: positive and negative zero compare equal). Integer and complex comparisons use element-wise equality.
- v4.9.0 distributions for narrow types: `--dist=uniform` draws from `[min, max]` and rounds to the nearest representable value, so unevenly spaced narrow-type codes appear unevenly (for `--dist=uniform,min:-6,max:6,scale:-1`, the `e2m1` code for 4.0 covers [3.5, 5] and makes up 12.5% of the elements, the code for 0.5 covers [0.25, 0.75] and makes up 4.2%). `--dist=uniform_bits` gives each of the 16 `e2m1` codes 1/16 of the elements. The bash example above fills the `e2m1` operands of NVFP4 and MXFP4 kernels with uniform bits and draws their scale factors from [0.1, 10].
- Prior to v4.9.0 the docs described `--epsilon` as "Setting to zero (default) requires bit-level equivalence" and `--nonzero-floor` as "Results whose absolute value is less than this quantity are treated as zero"; v4.9.0 replaces both.
- Source: https://github.com/NVIDIA/cutlass/blob/v4.9.0/media/docs/cpp/profiler.md (tag v4.9.0, retrieved 2026-12-10)

## Related

- [Quickstart](./quickstart.md)
- [GEMM Heuristics](./gemm-heuristics.md)
- [GEMM Performance Measurement](./gemm-performance-measurement.md)
