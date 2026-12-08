---
source: https://docs.grok.com/build/agents-window/agent-sdk/reference/cli
---

# Agent SDK CLI: MCP and channel helpers

`agent-sdk` commands for MCP connections (`mcp serve`, `mcp install`, `mcp oauth`) and channel helpers (`slack`, `channels teams`, `github`, `gitlab`, `bitbucket`, `pagerduty`). Part of the CLI reference; see [CLI](./reference-cli.md) for the other commands.

## Signature / Usage

### Connect an MCP client

```text
agent-sdk mcp serve --url <baseUrl> [--bearer-token <token>]

agent-sdk mcp install --url <baseUrl> [--bearer-token <token>]
  [--name <server-name>] [--dry-run] [--json]
```

### Authorize MCP OAuth

```text
agent-sdk mcp oauth <connection> [--dir <path>]
  [--slug <slug>] [--team <id>]
```

### Configure Slack

```text
agent-sdk slack setup
agent-sdk slack create [--dir <path>] [--name <name>] [--env prod]
  [--slack-team <id>] [--team <id>] [--icon <url-or-file>]
  [--prefix <prefix> | --no-prefix] [--channel-posts] [--json]
agent-sdk slack destroy [--dir <path>] [--env prod] [--yes] [--dry-run]
  [--slack-team <id>] [--team <id>] [--json]
agent-sdk slack icon <url-or-file> [--dir <path>] [--env prod]
  [--slack-team <id>] [--team <id>] [--json]
agent-sdk slack init --manual [--dir <path>] [--name <name>]
  [--prefix <prefix> | --no-prefix] [--channel-posts]
  [--install | --no-install] [--slack-team <id>] [--env dev|prod]
agent-sdk slack manifest [--dir <path>] [--name <name>]
  [--env dev|prod|both] [--channel-posts] [--dry-run]
agent-sdk slack doctor [--dir <path>]
  [--prefix <prefix> | --no-prefix] [--channel <id>]... [--json]
```

### Configure Microsoft Teams

```text
agent-sdk channels teams setup
agent-sdk channels teams init --app-id <guid> --tenant-id <guid> [--dir <path>]
  [--prefix <prefix>] [--dry-run] [--json]
agent-sdk channels teams doctor [--dir <path>] [--slug <slug>] [--channel <id>]
  [--endpoint <url>] [--json]
agent-sdk channels teams package [--dir <path>] [--slug <slug>] [--channel <id>]
  [--name <name>] [--icon <png>] [--app-version <x.y.z>] [--endpoint <url>]
  [--out <file>] [--dry-run] [--json]
agent-sdk channels teams forward [--dir <path>] [--slug <slug>] [--channel <id>]
  [--host <host>] [--port <n>] [--tunnel cloudflared|devtunnel]
  [--tunnel-id <id>] [--json]
```

### Test GitHub webhooks

```text
agent-sdk github forward [--dir <path>] [--slug <slug>] [--channel <id>]
  [--repo owner/repo | --org <org>] [--events a,b,c]
  [--url <url>] [--host <host>] [--port <n>]
  [--secret <secret>] [--install]
agent-sdk github replay <pr-url-or-owner/repo#N>
  [--events a,b,c | '*'] [--action <action>] [--conclusion <result>]
  [--comment <body>] [--context <name>] [--dir <path>]
  [--slug <slug>] [--channel <id>] [--url <url>]
  [--secret <secret>] [--dry-run] [--fixtures-dir <dir>] [--json]
agent-sdk github events [--dir <path>] [--host <host>] [--port <n>] [--json]
agent-sdk github doctor [--install] [--json]
```

### Test GitLab, Bitbucket, and PagerDuty webhooks

```text
agent-sdk gitlab replay <mr-url-or-group/project!N> [replay flags]
agent-sdk bitbucket replay <pr-url-or-workspace/repo#N> [replay flags]
agent-sdk pagerduty replay [incident-id] [replay flags]
agent-sdk <gitlab|bitbucket|pagerduty> events [--dir <path>] [--json]
agent-sdk <gitlab|bitbucket> forward [--dir <path>]
```

## Options / Props

### Teams subcommands

| Subcommand | Contract |
| - | - |
| `setup` | Print the Azure Bot setup steps without changing files. |
| `init` | Read the bot's client secret from a hidden prompt or stdin, never from an argument. Write `bot/channels/teams.ts` when it's missing, and write the app id, secret, and tenant id to `.env.local`. A second `init` keeps the channel file and replaces the secret. |
| `doctor` | Run the checks below and exit `1` when one fails. A check it can't run is skipped and says why. |
| `package` | Write the Teams app package: `manifest.json`, a 192 by 192 color icon, and a 32 by 32 outline icon. By default it writes `<slug>-teams-app.zip` in the agent folder and adds `*-teams-app.zip` to `.gitignore`. `--out <file>` writes it to that path instead. Upload it in Teams under **Apps** > **Manage your apps** > **Upload an app**. |
| `forward` | Open a tunnel to a running `agent-sdk serve` and print the messaging endpoint of each Teams channel. It runs until you stop it. |

