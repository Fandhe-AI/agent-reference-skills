# Profiling and Debugging Tools

Performance analysis and code debugging utilities for GPU applications running on ROCm.

## Signature / Usage

```bash
# Source-level debugging of a HIP application
rocgdb ./myapp

# Trace/profile a GPU application
rocprofv3 --hip-trace -- ./myapp
```

## Options / Props

| Tool | Role |
| --- | --- |
| ROCdbgapi | ROCm debugger API library |
| ROCgdb | Source-level debugger for Linux, based on the GNU Debugger (GDB) |
| ROCm Compute Profiler | Kernel-level profiling for machine learning and HPC workloads |
| ROCm Systems Profiler | Comprehensive profiling and tracing of applications |
| ROCprofiler-SDK | Toolkit for developing analysis tools for profiling and tracing GPU applications |
| rocprofv3 | Command-line interface for ROCprofiler-SDK; no code changes needed, including advanced features such as ATT, PC sampling, and SPM |
| ROCprof Compute Viewer | Desktop GUI for visualizing instruction-level ATT data (wavefront execution timelines, ISA hotspots, stall attribution) |
| ROCm Optiq | Unified visualization application for profiling data from ROCm Systems Profiler and ROCm Compute Profiler (ROCm Extras; beta) |
| ROCr Debug Agent | Prints the state of all AMD GPU wavefronts that caused a queue error |

## Notes

- ROCm Core SDK 10.2.0 (ROCprofiler-SDK 1.4.2, ROCm Systems Profiler 1.10.0, ROCm Compute Profiler 3.10.0, ROCgdb 16.3, ROCdbgapi 0.82.1, ROCr Debug Agent 2.2.0). 10.1.0 shipped ROCprofiler-SDK 1.4.1 / Systems Profiler 1.9.0 / Compute Profiler 3.9.0 / ROCdbgapi 0.80.0
- The official overview page (`components/profiling-tools-overview`) describes six profiling tools built on ROCprofiler-SDK, and the selection page (`components/profiling-tools-selection`) gives guidance on choosing one; work top-down from system level (ROCm Systems Profiler) to kernel level (ROCm Compute Profiler) to instruction level (rocprofv3 ATT with ROCprof Compute Viewer)
- ROCm Systems Profiler 1.9.0 removed the deprecated `rocprof-sys-user` library and its C API (`rocprofsys_user_*`, `<rocprofiler-systems/user.h>`), including the `user` find_package component; use ROCTx (`rocprofiler-sdk-roctx`) instead. The causal macros moved to `rocprof-sys-causal-api` (`find_package(rocprofiler-systems COMPONENTS causal-api)`)
- ROCm Systems Profiler: rocpd (`rocpd.db`) is now the default output format; Perfetto output needs `--output-format proto`
- ROCm Compute Profiler 3.9.0 removed the CSV output backend, `--format-rocprof-output`, and `--join-type`; profiling always writes `rocpd`, and workloads captured with the CSV backend by an earlier release must be profiled again before analysis
- ROCprofiler-SDK 1.4.1 adds kernel replay (Beta; `rocprofv3 --replay-mode kernel --kernel-replay-beta-enabled`, requires `--pmc`) and HIP event tracing (`hipEventRecord` / `hipStreamWaitEvent`)
- 10.2.0 ROCprofiler-SDK: device-wide counter sampling with the Streaming Performance Monitor (SPM; gfx1200 / gfx1201 / gfx1250), thread trace allocates queues only on GPUs that load a code object (`--att-resource-mode`), SQTT markers and the `rocprof-trace-decoder` Python API ship with ROCm, HIP API tracing for `hipKernelSetAttributeForDevice` / `hipLibraryGetModule` / `hipModuleEnumerateFunctions`
- 10.2.0 ROCm Systems Profiler adds the `rocsys` unified command (`rocsys -- ./app`, `rocsys rewrite`, ...), hipFile I/O telemetry (`ROCPROFSYS_USE_HIPFILE`) and attach in containers
- Breaking (10.2.0) in ROCm Compute Profiler 3.10.0: profile-mode `-d` / `--dispatch` now sets the output directory (dispatch IDs start at 1); select dispatches with `--kernel-iteration-range`. Analyze-mode `--gui` / `--tui` are deprecated. Adds MXFP8 roofline on MI350 Series, experimental `--experimental --membw-analysis`, and `pip install "rocm-profiler[compute-analyze]"` with `rocprof-compute analyze --verify-deps`
- Source: https://rocm.docs.amd.com/en/latest/about/release-notes.html (ROCm Core SDK 10.2.0 release notes, retrieved 2026-12-10)
- ROCgdb 16.3 shows the Clang `__builtin_verbose_trap` diagnostic frame (`__clang_trap_msg$<category>$<message>`) as frame #0 in backtraces
- Profiling and GPU debugging (`rocgdb`, ROCr Debug Agent) are not supported on WSL2 in 10.1.0. In 10.2.0 ROCprofiler-SDK adds a tech preview of compute and profiling on WSL2 for RDNA 3.5 gfx1150 (rocprofv3 counter collection and `--att`) and `rocprofv3 --pmc` no longer aborts on WSL2; the 10.2.0 release notes do not change the statement for `rocgdb` / ROCr Debug Agent
- ROCgdb is a user-facing debugger; ROCdbgapi is the lower-level library it (and other debuggers) is built on
- ROCprofiler-SDK is the toolkit for building custom profiling tools; ROCm Compute Profiler and ROCm Systems Profiler are the ready-to-use profiler applications built on top of it

## Related

- [Control and Monitoring Tools](./control-monitoring-tools.md)
- [Runtime and Compilers](./runtime-and-compilers.md)
