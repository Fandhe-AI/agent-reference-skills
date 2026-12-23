<!-- source: https://platform.claude.com/docs/en/manage-claude/claude-tag-api/bundles / last verified: 2026-12-23 -->

# Claude Tag Bundles (instructions, repositories, plugins, credentials, domains)

A Claude Tag Bundle is a named set of access (connectors, repositories, plugins, credentials, domains, and optional instructions). Attach it to a Slack channel or workspace so Claude can use those tools there. Claude Enterprise only, beta `experimental-claude-tag-2026-10-21`.

## Signature / Usage

List Bundles (IDs start with `capp_`):

```bash
curl "https://api.anthropic.com/v1/organizations/claude_tag/bundles" \
  -H "x-api-key: $ANTHROPIC_API_KEY" \
  -H "anthropic-version: 2026-10-21" \
  -H "anthropic-beta: experimental-claude-tag-2026-10-21"
```

Add a `bearer` credential, taking the secret from an environment variable:

Adapted (not in the official docs): the body is built with `jq` from the exported `BILLING_API_KEY`, so the secret is JSON-escaped.

```bash
jq -n '{
  display_name: "Billing API",
  allowed_hosts: ["billing.example.com"],
  auth: {
    type: "bearer",
    headers: [
      {name: "Authorization", value: ("Bearer " + env.BILLING_API_KEY)}
    ]
  }
}' | curl -X POST "https://api.anthropic.com/v1/organizations/claude_tag/bundles/capp_011CZkZjLP1cWxj5EtMmdgbq/credentials" \
  -H "content-type: application/json" \
  -H "x-api-key: $ANTHROPIC_API_KEY" \
  -H "anthropic-version: 2026-10-21" \
  -H "anthropic-beta: experimental-claude-tag-2026-10-21" \
  -d @-
```

Allow a host:

```bash
curl -X POST "https://api.anthropic.com/v1/organizations/claude_tag/bundles/capp_011CZkZjLP1cWxj5EtMmdgbq/domains" \
  -H "content-type: application/json" \
  -H "x-api-key: $ANTHROPIC_API_KEY" \
  -H "anthropic-version: 2026-10-21" \
  -H "anthropic-beta: experimental-claude-tag-2026-10-21" \
  -d '{
    "match": {"hosts": ["status.example.com"]},
    "action": {"type": "allow"}
  }'
```

Replace a Bundle's write access repository list (every entry you leave out is removed):

```bash
curl -X POST "https://api.anthropic.com/v1/organizations/claude_tag/bundles/capp_011CZkZjLP1cWxj5EtMmdgbq/repositories" \
  -H "content-type: application/json" \
  -H "x-api-key: $ANTHROPIC_API_KEY" \
  -H "anthropic-version: 2026-10-21" \
  -H "anthropic-beta: experimental-claude-tag-2026-10-21" \
  -d '{
    "repositories": ["acme-labs/*", "acme/api", "acme/web"]
  }'
```

Replace a Bundle's plugin list:

```bash
curl -X POST "https://api.anthropic.com/v1/organizations/claude_tag/bundles/capp_011CZkZjLP1cWxj5EtMmdgbq/plugins" \
  -H "content-type: application/json" \
  -H "x-api-key: $ANTHROPIC_API_KEY" \
  -H "anthropic-version: 2026-10-21" \
  -H "anthropic-beta: experimental-claude-tag-2026-10-21" \
  -d '{
    "plugin_ids": [
      "plugin_01Hq3vX8kZcN2mB7pR4tY9wL",
      "plugin_01Mr2wP7sU3aJ8vX5cY6nS9t"
    ]
  }'
```

## Options / Props

| Part | Endpoints under `/v1/organizations/claude_tag/bundles/{bundle_id}` | Change behavior |
|------|-----------|-----------------|
| Instructions | `POST` (Update Bundle), field `instructions` | Replaces the text; `""` or `null` clears; at most 10,000 bytes of UTF-8, no hidden characters. Only sessions started afterwards get it |
| Attachments | `GET` / `POST` `/targets`, `GET` / `DELETE` `/targets/{target_id}` | One attachment per channel or workspace; a repeat attach returns `200`, a repeat detach `404`; the target ID is stable across detach and re-attach |
| Repositories | `GET` / `POST` `/repositories` | `repositories` (write) and `read_only_repositories`; a sent list replaces that list, an omitted one is unchanged, `[]` or `null` clears |
| Plugins | `GET` / `POST` `/plugins` | `plugin_ids` only; replaces the list; cannot reorder; added plugins run their hooks and MCP servers in sessions |
| Credentials | `POST` / `GET` `/credentials`, `GET` / `POST` / `DELETE` `/credentials/{credential_id}` | Secrets are never returned; updates keep omitted fields, sent lists replace |
| Domains | `POST` / `GET` `/domains`, `GET` / `POST` / `DELETE` `/domains/{domain_id}` | `match` + `action` (`allow` or `block`) |

