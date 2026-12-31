---
source: https://docs.slack.dev/reference/audit-logs-api/methods-actions-reference
---

# Audit actions: users, user groups, organization

Action names for account, group and workspace or organization events.

## Signature / Usage

```text
https://api.slack.com/audit/v1/logs?oldest=1521214343&action=user_login&actor=W123AB456
```

## Options / Props

### User

| Action | Event |
| --- | --- |
| `anomaly` | Anomalous behaviour detected |
| `user_created` | Member created |
| `user_deactivated` | Member deactivated |
| `user_reactivated` | Member reactivated |
| `user_joined_workspace` | Joined workspace |
| `user_login` | Logged in |
| `user_login_failed` | Login failed |
| `user_logout` | Logged out |
| `user_logout_compromised` | Logged out: compromised device |
| `user_logout_non_compliant_mobile_app_version` | Logged out: old mobile app |
| `user_force_upgrade_non_compliant_mobile_app_version` | Forced mobile upgrade |
| `user_password_reset_requested` | Reset requested |
| `user_password_reset_slack_security` | Slack Security reset (`USLACKSECURITY`) |
| `user_session_invalidated` | Session invalidated |
| `user_session_reset_by_admin` | Admin reset session |
| `user_sessions_reset_by_anomaly_event_response` | Anomaly response reset sessions |
| `user_session_settings_changed` | Session settings changed |
| `user_email_updated` | Email changed |
| `user_username_updated` | Handle changed |
| `user_profile_updated` | Name, display name, pronouns, title or image changed |
| `user_profile_deleted` | Profile data deleted |
| `user_passkey_created` | Passkey registered |
| `user_passkey_name_edited` | Passkey renamed |
| `user_passkey_removed` | Own passkey removed |
| `user_passkey_removed_by_admin` | Admin removed passkeys |
| `user_passkeys_bulk_removed_by_admin` | Admin removed passkeys workspace or org wide |
| `user_passkeys_removed_grid_migration` | Removed during org migration (`USLACKUSER` actor) |
| `user_passkeys_removed_sso_required` | Removed because SSO became required |
| `frontline_created` | Frontline worker created |
| `frontline_deactivated` | Deactivated |
| `frontline_reactivated` | Reactivated |
| `frontline_access_paused` | Access paused |
| `frontline_access_resumed` | Access resumed |
| `frontline_fallback_email_updated` | Fallback email changed |
| `guest_created` | Guest created |
| `guest_joined_workspace` | Guest joined workspace |
| `guest_deactivated` | Guest deactivated |
| `guest_reactivated` | Guest reactivated |
| `guest_expiration_set` | Expiry set |
| `guest_expiration_cleared` | Expiry cleared before it arrived |
| `guest_expired` | Deactivated at expiry |
| `role_change_to_user` | Made regular member |
| `role_change_to_admin` | Made admin |
| `role_change_to_owner` | Made owner |
| `role_change_to_guest` | Made multi- or single-channel guest |
| `role_change_to_frontline` | Made frontline worker |
| `role_change_from_frontline` | Frontline made member or guest |
| `role_created` | Custom admin role created |
| `role_assigned` | Role assigned |
| `role_removed` | Role unassigned |
| `permissions_assigned` | Permission assigned |
| `permissions_removed` | Permission removed |
| `owner_transferred` | Owner transferred |
| `custom_tos_accepted` | Custom terms accepted |
| `custom_tos_link_clicked` | Custom terms viewed |
| `app_agentforce_execute_slack_action` | Member had agent run a Slack action |
| `app_flows_execute_slack_action` | Salesforce Flow ran a Slack action |

Admin passkey removals carry `details.session_invalidation` (`succeeded` or `unconfirmed`); the single-admin action may add `invalidated_session_count` if sign-out was confirmed.

### User groups

