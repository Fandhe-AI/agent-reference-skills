---
source: https://docs.grok.com/build/agents-window/account/enterprise/service-accounts
---

# Service accounts

Service accounts are non-human accounts (Enterprise plan) that let teams automate Grok Build workflows without tying integrations to individual developers: consume APIs, authenticate self-hosted workers, and invoke cloud agents. They need no seat and consume usage from the team's pool.

## Signature / Usage

Use the service account API key in the `Authorization` header for the Cloud Agents API:

Adapted (not in the official docs): the request uses the Cloud Agents API v1 contract (`POST /v1/agents` with `prompt.text` and `repos[].url`) instead of the source's `POST /agents` with a `repo` string and a string `prompt`, which matches neither v1 nor v0.

```bash
curl -X POST https://api.cursor.com/v1/agents \
  -H "Authorization: Bearer YOUR_SERVICE_ACCOUNT_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "prompt": {
      "text": "Implement the feature described in issue #123"
    },
    "repos": [
      {
        "url": "https://github.com/owner/repo"
      }
    ]
  }'
```

Start a pool worker with the key (`cursor-agent worker --pool start` reads it from `CURSOR_API_KEY`; personal and team API keys can't start pool workers). The official page installs with a pipe-to-shell command.

Adapted (not in the official docs): the official `curl https://cursor.com/install -fsS | bash` is split into download, inspect, run.

```bash
curl -fsS -o install.sh https://cursor.com/install
less install.sh
bash install.sh
export CURSOR_API_KEY=your_service_account_api_key
cursor-agent worker --pool start
```

## Options / Props

| Management action | Where / effect |
| --- | --- |
| Create | Grok Dashboard -> Settings -> API Keys -> Service Accounts -> New Service Account; name and optional description; the key is shown once |
| Rotate key | Rotate icon next to the key; the old key is invalidated |
| Edit permissions and repository access | Per key; repository scope is All repositories from the team's connected Git providers or Specific repositories only (Edit repository access) |
| Edit name and description | Existing keys keep working |
| Spend limit | API keys -> Service accounts -> Edit monthly spend limit (Limit spend each month or No limit); default no limit |
| Suspend | Pause icon; keys stop working until resumed (play icon); Suspended badge |
| Archive | Archive icon; revokes all keys, keeps the record; Show Archived lists them |

## Notes

- Adapted from the official docs: the install one-liner (`curl ... | bash`) is split into download, inspect, and run steps.
- Adapted from the official docs: the service accounts page posts `{"repo": "owner/repo", "prompt": "..."}` to `https://api.cursor.com/agents`; the Cloud Agents API v1 reference (https://docs.grok.com/build/agents-window/cloud-agent/api/endpoints) defines `POST /v1/agents` with `prompt.text` (object) and `repos[].url` (required repository URL), and v0 uses `/v0/agents` with object `prompt` and `source`. The example keeps the service-account Bearer header and the prompt text and uses the v1 body.

- Key features: no extra seat; usage counts against the team pool and appears in analytics and billing; cloud agent runs initiated by service accounts are visible to all team admins.
- Repository access: a key can start cloud agent runs only on repositories in its scope that are authorized via the Cursor GitHub App; the GitHub integration must be connected at the team level (Grok Dashboard -> Settings -> Integrations), otherwise service accounts can't start runs.
- Permissions cover members, usage and spend, audit logs, settings, repositories, Bugbot, security findings, Cloud Agents, and self-hosted pools; Run Cloud Agents is selected by default. Copy the key immediately; if lost, rotate.
- To run on a restricted self-hosted pool, a service account needs its own entry on the pool's access list; group entries don't cover service accounts. A key with View pool access or Manage pool access can read or change pool access from a script only if the key has no repository limit.
- Projects: a service account can open chats in a person's team Project once the owner turns on Service Accounts in the Project's invite menu, or create a Project of its own (no switch needed) and open chats there (Cloud Agents API Projects endpoints).
- When a service account reaches its limit, requests are blocked with "Service account spend limit reached" for the rest of the billing period; a team admin can raise or remove the limit. Spend limits don't apply to Bugbot.
- For headless agent runs in CI, use the Grok Build TUI's headless mode with an `XAI_API_KEY`.
- Best practices: rotate keys regularly, use descriptive names, one service account per workflow, monitor usage in analytics, archive unused accounts.
- Grok Build administration is a separate product from Claude Code administration (anthropic-claude-code-admin) and from OpenCode Console (opencode-console).
- Source: https://docs.grok.com/build/agents-window/account/enterprise/service-accounts (retrieved 2026-12-24)

## Related

- [API keys and service tokens](../security/api-keys.md)
- [Workload identity](../security/workload-identity.md)
- [Team Admin API](./admin-api.md)
