# Configuring Memory and CPU

Determines how much memory and CPU a function can use. Configurable via the dashboard or Vercel CLI (Pro/Enterprise only); not configurable in `vercel.json`.

## Memory / CPU Types

| Type | Memory / CPU | Use Case |
|------|-------------|----------|
| Standard | 2 GB / 1 vCPU | Default; predictable performance for production |
| Performance | 4 GB / 2 vCPUs | Latency-sensitive apps, CPU-intensive SSR workloads |

## Limits by Plan

| Plan | Default | Maximum |
|------|---------|---------|
| Hobby | 2 GB / 1 vCPU | 2 GB / 1 vCPU (not configurable) |
| Pro | 2 GB / 1 vCPU | 4 GB / 2 vCPUs |
| Enterprise | 2 GB / 1 vCPU | 4 GB / 2 vCPUs |

## How to Configure

1. Dashboard: **Project Settings → Functions → Advanced Settings → Function CPU**
2. Select memory size (Standard or Performance)
3. Save — changes apply to all **future** deployments; must redeploy to take effect

From the CLI (Pro and Enterprise; redeploy to apply):

```bash title="terminal"
vercel project update my-project --function-cpu performance
```

Pass the tier as `standard` or `performance`.

## Detecting Out-of-Memory Failures

- An out-of-memory function is stopped and the request returns a `5xx` error; filter Runtime Logs by route and check failed requests for memory limit errors
- Observability > Functions, the route, **Advanced metrics** shows **Memory Usage**; with Observability Plus, query **Peak Memory** (P99). Consistent 80-90% of the limit means larger requests or spikes could exhaust memory
- Isolated crashes on low-traffic routes may not trigger error anomaly alerts
- Check peak memory usage on the affected route before changing the memory size

## Notes

- Memory size **cannot** be set in `vercel.json`; attempting to do so produces a build-time warning
- Hobby users always use 2 GB / 1 vCPU (managed by Vercel on fluid compute, minimum 1 vCPU)
- Increasing memory also increases CPU allocation, which can reduce execution time for CPU-intensive tasks
- Projects created before 2019-11-08 have legacy defaults: 1024 MB / 0.6 vCPU (Hobby) or 3008 MB / 1.67 vCPU (Pro/Enterprise)
- Memory is not directly billed; it affects two fluid compute pricing dimensions: Active CPU (more CPU can reduce Active CPU time for CPU-bound work) and Provisioned Memory (larger settings increase the GB-hour rate); Invocations are billed separately
- To view a function's memory size: dashboard project > Deployments > a deployment > Resources > open the function in Observability and hover the information icon next to its name
- Source: https://vercel.com/docs/functions/configuring-functions/memory (fetched 2026-12-26)

## Related

- [limitations.md](./limitations.md)
- [usage-and-pricing.md](./usage-and-pricing.md)
- [fluid-compute.md](./fluid-compute.md)
