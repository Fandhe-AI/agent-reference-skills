---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/support/service/2013-04-15/support-2013-04-15.json
---

# AWS Support operations (support)

## Signature / Usage

Operations of `support` (sdkId `Support`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AddAttachmentsToSet`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: AWSSupport_20130415.AddAttachmentsToSet
```

## Options / Props

### `AddAttachmentsToSet`

- Adds one or more attachments to an attachment set.<br>An attachment set is a temporary container for attachments that you add to a case or case communication. The set is available for 1 hour after it's created. The `expiryTime` returned in the response is when the set expires.<br>Note:<br>- You must have an Amazon Web Services Business Support+, Amazon Web Services Enterprise Support, or Amazon Web Services Unified Operations plan to use the Amazon Web Services Support API. If you're in an Amazon Web Services Region that doesn't offer one of these Amazon Web Services Support plans, or if you haven't transitioned to one of these plans, you can use the Amazon Web Services Support API with a Business, Enterprise On-Ramp, or Enterprise Support plan.<br>- If you call the Amazon Web Services Support API from an account that doesn't have an Amazon Web Services Business Support+, Amazon Web Services Enterprise Support, or Amazon Web Services Unified Operations plan, the `SubscriptionRequiredException` error message appears. For information about changing your support plan, see [Amazon Web Services Support](http://aws.amazon.com/premiumsupport/).
- HTTP: `POST /` with `X-Amz-Target: AWSSupport_20130415.AddAttachmentsToSet`
- CLI: `aws support add-attachments-to-set`
- boto3: `add_attachments_to_set` (client `support`)
- IAM actions: `support:AddAttachmentsToSet`

Request (`AddAttachmentsToSetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `attachmentSetId` | string | no |  | The ID of the attachment set. If an `attachmentSetId` is not specified, a new attachment set is created, and the ID of the set is returned in the response. If an `attachmentSetId` is specified, the attachments are added to the specified set, if it exists. |
| `attachments` | list<[Attachment](shapes-1.md#attachment)> | yes |  | One or more attachments to add to the set. You can add up to three attachments per set. The size limit is 5 MB per attachment.<br>In the `Attachment` object, use the `data` parameter to specify the contents of the attachment file. In the previous request syntax, the value for `data` appear as `blob`, which is represented as a base64-encoded string. The value for `fileName` is the name of the attachment, such as `troubleshoot-screenshot.png`. |
| `dryRun` | boolean | no |  | Specifies whether to validate the request without actually adding the attachments. When set to `true`, the request is validated but no attachments are stored, and the operation returns a `DryRunOperationException`. When omitted or set to `false`, the request runs normally. |

Response (`AddAttachmentsToSetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `attachmentSetId` | string |  | The ID of the attachment set. If an `attachmentSetId` was not specified, a new attachment set is created, and the ID of the set is returned in the response. If an `attachmentSetId` was specified, the attachments are added to the specified set, if it exists. |
| `expiryTime` | string |  | The time and date when the attachment set expires. |

Errors: [`AttachmentLimitExceeded`](shapes-1.md#attachmentlimitexceeded), [`AttachmentSetExpired`](shapes-1.md#attachmentsetexpired), [`AttachmentSetIdNotFound`](shapes-1.md#attachmentsetidnotfound), [`AttachmentSetSizeLimitExceeded`](shapes-1.md#attachmentsetsizelimitexceeded), [`DryRunOperationException`](shapes-1.md#dryrunoperationexception), [`InternalServerError`](shapes-1.md#internalservererror)

### `AddCommunicationToCase`

- Adds additional customer communication to a Amazon Web Services Support case. Use the `caseId` parameter to identify the case to which to add communication. To list a set of email addresses to copy on the communication, use the `ccEmailAddresses` parameter. The `communicationBody` value contains the text of the communication.<br>To attach files larger than 5 MB to the communication, use the `uploadIds` parameter.<br>Important:<br>Amazon Web Services Support automatically redacts sensitive information from support cases to protect your data. The following information is replaced with `[REDACTED_BY_Amazon Web Services]` and is not stored:<br>- Amazon Web Services secret keys - The complete key is replaced. Example: `[REDACTED_BY_Amazon Web Services]`<br>- Private keys - The complete key is replaced. Example: `[REDACTED_BY_Amazon Web Services]`<br>- Credit card numbers - The number is redacted, but the last 4 digits remain. Example: `[REDACTED_BY_Amazon Web Services]-7016`<br>This sensitive information is never required by Amazon Web Services Support.<br>Note:<br>- You must have an Amazon Web Services Business Support+, Amazon Web Services Enterprise Support, or Amazon Web Services Unified Operations plan to use the Amazon Web Services Support API. If you're in an Amazon Web Services Region that doesn't offer one of these Amazon Web Services Support plans, or if you haven't transitioned to one of these plans, you can use the Amazon Web Services Support API with a Business, Enterprise On-Ramp, or Enterprise Support plan.<br>- If you call the Amazon Web Services Support API from an account that doesn't have an Amazon Web Services Business Support+, Amazon Web Services Enterprise Support, or Amazon Web Services Unified Operations plan, the `SubscriptionRequiredException` error message appears. For information about changing your support plan, see [Amazon Web Services Support](http://aws.amazon.com/premiumsupport/).
- HTTP: `POST /` with `X-Amz-Target: AWSSupport_20130415.AddCommunicationToCase`
- CLI: `aws support add-communication-to-case`
- boto3: `add_communication_to_case` (client `support`)
- IAM actions: `support:AddCommunicationToCase`

Request (`AddCommunicationToCaseRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `caseId` | string | no |  | The support case ID requested or returned in the call. The case ID is an alphanumeric string formatted as shown in this example: case-12345678910-exen-2025-c4c1d2bf33c5cf47 |
| `communicationBody` | string | yes | length 1..8000 | The body of an email communication to add to the support case. |
| `ccEmailAddresses` | list<string> | no | length 0..10 | The email addresses in the CC line of an email to be added to the support case. |
| `attachmentSetId` | string | no |  | The ID of a set of one or more attachments for the communication to add to the case. Create the set by calling AddAttachmentsToSet. Each attachment in the set must be 5 MB or smaller. To attach files larger than 5 MB, use `uploadIds`. |
| `uploadIds` | list<string> | no | length 0..10 | A list of upload IDs that identify attachments to add to the case. Each `uploadId` is returned by the GetAttachmentUploadLinks operation. The upload must reach the `attachment-ready` state by calling CompleteAttachmentUpload before it can be passed here. Use `uploadIds` to attach files of any supported size, including files larger than 5 MB. |
| `dryRun` | boolean | no |  | Specifies whether to validate the request without actually adding the communication to the case. When set to `true`, the request is validated but the communication isn't added, and the operation returns a `DryRunOperationException`. When omitted or set to `false`, the request runs normally. |

Response (`AddCommunicationToCaseResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `result` | boolean | model default `false` | True if AddCommunicationToCase succeeds. Otherwise, returns an error. |

Errors: [`AttachmentSetExpired`](shapes-1.md#attachmentsetexpired), [`AttachmentSetIdNotFound`](shapes-1.md#attachmentsetidnotfound), [`CaseIdNotFound`](shapes-1.md#caseidnotfound), [`DryRunOperationException`](shapes-1.md#dryrunoperationexception), [`InternalServerError`](shapes-1.md#internalservererror)

### `CompleteAttachmentUpload`

- Completes an attachment upload that was started with GetAttachmentUploadLinks. After you upload a part of the file to its presigned Amazon S3 URL, call `CompleteAttachmentUpload` with the `partIndex` and `eTag` of that part. You can include one part per call, or multiple parts in a single call. After `CompleteAttachmentUpload` has been called for every part of the file, the service processes the upload asynchronously. The `attachment-ready` status might not be reflected immediately. Use DescribeAttachmentUploadStatus to poll for the `uploadStatus` to become `attachment-ready` before passing the `uploadId` to CreateCase or AddCommunicationToCase.
- HTTP: `POST /` with `X-Amz-Target: AWSSupport_20130415.CompleteAttachmentUpload`
- CLI: `aws support complete-attachment-upload`
- boto3: `complete_attachment_upload` (client `support`)
- IAM actions: `support:AddAttachmentsToSet`, `support:UploadAttachment`

Request (`CompleteAttachmentUploadRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `uploadId` | string | yes | length 1..2048 | The identifier associated with the upload to complete. |
| `completedUploads` | list<[CompletedUpload](shapes-1.md#completedupload)> | yes |  | The list of parts being reported as completed in this call. Each entry must contain the `partIndex` of an uploaded part and the `ETag` returned by Amazon S3 when that part was uploaded. |
| `dryRun` | boolean | no |  | Specifies whether to validate the request without actually completing the upload. When set to `true`, the request is validated but the upload isn't finalized, and the operation returns a `DryRunOperationException`. When omitted or set to `false`, the request runs normally. |

Response (`CompleteAttachmentUploadResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `uploadStatus` | [UploadStatus](shapes-1.md#uploadstatus) |  | The status of the multipart upload after the operation finalizes the attachment. Valid values: `attachment-ready`, `attachment-not-ready`, and `failed`. |

Errors: [`DryRunOperationException`](shapes-1.md#dryrunoperationexception), [`InternalServerError`](shapes-1.md#internalservererror), [`UploadIdNotFound`](shapes-1.md#uploadidnotfound)

### `CreateCase`

- Creates a case in the Amazon Web Services Support Center. This operation is similar to how you create a case in the Amazon Web Services Support Center [Create Case](https://console.aws.amazon.com/support/home#/case/create) page.<br>The Amazon Web Services Support API doesn't support requesting service limit increases. You can submit a service limit increase in the following ways:<br>- Submit a request from the Amazon Web Services Support Center [Create Case](https://console.aws.amazon.com/support/home#/case/create) page.<br>- Use the Service Quotas [RequestServiceQuotaIncrease](https://docs.aws.amazon.com/servicequotas/2019-06-24/apireference/API_RequestServiceQuotaIncrease.html) operation.<br>Important:<br>Amazon Web Services Support automatically redacts sensitive information from support cases to protect your data. The following information is replaced with `[REDACTED_BY_Amazon Web Services]` and is not stored:<br>- Amazon Web Services secret keys - The complete key is replaced. Example: `[REDACTED_BY_Amazon Web Services]`<br>- Private keys - The complete key is replaced. Example: `[REDACTED_BY_Amazon Web Services]`<br>- Credit card numbers - The number is redacted, but the last 4 digits remain. Example: `[REDACTED_BY_Amazon Web Services]-7016`<br>This sensitive information is never required by Amazon Web Services Support.<br>A successful `CreateCase` request returns a Amazon Web Services Support case number. You can use the DescribeCases operation and specify the case number to get existing Amazon Web Services Support cases. After you create a case, use the AddCommunicationToCase operation to add additional communication or attachments to an existing case.<br>The `caseId` is separate from the `displayId` that appears in the [Amazon Web Services Support Center](https://console.aws.amazon.com/support). Use the DescribeCases operation to get the `displayId`.<br>Note:<br>- You must have an Amazon Web Services Business Support+, Amazon Web Services Enterprise Support, or Amazon Web Services Unified Operations plan to use the Amazon Web Services Support API. If you're in an Amazon Web Services Region that doesn't offer one of these Amazon Web Services Support plans, or if you haven't transitioned to one of these plans, you can use the Amazon Web Services Support API with a Business, Enterprise On-Ramp, or Enterprise Support plan.<br>- If you call the Amazon Web Services Support API from an account that doesn't have an Amazon Web Services Business Support+, Amazon Web Services Enterprise Support, or Amazon Web Services Unified Operations plan, the `SubscriptionRequiredException` error message appears. For information about changing your support plan, see [Amazon Web Services Support](http://aws.amazon.com/premiumsupport/).
- HTTP: `POST /` with `X-Amz-Target: AWSSupport_20130415.CreateCase`
- CLI: `aws support create-case`
- boto3: `create_case` (client `support`)
- IAM actions: `support:CreateCase`

Request (`CreateCaseRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `subject` | string | yes |  | The title of the support case. The title appears in the Subject field on the Amazon Web Services Support Center [Create Case](https://console.aws.amazon.com/support/home#/case/create) page. |
| `serviceCode` | string | no | pattern `^[0-9a-z\-_]+$` | The code for the Amazon Web Services service. You can use the DescribeServices operation to get the possible `serviceCode` values. |
| `severityCode` | string | no |  | A value that indicates the urgency of the case. This value determines the response time according to your service level agreement with Amazon Web Services Support. You can use the DescribeSeverityLevels operation to get the possible values for `severityCode`.<br>For more information, see SeverityLevel and [Choosing a Severity](https://docs.aws.amazon.com/awssupport/latest/user/getting-started.html#choosing-severity) in the Amazon Web Services Support User Guide.<br>Note:<br>The availability of severity levels depends on the support plan for the Amazon Web Services account. |
| `categoryCode` | string | no |  | The category of problem for the support case. You also use the DescribeServices operation to get the category code for a service. Each Amazon Web Services service defines its own set of category codes. |
| `communicationBody` | string | yes | length 1..8000 | The communication body text that describes the issue. This text appears in the Description field on the Amazon Web Services Support Center [Create Case](https://console.aws.amazon.com/support/home#/case/create) page. |
| `ccEmailAddresses` | list<string> | no | length 0..10 | A list of email addresses that Amazon Web Services Support copies on case correspondence. Amazon Web Services Support identifies the account that creates the case when you specify your Amazon Web Services credentials in an HTTP POST method or use the [Amazon Web Services SDKs](http://aws.amazon.com/tools/). |
| `language` | string | no |  | The language in which Amazon Web Services Support handles the case. Amazon Web Services Support currently supports Chinese (“zh”), English ("en"), Japanese ("ja") , Chinese ("zh"), Spanish ("es"), Portuguese ("pt"), French ("fr"), Korean (“ko”), and Turkish ("tr"). You must specify the ISO 639-1 code for the `language` parameter if you want support in that language. |
| `issueType` | string | no |  | The type of issue for the case. You can specify `customer-service` or `technical`. If you don't specify a value, the default is `technical`. |
| `attachmentSetId` | string | no |  | The ID of a set of one or more attachments for the case. Create the set by using the AddAttachmentsToSet operation. Each attachment in the set must be 5 MB or smaller. To attach files larger than 5 MB, use `uploadIds`. |
| `uploadIds` | list<string> | no | length 0..10 | A list of upload IDs that identify attachments to add to the case. Each `uploadId` is returned by the GetAttachmentUploadLinks operation. The upload must reach the `attachment-ready` state by calling CompleteAttachmentUpload before it can be passed here. Use `uploadIds` to attach files of any supported size, including files larger than 5 MB. |
| `dryRun` | boolean | no |  | Specifies whether to validate the request without actually creating the case. When set to `true`, the request is validated but no case is created, and the operation returns a `DryRunOperationException`. When omitted or set to `false`, the request runs normally. |

Response (`CreateCaseResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `caseId` | string |  | The support case ID requested or returned in the call. The case ID is an alphanumeric string in the following format: case-12345678910-exen-2025-c4c1d2bf33c5cf47 |

Errors: [`AttachmentSetExpired`](shapes-1.md#attachmentsetexpired), [`AttachmentSetIdNotFound`](shapes-1.md#attachmentsetidnotfound), [`CaseCreationLimitExceeded`](shapes-1.md#casecreationlimitexceeded), [`DryRunOperationException`](shapes-1.md#dryrunoperationexception), [`InternalServerError`](shapes-1.md#internalservererror)

### `DescribeAttachment`

- Returns the attachment that has the specified ID. Attachments can include screenshots, error logs, or other files that describe your issue. Attachment IDs are generated by the case management system when you add an attachment to a case or case communication. Attachment IDs are returned in the AttachmentDetails objects that are returned by the DescribeCommunications operation.<br>Note:<br>- You must have an Amazon Web Services Business Support+, Amazon Web Services Enterprise Support, or Amazon Web Services Unified Operations plan to use the Amazon Web Services Support API. If you're in an Amazon Web Services Region that doesn't offer one of these Amazon Web Services Support plans, or if you haven't transitioned to one of these plans, you can use the Amazon Web Services Support API with a Business, Enterprise On-Ramp, or Enterprise Support plan.<br>- If you call the Amazon Web Services Support API from an account that doesn't have an Amazon Web Services Business Support+, Amazon Web Services Enterprise Support, or Amazon Web Services Unified Operations plan, the `SubscriptionRequiredException` error message appears. For information about changing your support plan, see [Amazon Web Services Support](http://aws.amazon.com/premiumsupport/).<br>Important:<br>`DescribeAttachment` can't return attachments larger than 5 MB. If the specified `attachmentId` refers to an attachment larger than 5 MB, the request fails with `InvalidParameterValueException`.<br>To download an attachment of any size, including attachments larger than 5 MB, use GetAttachmentDownloadLink. `GetAttachmentDownloadLink` returns an Amazon S3 presigned URL that you can use to download the attachment directly.
- HTTP: `POST /` with `X-Amz-Target: AWSSupport_20130415.DescribeAttachment`
- CLI: `aws support describe-attachment`
- boto3: `describe_attachment` (client `support`)
- IAM actions: `support:DescribeAttachment`

Request (`DescribeAttachmentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `attachmentId` | string | yes |  | The ID of the attachment to return. Attachment IDs are returned by the DescribeCommunications operation.<br>If the specified attachment is larger than 5 MB, this operation returns `InvalidParameterValueException`. To download attachments larger than 5 MB, use GetAttachmentDownloadLink. |
| `dryRun` | boolean | no |  | Specifies whether to validate the request without actually retrieving the attachment. When set to `true`, the request is validated but no attachment content is returned, and the operation returns a `DryRunOperationException`. When omitted or set to `false`, the request runs normally. |

Response (`DescribeAttachmentResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `attachment` | [Attachment](shapes-1.md#attachment) |  | This object includes the attachment content and file name.<br>In the previous response syntax, the value for the `data` parameter appears as `blob`, which is represented as a base64-encoded string. The value for `fileName` is the name of the attachment, such as `troubleshoot-screenshot.png`. |

Errors: [`AttachmentIdNotFound`](shapes-1.md#attachmentidnotfound), [`DescribeAttachmentLimitExceeded`](shapes-1.md#describeattachmentlimitexceeded), [`DryRunOperationException`](shapes-1.md#dryrunoperationexception), [`InternalServerError`](shapes-1.md#internalservererror)

### `DescribeAttachmentUploadStatus`

- Returns the current status, file name, and progress of a multipart attachment upload that was started with GetAttachmentUploadLinks. Use this operation to track where an upload is in the workflow. While parts are still being uploaded and reported through CompleteAttachmentUpload, the `uploadStatus` is `attachment-not-ready` and `uploadProgress` reports the total number of parts and how many have been completed so far. After every part has been reported and the service finishes processing the upload asynchronously, the `uploadStatus` becomes `attachment-ready` and the `uploadId` can be attached to a case through CreateCase or AddCommunicationToCase.<br>Note:<br>- You must have an Amazon Web Services Business Support+, Amazon Web Services Enterprise Support, or Amazon Web Services Unified Operations plan to use the Amazon Web Services Support API. If you're in an Amazon Web Services Region that doesn't offer one of these Amazon Web Services Support plans, or if you haven't transitioned to one of these plans, you can use the Amazon Web Services Support API with a Business, Enterprise On-Ramp, or Enterprise Support plan.<br>- If you call the Amazon Web Services Support API from an account that doesn't have an Amazon Web Services Business Support+, Amazon Web Services Enterprise Support, or Amazon Web Services Unified Operations plan, the `SubscriptionRequiredException` error message appears. For information about changing your support plan, see [Amazon Web Services Support](http://aws.amazon.com/premiumsupport/).
- HTTP: `POST /` with `X-Amz-Target: AWSSupport_20130415.DescribeAttachmentUploadStatus`
- CLI: `aws support describe-attachment-upload-status`
- boto3: `describe_attachment_upload_status` (client `support`)
- IAM actions: `support:AddAttachmentsToSet`, `support:UploadAttachment`

Request (`DescribeAttachmentUploadStatusRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `uploadId` | string | yes | length 1..2048 | The unique identifier for the upload. The `uploadId` is returned by GetAttachmentUploadLinks when you initiate the upload. |
| `dryRun` | boolean | no |  | Specifies whether to validate the request without actually returning upload status. When set to `true`, the request is validated but no status is returned, and the operation returns a `DryRunOperationException`. When omitted or set to `false`, the request runs normally. |

Response (`DescribeAttachmentUploadStatusResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `uploadStatus` | [UploadStatus](shapes-1.md#uploadstatus) |  | The current status of the multipart upload. Valid values: `attachment-ready`, `attachment-not-ready`, and `failed`. |
| `fileName` | string |  | The name of the file being uploaded, including the file extension. |
| `uploadProgress` | [UploadProgress](shapes-1.md#uploadprogress) |  | The progress of the multipart upload, including the total number of parts and the number of parts that have been successfully uploaded. |

Errors: [`DryRunOperationException`](shapes-1.md#dryrunoperationexception), [`InternalServerError`](shapes-1.md#internalservererror), [`UploadIdNotFound`](shapes-1.md#uploadidnotfound)

### `DescribeCases`

- Returns a list of cases that you specify by passing one or more case IDs. You can use the `afterTime` and `beforeTime` parameters to filter the cases by date. You can set values for the `includeResolvedCases` and `includeCommunications` parameters to specify how much information to return.<br>The response returns the following in JSON format:<br>- One or more [CaseDetails](https://docs.aws.amazon.com/awssupport/latest/APIReference/API_CaseDetails.html) data types.<br>- One or more `nextToken` values, which specify where to paginate the returned records represented by the `CaseDetails` objects.<br>Case data is available for 24 months after creation. If a case was created more than 24 months ago, a request might return an error.<br>Note:<br>- You must have an Amazon Web Services Business Support+, Amazon Web Services Enterprise Support, or Amazon Web Services Unified Operations plan to use the Amazon Web Services Support API. If you're in an Amazon Web Services Region that doesn't offer one of these Amazon Web Services Support plans, or if you haven't transitioned to one of these plans, you can use the Amazon Web Services Support API with a Business, Enterprise On-Ramp, or Enterprise Support plan.<br>- If you call the Amazon Web Services Support API from an account that doesn't have an Amazon Web Services Business Support+, Amazon Web Services Enterprise Support, or Amazon Web Services Unified Operations plan, the `SubscriptionRequiredException` error message appears. For information about changing your support plan, see [Amazon Web Services Support](http://aws.amazon.com/premiumsupport/).<br>Important:<br>Each Communication returned by this operation includes attachment information in two fields:<br>- `attachmentSet`: returns only attachments that are 5 MB or smaller. Attachments larger than 5 MB are not included in this field.<br>- `attachments`: returns all attachments regardless of size.<br>Amazon Web Services recommends that you use the `attachments` field and download each attachment with GetAttachmentDownloadLink, which supports attachments of any size. The `attachmentSet` field and DescribeAttachment return only attachments that are 5 MB or smaller.
- HTTP: `POST /` with `X-Amz-Target: AWSSupport_20130415.DescribeCases`
- CLI: `aws support describe-cases`
- boto3: `describe_cases` (client `support`)
- IAM actions: `support:DescribeCases`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `cases`, pageSize `maxResults`

Request (`DescribeCasesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `caseIdList` | list<string> | no | length 0..100 | A list of ID numbers of the support cases you want returned. The maximum number of cases is 100. |
| `displayId` | string | no |  | The ID displayed for a case in the Amazon Web Services Support Center user interface. |
| `afterTime` | string | no |  | The start date for a filtered date search on support case communications. Case communications are available for 24 months after creation. |
| `beforeTime` | string | no |  | The end date for a filtered date search on support case communications. Case communications are available for 24 months after creation. |
| `includeResolvedCases` | boolean | no | model default `false` | Specifies whether to include resolved support cases in the `DescribeCases` response. By default, resolved cases aren't included. |
| `nextToken` | string | no |  | A resumption point for pagination. |
| `maxResults` | integer | no | range 10..100 | The maximum number of results to return before paginating. |
| `language` | string | no |  | The language in which Amazon Web Services Support handles the case. Amazon Web Services Support currently supports Chinese (“zh”), English ("en"), Japanese ("ja") , Chinese ("zh"), Spanish ("es"), Portuguese ("pt"), French ("fr"), Korean (“ko”), and Turkish ("tr"). You must specify the ISO 639-1 code for the `language` parameter if you want support in that language. |
| `includeCommunications` | boolean | no |  | Specifies whether to include communications in the `DescribeCases` response. By default, communications are included. |
| `dryRun` | boolean | no |  | Specifies whether to validate the request without actually returning case data. When set to `true`, the request is validated but no cases are returned, and the operation returns a `DryRunOperationException`. When omitted or set to `false`, the request runs normally. |

Response (`DescribeCasesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `cases` | list<[CaseDetails](shapes-1.md#casedetails)> |  | The details for the cases that match the request. |
| `nextToken` | string |  | A resumption point for pagination. |

Errors: [`CaseIdNotFound`](shapes-1.md#caseidnotfound), [`DryRunOperationException`](shapes-1.md#dryrunoperationexception), [`InternalServerError`](shapes-1.md#internalservererror)

### `DescribeCommunications`

- Returns communications and attachments for one or more support cases. Use the `afterTime` and `beforeTime` parameters to filter by date. You can use the `caseId` parameter to restrict the results to a specific case.<br>Case data is available for 24 months after creation. If a case was created more than 24 months ago, a request for data might cause an error.<br>You can use the `maxResults` and `nextToken` parameters to control the pagination of the results. Set `maxResults` to the number of cases that you want to display on each page, and use `nextToken` to specify the resumption of pagination.<br>Note:<br>- You must have an Amazon Web Services Business Support+, Amazon Web Services Enterprise Support, or Amazon Web Services Unified Operations plan to use the Amazon Web Services Support API. If you're in an Amazon Web Services Region that doesn't offer one of these Amazon Web Services Support plans, or if you haven't transitioned to one of these plans, you can use the Amazon Web Services Support API with a Business, Enterprise On-Ramp, or Enterprise Support plan.<br>- If you call the Amazon Web Services Support API from an account that doesn't have an Amazon Web Services Business Support+, Amazon Web Services Enterprise Support, or Amazon Web Services Unified Operations plan, the `SubscriptionRequiredException` error message appears. For information about changing your support plan, see [Amazon Web Services Support](http://aws.amazon.com/premiumsupport/).<br>Important:<br>Each Communication returned by this operation includes attachment information in two fields:<br>- `attachmentSet`: returns only attachments that are 5 MB or smaller. Attachments larger than 5 MB are not included in this field.<br>- `attachments`: returns all attachments regardless of size.<br>Amazon Web Services recommends that you use the `attachments` field and download each attachment with GetAttachmentDownloadLink, which supports attachments of any size. The `attachmentSet` field and DescribeAttachment return only attachments that are 5 MB or smaller.
- HTTP: `POST /` with `X-Amz-Target: AWSSupport_20130415.DescribeCommunications`
- CLI: `aws support describe-communications`
- boto3: `describe_communications` (client `support`)
- IAM actions: `support:DescribeCommunications`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `communications`, pageSize `maxResults`

Request (`DescribeCommunicationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `caseId` | string | yes |  | The support case ID requested or returned in the call. The case ID is an alphanumeric string formatted as shown in this example: case-12345678910-exen-2025-c4c1d2bf33c5cf47 |
| `beforeTime` | string | no |  | The end date for a filtered date search on support case communications. Case communications are available for 24 months after creation. |
| `afterTime` | string | no |  | The start date for a filtered date search on support case communications. Case communications are available for 24 months after creation. |
| `nextToken` | string | no |  | A resumption point for pagination. |
| `maxResults` | integer | no | range 10..100 | The maximum number of results to return before paginating. |
| `dryRun` | boolean | no |  | Specifies whether to validate the request without actually returning communications. When set to `true`, the request is validated but no communications are returned, and the operation returns a `DryRunOperationException`. When omitted or set to `false`, the request runs normally. |

Response (`DescribeCommunicationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `communications` | list<[Communication](shapes-1.md#communication)> |  | The communications for the case. |
| `nextToken` | string |  | A resumption point for pagination. |

Errors: [`CaseIdNotFound`](shapes-1.md#caseidnotfound), [`DryRunOperationException`](shapes-1.md#dryrunoperationexception), [`InternalServerError`](shapes-1.md#internalservererror)

### `DescribeCreateCaseOptions`

- Returns a list of CreateCaseOption types along with the corresponding supported hours and language availability. You can specify the `language` `categoryCode`, `issueType` and `serviceCode` used to retrieve the CreateCaseOptions.<br>Note:<br>- You must have an Amazon Web Services Business Support+, Amazon Web Services Enterprise Support, or Amazon Web Services Unified Operations plan to use the Amazon Web Services Support API. If you're in an Amazon Web Services Region that doesn't offer one of these Amazon Web Services Support plans, or if you haven't transitioned to one of these plans, you can use the Amazon Web Services Support API with a Business, Enterprise On-Ramp, or Enterprise Support plan.<br>- If you call the Amazon Web Services Support API from an account that doesn't have an Amazon Web Services Business Support+, Amazon Web Services Enterprise Support, or Amazon Web Services Unified Operations plan, the `SubscriptionRequiredException` error message appears. For information about changing your support plan, see [Amazon Web Services Support](http://aws.amazon.com/premiumsupport/).
- HTTP: `POST /` with `X-Amz-Target: AWSSupport_20130415.DescribeCreateCaseOptions`
- CLI: `aws support describe-create-case-options`
- boto3: `describe_create_case_options` (client `support`)
- IAM actions: `support:DescribeCreateCaseOptions`

Request (`DescribeCreateCaseOptionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `issueType` | string | yes |  | The type of issue for the case. You can specify `customer-service` or `technical`. If you don't specify a value, the default is `technical`. |
| `serviceCode` | string | yes | pattern `^[0-9a-z\-_]+$` | The code for the Amazon Web Services service. You can use the DescribeServices operation to get the possible `serviceCode` values. |
| `language` | string | yes |  | The language in which Amazon Web Services Support handles the case. Amazon Web Services Support currently supports Chinese (“zh”), English ("en"), Japanese ("ja") , Chinese ("zh"), Spanish ("es"), Portuguese ("pt"), French ("fr"), Korean (“ko”), and Turkish ("tr"). You must specify the ISO 639-1 code for the `language` parameter if you want support in that language. |
| `categoryCode` | string | yes |  | The category of problem for the support case. You also use the DescribeServices operation to get the category code for a service. Each Amazon Web Services service defines its own set of category codes. |
| `dryRun` | boolean | no |  | Specifies whether to validate the request without actually returning case option data. When set to `true`, the request is validated but no options are returned, and the operation returns a `DryRunOperationException`. When omitted or set to `false`, the request runs normally. |

Response (`DescribeCreateCaseOptionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `languageAvailability` | string | length 0..100 | Language availability can be any of the following:<br>- available<br>- best_effort<br>- unavailable |
| `communicationTypes` | list<[CommunicationTypeOptions](shapes-1.md#communicationtypeoptions)> | length 1..100 | A JSON-formatted array that contains the available communication type options, along with the available support timeframes for the given inputs. |

Errors: [`DryRunOperationException`](shapes-1.md#dryrunoperationexception), [`InternalServerError`](shapes-1.md#internalservererror), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `DescribeServices`

- Returns the current list of Amazon Web Services services and a list of service categories for each service. You then use service names and categories in your CreateCase requests. Each Amazon Web Services service has its own set of categories.<br>The service codes and category codes correspond to the values that appear in the Service and Category lists on the Amazon Web Services Support Center [Create Case](https://console.aws.amazon.com/support/home#/case/create) page. The values in those fields don't necessarily match the service codes and categories returned by the `DescribeServices` operation. Always use the service codes and categories that the `DescribeServices` operation returns, so that you have the most recent set of service and category codes.<br>Note:<br>- You must have an Amazon Web Services Business Support+, Amazon Web Services Enterprise Support, or Amazon Web Services Unified Operations plan to use the Amazon Web Services Support API. If you're in an Amazon Web Services Region that doesn't offer one of these Amazon Web Services Support plans, or if you haven't transitioned to one of these plans, you can use the Amazon Web Services Support API with a Business, Enterprise On-Ramp, or Enterprise Support plan.<br>- If you call the Amazon Web Services Support API from an account that doesn't have an Amazon Web Services Business Support+, Amazon Web Services Enterprise Support, or Amazon Web Services Unified Operations plan, the `SubscriptionRequiredException` error message appears. For information about changing your support plan, see [Amazon Web Services Support](http://aws.amazon.com/premiumsupport/).
- HTTP: `POST /` with `X-Amz-Target: AWSSupport_20130415.DescribeServices`
- CLI: `aws support describe-services`
- boto3: `describe_services` (client `support`)
- IAM actions: `support:DescribeServices`

Request (`DescribeServicesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceCodeList` | list<string> | no | length 0..100 | A JSON-formatted list of service codes available for Amazon Web Services services. |
| `language` | string | no |  | The language in which Amazon Web Services Support handles the case. Amazon Web Services Support currently supports Chinese (“zh”), English ("en"), Japanese ("ja") , Chinese ("zh"), Spanish ("es"), Portuguese ("pt"), French ("fr"), Korean (“ko”), and Turkish ("tr"). You must specify the ISO 639-1 code for the `language` parameter if you want support in that language. |
| `dryRun` | boolean | no |  | Specifies whether to validate the request without actually returning the list of services. When set to `true`, the request is validated but no services are returned, and the operation returns a `DryRunOperationException`. When omitted or set to `false`, the request runs normally. |

Response (`DescribeServicesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `services` | list<[Service](shapes-1.md#service)> |  | A JSON-formatted list of Amazon Web Services services. |

Errors: [`DryRunOperationException`](shapes-1.md#dryrunoperationexception), [`InternalServerError`](shapes-1.md#internalservererror)

### `DescribeSeverityLevels`

- Returns the list of severity levels that you can assign to a support case. The severity level for a case is also a field in the CaseDetails data type that you include for a CreateCase request.<br>Note:<br>- You must have an Amazon Web Services Business Support+, Amazon Web Services Enterprise Support, or Amazon Web Services Unified Operations plan to use the Amazon Web Services Support API. If you're in an Amazon Web Services Region that doesn't offer one of these Amazon Web Services Support plans, or if you haven't transitioned to one of these plans, you can use the Amazon Web Services Support API with a Business, Enterprise On-Ramp, or Enterprise Support plan.<br>- If you call the Amazon Web Services Support API from an account that doesn't have an Amazon Web Services Business Support+, Amazon Web Services Enterprise Support, or Amazon Web Services Unified Operations plan, the `SubscriptionRequiredException` error message appears. For information about changing your support plan, see [Amazon Web Services Support](http://aws.amazon.com/premiumsupport/).
- HTTP: `POST /` with `X-Amz-Target: AWSSupport_20130415.DescribeSeverityLevels`
- CLI: `aws support describe-severity-levels`
- boto3: `describe_severity_levels` (client `support`)
- IAM actions: `support:DescribeSeverityLevels`

Request (`DescribeSeverityLevelsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `language` | string | no |  | The language in which Amazon Web Services Support handles the case. Amazon Web Services Support currently supports Chinese (“zh”), English ("en"), Japanese ("ja") , Chinese ("zh"), Spanish ("es"), Portuguese ("pt"), French ("fr"), Korean (“ko”), and Turkish ("tr"). You must specify the ISO 639-1 code for the `language` parameter if you want support in that language. |
| `dryRun` | boolean | no |  | Specifies whether to validate the request without actually returning severity levels. When set to `true`, the request is validated but no severity levels are returned, and the operation returns a `DryRunOperationException`. When omitted or set to `false`, the request runs normally. |

Response (`DescribeSeverityLevelsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `severityLevels` | list<[SeverityLevel](shapes-1.md#severitylevel)> |  | The available severity levels for the support case. Available severity levels are defined by your service level agreement with Amazon Web Services. |

Errors: [`DryRunOperationException`](shapes-1.md#dryrunoperationexception), [`InternalServerError`](shapes-1.md#internalservererror)

### `DescribeSupportedLanguages`

- Returns a list of supported languages for a specified `categoryCode`, `issueType` and `serviceCode`. The returned supported languages will include a ISO 639-1 code for the `language`, and the language display name.<br>Note:<br>- You must have an Amazon Web Services Business Support+, Amazon Web Services Enterprise Support, or Amazon Web Services Unified Operations plan to use the Amazon Web Services Support API. If you're in an Amazon Web Services Region that doesn't offer one of these Amazon Web Services Support plans, or if you haven't transitioned to one of these plans, you can use the Amazon Web Services Support API with a Business, Enterprise On-Ramp, or Enterprise Support plan.<br>- If you call the Amazon Web Services Support API from an account that doesn't have an Amazon Web Services Business Support+, Amazon Web Services Enterprise Support, or Amazon Web Services Unified Operations plan, the `SubscriptionRequiredException` error message appears. For information about changing your support plan, see [Amazon Web Services Support](http://aws.amazon.com/premiumsupport/).
- HTTP: `POST /` with `X-Amz-Target: AWSSupport_20130415.DescribeSupportedLanguages`
- CLI: `aws support describe-supported-languages`
- boto3: `describe_supported_languages` (client `support`)
- IAM actions: `support:DescribeSupportedLanguages`

Request (`DescribeSupportedLanguagesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `issueType` | string | yes | length 9..22 | The type of issue for the case. You can specify `customer-service` or `technical`. |
| `serviceCode` | string | yes | length 0..100 | The code for the Amazon Web Services service. You can use the DescribeServices operation to get the possible `serviceCode` values. |
| `categoryCode` | string | yes | length 0..100 | The category of problem for the support case. You also use the DescribeServices operation to get the category code for a service. Each Amazon Web Services service defines its own set of category codes. |
| `dryRun` | boolean | no |  | Specifies whether to validate the request without actually returning supported languages. When set to `true`, the request is validated but no languages are returned, and the operation returns a `DryRunOperationException`. When omitted or set to `false`, the request runs normally. |

Response (`DescribeSupportedLanguagesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `supportedLanguages` | list<[SupportedLanguage](shapes-1.md#supportedlanguage)> | length 0..100 | A JSON-formatted array that contains the available ISO 639-1 language codes. |

Errors: [`DryRunOperationException`](shapes-1.md#dryrunoperationexception), [`InternalServerError`](shapes-1.md#internalservererror), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `DescribeTrustedAdvisorCheckRefreshStatuses`

- Returns the refresh status of the Trusted Advisor checks that have the specified check IDs. You can get the check IDs by calling the DescribeTrustedAdvisorChecks operation.<br>Some checks are refreshed automatically, and you can't return their refresh statuses by using the `DescribeTrustedAdvisorCheckRefreshStatuses` operation. If you call this operation for these checks, you might see an `InvalidParameterValue` error.<br>Note:<br>- You must have an Amazon Web Services Business Support+, Amazon Web Services Enterprise Support, or Amazon Web Services Unified Operations plan to use the Amazon Web Services Support API. If you're in an Amazon Web Services Region that doesn't offer one of these Amazon Web Services Support plans, or if you haven't transitioned to one of these plans, you can use the Amazon Web Services Support API with a Business, Enterprise On-Ramp, or Enterprise Support plan.<br>- If you call the Amazon Web Services Support API from an account that doesn't have an Amazon Web Services Business Support+, Amazon Web Services Enterprise Support, or Amazon Web Services Unified Operations plan, the `SubscriptionRequiredException` error message appears. For information about changing your support plan, see [Amazon Web Services Support](http://aws.amazon.com/premiumsupport/).<br>To call the Trusted Advisor operations in the Amazon Web Services Support API, you must use the US East (N. Virginia) endpoint. Currently, the US West (Oregon) and Europe (Ireland) endpoints don't support the Trusted Advisor operations. For more information, see [About the Amazon Web Services Support API](https://docs.aws.amazon.com/awssupport/latest/user/about-support-api.html#endpoint) in the Amazon Web Services Support User Guide.
- HTTP: `POST /` with `X-Amz-Target: AWSSupport_20130415.DescribeTrustedAdvisorCheckRefreshStatuses`
- CLI: `aws support describe-trusted-advisor-check-refresh-statuses`
- boto3: `describe_trusted_advisor_check_refresh_statuses` (client `support`)
- IAM actions: `support:DescribeTrustedAdvisorCheckRefreshStatuses`

Request (`DescribeTrustedAdvisorCheckRefreshStatusesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `checkIds` | list<string> | yes |  | The IDs of the Trusted Advisor checks to get the status.<br>Note:<br>If you specify the check ID of a check that is automatically refreshed, you might see an `InvalidParameterValue` error. |

Response (`DescribeTrustedAdvisorCheckRefreshStatusesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `statuses` | list<[TrustedAdvisorCheckRefreshStatus](shapes-1.md#trustedadvisorcheckrefreshstatus)> |  | The refresh status of the specified Trusted Advisor checks. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `DescribeTrustedAdvisorCheckResult`

- Returns the results of the Trusted Advisor check that has the specified check ID. You can get the check IDs by calling the DescribeTrustedAdvisorChecks operation.<br>The response contains a TrustedAdvisorCheckResult object, which contains these three objects:<br>- TrustedAdvisorCategorySpecificSummary<br>- TrustedAdvisorResourceDetail<br>- TrustedAdvisorResourcesSummary<br>In addition, the response contains these fields:<br>- status - The alert status of the check can be `ok` (green), `warning` (yellow), `error` (red), or `not_available`.<br>- timestamp - The time of the last refresh of the check.<br>- checkId - The unique identifier for the check.<br>Note:<br>- You must have an Amazon Web Services Business Support+, Amazon Web Services Enterprise Support, or Amazon Web Services Unified Operations plan to use the Amazon Web Services Support API. If you're in an Amazon Web Services Region that doesn't offer one of these Amazon Web Services Support plans, or if you haven't transitioned to one of these plans, you can use the Amazon Web Services Support API with a Business, Enterprise On-Ramp, or Enterprise Support plan.<br>- If you call the Amazon Web Services Support API from an account that doesn't have an Amazon Web Services Business Support+, Amazon Web Services Enterprise Support, or Amazon Web Services Unified Operations plan, the `SubscriptionRequiredException` error message appears. For information about changing your support plan, see [Amazon Web Services Support](http://aws.amazon.com/premiumsupport/).<br>To call the Trusted Advisor operations in the Amazon Web Services Support API, you must use the US East (N. Virginia) endpoint. Currently, the US West (Oregon) and Europe (Ireland) endpoints don't support the Trusted Advisor operations. For more information, see [About the Amazon Web Services Support API](https://docs.aws.amazon.com/awssupport/latest/user/about-support-api.html#endpoint) in the Amazon Web Services Support User Guide.
- HTTP: `POST /` with `X-Amz-Target: AWSSupport_20130415.DescribeTrustedAdvisorCheckResult`
- CLI: `aws support describe-trusted-advisor-check-result`
- boto3: `describe_trusted_advisor_check_result` (client `support`)
- IAM actions: `support:DescribeTrustedAdvisorCheckResult`, `trustedadvisor:DescribeCheckItems`, `trustedadvisor:ListRecommendationResources`, `trustedadvisor:ListRecommendationsForResource`

Request (`DescribeTrustedAdvisorCheckResultRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `checkId` | string | yes |  | The unique identifier for the Trusted Advisor check. |
| `language` | string | no |  | The ISO 639-1 code for the language that you want your check results to appear in.<br>The Amazon Web Services Support API currently supports the following languages for Trusted Advisor:<br>- Chinese, Simplified - `zh`<br>- Chinese, Traditional - `zh_TW`<br>- English - `en`<br>- French - `fr`<br>- German - `de`<br>- Indonesian - `id`<br>- Italian - `it`<br>- Japanese - `ja`<br>- Korean - `ko`<br>- Portuguese, Brazilian - `pt_BR`<br>- Spanish - `es` |

Response (`DescribeTrustedAdvisorCheckResultResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `result` | [TrustedAdvisorCheckResult](shapes-1.md#trustedadvisorcheckresult) |  | The detailed results of the Trusted Advisor check. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `DescribeTrustedAdvisorCheckSummaries`

- Returns the results for the Trusted Advisor check summaries for the check IDs that you specified. You can get the check IDs by calling the DescribeTrustedAdvisorChecks operation.<br>The response contains an array of TrustedAdvisorCheckSummary objects.<br>Note:<br>- You must have an Amazon Web Services Business Support+, Amazon Web Services Enterprise Support, or Amazon Web Services Unified Operations plan to use the Amazon Web Services Support API. If you're in an Amazon Web Services Region that doesn't offer one of these Amazon Web Services Support plans, or if you haven't transitioned to one of these plans, you can use the Amazon Web Services Support API with a Business, Enterprise On-Ramp, or Enterprise Support plan.<br>- If you call the Amazon Web Services Support API from an account that doesn't have an Amazon Web Services Business Support+, Amazon Web Services Enterprise Support, or Amazon Web Services Unified Operations plan, the `SubscriptionRequiredException` error message appears. For information about changing your support plan, see [Amazon Web Services Support](http://aws.amazon.com/premiumsupport/).<br>To call the Trusted Advisor operations in the Amazon Web Services Support API, you must use the US East (N. Virginia) endpoint. Currently, the US West (Oregon) and Europe (Ireland) endpoints don't support the Trusted Advisor operations. For more information, see [About the Amazon Web Services Support API](https://docs.aws.amazon.com/awssupport/latest/user/about-support-api.html#endpoint) in the Amazon Web Services Support User Guide.<br>Understanding the Trusted Advisor Resources processed value<br>The Resources processed value, `resourcesProcessed`, usually shows both flagged resources (those with warnings or errors) and resources in good standing (ok status resources). However, some checks report flagged resources only. To understand what a specific check reports, review the detailed check information in the [Trusted Advisor check reference](https://docs.aws.amazon.com/awssupport/latest/user/trusted-advisor-check-reference.html). If you see a Green criterion listed in the Alert criteria, then the check reports all resources. If there's no Green criterion listed in the Alert criteria, then the check reports only flagged resources. For example, the [Amazon EC2 Reserved Instance optimization check (cX3c2R1chu)](https://docs.aws.amazon.com/awssupport/latest/user/cost-optimization-checks.html#amazon-ec2-reserved-instances-optimization) doesn't list a Green criterion in the Alert criteria. So, this check only reports flagged resources.
- HTTP: `POST /` with `X-Amz-Target: AWSSupport_20130415.DescribeTrustedAdvisorCheckSummaries`
- CLI: `aws support describe-trusted-advisor-check-summaries`
- boto3: `describe_trusted_advisor_check_summaries` (client `support`)
- IAM actions: `support:DescribeTrustedAdvisorCheckSummaries`, `trustedadvisor:DescribeCheckSummaries`, `trustedadvisor:GetRecommendation`, `trustedadvisor:ListRecommendations`

Request (`DescribeTrustedAdvisorCheckSummariesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `checkIds` | list<string> | yes |  | The IDs of the Trusted Advisor checks. |

Response (`DescribeTrustedAdvisorCheckSummariesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `summaries` | list<[TrustedAdvisorCheckSummary](shapes-1.md#trustedadvisorchecksummary)> |  | The summary information for the requested Trusted Advisor checks. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `DescribeTrustedAdvisorChecks`

- Returns information about all available Trusted Advisor checks, including the name, ID, category, description, and metadata. You must specify a language code.<br>The response contains a TrustedAdvisorCheckDescription object for each check. You must set the Amazon Web Services Region to us-east-1.<br>Note:<br>- You must have a Amazon Web Services Business Support+, Amazon Web Services Enterprise Support, or Amazon Web Services Unified Operations plan to use the Amazon Web Services Support API.<br>- If you call the Amazon Web Services Support API from an account that doesn't have a Amazon Web Services Business Support+, Amazon Web Services Enterprise Support, or Amazon Web Services Unified Operations plan, the `SubscriptionRequiredException` error message appears. For information about changing your support plan, see [Amazon Web Services Support](http://aws.amazon.com/premiumsupport/).<br>- The names and descriptions for Trusted Advisor checks are subject to change. We recommend that you specify the check ID in your code to uniquely identify a check.<br>To call the Trusted Advisor operations in the Amazon Web Services Support API, you must use the US East (N. Virginia) endpoint. Currently, the US West (Oregon) and Europe (Ireland) endpoints don't support the Trusted Advisor operations. For more information, see [About the Amazon Web Services Support API](https://docs.aws.amazon.com/awssupport/latest/user/about-support-api.html#endpoint) in the Amazon Web Services Support User Guide.
- HTTP: `POST /` with `X-Amz-Target: AWSSupport_20130415.DescribeTrustedAdvisorChecks`
- CLI: `aws support describe-trusted-advisor-checks`
- boto3: `describe_trusted_advisor_checks` (client `support`)
- IAM actions: `support:DescribeTrustedAdvisorChecks`, `trustedadvisor:DescribeChecks`, `trustedadvisor:ListChecks`

Request (`DescribeTrustedAdvisorChecksRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `language` | string | yes |  | The ISO 639-1 code for the language that you want your checks to appear in.<br>The Amazon Web Services Support API currently supports the following languages for Trusted Advisor:<br>- Chinese, Simplified - `zh`<br>- Chinese, Traditional - `zh_TW`<br>- English - `en`<br>- French - `fr`<br>- German - `de`<br>- Indonesian - `id`<br>- Italian - `it`<br>- Japanese - `ja`<br>- Korean - `ko`<br>- Portuguese, Brazilian - `pt_BR`<br>- Spanish - `es` |

Response (`DescribeTrustedAdvisorChecksResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `checks` | list<[TrustedAdvisorCheckDescription](shapes-1.md#trustedadvisorcheckdescription)> |  | Information about all available Trusted Advisor checks. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `GetAttachmentDownloadLink`

- Returns a presigned download URL for an attachment that is associated with a case communication. The download link works for an attachment of any size, including attachments added through `AddAttachmentsToSet` and attachments uploaded through GetAttachmentUploadLinks. The download URL is time-limited and expires at the date and time indicated in the `downloadUrl` response field. Download the attachment from the URL before it expires.<br>Note:<br>- You must have an Amazon Web Services Business Support+, Amazon Web Services Enterprise Support, or Amazon Web Services Unified Operations plan to use the Amazon Web Services Support API. If you're in an Amazon Web Services Region that doesn't offer one of these Amazon Web Services Support plans, or if you haven't transitioned to one of these plans, you can use the Amazon Web Services Support API with a Business, Enterprise On-Ramp, or Enterprise Support plan.<br>- If you call the Amazon Web Services Support API from an account that doesn't have an Amazon Web Services Business Support+, Amazon Web Services Enterprise Support, or Amazon Web Services Unified Operations plan, the `SubscriptionRequiredException` error message appears. For information about changing your support plan, see [Amazon Web Services Support](http://aws.amazon.com/premiumsupport/).
- HTTP: `POST /` with `X-Amz-Target: AWSSupport_20130415.GetAttachmentDownloadLink`
- CLI: `aws support get-attachment-download-link`
- boto3: `get_attachment_download_link` (client `support`)
- IAM actions: `support:DescribeAttachment`, `support:DownloadAttachment`

Request (`GetAttachmentDownloadLinkRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `attachmentId` | string | yes |  | The unique identifier of the attachment for which to retrieve a download link. Attachment IDs are returned in the `AttachmentDetails` objects in the `attachments` field of a Communication returned by DescribeCommunications or DescribeCases. |
| `dryRun` | boolean | no |  | Specifies whether to validate the request without actually returning a download link. When set to `true`, the request is validated but no URL is returned, and the operation returns a `DryRunOperationException`. When omitted or set to `false`, the request runs normally. |

Response (`GetAttachmentDownloadLinkResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `fileName` | string |  | The name of the attachment file, including the file extension. |
| `downloadUrl` | [DownloadUrl](shapes-1.md#downloadurl) |  | The presigned download URL and the date and time the URL expires. |

Errors: [`AttachmentIdNotFound`](shapes-1.md#attachmentidnotfound), [`DryRunOperationException`](shapes-1.md#dryrunoperationexception), [`InternalServerError`](shapes-1.md#internalservererror)

### `GetAttachmentUploadLinks`

- Returns one or more presigned upload URLs for uploading a large file attachment to a support case by using a multipart upload workflow. The maximum file size that you can upload with this workflow is 150 MB, and parts can be up to 100 MB each. Initiate a new upload by providing `fileName` and `fileSizeBytes`; the response returns a unique `uploadId`, the part size, the total number of parts, and a list of presigned upload URLs for the requested range of parts. A maximum of 10 upload URLs are returned per call. To retrieve more upload URLs for an upload that's already in progress, call `GetAttachmentUploadLinks` again with the existing `uploadId` and a new `uploadRange`.<br>Upload each part to its presigned URL by using HTTP `PUT` and capture the ETag from the response. After you upload all parts, call CompleteAttachmentUpload with the `uploadId` and the list of part indexes and ETags to finalize the upload. You can then attach the upload to a case by passing the `uploadId` in the `uploadIds` parameter of CreateCase or AddCommunicationToCase. To monitor progress before completion, call DescribeAttachmentUploadStatus.<br>Note:<br>- You must have an Amazon Web Services Business Support+, Amazon Web Services Enterprise Support, or Amazon Web Services Unified Operations plan to use the Amazon Web Services Support API. If you're in an Amazon Web Services Region that doesn't offer one of these Amazon Web Services Support plans, or if you haven't transitioned to one of these plans, you can use the Amazon Web Services Support API with a Business, Enterprise On-Ramp, or Enterprise Support plan.<br>- If you call the Amazon Web Services Support API from an account that doesn't have an Amazon Web Services Business Support+, Amazon Web Services Enterprise Support, or Amazon Web Services Unified Operations plan, the `SubscriptionRequiredException` error message appears. For information about changing your support plan, see [Amazon Web Services Support](http://aws.amazon.com/premiumsupport/).
- HTTP: `POST /` with `X-Amz-Target: AWSSupport_20130415.GetAttachmentUploadLinks`
- CLI: `aws support get-attachment-upload-links`
- boto3: `get_attachment_upload_links` (client `support`)
- IAM actions: `support:AddAttachmentsToSet`, `support:UploadAttachment`

Request (`GetAttachmentUploadLinksRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `fileName` | string | yes |  | The name of the file to upload, including the file extension. This value is required when you initiate a new upload. |
| `fileSizeBytes` | long | no | range 1..157286400 | The total size of the file in bytes. The service uses this value to calculate the total number of parts and the size of each part. Required when you initiate a new upload (when `uploadId` isn't provided). Valid range: 1 to 157,286,400 bytes (approximately 150 MB). |
| `uploadId` | string | no | length 1..2048 | The unique identifier of an in-progress multipart upload, returned by a previous call to `GetAttachmentUploadLinks`. Specify `uploadId` to retrieve additional presigned upload URLs for an upload that has already been initiated. Required when `fileSizeBytes` isn't provided. Length: 1 to 2,048 characters. |
| `uploadRange` | [UploadRange](shapes-1.md#uploadrange) | no |  | The range of part indexes for which to return presigned upload URLs. Use this parameter to page through the upload URLs for a large file across multiple calls. If you omit this parameter, the service determines the range to return. |
| `dryRun` | boolean | no |  | Specifies whether to validate the request without actually generating upload URLs. When set to `true`, the request is validated but no URLs are returned, and the operation returns a `DryRunOperationException`. When omitted or set to `false`, the request runs normally. |

Response (`GetAttachmentUploadLinksResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `uploadId` | string | length 1..2048 | The unique identifier for the multipart upload. Use this value in subsequent calls to `GetAttachmentUploadLinks`, DescribeAttachmentUploadStatus, and CompleteAttachmentUpload, and to attach the upload to a case through the `uploadIds` parameter on CreateCase or AddCommunicationToCase. |
| `partSizeBytes` | long | range 1..104857600 | The size, in bytes, of each part. Split the file into parts of this size before you upload them to the presigned URLs. For an upload with `n` total parts, parts 1 through `n` - 1 are exactly this size; the last part may be smaller. Maximum: 104,857,600 bytes (approximately 100 MB). |
| `totalParts` | integer | model default `0` | The total number of parts that the file is split into. Upload one part to each presigned URL. |
| `nextIndex` | integer | model default `0` | The next part index to request presigned URLs for. If all upload URLs for the file have been returned, this field is `null`. Use this value as the `startIndex` in `uploadRange` on a subsequent call to `GetAttachmentUploadLinks` to retrieve the next batch of upload URLs. |
| `uploadUrls` | list<[UploadUrl](shapes-1.md#uploadurl)> |  | The list of presigned upload URLs for the requested range of parts. The list contains at most 10 URLs per call. Upload each part to its corresponding URL by using HTTP `PUT` before the URL expires. |

Errors: [`DryRunOperationException`](shapes-1.md#dryrunoperationexception), [`InternalServerError`](shapes-1.md#internalservererror), [`UploadIdNotFound`](shapes-1.md#uploadidnotfound)

### `RefreshTrustedAdvisorCheck`

- Refreshes the Trusted Advisor check that you specify using the check ID. You can get the check IDs by calling the DescribeTrustedAdvisorChecks operation.<br>Some checks are refreshed automatically. If you call the `RefreshTrustedAdvisorCheck` operation to refresh them, you might see the `InvalidParameterValue` error.<br>The response contains a TrustedAdvisorCheckRefreshStatus object.<br>Note:<br>- You must have an Amazon Web Services Business Support+, Amazon Web Services Enterprise Support, or Amazon Web Services Unified Operations plan to use the Amazon Web Services Support API. If you're in an Amazon Web Services Region that doesn't offer one of these Amazon Web Services Support plans, or if you haven't transitioned to one of these plans, you can use the Amazon Web Services Support API with a Business, Enterprise On-Ramp, or Enterprise Support plan.<br>- If you call the Amazon Web Services Support API from an account that doesn't have an Amazon Web Services Business Support+, Amazon Web Services Enterprise Support, or Amazon Web Services Unified Operations plan, the `SubscriptionRequiredException` error message appears. For information about changing your support plan, see [Amazon Web Services Support](http://aws.amazon.com/premiumsupport/).<br>To call the Trusted Advisor operations in the Amazon Web Services Support API, you must use the US East (N. Virginia) endpoint. Currently, the US West (Oregon) and Europe (Ireland) endpoints don't support the Trusted Advisor operations. For more information, see [About the Amazon Web Services Support API](https://docs.aws.amazon.com/awssupport/latest/user/about-support-api.html#endpoint) in the Amazon Web Services Support User Guide.
- HTTP: `POST /` with `X-Amz-Target: AWSSupport_20130415.RefreshTrustedAdvisorCheck`
- CLI: `aws support refresh-trusted-advisor-check`
- boto3: `refresh_trusted_advisor_check` (client `support`)
- IAM actions: `support:RefreshTrustedAdvisorCheck`

Request (`RefreshTrustedAdvisorCheckRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `checkId` | string | yes |  | The unique identifier for the Trusted Advisor check to refresh.<br>Note:<br>Specifying the check ID of a check that is automatically refreshed causes an `InvalidParameterValue` error. |

Response (`RefreshTrustedAdvisorCheckResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `status` | [TrustedAdvisorCheckRefreshStatus](shapes-1.md#trustedadvisorcheckrefreshstatus) |  | The current refresh status for a check, including the amount of time until the check is eligible for refresh. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror)

### `ResolveCase`

- Resolves a support case. This operation takes a `caseId` and returns the initial and final state of the case.<br>Note:<br>- You must have an Amazon Web Services Business Support+, Amazon Web Services Enterprise Support, or Amazon Web Services Unified Operations plan to use the Amazon Web Services Support API. If you're in an Amazon Web Services Region that doesn't offer one of these Amazon Web Services Support plans, or if you haven't transitioned to one of these plans, you can use the Amazon Web Services Support API with a Business, Enterprise On-Ramp, or Enterprise Support plan.<br>- If you call the Amazon Web Services Support API from an account that doesn't have an Amazon Web Services Business Support+, Amazon Web Services Enterprise Support, or Amazon Web Services Unified Operations plan, the `SubscriptionRequiredException` error message appears. For information about changing your support plan, see [Amazon Web Services Support](http://aws.amazon.com/premiumsupport/).
- HTTP: `POST /` with `X-Amz-Target: AWSSupport_20130415.ResolveCase`
- CLI: `aws support resolve-case`
- boto3: `resolve_case` (client `support`)
- IAM actions: `support:ResolveCase`

Request (`ResolveCaseRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `caseId` | string | no |  | The support case ID requested or returned in the call. The case ID is an alphanumeric string formatted as shown in this example: case-12345678910-exen-2025-c4c1d2bf33c5cf47 |
| `dryRun` | boolean | no |  | Specifies whether to validate the request without actually resolving the case. When set to `true`, the request is validated but the case isn't resolved, and the operation returns a `DryRunOperationException`. When omitted or set to `false`, the request runs normally. |

Response (`ResolveCaseResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `initialCaseStatus` | string |  | The status of the case when the ResolveCase request was sent. |
| `finalCaseStatus` | string |  | The status of the case after the ResolveCase request was processed. |

Errors: [`CaseIdNotFound`](shapes-1.md#caseidnotfound), [`DryRunOperationException`](shapes-1.md#dryrunoperationexception), [`InternalServerError`](shapes-1.md#internalservererror)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/support/service/2013-04-15/support-2013-04-15.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_support.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/support/2013-04-15/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/support/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
