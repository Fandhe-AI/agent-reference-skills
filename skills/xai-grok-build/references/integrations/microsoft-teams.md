---
source: https://docs.grok.com/build/agents-window/integrations/microsoft-teams
---

# Microsoft Teams

Steer multiplayer Cloud Agents from Microsoft Teams by mentioning `@Build` with a prompt. The app is still named Cursor in Microsoft Teams.

## Signature / Usage

Natural syntax:

```bash
@Build with opus, fix the login bug in backend-api
```

Inline syntax:

```bash
@Build env="Platform Services" branch=dev model=opus Fix the login bug
```

## Options / Props

Commands:

| Command                        | Description                                                                                    |
| :----------------------------- | :--------------------------------------------------------------------------------------------- |
| `@Build [prompt]`             | Start a Cloud Agent. In channel threads with existing agents, adds follow-up instructions. Who can follow up is controlled by Team follow-ups, not ownership alone. |
| `@Build help`                 | Show setup and usage help                                                                      |
| `@Build unlink`               | Disconnect your Grok Build account from Microsoft Teams                                            |
| `@Build disconnect`           | Disconnect your Grok Build account from Microsoft Teams                                            |
| `@Build [options] [prompt]`   | Set the repository, environment, branch, or model for a run                                    |

Options:

| Option                | Description                                                                 | Natural language example    | Inline example             |
| :-------------------- | :-------------------------------------------------------------------------- | :-------------------------- | :------------------------- |
| `repo`                | Use a specific repository                                                   | `in acme/web-app`           | `repo=acme/web-app`        |
| `env` / `environment` | Use a named cloud agent environment                                         | `use the Platform environment` | `env="Platform Services"`  |
| `branch`              | Use a specific base branch                                                  | `work from the main branch` | `branch=main`              |
| `model`               | Use a specific model                                                        | `with opus`                 | `model=opus`               |

Permissions requested:

| Permission                   | Description                                                                 |
| :--------------------------- | :-------------------------------------------------------------------------- |
| `identity`                   | Identifies the Microsoft Teams user starting or managing an agent           |
| `messageTeamMembers`         | Sends direct messages for setup, account linking, and notifications         |
| `ChannelMessage.Read.Group`  | Reads channel messages and replies for thread context                       |
| `ChatMessage.Read.Chat`      | Reads personal and group chat messages for conversation context             |
| `ChannelSettings.Read.Group` | Reads channel metadata, including channel names and descriptions            |
| `TeamSettings.Read.Group`    | Reads team metadata, including team names and descriptions                  |

## Notes

- Install: Connect next to Microsoft Teams in Grok Build integrations (or the Microsoft Marketplace listing), install the Cursor app, then finish setup in Grok Build (repository provider, usage-based pricing, privacy settings).
- Link your account: message the bot; it sends a Link Account card in a 1:1 chat. Send `account` to check a Team Bot link; `@Build unlink` unlinks from Cloud Agents.
- Option precedence: explicit values override defaults; inline options override values inferred from the message; Grok Dashboard settings apply when none is given; `env` takes precedence over `repo`.
- Agents run under a team-owned service account by default; each message uses the sender's MCP connections, PR and commit credit, approvals, and billing. Fallbacks to the starter's account mirror the Slack page.
- Cards offer Add follow-up, Switch repository, Delete, Open in Web, Open in Desktop, Update settings, and Give feedback. Privacy Mode is supported; Privacy Mode (Legacy) is not.
- Supports personal chats, team channels, and group chats.
- Thread context: Cloud Agents read the relevant thread or chat context when invoked and act on the team's discussion. In channel threads reply with another `@Build` mention to add follow-ups; in personal and group chats continue from Grok Build with Open in Web or Open in Desktop.
- Routing order: explicit options (`repo`, `env`, `branch`, `model`), message content, recent agent activity, default repository. Repository selection uses message content, recent activity, then the default repository; the base branch defaults to the repository default branch.
- Status: a launch card shows the selected repository, model, and branch; a completion notification links the PR when one was opened. Display agent summary (summaries and diff images that may contain file paths or code) can be turned on or off.
- Cursor names appear verbatim; the relationship to Grok Build is not stated.
- Source: https://docs.grok.com/build/agents-window/integrations/microsoft-teams (retrieved 2026-12-07)

## Related

- [Slack](./slack.md)
- [Jira](./jira.md)
