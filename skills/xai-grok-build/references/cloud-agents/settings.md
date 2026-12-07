---
source: https://docs.grok.com/build/agents-window/cloud-agent/settings
---

# Cloud Agents settings

Workspace admins can configure Cloud Agents from the Cloud Agents dashboard (https://grok.com/dashboard/cloud-agents): environments, default settings, network access, security settings, team features, and team follow-ups.

## Signature / Usage

Long-running work in the composer:

```text
/goal
```

## Options / Props

Team follow-ups (**Team Followups** in the Cloud Agents security settings):

| Setting | Behavior |
|---|---|
| **Disabled** | Only the person who started an agent can send it follow-ups. |
| **On Service Account Agents** | Team members can send follow-ups to agents running under a service account, including multiplayer surface agents (such as Slack, Microsoft Teams, or Jira) and automation or API service accounts. Personal agents stay private to the person who started them. |
| **On All Team Member Agents** | Any team member can send follow-ups to any agent on the team, whether owned by a service account or a teammate. |

## Notes

- Source: https://docs.grok.com/build/agents-window/cloud-agent/settings (retrieved 2026-12-07)
- `/goal` for long-running work; in the Grok Build app `/goal` needs a recent version.
- Changes to team feature settings save instantly and affect new agents immediately.

### Environment management

The **Environments** view lists saved environments (scoped to one repo or a group of repos). An environment shows: repositories it applies to; whether it uses a snapshot or `.cursor/environment.json`; the install script that runs during Builds; runtime secrets and build secrets; network access settings; version history, Builds, and setup runs. **Update with Agent** inspects the current environment and proposes a new setup; **New Setup Run** starts setup fresh; **Restore** from version history makes a prior version active. Manage environments from a script with the environment endpoints in the Cloud Agents API. The **Builds** tab shows prepared environment versions (see [builds.md](./builds.md)).

### Default settings

- **Default model**: the model used when a run does not specify one.
- **Default repository**: when empty, agents ask the user to choose a repo.
- **Base branch**: the branch agents fork from when creating pull requests; blank uses the repository's default branch.

### Network access settings

User and team settings support three modes: **Allow all network access** (no domain restrictions), **Default + allowlist** (default domains plus domains you add), **Allowlist only**. Environment-level settings can inherit user or team policy, add an environment allowlist, or define their own mode. See [security-network.md](./security-network.md).

### Security settings (admin only)

- **Display agent summary**: whether Grok Build shows the agent's file-diff images and code snippets.
- **Display agent summary in external channels**: extends the toggle to Slack or any connected external channel.
- **Team follow-ups**: see above.
- **Automatically allow agents to use self-hosted machines**: lets agents in a Project start work on any self-hosted machine or pool the Project owner can reach, without asking. Off by default for every team; when off, the agent asks for approval in the Project's chat.

### Team feature settings

- **Computer use**: controls whether agents can use computer interaction capabilities (available to enterprise teams only).

### Team follow-ups details

A teammate must be able to view the agent before they can follow up: same Grok Build team, and their own access to the agent's repository. If no admin has picked an option, Enterprise teams default to **On Service Account Agents** and all other teams default to **On All Team Member Agents**. The person who started an agent can always follow up on it.

Two kinds of cloud agents run under a service account:

- **Multiplayer surface agents**: run on a team-owned service account machine, so no person's personal secrets, personal agent store, or personal tokens enter the machine. Any teammate's message or follow-up uses the sender's own MCP connections, opens pull requests and credits commits under their name, routes approval prompts to them, and bills usage to them.
- **Automation and API service accounts**: when the agent runs on its own, it uses the team credentials, MCP connections, and usage pool configured for that service account. When a teammate sends a follow-up, pull requests, commit credit, and usage follow the person who sent the message.

Warning: the personal-secret exposure risk applies with **On All Team Member Agents**. A personal agent runs on a machine that holds its creator's personal secrets, personal agent store, and creator tokens; another user can instruct the agent to read those variables, print secrets to logs, send credentials to an external endpoint, or act with the creator's tokens. With **On Service Account Agents**, no person's personal secrets or tokens are on the machine. Treat **On All Team Member Agents** with the same care as shared SSH keys or privileged credentials.

## Related

- [overview.md](./overview.md)
- [builds.md](./builds.md)
- [security-network.md](./security-network.md)
- [repo-access.md](./repo-access.md)
