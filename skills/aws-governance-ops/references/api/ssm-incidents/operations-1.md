---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ssm-incidents/service/2018-05-10/ssm-incidents-2018-05-10.json
---

# AWS Systems Manager Incident Manager operations (ssm-incidents)

## Signature / Usage

Operations of `ssm-incidents` (sdkId `SSM Incidents`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `BatchGetIncidentFindings`, built from the `smithy.api#http` trait; no values or body.

```http
POST /batchGetIncidentFindings HTTP/1.1
```

## Options / Props

### `BatchGetIncidentFindings`

- Retrieves details about all specified findings for an incident, including descriptive details about each finding. A finding represents a recent application environment change made by an CodeDeploy deployment or an CloudFormation stack creation or update that can be investigated as a potential cause of the incident.
- HTTP: `POST /batchGetIncidentFindings` (success 200)
- CLI: `aws ssm-incidents batch-get-incident-findings`
- boto3: `batch_get_incident_findings` (client `ssm-incidents`)
- IAM actions: `ssm-incidents:BatchGetIncidentFindings`
- Read-only

Request (`BatchGetIncidentFindingsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `incidentRecordArn` | string | body | yes | length ..1000; pattern `^arn:aws(-cn\|-us-gov)?:[a-z0-9-]*:[a-z0-9-]*:([0-9]{12})?:.+$` | The Amazon Resource Name (ARN) of the incident for which you want to view finding details. |
| `findingIds` | list<string> | body | yes | length 0..20 | A list of IDs of findings for which you want to view details. |

Response (`BatchGetIncidentFindingsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `findings` | list<[Finding](shapes-1.md#finding)> | body |  | Information about the requested findings. |
| `errors` | list<[BatchGetIncidentFindingsError](shapes-1.md#batchgetincidentfindingserror)> | body |  | A list of errors encountered during the operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateReplicationSet`

- A replication set replicates and encrypts your data to the provided Regions with the provided KMS key.
- HTTP: `POST /createReplicationSet` (success 201)
- CLI: `aws ssm-incidents create-replication-set`
- boto3: `create_replication_set` (client `ssm-incidents`)
- IAM actions: `ssm-incidents:CreateReplicationSet`, `ssm-incidents:TagResource`

Request (`CreateReplicationSetInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `regions` | map<string, [RegionMapInputValue](shapes-1.md#regionmapinputvalue)> | body | yes | length 1..3 | The Regions that Incident Manager replicates your data to. You can have up to three Regions in your replication set. |
| `clientToken` | string | body | no | length ..128 | A token that ensures that the operation is called only once with the specified details. |
| `tags` | map<string, string> | body | no | length 1..50 | A list of tags to add to the replication set. |

Response (`CreateReplicationSetOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | body | length ..1000; pattern `^arn:aws(-cn\|-us-gov)?:[a-z0-9-]*:[a-z0-9-]*:([0-9]{12})?:.+$` | The Amazon Resource Name (ARN) of the replication set. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateResponsePlan`

- Creates a response plan that automates the initial response to incidents. A response plan engages contacts, starts chat channel collaboration, and initiates runbooks at the beginning of an incident.
- HTTP: `POST /createResponsePlan` (success 201)
- CLI: `aws ssm-incidents create-response-plan`
- boto3: `create_response_plan` (client `ssm-incidents`)
- IAM actions: `ssm-incidents:CreateResponsePlan`, `ssm-incidents:TagResource`, `iam:PassRole`
- Idempotent

Request (`CreateResponsePlanInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clientToken` | string | body | no | length ..128 | A token ensuring that the operation is called only once with the specified details. |
| `name` | string | body | yes | length 1..200; pattern `^[a-zA-Z0-9-_]*$` | The short format name of the response plan. Can't include spaces. |
| `displayName` | string | body | no | length ..200 | The long format of the response plan name. This field can contain spaces. |
| `incidentTemplate` | [IncidentTemplate](shapes-1.md#incidenttemplate) | body | yes |  | Details used to create an incident when using this response plan. |
| `chatChannel` | [ChatChannel](shapes-1.md#chatchannel) | body | no |  | The Chatbot chat channel used for collaboration during an incident. |
| `engagements` | list<string> | body | no | length ..5 | The Amazon Resource Name (ARN) for the contacts and escalation plans that the response plan engages during an incident. |
| `actions` | list<[Action](shapes-1.md#action)> | body | no | length ..1 | The actions that the response plan starts at the beginning of an incident. |
| `tags` | map<string, string> | body | no | length 1..50 | A list of tags that you are adding to the response plan. |
| `integrations` | list<[Integration](shapes-1.md#integration)> | body | no | length ..1 | Information about third-party services integrated into the response plan. |

Response (`CreateResponsePlanOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | body | length ..1000; pattern `^arn:aws(-cn\|-us-gov)?:[a-z0-9-]*:[a-z0-9-]*:([0-9]{12})?:.+$` | The Amazon Resource Name (ARN) of the response plan. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateTimelineEvent`

- Creates a custom timeline event on the incident details page of an incident record. Incident Manager automatically creates timeline events that mark key moments during an incident. You can create custom timeline events to mark important events that Incident Manager can detect automatically.
- HTTP: `POST /createTimelineEvent` (success 201)
- CLI: `aws ssm-incidents create-timeline-event`
- boto3: `create_timeline_event` (client `ssm-incidents`)
- IAM actions: `ssm-incidents:CreateTimelineEvent`
- Idempotent

Request (`CreateTimelineEventInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clientToken` | string | body | no | length ..128 | A token that ensures that a client calls the action only once with the specified details. |
| `incidentRecordArn` | string | body | yes | length ..1000; pattern `^arn:aws(-cn\|-us-gov)?:[a-z0-9-]*:[a-z0-9-]*:([0-9]{12})?:.+$` | The Amazon Resource Name (ARN) of the incident record that the action adds the incident to. |
| `eventTime` | timestamp | body | yes |  | The timestamp for when the event occurred. |
| `eventType` | string | body | yes | length ..100 | The type of event. You can create timeline events of type `Custom Event` and `Note`.<br>To make a Note-type event appear on the Incident notes panel in the console, specify `eventType` as `Note`and enter the Amazon Resource Name (ARN) of the incident as the value for `eventReference`. |
| `eventData` | string | body | yes | length ..12000 | A short description of the event. |
| `eventReferences` | list<[EventReference](shapes-1.md#eventreference)> | body | no | length ..10 | Adds one or more references to the `TimelineEvent`. A reference is an Amazon Web Services resource involved or associated with the incident. To specify a reference, enter its Amazon Resource Name (ARN). You can also specify a related item associated with a resource. For example, to specify an Amazon DynamoDB (DynamoDB) table as a resource, use the table's ARN. You can also specify an Amazon CloudWatch metric associated with the DynamoDB table as a related item. |

Response (`CreateTimelineEventOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `incidentRecordArn` | string | body | length ..1000; pattern `^arn:aws(-cn\|-us-gov)?:[a-z0-9-]*:[a-z0-9-]*:([0-9]{12})?:.+$` | The ARN of the incident record that you added the event to. |
| `eventId` | string | body | length ..50 | The ID of the event for easy reference later. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteIncidentRecord`

- Delete an incident record from Incident Manager.
- HTTP: `POST /deleteIncidentRecord` (success 204)
- CLI: `aws ssm-incidents delete-incident-record`
- boto3: `delete_incident_record` (client `ssm-incidents`)
- IAM actions: `ssm-incidents:DeleteIncidentRecord`
- Idempotent

Request (`DeleteIncidentRecordInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `arn` | string | body | yes | length ..1000; pattern `^arn:aws(-cn\|-us-gov)?:[a-z0-9-]*:[a-z0-9-]*:([0-9]{12})?:.+$` | The Amazon Resource Name (ARN) of the incident record you are deleting. |

Response (`DeleteIncidentRecordOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteReplicationSet`

- Deletes all Regions in your replication set. Deleting the replication set deletes all Incident Manager data.
- HTTP: `POST /deleteReplicationSet` (success 204)
- CLI: `aws ssm-incidents delete-replication-set`
- boto3: `delete_replication_set` (client `ssm-incidents`)
- IAM actions: `ssm-incidents:DeleteReplicationSet`

Request (`DeleteReplicationSetInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `arn` | string | query `arn` | yes | length ..1000; pattern `^arn:aws(-cn\|-us-gov)?:[a-z0-9-]*:[a-z0-9-]*:([0-9]{12})?:.+$` | The Amazon Resource Name (ARN) of the replication set you're deleting. |

Response (`DeleteReplicationSetOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteResourcePolicy`

- Deletes the resource policy that Resource Access Manager uses to share your Incident Manager resource.
- HTTP: `POST /deleteResourcePolicy` (success 200)
- CLI: `aws ssm-incidents delete-resource-policy`
- boto3: `delete_resource_policy` (client `ssm-incidents`)
- IAM actions: `ssm-incidents:DeleteResourcePolicy`

Request (`DeleteResourcePolicyInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | body | yes | length ..1000; pattern `^arn:aws(-cn\|-us-gov)?:[a-z0-9-]*:[a-z0-9-]*:([0-9]{12})?:.+$` | The Amazon Resource Name (ARN) of the resource you're deleting the policy from. |
| `policyId` | string | body | yes | length ..256 | The ID of the resource policy you're deleting. |

Response (`DeleteResourcePolicyOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteResponsePlan`

- Deletes the specified response plan. Deleting a response plan stops all linked CloudWatch alarms and EventBridge events from creating an incident with this response plan.
- HTTP: `POST /deleteResponsePlan` (success 204)
- CLI: `aws ssm-incidents delete-response-plan`
- boto3: `delete_response_plan` (client `ssm-incidents`)
- IAM actions: `ssm-incidents:DeleteResponsePlan`
- Idempotent

Request (`DeleteResponsePlanInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `arn` | string | body | yes | length ..1000; pattern `^arn:aws(-cn\|-us-gov)?:[a-z0-9-]*:[a-z0-9-]*:([0-9]{12})?:.+$` | The Amazon Resource Name (ARN) of the response plan. |

Response (`DeleteResponsePlanOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteTimelineEvent`

- Deletes a timeline event from an incident.
- HTTP: `POST /deleteTimelineEvent` (success 204)
- CLI: `aws ssm-incidents delete-timeline-event`
- boto3: `delete_timeline_event` (client `ssm-incidents`)
- IAM actions: `ssm-incidents:DeleteTimelineEvent`
- Idempotent

Request (`DeleteTimelineEventInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `incidentRecordArn` | string | body | yes | length ..1000; pattern `^arn:aws(-cn\|-us-gov)?:[a-z0-9-]*:[a-z0-9-]*:([0-9]{12})?:.+$` | The Amazon Resource Name (ARN) of the incident that includes the timeline event. |
| `eventId` | string | body | yes | length ..50 | The ID of the event to update. You can use `ListTimelineEvents` to find an event's ID. |

Response (`DeleteTimelineEventOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetIncidentRecord`

- Returns the details for the specified incident record.
- HTTP: `GET /getIncidentRecord` (success 200)
- CLI: `aws ssm-incidents get-incident-record`
- boto3: `get_incident_record` (client `ssm-incidents`)
- IAM actions: `ssm-incidents:GetIncidentRecord`
- Read-only

Request (`GetIncidentRecordInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `arn` | string | query `arn` | yes | length ..1000; pattern `^arn:aws(-cn\|-us-gov)?:[a-z0-9-]*:[a-z0-9-]*:([0-9]{12})?:.+$` | The Amazon Resource Name (ARN) of the incident record. |

Response (`GetIncidentRecordOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `incidentRecord` | [IncidentRecord](shapes-1.md#incidentrecord) | body |  | Details the structure of the incident record. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetReplicationSet`

- Retrieve your Incident Manager replication set.
- HTTP: `GET /getReplicationSet` (success 200)
- CLI: `aws ssm-incidents get-replication-set`
- boto3: `get_replication_set` (client `ssm-incidents`)
- IAM actions: `ssm-incidents:GetReplicationSet`
- Read-only

Request (`GetReplicationSetInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `arn` | string | query `arn` | yes | length ..1000; pattern `^arn:aws(-cn\|-us-gov)?:[a-z0-9-]*:[a-z0-9-]*:([0-9]{12})?:.+$` | The Amazon Resource Name (ARN) of the replication set you want to retrieve. |

Response (`GetReplicationSetOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `replicationSet` | [ReplicationSet](shapes-1.md#replicationset) | body |  | Details of the replication set. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetResourcePolicies`

- Retrieves the resource policies attached to the specified response plan.
- HTTP: `POST /getResourcePolicies` (success 200)
- CLI: `aws ssm-incidents get-resource-policies`
- boto3: `get_resource_policies` (client `ssm-incidents`)
- IAM actions: `ssm-incidents:GetResourcePolicies`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `resourcePolicies`
- Read-only

Request (`GetResourcePoliciesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | query `resourceArn` | yes | length ..1000; pattern `^arn:aws(-cn\|-us-gov)?:[a-z0-9-]*:[a-z0-9-]*:([0-9]{12})?:.+$` | The Amazon Resource Name (ARN) of the response plan with the attached resource policy. |
| `maxResults` | integer | body | no | range 1..100 | The maximum number of resource policies to display for each page of results. |
| `nextToken` | string | body | no | length ..2000 | The pagination token for the next set of items to return. (You received this token from a previous call.) |

Response (`GetResourcePoliciesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `resourcePolicies` | list<[ResourcePolicy](shapes-1.md#resourcepolicy)> | body | length ..100 | Details about the resource policy attached to the response plan. |
| `nextToken` | string | body | length ..2000 | The pagination token to use when requesting the next set of items. If there are no additional items to return, the string is null. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetResponsePlan`

- Retrieves the details of the specified response plan.
- HTTP: `GET /getResponsePlan` (success 200)
- CLI: `aws ssm-incidents get-response-plan`
- boto3: `get_response_plan` (client `ssm-incidents`)
- IAM actions: `ssm-incidents:GetResponsePlan`
- Read-only

Request (`GetResponsePlanInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `arn` | string | query `arn` | yes | length ..1000; pattern `^arn:aws(-cn\|-us-gov)?:[a-z0-9-]*:[a-z0-9-]*:([0-9]{12})?:.+$` | The Amazon Resource Name (ARN) of the response plan. |

Response (`GetResponsePlanOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | body | length ..1000; pattern `^arn:aws(-cn\|-us-gov)?:[a-z0-9-]*:[a-z0-9-]*:([0-9]{12})?:.+$` | The ARN of the response plan. |
| `name` | string | body | length 1..200; pattern `^[a-zA-Z0-9-_]*$` | The short format name of the response plan. The name can't contain spaces. |
| `displayName` | string | body | length ..200 | The long format name of the response plan. Can contain spaces. |
| `incidentTemplate` | [IncidentTemplate](shapes-1.md#incidenttemplate) | body |  | Details used to create the incident when using this response plan. |
| `chatChannel` | [ChatChannel](shapes-1.md#chatchannel) | body |  | The Chatbot chat channel used for collaboration during an incident. |
| `engagements` | list<string> | body | length ..5 | The Amazon Resource Name (ARN) for the contacts and escalation plans that the response plan engages during an incident. |
| `actions` | list<[Action](shapes-1.md#action)> | body | length ..1 | The actions that this response plan takes at the beginning of the incident. |
| `integrations` | list<[Integration](shapes-1.md#integration)> | body | length ..1 | Information about third-party services integrated into the Incident Manager response plan. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetTimelineEvent`

- Retrieves a timeline event based on its ID and incident record.
- HTTP: `GET /getTimelineEvent` (success 200)
- CLI: `aws ssm-incidents get-timeline-event`
- boto3: `get_timeline_event` (client `ssm-incidents`)
- IAM actions: `ssm-incidents:GetTimelineEvent`
- Read-only

Request (`GetTimelineEventInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `incidentRecordArn` | string | query `incidentRecordArn` | yes | length ..1000; pattern `^arn:aws(-cn\|-us-gov)?:[a-z0-9-]*:[a-z0-9-]*:([0-9]{12})?:.+$` | The Amazon Resource Name (ARN) of the incident that includes the timeline event. |
| `eventId` | string | query `eventId` | yes | length ..50 | The ID of the event. You can get an event's ID when you create it, or by using `ListTimelineEvents`. |

Response (`GetTimelineEventOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `event` | [TimelineEvent](shapes-1.md#timelineevent) | body |  | Details about the timeline event. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListIncidentFindings`

- Retrieves a list of the IDs of findings, plus their last modified times, that have been identified for a specified incident. A finding represents a recent application environment change made by an CloudFormation stack creation or update or an CodeDeploy deployment that can be investigated as a potential cause of the incident.
- HTTP: `POST /listIncidentFindings` (success 200)
- CLI: `aws ssm-incidents list-incident-findings`
- boto3: `list_incident_findings` (client `ssm-incidents`)
- IAM actions: `ssm-incidents:ListIncidentFindings`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `findings`
- Read-only

Request (`ListIncidentFindingsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `incidentRecordArn` | string | body | yes | length ..1000; pattern `^arn:aws(-cn\|-us-gov)?:[a-z0-9-]*:[a-z0-9-]*:([0-9]{12})?:.+$` | The Amazon Resource Name (ARN) of the incident for which you want to view associated findings. |
| `maxResults` | integer | body | no | range 1..20 | The maximum number of findings to retrieve per call. |
| `nextToken` | string | body | no | length ..2000 | The pagination token for the next set of items to return. (You received this token from a previous call.) |

Response (`ListIncidentFindingsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `findings` | list<[FindingSummary](shapes-1.md#findingsummary)> | body | length ..100 | A list of findings that represent deployments that might be the potential cause of the incident. |
| `nextToken` | string | body | length ..2000 | The pagination token to use when requesting the next set of items. If there are no additional items to return, the string is null. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListIncidentRecords`

- Lists all incident records in your account. Use this command to retrieve the Amazon Resource Name (ARN) of the incident record you want to update.
- HTTP: `POST /listIncidentRecords` (success 200)
- CLI: `aws ssm-incidents list-incident-records`
- boto3: `list_incident_records` (client `ssm-incidents`)
- IAM actions: `ssm-incidents:ListIncidentRecords`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `incidentRecordSummaries`
- Read-only

Request (`ListIncidentRecordsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `filters` | list<[Filter](shapes-1.md#filter)> | body | no | length ..5 | Filters the list of incident records you want to search through. You can filter on the following keys:<br>- `creationTime`<br>- `impact`<br>- `status`<br>- `createdBy`<br>Note the following when when you use Filters:<br>- If you don't specify a Filter, the response includes all incident records.<br>- If you specify more than one filter in a single request, the response returns incident records that match all filters.<br>- If you specify a filter with more than one value, the response returns incident records that match any of the values provided. |
| `maxResults` | integer | body | no | range 1..100 | The maximum number of results per page. |
| `nextToken` | string | body | no | length ..2000 | The pagination token for the next set of items to return. (You received this token from a previous call.) |

Response (`ListIncidentRecordsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `incidentRecordSummaries` | list<[IncidentRecordSummary](shapes-1.md#incidentrecordsummary)> | body | length ..100 | The details of each listed incident record. |
| `nextToken` | string | body | length ..2000 | The pagination token to use when requesting the next set of items. If there are no additional items to return, the string is null. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListRelatedItems`

- List all related items for an incident record.
- HTTP: `POST /listRelatedItems` (success 200)
- CLI: `aws ssm-incidents list-related-items`
- boto3: `list_related_items` (client `ssm-incidents`)
- IAM actions: `ssm-incidents:ListRelatedItems`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `relatedItems`
- Read-only

Request (`ListRelatedItemsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `incidentRecordArn` | string | body | yes | length ..1000; pattern `^arn:aws(-cn\|-us-gov)?:[a-z0-9-]*:[a-z0-9-]*:([0-9]{12})?:.+$` | The Amazon Resource Name (ARN) of the incident record containing the listed related items. |
| `maxResults` | integer | body | no | range 1..100 | The maximum number of related items per page. |
| `nextToken` | string | body | no | length ..2000 | The pagination token for the next set of items to return. (You received this token from a previous call.) |

Response (`ListRelatedItemsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `relatedItems` | list<[RelatedItem](shapes-1.md#relateditem)> | body | length ..100 | Details about each related item. |
| `nextToken` | string | body | length ..2000 | The pagination token to use when requesting the next set of items. If there are no additional items to return, the string is null. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListReplicationSets`

- Lists details about the replication set configured in your account.
- HTTP: `POST /listReplicationSets` (success 200)
- CLI: `aws ssm-incidents list-replication-sets`
- boto3: `list_replication_sets` (client `ssm-incidents`)
- IAM actions: `ssm-incidents:ListReplicationSets`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `replicationSetArns`
- Read-only

Request (`ListReplicationSetsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | body | no | range 1..100 | The maximum number of results per page. |
| `nextToken` | string | body | no | length ..2000 | The pagination token for the next set of items to return. (You received this token from a previous call.) |

Response (`ListReplicationSetsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `replicationSetArns` | list<string> | body |  | The Amazon Resource Name (ARN) of the list replication set. |
| `nextToken` | string | body | length ..2000 | The pagination token to use when requesting the next set of items. If there are no additional items to return, the string is null. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListResponsePlans`

- Lists all response plans in your account.
- HTTP: `POST /listResponsePlans` (success 200)
- CLI: `aws ssm-incidents list-response-plans`
- boto3: `list_response_plans` (client `ssm-incidents`)
- IAM actions: `ssm-incidents:ListResponsePlans`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `responsePlanSummaries`
- Read-only

Request (`ListResponsePlansInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | body | no | range 1..100 | The maximum number of response plans per page. |
| `nextToken` | string | body | no | length ..2000 | The pagination token for the next set of items to return. (You received this token from a previous call.) |

Response (`ListResponsePlansOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `responsePlanSummaries` | list<[ResponsePlanSummary](shapes-1.md#responseplansummary)> | body | length ..100 | Details of each response plan. |
| `nextToken` | string | body | length ..2000 | The pagination token to use when requesting the next set of items. If there are no additional items to return, the string is null. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTagsForResource`

- Lists the tags that are attached to the specified response plan or incident.
- HTTP: `GET /tags/{resourceArn}` (success 200)
- CLI: `aws ssm-incidents list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `ssm-incidents`)
- IAM actions: `ssm-incidents:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the response plan or incident. |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tags` | map<string, string> | body | length 1..50 | A list of tags for the response plan or incident. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTimelineEvents`

- Lists timeline events for the specified incident record.
- HTTP: `POST /listTimelineEvents` (success 200)
- CLI: `aws ssm-incidents list-timeline-events`
- boto3: `list_timeline_events` (client `ssm-incidents`)
- IAM actions: `ssm-incidents:ListTimelineEvents`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `eventSummaries`
- Read-only

Request (`ListTimelineEventsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `incidentRecordArn` | string | body | yes | length ..1000; pattern `^arn:aws(-cn\|-us-gov)?:[a-z0-9-]*:[a-z0-9-]*:([0-9]{12})?:.+$` | The Amazon Resource Name (ARN) of the incident that includes the timeline event. |
| `filters` | list<[Filter](shapes-1.md#filter)> | body | no | length ..5 | Filters the timeline events based on the provided conditional values. You can filter timeline events with the following keys:<br>- `eventReference`<br>- `eventTime`<br>- `eventType`<br>Note the following when deciding how to use Filters:<br>- If you don't specify a Filter, the response includes all timeline events.<br>- If you specify more than one filter in a single request, the response returns timeline events that match all filters.<br>- If you specify a filter with more than one value, the response returns timeline events that match any of the values provided. |
| `sortBy` | string | body | no |  | Sort timeline events by the specified key value pair. |
| `sortOrder` | string | body | no |  | Sorts the order of timeline events by the value specified in the `sortBy` field. |
| `maxResults` | integer | body | no | range 1..100 | The maximum number of results per page. |
| `nextToken` | string | body | no | length ..2000 | The pagination token for the next set of items to return. (You received this token from a previous call.) |

Response (`ListTimelineEventsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `eventSummaries` | list<[EventSummary](shapes-1.md#eventsummary)> | body | length ..100 | Details about each event that occurred during the incident. |
| `nextToken` | string | body | length ..2000 | The pagination token to use when requesting the next set of items. If there are no additional items to return, the string is null. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `PutResourcePolicy`

- Adds a resource policy to the specified response plan. The resource policy is used to share the response plan using Resource Access Manager (RAM). For more information about cross-account sharing, see [Cross-Region and cross-account incident management](https://docs.aws.amazon.com/incident-manager/latest/userguide/incident-manager-cross-account-cross-region.html).
- HTTP: `POST /putResourcePolicy` (success 200)
- CLI: `aws ssm-incidents put-resource-policy`
- boto3: `put_resource_policy` (client `ssm-incidents`)
- IAM actions: `ssm-incidents:PutResourcePolicy`

Request (`PutResourcePolicyInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | body | yes | length ..1000; pattern `^arn:aws(-cn\|-us-gov)?:[a-z0-9-]*:[a-z0-9-]*:([0-9]{12})?:.+$` | The Amazon Resource Name (ARN) of the response plan to add the resource policy to. |
| `policy` | string | body | yes | length ..4000 | Details of the resource policy. |

Response (`PutResourcePolicyOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `policyId` | string | body | length ..256 | The ID of the resource policy. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `StartIncident`

- Used to start an incident from CloudWatch alarms, EventBridge events, or manually.
- HTTP: `POST /startIncident` (success 200)
- CLI: `aws ssm-incidents start-incident`
- boto3: `start_incident` (client `ssm-incidents`)
- IAM actions: `ssm-incidents:StartIncident`
- Idempotent

Request (`StartIncidentInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clientToken` | string | body | no | length ..128 | A token ensuring that the operation is called only once with the specified details. |
| `responsePlanArn` | string | body | yes | length ..1000; pattern `^arn:aws(-cn\|-us-gov)?:[a-z0-9-]*:[a-z0-9-]*:([0-9]{12})?:.+$` | The Amazon Resource Name (ARN) of the response plan that pre-defines summary, chat channels, Amazon SNS topics, runbooks, title, and impact of the incident. |
| `title` | string | body | no | length ..200 | Provide a title for the incident. Providing a title overwrites the title provided by the response plan. |
| `impact` | integer | body | no | range 1..5 | Defines the impact to the customers. Providing an impact overwrites the impact provided by a response plan.<br>Supported impact codes<br>- `1` - Critical<br>- `2` - High<br>- `3` - Medium<br>- `4` - Low<br>- `5` - No Impact |
| `triggerDetails` | [TriggerDetails](shapes-1.md#triggerdetails) | body | no |  | Details of what created the incident record in Incident Manager. |
| `relatedItems` | list<[RelatedItem](shapes-1.md#relateditem)> | body | no | length ..100 | Add related items to the incident for other responders to use. Related items are Amazon Web Services resources, external links, or files uploaded to an Amazon S3 bucket. |

Response (`StartIncidentOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `incidentRecordArn` | string | body | length ..1000; pattern `^arn:aws(-cn\|-us-gov)?:[a-z0-9-]*:[a-z0-9-]*:([0-9]{12})?:.+$` | The ARN of the newly created incident record. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `TagResource`

- Adds a tag to a response plan.
- HTTP: `POST /tags/{resourceArn}` (success 204)
- CLI: `aws ssm-incidents tag-resource`
- boto3: `tag_resource` (client `ssm-incidents`)
- IAM actions: `ssm-incidents:TagResource`

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the response plan you're adding the tags to. |
| `tags` | map<string, string> | body | yes | length 1..50 | A list of tags to add to the response plan. |

Response (`TagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UntagResource`

- Removes a tag from a resource.
- HTTP: `DELETE /tags/{resourceArn}` (success 204)
- CLI: `aws ssm-incidents untag-resource`
- boto3: `untag_resource` (client `ssm-incidents`)
- IAM actions: `ssm-incidents:UntagResource`
- Idempotent

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the response plan you're removing a tag from. |
| `tagKeys` | list<string> | query `tagKeys` | yes | length 1..50 | The name of the tag to remove from the response plan. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateDeletionProtection`

- Update deletion protection to either allow or deny deletion of the final Region in a replication set.
- HTTP: `POST /updateDeletionProtection` (success 204)
- CLI: `aws ssm-incidents update-deletion-protection`
- boto3: `update_deletion_protection` (client `ssm-incidents`)
- IAM actions: `ssm-incidents:UpdateDeletionProtection`

Request (`UpdateDeletionProtectionInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `arn` | string | body | yes | length ..1000; pattern `^arn:aws(-cn\|-us-gov)?:[a-z0-9-]*:[a-z0-9-]*:([0-9]{12})?:.+$` | The Amazon Resource Name (ARN) of the replication set to update. |
| `deletionProtected` | boolean | body | yes |  | Specifies if deletion protection is turned on or off in your account. |
| `clientToken` | string | body | no | length ..128 | A token that ensures that the operation is called only once with the specified details. |

Response (`UpdateDeletionProtectionOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateIncidentRecord`

- Update the details of an incident record. You can use this operation to update an incident record from the defined chat channel. For more information about using actions in chat channels, see [Interacting through chat](https://docs.aws.amazon.com/incident-manager/latest/userguide/chat.html#chat-interact).
- HTTP: `POST /updateIncidentRecord` (success 204)
- CLI: `aws ssm-incidents update-incident-record`
- boto3: `update_incident_record` (client `ssm-incidents`)
- IAM actions: `ssm-incidents:UpdateIncidentRecord`
- Idempotent

Request (`UpdateIncidentRecordInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clientToken` | string | body | no | length ..128 | A token that ensures that a client calls the operation only once with the specified details. |
| `arn` | string | body | yes | length ..1000; pattern `^arn:aws(-cn\|-us-gov)?:[a-z0-9-]*:[a-z0-9-]*:([0-9]{12})?:.+$` | The Amazon Resource Name (ARN) of the incident record you are updating. |
| `title` | string | body | no | length ..200 | A brief description of the incident. |
| `summary` | string | body | no | length ..8000 | A longer description of what occurred during the incident. |
| `impact` | integer | body | no | range 1..5 | Defines the impact of the incident to customers and applications. If you provide an impact for an incident, it overwrites the impact provided by the response plan.<br>Supported impact codes<br>- `1` - Critical<br>- `2` - High<br>- `3` - Medium<br>- `4` - Low<br>- `5` - No Impact |
| `status` | string | body | no |  | The status of the incident. Possible statuses are `Open` or `Resolved`. |
| `chatChannel` | [ChatChannel](shapes-1.md#chatchannel) | body | no |  | The Chatbot chat channel where responders can collaborate. |
| `notificationTargets` | list<[NotificationTargetItem](shapes-1.md#notificationtargetitem)> | body | no | length 0..10 | The Amazon SNS targets that Incident Manager notifies when a client updates an incident.<br>Using multiple SNS topics creates redundancy in the event that a Region is down during the incident. |

Response (`UpdateIncidentRecordOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateRelatedItems`

- Add or remove related items from the related items tab of an incident record.
- HTTP: `POST /updateRelatedItems` (success 204)
- CLI: `aws ssm-incidents update-related-items`
- boto3: `update_related_items` (client `ssm-incidents`)
- IAM actions: `ssm-incidents:UpdateRelatedItems`
- Idempotent

Request (`UpdateRelatedItemsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clientToken` | string | body | no | length ..128 | A token that ensures that a client calls the operation only once with the specified details. |
| `incidentRecordArn` | string | body | yes | length ..1000; pattern `^arn:aws(-cn\|-us-gov)?:[a-z0-9-]*:[a-z0-9-]*:([0-9]{12})?:.+$` | The Amazon Resource Name (ARN) of the incident record that contains the related items that you update. |
| `relatedItemsUpdate` | [RelatedItemsUpdate](shapes-1.md#relateditemsupdate) | body | yes |  | Details about the item that you are add to, or delete from, an incident. |

Response (`UpdateRelatedItemsOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateReplicationSet`

- Add or delete Regions from your replication set.
- HTTP: `POST /updateReplicationSet` (success 204)
- CLI: `aws ssm-incidents update-replication-set`
- boto3: `update_replication_set` (client `ssm-incidents`)
- IAM actions: `ssm-incidents:UpdateReplicationSet`

Request (`UpdateReplicationSetInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `arn` | string | body | yes | length ..1000; pattern `^arn:aws(-cn\|-us-gov)?:[a-z0-9-]*:[a-z0-9-]*:([0-9]{12})?:.+$` | The Amazon Resource Name (ARN) of the replication set you're updating. |
| `actions` | list<[UpdateReplicationSetAction](shapes-1.md#updatereplicationsetaction)> | body | yes | length 1..1 | An action to add or delete a Region. |
| `clientToken` | string | body | no | length ..128 | A token that ensures that the operation is called only once with the specified details. |

Response (`UpdateReplicationSetOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateResponsePlan`

- Updates the specified response plan.
- HTTP: `POST /updateResponsePlan` (success 204)
- CLI: `aws ssm-incidents update-response-plan`
- boto3: `update_response_plan` (client `ssm-incidents`)
- IAM actions: `ssm-incidents:TagResource`, `ssm-incidents:UpdateResponsePlan`, `iam:PassRole`
- Idempotent

Request (`UpdateResponsePlanInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clientToken` | string | body | no | length ..128 | A token ensuring that the operation is called only once with the specified details. |
| `arn` | string | body | yes | length ..1000; pattern `^arn:aws(-cn\|-us-gov)?:[a-z0-9-]*:[a-z0-9-]*:([0-9]{12})?:.+$` | The Amazon Resource Name (ARN) of the response plan. |
| `displayName` | string | body | no | length ..200 | The long format name of the response plan. The display name can't contain spaces. |
| `incidentTemplateTitle` | string | body | no | length ..200 | The short format name of the incident. The title can't contain spaces. |
| `incidentTemplateImpact` | integer | body | no | range 1..5 | Defines the impact to the customers. Providing an impact overwrites the impact provided by a response plan.<br>Supported impact codes<br>- `1` - Critical<br>- `2` - High<br>- `3` - Medium<br>- `4` - Low<br>- `5` - No Impact |
| `incidentTemplateSummary` | string | body | no | length ..8000 | A brief summary of the incident. This typically contains what has happened, what's currently happening, and next steps. |
| `incidentTemplateDedupeString` | string | body | no | length ..1000 | The string Incident Manager uses to prevent duplicate incidents from being created by the same incident in the same account. |
| `incidentTemplateNotificationTargets` | list<[NotificationTargetItem](shapes-1.md#notificationtargetitem)> | body | no | length 0..10 | The Amazon SNS targets that are notified when updates are made to an incident. |
| `chatChannel` | [ChatChannel](shapes-1.md#chatchannel) | body | no |  | The Chatbot chat channel used for collaboration during an incident.<br>Use the empty structure to remove the chat channel from the response plan. |
| `engagements` | list<string> | body | no | length ..5 | The Amazon Resource Name (ARN) for the contacts and escalation plans that the response plan engages during an incident. |
| `actions` | list<[Action](shapes-1.md#action)> | body | no | length ..1 | The actions that this response plan takes at the beginning of an incident. |
| `incidentTemplateTags` | map<string, string> | body | no | length 0..50 | Tags to assign to the template. When the `StartIncident` API action is called, Incident Manager assigns the tags specified in the template to the incident. To call this action, you must also have permission to call the `TagResource` API action for the incident record resource. |
| `integrations` | list<[Integration](shapes-1.md#integration)> | body | no | length ..1 | Information about third-party services integrated into the response plan. |

Response (`UpdateResponsePlanOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateTimelineEvent`

- Updates a timeline event. You can update events of type `Custom Event`.
- HTTP: `POST /updateTimelineEvent` (success 204)
- CLI: `aws ssm-incidents update-timeline-event`
- boto3: `update_timeline_event` (client `ssm-incidents`)
- IAM actions: `ssm-incidents:UpdateTimelineEvent`
- Idempotent

Request (`UpdateTimelineEventInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clientToken` | string | body | no | length ..128 | A token that ensures that a client calls the operation only once with the specified details. |
| `incidentRecordArn` | string | body | yes | length ..1000; pattern `^arn:aws(-cn\|-us-gov)?:[a-z0-9-]*:[a-z0-9-]*:([0-9]{12})?:.+$` | The Amazon Resource Name (ARN) of the incident that includes the timeline event. |
| `eventId` | string | body | yes | length ..50 | The ID of the event to update. You can use `ListTimelineEvents` to find an event's ID. |
| `eventTime` | timestamp | body | no |  | The timestamp for when the event occurred. |
| `eventType` | string | body | no | length ..100 | The type of event. You can update events of type `Custom Event` and `Note`. |
| `eventData` | string | body | no | length ..12000 | A short description of the event. |
| `eventReferences` | list<[EventReference](shapes-1.md#eventreference)> | body | no | length ..10 | Updates all existing references in a `TimelineEvent`. A reference is an Amazon Web Services resource involved or associated with the incident. To specify a reference, enter its Amazon Resource Name (ARN). You can also specify a related item associated with that resource. For example, to specify an Amazon DynamoDB (DynamoDB) table as a resource, use its ARN. You can also specify an Amazon CloudWatch metric associated with the DynamoDB table as a related item.<br>Important:<br>This update action overrides all existing references. If you want to keep existing references, you must specify them in the call. If you don't, this action removes any existing references and enters only new references. |

Response (`UpdateTimelineEventOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ssm-incidents/service/2018-05-10/ssm-incidents-2018-05-10.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ssm-incidents.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/ssm-incidents/2018-05-10/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/ssm-incidents/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
