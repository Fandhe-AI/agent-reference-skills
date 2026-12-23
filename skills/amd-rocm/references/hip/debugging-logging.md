# Debugging and Logging

Tools and environment variables for diagnosing HIP application faults and tracing runtime behavior.

## Signature / Usage

Adapted (not in the official docs): the `PATH` value is quoted. `./hipTexObjPitch` is the program name used by the official example; replace it with your own application.

```bash
export PATH="$PATH:/opt/rocm/bin"
rocgdb ./hipTexObjPitch
```

## Options / Props

| Tool / Variable | Description |
| --- | --- |
| ROCgdb | GDB-based source-level debugger for HIP on Linux (ROCm's equivalent to CUDA-GDB); integrates with Eclipse, VS Code, GDB dashboard; installed at `/opt/rocm/bin` |
| `ltrace` | Traces dynamic library calls to observe the ROCm software stack's behavior before deeper debugging |
| `AMD_SERIALIZE_KERNEL` | Serializes kernel execution (values 1-3 control timing) to make faults easier to localize |
| `AMD_SERIALIZE_COPY` | Serializes memory copy operations |
| `HIP_VISIBLE_DEVICES` | Restricts which GPUs are visible to the HIP runtime |
| `GPU_DUMP_CODE_OBJECT` | Extracts compiled kernel code objects for inspection |
| `AMD_LOG_LEVEL` | Diagnostic log verbosity, 0-5 |
| `HIP_LAUNCH_BLOCKING` | Forces synchronous kernel execution |

## Notes

- Setting `AMD_SERIALIZE_KERNEL=3` and `AMD_SERIALIZE_COPY=3` forces synchronous execution so faults appear at the offending call in backtraces; unset these before benchmarking, as they are debug-only and not for production use.
- Memory-violation (VM) faults typically stem from out-of-bounds array access, invalid pointers, missing synchronization, or compiler issues.
- Since ROCm Core SDK 10.1.0, ROCgdb automatically presents the diagnostic inline frame of Clang's `__builtin_verbose_trap` in backtraces, for both AMD64 and AMDGPU targets: after a verbose trap, `__clang_trap_msg$<category>$<message>` is shown as frame #0 (previously the program counter had to be rewound manually to recover the category and message strings). Source: https://rocm.docs.amd.com/en/docs-10.1.0/about/release-notes.html
- Since ROCm Core SDK 10.0.0, the ROCr runtime generates a valid GPU core dump even when a debugger such as ROCgdb or ROCr Debug Agent is already attached to the process, so debugging sessions and core dump collection are no longer mutually exclusive. Source: https://rocm.docs.amd.com/en/docs-10.0.0/about/release-notes.html
- With the TheRock-based Core SDK, `/opt/rocm/bin` remains valid for `PATH` through the symlinks that the `amdrocm` meta package provides for package manager installations; the real install path is `/opt/rocm/core-10.2`.
- WSL2 is a Technology Preview in ROCm 10.2.0. GPU debugging is not supported there, because `rocgdb` and `rocm-debug-agent` require the KFD debug interface; profiling and other KFD-dependent tools are not supported either. Source: https://rocm.docs.amd.com/en/docs-10.2.0/install/rocm.html
- Source: https://rocm.docs.amd.com/projects/HIP/en/docs-10.2.0/how-to/debugging.html
- Source: https://rocm.docs.amd.com/projects/HIP/en/docs-10.2.0/how-to/logging.html
- Source: https://rocm.docs.amd.com/en/docs-10.2.0/about/transition-guide-TheRock.html

## Related

- [error-handling.md](./error-handling.md)
- [env-variables.md](./env-variables.md)
