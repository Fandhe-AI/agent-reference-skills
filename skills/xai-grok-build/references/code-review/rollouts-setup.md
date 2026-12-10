---
source: https://docs.grok.com/build/agents-window/rollouts
---

# Rollouts setup and deployment events

Enable Rollouts in Automations and send deployment events from CI.

## Signature / Usage

1. Exchange the API key for a token

Adapted (not in the official docs): `curl -sf` makes HTTP errors fail the call, `set -o pipefail` and `jq -e` (inside the command substitution) make a failed call or a missing field fail the assignment, and `|| echo ... >&2` turns a failed report into a warning so it cannot stop a deploy job that exits on errors.

```bash
TOKEN=$(set -o pipefail; curl -sf -X POST https://api2.cursor.sh/auth/exchange_user_api_key \
  -H "Authorization: Bearer $CURSOR_API_KEY" -H "Content-Type: application/json" -d '{}' \
  | jq -er .accessToken) || echo "warning: Rollouts token exchange failed; continuing the deploy" >&2
```

2. Create each environment and service once

```bash
curl -s -X POST https://api.cursor.com/factory.v1.DeploymentsService/CreateEnvironment -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" -H "Connect-Protocol-Version: 1" \
  -d '{"environmentId":"{env}","environment":{"displayName":"{env}"}}'
curl -s -X POST https://api.cursor.com/factory.v1.DeploymentsService/CreateService -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" -H "Connect-Protocol-Version: 1" \
  -d '{"serviceId":"{service}","service":{"displayName":"{service}"}}'
```

3. Create the deployment

Adapted (not in the official docs): `curl -sf` makes HTTP errors fail the call, `set -o pipefail` and `jq -e` (inside the command substitution) make a failed call or a missing field fail the assignment, and `|| echo ... >&2` turns a failed report into a warning so it cannot stop a deploy job that exits on errors.

```bash
DEPLOYMENT=$(set -o pipefail; curl -sf -X POST https://api.cursor.com/factory.v1.DeploymentsService/CreateDeployment -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" -H "Connect-Protocol-Version: 1" \
  -d '{"deployment":{"deploySourceUri":"https://github.com/{owner}/{repo}","environment":"environments/{env}","service":"services/{service}","deployVersion":"'"$GIT_SHA"'"},"event":{"started":{},"actor":"'"$CI_JOB_URL"'"}}' \
  | jq -er .deployment.name) || echo "warning: Rollouts CreateDeployment failed; continuing the deploy" >&2
```

4. Append the finished event

Adapted (not in the official docs): `curl -sf` makes HTTP errors fail the call, and `|| echo ... >&2` turns a failed report into a warning so it cannot stop a deploy job that exits on errors.

```bash
curl -sf -X POST https://api.cursor.com/factory.v1.DeploymentsService/AppendDeploymentEvent -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" -H "Connect-Protocol-Version: 1" \
  -d '{"name":"'"$DEPLOYMENT"'","event":{"completed":{"succeeded":{}},"actor":"'"$CI_JOB_URL"'"}}' \
  || echo "warning: Rollouts AppendDeploymentEvent failed; continuing the deploy" >&2
# On failure:   "event":{"completed":{"failed":{"message":"<why>"}},"actor":...}
# If cancelled: "event":{"aborted":{},"actor":...}
```

## Notes

- Enable: in Automations (https://cursor.com/automations), open the **Team** tab and select **Enable** on the Rollouts card under **From Grok Build**. Setup has four steps.
- Step 1, access to monitored repositories: choose the repositories to watch. Every pull request that ships from these repositories gets its own watch, tied to its author. Pull requests already open when Rollouts is turned on aren't monitored, and connecting deployments doesn't pick them up; to monitor one, reopen it or ask Rollouts to watch it in a pull request comment. Rollouts watches repositories on Origin, GitHub, GitLab.com, and Bitbucket Cloud.
- Step 2, send deployment events: tell Rollouts when each production deploy starts and finishes. Create an API key and store it as the `CURSOR_API_KEY` CI secret. Use a user API key, a service account API key, or a team Admin API key with the `admin:*` scope. You can do this manually or with an agent; with an agent, a setup agent opens a pull request that adds the calls, then you merge it to finish setup. If you deploy with Vercel, select **Send deployments through Vercel** instead: Vercel's GitHub integration already sends deployment events. Rollouts records Production and Staging deploys with the Vercel project as the service, and ignores preview deploys.
- Step 3, telemetry: connect your observability tools, such as Datadog, so each change is verified against what production is doing. Rollouts needs at least one connected tool; without one, changes stay pending and Rollouts can't detect issues.
- Step 4, notifications: choose how pull request authors get notified about their rollouts.
- Manual steps: at the top of the deploy job, exchange the `CURSOR_API_KEY` secret for a token (every call sends it). Run the environment/service creation by hand or as a bootstrap step before the deploy job; it creates the rows the later calls name, so run it before the first report. Create the deployment right before you ship; `deployVersion` is the commit SHA being shipped. Append the finished event right after the outcome is known. A failed report must never fail the deploy.
- Adapted from the official docs: the source says "A failed report must never fail the deploy", but its token exchange, CreateDeployment and AppendDeploymentEvent commands use `curl -s` with no failure handling, so in a CI shell that stops on errors (for example `set -eo pipefail`) a network or HTTP error from the report would stop the deploy job; the examples use `curl -sf`, `set -o pipefail` with `jq -er` for the values they capture (so a failed call or a missing field is not taken as success), and `|| echo "warning: ..." >&2` so the deploy continues.
- `{env}`, `{service}`, `{owner}`, `{repo}` in the commands are placeholders as in the source.
- Source: https://docs.grok.com/build/agents-window/rollouts (retrieved 2026-12-07; product naming re-checked against the source 2026-12-10)

## Related

- [rollouts-overview.md](./rollouts-overview.md)
- [rollouts-settings.md](./rollouts-settings.md)
