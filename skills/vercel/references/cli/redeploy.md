# vercel redeploy

Rebuild and redeploy an existing deployment.

## Signature / Usage

```bash
vercel redeploy [deployment-id-or-url]
vercel redeploy https://example-app.vercel.app --no-wait
vercel redeploy https://example-app-6vd6bhoqt.vercel.app > deployment-url.txt
vercel redeploy https://example-app.vercel.app --environment=staging
```

## Options / Props

| Name | Description |
|------|-------------|
| `--no-wait` | Exit immediately after requesting redeploy without waiting for completion |
| `--environment` | Environment to redeploy to: `production`, `preview`, or a custom environment name. Without it, redeploys to the environment of the original deployment |

## Notes

- `stdout` is always the new deployment URL; suitable for piping
- If the original deployment was created with `vercel deploy --prebuilt`, the redeploy reuses its prebuilt output and does not rebuild from source. To build with the latest env vars and settings, run `vercel pull`, `vercel build`, and `vercel deploy --prebuilt` with the same `--environment` value
- The current official page documents `--environment` only; `--target` is not confirmed in official docs
- Example redeploying a preview deployment to a custom environment named `staging`: `vercel redeploy https://example-app-6vd6bhoqt.vercel.app --environment=staging`
- Check `stderr` and exit code in CI scripts for error handling
- Release notes (vercel@69.9.0): for a deployment blocked by its commit author on a Hobby team, `vercel redeploy` says that only commits by the team owner deploy and points to Account Settings > Authentication to connect the owner's Git login. `--json` adds `blocked.accountAuthenticationUrl` (`null` unless that applies) and explains the recovery in `hint`.
- Source: https://vercel.com/docs/cli/redeploy (fetched 2026-12-10)
- Source: https://vercel.com/docs/cli/release-notes (fetched 2026-12-24)

## Related

- [deploy.md](./deploy.md)
- [rollback.md](./rollback.md)
- [promote.md](./promote.md)