### Teams `--tunnel`

`--tunnel` picks the tunnel for `dev` and `channels teams forward`:

| `--tunnel` | Needs | Endpoint |
| - | - | - |
| `cloudflared` (default) | `cloudflared` on `PATH`. No account. | A new `trycloudflare.com` URL on every start. Set it on the bot again after each restart. |
| `devtunnel` | The `devtunnel` CLI on `PATH`, logged in with `devtunnel user login`. | The same `devtunnels.ms` URL on every start. Set it on the bot once. |

### Teams `doctor` checks

`doctor` runs these checks in order:

| Check | Passes when |
| - | - |
| `env` | The app id, password, and tenant id variables are set. |
| `token` | Microsoft Entra issues a Bot Framework token for the app within 10 seconds. |
| `bot-tenant` | The Azure Bot is **Single Tenant** and its tenant is the one in the channel's tenant id variable. |
| `bot-endpoint` | The Azure Bot's messaging endpoint is `--endpoint`. Without `--endpoint`, it reports the bot's endpoint. |
| `teams-channel` | The Azure Bot's Microsoft Teams channel is added and on. |
| `endpoint` | The endpoint's path names this channel, and an unsigned `POST` to it gets `401`. |

The `endpoint` answers mean:

| Answer | Meaning |
| - | - |
| `401` with `invalid_token` | The Teams channel serves this URL and its credentials resolve. Teams signs its requests, so the channel refuses the unsigned probe. |
| `401` with `Unauthorized` | Grok Build-managed hosting serves this URL and refuses the unsigned probe before the agent. |
| `503` with `teams_not_configured` | The server has no app id or password for this channel. Check `envPrefix` and the secrets. |
| `404` | No Teams channel at this path. Check the slug, the channel name, and the route path. |
| A redirect | A dev tunnel that needs sign-in. Run `devtunnel access create <id> --anonymous`. |

### GitLab, Bitbucket, and PagerDuty replay

| Command | Replay events | Default event | Read credential | `--secret` default |
| - | - | - | - | - |
| `gitlab replay` | `merge_request`, `note`, `pipeline`, `push` | `merge_request` | `GITLAB_TOKEN` | `GITLAB_WEBHOOK_SECRET` |
| `bitbucket replay` | `pullrequest:created`, `pullrequest:updated`, `pullrequest:comment_created`, `repo:push`, in Cloud or Data Center format | `pullrequest:created` | `BITBUCKET_TOKEN` | `BITBUCKET_WEBHOOK_SECRET` |
| `pagerduty replay` | `incident.triggered`, `.acknowledged`, `.annotated`, `.escalated`, `.resolved`, `.reopened` | `incident.triggered` | None | `PAGERDUTY_WEBHOOK_SECRET` |

## Notes

