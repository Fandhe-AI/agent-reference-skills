# vercel pull

Sync environment variables and project settings to a local cache under `.vercel/` for use by `vercel build` and `vercel dev`.

## Signature / Usage

```bash
vercel pull [project-path]
vercel pull
vercel pull --environment=preview
vercel pull --environment=preview --git-branch=feature-branch
vercel pull --environment=production
vercel pull --environment=staging
vercel pull --yes
vercel pull --json
```

## Options / Props

| Name | Description |
|------|-------------|
| `--project <name-or-id>`, `-p` | Project to pull from |
| `--yes`, `-y` | Skip new-project setup questions; answers use the current directory for project name and location. Does not choose a team; if you belong to more than one team, also pass `--scope` |
| `--environment` | Environment to pull from: `development` (default), `preview`, `production`, or custom environment name |
| `--git-branch <branch>` | Use with `--environment preview` to include variables for that branch |
| `--json` | Write the result of the pull as JSON |

## Notes

- `[project-path]` is the directory to save the settings in; the default is the current directory
- Only needed if using `vercel build` or `vercel dev`; not needed otherwise
- To export env vars to a file (e.g. `.env`), use `vercel env pull` instead
- Cache location: `.vercel/.env.$target.local`
- Re-run after updating env vars on Vercel to refresh the local cache
- Release notes (vercel@69.9.0): `vercel pull` warns when a project pull writes a `VERCEL_OIDC_TOKEN` for an environment other than Development. That token is always a Development token, so it can't reach that environment's resources. `--json` reports it as an `oidc_token_is_development` warning.
- Source: https://vercel.com/docs/cli/pull (fetched 2026-12-24)
- Source: https://vercel.com/docs/cli/release-notes (fetched 2026-12-24)

## Related

- [env.md](./env.md)
- [build.md](./build.md)
- [dev.md](./dev.md)
