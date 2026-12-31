---
source: https://docs.slack.dev/reference/audit-logs-api/methods-actions-reference
---

# Audit actions: workspace and organization preferences

Action names logged when settings, policies and retention rules change.

## Signature / Usage

```text
https://api.slack.com/audit/v1/logs
```

## Options / Props

| Action | Setting changed |
| --- | --- |
| `auth_policy_created` | Auth policy created |
| `auth_policy_entity_assigned` / `auth_policy_entity_removed` | Auth policy membership |
| `bulk_session_reset_by_admin` | Admin bulk session reset |
| `intune_enabled` / `intune_disabled` | Microsoft Intune MDM |
| `prefs_setting_changed` | A preference updated |
| `slack_connect_guidelines_changed` | Connect guidelines |
| `slack_connect_invite_routing_enabled` / `slack_connect_invite_routing_disabled` | Invite routing |
| `slack_connect_pref_set` / `slack_connect_pref_migrated` / `slack_connect_pref_removed` | Connect preference |
| `pref.agentforce_workspaces_settings_changed` | Agentforce blocked and default workspaces |
| `pref.allow_calls` | Slack Calls |
| `pref.allow_canvas_version_history_changed` | Canvas history restore |
| `pref.allow_huddles_transcriptions_changed` | Huddle transcription |
| `pref.allow_message_deletion` | Message deletion |
| `pref.allow_native_gif_picker` | GIF picker |
| `pref.allow_slack_ai_changed` | Global AI toggle |
| `pref.anomaly_event_response_changed` | Anomaly session-ending and notified admins |
| `pref.app_dir_only` | Marketplace apps only |
| `pref.app_whitelist_enabled` | App allow list |
| `pref.block_download_and_copy_on_untrusted_mobile` | Untrusted mobile download and copy |
| `pref.block_file_download_for_unapproved_ip` | Desktop downloads by IP |
| `pref.can_receive_shared_channels_invites` | Receiving channel-share invites |
| `pref.commands_only_regular` | Slash commands for restricted users |
| `pref.custom_tos` | Custom terms of service |
| `pref.disallow_public_file_urls` | Public file URLs |
| `pref.dnd_enabled` / `pref.dnd_start_hour` / `pref.dnd_end_hour` | Do not disturb |
| `pref.emoji_only_admins` | Emoji administrators |
| `pref.enterprise_default_channels` | Org default channels |
| `pref.enterprise_mobile_device_check` | Mobile device login check |
| `pref.enterprise_search_enabled_changed` | Enterprise search on or off |
| `pref.enterprise_search_connectors_changed` | Connectors or their permissions |
| `pref.enterprise_search_connectors_config_changed` | Connectors or their configuration |
| `pref.enterprise_team_creation_request` | New workspace requested |
| `pref.frontline_access_pause_lockout_message_changed` | Frontline pause message |
| `pref.invites_only_admins` | Invites need admin approval |
| `pref.invite_requests_approval_channel` | Invite approval channel |
| `pre.max_guest_duration` | Max guest days (Enterprise level only) |
| `pref.member_analytics_disabled` | Member analytics |
| `pref.private_channel_analytics_disabled` | Private channel analytics |
| `pref.ml_opt_out` | ML opt-out |
| `pref.mobile_session_duration_changed` | Mobile session duration |
| `pref.session_duration_changed` / `pref.session_duration_type_changed` | Session duration and type |
| `pref.msg_edit_window_mins` | Message edit window |
| `pref.public_channel_retention_changed` | Public channel retention |
| `pref.private_channel_retention_changed` | Private channel retention |
| `pref.dm_retention_changed` | DM retention |
| `pref.file_retention_changed` | File retention |
| `pref.canvas_retention_changed` | Canvas retention |
| `pref.retention_override_changed` | Member retention override |
| `pref.public_record_channel_retention_changed` | Public Salesforce record channel retention |
| `pref.public_record_channel_retention_duration_changed` | Its retention duration |
| `pref.public_record_channel_redaction_duration_changed` | Its redaction duration |
| `pref.private_record_channel_retention_changed` | Private Salesforce record channel retention |
| `pref.private_record_channel_retention_duration_changed` | Its retention duration |
| `pref.private_record_channel_redaction_duration_changed` | Its redaction duration |
| `pref.sign_in_with_slack_disabled` | Sign in with Slack |
| `pref.slack_ai_allowed_search_files_changed` | File types in AI answers |
| `pref.slack_ai_allowed_workspaces_changed` | AI-permitted workspaces |
| `pref.slack_ai_allow_detailed_feedback_changed` | Detailed AI feedback |
| `pref.slack_ai_allow_feedback_changed` | Any AI feedback |
| `pref.slack_ai_allow_file_summaries_changed` | AI file summaries |
| `pref.slack_ai_allow_huddle_notes_changed` | AI huddle notes |
| `pref.slack_ai_allow_translations_changed` | AI translations |
| `pref.slack_ai_allow_recap_changed` | AI recap |
| `pref.slack_ai_allow_workflow_builder_changed` | AI workflow builder |
| `pref.slackbot_responses_disabled` | Slackbot witty responses |
| `pref.slackbot_responses_only_admins` | Who edits those responses |
| `pref.sso_setting_changed` | SSO restriction |
| `pref.stats_only_admins` | Statistics-only admins |
| `pref.two_factor_auth_changed` | 2FA requirement |
| `pref.two_factor_prevent_sms_changed` | SMS for 2FA |
| `pref.uneditable_user_profile_fields` | Read-only profile fields |
| `pref.username_policy` | Username policy |
| `pref.who_can_archive_channels` | Who archives channels |
| `pref.who_can_create_public_channels` / `pref.who_can_create_private_channels` | Who creates channels |
| `pref.who_can_create_delete_user_groups` / `pref.who_can_edit_user_groups` | Who manages user groups |
| `pref.who_can_manage_channel_posting_prefs` | Who manages posting preferences |
| `pref.who_can_manage_ext_shared_channels` | Who manages externally shared channels |
| `pref.who_can_manage_guests` | Who manages guests |
| `pref.who_can_manage_shared_channels` | Who removes users from shared channels |
| `pref.who_can_remove_from_private_channels` | Who removes users from private channels |

Retention values in `details`:

| Value | Meaning |
| --- | --- |
| `RETAIN_ALL` | Keep messages and edit history |
| `RETAIN_MSGS` | Keep messages, no edit history |
| `EXPIRE_ALL` | Delete messages and edit history |
| `EXPIRE_MSGS` | Delete both after a set number of days; `null` means this |

## Notes

- Retention, SSO, two-factor and anomaly response actions record previous and new values in `details`.
- `pre.max_guest_duration` is printed without the `pref.` spelling used elsewhere; possibly a source typo.

## Related

- [Audit Logs API](./audit-logs-api.md)
- [User and org actions](./audit-actions-users-org.md)
