# CGC GPU memory and timing measurement (experimental)

Use DXGI and ETW to measure steady GPU memory and GPU timing with the CGC backend or the Windows ML CG EP.

## Signature / Usage

Steady GPU memory run (replace the LUID with yours from `winml sys --list-device`):

```powershell
winml perf -m model.onnx --runtime winml-ort --ep winmlcg --device gpu --device-luid 0x00000000_0x00000001 --memory-backend dxgi --etw-tracing memory-trace --iterations 4000
```

GPU timing capture that explicitly permits CPU fallback:

```powershell
winml perf -m model.onnx --runtime winml-ort --ep winmlcg --device gpu --etw-tracing trace --allow-cpu-fallback
```

## Options / Props

| Option | Behavior |
| --- | --- |
| `--memory-backend dxgi --etw-tracing <new-directory>` | Separate GPU memory run; existing performance runs keep the default PDH backend. |
| `--warmup-seconds` | Also available for unmonitored single-model inference; finite non-negative only; supplements the warmup count. |
| `--duration` | Measurement also runs at least that long after warmup. |
| `--allow-cpu-fallback` | Requires ETW capture with the CG EP, which disables CPU fallback by default. Accepted but hidden from public help. |
| `WINML_FULL_DIAGNOSTICS=1` | Verbose capture profile (`runtime-ort-gpu-diagnostics-verbose`) with much larger logs; the default profile is `runtime-gpu-timing-minimal`. |

The DXGI mode enforces at least 10 warmup calls and 2 elapsed warmup seconds, then at least 200 measured calls and 10 inference seconds; fewer than 2 accumulated GPU seconds rejects the result (increase `--iterations` and use a fresh output directory).

## Notes

- **Experimental**. Requires Windows 11 version 24H2 or later, ETW permissions, and a compatible experimental CGC runtime and driver; complete [CGC setup](./winml-cli-cgc-setup.md) first.
- Counters: working set (psutil), private commit (not resident RAM), GPU local/non-local from `IDXGIAdapter3` `CurrentUsage` on the selected adapter. Failed queries stay unavailable and invalidate steady results.
- Limitations: Python-thread sampling (requested 10 ms), no allocation-lifetime attribution; the official page says full hardware steady-window validation is still required before using this mode for release gating. Benchmark memory separately from performance acceptance.
- GPU timing samples cover captured CGC work, not end-to-end inference or CPU execution. Keep model, inputs, lowering target, and fallback policy equal when comparing traced GPU time with untraced host time.
- `session.json` records logger name, PID, ETL path, and profile; trace-control commands have a 30 s deadline and `tracerpt` exports 120 s (details in `capture.log`).
- Source: https://learn.microsoft.com/en-us/windows/ai/new-windows-ml/command-line/commands/steady-memory and https://learn.microsoft.com/en-us/windows/ai/new-windows-ml/command-line/reference/gpu-timing-capture (retrieved 2026-12-23; page updated 2026-11-20)

## Related

- [winml perf](./winml-cli-cmd-perf.md)
- [CGC setup](./winml-cli-cgc-setup.md)
