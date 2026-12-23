# vercel remove

Remove deployments by URL/ID, or remove a Vercel Project and all of its deployments (unless `--safe`). Alias: `vercel rm`.

## Signature / Usage

```bash
vercel remove [deployment-url]
vercel remove [deployment-url-1 deployment-url-2]
vercel remove [project-name]
vercel remove my-project --safe
vercel remove dpl_abcdef123456890 --confirm-name dpl_abcdef123456890
vercel remove dpl_eyWt6zuSdeus dpl_uWHoA9RQ1d1o --confirm-name dpl_eyWt6zuSdeus --confirm-name dpl_uWHoA9RQ1d1o
```

## Options / Props

| Name | Shorthand | Description |
|------|-----------|-------------|
| `--safe` | `-s` | Skip removal of deployments with an active preview URL or production domain when removing by project name |
| `--confirm-name <NAME>` | | Approve without a prompt: the exact deployment ID, deployment URL, or project name given in the arguments; repeat once for each target |
| `--yes` | `-y` | Deprecated; use `--confirm-name`. Still works for people and scripts with a deprecation warning; agents cannot approve with it |

## Notes

- Providing a project name removes the entire Vercel Project, with all of its deployments, from the current scope unless `--safe` is used
- With `--safe` and a project name, only removes deployments without active domains
- Deployments can also be removed from the Vercel Dashboard
- Release notes (vercel@65.15.0): agents can no longer delete with `--yes` or by piping `y`. Without `--confirm-name` for every target they get `confirmation_required` (exit `2`), with the list in `data.effects` and the command to run once the user approves
- Source: https://vercel.com/docs/cli/remove (fetched 2026-12-10; `--confirm-name` and `--yes` re-checked 2026-12-24, project-name removal re-checked 2026-12-24)
- Source: https://vercel.com/docs/cli/release-notes (fetched 2026-12-24)

## Related

- [list.md](./list.md)
- [deploy.md](./deploy.md)
