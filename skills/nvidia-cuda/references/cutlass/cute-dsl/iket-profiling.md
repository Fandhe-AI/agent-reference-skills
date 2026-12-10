# IKET Profiling (In-Kernel Event Tracing)

## Signature / Usage

```python
@cute.kernel
def k(...):
    cute.experimental.iket.mark("phase_start")
    cute.experimental.iket.range_push("mainloop")
    ...
    cute.experimental.iket.range_pop()

    tok = cute.experimental.iket.sentinel_token("cross_iter")
    cute.experimental.iket.range_start(tok)
    ...
    cute.experimental.iket.range_end(tok)
```

```bash
run-iket profile --postprocess perfetto -- python kernel.py
```

```bash
# 4.9.0: install the optional tools wheel (provides run-iket and `import iket`)
pip install "nvidia-cutlass-dsl[tools]"       # CUDA 12.9
pip install "nvidia-cutlass-dsl[cu13,tools]"   # CUDA 13.x
```

```bash
# view the resulting .pftrace at https://ui.perfetto.dev/
```

## Options / Props

| Function | Purpose |
| --- | --- |
| `mark(name, [payload])` | Point annotation |
| `range_push()` / `range_pop()` | Stack-based (LIFO) duration range |
| `range_start(token)` / `range_end(token)` | Token-based duration range |
| `sentinel_token(name)` | Token without a runtime event, for ranges spanning loop iterations |

| Constraint | Detail |
| --- | --- |
| Supported architectures | SM90, SM100, SM103, SM110, SM120 |
| Warp divergence | A range's push/pop (or start/end) pair must stay within the same divergent branch |
| Prefetch loops | IKET ranges cannot be placed inside `cutlass.range(..., prefetch_stages=...)` |
| Name length | Max 32 characters; overhead rises beyond ~30 unique names |
| Payload types | Python bool/int/float, CuTe DSL scalars only — no tensors/tuples/aggregates |
| Profiler conflicts | `run-iket profile` cannot run alongside Nsight Compute, Nsight Systems or other CUPTI-based tools; to combine IKET with Nsight Systems use `run-iket nsys-profile` (Blackwell or newer) |
| Platforms | `run-iket` and the tools wheel: Linux x86_64 and aarch64 only |

## Notes

- Warp-level payload semantics: if threads diverge on payload evaluation, the first active thread's value is recorded.
- 64-bit payloads cost more than 32-bit or no-payload events; avoid high-frequency instrumentation in innermost loops; IKET changes generated code and can affect compiler optimizations.
- CHANGELOG 4.8.0: Rubin (SM107) kernels can now be profiled. Timing data can be dumped for a specific cluster only (previously all clusters were profiled), which reduces profiling overhead. Task Scheduling can instrument the schedule with IKET ranges when constructing `TaskManager` objects with `iket_enable_profiling=True`: task execution generates an IKET range, and individual pipeline stages in a schedule may generate separate ranges via `iket_profiling_stages`. The protobuf requirement of the IKET profiler was reduced from 6.30 to 4.21. The CHANGELOG states SM107 profiling support, while the supported-architecture list in the table above (IKET documentation) does not mention SM107; the two sources are not reconciled here.
- Trace timestamps use a trace-local timebase (32 ns granularity) — compare only within one trace, not across traces.

- Installation change (4.9.0): `run-iket` is no longer bundled with `nvidia-cutlass-dsl`; it is provided by the separate `nvidia-cutlass-dsl-tools` wheel, installed with the `tools` extra. Device-side `cutlass.cute.experimental.iket` annotations stay in the default DSL installation. When extending an existing installation, use the same DSL version and package index (for example `nvidia-cutlass-dsl[tools]==4.9.0`). Check with `python -c "import iket; print(iket.__file__)"` and `run-iket --help`. IKET profiling is supported only on Linux x86_64 and aarch64; on Windows omit the `tools` extra.
- New `run-iket profile` options (4.9.0 docs): `--capture-range cudaProfilerApi` collects only launches between `cudaProfilerStart()` and `cudaProfilerStop()`; `--warp-trace` / `--cta-trace` record only warp or CTA lifetimes for every kernel, without IKET annotations (markers and ranges in the kernel are not recorded in these modes). The JSON output gains `ctaLifetimes[]` (only with `--cta-trace`) and `captureRegionIndex` (the Profiler API region containing the launch, otherwise `null`).
- `run-iket nsys-profile` (4.9.0 docs): runs the workload under Nsight Systems with the IKET plugin (in the tools wheel) so IKET ranges, markers and warp lifetimes appear on the same timeline as the Nsight Systems data, including multi-process / multi-GPU workloads (put the launcher such as `mpirun` or `torch.distributed.run` in front of the workload command). Requirements: Blackwell (SM100) or newer GPU except Jetson Thor (SM110), Nsight Systems 2026.5.1 or newer (on `PATH` or `--nsys /path/to/nsys`), Linux x86_64 / aarch64. By default only the cluster at grid coordinate `0,0,0` is collected per launch; use `--enabled-cluster X,Y,Z` or `--full-grid`. Extra Nsight Systems options go in one quoted `--nsys-args "--name=value"` string; `--print-nsys-command` prints a single-use Nsight Systems command without running it.
- The 4.9.0 docs say the example `fp16_gemm_4_iket.py` requires a Blackwell GPU (it uses `tcgen05`); on Hopper apply the IKET APIs to a kernel that supports SM90. The 4.9.0 docs no longer reference the `iket_compile_options.py` example.
- Source: https://github.com/NVIDIA/cutlass/blob/v4.9.0/media/docs/pythonDSL/guides/iket_profiling.rst (tag v4.9.0, retrieved 2026-12-10)
- Source: https://github.com/NVIDIA/cutlass/blob/v4.9.0/CHANGELOG.md (tag v4.9.0, retrieved 2026-12-10)

## Related

- [Debugging](./debugging.md)
- [Autotuning GEMM](./autotuning-gemm.md)
