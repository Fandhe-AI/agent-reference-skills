<!-- source: https://platform.claude.com/docs/en/managed-agents/limited-sandbox-api-calls , https://platform.claude.com/docs/en/managed-agents/limited-sandbox-api-calls/migration , https://platform.claude.com/docs/en/managed-agents/limited-sandbox-api-calls/rejected-calls , https://platform.claude.com/docs/en/managed-agents/limited-sandbox-api-calls/troubleshooting / last verified: 2026-12-23 -->

# Claude API restrictions in limited sandboxes

## Signature / Usage

The Claude API rejects some calls that come from cloud sandboxes with `limited` networking, even when `api.anthropic.com` is an allowed host. A listed call returns a 400, 403, or 404 error, for example a 403 with this message:

```text wrap
Access restricted by network policy. Contact IT Administrator.
```

The restrictions apply if `allowed_hosts` lets sandbox code reach `api.anthropic.com` and that code calls the Claude API, for example when it:

- uses a key or token from another Claude organization
- creates or updates agents, sessions, environments, or deployments
- saves vault credentials or changes memory stores with API calls
- redeems a fallback credit
- runs a self-hosted worker inside the sandbox

**Organizations**: the *session's organization* runs the session (all of its workspaces). *Another organization* is any other Claude organization, including a second one that your company owns.

## Options / Props

### Calls that fail with a key from any organization

Before December 14, 2026, only the errors marked "already fails" apply. The other errors reach sandboxes in stages from that date, so move a listed call even if it still works.

| What the call does | Error with a key from the session's organization | Error with a key from another organization |
| --- | --- | --- |
| Redeems a fallback credit (some Messages API requests) | 400 | 400 or 403 |
| Creates or updates agents, sessions, environments, or deployments | 400 | 400 or 403 |
| Sends session events, or runs or unpauses a deployment | 400 | 400 or 403 |
| Adds a file to a session or rotates a repository's token | 400 | 400 or 403 |
| Creates or updates an `mcp_oauth` vault credential and includes a `refresh` block | 403 (already fails) | 403 (already fails) |
| Creates an `mcp_oauth` or `static_bearer` vault credential or updates its `auth`, with no `refresh` block | 403 (starts at a later date) | 403 |
| Creates an `environment_variable` vault credential or updates its `auth` | 403 (starts at a later date) | 403 |
| Creates or updates a vault, or creates or updates a vault credential in any other way (such as only `display_name` or `metadata`) | 403 (starts at a later date) | 403 |
| Validates an `mcp_oauth` vault credential | 400 (already fails) | 400 or 403 (already fails) |
| Creates, updates, or deletes memory stores or memories, archives a memory store, or redacts a memory version | 403 (already fails) | 403 (already fails) |

### Calls that also fail with a key from another organization

