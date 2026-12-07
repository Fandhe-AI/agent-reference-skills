---
source: https://docs.grok.com/build/agents-window/cloud-agent/metadata
---

# Agent metadata

Cloud Agents can read key-value metadata about the current run from inside the VM: agent id, owner, who submitted this turn, which model is serving, and which repos are checked out. Hooks and install scripts can read the values too. Preview: subject to change, including breaking changes.

## Signature / Usage

To have an agent read metadata, include this in your prompt (relative docs path in the source):

```text
To read agent metadata, follow the instructions at
/build/agents-window/cloud-agent/metadata
```

Read a value over the Unix socket at `CURSOR_AGENT_SOCKET` (default `/run/cursor/api.sock` on managed VMs):

```bash
curl --unix-socket "${CURSOR_AGENT_SOCKET:-/run/cursor/api.sock}" \
  http://cursor-agent/v1/meta-data/agent/id
```

List a prefix to see which keys exist:

```bash
curl --unix-socket "${CURSOR_AGENT_SOCKET:-/run/cursor/api.sock}" \
  http://cursor-agent/v1/meta-data/
```

```text
agent/
owner/
turn/
workspace/
```

Compare the turn submitter to the owner:

```bash
SOCKET="${CURSOR_AGENT_SOCKET:-/run/cursor/api.sock}"

owner="$(curl -fsS --unix-socket "$SOCKET" \
  http://cursor-agent/v1/meta-data/owner/user-id)"
turn_user="$(curl -fsS --unix-socket "$SOCKET" \
  http://cursor-agent/v1/meta-data/turn/user-id || true)"

if [ -n "$turn_user" ] && [ "$turn_user" != "$owner" ]; then
  echo "follow-up from user $turn_user; owner is $owner"
fi
```

## Options / Props

`agent/`:

| Key | When present | Description |
| :--- | :--- | :--- |
| `agent/id` | Always | Cloud Agent id (`bcId`). |
| `agent/name` | When known | Name shown in the dashboard. |
| `agent/source` | When known | How the agent was started, such as `WEBSITE`, `API`, `SLACK`, or `AUTOMATIONS`. |
| `agent/runtime` | Always | `managed` on managed Cloud Agent VMs. |

`owner/`:

| Key | When present | Description |
| :--- | :--- | :--- |
| `owner/user-id` | When known | Grok Build user id of the agent owner, as a decimal string. Prefer this over email for allowlists. |
| `owner/user-email` | When known | Lowercased owner email. Email can change. |
| `owner/service-account-id` | When known | Service account id when a service account owns the agent. |
| `owner/team-id` | When known | Owning team id, as a decimal string. |

`turn/` (exists only while a coding turn is active; don't cache across turns):

| Key | When present | Description |
| :--- | :--- | :--- |
| `turn/id` | During a turn | Id of this coding turn. Different from `agent/id`. |
| `turn/user-id` | When known | Grok Build user id of the person who submitted this turn. On a team follow-up this can differ from `owner/user-id`. |
| `turn/user-email` | When known | Lowercased email of that person. |
| `turn/started-at` | During a turn | Turn start as Unix seconds. |
| `turn/model` | When known | Model serving this turn. If you selected Auto, this is the model that served, not `Auto`. |

`workspace/`:

| Key | When present | Description |
| :--- | :--- | :--- |
| `workspace/repo-url` | When known | Primary repository in `host/path` form, such as `github.com/acme/widgets`. On a multi-repo agent, this is only the primary repository. |
| `workspace/repo-urls` | When the set is known | Every repository in the workspace, same form as `repo-url`, one URL per line. Missing means the set isn't known, not that there is only one repo. |
| `workspace/branch-name` | When known | Branch on the primary repository. |
| `workspace/environment-id` | When known | Id of the Grok Build environment this run used. |
| `workspace/automation-id` | For automations | Automation id when `agent/source` is automations. |

Errors:

| HTTP | `error` | When |
| :--- | :--- | :--- |
| 404 | `not_found` | Unknown or missing key |
| 405 | `method_not_allowed` | Not `GET` |
| 429 | `rate_limited` | Over the per-agent request budget; honor `Retry-After` |
| 503 | `saturated` | Too many connections; honor `Retry-After` |
| 500 | `host_error` | Internal error; retry |
| 502 / 504 | `backend_unreachable` | Grok Build couldn't return metadata; retry |
| Other | `backend_error` | Grok Build rejected the request. `403` is fatal; `503` is retryable |

## Notes

- Source: https://docs.grok.com/build/agents-window/cloud-agent/metadata (retrieved 2026-12-07)
- Request: `GET /v1/meta-data[/<path>]`; no body or extra headers; trailing slashes are allowed. A missing key returns `404`. Successful reads are `text/plain; charset=utf-8`: a key response is the value as text (several values: one entry per line); a prefix response lists one child per line, sorted, nested prefixes ending with `/`.
- This API is local to the agent VM; it is not the caller-owned `metadata` tags set when creating an agent with the SDK or Cloud Agents API. Managed Cloud Agent VMs serve metadata on the same socket as OIDC tokens; self-hosted workers do not serve this API yet.
- Any process that can reach the socket can read every key. Metadata is not signed and not a credential; to prove identity, mint an OIDC token (see [identity-oidc.md](https://docs.grok.com/build/agents-window/cloud-agent/identity)).
- Rate limit: 120 requests per minute per agent VM, bursts up to 20; at most 8 connections at once, shared with OIDC minting. Retry `429`, `503`, `500`, `502`, `504` with backoff; `403` is fatal. If the socket is missing right after boot, retry.
- This is Grok Build agent metadata, not Claude Code or Codex session metadata (skills `anthropic-claude-code-*`, `openai-codex`).

## Related

- identity-oidc.md (https://docs.grok.com/build/agents-window/cloud-agent/identity; added to this skill in a later split PR)
- setup.md (https://docs.grok.com/build/agents-window/cloud-agent/setup; added to this skill in a later split PR)
