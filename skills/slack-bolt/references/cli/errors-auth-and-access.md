---
source: https://docs.slack.dev/tools/slack-cli/reference/errors
---

# CLI errors: authentication, permissions, teams, sandboxes

Error codes raised for login, approval, access and sandbox problems.

## Signature / Usage

Commands the remediations point to:

```shell
slack login
slack logout
slack sandbox signup
slack sandbox list
```

## Options / Props

| Code | Meaning | Fix |
| --- | --- | --- |
| `access_denied` | No permission for the resource | Ask a Slack admin |
| `already_logged_out` | Already logged out | — |
| `auth_prod_token_not_found` | No usable Slack API token | Log in to a slack.com team with `slack login` |
| `auth_timeout_error` | Authorization not received in time | Paste the command in Slack and accept permissions |
| `auth_token_error` | No token from the active session | — |
| `auth_verification_error` | Authorization could not be verified | — |
| `credentials_not_found` | No auth for this team | `slack login` |
| `invalid_auth` | Authorization invalid, expired or insufficient | `slack login` again |
| `invalid_challenge` | Wrong or expired challenge code | Restart with `slack login` and paste the new code |
| `missing_challenge` | Challenge code not supplied | — |
| `missing_scope` | Login is outdated | `slack logout`, then `slack login` |
| `not_authed` | Not logged in or session expired | `slack login` |
| `not_bearer_token` | Wrong token type | — |
| `invalid_token` | Token not valid | — |
| `invalid_refresh_token` | Refresh token invalid | — |
| `token_expired` | Access token expired | `slack login` |
| `token_revoked` | Token already revoked | `slack login` |
| `token_rotation_error` | Token rotation failed | `slack login` |
| `cannot_revoke_org_bot_token` | Org-level bot tokens cannot be revoked | — |
| `slack_auth_error` | Not logged in or app not installed | `slack login`, `slack install` |
| `missing_scopes` | Trigger type needs more scopes | — |
| `invalid_scopes` | Some scopes do not exist | — |
| `restricted_scopes` | Not allowed to install with these scopes (admin or audit scopes, Slack Connect `conversations.connect:manage` / `:write`) | Ask an admin or owner, or remove the scopes |
| `scopes_exceed_app_config` | Requested scopes exceed app configuration | — |
| `no_permission` | Not a collaborator or lacking permission | Ask the app owner to add you |
| `user_cannot_manage_app` | Not allowed to install the app | Ask an App Manager |
| `installation_denied` | Install request denied | Ask an App Manager |
| `installation_failed` | Install failed | — |
| `installation_required` | Action needs an installed app | `slack install` |
| `app_approval_request_denied` | Install currently denied | Ask an admin, or re-request with other scopes and domains |
| `app_approval_request_eligible` | Admin review needed before install | — |
| `app_approval_request_pending` | Approval requested, awaiting review | Ask an admin |
| `already_resolved` | App already has a resolution | — |
| `comment_required` | Admin wants a reason for approval | — |
| `app_dir_only_fail` | App neither in the directory nor created on this team; cannot be requested | — |
| `request_id_or_app_id_is_required` | Need `request_id` or `app_id` | — |
| `too_many_ids_provided` | Give only one of `app_id` or `request_id` | — |
| `invalid_request_id` | Bad `request_id` | — |
| `no_pending_request` | No pending request found | — |
| `user_already_requested` | A request is already pending | — |
| `user_id_is_required` | `user_id` needed to cancel an `app_id` request | — |
| `failed_for_some_requests` | Not every request was cancelled | — |
| `is_restricted` | Restricted users cannot request | — |
| `connector_approval_required` | Connector needs admin approval | Request it from an admin |
| `connector_approval_pending` | Connector approval under review | Ask your admin for status |
| `connector_denied` | Admin denied the connector | Ask your admin |
| `connector_not_installed` | Connector not installed | Request installation |
| `cannot_abandon_app` | Last owner cannot be removed | — |
| `cannot_add_owner` | User cannot be made owner | — |
| `cannot_count_owners` | Collaborators could not be retrieved | — |
| `cannot_list_collaborators` | Not allowed to list collaborators | — |
| `cannot_list_owners` | Not allowed to list owners | — |
| `cannot_remove_collaborators` | Not allowed to remove collaborators | — |
| `cannot_remove_owner` | User cannot be removed | — |
| `failed_adding_collaborator` | Collaborator record not written | — |
| `user_already_owner` | Already an owner | — |
| `user_not_found` | User not found | — |
| `missing_user` | `user` not found | — |
| `invalid_user_id` | Bad `user_id` | — |
| `user_removed_from_team` | User removed from team | — |
| `failed_to_get_user` | Installing user not found | — |
| `enterprise_not_found` | Enterprise not found | — |
| `fail_to_get_teams_for_restricted_user` | Teams unavailable for restricted user | — |
| `feature_not_enabled` | Feature off for the team | Ask an admin |
| `forbidden_team` | Team may not use this API | — |
| `free_team_not_allowed` | Free workspaces lack workflows and functions | Upgrade the plan |
| `restricted_plan_level` | Plan lacks the feature | — |
| `service_limits_exceeded` | Free team hit the 10 app limit | Upgrade the plan |
| `over_resource_limit` | Too many Run On Slack functions or datastores | — |
| `restricted_action` | Action not allowed for a team | Check each team belongs to your organization |
| `org_grant_exists` | A different org workspace grant exists | — |
| `org_not_connected` | A listed organization is not connected | — |
| `org_not_found` | A listed organization was not found | — |
| `connected_org_denied` | Admin disallows connected orgs as named entities | — |
| `connected_team_denied` | Admin disallows connected teams as named entities | — |
| `shared_channel_denied` | Admin disallows shared channels as named entities | — |
| `team_access_not_granted` | Granting team access failed | — |
| `team_flag_required` | `--team` needed | Pass `--team` with a domain or ID |
| `team_list_error` | Team list unavailable | — |
| `team_not_connected` | A listed team is not connected by the org | — |
| `team_not_found` | Team not found | — |
| `team_not_on_enterprise` | Domain lookup needs an enterprise team | — |
| `team_quota_exceeded` | Team request quota exceeded | — |
| `at_active_sandbox_limit` | Active sandbox limit reached | — |
| `domain_long` | Sandbox name or domain too long | — |
| `domain_taken` | Domain already claimed | — |
| `email_already_in_use` | Account exists for this email | `slack sandbox create` |
| `invalid_archive_ttl` | Bad TTL | `1d` to `6mo` using d, w, mo |
| `invalid_sandbox_team_id` | Bad sandbox team ID | `slack sandbox list` |
| `invalid_template_id` | Bad sandbox template | — |
| `sandbox_not_found` | Sandbox not found | — |
| `tos_not_accepted` | Current terms not accepted | `slack sandbox signup` |

## Related

- [App and project errors](./errors-apps-and-project.md)
- [Trigger and platform errors](./errors-triggers-and-platform.md)
- [authorization](./authorization.md)