| Call from the sandbox (not listed above) | Error |
| --- | --- |
| File upload and download requests | 404 |
| Other Files API requests, and Messages, Message Batches, Models API, and similar requests | 403 |
| Other requests for agents, sessions, environments, or deployments, including reads | 403 |
| Requests that read or archive vaults or vault credentials | 403 |
| Requests that read memory stores, memories, or memory versions | 403 |
| Requests that trigger a Claude Code routine (the routine's token counts as the key) | 403 |

The tables do not list every call that the API rejects.

### Calls these errors do not affect (key from the session's organization)

- Read or archive agents, sessions, environments, or deployments
- Delete sessions or environments
- Read or delete session resources
- Read, archive, or delete vaults or vault credentials

From the sandbox, **do not archive or delete a vault or a vault credential to replace it**: the credential (or each credential in the vault) can't be used again, and creating the replacement can fail with any key. Make both calls from your own machine, CI, or servers.

The memory store rows apply only to Claude API calls. The agent can still read and write mounted memory stores under `/mnt/memory/`, as each store's access mode allows.

### Credentials other than API keys

- Claude API access tokens fail in the same cases as API keys.
- A self-hosted worker inside a `limited` cloud sandbox sends tool results as session events, so those calls fail like the session events row.
- Other Claude credentials from another organization also fail on every call in the tables.

### Move the calls

1. Search the files, repositories, agent prompts, deployments, and vault credentials that sessions use: `ANTHROPIC_API_KEY`, `sk-ant-`, `claude_code/routines`, `ANTHROPIC_AUTH_TOKEN`, `ANTHROPIC_PROFILE`, `fdrl_`, `ANTHROPIC_ENVIRONMENT_KEY`, `ANTHROPIC_WORK_SECRET`.
2. Find which organization owns each key: call the Claude API **from outside the sandbox** and read the `anthropic-organization-id` response header, then compare it with the Organization ID of the session's organization. For a routine token, check the claude.ai organization that owns the routine. Do not test a token that your code sends to a `/v1/claude_code/routines/` URL: a valid request starts a run.
3. List each call that uses another organization's key and each call that fails with a key from any organization.
4. Move the calls out of the sandbox.
   - **Do not replace another organization's key with an API key or access token from the session's organization.** The agent's tool settings, approvals, and budget do not apply to calls that sandbox code makes with such a credential.
   - Results the agent needs during the session: a narrow custom tool that your application runs and whose input it checks.
   - Work passed between agents: multiagent orchestration, only if the agents can run in the session's organization and safely share one sandbox, its files, and its vault credentials.
   - Self-hosted workers: run them on your own infrastructure.
   - All other calls, including saving vault credentials: from your own machine, CI, or servers.
5. Remove other organizations' keys from the places you searched, then repeat the search.

Keys from the session's organization stay in place after these steps. Move their remaining calls out and remove them as a separate job.

### Troubleshooting

- Adding hostnames to `allowed_hosts` does not fix these errors. Do not switch to `unrestricted` networking to fix them, even if a message suggests it: anything in the sandbox can then leave it.
- A file upload or download 404 does not name the cause and can look like a missing file.
- A fallback credit 400: move the call out, or retry without the credit (Claude Code and the Agent SDK retry without it).
- A 403 that names a blocked host is a different error: check the environment's allowed hosts.

| Status | Message | Call |
| --- | --- | --- |
| 400 | Includes `cannot be redeemed from a sandbox with restricted network access; retry without it` | Redeeming a fallback credit |
| 400 | Starts with `Requests sent from a sandbox with restricted network access are not allowed to validate a credential.` | Validating an `mcp_oauth` credential |
| 400 | Starts with `Requests sent from a sandbox with restricted network access are not allowed to use this endpoint.` | Other calls listed with 400 |
| 403 | Starts with `The organization that sent this request is not allowed from this sandbox.` | Vault requests with another organization's key |
| 403 | Starts with `Requests sent from a sandbox with restricted network access are not allowed to set` | Vault credential requests rejected for what they set in `auth` |
| 403 | Starts with `Requests sent from a sandbox with restricted network access are not allowed to use this endpoint.` | Creating or updating a vault or vault credential |
| 403 | Starts with `This credential's organization is not allowed from this sandbox or network.` | Memory requests with another organization's key |
| 403 | Starts with `Requests sent from a sandbox with restricted network access are not allowed to create, change or delete memory stores or memories.` | Other memory changes |
| 403 | `Access restricted by network policy. Contact IT Administrator.` | Other calls listed with 403 |
| 404 | Does not name the cause | File upload and download requests |

## Notes

- Announced in the release notes on 2026-12-15 ("has started to reject more calls"); errors reach sandboxes in stages from 2026-12-14, so a call that works today might still need to move.
- Source: https://platform.claude.com/docs/en/managed-agents/limited-sandbox-api-calls.md and its `migration` / `rejected-calls` / `troubleshooting` subpages, https://platform.claude.com/docs/en/release-notes/overview.md (fetched 2026-12-23).

## Related

- [Environments](./environments.md)
- [Vaults](./vaults.md)
- [Self-hosted sandbox workers](./self-hosted-sandboxes-workers.md)
- [Secure deployment](../security/secure-deployment.md)
