---
source: https://docs.grok.com/build/agents-window/integrations/slack
---

# Slack

Steer multiplayer Cloud Agents from Slack by mentioning `@Build` with a prompt. The app appears in Slack as **Build (fka Cursor)**. You don't need to reinstall or reauthorize the app.

## Signature / Usage

Natural syntax:

```bash
@Build with opus, fix the login bug in backend-api
```

Inline syntax:

```bash
@Build env=Platform branch=dev model=opus autopr=false Fix the login bug
```

Quote environment names with spaces:

```bash
@Build env="Platform Services" Update the shared API
```

Force a new agent in a thread:

```bash
@Build start a new agent to refactor billing
```

Team default pool management:

```bash
@Build pool set my-pool
@Build pool
@Build pool unset
```

Channel default pool management (run in the channel):

```bash
@Build pool set my-pool channel
@Build pool
@Build pool unset channel
```

Options inside triple-backtick code blocks are ignored; here `pool=None` does not pick a pool:

````bash
@Build why does this crash? ```engine = create_engine(db_url, pool=None)```
````

## Options / Props

Commands:

| Command                      | Description                                                                        |
| :--------------------------- | :--------------------------------------------------------------------------------- |
| `@Build [prompt]`           | Start a Cloud Agent. In threads with existing agents, adds follow-up instructions. Who can follow up is controlled by Team follow-ups, not ownership alone. |
| `@Build settings`           | Configure defaults and channel's default repository. Also shows the team default pool and the channel default pool |
| `@Build [options] [prompt]` | Set the target, model, branch, PR behavior, worker, or output channel for a run   |
| `@Build agent [prompt]`     | Force create a new agent in a thread (e.g. `@Build start a new agent to fix billing`) |
| `@Build list my agents`     | Show your running agents                                                           |
| `@Build pool`               | Show the team default pool and this channel's default pool for Slack launches |
| `@Build pool set <name>`    | Set the team default pool (team admins)                                            |
| `@Build pool unset`         | Clear the team default pool (team admins)                                          |
| `@Build pool set <name> channel` | Set this channel's default pool (any team member)                             |
| `@Build pool unset channel` | Clear this channel's default pool (any team member)                                |

Options:

| Option                | Description                                                                                       | Natural language example       | Inline example                  |
| :-------------------- | :------------------------------------------------------------------------------------------------ | :----------------------------- | :------------------------------ |
| `repo`                | Use a specific repository                                                                          | `in acme/backend`              | `repo=acme/backend`             |
| `env` / `environment` | Use a named cloud agent environment                                                                | `use the Platform environment` | `env=Platform`                  |
| `branch`              | Use a specific base branch                                                                         | `work from the dev branch`     | `branch=dev`                    |
| `model`               | Use a specific model                                                                               | `with opus`                    | `model=opus`                    |
| `autopr`              | Enable or disable automatic PR creation                                                           | Inline option required         | `autopr=false`                  |
| `worker` / `machine`  | Run on a named My Machine                                                                          | Inline option required         | `worker=my-devbox`              |
| `pool`                | Run on a named pool. Optional when the channel has a channel default pool or your team has a team default pool | Inline option required         | `pool=my-pool`                  |
| `self_hosted` / `sh`  | Run on one of your pools. Uses the channel default pool or team default pool when one is set, and `self_hosted=false` skips both. Takes `true`/`t`/`1` or `false`/`f`/`0` | Inline option required         | `self_hosted=true` or `sh=1`    |
| `channel`             | Post agent updates in another channel you and Grok Build can access                                   | Inline option required         | `channel=#eng-bots`             |

Example routing rules:

| Keyword    | Target                  |
| :--------- | :---------------------- |
| `frontend` | `acme/web-app`          |
| `mobile`   | `acme/mobile-app`       |
| `api`      | `acme/backend-services` |
| `platform` | `Platform` environment  |

Slack permissions requested:

