---
source: https://docs.grok.com/build/agents-window/cloud-agent/configuration-in-code
---

# Configuration in code

Commit a `.cursor/environment.json` to the repository to keep a Cloud Agent environment's base image and scripts in code, where the team can review changes. The file holds the same settings as the Cloud Agents dashboard (https://grok.com/dashboard/cloud-agents).

## Signature / Usage

Recommended for most Node repos on the default Ubuntu image, plus a terminal that keeps the app's dev server running for you and the agent (`install` for repo dependencies):

Adapted (not in the official docs): the official example's `baseInstall` and `start` commands are omitted because they use `sudo`.

```json
{
  "install": "npm ci",
  "terminals": [{ "name": "Web app", "command": "npm run dev" }]
}
```

Point at a prebuilt registry image when the base OS and toolchains are already baked in:

Adapted (not in the official docs): the official example's `start` command is omitted because it uses `sudo`.

```json
{
  "image": "public.ecr.aws/docker/library/node:22-bookworm",
  "install": "npm ci"
}
```

## Options / Props

| Field or setting | Description |
| --- | --- |
| `baseInstall` | System tools for the base image. Accepted by Grok Build even though the published schema may not list it yet |
| `install` | Repository dependencies |
| `start` | Start script |
| `terminals` | Array of `{ "name", "command" }` entries kept running |
| `image` | Prebuilt registry image |
| `build` | Build the base image from a Dockerfile (see [docker-image.md](./docker-image.md)) |
| **environment.json location** | Saved-environment setting. New environments start at **None (skip environment.json)**; point it at the repository's file to use it |

Full field list: https://www.cursor.com/schemas/environment.schema.json

### Environment resolution order

The first match wins:

1. A personal saved environment
2. A team saved environment
3. `.cursor/environment.json` in the repository (single-repo runs only)

## Notes

- A saved environment uses the configuration saved in it and reads the file only when its **environment.json location** points at it. Pick the repository's file when you create the environment.
- When an agent start creates the first saved environment for a single repository that has a valid committed `.cursor/environment.json`, the new environment points at that file, and later agents and Builds use it.
- When a single-repository environment points at the file, its dashboard settings are read-only: change the configuration by committing the file. `baseInstall`, `install`, and `start` can go in the file; team and organization base configuration still runs first. See the API's `repoFile` in [api-endpoints-environments.md](./api-endpoints-environments.md).
- Builds use the configuration from the environment's default branch. For feature branch changes, commit and push the configuration, then start an agent on the branch; Grok Build checks out that branch on top of the active Build, and the agent can rerun the install command when dependencies change.
- Runs on Self-Hosted Machines use only the environment's repositories and never read `.cursor/environment.json`.
- Source: https://docs.grok.com/build/agents-window/cloud-agent/configuration-in-code (retrieved 2026-12-24)

## Related

- [setup.md](./setup.md)
- [base-configuration.md](./base-configuration.md)
- [builds.md](./builds.md)
- [docker-image.md](./docker-image.md)
- [self-hosted.md](./self-hosted.md)
