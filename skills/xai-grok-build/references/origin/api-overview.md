---
source: https://docs.grok.com/build/agents-window/api/origin
---

# Origin API overview

Origin is Grok Build's code forge. Its public REST API lets apps and tools work with Origin repositories, commits, checks, pull requests, and app installations. In Early Beta and subject to change.

## Signature / Usage

Base URL (endpoint paths in the reference include the full `/v1/origin` prefix):

```text
https://api.cursor.com/v1/origin
```

Model: (1) the app signs a short-lived EdDSA JWT with its Ed25519 private key; (2) exchanges that JWT and an installation ID for a short-lived installation access token (`oit_…`); (3) the token calls repository APIs and authenticates Git over HTTPS within the installation's approved repositories and scopes; (4) Origin sends signed webhook deliveries to the app's webhook URL.

Getting started with the CLI (clone an existing repository):

```bash
origin auth login
```

```bash
origin repo clone '{ownerSlug}/{repoName}'
# or use git directly
git clone 'https://origin.cursor.com/{ownerSlug}/{repoName}.git'
```

Adapted (not in the official docs): the official CLI install `curl -fsSL https://downloads.cursor.com/origin/install.sh | sh` is split into download, inspect, run.

```bash
curl -fsSL https://downloads.cursor.com/origin/install.sh -o origin-install.sh
less origin-install.sh
sh origin-install.sh
```

### Protocol conventions

Requests and responses use `application/json`. JSON field names are **camelCase**. Timestamps are RFC 3339 strings. Protobuf 64-bit integers, including pull request numbers and version numbers, are encoded as JSON strings. Responses carry fields at their default value (`false`, `0`, empty string, empty array) rather than dropping them; fields documented as absent or omitted stay out of the body when unset.

### Preview

Some surface is published in preview; its shape can change before general availability. The OpenAPI specification marks it `x-cursor-visibility: PREVIEW` (on an operation, parameter, schema, or single field). Treat preview fields as optional.

### Reference artifacts

OpenAPI spec: `/build/agents-window/api/origin/openapi.yaml`; agents can load `/build/agents-window/api/origin/llms.txt` or the complete Markdown reference at `/build/agents-window/api/origin/llms-full.txt`. Each operation carries an `x-origin-scopes` extension (`scopes`, `tokenTypes` among `app`, `installation`, `installation_as_user`, `user`) and a unique `operationId`.

## Options / Props

Endpoint groups in the reference (heading names; full per-endpoint bodies are in the official page):

| Group | Endpoints |
| --- | --- |
| Apps and installations | Get rate limit; Get authenticated app; List/Get/Delete app installation(s); Delete installation; Create installation access token; Create installation user token; List app installation repositories; List installation user repositories; List/Batch redeliver/Ping webhook deliveries; Get/Update/Create app; Add/Revoke app signing key; List namespace apps; Add app installation repositories |
| Repositories | List namespaces; List/Get/Update/Create repo; List branches; Get repository collaborator permission; List user repository invites; List user external repositories; Get repo tarball; Sync mirror; Detach repo mirror and mirror transition endpoints (see migrations) |
| Checks | Post check run; Batch upsert check runs; Get check run; List/Create check run annotations; Rerequest check run; Get check suite; List check runs for suite/commit; List check suites for commit |
| Commits and contents | List commits; Get commit; List commit files; Compare commits; List comparison files; Get contents; Batch get contents; Grep contents |
| Git data | Get blob; Get Git commit; Create commit from files; Get/Create/Delete Git ref; List matching Git refs (by path); Get tag; Get tree |
| Grants | List/Upsert/Delete repository grants; List/Upsert/Delete namespace grants |
| Labels | List/Create/Get/Delete/Update label |
| Pull requests | List/Get/Batch get/Create/Update/Refresh pull request; Restore branch; Enable/Disable auto merge; comments, reactions, threads; commits, files, labels; Merge; Prepare merge ref; Mergeability; requested reviewers; reviews (create/update/dismiss); Search pull requests |
| Rulesets | List/Create/Get/Update/Delete ruleset |
| SSH certificate authorities | List/Add/Delete SSH certificate authority; Set SSH certificate requirement |
| Webhooks | Delivery mechanics and event payload reference |

## Notes

- Current limitations: namespace-wide repository listing is not part of the partner API (discover repositories through the installation); commit comparison returns summary data (changed files via List Comparison Files); threads are addressable only for resolution; push webhooks don't include a complete commit list; pull request merge supports native Origin repositories only; a mirrored repository is read-only for an installation.
- Implementation checklist: store the Ed25519 private key in a secrets manager; verify the installation receipt on install callbacks; use short-lived app JWTs and mint installation tokens just in time; use installation tokens (not app JWTs) for repository-scoped APIs, check-run writes, and Git HTTPS; request minimum scopes; treat page tokens as opaque; keep check `key` values stable and use a new immutable `externalId` per retry; read `outcome` on every Post Check Run / Batch Upsert response; verify webhook signatures against the raw body; deduplicate with `webhook-id` and process asynchronously after `2xx`; ignore unknown JSON fields; honor `Retry-After` and `X-RateLimit-*`.
- Not included here: the per-endpoint request/response bodies of the 170+ endpoint reference (very large; see the official page and its OpenAPI spec).
- This API is Origin's (Grok Build's git forge) and is distinct from the Grok API (xai-grok-api skill).
- Source: https://docs.grok.com/build/agents-window/api/origin (retrieved 2026-12-24)
- Adapted from the official docs: the piped one-line installers (`curl ... | bash` / `curl ... | sh` / `irm ... | iex`) are split into download, inspect, run so the script can be reviewed before it executes.

## Related

- [Authentication](./api-authentication.md)
- [Installation](./api-installation.md)
- [Scopes](./api-scopes.md)
- [Rate limits](./api-rate-limits.md)
- [Conventions](./api-conventions.md)
- [Check runs](./api-check-runs.md)
- [Webhooks](./api-webhooks.md)
