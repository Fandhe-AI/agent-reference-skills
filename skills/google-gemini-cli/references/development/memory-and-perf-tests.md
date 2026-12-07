---
source: https://geminicli.com/docs/integration-tests
---

# Memory and performance regression tests

Nightly regression suites that compare heap growth (`memory-tests`) and wall-clock, CPU and event loop delay (`perf-tests`) against committed baselines.

## Signature / Usage

```bash
npm run test:memory
```

```bash
UPDATE_MEMORY_BASELINES=true npm run test:memory
```

```bash
npm run test:perf
```

```bash
UPDATE_PERF_BASELINES=true npm run test:perf
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| `UPDATE_MEMORY_BASELINES` | env var (`true`) | Runs memory tests, takes median snapshots and overwrites `memory-tests/baselines.json`. |
| `UPDATE_PERF_BASELINES` | env var (`true`) | Runs perf tests multiple times (with warmup), applies IQR outlier filtering and overwrites `perf-tests/baselines.json`. |

## Notes

- Memory tests (`memory-tests` directory) are not part of `npm run test` or `npm run test:e2e`; they run nightly in CI. Harness: `MemoryTestHarness` in `packages/test-utils` forces garbage collection multiple times, takes median snapshots, compares against baselines with a 10% tolerance, and can analyze sustained leaks across 3 snapshots using `analyzeSnapshots()`.
- Performance tests (`perf-tests` directory) are also not part of the default commands and run nightly in CI. Harness: `PerfTestHarness` in `packages/test-utils` measures wall-clock time with `performance.now()`, CPU with `process.cpuUsage()`, event loop delay with `perf_hooks.monitorEventLoopDelay()`, applies IQR (Interquartile Range) filtering, and compares against baselines with a 15% tolerance.
- After updating baselines, review the changes and commit the updated baseline file.
- Source: https://geminicli.com/docs/integration-tests (v0.72.1, retrieved 2026-12-07)

## Related

- [Integration tests](./integration-tests.md)
