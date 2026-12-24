# vercel deploy

Deploy a Vercel project. Default command when no subcommand is specified.

## Signature / Usage

```bash
vercel
vercel deploy
vercel deploy --prod
vercel deploy --prebuilt --archive=tgz
vercel deploy --environment=staging
vercel --project my-project
vercel deploy --turbo
vercel deploy --temporary
vercel deploy wait dpl_abc123 --timeout 5m --json
vercel deploy --scope my-team --project my-project
vercel index.html            # single-file deployment
vercel index.html --dry      # preview without uploading
vercel index.html --temporary  # unauthenticated, .html only
```

## Options / Props

| Name | Shorthand | Description |
|------|-----------|-------------|
| `--prebuilt` | | Upload results from `vercel build` in `.vercel/output`; skips Vercel cloud build |
| `--build-env` | | Build-time environment variable as `KEY=value` (repeatable) |
| `--yes` | | Skip new-project setup questions; use defaults. Does not choose a team; also pass `--scope` if you belong to several teams |
| `--env` | | Runtime environment variable as `KEY=value` (repeatable) |
| `--project` | | Project name or ID to deploy to without linking the directory (default: the linked project) |
| `--prod` | | Deploy to the production domain |
| `--skip-domain` | | With `--prod`: skip custom domain assignment (use `vercel promote` later) |
| `--regions` | | Region IDs for Vercel Functions |
| `--no-wait` | | Do not wait for the deployment to finish before exiting |
| `wait <deployment>` | | Subcommand: follow an existing deployment by ID or URL; takes `--timeout` (default `45m`) and `--json` |
| `--force` | | Force new deployment ignoring build cache |
| `--with-cache` | | Retain build cache when using `--force` |
| `--archive` | | Compress deployment before upload; value: `tgz` |
| `--logs` | | Print build logs during deployment |
| `--meta` | | Metadata key-value as `KEY=value` (repeatable); filterable via `vercel list --meta` |
| `--environment` | | Target environment: `production`, `preview`, or custom environment name; `--prod` equals `--environment=production` |
| `--turbo` | | Use a Turbo build machine for one deployment without changing the project's build machine settings |
| `--temporary` | | Create a temporary deployment without logging in (only when the CLI has no credentials) |
| `--json` | | `stdout` is a JSON document instead of the deployment URL (also the case in non-interactive mode) |
| `--guidance` | | Show suggested next steps after deployment completes (displayed by default unless guidance is turned off) |

## Notes

