# vercel inspect

Retrieve information about a Vercel deployment by URL or ID.

## Signature / Usage

```bash
vercel inspect [deployment-id-or-url]
vercel inspect https://example-app.vercel.app --logs
vercel inspect https://example-app.vercel.app --wait
vercel inspect https://example-app.vercel.app --logs --wait
```

## Options / Props

| Name | Shorthand | Description |
|------|-----------|-------------|
| `--timeout` | | Time to wait for deployment completion (default: 3m); accepts ms-compatible strings like `5m`, `30s` |
| `--wait` | | Block until the specified deployment completes |
| `--logs` | `-l` | Print build logs instead of deployment info |

## Notes

- If `--wait` times out while the deployment is still in progress, the command exits `1` in vercel@64.1.0 and later; a timeout does not mean the deployment is ready
- If deployment is queued or canceled there are no logs to display
- Combine `--logs --wait` to stream all build logs until deployment is ready
- Release notes (vercel@69.8.0): `vercel inspect` has a Deployment Checks section, with failed checks first, only the latest attempt of each check, and what each check blocks. `--json` includes all runs and their links in `checkRuns`, or `null` with a warning when the results are unavailable.
- Release notes (vercel@69.9.0): `vercel inspect` reads piped stdin to the end. Input stops at 1 MiB, and the read fails if stdin stays open with no new input for 5 seconds. A failed or oversized read is reported as an error (a JSON error document with `--json` or in non-interactive runs).
- Source: https://vercel.com/docs/cli/inspect (fetched 2026-11-14)
- Source: https://vercel.com/docs/cli/release-notes (fetched 2026-12-24)

## Related

- [list.md](./list.md)
- [logs.md](./logs.md)
- [deploy.md](./deploy.md)