| Permission          | Description                                                                        |
| :------------------ | :--------------------------------------------------------------------------------- |
| `app_mentions:read` | Detects @mentions to start Cloud Agents and respond to requests                    |
| `channels:history`  | Reads previous messages in threads for context when adding follow-up instructions     |
| `channels:join`     | Automatically joins public channels when invited or requested                         |
| `channels:read`     | Accesses channel metadata (IDs and names) to post replies and updates                 |
| `chat:write`        | Sends status updates, completion notifications, and PR links when agents finish       |
| `files:read`        | Downloads shared files (logs, screenshots, code samples) for additional context       |
| `files:write`       | Uploads visual summaries of agent changes for quick review                            |
| `groups:history`    | Reads previous messages in private channels for context in multi-turn conversations   |
| `groups:read`       | Accesses private channel metadata to post responses and maintain conversation flow    |
| `im:history`        | Accesses direct message history for context in continued conversations                |
| `im:read`           | Reads DM metadata to identify participants and maintain proper threading              |
| `im:write`          | Initiates direct messages for private notifications or individual communication       |
| `mpim:history`      | Accesses group DM history for multi-participant conversations                         |
| `mpim:read`         | Reads group DM metadata to address participants and ensure proper delivery            |
| `reactions:read`    | Observes emoji reactions for user feedback and status signals                         |
| `reactions:write`   | Adds emoji reactions to mark status: an hourglass for running, a check mark for completed, and a cross for failed |
| `team:read`         | Identifies workspace details to separate installations and apply settings             |
| `users:read`        | Matches Slack users with Grok Build accounts for permissions and secure access            |

## Notes

- Install: Connect next to Slack in Grok Build integrations (or the install page), install the Build app for Slack, then finish setup (repository provider and default repository, usage-based pricing, privacy settings).
- Option precedence: explicit values override defaults; later values override earlier duplicates; inline options beat settings-modal defaults; `env` beats `repo`; `pool`, `worker`, `machine`, and `self_hosted=false` (or `sh=0`) beat the channel and team default pools. Options can appear anywhere in the message.
- Agents run under a team-owned service account by default; every message uses the sender's MCP connections, PR and commit credit, approvals, and billing. Fallbacks to the starter's account: personal self-hosted machine, personal environment, restricted Cloud Agent access, or a repository whose GitHub App isn't linked to the team. Use `@Build agent [prompt]` to start your own agent when Team follow-ups does not let you follow up.
- Direct messages: a new top-level DM message starts a new agent in its own thread; replies in that thread follow up (no `@Build` needed).
- Management via the context menu (three dots): Add follow-up, Switch repository, Delete, View request ID, Give feedback.
- Repository selection order: message content, recent agent activity, routing rules, channel default, default repository. Routing rules map keywords to repositories or environments.
- Channel settings (`@Build settings`) apply to public channels, are per team, and override personal defaults but can be overridden by naming a repository in the message.
- Reply mode (team admins, **Preferences** in the Slack section of Integrations): **Follow threads** (default) lets Grok Build follow its threads and respond when a reply is useful; **Mentions only** ignores plain replies in an agent thread (answers to the agent's questions, `@Build` mentions, and DMs still reach it). **Switch repository** starts a new agent from the target's default branch; the first agent's changes do not carry over.
- Team for Slack agents, link previews, and agent summaries (including external channels) are configured as described in the source. Pools require an Enterprise plan and Enable self-hosted machines to be on.
- Where a mention runs: options in the message win, then your default My Machines worker, then the channel default pool, then the team default pool. Repo-bound pools reject mentions with no resolved repository. A mention that targets a restricted pool (from the message or a default) by someone not on its list is rejected with an ephemeral reply, with no fallback to another pool.
- Thread context: Cloud Agents read the entire thread when invoked and implement based on the team's discussion. Status: before changing code Grok Build may post a short plan, shows status under the thread, offers Open in Grok Build when running, and notifies with an option to view the created PR on completion.
- Default pool and repositories: with any-repo pools and no resolved repository the agent starts without a repository; repo-bound pools with no resolved repository, or whose workers serve other repositories, reject the mention with an ephemeral reply; if the pool serves the resolved repository Slack launches with `repo=` and `pool=` set; `@Build pool set` accepts any name, and a mention with a repository waits until a worker joins.
- Unlink: Grok Dashboard > Cloud Agents > Unlink Slack, or Manage > Unlink in Integrations.
- Privacy Mode is supported; Privacy Mode (Legacy) is not supported.
- Cursor names appear verbatim; the relationship to Grok Build is not stated.
- Source: https://docs.grok.com/build/agents-window/integrations/slack (retrieved 2026-12-24; product naming re-checked against the source 2026-12-10)

## Related

- [Microsoft Teams](./microsoft-teams.md)
- [Jira](./jira.md)
- [Linear](./linear.md)
