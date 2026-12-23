---
source: https://docs.grok.com/build/agents-window/cloud-agent/builds
---

# Cloud Agent builds

Builds prepare your Cloud Agent environment in the background. Each agent starts from a pre-built machine with your repositories, tools, and dependencies ready. A Build is a bootable snapshot of a prepared environment.

## Signature / Usage

Ask a Cloud Agent to debug a failed Build via the Cloud MCP:

```text
Inspect the latest failed Build for this environment. Fix the environment
configuration, run a test Build, and verify it before proposing the final
install and start commands.
```

## Options / Props

Build triggers:

| Trigger | When it runs |
| :-- | :-- |
| Recurring | On a regular schedule for every environment |
| Configuration change | When you save the environment configuration or change its secrets |
| Manual | When you select **Trigger build** in the Builds tab |
| Agent-requested | When an agent runs a test Build, for example during environment setup |

Environment commands:

| Command | When it runs | Use it for |
| :-- | :-- | :-- |
| `install` | During each Build | Installing dependencies, generating code, compiling artifacts, and warming disk caches |
| `start` | At the start of each agent run | Starting Docker, databases, tunnels, and other services |
| `terminals` | At the start of each agent run | Starting app processes in `tmux` terminals shared with the agent |

## Notes

- Source: https://docs.grok.com/build/agents-window/cloud-agent/builds (retrieved 2026-12-24)
- Lifecycle: **Trigger** → **Prepare** (base image, organization then team `baseInstall`, clone every repository at its default branch with any clone settings, then the environment's `baseInstall` and `install`; an incremental Build starts from an earlier Build and skips `baseInstall`) → **Snapshot** (disk state with environment version and exact commit SHA per repository) → **Activate** → **Start agents** (new agents, automations, and code reviews start from the active Build). If a new Build fails, agents continue to use the last successful Build.
- Builds are for managed Cloud Agents. Runs on Self-Hosted Machines never boot a Build. Builds are turned off for teams that require Self-Hosted Machines; saving an environment snapshot is refused for those teams and from any run on a Self-Hosted Machine.
- A recurring check skips the Build when nothing changed since the last completed one (no new commits on the default branch of any repository, no configuration or secret changes). Manual, agent-requested, and configuration-change Builds always run.
- Make `install` complete and idempotent. Builds preserve disk state only (including the repository checkout and Docker's data directory `/var/lib/docker`); running processes, shell exports, and in-memory caches stop at snapshot.
- Git state: default branch runs start from the commit recorded in the active Build; when **Update stale builds** is on and a Build is older than your **Staleness threshold** (default 24 hours; `0` to always pull), agents pull the latest default-branch code at start. Feature branch runs start from the Build's prepared disk, then check out the requested branch. Multi-repo environments record one commit per repository.
- Secrets: Builds can access team and environment secrets. User secrets are added only when an agent starts and aren't available during Builds. Saving environment configuration or changing its secrets triggers a new Build.
- Builds tab actions: see every Build's type, status, and start time; inspect details and logs; **Trigger build**; activate a draft Build or deactivate a Build; cancel an in-progress Build; start an agent from a specific Build; configure **Update stale builds** and **Staleness threshold**; set **Install timeout** (whole number from 5 to 300 minutes, shared by environment `baseInstall` and `install`; default 90). Organization and team `baseInstall` run before the clone from `/` (Ubuntu) or `C:/` (Windows); environment `baseInstall` and `install` run from the workspace root. Use `baseInstall` for long-lived system dependencies and `install` for work that should rerun when git state changes. Incremental builds and the **Full build interval** are turned on per environment. **Trigger build** runs as the person who selects it; their source control account needs access (Write or higher on GitHub) to every repository in the environment.
- Provenance: ask the agent to call the Cloud MCP `environment-info` tool; its `build` field has the Build ID (`bld-...`) and whether the run reused the Build's checkout or fetched the latest code.
- Debug: open a failed Build to inspect events and logs; start an agent from the failed Build for an exact reproduction.
- Until an environment has a successful Build, agents start on Grok Build's default image without the environment's setup. Builds don't replace snapshots or Dockerfiles (they define the base machine). Builds are included with Cloud Agents at no extra cost.

## Related

- [setup.md](./setup.md)
- [cloud-mcp.md](./cloud-mcp.md)
- [settings.md](./settings.md)
- [builds-incremental.md](./builds-incremental.md)
- [base-configuration.md](./base-configuration.md)
