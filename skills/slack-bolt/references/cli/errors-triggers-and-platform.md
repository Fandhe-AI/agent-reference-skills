---
source: https://docs.slack.dev/tools/slack-cli/reference/errors
---

# CLI errors: triggers, workflows, datastores, channels, uploads

Error codes from platform features.

## Signature / Usage

Commands the remediations point to:

```shell
slack datastore --help
```

## Options / Props

| Code | Meaning | Fix |
| --- | --- | --- |
| `trigger_create_error` | Trigger not created | — |
| `trigger_delete_error` | Trigger not deleted | — |
| `trigger_update_error` | Trigger not updated | — |
| `trigger_does_not_exist` / `trigger_not_found` | Trigger not found | — |
| `no_triggers` | App has no triggers | — |
| `invalid_trigger` | Invalid trigger in project | — |
| `invalid_trigger_access` | Access limited to 10 users | — |
| `invalid_trigger_config` | Object fails the type schema | — |
| `invalid_trigger_event_type` | Event type not allowed | — |
| `invalid_trigger_inputs` | Required inputs not passed | — |
| `invalid_trigger_type` | Unknown trigger type | — |
| `invalid_interactive_trigger_inputs` | Input type unsupported by link trigger | — |
| `too_many_named_entities` | Too many named entities in permissions | — |
| `no_valid_named_entities` | No named entity was valid | — |
| `invalid_permission_type` | Set `named_entities` before managing users | — |
| `invalid_distribution_type` | Function needs `named_entities` before adding users | — |
| `customizable_input_missing_matching_workflow_input` | Input must match a workflow input name | — |
| `customizable_input_unsupported_type` | Only `UserID`, `ChannelId`, `String` | — |
| `customizable_inputs_not_allowed_on_optional_inputs` | Must map to required inputs | — |
| `customizable_inputs_only_allowed_on_link_triggers` | Link triggers only | — |
| `invalid_arguments_customizable_inputs` | Customizable input cannot be hidden, locked or preset | — |
| `too_many_customizable_inputs` | At most 10 | — |
| `missing_value` | Input lacks `value` | Give it, or set `customizable: true` |
| `parameter_validation_failed` | Inputs fail function parameters | See the API response |
| `missing_function_identifier` | Workflow reference not resolved | — |
| `function_not_found` | Function not found | — |
| `function_belongs_to_another_app` | `function_id` belongs elsewhere | — |
| `unknown_function_id` | `function_id` not found | — |
| `workflow_not_found` | Workflow not found | — |
| `unknown_workflow_id` | `workflow_id` not found for app | — |
| `invalid_workflow_id` | Bad workflow ID | — |
| `invalid_workflow_app_id` | Bad or missing `workflow_app_id` | — |
| `missing_app_id` | `workflow_app_id` must be given when updating by workflow reference | — |
| `invalid_webhook_config` | Use only one of `schema` or `schema_ref` | — |
| `invalid_webhook_schema_ref` | Cannot parse schema ref | — |
| `unknown_webhook_schema_ref` | No type for schema ref | — |
| `datastore_error` | Datastore access failed | — |
| `datastore_missing_primary_key` | Primary key missing | — |
| `datastore_not_found` | Datastore not found | — |
| `invalid_datastore` | Invalid datastore in project | — |
| `invalid_datastore_expression` | Invalid expression | Quoted valid JSON; see `slack datastore --help` |
| `failed_datastore_operation` | Datastore infrastructure failed | Retry, then contact support |
| `invalid_cursor` | `cursor` invalid or stale | — |
| `not_found` | Row not found | — |
| `context_value_not_found` | Context value not found | — |
| `provider_not_found` | Invalid `provider_key` | — |
| `no_token_found` | No tokens to delete | — |
| `unable_to_delete` | Token deletion failed | — |
| `invalid_resource_id` | Bad `resource_id` | — |
| `invalid_resource_type` | Bad `resource_type` | — |
| `bot_invite_required` | App not in the channel | Join the channel, invite the app, retry |
| `channel_not_found` | Channel not found | Add the app to the channel |
| `invalid_channel_id` | Channel missing or inaccessible | Check team and permissions |
| `socket_connection_error` | WebSocket connection failed | — |
| `streaming_activity_logs_error` | Activity log streaming failed | — |
| `failed_to_save_extension_logs` | Logs not saved | — |
| `no_file` | Bundle upload failed | Retry |
| `file_rejected` | S3 file not acceptable | — |
| `unable_to_open_file` | File upload error | — |
| `unknown_file_type` | Must be `application/zip` | — |
| `unsupported_file_name` | Unsupported file name | — |

## Related

- [Auth errors](./errors-auth-and-access.md)
- [App and project errors](./errors-apps-and-project.md)
- [trigger](./trigger.md)
