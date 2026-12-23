# vercel dev

Replicate the Vercel deployment environment locally to test Functions and Middleware without deploying.

## Signature / Usage

```bash
vercel dev
vercel dev --listen 5005
vercel dev --local
vercel dev --yes
```

## Options / Props

| Name | Shorthand | Description |
|------|-----------|-------------|
| `--listen` | | Port to run on |
| `--local` | | Start in a directory not linked to a Vercel Project, without setting up a project or logging in |
| `--yes` | | Skip new-project setup questions; the CLI answers with the current directory as project name and location. Does not choose a team; also pass `--scope` if you belong to several teams |

## Notes

- Run `npm install` before using `vercel dev`
- If your framework's dev command (e.g. `next dev`) already supports all needed features, prefer that over `vercel dev`
- The Development Command configured in Project Settings affects `vercel dev` behavior for the whole team
- With `--local` and no linked project, the CLI does not pull environment variables from Vercel; project settings come from local configuration such as `vercel.json`
- `--experimental-https` appears on the official page only as a `next dev` flag in a related guide link, not as a `vercel dev` option; not confirmed for `vercel dev`
- Not confirmed in the current official page: the `-l` shorthand and the default port 3000 for `--listen`
- Release notes (vercel@67.0.0, 68.0.0, 68.9.0): `vercel dev` pulls the image of an `image` service (`services.<name>.image` in `vercel.json`, a prebuilt Vercel Container Registry image). When the pull fails, it runs a local copy with a warning; with no local copy, it fails and asks you to run `vercel vcr login docker` when the pull isn't authorized. `triggers` in `vercel.json` `functions` is read as `experimentalTriggers`. A `ContainerImage` output returned by a builder is restored by `vercel dev`
- Release notes (vercel@69.5.0): `vercel dev` refuses to start when the directory is linked to a project in another team than the one selected with `--scope`.
- Release notes (vercel@69.2.0): `vercel dev --tunnel` and `vercel tunnel` no longer use a proxy deployment or tunnel alias that has a Deployment Protection Exception.
- Source: https://vercel.com/docs/cli/dev (fetched 2026-12-10)
- Source: https://vercel.com/docs/cli/release-notes (fetched 2026-12-24)

## Related

- [pull.md](./pull.md)
- [build.md](./build.md)
- [env.md](./env.md)
