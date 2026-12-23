# vercel cache

Manage CDN cache, Runtime cache and Data cache for a project: purge, invalidate, or dangerously delete cached content.

## Signature / Usage

```bash
vercel cache purge
vercel cache purge --type cdn
vercel cache purge --type data
vercel cache purge --project my-project
vercel cache purge --project my-app --confirm-name my-app
vercel cache dangerously-delete --tag blog-posts --scope my-team --project my-app --confirm-name my-app
vercel cache invalidate --tag blog-posts
vercel cache dangerously-delete --tag blog-posts
vercel cache invalidate --srcimg /api/avatar/1
vercel cache dangerously-delete --srcimg /api/avatar/1 --revalidation-deadline-seconds 604800
```

## Options / Props

| Name | Description |
|------|-------------|
| `--type` | Cache type for `purge`: `cdn` or `data` (`data` purges the Runtime cache and Data cache; default: both) |
| `--tag` | Cache tag(s) to invalidate or delete (comma-separated). Cannot combine with `--srcimg` |
| `--srcimg` | Source image path; invalidates/deletes all cached transformations of that image |
| `--revalidation-deadline-seconds` | For `dangerously-delete` only: deadline in seconds before deletion; a request arriving earlier is served stale and revalidated in the background, otherwise the content is deleted |
| `--project` | Act on another project by name or ID (shorthand `-p`; global option) instead of the linked project |
| `--confirm-name <PROJECT>` | Approve `purge` or `dangerously-delete` without a prompt by naming the project |
| `--effects-digest <DIGEST>` | Agents must pass the digest from the preview together with `--confirm-name`; if the effects change, the cache is unchanged |
| `--yes` | Deprecated for all three cache commands; agents cannot use it to approve `purge` or `dangerously-delete`. `invalidate` does not ask for confirmation and ignores it |

## Notes

- `purge`: immediately removes CDN cache; subsequent requests serve MISS
- `invalidate`: marks cached content as STALE; subsequent requests revalidate in background
- `dangerously-delete`: immediately removes cached content; subsequent requests block while revalidating
- `--tag` and `--srcimg` are mutually exclusive
- `--srcimg` must exactly match how the app references the source image (relative path or full URL, including query parameters); source image tags may contain commas and are at most 1013 bytes of UTF-8. `--srcimg` works with both `invalidate` and `dangerously-delete`
- On some plans projects in a team share one Runtime cache or Data cache; purging a shared cache deletes cached data of every project in the team
- Release notes (vercel@67.0.0): `vercel cache invalidate` no longer asks for confirmation or needs `--yes`: marking cached content stale is an ordinary change, and the content is still served while it revalidates. When the project comes from the directory's link, the command shows it in a Project row first. `--yes` is still accepted, so scripts that pass it keep working.
- Release notes (vercel@69.1.0): `cache purge` and `cache dangerously-delete` take `--confirm-name <PROJECT>` in place of `--yes`; agents without it get `confirmation_required` (exit `2`), and a digest mismatch fails with `effects_changed` (exit `1`). `dangerously-delete` is severe, so an agent approving without a terminal also needs an explicit team. People and scripts keep the previous y/N question.
- Source: https://vercel.com/docs/cli/cache (fetched 2026-12-10; approval sections re-checked 2026-12-24)
- Source: https://vercel.com/docs/cli/release-notes (fetched 2026-12-24)

## Related

- [deploy.md](./deploy.md)
