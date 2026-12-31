---
source: https://docs.slack.dev/reference/audit-logs-api/methods-actions-reference
---

# Audit actions: Salesforce, Slack Connect, MCP, workflows

Action names for integration-related audit events, plus Salesforce record outcome fields.

## Signature / Usage

Filter by several actions at once (comma-separated, max 30):

```text
https://api.slack.com/audit/v1/logs?oldest=1521214343&action=file_uploaded,public_channel_created,emoji_added
```

## Options / Props

### Salesforce

| Action | Event |
| --- | --- |
| `external_data_source_updated` | External data source config changed |
| `sales_elevate_members_added` | Sales Elevate access granted |
| `sales_elevate_members_removed` | Sales Elevate access revoked |
| `sales_elevate_notifications_settings_updated` | Notification setting changed |
| `sales_elevate_object_mappings_set` | Object mappings set |
| `sales_elevate_object_mappings_updated` | Object mappings changed |
| `sales_elevate_opportunity_list_settings_updated` | Opportunity list setting changed |
| `sales_elevate_org_connection_added` | Org connection added |
| `sales_elevate_org_connection_removed` | Org connection removed |
| `sales_elevate_sales_admin_activity_config_changed` | Activity config changed |
| `sales_elevate_workflow_updated` | Notification workflow config changed |
| `salesforce_mcp_server_acl_updated` | MCP server access changed |
| `salesforce_mcp_server_config_updated` | MCP server config changed |
| `salesforce_mcp_server_deleted` | MCP server deleted |
| `salesforce_mcp_server_enabled` | Enabled for org |
| `salesforce_mcp_server_disabled` | Disabled for org |
| `salesforce_mcp_server_org_disconnected` | Server disconnected with its Salesforce org |
| `salesforce_mcp_server_org_reconnected` | Server restored with its org |
| `salesforce_mcp_server_workspace_granted` | Workspaces granted access |
| `salesforce_mcp_server_workspace_revoked` | Workspaces lost access |
| `salesforce_mcp_server_tool_acl_updated` | Tool access changed |
| `salesforce_mcp_server_tool_default_updated` | Tool-type default access changed |
| `salesforce_mcp_server_tool_permissions_deleted` | Tool permissions deleted |
| `salesforce_org_upserted` | Org connection added or updated |
| `salesforce_org_deleted` | Org connection removed |
| `salesforce_org_marked_offline` | Salesforce reported org unavailable |
| `salesforce_org_edition_updated` | Recorded edition changed |
| `salesforce_org_admin_config_deleted` | Slack admin settings deleted |
| `salesforce_org_unfurls_config_updated` | Record unfurl settings changed |
| `salesforce_org_lists_inline_edit_config_updated` | Inline edit settings changed |
| `salesforce_org_slackbot_write_permission_updated` | Slackbot write setting changed |
| `salesforce_org_slackbot_rules_updated` | Slackbot record rule changed |
| `salesforce_org_slackbot_rules_grid_join_moved` | On org join, rule level moved unchanged |
| `salesforce_org_slackbot_rules_grid_join_replaced` | On org join, level dropped for existing org rules |
| `salesforce_org_slackbot_rules_grid_join_locked` | Rules couldn't move; Salesforce org locked |
| `salesforce_query_executed` | Query run through Slackbot |
| `salesforce_record_created` | Slackbot create attempt |
| `salesforce_record_updated` | Slackbot update attempt (includes ownership) |
| `salesforce_record_deleted` | Slackbot delete attempt |
| `salesforce_record_transferred` | Owner changed, e.g. change-owner API |

### Seamless Auth

| Action | Event |
| --- | --- |
| `salesforce_access_granted` | User given Salesforce org access |
| `salesforce_access_removed` | Access removed |
| `salesforce_permissions_synced` | Salesforce permissions synced to Slack |

### Slack Connect

| Action | Event |
| --- | --- |
| `connect_dm_invite_generated` | Connect DM invite sent |
| `connect_dm_invite_accepted` | Accepted |
| `connect_dm_invite_ignored` | Link ignored |
| `connect_dm_invite_revoked` | Revoked |
| `external_shared_channel_access_upgraded` | Became a Connect channel |
| `external_shared_channel_connected` | Shared channel connected |
| `external_shared_channel_reconnected` | Shared again after disconnect |
| `external_shared_channel_disconnected` | No longer connected |
| `external_shared_channel_disconnect_and_archived` | Disconnected and archived |
| `external_shared_channel_invite_created` | Invite URL created |
| `external_shared_channel_invite_accepted` | Accepted |
| `external_shared_channel_invite_approved` | Admin approved |
| `external_shared_channel_invite_declined` | Declined |
| `external_shared_channel_invite_expired` | Expired |
| `external_shared_channel_invite_revoked` | Revoked |
| `external_shared_channel_invite_auto_revoked` | Revoked automatically |

