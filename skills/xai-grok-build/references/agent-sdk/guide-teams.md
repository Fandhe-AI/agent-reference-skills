---
source: https://docs.grok.com/build/agents-window/agent-sdk/guides/teams
---

# Microsoft Teams agents

A Teams agent wakes when someone @mentions it in a channel or group chat, messages it in a personal chat, or posts in a channel it watches. It answers in the same reply chain. `teamsChannel()` takes the same engagement options as `slackChannel()`.

## Signature / Usage

### Set up with the CLI

```bash
agent-sdk channels teams setup
printf %s "$CLIENT_SECRET" | agent-sdk channels teams init --dir ./helm \
  --app-id <microsoft-app-id> --tenant-id <app-tenant-id>
agent-sdk channels teams package --dir ./helm
agent-sdk dev ./helm
agent-sdk channels teams doctor --dir ./helm --endpoint <printed URL>
```

### Answer a mention or personal chat

```typescript
// bot/channels/teams.ts
import { teamsChannel } from "@grok/agent-sdk/channels/teams";

export default teamsChannel();
```

```typescript
export default teamsChannel({ envPrefix: "HELPDESK" });
// HELPDESK_TEAMS_APP_ID, HELPDESK_TEAMS_APP_PASSWORD, HELPDESK_TEAMS_TENANT_ID
```

### Install the bot in Teams

```json
{
  "id": "<TEAMS_APP_ID>",
  "bots": [
    {
      "botId": "<TEAMS_APP_ID>",
      "scopes": ["personal", "team", "groupChat"],
      "isNotificationOnly": false
    }
  ]
}
```

### Wake on a channel post

```json
{
  "webApplicationInfo": { "id": "<TEAMS_APP_ID>" },
  "authorization": {
    "permissions": {
      "resourceSpecific": [{ "name": "ChannelMessage.Read.Group", "type": "Application" }]
    }
  }
}
```

```typescript
export default teamsChannel({
  engagement: {
    channelPosts: {
      allow: ["19:4b7c2f9e1d6a4e8f9a3b5c7d1e2f3a4b@thread.tacv2"],
      posts: "all",
    },
  },
});
```

### Stream the reply

```typescript
export default teamsChannel({ reply: { mode: "stream" } });
```

### Approve tool calls in Teams

```typescript
export default teamsChannel({ toolApprovals: true });
```

### Refuse guests and other tenants

By default the channel refuses guests and people from other tenants. To let guests and external members in, set `blockExternals` to `false`:

```typescript
export default teamsChannel({ policy: { blockExternals: false } });
```

```typescript
export default teamsChannel({
  policy: {
    refusalMessage: "Ask your team owner to add you to this organization.",
  },
});
```

### Welcome message

```typescript
export default teamsChannel({
  welcome: "Hi. Mention me when you want help with a laptop.",
});
```

### Messaging endpoint

```text
https://<origin>/<slug>/v1/channels/<channel>
```

### Test locally

```bash
agent-sdk dev ./helm
```

To run your own tunnel instead, serve with plain `agent-sdk serve`, which opens no tunnel, and point `cloudflared` at its port:

```bash
agent-sdk serve --dir ./helm --mode single --port 3978
cloudflared tunnel --url http://localhost:3978
```

### Deploy

```typescript
// bot/agent.ts
import { defineAgent } from "@grok/agent-sdk";

export default defineAgent({
  hosting: {
    secretNames: ["TEAMS_APP_ID", "TEAMS_APP_PASSWORD", "TEAMS_TENANT_ID"],
  },
});
```

```bash
agent-sdk deploy --dir . --slug helpdesk
agent-sdk secret set helpdesk TEAMS_APP_ID
agent-sdk secret set helpdesk TEAMS_APP_PASSWORD
agent-sdk secret set helpdesk TEAMS_TENANT_ID
```

## Options / Props

Variables the channel reads:

