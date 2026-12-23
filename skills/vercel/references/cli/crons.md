# vercel crons

Manage Cron Jobs from the Vercel CLI: add cron entries to `vercel.json`, list them, and trigger them on demand. Beta command.

## Signature / Usage

```bash
vercel crons add --path /api/cron --schedule "0 10 * * *"
vercel crons list --json
vercel crons run /api/cron
```

## Options / Props

| Name | Description |
|------|-------------|
| `add --path <PATH> / --schedule <EXPRESSION>` | Add a cron job to `vercel.json` (prompts interactively without flags); `--path` must start with `/` |
| `list --json / -p, --project <NAME_OR_ID>` | List configured cron jobs; default subcommand. `--json` for machine-readable output; `--project` defaults to the linked project |
| `run [path] -p, --project <NAME_OR_ID>` | Trigger a deployed cron job immediately by API path (interactive selection when omitted); `--project` defaults to the linked project |

## Notes

- `vercel crons` with no subcommand runs `list`
- `run` reads cron definitions from the deployed project, not local `vercel.json`; deploy first with `vercel deploy --prod`
- The official page marks Cron Jobs as a legacy feature that will be migrated to Schedules, and states `vercel crons` is in beta (tagged `[beta]` in `vercel --help`)
- Not confirmed in the current official page: the `ls` alias, the `vercel cron` alias, and `-F, --format json` (the page documents `--json`)
- Release notes (vercel@69.0.0): `vercel crons ls` and `vercel crons run` read cron jobs from `GET /v1/projects/:id/crons` instead of the project API.
- Cron Jobs are a legacy feature that will be migrated to Schedules (public beta, changelog 2026-11-05); existing jobs migrate automatically after June 30, 2027, once Schedules is generally available, with no action required; the `crons` key and `vercel crons` keep working (changelog 2026-12-17). To migrate early by hand, see https://vercel.com/docs/schedules/migrate-from-cron-jobs
- Source: https://vercel.com/docs/cli/crons (fetched 2026-12-24)
- Source: https://vercel.com/changelog/vercel-cron-jobs-will-migrate-to-schedules (fetched 2026-12-24)
- Source: https://vercel.com/docs/cli/release-notes (fetched 2026-12-24)
- Source: https://vercel.com/changelog/vercel-schedules-is-now-in-public-beta (fetched 2026-12-24)

## Related

- [deploy.md](./deploy.md)
