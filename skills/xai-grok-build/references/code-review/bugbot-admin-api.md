---
source: https://docs.grok.com/build/agents-window/bugbot
---

# Bugbot Admin Configuration API

Team admins can use the Bugbot Admin API to manage repositories and control which users can use Bugbot, for example to automate repository management or integrate user provisioning with internal tools.

## Signature / Usage

```bash
Authorization: Bearer $API_KEY
```

Enable or disable a repository:

```bash
curl -X POST https://api.cursor.com/bugbot/repo/update \
  -H "Authorization: Bearer $API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "repoUrl": "https://github.com/your-org/your-repo",
    "enabled": true,
    "manualTriggerOnly": false
  }'
```

List repositories:

```bash
curl https://api.cursor.com/bugbot/repos \
  -H "Authorization: Bearer $API_KEY"
```

Add or remove a user:

```bash
curl -X POST https://api.cursor.com/bugbot/user/update \
  -H "Authorization: Bearer $API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "username": "octocat",
    "allow": true
  }'
```

Response:

```json
{
  "outcome": "success",
  "message": "Updated team-level allowlist for @octocat",
  "updatedTeamSettings": true,
  "updatedInstallations": 0
}
```

Provisioning examples:

```bash
curl -X POST https://api.cursor.com/bugbot/user/update \
  -H "Authorization: Bearer $API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"username": "employee-scm-username", "allow": true}'
```

```bash
curl -X POST https://api.cursor.com/bugbot/user/update \
  -H "Authorization: Bearer $API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"username": "employee-scm-username", "allow": false}'
```

## Options / Props

### `/bugbot/repo/update` parameters

| Name | Type | Description |
| :--- | :--- | :---------- |
| `repoUrl` | string (required) | The full URL of the repository. |
| `enabled` | boolean (required) | `true` to enable Bugbot, `false` to disable it. |
| `manualTriggerOnly` | boolean (optional) | When `true`, Bugbot won't run automatically on PR updates for this repository. Manual triggers, such as commenting `cursor review` or `bugbot run`, still work. Bugbot also stops learning rules automatically when a pull request in this repository is merged or closed. |

### `/bugbot/user/update` parameters

| Name | Type | Description |
| :--- | :--- | :---------- |
| `username` | string (required) | The GitHub, GitLab, or Bitbucket username (case-insensitive). |
| `allow` | boolean (required) | Whether to grant or revoke access. |

### Effect of `allow` by mode

| Mode | `allow: true` | `allow: false` |
| --- | --- | --- |
| Allowlist | Adds user to list (can use Bugbot) | Removes user from list (cannot use Bugbot) |
| Blocklist | Removes user from blocklist (can use Bugbot) | Adds user to blocklist (cannot use Bugbot) |

## Notes

- All endpoints require a team Admin API Key passed as a Bearer token. To create one: visit API Keys in the Grok Dashboard (https://grok.com/dashboard/api-keys), click **New API Key**, and save the key. All endpoints are rate-limited to 60 requests per minute per team.
- The Automations UI may take a moment to reflect changes made through the API due to caching. The API response shows the current state in the database.
- For Azure DevOps repositories, turn Bugbot on or off in Bugbot in Automations. `/bugbot/repo/update` returns `400` for repository URLs on `dev.azure.com` or `*.visualstudio.com`.
- `/bugbot/repos` response includes each repository's enabled status, manual-only setting, and timestamps.
- Prerequisite for `/bugbot/user/update`: enable an allowlist or blocklist mode in your team Bugbot settings. Allowlist mode ("Only...") lets only listed users use Bugbot; blocklist mode ("Everyone but...") lets all users except those listed. If neither mode is enabled, the API returns an error.
- The allowlist is stored at the team level and applies across all GitHub, GitLab, and Bitbucket installations owned by that team. Usernames are normalized to lowercase.
- Example use: connect the API to an internal access-request portal; add an employee when access is requested and remove them when they leave or lose access.
- Grok Build only; unrelated to Claude Code or OpenAI Codex admin APIs.
- Source: https://docs.grok.com/build/agents-window/bugbot (retrieved 2026-12-07)

## Related

- [bugbot-api.md](./bugbot-api.md)
- [bugbot-configuration.md](./bugbot-configuration.md)
