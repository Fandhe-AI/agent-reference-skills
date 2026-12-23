# vercel build

Build a Vercel Project locally or in a CI environment. Output is placed in `.vercel/output` (Build Output API v3 format).

## Signature / Usage

```bash
vercel build
vercel build --prod
vercel build --target=staging
vercel build --environment=staging
vercel build --output ./custom-output
```

## Options / Props

| Name | Description |
|------|-------------|
| `--prod` | Build using Production environment variables (default: Preview) |
| `--yes` | Skip confirmation; auto-pull env vars and project settings if not found locally |
| `--target` | Target environment: `production`, `preview`, or a custom environment name |
| `--environment` | Environment to build against: production, preview, or a custom environment; `--prod` equals `--environment=production` |
| `--output` | Custom output directory (default: `.vercel/output`) |
| `--standalone` | Standalone build: all dependencies inlined into function output folders so artifacts are fully contained within `.vercel` |

## Notes

- Run `vercel pull` first to ensure local env vars and project settings are up to date
- Use with `vercel deploy --prebuilt` to deploy without sharing source code with Vercel
- System environment variables are not available at build time with `--prebuilt`; avoid using it if your framework relies on them
- Schedules: `vercel build` combines Schedules defined in `vercel.json` with schedules framework builders emit in Build Output `config.json`. Names must be unique across both sources; a duplicate fails the build with `SCHEDULE_NAME_CONFLICT`
- A schedule targeting a function in a service sets `service` to the service name and `function` to its build-output function identifier without `.func` (e.g. `service: "worker"`, `function: "index"` targets `.vercel/output/services/worker/functions/index.func`). `service` applies only to function targets, not `path` or `topic`. Service-hosted function schedules run after deployment; `vercel dev` rejects them with `DEV_SCHEDULE_SERVICE_FUNCTION_UNSUPPORTED`

- `--target` is documented in the previous page revision; the current official page documents `--environment` (not confirmed whether `--target` remains an alias)
- Release notes (vercel@68.9.0): `vercel.json` `functions` (including service functions) accept `triggers` as the stable name of `experimentalTriggers`, with the same fields. In that version `vercel build`, `vercel dev`, and `vercel deploy` send and read it as `experimentalTriggers` (superseded for `vercel build` output by vercel@69.0.0 below). A function that sets both is rejected. `@vercel/build-utils` exports `normalizeFunctionTriggers`
- Release notes (vercel@68.7.0): `publishContainerImages` in `vercel.json` (top-level, `services.<name>`, and `builds[].config`) also pushes the container images of Next.js `route.go` handlers to Vercel Container Registry when OCI layout output is enabled. Command schedules in `vercel.json` support a prebuilt Vercel Container Registry image, deriving an image with `schedules-command-dispatcher` on top of it
- Release notes (vercel@68.3.0): `publishContainerImages` option in `vercel.json` (top-level, `services.<name>`, `schedules.<name>`, and `builds[].config`) pushes Dockerfile images to Vercel Container Registry when OCI layout output is enabled
- Release notes (vercel@68.1.0): when `VERCEL_EMBED_GLOBAL_CONFIGS_IN_ZIP=1`, `vercel build` writes Global Config snapshots and flags datafiles to `.vercel/output/snapshots/{global-config,vercel-flags}` so the files can be embedded into the deployment's functions (see `vercel global-config prepare` and `vercel flags prepare --output <PATH>`)
- Release notes (vercel@68.0.0): `vc build` builds the `proxy` of each service (services take a `proxy` field with the same shape as the top-level `proxy`). A `ContainerImage` output can carry its image as an OCI image layout, `image: { type: 'oci-layout', path }` (directory inside the function) with `files` holding the layout's files; `vercel build` moves those files into the function's directory and writes `image` to the function's `.vc-config.json`. No builder returns a layout yet. `vercel dev` and a service build that runs in a forked worker restore a builder-returned `ContainerImage`, and a queue-backed service keeps its queue subscriptions
- Release notes (vercel@67.0.0): services and daemons accept `image` in `vercel.json` to run a prebuilt Vercel Container Registry image instead of building one (an image without a tag or digest runs `:latest`; such a service or daemon needs no root or entrypoint and cannot set build settings or functions; `vercel dev` pulls the image, falling back to a local copy with a warning, or failing and asking you to run `vercel vcr login docker` when the pull isn't authorized). Static builder services exclude platform files. Runtime mismatch is reported for root-level middleware
- Release notes (vercel@69.1.0): a relative `vercel build --output` path is now resolved from the folder you ran the command in, not the repository root; pass an absolute path if a script reads the output from the repository root.
- Release notes (vercel@69.2.0): `vc build` runs `turbo setup` when a repository opts into Turborepo managed tool provisioning (`turbo.lock` or `futureFlags.experimentalSetup`).
- Release notes (vercel@69.5.0): `turbo setup` runs in the workspace that owns the project.
- Release notes (vercel@69.0.0): `vc build` writes function triggers to `.vc-config.json` as `triggers` instead of the deprecated `experimentalTriggers`.
- Release notes (vercel@69.5.0): when `VERCEL_EMBED_GLOBAL_CONFIGS_IN_ZIP=1`, `vercel build` prepares the Global Config and Flags snapshots before the build runs and sets `VERCEL_SNAPSHOTS_DIR` to the directory that contains them, so SDKs can read them during the build.
- Release notes (vercel@69.7.0): the client-side upper bound for a function's `maxDuration` was removed; the server validates the limit at deploy time (plan limits are unchanged).
- Release notes (vercel@69.8.0): with `VERCEL_EXPERIMENTAL_SERVICES_MIGRATION=1`, `experimentalServices` configs are built as `services`; configurations that can't be translated fail with the reason. `VERCEL_DISABLE_EXPERIMENTAL_SERVICES_MIGRATION=1` keeps the previous behavior.
- Source: https://vercel.com/docs/cli/build (fetched 2026-12-10)
- Source: https://vercel.com/docs/cli/release-notes (fetched 2026-12-24)

## Related

- [deploy.md](./deploy.md)
- [pull.md](./pull.md)
