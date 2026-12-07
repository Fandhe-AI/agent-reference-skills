---
source: https://docs.grok.com/build/agents-window/origin/apps
---

# Origin apps

Add third-party apps to your codebase from the Origin App Marketplace, or build a private app that calls the Origin API.

## Signature / Usage

Install and manage apps on the **Apps** page in codebase settings (cursor.com/codebase/settings/apps). Apps can also be managed from the CLI.

Snippet taken from https://docs.grok.com/build/agents-window/origin/cli/reference/commands

```bash
origin app list
```

To see which apps are installed on a repository, open the **Apps** tab in its repository settings.

### Third-party apps

| Category | Apps |
| --- | --- |
| Deployments | Cloudflare, Netlify, Render, Spacelift, Vercel |
| CI | Buildkite, CircleCI, CloudBees, Depot, EngFlow, Namespace, RWX, Tuist |
| Code review | CodeRabbit, Greptile, Tenki |
| Security | Artemis Security, Semgrep, Socket Security, Upwind |
| Monitoring | Sentry |
| Project management | Linear |

To install one on your codebase, sign in to Grok Build and open the app's listing page in the marketplace (`https://cursor.com/codebase/apps`).

## Notes

- On repositories mirrored from GitHub, Origin apps are read-only: they can read and clone the repository and sync the mirror, but Origin rejects pull requests, checks, pushes, and other writes. Mirrored repositories keep their CI and integrations on GitHub.
- Apps authenticate with app JWTs and installation access tokens. The marketplace is open to submissions; to list your app for every Origin team, make it public and submit it for review.
- The marketplace lists third-party products (Vercel, Cloudflare, Sentry, etc.) as Origin integrations only; their own products are covered by their own skills where present.
- Source: https://docs.grok.com/build/agents-window/origin/apps (retrieved 2026-12-07)

## Related

- [Build an Origin app](./build-app.md)
- [Publish to the app marketplace](./publish-app.md)
- [Origin API overview](./api-overview.md)
