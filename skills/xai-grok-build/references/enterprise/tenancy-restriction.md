---
source: https://docs.grok.com/build/agents-window/enterprise/tenancy-restriction
---

# Tenancy restriction

Limit which Grok Build organizations and teams a request may use by adding one HTTP header on traffic to Grok Build. Grok Build never sets this header, and the dashboard has no switch for it. If the header is absent, no restriction applies from this mechanism.

## Signature / Usage

Header value format (one copy):

```text
v1.orgs=<org ids>;teams=<team ids>
```

Example: `v1.orgs=1001,1002;teams=70`. Teams only: `v1.teams=70`. Organizations only: `v1.orgs=1001,1002`. Two copies, joined: `v1.orgs=1001,1002, v1.teams=70` (the account must match organization `1001` or `1002`, and must also match team `70`).

Steps:

1. Copy each team id and organization id to allow (numeric ids, not names or slugs).
2. Build one header value: start with `v1.` and list the ids.
3. Inject `x-cursor-allowed-tenants` on the proxy, on requests for `api2.cursor.sh` and `cursor.com`, after the client builds them.

## Options / Props

| Field | Value |
| --- | --- |
| Name | `x-cursor-allowed-tenants` |
| Value | Plain ASCII, in the format above |

### Format rules

- The value starts with `v1.`. Any other version is refused.
- The only keys are `orgs` and `teams`. Either list may be left out. At least one list must contain an id. Each key may appear once.
- Ids in a list are separated by commas. Spaces around an id, a key, or `=` are ignored.
- An organization id is digits only: 1 to 19 digits, greater than zero, and at most `9223372036854775807`.
- A team id is digits only, greater than zero, and at most `9007199254740991`.
- Names, email addresses, domains, plus or minus signs, and decimals are refused. So are `0`, an empty list (`v1.orgs=`), and a repeated key (`v1.orgs=1001;orgs=1002`).
- One copy may list at most 32 ids, counting organizations and teams together, and may be at most 1024 bytes.
- Up to eight copies may be sent, as repeated headers or joined in one value with a comma immediately before the next `v1.`. Every copy must allow the request. A second proxy can only narrow the set.

## Notes

- Put the header on requests to Grok Build's API (`api2.cursor.sh`, including sign-in) and to `cursor.com`. The Agents Window desktop app, the legacy CLI (`cursor-agent`), and API keys talk to `api2.cursor.sh`; the website talks to `cursor.com`. A header that reaches only the browser page does not cover the desktop app or the legacy CLI.
- The header does not cover the Grok Build Terminal UI (`grok`), which talks to `cli-chat-proxy.grok.com`, `auth.x.ai`, `api.x.ai`, and `code.grok.com`. To pin Terminal UI sign-ins to your team, set `force_login_team_uuid` in `/etc/grok/requirements.toml`.
- Add it on the network path, after the client has built the request. A TLS-terminating proxy is the reliable place. A managed-browser policy that makes the app itself send the header can fail the desktop sign-in check in the browser.
- A blank value is refused. Omitting the header is not. A value that breaks the format is refused too.
- The value is checked on the request in front of it and is not stored on the token. The same account used off this network is not limited by it.
- `orgs` are Grok Build organization ids and `teams` are team ids (numeric). For a person (including a user API key), a copy allows the account when they have an active membership in a listed team, a direct membership in a listed organization, or belong to a team linked to a listed organization. Every copy must allow them; inside one copy, any one match is enough.
- If the Agents Window also sends `x-cursor-team-id`, that team must be listed, or linked to a listed organization, on every copy. When the client has not chosen a team and the account's current team is outside the list, the team is dropped from the request and an allowed membership is used.
- A team API key is allowed when its team is listed, or linked to a listed organization, on every copy. An organization API key is allowed only when its organization id is in `orgs` on every copy. A request that carries the header but no account is refused.
- Find the ids: the team id is the **Team ID** row in the team profile at Team settings (https://grok.com/dashboard/workspace-settings), or **Copy team ID** on the organization overview. The numeric organization id is not shown in settings (the organization overview shows a public id starting with `org_`, which the header refuses); open an event in the audit log (https://grok.com/dashboard/audit-logs) and use Organization ID when it lists a positive number.
- When the account is outside the list the request is denied with error key `tenant_restriction_violation`. On cursor.com a session check returns HTTP 403 with the response header `x-cursor-policy-violation: tenant_restriction_violation` and a JSON body with `error` and `message`. API calls fail with `ERROR_TENANT_RESTRICTION_VIOLATION` (title "Restricted network"), and the response may include `x-cursor-tenant-allowed-orgs` and `x-cursor-tenant-allowed-teams`.
- Sign-in and refresh: `POST /auth/poll` returns HTTP 403 with `{ "error": "tenant_restriction_violation", "message": "<the message>" }` and cancels the login; `POST /oauth/token` returns empty tokens with `shouldLogout: true` (HTTP 200); `POST /exchange_user_api_key` returns HTTP 403.
- The desktop app does not display this error: a blocked sign-in can stay on the waiting screen, and a blocked refresh signs the user out without explanation.
- Grok Build administration is a separate product from Claude Code administration (anthropic-claude-code-admin) and from OpenCode Console (opencode-console).
- Source: https://docs.grok.com/build/agents-window/enterprise/tenancy-restriction (retrieved 2026-12-07; product naming re-checked against the source 2026-12-10)

## Related

- [Network configuration](./network-configuration.md)
- [Identity and access management](./identity-and-access-management.md)
- [Organizations](./organizations.md)
- [Compliance and monitoring](./compliance-and-monitoring.md)
- [Security and privacy hardening](./security-hardening.md)