| Action | Event |
| --- | --- |
| `default_channel_added_to_usergroup` | Default channel added |
| `default_channel_removed_from_usergroup` | Default channel removed |
| `role_added_to_usergroup` | Role added |
| `role_modified_on_usergroup` | Group role updated |
| `role_removed_from_usergroup` | Role removed |
| `user_added_to_usergroup` | User added |
| `user_removed_from_usergroup` | User removed |
| `usergroup_add_to_team_enqueued` | Add-to-team queued |
| `usergroup_added_to_team` | Added to team |
| `usergroup_remove_from_team_enqueued` | Removal queued |
| `usergroup_removed_from_team` | Removed from team |
| `usergroup_update_enqueued` | Update queued |
| `usergroup_updated` | Updated |

### Workspace or organization

| Action | Event |
| --- | --- |
| `approved_orgs_added` / `approved_orgs_removed` | Approved organizations list changed |
| `barrier_created` / `barrier_updated` / `barrier_deleted` | Information barrier changes |
| `billing_address_added` | Billing address added (TOS time in `details`) |
| `channels_export_started` / `channels_export_completed` | Channel export |
| `channels_export_downloaded` / `channels_export_deleted` | Channel export file |
| `cli_login` | Slack CLI login |
| `code_channels_github_installation_approved` | GitHub app approved for code channels |
| `code_channels_github_installation_denied` | GitHub app denied |
| `corporate_exports_approved` | Corporate export approved |
| `corporate_exports_enabled` | Corporate export enabled |
| `domain_created` / `domain_verified` / `domain_deleted` | Domain changes |
| `emoji_added` / `emoji_removed` | Emoji name in `details` |
| `emoji_aliased` | Alias in `details` |
| `emoji_renamed` | Old and new names in `details` |
| `idp_configuration_added` / `idp_configuration_deleted` | IdP config |
| `idp_prod_configuration_updated` / `idp_test_configuration_updated` | IdP production or testing config |
| `manual_export_started` / `manual_export_completed` | Standard or corporate export |
| `manual_export_downloaded` / `manual_export_deleted` | Export file |
| `manual_user_export_started` / `manual_user_export_completed` | User export |
| `manual_user_export_downloaded` / `manual_user_export_deleted` | User export file |
| `scheduled_export_started` / `scheduled_export_completed` | Scheduled export |
| `scheduled_export_downloaded` / `scheduled_export_deleted` | Scheduled export file |
| `message_flagged` / `message_moderated` | Message flagged or moderated |
| `message_tombstoned` / `message_restored` | Tombstoned or restored |
| `migration_scheduled` / `migration_completed` | Migration |
| `migration_dms_mpdms_completed` | DM and MPDM migration done |
| `organization_accepted_migration` / `organization_declined_migration` | Org Owner answered workspace invitation |
| `workspace_accepted_migration` / `workspace_declined_migration` | Workspace admin answered org invitation |
| `organization_created` / `organization_deleted` / `organization_renamed` | Org lifecycle |
| `organization_domain_changed` | Org domain changed |
| `organization_public_url_updated` | Public URL changed |
| `organization_verified` / `organization_unverified` | Verified badge state |
| `workspace_created` / `workspace_deleted` | Workspace in org |
| `team_authorized_ip_range_set` | IP ranges for desktop download blocking set |
| `team_unsupported_versions_start_success` / `team_unsupported_versions_start_failure` | Unsupported Versions report request |
| `team_unsupported_versions_job_start` / `team_unsupported_versions_job_end` | Report job |
| `thread_replies_enabled` / `thread_replies_disabled` | Thread replies toggled |
| `audit_logs_records_searched` | Audit log search on org dashboard |
| `audit_logs_export_csv_started` / `audit_logs_export_json_started` | Audit log export |

## Notes

- `guest_created` is listed under both channel and user actions.

## Related

- [Audit Logs API](./audit-logs-api.md)
- [Preference actions](./audit-actions-preferences.md)
