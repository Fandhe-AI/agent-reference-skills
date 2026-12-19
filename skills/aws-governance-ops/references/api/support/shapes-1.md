---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/support/service/2013-04-15/support-2013-04-15.json
---

# AWS Support data types (support)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `support`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/support/service/2013-04-15/support-2013-04-15.json#L3217-L3228 (shape `DryRunOperationException`, lines 3217-3228 of the model file, verbatim):

```json
    "com.amazonaws.support#DryRunOperationException": {
      "type": "structure",
      "members": {
        "message": {
          "target": "com.amazonaws.support#ErrorMessage"
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>The request was valid, but the operation wasn't performed because <code>dryRun</code> was\n         set to <code>true</code>.</p>",
        "smithy.api#error": "client"
      }
    },
```

## Options / Props

### Attachment

- Kind: structure
- An attachment to a case communication. The attachment consists of the file name and the content of the file. Each attachment file size should not exceed 5 MB. File types that are supported include the following: pdf, jpeg,.doc, .log, .text

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `fileName` | string | no |  | The name of the attachment file. |
| `data` | blob | no |  | The content of the attachment file. |

### AttachmentDetails

- Kind: structure
- The file name and ID of an attachment to a case communication. You can use the ID to retrieve the attachment with the DescribeAttachment operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `attachmentId` | string | no |  | The ID of the attachment. |
| `fileName` | string | no |  | The file name of the attachment. |

### AttachmentIdNotFound

- Kind: structure (error, client)
- An attachment with the specified ID could not be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | An attachment with the specified ID could not be found. |

### AttachmentLimitExceeded

- Kind: structure (error, client)
- The limit for the number of attachment sets created in a short period of time has been exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The limit for the number of attachment sets created in a short period of time has been exceeded. |

### AttachmentSetExpired

- Kind: structure (error, client)
- The expiration time of the attachment set has passed. The set expires 1 hour after it is created.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The expiration time of the attachment set has passed. The set expires one hour after it is created. |

### AttachmentSetIdNotFound

- Kind: structure (error, client)
- An attachment set with the specified ID could not be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | An attachment set with the specified ID could not be found. |

### AttachmentSetSizeLimitExceeded

- Kind: structure (error, client)
- A limit for the size of an attachment set has been exceeded. The limits are three attachments and 5 MB per attachment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A limit for the size of an attachment set has been exceeded. The limits are three attachments and 5 MB per attachment. |

### CaseCreationLimitExceeded

- Kind: structure (error, client)
- The case creation limit for the account has been exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | An error message that indicates that you have exceeded the number of cases you can have open. |

### CaseDetails

