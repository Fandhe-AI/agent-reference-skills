---
source: https://docs.slack.dev/reference/audit-logs-api/methods-actions-reference
---

# Audit actions: AI, apps, canvases, channels, files, lists

Action names for the `action` filter of `GET /audit/v1/logs`, by entity area.

## Signature / Usage

Slackbot actions taken for a user carry extra context:

```text
action: canvas_edited
...
acting_agent: Slackbot
agent_message:
  channel_id: D0123ABC456
  message_ts: "1772835937.732289"
  thread_ts: "1772828335.812309"
```

## Options / Props

### AI in Slack

| Action | Event |
| --- | --- |
| `huddle_transcription_started` | Transcription started |
| `huddle_transcription_paused` | Transcription paused |
| `huddle_transcription_resumed` | Transcription resumed |
| `huddle_transcription_cancelled` | Transcription cancelled |
| `huddle_transcription_start_notification` | User told transcription began |
| `slack_ai_api_tool_called` | AI app called an API method for a user |
| `slack_ai_calendar_create` | AI app created a calendar event |
| `slack_ai_calendar_read` | AI app read a calendar |
| `slack_ai_canvas_content_generated` | AI canvas content |
| `slack_ai_content_safety_hard_block` | Safety guardrail blocked request or response |
| `slack_ai_file_summary_generated` | File summary created |
| `slack_ai_file_summary_deleted` | File summary deleted |
| `slack_ai_file_summary_translation_generated` | File summary translated |
| `slack_ai_huddle_notes_generated` | Huddle notes generated |
| `slack_ai_message_explanation_generated` | Message explained |
| `slack_ai_message_translation_generated` | Message translated |
| `slack_ai_permissions_reset` | AI permissions back to default |
| `slack_ai_skill_invoked` | AI skill run |
| `slack_ai_skill_metadata_updated` | AI skill metadata changed |
| `slack_ai_suggested_todo_generated` | Todo suggested |
| `slack_ai_suggested_todo_regenerated` | Todo suggested again |
| `slack_ai_suggested_todo_dismissed` | Todo dismissed |
| `slack_ai_summary_requested` | Summary requested |
| `slackbot_ai_canvas_approval_bypassed` | Canvas update skipped approval preview |

### App

| Action | Event |
| --- | --- |
| `agentforce_agent_actions_updated` | Agent actions updated |
| `agentforce_agent_activated` | Agent activated |
| `agentforce_agent_deactivated` | Agent deactivated |
| `agentforce_agent_metadata_updated` | Agent metadata updated |
| `agentforce_agent_slack_connection_added` | Agent connected to Slack |
| `agentforce_agent_slack_connection_removed` | Agent disconnected from Slack |
| `agentforce_agent_slack_deleted` | Agent deleted from Slack |
| `app_agentforce_session_created_from_prompt_link` | Chat started from prompt link |
| `app_agentforce_shareable_prompt_created` | Prompt link created |
| `app_allowlist_rule_created` | Approval automation rule created |
| `app_allowlist_rule_activated` | Rule turned on |
| `app_allowlist_rule_updated` | Rule changed |
| `app_allowlist_rule_matched` | Install or request matched a rule |
| `app_approved` | Approved, not yet installed |
| `app_restricted` | Restricted from install |
| `app_collaborator_added` | Collaborator added |
| `app_deleted` | App deleted |
| `app_deployed` | Deployed to Slack |
| `app_dwa_domain_added` | Domain-wide auth domain enabled |
| `app_dwa_domain_removed` | Domain-wide auth domain disabled |
| `app_installed` | Installed or custom integration re-enabled |
| `app_uninstalled` | Uninstalled |
| `app_manifest_created` | Manifest created (before install) |
| `app_manifest_updated` | Manifest updated (before install) |
| `app_scopes_expanded` | More scopes granted |
| `app_removed_from_whitelist` | Removed from allowed list |
| `app_resources_added` | Workspace app got resource access |
| `app_resources_granted` | Resource granted |
| `app_token_preserved` | Token kept instead of revoked |
| `app_variable_added` | Env variable added or changed |
| `app_variable_removed` | Env variable removed |
| `bot_token_downgraded` | Bot token made non-granular |
| `bot_token_upgraded` | Bot token made granular |
| `child_app_manifest_created` | Manager app created child manifest |
| `child_app_manifest_updated` | Child manifest updated |
| `child_app_manifest_deleted` | Child manifest deleted |
| `child_app_manifest_exported` | Child manifest exported |
| `org_app_future_workspace_install_enabled` | Auto-install to future workspaces on |
| `org_app_future_workspace_install_disabled` | Auto-install to future workspaces off |
| `org_app_upgraded_to_org_install` | Became org install |
| `org_app_workspace_added` | Added to workspace |
| `org_app_workspace_removed` | Removed from workspace |

