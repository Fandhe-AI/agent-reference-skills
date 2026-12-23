---
source: https://developers.cloudflare.com/pages/configuration/monorepos/
---

# Monorepos

Deploy several Pages projects from one repository, each with its own build command and root directory.

## Signature / Usage

Snippet taken from https://developers.cloudflare.com/pages/configuration/build-watch-paths/ (limit rebuilds per project):

```txt
Include paths: project-a/*, packages/*
Exclude paths: (leave empty)
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| Projects per repository | limit | max 5 | To raise it, contact your Cloudflare account team or request a limit increase (see [Limits](../platform-howto/limits.md)) for **Pages** and select **Other**. |
| Build system | requirement | V2 or V3 | Monorepo support requires it. |
| Root directory | project setting | repository root | Where the build command runs. |

## Notes

- Cloudflare's Pages landing page says "For new static sites and full-stack applications, start with Cloudflare Workers" (Workers supports static assets, framework guides and Git-connected builds); see the cloudflare-workers skill (static-assets/migrate-from-pages).
- Create one Pages project per app the same way as any Git project; project names must be unique even for the same repository.
- By default a change to any file builds every connected project. Use build watch paths or branch controls to skip builds.
- GitHub shows separate comments and check runs per project when a pull request exists; GitLab shows separate commit statuses. A skipped build shows no check run.
- Pages ships no monorepo dependency tooling; npm, pnpm and Yarn workspaces, Turborepo, Nx or Lerna can be added.
- For monorepos on Cloudflare Workers, see Workers Builds monorepos (https://developers.cloudflare.com/workers/ci-cd/builds/advanced-setups/#monorepos).
- Source: https://developers.cloudflare.com/pages/configuration/monorepos/ (fetched 2026-12-23, cloudflare-docs 41582ade5)

## Related

- [Build watch paths](./build-watch-paths.md)
- [Branch deployment controls](./branch-build-controls.md)
- [Build image](./build-image.md)
