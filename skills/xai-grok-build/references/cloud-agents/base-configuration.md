---
source: https://docs.grok.com/build/agents-window/cloud-agent/base-configuration
---

# Team and organization base configuration

Base configuration is a shared **Base install script** that a team or organization sets once for all its environments.

## Signature / Usage

Snippet taken from https://docs.grok.com/build/agents-window/cloud-agent/configuration-in-code (an environment's `.cursor/environment.json`; the shared base configuration runs before the environment's own scripts):

Adapted (not in the official docs): the official example's `baseInstall` and `start` commands are omitted because they use `sudo`.

```json
{
  "install": "npm ci"
}
```

## Options / Props

| | Team base configuration | Organization base configuration |
| :-- | :-- | :-- |
| Who can change them | Team admins only | Organization admins only, from a signed-in browser session (agents can't) |
| Where you set them | **Environment defaults** (https://grok.com/dashboard/cloud-agents/environments/defaults) | **Organization environment defaults** (https://grok.com/dashboard/cloud-agents/environments/organization-defaults) |
| What they apply to | The team's environments and its members' personal environments, on the platform the base configuration is set for (Ubuntu unless you choose otherwise) | Every team in the organization, except a team linked to more than one organization |
| When they run | After organization base configuration, before the clone | Before team base configuration, before the clone |

## Notes

- Source: https://docs.grok.com/build/agents-window/cloud-agent/base-configuration (retrieved 2026-12-24)
- Base configuration is rolling out. If **Environment defaults** is not shown under **Cloud Agents**, the team doesn't have it yet; request access from your Grok Build account representative or support@x.ai.
- Order for an environment: the organization's `baseInstall` runs first, then the team's, before your repositories are cloned; then the environment's own scripts run. It applies only to environments on the same platform as the base configuration (Ubuntu by default) and runs on the default image.
- Prerequisites: team admin (team layer) or organization admin (organization layer); a Privacy Mode setting that allows storage (base configuration isn't available with Privacy Mode (Legacy)).
- To change it: open the Grok Dashboard, go to **Cloud Agents**, open **Environment defaults** (team) or **Organization environment defaults** (organization), set **Platform** if not Ubuntu, edit **Base install script**, and save. It runs before the clone, so it can't rely on repository files.
- Propagation: a team change rebuilds the team's most-used environments right away and the others on their next Build; an organization change reaches every environment on its next Build.
- Use it only for tools every environment needs; repository- or environment-specific installs belong in that environment's own **Base install script** or **Install script**.
- A failing shared script stops the next Build of every environment that inherits it (the environment's own scripts don't run); those environments keep starting from their last successful Build.
- An environment that uses a snapshot, Dockerfile, or custom image and inherits a shared `baseInstall` drops that base, builds on the default image, and shows a warning. Install the tools the old base provided in the environment's own **Base install script**.
- The snippet is an environment-level example from the configuration-in-code page, not a base-configuration setting; base configuration itself is edited in the dashboard.
- The source text still contains Cursor names and URLs (`.cursor/environment.json`). Distinct from Claude Code, OpenAI Codex, and OpenCode; this page describes Grok Build Cloud Agents only.

## Related

- [setup.md](./setup.md)
- [builds.md](./builds.md)
- [builds-incremental.md](./builds-incremental.md)
- [settings.md](./settings.md)