### Canvas

| Action | Event |
| --- | --- |
| `canvas_access_added` | Access granted |
| `canvas_access_revoked` | Access revoked |
| `canvas_access_upgraded` | Channel access upgraded |
| `canvas_access_downgraded` | Channel access downgraded |
| `canvas_converted_to_standalone` | Channel canvas made standalone by Slack |
| `canvas_converted_to_template` | Made a template |
| `canvas_template_reverted` | Template back to canvas |
| `canvas_template_used` | Template used |
| `canvas_created` | Created |
| `canvas_deleted` | Deleted |
| `canvas_downloaded` | Downloaded by private link |
| `canvas_edited` | Edited |
| `canvas_linksharing_enabled` | Link sharing view or edit |
| `canvas_linksharing_disabled` | Link sharing restricted |
| `canvas_merged` | Merged from another canvas |
| `canvas_opened` | Opened |
| `canvas_ownership_transferred` | New owner |
| `canvas_restored` | Restored |
| `canvas_shared` | Shared to channel or DM |
| `canvas_unshared` | Unshared |
| `canvas_tombstoned` | Tombstoned |

### Channel

| Action | Event |
| --- | --- |
| `channel_can_huddle_pref_changed_from_org_level` | Huddle permission changed (management tool) |
| `channel_enable_at_channel_pref_changed_from_org_level` | Channel-mention permission changed |
| `channel_enable_at_here_pref_changed_from_org_level` | Here-mention permission changed |
| `channel_huddle_properties_updated` | Huddle properties changed |
| `channel_membership_limit_changed_from_org_level` | Membership limit changed |
| `channel_posting_pref_changed_from_org_level` | Posting permission changed (management tool) |
| `channel_posting_permissions_updated` | Posting permissions changed (modal) |
| `channel_email_address_created` | Forwarding address created |
| `channel_email_address_deleted` | Forwarding address deleted |
| `channel_moved` | Moved to another workspace |
| `channel_renamed` | Renamed |
| `channel_retention_changed` | Retention policy changed |
| `channel_tab_added` | Tab added |
| `channel_tab_removed` | Tab removed |
| `channel_workspaces_updated` | Multi-workspace scope changed |
| `dm_user_added` | User added to existing DM |
| `featured_workflow_added` | Featured workflow added |
| `featured_workflow_removed` | Featured workflow removed |
| `group_converted_to_channel` | Group became channel |
| `mpim_converted_to_private` | MPDM became private channel |
| `guest_channel_join` | Guest joined (carries `team`) |
| `guest_channel_leave` | Guest left (carries `team`) |
| `guest_created` | Guest invited to channel (carries `team`) |
| `public_channel_created` / `private_channel_created` | Channel created |
| `public_channel_archive` / `private_channel_archive` | Archived |
| `public_channel_unarchive` / `private_channel_unarchive` | Unarchived |
| `public_channel_deleted` / `private_channel_deleted` | Deleted |
| `public_channel_converted_to_private` | Public to private |
| `private_channel_converted_to_public` | Private to public |
| `public_channel_preview` | Non-member viewed public channel |
| `private_message_forwarded` | Message from a DM or private channel forwarded or shared by link |
| `service_owner_transferred` | Service owner moved at primary owner's request |
| `user_channel_join` | User joined; inviter in `details` and `context` |
| `user_channel_leave` | User left (carries `team`) |

### Enterprise Key Management

| Action | Event |
| --- | --- |
| `ekm_enrolled` | Workspace enrolled in EKM |
| `ekm_unenrolled` | Unenrolled |
| `ekm_key_added` | Key added |
| `ekm_key_removed` | Key removed |
| `ekm_clear_cache_set` | Revocation set new cache TTL |
| `ekm_logging_config_set` | Logging settings changed |
| `ekm_slackbot_enroll_notification_sent` | Enrollment notice |
| `ekm_slackbot_unenroll_notification_sent` | Unenrollment notice |
| `ekm_slackbot_logging_notification_sent` | Logging change notice |
| `ekm_slackbot_rekey_notification_sent` | Rekey notice |

