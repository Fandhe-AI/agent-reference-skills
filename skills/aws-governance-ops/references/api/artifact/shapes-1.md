---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/artifact/service/2018-05-10/artifact-2018-05-10.json
---

# AWS Artifact data types (artifact)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `artifact`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/artifact/service/2018-05-10/artifact-2018-05-10.json#L2492-L2502 (shape `InquirySupportMode`, lines 2492-2502 of the model file, verbatim):

```json
    "com.amazonaws.artifact#InquirySupportMode": {
      "type": "enum",
      "members": {
        "AI_ONLY": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "AI_ONLY"
          }
        }
      }
    },
```

## Options / Props

### AcceptanceType

- Kind: enum

| Value | Description |
|---|---|
| `PASSTHROUGH` | Do not require explicit click-through acceptance of the Term associated with this Report |
| `EXPLICIT` | Require explicit click-through acceptance of the Term associated with this Report. |

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- User does not have sufficient access to perform this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### AccountSettings

- Kind: structure
- Account settings for the customer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `notificationSubscriptionStatus` | [NotificationSubscriptionStatus](shapes-1.md#notificationsubscriptionstatus) | no |  | Notification subscription status of the customer. |

### AgreementType

- Kind: enum

| Value | Description |
|---|---|
| `CUSTOM` |  |
| `DEFAULT` |  |
| `MODIFIED` |  |

### Citation

- Kind: structure
- Citation information for AI-generated responses.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sourceLabel` | string | no | length 1..256; pattern `^[a-zA-Z0-9_\-\s]*$` | Label identifying the compliance source. |
| `sourceContent` | string | no | length 1..2048; pattern `^[^<>]*$` | Content text from the compliance source. |
| `sourceLink` | string | no | length 1..2048; pattern `^[^<>]*$` | Link to the compliance source. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- Request to create/modify content would result in a conflict.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `resourceId` | string | yes |  | Identifier of the affected resource. |
| `resourceType` | string | yes |  | Type of the affected resource. |

### CustomerAgreementState

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `CUSTOMER_TERMINATED` |  |
| `AWS_TERMINATED` |  |

### CustomerAgreementSummary

- Kind: structure
- Summary for customer-agreement resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 1..2048; pattern `^[^<>]*$` | Name of the customer-agreement resource. |
| `arn` | string | no | length 1..2048; pattern `^[^<>]*$` | ARN of the customer-agreement resource. |
| `id` | string | no | pattern `^customer-agreement-[a-zA-Z0-9]{16}$` | Identifier of the customer-agreement resource. |
| `agreementArn` | string | no | length 1..2048; pattern `^[^<>]*$` | ARN of the agreement resource the customer-agreement resource represents. |
| `awsAccountId` | string | no | length 1..256; pattern `^[a-zA-Z0-9_\-\s]*$` | AWS account Id that owns the resource. |
| `organizationArn` | string | no | length 1..2048; pattern `^[^<>]*$` | ARN of the organization that owns the resource. |
| `effectiveStart` | timestamp | no |  | Timestamp indicating when the agreement became effective. |
| `effectiveEnd` | timestamp | no |  | Timestamp indicating when the agreement was terminated. |
| `state` | [CustomerAgreementState](shapes-1.md#customeragreementstate) | no |  | State of the resource. |
| `description` | string | no | length 1..2048; pattern `^[^<>]*$` | Description of the resource. |
| `acceptanceTerms` | list<string> | no | length ..10 | Terms required to accept the agreement resource. |
| `terminateTerms` | list<string> | no | length ..10 | Terms required to terminate the customer-agreement resource. |
| `type` | [AgreementType](shapes-1.md#agreementtype) | no |  | Type of the customer-agreement resource. |

### FeedbackRating

- Kind: enum

| Value | Description |
|---|---|
| `THUMBS_UP` |  |
| `THUMBS_DOWN` |  |

### FeedbackReasonCode

- Kind: enum

| Value | Description |
|---|---|
| `OTHER` |  |
| `PARTIAL_RESPONSE` |  |
| `IRRELEVANT_RESPONSE` |  |

### InputSource

- Kind: enum

| Value | Description |
|---|---|
| `TEXT` |  |
| `FILE` |  |

### InquiryContent

- Kind: union
- Content for creating a compliance inquiry - either a single query or file content.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `query` | string | no | length 1..2048; pattern `^[^<>]*$` | Single text query for AI-generated answer. |
| `fileContent` | [InquiryFileContent](shapes-1.md#inquiryfilecontent) | no |  | File content with multiple questions. |

### InquiryDetail

- Kind: structure
- Detailed information about a compliance inquiry.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes |  | ARN of the compliance inquiry resource. |
| `name` | string | yes |  | Title of the inquiry. |
| `id` | string | yes | pattern `^compliance-inquiry-[a-zA-Z0-9]{16}$` | Unique resource ID for the compliance inquiry. |
| `status` | [InquiryStatus](shapes-1.md#inquirystatus) | yes |  | Current processing status of the inquiry. |
| `statusMessage` | [InquiryStatusMessage](shapes-1.md#inquirystatusmessage) | yes |  | Status message providing additional context. |
| `inputSource` | [InputSource](shapes-1.md#inputsource) | yes |  | Type of inquiry content (text or file). |
| `createdAt` | timestamp | yes |  | Timestamp indicating when the resource was created. |
| `updatedAt` | timestamp | no |  | Timestamp indicating when the resource was last modified. |
| `supportMode` | [InquirySupportMode](shapes-1.md#inquirysupportmode) | no |  | Support mode for this inquiry. AI_ONLY provides AI-generated responses. |

### InquiryFileContent

- Kind: structure
- File content structure for compliance inquiry uploads.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `fileSections` | list<string> | no | length 0..30 | List of file sections/sheets to process. |
| `content` | blob | yes |  | Binary content of the uploaded file. |

### InquiryStatus

- Kind: enum

| Value | Description |
|---|---|
| `PROCESSING` |  |
| `HUMAN_REVIEW` |  |
| `COMPLETED` |  |
| `FAILED` |  |

### InquiryStatusMessage

- Kind: enum

| Value | Description |
|---|---|
| `Compliance inquiry processing is complete.` |  |
| `Malware was detected on the file. Provide a new file and try again.` |  |
| `Compliance inquiry processing is in-progress.` |  |
| `An internal error occurred while processing the inquiry. Try again at a later time.` |  |
| `Human review is in progress.` |  |
| `Compliance inquiry processing is complete. One or more queries encountered errors during processing.` |  |

### InquirySummary

- Kind: structure
- Summary information about a compliance inquiry.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes |  | ARN of the compliance inquiry resource. |
| `name` | string | yes |  | Title of the inquiry. |
| `id` | string | yes | pattern `^compliance-inquiry-[a-zA-Z0-9]{16}$` | Unique resource ID for the compliance inquiry. |
| `status` | [InquiryStatus](shapes-1.md#inquirystatus) | yes |  | Current processing status of the inquiry. |
| `statusMessage` | [InquiryStatusMessage](shapes-1.md#inquirystatusmessage) | yes |  | Status message providing additional context. |
| `inputSource` | [InputSource](shapes-1.md#inputsource) | yes |  | Type of inquiry content (text or file). |
| `createdAt` | timestamp | yes |  | Timestamp indicating when the resource was created. |

### InquirySupportMode

- Kind: enum

| Value | Description |
|---|---|
| `AI_ONLY` |  |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- An unknown server exception has occurred.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `retryAfterSeconds` | integer | no |  | Number of seconds in which the caller can retry the request. |

### NotificationSubscriptionStatus

- Kind: enum

| Value | Description |
|---|---|
| `SUBSCRIBED` |  |
| `NOT_SUBSCRIBED` |  |

### PublishedState

- Kind: enum

| Value | Description |
|---|---|
| `PUBLISHED` |  |
| `UNPUBLISHED` |  |

### QueryStatus

- Kind: enum

| Value | Description |
|---|---|
| `PROCESSING` |  |
| `COMPLETED` |  |
| `FAILED` |  |

### QueryStatusMessage

- Kind: enum

| Value | Description |
|---|---|
| `Query processing is complete.` |  |
| `Query processing is in-progress.` |  |
| `An internal error occurred while processing the query. Try again at a later time.` |  |
| `Query is pending human review.` |  |
| `Query contains restricted or unsupported content.` |  |

### QuerySummary

- Kind: structure
- Summary information about a single query within a compliance inquiry.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `queryIdentifier` | integer | yes |  | Sequential identifier of the query within the inquiry. |
| `query` | string | yes | length 1..2048; pattern `^[^<>]*$` | The actual query text. |
| `response` | string | no | length 1..2048; pattern `^[^<>]*$` | Generated response to the query. |
| `reviewType` | [ReviewType](shapes-1.md#reviewtype) | no |  | Type of review for the response. |
| `citations` | list<[Citation](shapes-1.md#citation)> | no |  | Supporting citations for the response. |
| `status` | [QueryStatus](shapes-1.md#querystatus) | yes |  | Current processing status of the query. |
| `statusMessage` | [QueryStatusMessage](shapes-1.md#querystatusmessage) | yes |  | Descriptive status message. |
| `createdAt` | timestamp | yes |  | Timestamp when the query was created. |
| `updatedResponseVersions` | list<[ResponseVersion](shapes-1.md#responseversion)> | no |  | Ordered list of response version history entries, oldest first. |

### ReportDetail

- Kind: structure
- Full detail for report resource metadata.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | pattern `^report-[a-zA-Z0-9]{16}$` | Unique resource ID for the report resource. |
| `name` | string | no | length 1..256; pattern `^[a-zA-Z0-9_\-\s]*$` | Name for the report resource. |
| `description` | string | no | length 1..2048; pattern `^[^<>]*$` | Description for the report resource. |
| `periodStart` | timestamp | no |  | Timestamp indicating the report resource effective start. |
| `periodEnd` | timestamp | no |  | Timestamp indicating the report resource effective end. |
| `createdAt` | timestamp | no |  | Timestamp indicating when the report resource was created. |
| `lastModifiedAt` | timestamp | no |  | Timestamp indicating when the report resource was last modified. |
| `deletedAt` | timestamp | no |  | Timestamp indicating when the report resource was deleted. |
| `state` | [PublishedState](shapes-1.md#publishedstate) | no |  | Current state of the report resource |
| `arn` | string | no | length 1..2048; pattern `^[^<>]*$` | ARN for the report resource. |
| `series` | string | no | length 1..256; pattern `^[a-zA-Z0-9_\-\s]*$` | Series for the report resource. |
| `category` | string | no | length 1..256; pattern `^[a-zA-Z0-9_\-\s]*$` | Category for the report resource. |
| `companyName` | string | no | length 1..256; pattern `^[a-zA-Z0-9_\-\s]*$` | Associated company name for the report resource. |
| `productName` | string | no | length 1..256; pattern `^[a-zA-Z0-9_\-\s]*$` | Associated product name for the report resource. |
| `termArn` | string | no | length 1..2048; pattern `^[^<>]*$` | Unique resource ARN for term resource. |
| `version` | long | no | range 1.. | Version for the report resource. |
| `acceptanceType` | [AcceptanceType](shapes-1.md#acceptancetype) | no |  | Acceptance type for report. |
| `sequenceNumber` | long | no | range 1.. | Sequence number to enforce optimistic locking. |
| `uploadState` | [UploadState](shapes-1.md#uploadstate) | no |  | The current state of the document upload. |
| `statusMessage` | string | no |  | The message associated with the current upload state. |

### ReportSummary

- Kind: structure
- Summary for report resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | pattern `^report-[a-zA-Z0-9]{16}$` | Unique resource ID for the report resource. |
| `name` | string | no | length 1..256; pattern `^[a-zA-Z0-9_\-\s]*$` | Name for the report resource. |
| `state` | [PublishedState](shapes-1.md#publishedstate) | no |  | Current state of the report resource. |
| `arn` | string | no | length 1..2048; pattern `^[^<>]*$` | ARN for the report resource. |
| `version` | long | no | range 1.. | Version for the report resource. |
| `uploadState` | [UploadState](shapes-1.md#uploadstate) | no |  | The current state of the document upload. |
| `description` | string | no | length 1..2048; pattern `^[^<>]*$` | Description for the report resource. |
| `periodStart` | timestamp | no |  | Timestamp indicating the report resource effective start. |
| `periodEnd` | timestamp | no |  | Timestamp indicating the report resource effective end. |
| `series` | string | no | length 1..256; pattern `^[a-zA-Z0-9_\-\s]*$` | Series for the report resource. |
| `category` | string | no | length 1..256; pattern `^[a-zA-Z0-9_\-\s]*$` | Category for the report resource. |
| `companyName` | string | no | length 1..256; pattern `^[a-zA-Z0-9_\-\s]*$` | Associated company name for the report resource. |
| `productName` | string | no | length 1..256; pattern `^[a-zA-Z0-9_\-\s]*$` | Associated product name for the report resource. |
| `statusMessage` | string | no |  | The message associated with the current upload state. |
| `acceptanceType` | [AcceptanceType](shapes-1.md#acceptancetype) | no |  | Acceptance type for report. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- Request references a resource which does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `resourceId` | string | yes |  | Identifier of the affected resource. |
| `resourceType` | string | yes |  | Type of the affected resource. |

### ResponseVersion

- Kind: structure
- A versioned snapshot of a response edit.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `responseText` | string | yes | length 1..2048; pattern `^[^<>]*$` | The response text for this version. |
| `timestamp` | timestamp | yes |  | ISO 8601 timestamp of when this edit was made. |

### ReviewType

- Kind: enum

| Value | Description |
|---|---|
| `HUMAN` |  |
| `AI` |  |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- Request would cause a service quota to be exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `resourceId` | string | yes |  | Identifier of the affected resource. |
| `resourceType` | string | yes |  | Type of the affected resource. |
| `serviceCode` | string | yes |  | Code for the affected service. |
| `quotaCode` | string | yes |  | Code for the affected quota. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- Request was denied due to request throttling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `serviceCode` | string | no |  | Code for the affected service. |
| `quotaCode` | string | no |  | Code for the affected quota. |
| `retryAfterSeconds` | integer | no |  | Number of seconds in which the caller can retry the request. |

### UploadState

- Kind: enum

| Value | Description |
|---|---|
| `PROCESSING` |  |
| `COMPLETE` |  |
| `FAILED` |  |
| `FAULT` |  |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- Request fails to satisfy the constraints specified by an AWS service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `reason` | string | yes |  | Reason the request failed validation. |
| `fieldList` | list<[ValidationExceptionField](shapes-1.md#validationexceptionfield)> | no |  | The field that caused the error, if applicable. |

### ValidationExceptionField

- Kind: structure
- Validation exception message and name.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | Name of validation exception. |
| `message` | string | yes |  | Message describing why the field failed validation. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/artifact/service/2018-05-10/artifact-2018-05-10.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