### Slack MCP server

One action is logged per successful tool call by an AI app, on behalf of a user.

| Action | Tool did |
| --- | --- |
| `mcp_slack_send_message_tool_called` | Sent message |
| `mcp_slack_schedule_message_tool_called` | Scheduled message |
| `mcp_slack_add_reaction_tool_called` | Added reaction |
| `mcp_slack_get_reactions_tool_called` | Read reactions |
| `mcp_slack_pin_message_tool_called` | Pinned message |
| `mcp_slack_unpin_message_tool_called` | Unpinned message |
| `mcp_slack_list_pins_tool_called` | Listed pins |
| `mcp_slack_create_conversation_tool_called` | Created channel, DM or group DM |
| `mcp_slack_list_channel_members_tool_called` | Listed channel members |
| `mcp_slack_list_user_channels_tool_called` | Listed a user's channels |
| `mcp_slack_read_channel_tool_called` | Read channel |
| `mcp_slack_read_thread_tool_called` | Read thread |
| `mcp_slack_read_user_profile_tool_called` | Read profile |
| `mcp_slack_read_file_tool_called` | Read file |
| `mcp_slack_get_file_upload_url_tool_called` | Started upload |
| `mcp_slack_complete_file_upload_tool_called` | Finished upload |
| `mcp_slack_create_canvas_tool_called` | Created canvas |
| `mcp_slack_read_canvas_tool_called` | Read canvas |
| `mcp_slack_update_canvas_tool_called` | Updated canvas |
| `mcp_slack_create_list_tool_called` | Created list |
| `mcp_slack_read_list_tool_called` | Read list |
| `mcp_slack_update_list_tool_called` | Updated list |
| `mcp_slack_add_list_record_tool_called` | Added list item |
| `mcp_slack_update_list_record_tool_called` | Updated list item |
| `mcp_slack_create_todo_tool_called` | Created to-do |
| `mcp_slack_list_todos_tool_called` | Listed to-dos |
| `mcp_slack_update_todo_tool_called` | Updated to-do |
| `mcp_slack_search_channels_tool_called` | Searched channel content |
| `mcp_slack_search_emojis_tool_called` | Searched custom emoji |
| `mcp_slack_search_public_tool_called` | Searched public content |
| `mcp_slack_search_public_and_private_tool_called` | Searched public and private content |
| `mcp_slack_search_users_tool_called` | Searched users |

### Workflows

| Action | Event |
| --- | --- |
| `workflow_created` | Created |
| `workflow_published` | Published |
| `workflow_unpublished` | Unpublished |
| `workflow_deleted` | Deleted |
| `workflow_app_token_preserved` | Workflows app token preserved |
| `workflow_responses_csv_download` | Responses downloaded as CSV |
| `workflow_v2_published` | v2 workflow published |
| `workflow_trigger_permission_added` | Trigger access granted |
| `workflow_trigger_permission_removed` | Trigger access revoked |
| `workflow_trigger_permission_set` | Trigger permission type set |
| `workflow_trigger_suspicious_keyword` | Suspicious keyword in `MessagePosted` trigger |
| `external_auth_oauth2_token_fetched` | External token fetched |
| `external_auth_oauth2_token_refreshed` | External token refreshed |
| `external_auth_oauth2_token_deleted` | External token deleted |

## Notes

- Slackbot create, update and delete entries log attempts and may cover many records. Read `details.status` and `details.record_ids` to confirm changes; do not count entries as successes.

| `details.status` | Meaning |
| --- | --- |
| `success` | All records confirmed committed |
| `partial` | Some committed; others failed or unknown |
| `failed` | Nothing committed; rejected or not sent |
| `unknown` | Nothing confirmed; changes may exist |

- Unsent requests use `details.error_code` `REQUEST_NOT_SENT`. `details.record_count` counts attempted records.
- Slackbot ownership changes: check `salesforce_record_updated` with confirmed `OwnerId` writes in `details.field_values`. The change-owner API emits `salesforce_record_transferred` per record with `details.record_id` and `details.new_owner_id`.

## Related

- [Audit Logs API](./audit-logs-api.md)
- [App and content actions](./audit-actions-apps-content.md)