- `mcp serve` proxies newline-delimited JSON-RPC from stdin to the agent's MCP endpoint and reserves stdout for MCP messages. `mcp install` adds the agent to `~/.cursor/mcp.json`. An entry made with `--bearer-token` contains that token, so treat every printed or written copy as a credential. This is the Agent SDK's own MCP endpoint; it is not Claude Code, Codex, or OpenCode MCP configuration.
- `mcp oauth`: `<connection>` is the basename under `bot/mcp-connections/` or `bot/host-connections/`. A `url` connection with `oauth: true` opens a browser PKCE flow and saves tokens bound to that URL, so authorize again after you change it. A `cursorAccount` connection exits nonzero and points to the cursor.com dashboard. See Host MCP OAuth ([guide-mcp-oauth.md](./guide-mcp-oauth.md)).
- `slack create` opens the Deployed Agents (https://grok.com/dashboard/cloud-agents/deployed-agents) wizard, writes the token pair to `.env.local`, and runs `doctor`, which checks both tokens and Socket Mode. It makes the development app unless you pass `--env prod`. The token prefix defaults to the project directory name in upper snake case. `--channel-posts` adds the message events that `engagement.channelPosts` needs. See the Slack guide ([guide-slack.md](./guide-slack.md)) for manual setup.
- `agent-sdk dev` opens the same tunnel by itself. The endpoint is the tunnel origin plus `/<slug>/v1/channels/<channel>`, such as `https://<random>.trycloudflare.com/helm/v1/channels/teams`. Set it as the Azure Bot's messaging endpoint. The tunnel forwards only `POST` requests to the Teams messaging paths, so the rest of the agent's API stays local. Every other request on the tunnel host gets a `404`.
- With `devtunnel`, the first start creates a dev tunnel that allows anonymous access, adds port `3978`, and saves the tunnel id as `TEAMS_DEVTUNNEL_ID` in `.env.local`. Later starts reuse that tunnel. `--tunnel-id <id>` picks the id. Microsoft deletes a dev tunnel after 30 days without use, and the next start creates it again under the same id. Port `3978` belongs to the tunnel, so `--port 3978` with `--tunnel devtunnel` stops with a usage error. Run the agent on another port. `devtunnel host` publishes every port on the tunnel, so the tunnel stops when it reports a port other than `3978`. Remove that port with `devtunnel port delete <id> -p <port>`, or pass another `--tunnel-id`.
- The package manifest uses Teams manifest version 1.25. It names the bot by its app id and lists the scopes the channel answers in: mentions add `team` and `groupChat`, and personal chats add `personal`. With `engagement.channelPosts`, it also asks for `ChannelMessage.Read.Group` consent. `--endpoint` adds the messaging endpoint's host to `validDomains`. `--app-version` sets the app version. It defaults to `1.<YYYYMMDD>.<second of the day>` in UTC, so each new zip is higher than the last, and Teams and the Teams admin center accept it as an update. Teams refuses an update whose version is not higher than the installed one. After you set `--app-version 2.0.0`, a later default `1.x` version is lower, so keep passing a higher `--app-version`. The default's middle part has 8 digits, which is fine for a bot-only app. An app that adds an Office Add-in limits each part to 5 digits.
- The three Azure checks need the Azure CLI, logged in with `az login`, on any operating system. Without it they are skipped. When no Azure Bot in the current subscription has the app id, they fail. Each `az` call has a time limit. The endpoint's path must end in `/v1/channels/<channel>` plus the channel's `path` after nothing, the agent's slug, or the legacy `/engine` alias, or `/channels/<channel>` plus the channel's `path` after `/v1/agent-sdk/<applicationId>` (optionally followed by `/<slug>`) on Grok Build-managed hosting. CLI `0.7.1` and older fail this check on `/v1/agent-sdk/...` URLs (`deploy` and running bots are unaffected; `0.7.2` adds support). A URL for another channel or agent fails without a probe.
- `--endpoint` must be the public `https` URL that `dev` or `channels teams forward` prints. `agent-sdk dev` admits unsigned requests from loopback, so a loopback probe proves nothing. Without `--endpoint`, `doctor` probes the Azure Bot's messaging endpoint.
- The channel's `envPrefix` owns the variable names. A new channel file reads `TEAMS_APP_ID`, `TEAMS_APP_PASSWORD`, and `TEAMS_TENANT_ID`. `init --prefix HELM` writes `envPrefix: "HELM"` into the new file and the names `HELM_TEAMS_APP_ID`, `HELM_TEAMS_APP_PASSWORD`, and `HELM_TEAMS_TENANT_ID`. The prefix must start with a letter, and each name must be a valid deployment secret name. When the agent already has a Teams channel, under any file name, `init` keeps it and writes the names it reads; a `--prefix` that disagrees with it stops with an error. `doctor` and `package` read the names from the loaded channel. Multi-agent servers need one Azure Bot per agent.
- A channel that sets `credentials` in code has no env names for the CLI to read. `doctor` then skips the `env`, `token`, and Azure checks and says why, `package` and `init` stop with an error, and `doctor` still probes `--endpoint`.
- GitHub: `forward` sends live deliveries to discovered channels through `gh webhook forward`. It needs repository admin access, or organization owner access for `--org`, and it uses the GitHub CLI's own login, so unset `GITHUB_TOKEN` and `GH_TOKEN` first. `doctor` checks the GitHub CLI and its webhook extension. `replay` reads a pull request with read access, builds webhook payloads, and posts them to matching channels. Its events are `pull_request`, the default, `issue_comment`, `pull_request_review_comment`, `check_run`, `check_suite`, `workflow_run`, and `status`. `--dry-run` prints the payloads without posting, and `--fixtures-dir` also writes them as fixtures. See the GitHub guide ([guide-github.md](./guide-github.md)) for channel setup.
- GitLab, Bitbucket, and PagerDuty: replay takes the same flags as `github replay`, including `--fixtures-dir`. `events` lists the discovered channels, and `forward` prints the webhook and tunnel recipe for live deliveries. PagerDuty replay's incident ID defaults to `PREPLAY1`, and `--comment` is the note body for `annotated`. Without a secret, its deliveries are unsigned, and `agent-sdk dev` admits them from loopback. Channel setup guides: [guide-gitlab.md](./guide-gitlab.md), [guide-bitbucket.md](./guide-bitbucket.md), https://docs.grok.com/build/agents-window/agent-sdk/guides/pagerduty.
- Source: https://docs.grok.com/build/agents-window/agent-sdk/reference/cli (retrieved 2026-12-07)

## Related

- [CLI](./reference-cli.md)
- [CLI: managed hosting](./reference-cli-hosting.md)
- [Channels](./reference-channels.md)
- [Connections](./reference-connections.md)
