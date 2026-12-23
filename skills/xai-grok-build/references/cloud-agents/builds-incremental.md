---
source: https://docs.grok.com/build/agents-window/cloud-agent/builds/incremental
---

# Incremental builds

An incremental Build starts from the snapshot of an earlier successful Build (the source Build) instead of from scratch. It pulls new commits and reruns only `install`, so it finishes faster.

## Signature / Usage

Snippet taken from https://docs.grok.com/build/agents-window/cloud-agent/configuration-in-code (the fields that matter here are `baseInstall` and `install`; changing `baseInstall` forces a full Build):

Adapted (not in the official docs): the official example's `baseInstall` and `start` commands are omitted because they use `sudo`.

```json
{
  "install": "npm ci"
}
```

## Options / Props

| Change since the source Build | Mode |
| :-- | :-- |
| New commits on the branches the Build checks out, including branch overrides on a draft | Incremental |
| Changes only to `install`, `start`, `terminals`, `ports`, `chromeExecutablePath`, `disableAllMcpServers`, or `mcpServerAllowlist` | Incremental |
| A change to `baseInstall` | Full |
| Any other `environment.json` change, or a change to secrets, network settings, or the set of repositories | Full |
| A new base image: a different snapshot, an edited Dockerfile, or an update to Grok Build's default image | Full |
| The last full Build is older than the full build interval | Full |
| The environment has no successful Build yet, or the source Build's snapshot is gone | Full |
| Restoring from the source Build fails | Full |
| The snapshot encryption key changed since the source Build | Full |
| The environment inherits `baseInstall` from team or organization base configuration (a full Build runs every time, with the reason "Couldn't compare this build with the source build.") | Full |
| The environment uses a custom registry `image` as its base | Full |

## Notes

- Source: https://docs.grok.com/build/agents-window/cloud-agent/builds/incremental (retrieved 2026-12-24)
- By default the source Build is the environment's active Build (newest successful non-draft Build). A failed Build never becomes the source.
- Use incremental builds when `install` can safely run again on top of earlier packages (`npm install`, `pnpm install`, `pip install`). Until the next full Build, removed packages stay installed, untracked repository files carry over, and changes to files `baseInstall` reads don't take effect. If a clean install is needed every time, leave it off.
- Turn on: Grok Dashboard, Cloud Agents, **Environments**, select an environment, **Build settings**, **Incremental builds** (off by default; saves right away; per environment, same permissions as other build settings).
- **Full build interval**: a whole number of hours from 1 to 168; appears once incremental builds are on; **Reset to default** restores Grok Build's default. Raise it if full Builds are slow; lower it if `install` isn't idempotent, dependencies change often, or a Dockerfile `COPY`s changing repository files.
- Manual incremental build: **Trigger build**, turn on **Incremental build** (shown only when incremental builds are on and a successful Build still has a snapshot), pick **Restore from** (defaults to **Active build**).
- Manual full build: **Trigger build**, leave **Incremental build** off, turn off **Draft build** (on by default) so it becomes active as soon as it succeeds. To keep the full Build from becoming active, or if **Draft build** won't turn off, ask an agent to trigger a Build through the Grok Build Cloud MCP with mode `FULL` and activate it after it succeeds.
- Each Build's overview shows **Build mode**: **Incremental** links to the source Build; hover **Full** for the reason.
- The rules apply to Recurring, Configuration change, and draft Builds (including Agent-requested ones) and to manual Builds with **Incremental build** on. A Dockerfile edit forces a full Build; files the Dockerfile `COPY`s update only on a full Build.
- Windows environments (Builds rolling out): a Windows Build restores only from a source Build that saved a disk-only snapshot; otherwise it runs full with the reason "Incremental builds don't support this environment's base image."
- The snippet is a borrowed environment configuration example; incremental builds are enabled in the dashboard, not in `environment.json`.
- The source text still contains Cursor names (`.cursor/environment.json`). Distinct from Claude Code, OpenAI Codex, and OpenCode.

## Related

- [builds.md](./builds.md)
- [setup.md](./setup.md)
- [base-configuration.md](./base-configuration.md)
- [cloud-mcp.md](./cloud-mcp.md)