### Enterprise Search, huddles

| Action | Event |
| --- | --- |
| `enterprise_search_email_attachment_downloaded` | Attachment downloaded; entity `work_object_record` |
| `huddle_started` | Huddle started |
| `huddle_ended` | Huddle ended |
| `huddle_knock_accepted` | Join request accepted |
| `huddle_participant_joined` | Participant joined |
| `huddle_participant_left` | Participant left |
| `huddle_participant_dropped` | Participant dropped |
| `huddle_screenshare_on` | Screen share started |
| `huddle_screenshare_off` | Screen share stopped |

The attachment action's `details` hold `connector` (`google_mail` or `microsoft_outlook`) and `size_bytes`.

### Files, functions, legal holds

| Action | Event |
| --- | --- |
| `file_uploaded` | Uploaded |
| `file_downloaded` | Downloaded or viewed |
| `file_download_blocked` | Download blocked |
| `file_deleted` | Deleted |
| `file_shared` | Shared to another channel |
| `file_malicious_content_detected` | Malware found |
| `file_public_link_created` | Public link created |
| `file_public_link_revoked` | Public link revoked |
| `function_distribution_permission_added` | Function permission added |
| `function_distribution_permission_removed` | Function permission removed |
| `function_distribution_permission_set` | Function permission set |
| `legal_hold_policy_created` | Hold created |
| `legal_hold_policy_updated` | Hold updated |
| `legal_hold_policy_released` | Hold released |
| `legal_hold_policy_reactivated` | Hold reactivated |
| `legal_hold_policy_entities_added` | Entities added |
| `legal_hold_policy_entities_deleted` | Entities deleted |
| `legal_hold_policy_exclusion_added` | Exclusion added |
| `legal_hold_policy_exclusion_deleted` | Exclusion deleted |

### Lists

| Action | Event |
| --- | --- |
| `list_access_added` | Access granted |
| `list_access_revoked` | Access revoked |
| `list_access_upgraded` | Access upgraded |
| `list_access_downgraded` | Access downgraded |
| `list_cell_updated` | Cell edited |
| `list_column_created` | Source says "column was edited" |
| `list_column_updated` | Column renamed or retyped |
| `list_column_deleted` | Column deleted |
| `list_column_reverted` | Column change reverted |
| `list_created` | List created |
| `list_deleted` | List deleted |
| `list_restored` | List restored |
| `list_tombstoned` | Tombstoned |
| `list_opened` | Opened |
| `list_shared` | Shared to channel or DM |
| `list_downloaded` | Downloaded by private link |
| `list_converted_to_template` | Made a template |
| `list_template_reverted` | Template back to list |
| `list_default_view_updated` | Default view changed |
| `list_description_updated` | Description changed |
| `list_title_updated` | Title changed |
| `list_icon_updated` | Title emoji changed |
| `list_linksharing_enabled` | Link sharing on |
| `list_linksharing_disabled` | Link sharing restricted |
| `list_ownership_transferred` | New owner |
| `list_row_created` | Row added or duplicated |
| `list_row_updated` | Row dragged to new position |
| `list_row_deleted` | Row deleted |
| `list_rows_deleted` | Several rows deleted |
| `list_view_created` | View created |
| `list_view_updated` | View filtered, sorted, grouped, renamed or reordered |
| `list_view_deleted` | View deleted |

### Native DLP and Quip migration

| Action | Event |
| --- | --- |
| `native_dlp_rule_created` | DLP rule created |
| `native_dlp_rule_deactivated` | Rule deactivated |
| `native_dlp_rule_reactivated` | Rule reactivated |
| `native_dlp_rule_action_applied` | Rule triggered |
| `native_dlp_violation_deleted` | Source says "Rule deleted" |
| `quip_migration_org_mapping_added` | Quip company connected |
| `quip_migration_org_mapping_updated` | Connection updated |
| `quip_migration_org_mapping_removed` | Connection removed |
| `quip_migration_user_mapping_added` | Quip user matched by email |
| `quip_migration_user_mapping_removed` | User match removed |
| `canvas_quip_document_cloned` | Quip document converted to canvas |
| `canvas_quip_migration_undone` | Conversion undone, canvas deleted |

## Related

- [Audit Logs API](./audit-logs-api.md)
- [Integration actions](./audit-actions-integrations.md)
- [User and org actions](./audit-actions-users-org.md)