| Variable | Value |
| - | - |
| `TEAMS_APP_ID` | The Azure Bot's Microsoft App ID |
| `TEAMS_APP_PASSWORD` | A client secret of that app registration |
| `TEAMS_TENANT_ID` | Required. The home tenant of your single-tenant Azure Bot |

How Teams differs from Slack:

| | Slack | Teams |
| - | - | - |
| App | Your Slack app's bot and app tokens | Your Azure Bot's app ID, client secret, and tenant |
| Local transport | Socket Mode, no public URL | `agent-sdk dev` opens a tunnel to the messaging endpoint |
| Watch channel posts | `message.channels` subscription | `ChannelMessage.Read.Group` consent at install |
| Threads | Every message can start a thread | Reply chains in channels; personal and group chats are one conversation each |
| Bot-to-bot wakes | `maxDepth` from message metadata, plus per-thread caps | Per-thread caps only |
| Progress | Status chip, streaming API, tool and reasoning cards | Typing indicator, or one edited message in stream mode |
| Approvals | Block Kit buttons | Adaptive Card buttons |
| Hosted sessions | One per thread | One per chat, or one per channel reply chain |
| Not available in Teams | | Reactions, file uploads and downloads, suggested prompts, `eval` commands, edit debounce |

## Notes

- The agent answers as an Azure Bot that you register and own. Teams sends each message to the bot's messaging endpoint, and the channel checks the Bot Framework token on every request before it starts a turn.
- The CLI commands: `setup` prints the Azure portal steps; `init` writes `bot/channels/teams.ts` and puts the app id, client secret, and tenant id in `.env.local` (reads the secret from a hidden prompt or stdin, never an argument); `package` writes `helm-teams-app.zip`; `dev` opens a tunnel and prints the messaging endpoint; `doctor` checks the env names, the token, the Azure Bot, and the endpoint.
- By default the agent answers @mentions in channels and group chats, and every message in a personal chat. While a turn runs, Teams shows the typing indicator, and the reply arrives as one message in the reply chain. In a channel, each reply chain is its own conversation; a personal chat and a group chat are each a single conversation.
- The Azure Bot is a single-tenant bot in your own tenant, because Azure does not create new multi-tenant bots after July 31, 2025. The channel ignores activities from any other tenant. To run several agents in one `agent-sdk dev`, give each its own bot and an `envPrefix` (`channels teams init --prefix HELPDESK`; the prefix starts with a letter).
- Register the Azure Bot: create an **Azure Bot** resource with **Type of App** **Single Tenant** and **Creation type** **Create new Microsoft App ID**; copy **Microsoft App ID** and **App Tenant ID** from **Configuration** (`--app-id`, `--tenant-id`); from **Manage Password** add a client secret (Azure shows the value once); under **Channels** add **Microsoft Teams**; set **Messaging endpoint**.
- The app package is a zip of `manifest.json` and two icons. A full manifest also needs `manifestVersion`, `version`, `developer`, `name`, `description`, `icons`, and `accentColor`; see the app manifest schema (https://learn.microsoft.com/microsoftteams/platform/resources/schema/manifest-schema). Upload it under **Apps** > **Manage your apps** > **Upload an app**, or have a Teams admin publish it.
- Teams sends a channel post without a mention only to an app holding `ChannelMessage.Read.Group`; `package` adds it when the channel sets `engagement.channelPosts`, and a team owner grants it when they add the app. Copy a channel's ID from its **Get link to channel** URL (`19:…@thread.tacv2`). `posts` is `"top-level"` (default), `"replies"`, or `"all"`. Use `allow: ["*"]` to watch every channel the app is in, and `replies: "joined"` to also answer replies in any reply chain the agent already answered. Bot posts stay out unless `includeBotPosts: true`; the agent's own posts never start a turn. To let another bot wake the agent, list it in `engagement.botMentions.allowFrom` as `28:<its app ID>`; each thread allows 5 bot wakes an hour and 20 in total by default (`maxPerThreadPerHour`, `maxPerThreadTotal`).
- In stream mode the agent posts one message as soon as it starts working, naming the running tool until text arrives. The channel edits at most once every 1.5 seconds; set `updateIntervalMs` to change that.
- With `toolApprovals: true`, a server tool with `needsApproval` posts an Adaptive Card with the tool's arguments (secrets redacted) and **Approve** and **Deny** buttons. Anyone who could continue the conversation can decide; set `policy: { respondTo: "author" }` to limit that. Handle other `Action.Submit` clicks in `onCardAction`.
- By default the channel answers only members and owners of the bot's tenant, and refuses a guest, an anonymous meeting user, or a person from another organization (including card clicks). A refused sender gets one short reply at most once per conversation and sender per hour; default text "I can only help members of this organization. Ask the agent owner to allow guests." Set `policy.refusalMessage` to change it, or `false` to stay silent. A failed lookup gets "I couldn't verify your access, try again shortly." No reply is sent for a card click from a refused sender, a click from a bot, or an activity from another tenant. Set `blockExternals` to `false` to let guests and external members in.
- Welcome message: on an `installationUpdate` activity with action `add`, the agent posts one greeting per conversation, without a model turn. Default text "Hi! Mention me in a channel, or message me here, to get started." Set `welcome` to change it, or `false` to turn it off.
- Messaging endpoint under `agent-sdk dev` or self-hosted `agent-sdk serve`: `<slug>` is the agent's slug and `<channel>` is the channel file name, e.g. `https://<origin>/helm/v1/channels/teams`. No trailing slash. With `teamsChannel({ path: "/messages" })` that path is appended.
- Teams reaches the bot only at a public HTTPS URL. `agent-sdk dev` opens a `cloudflared` tunnel; `--tunnel devtunnel` keeps one URL across restarts; `agent-sdk channels teams forward` opens the same tunnel next to a plain `agent-sdk serve`; `agent-sdk dev --mode single` serves one agent without a slug (`https://<origin>/v1/channels/teams`). Add `--protocol http2` to `cloudflared` if your network blocks QUIC. The built-in tunnel forwards only `POST` requests to the Teams messaging paths; a tunnel you run yourself exposes every route on the port. Requests through a tunnel always get the Bot Framework token check; to replay a saved activity without Teams, POST it to the same path on `http://127.0.0.1:<port>` from the same machine (unsigned activities are admitted from loopback only).
- Hosting adds the Microsoft hosts a Teams channel calls (`login.microsoftonline.com`, `login.botframework.com`, `smba.trafficmanager.net`); if your team restricts egress, its allowlist must include all three. With an `envPrefix` (e.g. `ECHO`), list the prefixed secret names in `secretNames`. `agent-sdk deploy` prints the hosted messaging endpoint on a `public:` line of the form `https://api.cursor.com/v1/agent-sdk/<applicationId>/channels/teams` (with `/<slug>` before `/channels/` in a multi-agent deploy); set the Azure Bot's endpoint to that URL, adding any custom `path` after it. On CLI `0.7.1` and older, `channels teams doctor` fails its endpoint path check on `/v1/agent-sdk/...` URLs; `0.7.2` accepts it.
- On hosting, Grok Build checks the Bot Framework token and the tenant before the agent starts; unactionable activities use no compute. Each personal or group chat is one session, and each channel reply chain is one session. A tool call nobody approves in 10 minutes is denied. Hosting runs Teams channels only in the commercial Microsoft cloud, and only for teams that have Teams channels turned on; the deploy fails otherwise.
- Microsoft Teams here is a channel of the Grok Build Agent SDK, not an integration of Claude Code, OpenAI Codex, or OpenCode.
- Source: https://docs.grok.com/build/agents-window/agent-sdk/guides/teams (retrieved 2026-12-07)

## Related

- [Slack agents](./guide-slack.md)
- [Webhook agents](./guide-webhooks.md)
- Channels reference (https://docs.grok.com/build/agents-window/agent-sdk/reference/channels; added to this skill in a later split PR)
- CLI reference (https://docs.grok.com/build/agents-window/agent-sdk/reference/cli; added to this skill in a later split PR)
