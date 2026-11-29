---
source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/cloud-logging-field-definitions
---

# Agent Assist Cloud Logging field definitions

After you enable Cloud Audit Logs, the Google Cloud console Logs Explorer records the contents of the `AuditLog` proto and API-level logs for Agent Assist (Dialogflow API).

## Signature / Usage

### Enable logging

1. In the Google Cloud console go to **IAM & Admin** > **Audit Logs**.
2. Enter the `Dialogflow API` filter for **Data access audit logs configuration** and select the API types **Admin read**, **Data read**, and **Data write**.

### View logs

You must acquire the *project owner* (`roles/owner`) and *private logs viewer* (`roles/logging.privateLogViewer`) IAM roles. Go to **Logging** > **Logs Explorer**, optionally add a filter or adjust the timeline, and select an entry to view details.

### Example of logged `CreateConversation` response fields

The source has no code. The following `CreateConversation` response from the proactive generative knowledge assist page contains the response fields that the API-level table lists as logged for `CreateConversation` (`conversation_profile`, `lifecycle_state`, `name`, `start_time`, here in JSON camelCase):

```json
{
  "name": "projects/PROJECT_ID/locations/LOCATION_ID/conversations/CONVERSATION_ID",
  "lifecycleState": "IN_PROGRESS",
  "conversationProfile": "projects/PROJECT_ID/locations/LOCATION_ID/conversationProfiles/CONVERSATION_PROFILE_ID",
  "startTime": "2018-11-05T21:05:45.622Z"
}
```

## Options / Props

### The `AuditLog` proto

| Field Type | Field Name |
|---|---|
| string | service_name |
| string | method_name |
| string | resource_name |
| ResourceLocation | resource_location - current_locations - original_locations |
| google.protobuf.Struct | resource_original_state |
| int64 | num_response_items |
| google.rpc.Status | status |
| AuthenticationInfo | authentication_info - principal_email - principal - authority_selector - third_party_principal - service_account_key_name - service_account_delegation_info - service_account_delegation_session_id - principal_subject - service_delegation_history |
| repeated AuthorizationInfo | authorization_info - authorization_logging_options - resource_attributes - admin_access_control_authorization_info - permission_type - ADMIN_READ - ADMIN_WRITE - DATA_READ - DATA_WRITE - impersonation_peer_borg_role |
| PolicyViolationInfo | policy_violation_info |
| repeated PolicyViolationInfo | policy_violations |
| RequestMetadata | request_metadata - caller_ip - caller_supplied_user_agent - caller_network - caller_location - caller_region_code - caller_internal_gce_vnid - caller_gce_network_project_number - caller_is_gce_client - request_attributes - destination_attributes |
| google.protobuf.Struct | request |
| google.protobuf.Struct | response |
| google.protobuf.Struct | metadata |
| bytes | audit_loggable_mint |
| bytes | loggable_ubermint |
| bytes | audit_loggable_service_control_token |
| Redaction | redactions - type - CLEARED - REPLACED - FAILED_TO_PROVIDE - NOT_REQUIRED - PARTIAL - field - reason |

### API-level logged fields

| API | Logged field |
|---|---|
| AnalyzeContent | Request - participant |
| StreamingAnalyzeContent | Request - participant; Response - speech_model |
| CreateConversation | Request - parent - conversation - conversation_profile; Response - conversation_profile - lifecycle_state - name - start_time |
| CreateParticipant | Request - parent - participant - role; Response - name - role |
| SuggestConversationSummary | Request - conversation; Response - latest_message - answer_record |
| SearchKnowledge | Request - parent - conversation_profile - conversation - latest_message; Response - answer_record |
| SuggestKnowledgeAssist | Request - parent - latest_message; Response - latest_message - answer_record |

## Notes

- To enable logging for either all or no methods in a category, configure logging by data access type, not individual method.
- Many fields in the request or response body are logged, but not all; the RPC definition is annotated to indicate the fields to expose for logging. For example, the `protoPayload` filter exposes the JSON object with the audit log entry.
- Depending on the enabled Cloud Audit Logs fields, the Logs Explorer populates the API's request and response bodies into the request and response fields of the logging proto.
- In the source's API-level table, rows with both Request and Response fields put them in separate cells under a two-column header; they are joined here with `;`.
- `roles/owner` (Owner (Legacy) in the IAM roles reference) is a basic role that opens broad access to the whole project, not only to logs; grant it only where that access is intended.
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/pgka
- Distance: IAM roles in general are covered by `gcp-foundation`.
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/cloud-logging-field-definitions (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [regionalization.md](./regionalization.md)
- [data-redaction-retention.md](./data-redaction-retention.md)