- `stdout` is the deployment URL; with `--json` or in non-interactive mode it is a JSON document. Suitable for piping
- `stderr` carries error messages; check exit code in CI scripts
- When using `--prebuilt`, System Environment Variables are absent at build time. `vercel redeploy` on a prebuilt deployment reuses its prebuilt output. Prebuilt deployments cannot use `dpl_` as a user-configured deployment ID prefix
- Fast static deployments: Vercel automatically makes eligible static deployments ready without a build step. Supported: only HTML (`.html`, `.htm`) or Markdown (`.md`) files, up to 100 files and 25 MB total (the previous version of this page said 10 files and 5 MB). Eligibility also depends on project build settings and deployment configuration; other deployments use the standard flow
- Single-file deployments: pass one file path to `vercel` / `vercel deploy` (e.g. `vercel index.html`, `vercel deploy README.md`). The CLI uploads only that file with static settings and does not use the linked project; by default the project is named after the file (use `--project` to choose). Logged in: any extension; a single-file `--temporary` deployment supports only `.html`; `--dry` previews without uploading
- Single-file constraints: `--prebuilt`, `--archive` and `--local-config` require a directory deployment; files excluded by `.vercelignore` or the default ignore list are refused; hidden files need confirmation (pass `--yes` in scripts)
- `--temporary`: warns and creates a normal deployment when logged in, fails in non-interactive mode; builds locally and deploys prebuilt output unless `--prebuilt` with an existing `.vercel/output`; always targets production (any other `--environment` errors); prints a claim URL and expiry; not available in CI or in a directory already linked to a project
- The first deployment of a new project is always a production deployment even without `--prod`
- To associate a CLI deployment with a Git branch, pass `--meta` keys per provider (GitHub `githubDeployment=1` + `githubCommitRef`, GitLab `gitlabDeployment=1` + `gitlabCommitRef`, Bitbucket `bitbucketDeployment=1` + `bitbucketCommitRef`); for local or prebuilt deployments run `vercel pull --environment=preview --git-branch=feature-checkout` before `vercel build`. `--git-branch` is shown on the official page only as a `vercel pull` option, not as a `vercel deploy` option
- Not confirmed in the current official page: `--target` (replaced by `--environment` in the official examples), `--name` / `-n`, `--public`, and the shorthands `-b`, `-e`, `-f`, `-l`, `-m`. The `--turbo` flag, previously missing from the docs page, is now documented (the earlier changelog-based CLI 59.20.0 note is not repeated on the page)
- Release notes (vercel@68.7.0): bare `vercel` asks once before it first uploads a directory. When a person at a terminal runs `vercel` with no command in a directory that isn't linked to a project, the CLI shows the directory and asks `Upload and deploy this directory? All future vercel invocations will cause a deployment. (y/N)` before logging in or uploading anything. The answer is saved as `deployWithoutCommand` in the global config: yes deploys from then on without asking, and no shows help from then on when a person runs `vercel` at a terminal. CI, agents, non-interactive runs, and linked directories deploy as before and never see the question, and CI, agents, and non-interactive runs deploy even after a saved no. To change the answer, run `vercel version deploy-without-command enable` or `disable`; `status` shows it. `vercel deploy` always deploys
- Release notes (vercel@68.9.0): `triggers` in `vercel.json` `functions` (including service functions) is accepted as the stable name of `experimentalTriggers`, with the same fields; `vercel build`, `vercel dev`, and `vercel deploy` send and read it as `experimentalTriggers`. A function that sets both is rejected
- Release notes (vercel@68.0.0, 68.3.0, 68.7.0, 67.0.0): `publishContainerImages` in `vercel.json` (top-level, `services.<name>`, `schedules.<name>`, and `builds[].config`) pushes Dockerfile images to Vercel Container Registry when OCI layout output is enabled (also the container images of Next.js `route.go` handlers); `image` in `services.<name>` and `daemons.<name>` runs a prebuilt Vercel Container Registry image instead of building one (an image without a tag or digest runs `:latest`); command schedules accept a prebuilt Vercel Container Registry image; services take a `proxy` field with the same shape as the top-level `proxy`
- Release notes (vercel@66.5.0): the CLI no longer prints the `Vercel CLI <version>` line on stderr with `--non-interactive` or when an AI agent runs the command with no terminal on stdin; `--non-interactive=false` restores it, and `vercel --version` always prints it
- Release notes (vercel@66.0.0, Major): `vercel` no longer falls back to the JS CLI on macOS, Linux and Windows x64/arm64; when the native binary can't be installed, downloaded or started it reports why, and suggests `vercel@65.16.0` (the last release that still falls back) if no fix works
- `vercel deploy wait <deployment>` follows an existing deployment by ID or URL (use after `--no-wait`; it does not create another deployment). It reports each stage, then the summary and URL; `--timeout` defaults to `45m`, and on timeout it exits with code `1` while the deployment can continue
- If `--scope` selects a different team from the linked project's team, the CLI stops before uploading; keep `--scope` and add `--project` to deploy to the selected team
- Release notes (vercel@69.0.0): `vercel deploy` reports the stages of a deployment: a detected agent gets one line on stderr when each stage starts, and JSON results have a `stages` list with the duration of each ended stage in milliseconds. `--no-wait` now gives `vercel deploy wait` as the next step.
- Release notes (vercel@69.2.0): the Rust `target/` directory next to any `Cargo.toml` and a `.yarn/cache` directory at any depth are ignored by default during `vercel deploy` and `vercel dev`. Re-include one with a negation in `.vercelignore`, such as `!/services/api/target`.
- Release notes (vercel@69.8.0): `vercel deploy --temporary` in a non-interactive run fails right away with a structured error when Vercel cannot create a temporary deployment, instead of starting a login. `network_error`, `service_unavailable`, and `rate_limited` can be retried later; `unknown_outcome` (reset, timeout, or another server error) may already have created a temporary project, so log in instead of retrying.
- Release notes (vercel@69.9.0): for a deployment blocked by its commit author on a Hobby team, `vercel deploy` and `vercel redeploy` no longer suggest `vercel teams invite`, because members can't be added there. They say that only commits by the team owner deploy and point to Account Settings > Authentication to connect the owner's Git login. `--json` adds `blocked.accountAuthenticationUrl` (`null` unless that applies).
- Release notes (vercel@69.9.0): when the build fails because an import that names a package can't be resolved (`Module not found: Can't resolve '<package>'`), `vercel deploy` names it and says to add it to `package.json` if it is an npm package, or to check the import path and alias configuration if it is a path alias. Agents get this as `hint` in the `build_failed` payload.
- Source: https://vercel.com/docs/cli/deploy (fetched 2026-12-10; wait, scope, and temporary sections re-checked 2026-12-24)
- Source: https://vercel.com/docs/cli/release-notes (fetched 2026-12-24)

## Related

- [build.md](./build.md)
- [promote.md](./promote.md)
- [rollback.md](./rollback.md)
- [alias.md](./alias.md)
- [list.md](./list.md)