- Kind: structure
- A JSON-formatted object that contains the metadata for a support case. It is contained in the response from a DescribeCases request. CaseDetails contains the following fields:<br>- caseId - The support case ID requested or returned in the call. The case ID is an alphanumeric string formatted as shown in this example: case-12345678910-exen-2025-c4c1d2bf33c5cf47.<br>- categoryCode - The category of problem for the support case. Corresponds to the `CategoryCode` values returned by a call to DescribeServices.<br>- displayId - The identifier for the case on pages in the Amazon Web Services Support Center.<br>- language - The language in which Amazon Web Services Support handles the case. Amazon Web Services Support currently supports Chinese (“zh”), English ("en"), Japanese ("ja") , Chinese ("zh"), Spanish ("es"), Portuguese ("pt"), French ("fr"), Korean (“ko”), and Turkish ("tr"). You must specify the ISO 639-1 code for the `language` parameter if you want support in that language.<br>- nextToken - A resumption point for pagination.<br>- recentCommunications - One or more Communication objects. Fields of these objects are `attachments`, `body`, `caseId`, `submittedBy`, and `timeCreated`.<br>- serviceCode - The identifier for the Amazon Web Services service that corresponds to the service code defined in the call to DescribeServices.<br>- severityCode - The severity code assigned to the case. Contains one of the values returned by the call to DescribeSeverityLevels. The possible values are: `low`, `normal`, `high`, `urgent`, and `critical`.<br>- status - The status of the case in the Amazon Web Services Support Center. Valid values:<br>- `all-open`<br>- `customer-action-completed`<br>- `opened`<br>- `pending-customer-action`<br>- `reopened`<br>- `resolved`<br>- `unassigned`<br>- `work-in-progress`<br>- subject - The subject line of the case.<br>- submittedBy - The email address of the account that submitted the case.<br>- timeCreated - The time the case was created, in ISO-8601 format.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `caseId` | string | no |  | The support case ID requested or returned in the call. The case ID is an alphanumeric string formatted as shown in this example: case-12345678910-exen-2025-c4c1d2bf33c5cf47 |
| `displayId` | string | no |  | The ID displayed for the case in the Amazon Web Services Support Center. This is a numeric string. |
| `subject` | string | no |  | The subject line for the case in the Amazon Web Services Support Center. |
| `status` | string | no |  | The status of the case.<br>Valid values:<br>- `all-open`<br>- `customer-action-completed`<br>- `opened`<br>- `pending-customer-action`<br>- `reopened`<br>- `resolved`<br>- `unassigned`<br>- `work-in-progress` |
| `serviceCode` | string | no |  | The code for the Amazon Web Services service. You can get a list of codes and the corresponding service names by calling DescribeServices. |
| `categoryCode` | string | no |  | The category of problem for the support case. |
| `severityCode` | string | no |  | The code for the severity level returned by the call to DescribeSeverityLevels. |
| `submittedBy` | string | no |  | The email address of the account that submitted the case. |
| `timeCreated` | string | no |  | The time that the case was created in the Amazon Web Services Support Center. |
| `recentCommunications` | [RecentCaseCommunications](shapes-1.md#recentcasecommunications) | no |  | The five most recent communications between you and Amazon Web Services Support Center, including the IDs of any attachments to the communications. Also includes a `nextToken` that you can use to retrieve earlier communications. |
| `ccEmailAddresses` | list<string> | no | length 0..10 | The email addresses that receive copies of communication about the case. |
| `language` | string | no |  | The language in which Amazon Web Services Support handles the case. Amazon Web Services Support currently supports Chinese (“zh”), English ("en"), Japanese ("ja") , Chinese ("zh"), Spanish ("es"), Portuguese ("pt"), French ("fr"), Korean (“ko”), and Turkish ("tr"). You must specify the ISO 639-1 code for the `language` parameter if you want support in that language. |

### CaseIdNotFound

- Kind: structure (error, client)
- The requested `caseId` couldn't be located.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The requested `CaseId` could not be located. |

### Category

- Kind: structure
- A JSON-formatted name/value pair that represents the category name and category code of the problem, selected from the DescribeServices response for each Amazon Web Services service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `code` | string | no |  | The category code for the support case. |
| `name` | string | no |  | The category name for the support case. |

### Communication

- Kind: structure
- A communication associated with a support case. The communication consists of the case ID, the message body, attachment information, the submitter of the communication, and the date and time of the communication.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `caseId` | string | no |  | The support case ID requested or returned in the call. The case ID is an alphanumeric string formatted as shown in this example: case-12345678910-exen-2025-c4c1d2bf33c5cf47 |
| `body` | string | no | length 1..8000 | The text of the communication between the customer and Amazon Web Services Support. |
| `submittedBy` | string | no |  | The identity of the account that submitted, or responded to, the support case. Customer entries include the IAM role as well as the email address (for example, "AdminRole (Role) \<janedoe@example.com>). Entries from the Amazon Web Services Support team display "Amazon Web Services," and don't show an email address. |
| `timeCreated` | string | no |  | The time the communication was created. |
| `attachments` | list<[AttachmentDetails](shapes-1.md#attachmentdetails)> | no |  | Information about all attachments on the case communication. This includes attachments added through `AddAttachmentsToSet` and attachments uploaded through `GetAttachmentUploadLinks`.<br>Use this field to enumerate every attachment on the communication. To download an attachment listed in this field, use GetAttachmentDownloadLink. `GetAttachmentDownloadLink` returns a presigned URL that works for attachments of any size. |
| `attachmentSet` | list<[AttachmentDetails](shapes-1.md#attachmentdetails)> | no |  | Information about the attachments to the case communication that are 5 MB or smaller. This field doesn't include attachments larger than 5 MB. To enumerate every attachment on the communication, including attachments larger than 5 MB, use the `attachments` field instead. |

### CommunicationTypeOptions

- Kind: structure
- A JSON-formatted object that contains the CommunicationTypeOptions for creating a case for a certain communication channel. It is contained in the response from a DescribeCreateCaseOptions request. CommunicationTypeOptions contains the following fields:<br>- datesWithoutSupport - A JSON-formatted list containing date and time ranges for periods without support in UTC time. Date and time format is RFC 3339 : 'yyyy-MM-dd'T'HH:mm:ss.SSSZZ'.<br>- supportedHours - A JSON-formatted list containing time ranges when support are available. Time format is RFC 3339 : 'HH:mm:ss.SSS'.<br>- type - A string value indicating the communication type that the aforementioned rules apply to. At the moment the type value can assume one of 3 values at the moment `chat`, `web` and `call`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | string | no |  | A string value indicating the communication type. At the moment the type value can assume one of 3 values at the moment chat, web and call. |
| `supportedHours` | list<[SupportedHour](shapes-1.md#supportedhour)> | no |  | A JSON-formatted list containing time ranges when support is available. |
| `datesWithoutSupport` | list<[DateInterval](shapes-1.md#dateinterval)> | no |  | A JSON-formatted list containing date and time ranges for periods without support |

### CompletedUpload

- Kind: structure
- Identifies a single uploaded part of a multipart attachment upload. Pass a list of `CompletedUpload` objects to CompleteAttachmentUpload to finalize the upload.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `partIndex` | integer | yes |  | The index of the uploaded part. This is the same `partIndex` value returned for the corresponding entry in the `uploadUrls` field of the `GetAttachmentUploadLinks` response. |
| `eTag` | string | yes | length 1..256 | The ETag returned in the response headers when the part was uploaded to Amazon S3. The `ETag` value identifies the part contents. |

### DateInterval

- Kind: structure
- Date and time (UTC) format in RFC 3339 : 'yyyy-MM-dd'T'HH:mm:ss.SSSZZ'.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `startDateTime` | string | no | length 8..30 | A JSON object containing start and date time (UTC). Date and time format is RFC 3339 : 'yyyy-MM-dd'T'HH:mm:ss.SSSZZ'. |
| `endDateTime` | string | no | length 8..30 | End Date Time (UTC). RFC 3339 format : 'yyyy-MM-dd'T'HH:mm:ss.SSSZZ'. |

### DescribeAttachmentLimitExceeded

- Kind: structure (error, client)
- The limit for the number of DescribeAttachment requests in a short period of time has been exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The limit for the number of DescribeAttachment requests in a short period of time has been exceeded. |

### DownloadUrl

- Kind: structure
- A presigned URL for downloading an attachment, along with the date and time the URL expires. Returned by GetAttachmentDownloadLink.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `url` | string | yes | length 8..; pattern `^https://[a-zA-Z0-9][a-zA-Z0-9.-]*[a-zA-Z0-9]\.[a-zA-Z]{2,}(/.*)?$` | The presigned HTTPS URL that you can use to download the attachment. Download URLs are served from `downloadv1.attachments.support.{region}.amazonaws.com`. The `downloadv1` prefix is subject to change. |
| `expiryDate` | string | yes | length 8..30 | The date and time, in ISO-8601 format, when the presigned URL expires. Download the attachment before this time. |

### DryRunOperationException

- Kind: structure (error, client)
- The request was valid, but the operation wasn't performed because `dryRun` was set to `true`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InternalServerError

- Kind: structure (error, server)
- An internal server error occurred.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | An internal server error occurred. |

### RecentCaseCommunications

- Kind: structure
- The five most recent communications associated with the case.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `communications` | list<[Communication](shapes-1.md#communication)> | no |  | The five most recent communications associated with the case. |
| `nextToken` | string | no |  | A resumption point for pagination. |

### Service

- Kind: structure
- Information about an Amazon Web Services service returned by the DescribeServices operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `code` | string | no |  | The code for an Amazon Web Services service returned by the DescribeServices response. The `name` element contains the corresponding friendly name. |
| `name` | string | no |  | The friendly name for an Amazon Web Services service. The `code` element contains the corresponding code. |
| `categories` | list<[Category](shapes-1.md#category)> | no |  | A list of categories that describe the type of support issue a case describes. Categories consist of a category name and a category code. Category names and codes are passed to Amazon Web Services Support when you call CreateCase. |

### SeverityLevel

- Kind: structure
- A code and name pair that represents the severity level of a support case. The available values depend on the support plan for the account. For more information, see [Choosing a severity](https://docs.aws.amazon.com/awssupport/latest/user/case-management.html#choosing-severity) in the Amazon Web Services Support User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `code` | string | no |  | The code for case severity level.<br>Valid values: `low` \| `normal` \| `high` \| `urgent` \| `critical` |
| `name` | string | no |  | The name of the severity level that corresponds to the severity level code.<br>Note:<br>The values returned by the API are different from the values that appear in the Amazon Web Services Support Center. For example, the API uses the code `low`, but the name appears as General guidance in Support Center.<br>The following are the API code names and how they appear in the console:<br>- `low` - General guidance<br>- `normal` - System impaired<br>- `high` - Production system impaired<br>- `urgent` - Production system down<br>- `critical` - Business-critical system down<br>For more information, see [Choosing a severity](https://docs.aws.amazon.com/awssupport/latest/user/case-management.html#choosing-severity) in the Amazon Web Services Support User Guide. |

### SupportedHour

- Kind: structure
- Time range object with `startTime` and `endTime` range in RFC 3339 format. `'HH:mm:ss.SSS'`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `startTime` | string | no |  | Start Time. RFC 3339 format `'HH:mm:ss.SSS'`. |
| `endTime` | string | no |  | End Time. RFC 3339 format `'HH:mm:ss.SSS'`. |

### SupportedLanguage

- Kind: structure
- A JSON-formatted object that contains the available ISO 639-1 language `code`, `language` name and langauge `display` value. The language code is what should be used in the CreateCase call.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `code` | string | no |  | 2 digit ISO 639-1 code. e.g. `en` |
| `language` | string | no |  | Full language description e.g. `ENGLISH` |
| `display` | string | no |  | Language display value e.g. `ENGLISH` |

### ThrottlingException

- Kind: structure (error, client, HTTP 400)
- You have exceeded the maximum allowed TPS (Transactions Per Second) for the operations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |
| `throttlingReasons` | list<[ThrottlingReason](shapes-1.md#throttlingreason)> | no |  | A list of one or more reasons that the request was throttled. |

### ThrottlingReason

- Kind: structure
- Information about why a request was throttled.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `reason` | string | no |  | The reason that the request was throttled. |
| `resource` | string | no |  | The resource that caused the request to be throttled. |

### TrustedAdvisorCategorySpecificSummary

- Kind: structure
- The container for summary information that relates to the category of the Trusted Advisor check.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `costOptimizing` | [TrustedAdvisorCostOptimizingSummary](shapes-1.md#trustedadvisorcostoptimizingsummary) | no |  | The summary information about cost savings for a Trusted Advisor check that is in the Cost Optimizing category. |

### TrustedAdvisorCheckDescription

- Kind: structure
- The description and metadata for a Trusted Advisor check.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes |  | The unique identifier for the Trusted Advisor check. |
| `name` | string | yes |  | The display name for the Trusted Advisor check. |
| `description` | string | yes |  | The description of the Trusted Advisor check, which includes the alert criteria and recommended operations (contains HTML markup). |
| `category` | string | yes |  | The category of the Trusted Advisor check. |
| `metadata` | list<string> | yes |  | The column headings for the data returned by the Trusted Advisor check. The order of the headings corresponds to the order of the data in the Metadata element of the TrustedAdvisorResourceDetail for the check. Metadata contains all the data that is shown in the Excel download, even in those cases where the UI shows just summary data. |

### TrustedAdvisorCheckRefreshStatus

- Kind: structure
- The refresh status of a Trusted Advisor check.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `checkId` | string | yes |  | The unique identifier for the Trusted Advisor check. |
| `status` | string | yes |  | The status of the Trusted Advisor check for which a refresh has been requested:<br>- `none` - The check is not refreshed or the non-success status exceeds the timeout<br>- `enqueued` - The check refresh requests has entered the refresh queue<br>- `processing` - The check refresh request is picked up by the rule processing engine<br>- `success` - The check is successfully refreshed<br>- `abandoned` - The check refresh has failed |
| `millisUntilNextRefreshable` | long | yes | model default `0` | The amount of time, in milliseconds, until the Trusted Advisor check is eligible for refresh. |

### TrustedAdvisorCheckResult

- Kind: structure
- The results of a Trusted Advisor check returned by DescribeTrustedAdvisorCheckResult.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `checkId` | string | yes |  | The unique identifier for the Trusted Advisor check. |
| `timestamp` | string | yes |  | The time of the last refresh of the check. |
| `status` | string | yes |  | The alert status of the check: "ok" (green), "warning" (yellow), "error" (red), or "not_available". |
| `resourcesSummary` | [TrustedAdvisorResourcesSummary](shapes-1.md#trustedadvisorresourcessummary) | yes |  |  |
| `categorySpecificSummary` | [TrustedAdvisorCategorySpecificSummary](shapes-1.md#trustedadvisorcategoryspecificsummary) | yes |  | Summary information that relates to the category of the check. Cost Optimizing is the only category that is currently supported. |
| `flaggedResources` | list<[TrustedAdvisorResourceDetail](shapes-1.md#trustedadvisorresourcedetail)> | yes |  | The details about each resource listed in the check result. |

### TrustedAdvisorCheckSummary

- Kind: structure
- A summary of a Trusted Advisor check result, including the alert status, last refresh, and number of resources examined.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `checkId` | string | yes |  | The unique identifier for the Trusted Advisor check. |
| `timestamp` | string | yes |  | The time of the last refresh of the check. |
| `status` | string | yes |  | The alert status of the check: "ok" (green), "warning" (yellow), "error" (red), or "not_available". |
| `hasFlaggedResources` | boolean | no | model default `false` | Specifies whether the Trusted Advisor check has flagged resources. |
| `resourcesSummary` | [TrustedAdvisorResourcesSummary](shapes-1.md#trustedadvisorresourcessummary) | yes |  |  |
| `categorySpecificSummary` | [TrustedAdvisorCategorySpecificSummary](shapes-1.md#trustedadvisorcategoryspecificsummary) | yes |  | Summary information that relates to the category of the check. Cost Optimizing is the only category that is currently supported. |

### TrustedAdvisorCostOptimizingSummary

- Kind: structure
- The estimated cost savings that might be realized if the recommended operations are taken.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `estimatedMonthlySavings` | double | yes | model default `0` | The estimated monthly savings that might be realized if the recommended operations are taken. |
| `estimatedPercentMonthlySavings` | double | yes | model default `0` | The estimated percentage of savings that might be realized if the recommended operations are taken. |

### TrustedAdvisorResourceDetail

- Kind: structure
- Contains information about a resource identified by a Trusted Advisor check.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | string | yes |  | The status code for the resource identified in the Trusted Advisor check. |
| `region` | string | no |  | The Amazon Web Services Region in which the identified resource is located. |
| `resourceId` | string | yes |  | The unique identifier for the identified resource. |
| `isSuppressed` | boolean | no | model default `false` | Specifies whether the Amazon Web Services resource was ignored by Trusted Advisor because it was marked as suppressed by the user. |
| `metadata` | list<string> | yes |  | Additional information about the identified resource. The exact metadata and its order can be obtained by inspecting the TrustedAdvisorCheckDescription object returned by the call to DescribeTrustedAdvisorChecks. Metadata contains all the data that is shown in the Excel download, even in those cases where the UI shows just summary data. |

### TrustedAdvisorResourcesSummary

- Kind: structure
- Details about Amazon Web Services resources that were analyzed in a call to Trusted Advisor DescribeTrustedAdvisorCheckSummaries.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourcesProcessed` | long | yes | model default `0` | The number of Amazon Web Services resources that were analyzed by the Trusted Advisor check. |
| `resourcesFlagged` | long | yes | model default `0` | The number of Amazon Web Services resources that were flagged (listed) by the Trusted Advisor check. |
| `resourcesIgnored` | long | yes | model default `0` | The number of Amazon Web Services resources ignored by Trusted Advisor because information was unavailable. |
| `resourcesSuppressed` | long | yes | model default `0` | The number of Amazon Web Services resources ignored by Trusted Advisor because they were marked as suppressed by the user. |

### UploadIdNotFound

- Kind: structure (error, client)
- The specified `uploadId` couldn't be located.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### UploadProgress

- Kind: structure
- The progress of a multipart attachment upload, returned by DescribeAttachmentUploadStatus.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `totalParts` | integer | no |  | The total number of parts that the file is split into. |
| `completedPartsCount` | integer | no |  | The number of parts that have been successfully uploaded. |

### UploadRange

- Kind: structure
- The range of part indexes for which to return presigned upload URLs from GetAttachmentUploadLinks.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `startIndex` | integer | yes | range 1.. | The starting part index of the range, inclusive. Part indexes start at 1. |
| `endIndex` | integer | no | range 2.. | The ending part index of the range, exclusive. The range is half-open: `startIndex` is inclusive and `endIndex` is exclusive. For example, a range with `startIndex` of 1 and `endIndex` of 4 requests URLs for parts 1, 2, and 3. The range size (`endIndex` - `startIndex`) must not exceed 10. If you omit `endIndex`, the service defaults to `startIndex` + 10, capped by the total number of parts. |

### UploadStatus

- Kind: enum

| Value | Description |
|---|---|
| `attachment-ready` |  |
| `attachment-not-ready` |  |
| `failed` |  |

### UploadUrl

- Kind: structure
- A presigned URL for uploading a single part of a multipart attachment upload, along with the part index and the date and time the URL expires. Returned by GetAttachmentUploadLinks.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `url` | string | yes | length 8..; pattern `^https://[a-zA-Z0-9][a-zA-Z0-9.-]*[a-zA-Z0-9]\.[a-zA-Z]{2,}(/.*)?$` | The presigned HTTPS URL that you use to upload a single part with HTTP `PUT`. Upload URLs are served from `uploadv1.attachments.support.{region}.amazonaws.com`. The `uploadv1` prefix is subject to change. |
| `partIndex` | integer | yes | model default `0` | The index of the part that this URL uploads. |
| `expiryDate` | string | yes | length 8..30 | The date and time, in ISO-8601 format, when the presigned URL expires. Upload the part before this time. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/support/service/2013-04-15/support-2013-04-15.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
