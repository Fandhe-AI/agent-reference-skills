# Concurrency Scaling

Vercel Functions scale automatically based on demand. When demand for concurrent function executions exceeds available capacity, Vercel returns `503 FUNCTION_THROTTLED`.

## Signature / Usage

To find recent `503` responses from a linked project directory (Vercel CLI v64.0.0 or later):

```bash title="terminal"
vercel logs requests --query 'httpStatus:503' --since 30m
```

The query filters by status, so check that the error page shows `FUNCTION_THROTTLED`.

## Causes and Remedies

Throttling can happen when traffic spikes or when slow API calls keep requests running longer. In rare cases Vercel also throttles requests during unusually high platform load. Compare **Invocations** in Observability > Functions during the failures with a normal period, and request durations in Runtime Logs.

| What changed | How to reduce concurrent work |
| --- | --- |
| More requests for the same public content | Cache shared responses on the CDN, or use Incremental Static Regeneration for pages that don't need to render on every request |
| Repeated requests from one source | If the traffic is unwanted, rate limit the affected route |
| Longer requests at similar traffic levels | Check **Outgoing Requests** for slow APIs; set timeouts on API calls and database queries so the handler can return an error before its maximum duration |

## Notes

- On Node.js and Python, Fluid compute also lets concurrent requests share a function instance while they wait for data
- If the errors persist, contact Vercel Support with the deployment URL, request IDs, and the time of the failures
- The former concurrency-scaling docs page now redirects to the Functions limits page, which states only that concurrency scales automatically based on demand. The numeric concurrency and burst limits listed here before are no longer published there
- Source: https://vercel.com/docs/functions/limitations (fetched 2026-12-26)
- Source: https://vercel.com/docs/errors/function_throttled (fetched 2026-12-26)

## Related

- [fluid-compute.md](./fluid-compute.md)
- [limitations.md](./limitations.md)
- [usage-and-pricing.md](./usage-and-pricing.md)