Repository entry forms: `owner/repo` (both lists), `owner/*` and `host/owner/repo` or `host/owner/*` on GitHub Enterprise (write access only). Owners must be connected GitHub organizations where the GitHub App reaches the repository.

Credential types the API can add (`auth.type`):

| Type | Fields (secret ones are never returned) |
|------|--------|
| `bearer` | `headers[]` of `name`, `value` (secret) |
| `basic` | `username` (secret), `password` (secret, may be empty) |
| `gcp_service_account_key` | `key` (secret), `scope`, optional `subject` (domain-wide delegation) |
| `oauth2_jwt_bearer` | `private_key` (secret), `token_endpoint`, `issuer`, `audience`, optional `subject`, `scope`, `jwt_lifetime_seconds` (default 300, 1-3,600) |

Credential matching: HTTPS on port 443 only; `allowed_hosts` takes a host or `*.example.com` (not the apex); `path_prefixes` are plain text prefixes (empty list matches every path). Limits: 100 credentials per Bundle, `allowed_hosts` 1-100, `path_prefixes` 8 of up to 128 bytes, `headers` 1-16. Adding a credential whose hosts and paths duplicate a writable one, or that overlaps a read-only one, returns `409`. An update that widens what the credential matches or changes an `auth` setting must resend the secret (`credential_auth_required`).

Domain match fields: `hosts` (required; `*` only alone in an allow entry), `ports` (allow default `443`, block default every port), `methods` (allow default `GET`, `HEAD`, `OPTIONS`; block default all), `path_patterns` (default every path). Send `null` to match every method, port (block only), or path. At the same level a block entry wins; a channel's Bundles take precedence over its workspace's.

## Notes

- Anyone who can work with Claude where a Bundle is attached can have Claude use its credentials, so give each secret only the access Claude needs, and attach sensitive Bundles only to private channels. A workspace attachment reaches its public channels too.
- A key with only `write:claude_tag` can add plugins (code that runs in sessions) and update or delete credentials that people added (unless read-only). Limit who holds it.
- Deleting a credential cannot be undone and takes effect within about a minute; the secret still works at the service, so revoke it there if it leaked. After rotating, wait a few minutes before revoking the old secret, and check hosts and `token_endpoint` before sending a new one.
- Read-only credentials and domain entries (`read_only: true`), and the on-call Bundle, can only be changed in claude.ai. A person replacing a secret in claude.ai gives the credential a new ID.
- Removing a repository does not remove access Claude already has through other Bundles, running sessions, or access the lists leave out (personal accounts, some GitHub Enterprise setups, disconnected organizations).
- Added plugins must be owned by your organization or published by Anthropic, not withheld by content scanning, not restricted to groups, and not `not_available`; otherwise `plugin_not_available`. Plugins that Anthropic publishes are not listed by the Plugins API.
- Organizations that store data outside the US, and some CMEK organizations, have restricted changes (they may not be able to add repositories, plugins, or credentials).
- Error codes include `repository_not_available`, `repository_renamed` (`error.details.current_names`), `plugin_not_available`, `plugin_limit_exceeded`, `credential_already_exists`, `credential_host_in_use`, `credential_read_only`, `credential_limit_exceeded`, `create_outcome_unknown`, `domain_already_exists`, `domain_read_only`, `domain_limit_exceeded`, `cmek_operation_unsupported`, `cmek_not_ruled_out`.
- Adapted (not in the official docs): the official credential example expands the secret inside a heredoc, which breaks the JSON when the value holds a quote or a backslash. The example here builds the body with `jq` and passes it to `curl` on standard input.
- Source: https://platform.claude.com/docs/en/manage-claude/claude-tag-api/bundles, https://platform.claude.com/docs/en/manage-claude/claude-tag-api/bundle-rules-and-limits (retrieved 2026-12-23)
- Source: https://platform.claude.com/docs/en/manage-claude/claude-tag-bundle-repositories, https://platform.claude.com/docs/en/manage-claude/claude-tag-bundle-plugins (retrieved 2026-12-23)
- Source: https://platform.claude.com/docs/en/manage-claude/claude-tag-api/credentials, https://platform.claude.com/docs/en/manage-claude/claude-tag-api/credential-rules (retrieved 2026-12-23)
- Source: https://platform.claude.com/docs/en/manage-claude/claude-tag-api/domains, https://platform.claude.com/docs/en/manage-claude/claude-tag-api/domain-rules (retrieved 2026-12-23)

## Related

- [claude-tag-api.md](./claude-tag-api.md)
- [claude-tag.md](../endpoints-admin/claude-tag.md)
- [plugins-api.md](./plugins-api.md)
