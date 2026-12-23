---
source: https://docs.grok.com/build/agents-window/agent-sdk/deployment
---

# Deploy an Agent SDK project

Deploy a pushed Git ref as a stable service on Grok Build-managed hosting, or
self-host it when you need your own network or process controls.

## Signature / Usage

### Deploy from Git

Commit and push the ref you want to run, then deploy it:

```bash
cd my-agent
agent-sdk login
agent-sdk validate
agent-sdk deploy
```

The command waits until the agent is running and prints its URL. Open [Deployed Agents](https://grok.com/dashboard/cloud-agents/deployed-agents) to see the agent and manage it.

`deploy` builds the pushed ref, so uncommitted changes don't ship. Pass the source when the checkout is not the one you want:

```text
agent-sdk deploy \
  --repo https://github.com/acme/agents \
  --ref main \
  --path agents/weather \
  --slug weather-agent
```

#### Connect deployed peers

To call another agent your team deployed, add
`defineConnection({ agent: "weather-agent" })` to the caller and redeploy
it. See [Peer agents](./guide-agent-to-agent.md).

#### Privacy mode

Managed hosting stores your repository and the agent's data, so it depends
on your privacy setting:

| Privacy setting | Managed hosting |
| - | - |
| Privacy Mode | Available. Grok Build stores deployment data the same way it does without Privacy Mode, and the agent's model requests get the same Privacy Mode handling as your other Grok Build requests. |
| Privacy Mode (Legacy) | Not available. `deploy`, a hosted session, and an eval run all refuse. |

Switch to Privacy Mode, or ask a team admin when your team enforces the
setting.

## Options / Props

### Add egress and secrets

Declare the hosts and secret names your code calls. `agent-sdk info --dir .`
shows them combined with what mounted extensions add.

```typescript
// bot/agent.ts
import { defineAgent } from "@grok/agent-sdk";

export default defineAgent({
  hosting: {
    egressDomains: ["api.weather.example.com"],
    secretNames: ["WEATHER_API_KEY"],
  },
});
```

After you deploy, set each value at the hidden prompt. The next task uses
the new value without another deploy.

```bash
agent-sdk secret set weather-agent WEATHER_API_KEY
agent-sdk secret list weather-agent
```

Commit secret names, never values. Don't pass `NAME=VALUE` to `secret set`
or use a name that starts with `CURSOR_`.

Hosted secrets arrive after your modules load, so read each one inside the
handler, tool, or callback that needs it. Give an MCP connection a
[`${NAME}` template](./reference-connections.md)
instead.

To authenticate with cloud providers or external services without static
keys, declare `hosting.oidc.audiences` and mint short-lived JWTs with
`getOidcToken`. See [Workload identity (OIDC)](./guide-workload-identity.md).

SCM channels take each credential as a named secret, such as
`{ secretName: "GITHUB_WEBHOOK_SECRET" }`. The channel reads the environment
variable with that name locally and the deployment secret on Grok Build hosting.
On Grok Build hosting, Grok Build rejects a badly signed delivery before it reaches your agent. `validate`
fails on a literal or a getter.

Write each egress host as a lowercase hostname with no scheme or path, such as `api.example.com`, and add a port such as `clickhouse.example.com:9440` only for raw TCP. `agent-sdk deploy` rejects any other form, and the error quotes that host.

#### How egress works

A deployed agent can only reach hosts on its egress list. A call to any other
host fails, usually as a connection reset or a 403 from the proxy. Here's how
the egress allowlist gets built:

1. **Agent SDK Platform Egress:** Some hosts are required for the Agent SDK to
   work, including the Grok Build API.
2. **Your Agent's Egress:** The hosts defined in `hosting.egressDomains`, plus
   any hosts that your mounted extensions add. If your Grok Build team enables the
   team-wide egress policy, then each of these hosts must also be on the
   team's egress allowlist. If one isn't, `agent-sdk deploy` fails and names
   the host, and the agent that's already running doesn't change.
3. **Channel Egress:** Each channel adds the hosts it needs by itself, so you
   don't list them in `hosting.egressDomains`. A Slack app adds `slack.com`
   and `files.slack.com`, and a GitHub or GitLab binding on a self-hosted
   instance adds that host. The team allowlist doesn't apply to those hosts.
   A Microsoft Teams channel adds `login.microsoftonline.com`,
   `login.botframework.com`, and `smba.trafficmanager.net`, but the team
   allowlist still applies to them: if your team restricts egress, add all
   three to it, or the agent's replies fail. See
   [Deploy a Teams agent](./guide-teams.md). MCP connections don't
   add anything, so be sure to declare their hosts yourself in
   `hosting.egressDomains`.

Grok Build saves your agent's list when you deploy, so an egress change only takes
effect after you deploy again. To check your declared and extension hosts
first, run `agent-sdk info --dir .`.

A team entry `*.example.com` allows `example.com`, every subdomain, and
narrower wildcards such as `*.api.example.com`. An agent entry
`*.example.com` skips the apex, so list `example.com` too when the agent
calls it.

A raw TCP host such as `db.example.com:5432` needs a team `CIDR:port` entry
that covers every public IPv4 address it resolves to. If your team
restricts egress, a PlanetScale Postgres host (`*.pg.psdb.cloud`) needs a
team `CIDR:port` entry for ports 5432 and 6432.

### Use the hosted agent

#### Verify a hosted turn

```bash
agent-sdk session create --slug weather-agent --message "Forecast for Paris" --wait
agent-sdk session get ses_... --prod --slug weather-agent
agent-sdk session get ses_... --prod --slug weather-agent --view events
agent-sdk logs --prod --slug weather-agent
```

Without `--wait`, the command returns before the session exists, so the
output has no `sessionId` yet. A long turn can show `running` with no logs
for several minutes. If the event count keeps going up, the turn is still
working.

#### Send work to the deployment

Call a custom route on the stable alias URL with the alias token:

```bash
curl -X POST "$AGENT_ALIAS_URL/channels/tickets/ticket" \
  -H "X-Agent-Alias-Token: $AGENT_ALIAS_TOKEN" \
  -H 'content-type: application/json' \
  -d '{"ticketId":"ENG-142","message":"CSV export returns 500"}'
```

The `202` names the session the request runs in. To read its reply and token
usage from your server, see
[Hosted route results](./reference-hosted-results.md). To confirm the work
started, run `agent-sdk session list --prod --slug weather-agent`.

#### Protect the alias token

The first deploy prints the alias token once. If it leaks or you lose it, run `agent-sdk deployment rotate-token weather-agent`. Output from `deployment --json` can include access headers, so guard it the same way.

Use [`publicEndpoint()`](./guide-webhooks.md) only for a webhook provider
that can't send the token and whose signature the channel verifies.

### Update the deployment

Push the new ref and deploy the same slug. Each redeploy replaces the
watched repositories, so pass every `--cursor-events-repo` value again, or
the deployment watches only its GitHub or Origin source repository. Run
`agent-sdk deployment get weather-agent` to check a rollout.

### Keep state across replacements

Sessions, `ctx.host.kv`, and `ctx.host.files` survive restarts and
redeploys. Anything else the agent writes to disk can disappear.

### Startup runs before secrets are available

A hosted deploy starts your agent once to take a snapshot, before its
secrets, including `CURSOR_API_KEY`, are available. They arrive when a
session starts.
Do not call the Grok Build API, hosted storage, or reminders at startup. Call
them from a handler. Startup log lines such as `requires CURSOR_API_KEY (deployment pod credential on Cursor hosting)` come from this step and are
expected.

### Self-host securely

Run Agent SDK under Node 22.13 or newer, never Bun. One process can serve
every agent under a directory:

```bash
export CURSOR_API_KEY="<cursor-api-key>"
export AGENT_SDK_BEARER_TOKEN="$(openssl rand -hex 32)"

agent-sdk serve \
  --dir /srv/agents \
  --host 127.0.0.1 \
  --port 3000 \
  --state-root /var/lib/agent-sdk \
  --bearer-token "$AGENT_SDK_BEARER_TOKEN"
```

Before you expose the host:

- Put TLS or an authenticating proxy in front of the server.
- Keep `--bearer-token` unless a proxy authenticates every caller.
- Keep `--state-root` on a backed-up persistent volume outside the
  repository.
- Turn on schedules in only one process per project.

In a container, use `--host 0.0.0.0` behind an authenticating network
boundary.

## Notes

- Corrected from the official docs: the source page says a redeploy without `--cursor-events-repo` watches only the GitHub source repository. Per the 0.8.0 entry of the [changelog](./changelog.md), it watches the GitHub or Origin source repository on that forge only.
- Source: https://docs.grok.com/build/agents-window/agent-sdk/deployment (retrieved 2026-12-23)

## Related

- [CLI: managed hosting](./reference-cli-hosting.md)
- [Access](./reference-access.md)
- [Channels](./reference-channels.md)
- [Troubleshooting](./troubleshooting.md)
