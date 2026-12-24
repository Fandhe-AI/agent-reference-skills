# vercel login

Authenticate with your Vercel account through the CLI.

## Signature / Usage

```bash
vercel login
vercel login [email]
vercel login --github
```

## Notes

- For CI/CD where manual input is not possible, use `VERCEL_TOKEN` env var or `--token` global option for the deploy commands; `vercel login` itself refuses `VERCEL_TOKEN` (see below)
- `--token` flag takes precedence over `VERCEL_TOKEN` if both are provided
- The current official page documents only `vercel login`; the `[email]` and `--github` forms are not confirmed in the current official docs. To create an account use `vercel signup`
- You don't need an account or a login to deploy: `vercel deploy --temporary` gives a live URL, and the project can be claimed later (see [deploy.md](./deploy.md))
- Release notes (vercel@69.1.0): `vercel login` and `vercel signup` refuse `VERCEL_TOKEN`, and explain the error in agent JSON.
- Source: https://vercel.com/docs/cli/login (fetched 2026-12-10)
- Source: https://vercel.com/docs/cli/release-notes (fetched 2026-12-24)

## Related

- [logout.md](./logout.md)
- [oidc.md](./oidc.md)
- [whoami.md](./whoami.md)
- [global-options.md](./global-options.md)
