---
source: https://docs.grok.com/build/agents-window/account/teams/admin-api
---

# Team Admin API: Grok Bot

Routes to enable Grok Bot and manage capabilities, Enforce Auto-Review, group access, network policy, team rules, and setup manifests.

## Signature / Usage

```bash
curl -X POST https://api.cursor.com/grok-bot/enable \
  -u YOUR_API_KEY:
```

Update capabilities:

```bash
curl -X PATCH https://api.cursor.com/grok-bot/capabilities \
  -u YOUR_API_KEY: \
  -H "Content-Type: application/json" \
  -d '{
    "cloudAgents": false,
    "localExecution": "never",
    "localEgressMode": "always_on"
  }'
```

Replace the network policy:

```bash
curl -X PUT https://api.cursor.com/grok-bot/network \
  -u YOUR_API_KEY: \
  -H "Content-Type: application/json" \
  -d '{
    "egressMode": "network_settings_only",
    "allowlist": ["linkedin.com", "*.crunchbase.com", "10.0.0.0/8", "54.85.223.0/24:3306"],
    "locked": true
  }'
```

Create a team rule:

```bash
curl -X POST https://api.cursor.com/grok-bot/team-rules \
  -u YOUR_API_KEY: \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Ask before publishing",
    "content": "Never publish a release without an explicit go from the requester.",
    "enabled": true
  }'
```

Upsert a setup manifest:

```bash
curl -X PUT https://api.cursor.com/grok-bot/setup-manifests/toolchain \
  -u YOUR_API_KEY: \
  -H "Content-Type: application/json" \
  -d '{
    "scripts": [
      { "id": "node", "setup": "mise install node@22", "check": "node --version" },
      { "id": "pnpm", "setup": "npm i -g pnpm" }
    ]
  }'
```

## Options / Props

| Method | Path | Description |
| --- | --- | --- |
| POST | `/grok-bot/enable` | Enable for the team (first enable on an eligible Enterprise team starts the trial); `204` |
| POST | `/grok-bot/disable` | Disable (members lose access; computers aren't deleted); `403` on Teams plans; `204` |
| GET / PATCH | `/grok-bot/capabilities` | `enabled` (read-only), `cloudAgents`, `templateSharing` (`all`, `team_only`, `none`, `null`), `actionRecording`, `localExecution` (`never`, `ask`, `always`, `null`), `localEgressAllowed`, `localEgressMode` (`always_on`, `member_decides`, `always_off`) |
| GET / PUT | `/grok-bot/auto-review` | `enforced` (boolean) and `rules.allow` / `rules.block` (up to 20 instructions each, 1,000 characters each) |
| GET / PUT | `/grok-bot/access` | `mode` (`all` or `limited`) and `groupIds` (1-100 billing group IDs when `limited`) |
| GET / PUT | `/grok-bot/network` | `egressMode` (`unset`, `allow_all`, `default_with_network_settings`, `network_settings_only`), `allowlist` (up to 2000 entries, 1-253 characters), `blockedSites`, `locked` |
| GET / POST | `/grok-bot/team-rules` | List (`limit` default 50, max 100; `cursor`) or create (`name` 1-255, `content` 1-30,000, `enabled`; up to 50 rules; `201`) |
| PATCH / DELETE | `/grok-bot/team-rules/:id` | Update (at least one field; `404` if missing) or delete (`204`) |
| GET | `/grok-bot/setup-manifests` | List, ordered by `id` |
| PUT / DELETE | `/grok-bot/setup-manifests/:manifestId` | Upsert (up to 100 manifests; `scripts[]` with `id`, `setup`, optional `check`; `409` on concurrent change) or delete (`204`) |

### Errors

| Status | When |
| --- | --- |
| `401` | Bad key, missing `read:*` / `admin:*`, or Grok Bot Admin API not enabled for the team |
| `403` | The write is not available to the team or its plan |
| `404` | A well-formed rule or manifest ID in the path does not exist |
| `409` | A setup manifest changed during the request |
| `400` | Invalid body or ID; empty PATCH; `enabled` on capabilities; unknown group; too many rules or manifests; no owner to attribute a setup manifest |

## Notes

- Authentication: reads need `read:*` or `admin:*`; writes need `admin:*` (a write with a `read:*` key returns `401`). Rate limit 20 requests per minute per team per endpoint (`429` with `Retry-After: 60`). `GET /grok-bot/access`, `/network`, and `/auto-review` return the effective policy on every plan; writes return `403` when the feature isn't available.
- `PATCH /grok-bot/capabilities`: omitted fields stay unchanged; send at least one; `localEgressAllowed` (legacy: `true` sets `member_decides`, `false` sets `always_off`) and `localEgressMode` together return `400`; both return `403` when local egress controls aren't enabled. Writing back `localEgressAllowed: true` for an `always_on` team changes it to `member_decides`; send `localEgressMode` to keep `always_on`. Only Enterprise teams can change the egress mode; under `always_off` the server doesn't send a member's computer the egress policy, except for members of a group whose settings allow local egress routing (treated as `member_decides`). A fine-grained key needs `team.settings.manage` to PATCH, plus `team.security_settings.manage` to set `localExecution`, `localEgressMode`, or `localEgressAllowed` (else `401`).
- `PUT /grok-bot/auto-review`: `403` when Enforce Auto-Review isn't available. Empty `allow` and `block` lists keep stored instructions if the team can't set Auto-Review rules (non-empty lists return `403`). Instructions are trimmed and deduped.
- `PUT /grok-bot/network`: `egressMode`, `allowlist`, and `locked` are required (send `[]` for an empty allowlist); `blockedSites` is Enterprise only (hostnames only, `*.example.com` equals `example.com` and covers every subdomain, at most 50 across the team and groups, can't block sites Grok Bot needs). Blocked sites require `egressMode` `allow_all` and `allowlist` `[]` (a team can allow destinations or block sites, not both; to switch send `"blockedSites": []`). Blocking is best effort, not a security boundary (bare IP requests and WebSearch results still go through) and turns off JavaScript rendering in WebFetch team-wide. Returns `403` on Teams plans.
- `PUT /grok-bot/access` returns `403` when group access isn't available; unknown or malformed IDs, an empty limited list, or group IDs with `all` return `400`.
- Grok Build administration is a separate product from Claude Code administration (anthropic-claude-code-admin) and from OpenCode Console (opencode-console).
- Source: https://docs.grok.com/build/agents-window/account/teams/admin-api (retrieved 2026-12-24)

## Related

- [Admin API: members, audit logs, usage, spend, and billing items](./admin-api.md)
- [Admin API: directory groups and billing groups](./admin-api-groups.md)
- [Organization API: audit logs and Grok Bot computers](./organization-api-audit-bot.md)
