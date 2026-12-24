---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/security-ir/service/2018-05-10/security-ir-2018-05-10.json
---

# Security Incident Response operations (security-ir)

## Signature / Usage

Operations of `security-ir` (sdkId `Security IR`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `BatchGetMemberAccountDetails`

- Provides information on whether the supplied account IDs are associated with a membership.<br>Note:<br>AWS account ID's may appear less than 12 characters and need to be zero-prepended. An example would be `123123123` which is nine digits, and with zero-prepend would be `000123123123`. Not zero-prepending to 12 digits could result in errors.
- HTTP: `POST /v1/membership/{membershipId}/batch-member-details` (success 200)
- CLI: `aws security-ir batch-get-member-account-details`
- boto3: `batch_get_member_account_details` (client `security-ir`)
- IAM actions: `security-ir:BatchGetMemberAccountDetails`
- Read-only

Request (`BatchGetMemberAccountDetailsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `membershipId` | string | uri | yes | length 12..34; pattern `^m-[a-z0-9]{10,32}$` | Required element used in combination with BatchGetMemberAccountDetails to identify the membership ID to query. |
| `accountIds` | list<string> | body | yes | length 1..100 | Optional element to query the membership relationship status to a provided list of account IDs.<br>Note:<br>AWS account ID's may appear less than 12 characters and need to be zero-prepended. An example would be `123123123` which is nine digits, and with zero-prepend would be `000123123123`. Not zero-prepending to 12 digits could result in errors. |

Response (`BatchGetMemberAccountDetailsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[GetMembershipAccountDetailItem](shapes-1.md#getmembershipaccountdetailitem)> | body | length 0..100 | The response element providing responses for requests to GetMembershipAccountDetails. |
| `errors` | list<[GetMembershipAccountDetailError](shapes-1.md#getmembershipaccountdetailerror)> | body | length 0..100 | The response element providing error messages for requests to GetMembershipAccountDetails. |

Example from the model (`smithy.api#examples` of `BatchGetMemberAccountDetails`, lines 334-351 of the model file, verbatim): Invoke BatchGetMemberAccountDetails

```json
          {
            "title": "Invoke BatchGetMemberAccountDetails",
            "input": {
              "membershipId": "m-abcd1234efgh",
              "accountIds": [
                "123412341234"
              ]
            },
            "output": {
              "items": [
                {
                  "accountId": "123412341234",
                  "relationshipStatus": "Associated",
                  "relationshipType": "Organization"
                }
              ]
            }
          }
```

### `CancelMembership`

- Cancels an existing membership.<br>Note:<br>When you cancel a membership, it will be closed immediately. You will lose access to all membership features and services right away.
- HTTP: `PUT /v1/membership/{membershipId}` (success 200)
- CLI: `aws security-ir cancel-membership`
- boto3: `cancel_membership` (client `security-ir`)
- IAM actions: `security-ir:CancelMembership`
- Idempotent

Request (`CancelMembershipRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `membershipId` | string | uri | yes | length 12..34; pattern `^m-[a-z0-9]{10,32}$` | The unique identifier of the membership to cancel. |

Response (`CancelMembershipResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `membershipId` | string | body | length 12..34; pattern `^m-[a-z0-9]{10,32}$` | The unique identifier of the membership that was canceled. |

Example from the model (`smithy.api#examples` of `CancelMembership`, lines 443-451 of the model file, verbatim): Invoke CancelMembership

```json
          {
            "title": "Invoke CancelMembership",
            "input": {
              "membershipId": "m-abcd1234efgh"
            },
            "output": {
              "membershipId": "m-abcd1234efgh"
            }
          }
```

### `CloseCase`

- Closes an existing case.
- HTTP: `POST /v1/cases/{caseId}/close-case` (success 200)
- CLI: `aws security-ir close-case`
- boto3: `close_case` (client `security-ir`)
- IAM actions: `security-ir:CloseCase`

Request (`CloseCaseRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `caseId` | string | uri | yes | length 10..32; pattern `^\d{10,32}` | Required element used in combination with CloseCase to identify the case ID to close. |

Response (`CloseCaseResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `caseStatus` | [CaseStatus](shapes-1.md#casestatus) | body |  | A response element providing responses for requests to CloseCase. This element responds `Closed` if successful. |
| `closedDate` | timestamp | body |  | A response element providing responses for requests to CloseCase. This element responds with the ISO-8601 formatted timestamp of the moment when the case was closed. |

Example from the model (`smithy.api#examples` of `CloseCase`, lines 887-896 of the model file, verbatim): Invoke CloseCase

```json
          {
            "title": "Invoke CloseCase",
            "input": {
              "caseId": "8403556009"
            },
            "output": {
              "caseStatus": "Closed",
              "closedDate": "2024-02-27T17:01:33.000Z"
            }
          }
```

### `CreateCase`

- Creates a new case.
- HTTP: `POST /v1/create-case` (success 201)
- CLI: `aws security-ir create-case`
- boto3: `create_case` (client `security-ir`)
- IAM actions: `security-ir:CreateCase`, `security-ir:TagResource`
- Idempotent

Request (`CreateCaseRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clientToken` | string | body | no | length 1..255 | Note:<br>The `clientToken` field is an idempotency key used to ensure that repeated attempts for a single action will be ignored by the server during retries. A caller supplied unique ID (typically a UUID) should be provided. |
| `resolverType` | [ResolverType](shapes-1.md#resolvertype) | body | yes |  | Required element used in combination with CreateCase to identify the resolver type. |
| `title` | string | body | yes | length 1..300; sensitive | Required element used in combination with CreateCase to provide a title for the new case. |
| `description` | string | body | yes | length 1..8000; sensitive | Required element used in combination with CreateCase<br>to provide a description for the new case. |
| `engagementType` | [EngagementType](shapes-1.md#engagementtype) | body | yes |  | Required element used in combination with CreateCase to provide an engagement type for the new cases. Available engagement types include Security Incident \| Investigation |
| `reportedIncidentStartDate` | timestamp | body | yes |  | Required element used in combination with CreateCase to provide an initial start date for the unauthorized activity. |
| `impactedAccounts` | list<string> | body | yes | length 0..200 | Required element used in combination with CreateCase to provide a list of impacted accounts.<br>Note:<br>AWS account ID's may appear less than 12 characters and need to be zero-prepended. An example would be `123123123` which is nine digits, and with zero-prepend would be `000123123123`. Not zero-prepending to 12 digits could result in errors. |
| `watchers` | list<[Watcher](shapes-1.md#watcher)> | body | yes | length 0..30 | Required element used in combination with CreateCase to provide a list of entities to receive notifications for case updates. |
| `threatActorIpAddresses` | list<[ThreatActorIp](shapes-1.md#threatactorip)> | body | no | length 0..200; model default `[]` | An optional element used in combination with CreateCase to provide a list of suspicious internet protocol addresses associated with unauthorized activity. |
| `impactedServices` | list<string> | body | no | length 0..600; model default `[]` | An optional element used in combination with CreateCase to provide a list of services impacted. |
| `impactedAwsRegions` | list<[ImpactedAwsRegion](shapes-1.md#impactedawsregion)> | body | no | length 0..50; model default `[]` | An optional element used in combination with CreateCase to provide a list of impacted regions. |
| `tags` | map<string, string> | body | no | length ..200 | An optional element used in combination with CreateCase to add customer specified tags to a case. |

Response (`CreateCaseResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `caseId` | string | body | length 10..32; pattern `^\d{10,32}` | A response element providing responses for requests to CreateCase. This element responds with the case ID. |

Example from the model (`smithy.api#examples` of `CreateCase`, lines 1171-1211 of the model file, verbatim): Invoke CreateCase

```json
          {
            "title": "Invoke CreateCase",
            "input": {
              "resolverType": "Self",
              "title": "My sample case",
              "description": "Case description",
              "reportedIncidentStartDate": "2023-03-27T15:32:01.789Z",
              "engagementType": "Investigation",
              "watchers": [
                {
                  "email": "alice@example.com",
                  "name": "Alice",
                  "jobTitle": "CEO"
                },
                {
                  "email": "bob@example.com",
                  "name": "Bob",
                  "jobTitle": "CFO"
                }
              ],
              "impactedAccounts": [
                "000000000000",
                "111111111111"
              ],
              "impactedServices": [
                "Amazon EC2",
                "Amazon EKS"
              ],
              "impactedAwsRegions": [
                {
                  "region": "ap-southeast-1"
                }
              ],
              "threatActorIpAddresses": [
                {
                  "ipAddress": "192.168.192.168",
                  "userAgent": "Browser"
                }
              ]
            }
          }
```

### `CreateCaseComment`

- Adds a comment to an existing case.
- HTTP: `POST /v1/cases/{caseId}/create-comment` (success 201)
- CLI: `aws security-ir create-case-comment`
- boto3: `create_case_comment` (client `security-ir`)
- IAM actions: `security-ir:CreateCaseComment`
- Idempotent

Request (`CreateCaseCommentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `caseId` | string | uri | yes | length 10..32; pattern `^\d{10,32}` | Required element used in combination with CreateCaseComment to specify a case ID. |
| `clientToken` | string | body | no | length 1..255 | Note:<br>The `clientToken` field is an idempotency key used to ensure that repeated attempts for a single action will be ignored by the server during retries. A caller supplied unique ID (typically a UUID) should be provided. |
| `body` | string | body | yes | length 1..12000; sensitive | Required element used in combination with CreateCaseComment to add content for the new comment. |

Response (`CreateCaseCommentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `commentId` | string | body | length 6..6; pattern `^\d{6}$` | Response element indicating the new comment ID. |

Example from the model (`smithy.api#examples` of `CreateCaseComment`, lines 1239-1248 of the model file, verbatim): Invoke CreateCaseComment

```json
          {
            "title": "Invoke CreateCaseComment",
            "input": {
              "caseId": "8403556009",
              "body": "Case comment body."
            },
            "output": {
              "commentId": "000000"
            }
          }
```

### `CreateMembership`

- Creates a new membership.
- HTTP: `POST /v1/membership` (success 201)
- CLI: `aws security-ir create-membership`
- boto3: `create_membership` (client `security-ir`)
- IAM actions: `security-ir:CreateMembership`, `security-ir:TagResource`
- Idempotent

Request (`CreateMembershipRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clientToken` | string | body | no | length 1..255 | Note:<br>The `clientToken` field is an idempotency key used to ensure that repeated attempts for a single action will be ignored by the server during retries. A caller supplied unique ID (typically a UUID) should be provided. |
| `membershipName` | string | body | yes | length 3..50; sensitive | Required element used in combination with CreateMembership to create a name for the membership. |
| `incidentResponseTeam` | list<[IncidentResponder](shapes-1.md#incidentresponder)> | body | yes | length 2..10 | Required element used in combination with CreateMembership to add customer incident response team members and trusted partners to the membership. |
| `optInFeatures` | list<[OptInFeature](shapes-1.md#optinfeature)> | body | no | length 1..2 | A list of optional features to enable for the membership. These features provide additional capabilities beyond the standard membership functionality. |
| `tags` | map<string, string> | body | no | length ..200 | Optional element for customer configured tags. |
| `coverEntireOrganization` | boolean | body | no | model default `true` | The `coverEntireOrganization` parameter is a boolean flag that determines whether the membership should be applied to the entire Amazon Web Services Organization. When set to true, the membership will be created for all accounts within the organization. When set to false, the membership will only be created for specified accounts.<br>This parameter is optional. If not specified, the default value is false.<br>- If set to true: The membership will automatically include all existing and future accounts in the Amazon Web Services Organization.<br>- If set to false: The membership will only apply to explicitly specified accounts. |

Response (`CreateMembershipResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `membershipId` | string | body | length 12..34; pattern `^m-[a-z0-9]{10,32}$` | Response element for CreateMembership providing the newly created membership ID. |

Example from the model (`smithy.api#examples` of `CreateMembership`, lines 1504-1530 of the model file, verbatim): Invoke CreateMembership

```json
          {
            "title": "Invoke CreateMembership",
            "input": {
              "membershipName": "Example Membership Name.",
              "incidentResponseTeam": [
                {
                  "name": "Bob Jones",
                  "jobTitle": "Security Responder",
                  "email": "bob.jones@gmail.com"
                },
                {
                  "email": "alice@example.com",
                  "name": "Alice",
                  "jobTitle": "CEO"
                }
              ],
              "optInFeatures": [
                {
                  "featureName": "Triage",
                  "isEnabled": true
                }
              ]
            },
            "output": {
              "membershipId": "m-abcd1234efgh"
            }
          }
```

### `GetCase`

- Returns the attributes of a case.
- HTTP: `GET /v1/cases/{caseId}/get-case` (success 200)
- CLI: `aws security-ir get-case`
- boto3: `get_case` (client `security-ir`)
- IAM actions: `security-ir:GetCase`
- Read-only

Request (`GetCaseRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `caseId` | string | uri | yes | length 10..32; pattern `^\d{10,32}` | Required element for GetCase to identify the requested case ID. |

Response (`GetCaseResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `title` | string | body | length 1..300; sensitive | Response element for GetCase that provides the case title. |
| `caseArn` | string | body | length 12..80; pattern `^arn:aws:security-ir:\w+?-\w+?-\d+:[0-9]{12}:case/[0-9]{10}$` | Response element for GetCase that provides the case ARN |
| `description` | string | body | length 1..8000; sensitive | Response element for GetCase that provides contents of the case description. |
| `caseStatus` | [CaseStatus](shapes-1.md#casestatus) | body |  | Response element for GetCase that provides the case status. Options for statuses include `Submitted \| Detection and Analysis \| Eradication, Containment and Recovery \| Post-Incident Activities \| Closed` |
| `engagementType` | [EngagementType](shapes-1.md#engagementtype) | body |  | Response element for GetCase that provides the engagement type. Options for engagement type include `Active Security Event \| Investigations` |
| `reportedIncidentStartDate` | timestamp | body |  | Response element for GetCase that provides the customer provided incident start date. |
| `actualIncidentStartDate` | timestamp | body |  | Response element for GetCase that provides the actual incident start date as identified by data analysis during the investigation. |
| `impactedAwsRegions` | list<[ImpactedAwsRegion](shapes-1.md#impactedawsregion)> | body | length 0..50 | Response element for GetCase that provides the impacted regions. |
| `threatActorIpAddresses` | list<[ThreatActorIp](shapes-1.md#threatactorip)> | body | length 0..200 | Response element for GetCase that provides a list of suspicious IP addresses associated with unauthorized activity. |
| `pendingAction` | [PendingAction](shapes-1.md#pendingaction) | body |  | Response element for GetCase that identifies the case is waiting on customer input. |
| `impactedAccounts` | list<string> | body | length 0..200 | Response element for GetCase that provides a list of impacted accounts. |
| `watchers` | list<[Watcher](shapes-1.md#watcher)> | body | length 0..30 | Response element for GetCase that provides a list of Watchers added to the case. |
| `createdDate` | timestamp | body |  | Response element for GetCase that provides the date the case was created. |
| `lastUpdatedDate` | timestamp | body |  | Response element for GetCase that provides the date a case was last modified. |
| `closureCode` | [ClosureCode](shapes-1.md#closurecode) | body |  | Response element for GetCase that provides the summary code for why a case was closed. |
| `resolverType` | [ResolverType](shapes-1.md#resolvertype) | body |  | Response element for GetCase that provides the current resolver types. |
| `impactedServices` | list<string> | body | length 0..600 | Response element for GetCase that provides a list of impacted services. |
| `caseAttachments` | list<[CaseAttachmentAttributes](shapes-1.md#caseattachmentattributes)> | body | length 0..50 | Response element for GetCase that provides a list of current case attachments. |
| `closedDate` | timestamp | body |  | Response element for GetCase that provides the date a specified case was closed. |
| `caseMetadata` | list<[CaseMetadataEntry](shapes-1.md#casemetadataentry)> | body | length 1..30 | Case response metadata |

Example from the model (`smithy.api#examples` of `GetCase`, lines 1753-1802 of the model file, verbatim): Invoke GetCase

```json
          {
            "title": "Invoke GetCase",
            "input": {
              "caseId": "8403556009"
            },
            "output": {
              "title": "My sample case",
              "caseArn": "arn:aws:security-ir:us-west-1:123456789012:case/1234567890",
              "description": "Case description",
              "caseStatus": "Submitted",
              "engagementType": "Investigation",
              "reportedIncidentStartDate": "2023-03-27T15:32:01.789Z",
              "actualIncidentStartDate": "2023-03-27T15:32:01.789Z",
              "impactedAwsRegions": [
                {
                  "region": "ap-southeast-1"
                }
              ],
              "threatActorIpAddresses": [
                {
                  "ipAddress": "192.168.192.168",
                  "userAgent": "Browser"
                }
              ],
              "pendingAction": "Customer",
              "impactedAccounts": [
                "000000000000",
                "111111111111"
              ],
              "watchers": [
                {
                  "email": "alice@example.com",
                  "name": "Alice",
                  "jobTitle": "CEO"
                },
                {
                  "email": "bob@example.com",
                  "name": "Bob",
                  "jobTitle": "CFO"
                }
              ],
              "createdDate": "2023-01-27T15:32:01.789Z",
              "lastUpdatedDate": "2023-02-27T15:32:01.789Z",
              "resolverType": "Self",
              "impactedServices": [
                "Amazon EC2",
                "Amazon EKS"
              ]
            }
          }
```

### `GetCaseAttachmentDownloadUrl`

- Returns a Pre-Signed URL for downloading attachments from a case.
- HTTP: `GET /v1/cases/{caseId}/get-presigned-url/{attachmentId}` (success 201)
- CLI: `aws security-ir get-case-attachment-download-url`
- boto3: `get_case_attachment_download_url` (client `security-ir`)
- IAM actions: `security-ir:GetCaseAttachmentDownloadUrl`
- Read-only

Request (`GetCaseAttachmentDownloadUrlRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `caseId` | string | uri | yes | length 10..32; pattern `^\d{10,32}` | Required element for GetCaseAttachmentDownloadUrl to identify the case ID for downloading an attachment from. |
| `attachmentId` | string | uri | yes | pattern `^[0-9a-fA-F]{8}\b-[0-9a-fA-F]{4}\b-[0-9a-fA-F]{4}\b-[0-9a-fA-F]{4}\b-[0-9a-fA-F]{12}$` | Required element for GetCaseAttachmentDownloadUrl to identify the attachment ID for downloading an attachment. |

Response (`GetCaseAttachmentDownloadUrlResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `attachmentPresignedUrl` | string | body | pattern `^https?://(?:www.)?[a-zA-Z0-9@:._+~#=-]{2,256}\.[a-z]{2,6}\b(?:[-a-zA-Z0-9@:%_+.~#?&/=]{0,2048})$`; sensitive | Response element providing the Amazon S3 presigned URL to download an attachment. |

Example from the model (`smithy.api#examples` of `GetCaseAttachmentDownloadUrl`, lines 1830-1839 of the model file, verbatim): Invoke GetCaseAttachmentDownloadUrl

```json
          {
            "title": "Invoke GetCaseAttachmentDownloadUrl",
            "input": {
              "caseId": "8403556009",
              "attachmentId": "3C5A6B89-1DEF-4C2D-A5B6-123456789ABC"
            },
            "output": {
              "attachmentPresignedUrl": "https://presignedurl.com"
            }
          }
```

### `GetCaseAttachmentUploadUrl`

- Uploads an attachment to a case.
- HTTP: `POST /v1/cases/{caseId}/get-presigned-url` (success 201)
- CLI: `aws security-ir get-case-attachment-upload-url`
- boto3: `get_case_attachment_upload_url` (client `security-ir`)
- IAM actions: `security-ir:GetCaseAttachmentUploadUrl`
- Idempotent

Request (`GetCaseAttachmentUploadUrlRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `caseId` | string | uri | yes | length 10..32; pattern `^\d{10,32}` | Required element for GetCaseAttachmentUploadUrl to identify the case ID for uploading an attachment. |
| `fileName` | string | body | yes | length 1..255; pattern `^[a-zA-Z0-9._-]+$`; sensitive | Required element for GetCaseAttachmentUploadUrl to identify the file name of the attachment to upload. |
| `contentLength` | long | body | yes | range 1..104857600 | Required element for GetCaseAttachmentUploadUrl to identify the size of the file attachment. |
| `clientToken` | string | body | no | length 1..255 | Note:<br>The `clientToken` field is an idempotency key used to ensure that repeated attempts for a single action will be ignored by the server during retries. A caller supplied unique ID (typically a UUID) should be provided. |

Response (`GetCaseAttachmentUploadUrlResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `attachmentPresignedUrl` | string | body | pattern `^https?://(?:www.)?[a-zA-Z0-9@:._+~#=-]{2,256}\.[a-z]{2,6}\b(?:[-a-zA-Z0-9@:%_+.~#?&/=]{0,2048})$`; sensitive | Response element providing the Amazon S3 presigned URL to upload the attachment. |

Example from the model (`smithy.api#examples` of `GetCaseAttachmentUploadUrl`, lines 1915-1925 of the model file, verbatim): Invoke GetCaseAttachmentUploadUrl

```json
          {
            "title": "Invoke GetCaseAttachmentUploadUrl",
            "input": {
              "caseId": "8403556009",
              "fileName": "TestFileName",
              "contentLength": 1500
            },
            "output": {
              "attachmentPresignedUrl": "https://presignedurl.com"
            }
          }
```

### `GetFindingMetrics`

- Returns finding-lifecycle metrics for a membership over a specified date range. This read-only operation provides aggregate counts that describe how security findings progressed through the finding lifecycle, from ingestion through triage, investigation, and escalation, including false-positive, true-positive, and in-progress counts. The metrics are scoped to a single membership and to a day-aligned UTC date range.
- HTTP: `GET /v1/membership/{membershipId}/finding-metrics` (success 200)
- CLI: `aws security-ir get-finding-metrics`
- boto3: `get_finding_metrics` (client `security-ir`)
- IAM actions: `security-ir:GetFindingMetrics`
- Read-only

Request (`GetFindingMetricsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `membershipId` | string | uri | yes | length 12..34; pattern `^m-[a-z0-9]{10,32}$` | The unique identifier of the membership to retrieve finding-lifecycle metrics for. |
| `startDate` | timestamp | query `startDate` | yes |  | The start of the date range to retrieve metrics for. This value is the beginning of a day-aligned UTC window and is inclusive. |
| `endDate` | timestamp | query `endDate` | yes |  | The end of the date range to retrieve metrics for. This value is the end of a day-aligned UTC window and is inclusive. |

Response (`GetFindingMetricsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `findingsIngestedSecurityHub` | long | body |  | The number of findings ingested from AWS Security Hub during the requested date range. |
| `findingsIngestedGuardDuty` | long | body |  | The number of findings ingested from Amazon GuardDuty during the requested date range. |
| `findingsTriaged` | long | body |  | The number of findings triaged during the requested date range. |
| `findingsTriagedFalsePositive` | long | body |  | The number of triaged findings that were closed as false positives during the requested date range. |
| `totalFindingsInvestigated` | long | body |  | The total number of findings investigated during the requested date range. |
| `findingsInvestigated` | long | body |  | The number of findings investigated during the requested date range. |
| `findingsInvestigatedFalsePositive` | long | body |  | The number of investigated findings that were closed as false positives during the requested date range. |
| `findingsEscalated` | long | body |  | The number of findings escalated during the requested date range. |
| `findingsEscalatedFalsePositive` | long | body |  | The number of escalated findings that were closed as false positives during the requested date range. |
| `findingsTruePositive` | long | body |  | The number of findings confirmed as true positives during the requested date range. |
| `findingsTriagedInProgress` | long | body |  | The number of findings whose triage was in progress during the requested date range. |
| `findingsInvestigatedInProgress` | long | body |  | The number of findings whose investigation was in progress during the requested date range. |
| `findingsEscalatedInProgress` | long | body |  | The number of findings whose escalation was in progress during the requested date range. |
| `postureFindings` | long | body |  | The number of findings triaged as posture or low-fidelity during the requested date range. |

Example from the model (`smithy.api#examples` of `GetFindingMetrics`, lines 2232-2255 of the model file, verbatim): Retrieve finding-lifecycle metrics for a membership

```json
          {
            "title": "Retrieve finding-lifecycle metrics for a membership",
            "input": {
              "membershipId": "m-a1b2c3d4e5f",
              "startDate": "2026-08-01T00:00:00Z",
              "endDate": "2026-08-18T00:00:00Z"
            },
            "output": {
              "findingsIngestedSecurityHub": 120,
              "findingsIngestedGuardDuty": 45,
              "findingsTriaged": 165,
              "findingsTriagedFalsePositive": 30,
              "postureFindings": 25,
              "totalFindingsInvestigated": 100,
              "findingsTriagedInProgress": 10,
              "findingsInvestigated": 60,
              "findingsInvestigatedFalsePositive": 12,
              "findingsEscalated": 8,
              "findingsEscalatedFalsePositive": 2,
              "findingsTruePositive": 6,
              "findingsInvestigatedInProgress": 40,
              "findingsEscalatedInProgress": 0
            }
          }
```

### `GetMembership`

- Returns the attributes of a membership.
- HTTP: `GET /v1/membership/{membershipId}` (success 200)
- CLI: `aws security-ir get-membership`
- boto3: `get_membership` (client `security-ir`)
- IAM actions: `security-ir:GetMembership`
- Read-only

Request (`GetMembershipRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `membershipId` | string | uri | yes | length 12..34; pattern `^m-[a-z0-9]{10,32}$` | Required element for GetMembership to identify the membership ID to query. |

Response (`GetMembershipResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `membershipId` | string | body | length 12..34; pattern `^m-[a-z0-9]{10,32}$` | Response element for GetMembership that provides the queried membership ID. |
| `accountId` | string | body | length 12..12; pattern `^[0-9]{12}$` | Response element for GetMembership that provides the account configured to manage the membership. |
| `region` | [AwsRegion](shapes-1.md#awsregion) | body |  | Response element for GetMembership that provides the region configured to manage the membership. |
| `membershipName` | string | body | length 3..50; sensitive | Response element for GetMembership that provides the configured membership name. |
| `membershipArn` | string | body | length 12..80; pattern `^arn:aws:security-ir:\w+?-\w+?-\d+:[0-9]{12}:membership/m-[a-z0-9]{10,32}$` | Response element for GetMembership that provides the membership ARN. |
| `membershipStatus` | [MembershipStatus](shapes-1.md#membershipstatus) | body |  | Response element for GetMembership that provides the current membership status. |
| `membershipActivationTimestamp` | timestamp | body |  | Response element for GetMembership that provides the configured membership activation timestamp. |
| `membershipDeactivationTimestamp` | timestamp | body |  | Response element for GetMembership that provides the configured membership name deactivation timestamp. |
| `customerType` | [CustomerType](shapes-1.md#customertype) | body |  | Response element for GetMembership that provides the configured membership type. Options include `Standalone \| Organizations`. |
| `numberOfAccountsCovered` | long | body |  | Response element for GetMembership that provides the number of accounts in the membership. |
| `incidentResponseTeam` | list<[IncidentResponder](shapes-1.md#incidentresponder)> | body | length 2..10 | Response element for GetMembership that provides the configured membership incident response team members. |
| `optInFeatures` | list<[OptInFeature](shapes-1.md#optinfeature)> | body | length 1..2 | Response element for GetMembership that provides the if opt-in features have been enabled. |
| `membershipAccountsConfigurations` | [MembershipAccountsConfigurations](shapes-1.md#membershipaccountsconfigurations) | body |  | The `membershipAccountsConfigurations` field contains the configuration details for member accounts within the Amazon Web Services Organizations membership structure.<br>This field returns a structure containing information about:<br>- Account configurations for member accounts<br>- Membership settings and preferences<br>- Account-level permissions and roles |

Example from the model (`smithy.api#examples` of `GetMembership`, lines 2428-2463 of the model file, verbatim): Invoke GetMembership

```json
          {
            "title": "Invoke GetMembership",
            "input": {
              "membershipId": "m-abcd1234efgh"
            },
            "output": {
              "membershipId": "m-abcd1234efgh",
              "accountId": "123412341234",
              "region": "af-south-1",
              "membershipName": "Example Membership",
              "membershipArn": "arn:aws:security-ir:us-west-1:123456789012:membership/m-abcd1234efgh",
              "membershipStatus": "Active",
              "membershipActivationTimestamp": "2023-03-27T15:32:01.789Z",
              "membershipDeactivationTimestamp": "2023-04-27T15:32:01.789Z",
              "customerType": "Standalone",
              "numberOfAccountsCovered": 50,
              "incidentResponseTeam": [
                {
                  "name": "Bob Jones",
                  "jobTitle": "Security Responder",
                  "email": "bob.jones@gmail.com"
                },
                {
                  "email": "alice@example.com",
                  "name": "Alice",
                  "jobTitle": "CEO"
                }
              ],
              "optInFeatures": [
                {
                  "featureName": "Triage",
                  "isEnabled": true
                }
              ]
            }
          }
```

### `ListCaseEdits`

- Views the case history for edits made to a designated case.
- HTTP: `POST /v1/cases/{caseId}/list-case-edits` (success 200)
- CLI: `aws security-ir list-case-edits`
- boto3: `list_case_edits` (client `security-ir`)
- IAM actions: `security-ir:ListCaseEdits`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListCaseEditsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | body | no | length ..2000 | An optional string that, if supplied, must be copied from the output of a previous call to ListCaseEdits. When provided in this manner, the API fetches the next page of results. |
| `maxResults` | integer | body | no | range 1..25; model default `25` | Optional element to identify how many results to obtain. There is a maximum value of 25. |
| `caseId` | string | uri | yes | length 10..32; pattern `^\d{10,32}` | Required element used with ListCaseEdits to identify the case to query. |

Response (`ListCaseEditsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body |  | An optional string that, if supplied on subsequent calls to ListCaseEdits, allows the API to fetch the next page of results. |
| `items` | list<[CaseEditItem](shapes-1.md#caseedititem)> | body |  | Response element for ListCaseEdits that includes the action, event timestamp, message, and principal for the response. |
| `total` | integer | body |  | Response element for ListCaseEdits that identifies the total number of edits. |

Example from the model (`smithy.api#examples` of `ListCaseEdits`, lines 3037-3053 of the model file, verbatim): Invoke ListCaseEdits

```json
          {
            "title": "Invoke ListCaseEdits",
            "input": {
              "caseId": "8403556009"
            },
            "output": {
              "items": [
                {
                  "eventTimestamp": "2023-03-27T15:32:01.789Z",
                  "principal": "00000000000",
                  "action": "Add comment",
                  "message": "Added comment to ask question to responder."
                }
              ],
              "total": 1
            }
          }
```

### `ListCases`

- Lists all cases the requester has access to.
- HTTP: `POST /v1/list-cases` (success 200)
- CLI: `aws security-ir list-cases`
- boto3: `list_cases` (client `security-ir`)
- IAM actions: `security-ir:ListCases`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListCasesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | body | no | length ..2000 | An optional string that, if supplied, must be copied from the output of a previous call to ListCases. When provided in this manner, the API fetches the next page of results. |
| `maxResults` | integer | body | no | range 1..25; model default `25` | Optional element for ListCases to limit the number of responses. |

Response (`ListCasesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body |  | An optional string that, if supplied on subsequent calls to ListCases, allows the API to fetch the next page of results. |
| `items` | list<[ListCasesItem](shapes-1.md#listcasesitem)> | body |  | Response element for ListCases that includes caseARN, caseID, caseStatus, closedDate, createdDate, engagementType, lastUpdatedDate, pendingAction, resolverType, and title for each response. |
| `total` | long | body |  | Response element for ListCases providing the total number of responses. |

Example from the model (`smithy.api#examples` of `ListCases`, lines 3169-3190 of the model file, verbatim): Invoke ListCases

```json
          {
            "title": "Invoke ListCases",
            "input": {
              "maxResults": 10
            },
            "output": {
              "items": [
                {
                  "caseId": "8403556009",
                  "lastUpdatedDate": "2023-03-27T15:32:01.789Z",
                  "title": "Example case title",
                  "caseArn": "arn:aws:security-ir:us-west-1:123456789012:case/1234567890",
                  "engagementType": "Security Incident",
                  "caseStatus": "Acknowledged",
                  "createdDate": "2023-01-27T15:32:01.789Z",
                  "resolverType": "Self",
                  "pendingAction": "None"
                }
              ],
              "total": 1
            }
          }
```

### `ListComments`

- Returns comments for a designated case.
- HTTP: `POST /v1/cases/{caseId}/list-comments` (success 200)
- CLI: `aws security-ir list-comments`
- boto3: `list_comments` (client `security-ir`)
- IAM actions: `security-ir:ListComments`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListCommentsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | body | no | length ..2000 | An optional string that, if supplied, must be copied from the output of a previous call to ListComments. When provided in this manner, the API fetches the next page of results. |
| `maxResults` | integer | body | no | range 1..25; model default `25` | Optional element for ListComments to limit the number of responses. |
| `caseId` | string | uri | yes | length 10..32; pattern `^\d{10,32}` | Required element for ListComments to designate the case to query. |

Response (`ListCommentsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body |  | An optional string that, if supplied on subsequent calls to ListComments, allows the API to fetch the next page of results. |
| `items` | list<[ListCommentsItem](shapes-1.md#listcommentsitem)> | body |  | Response element for ListComments providing the body, commentID, createDate, creator, lastUpdatedBy and lastUpdatedDate for each response. |
| `total` | integer | body |  | Response element for ListComments identifying the number of responses. |

Example from the model (`smithy.api#examples` of `ListComments`, lines 3397-3411 of the model file, verbatim): Invoke ListComments

```json
          {
            "title": "Invoke ListComments",
            "input": {
              "caseId": "8403556009"
            },
            "output": {
              "items": [
                {
                  "commentId": "000000",
                  "body": "Case comment body."
                }
              ],
              "total": 1
            }
          }
```

### `ListInvestigations`

- Lists all investigations associated with cases that the requester has access to. Investigations are performed by agents to analyze and respond to security incidents.
- HTTP: `GET /v1/cases/{caseId}/list-investigations` (success 200)
- CLI: `aws security-ir list-investigations`
- boto3: `list_investigations` (client `security-ir`)
- IAM actions: `security-ir:ListInvestigations`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `investigationActions`
- Read-only

Request (`ListInvestigationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no | length ..2000 | An optional string that, if supplied, must be copied from the output of a previous call to ListInvestigations. When provided in this manner, the API fetches the next page of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..25; model default `20` | Optional element for ListInvestigations to limit the number of responses. |
| `caseId` | string | uri | yes | length 10..32; pattern `^\d{10,32}` | Required element that specifies the unique identifier of the case for which to list investigations. |

Response (`ListInvestigationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body |  | An optional string that, if supplied on subsequent calls to ListInvestigations, allows the API to fetch the next page of results. |
| `investigationActions` | list<[InvestigationAction](shapes-1.md#investigationaction)> | body |  | A list of investigation actions associated with the returned investigations. Each action represents a specific step or activity performed during the investigation process. |

### `ListMemberships`

- Returns the memberships that the calling principal can access.
- HTTP: `POST /v1/memberships` (success 200)
- CLI: `aws security-ir list-memberships`
- boto3: `list_memberships` (client `security-ir`)
- IAM actions: `security-ir:ListMemberships`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListMembershipsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | body | no | length ..2000 | An optional string that, if supplied, must be copied from the output of a previous call to ListMemberships. When provided in this manner, the API fetches the next page of results. |
| `maxResults` | integer | body | no | range 1..25; model default `25` | Request element for ListMemberships to limit the number of responses. |

Response (`ListMembershipsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body |  | An optional string that, if supplied on subsequent calls to ListMemberships, allows the API to fetch the next page of results. |
| `items` | list<[ListMembershipItem](shapes-1.md#listmembershipitem)> | body |  | Request element for ListMemberships including the accountID, membershipARN, membershipID, membershipStatus, and region for each response. |

Example from the model (`smithy.api#examples` of `ListMemberships`, lines 3787-3803 of the model file, verbatim): Invoke ListMemberships

```json
          {
            "title": "Invoke ListMemberships",
            "input": {
              "maxResults": 10
            },
            "output": {
              "items": [
                {
                  "membershipId": "m-abcd1234efgh",
                  "accountId": "123123123123",
                  "region": "af-south-1",
                  "membershipArn": "arn:aws:security-ir:us-west-1:123456789012:membership/m-abcd1234efgh",
                  "membershipStatus": "Cancelled"
                }
              ]
            }
          }
```

### `ListTagsForResource`

- Returns currently configured tags on a resource.
- HTTP: `GET /v1/tags/{resourceArn}` (success 200)
- CLI: `aws security-ir list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `security-ir`)
- IAM actions: `security-ir:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 12..1010; pattern `^arn:aws:security-ir:\w+?-\w+?-\d+:[0-9]{12}:(membership/m-[a-z0-9]{10,32}\|case/[0-9]{10})$` | Required element for ListTagsForResource to provide the ARN to identify a specific resource. |

Response (`ListTagsForResourceOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tags` | map<string, string> | body | length ..200 | Response element for ListTagsForResource providing content for each configured tag. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `ListTagsForResource`, lines 3914-3925 of the model file, verbatim): Invoke ListTagsForResource

```json
          {
            "title": "Invoke ListTagsForResource",
            "input": {
              "resourceArn": "arn:aws:security-ir:us-west-1:123456789012:membership/m-abcd1234efgh"
            },
            "output": {
              "tags": {
                "key": "example-tag-key",
                "value": "example-tag-value"
              }
            }
          }
```

### `SendFeedback`

- Submits feedback about an investigation action or result. This operation allows users to provide usefulness ratings and comments to help improve the quality of investigation recommendations and actions.
- HTTP: `POST /v1/cases/{caseId}/feedback/{resultId}/send-feedback` (success 200)
- CLI: `aws security-ir send-feedback`
- boto3: `send_feedback` (client `security-ir`)
- IAM actions: `security-ir:SendFeedback`

Request (`SendFeedbackRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `caseId` | string | uri | yes | length 10..32; pattern `^\d{10,32}` | Required element that specifies the unique identifier of the case for which to submit feedback. |
| `resultId` | string | uri | yes | pattern `^inv-[a-z0-9]{10,32}$` | The unique identifier of the investigation result or action for which feedback is being provided. |
| `usefulness` | [UsefulnessRating](shapes-1.md#usefulnessrating) | body | yes |  | A rating indicating how useful the investigation result or action was. This helps improve future recommendations and investigation quality. |
| `comment` | string | body | no | length 1..1000 | Optional text feedback providing additional context or details about the usefulness rating. This can include specific suggestions for improvement or explanations of the rating. |

Response (`SendFeedbackResponse`):

(no members)

Example from the model (`smithy.api#examples` of `SendFeedback`, lines 4823-4832 of the model file, verbatim): Send positive feedback for investigation result

```json
          {
            "title": "Send positive feedback for investigation result",
            "input": {
              "caseId": "8403556009",
              "resultId": "inv-polkjhyuty",
              "usefulness": "USEFUL",
              "comment": "The CloudTrail analysis was very helpful in identifying the root cause of the security incident."
            },
            "output": {}
          },
```

Example from the model (`smithy.api#examples` of `SendFeedback`, lines 4833-4842 of the model file, verbatim): Send negative feedback with detailed comment

```json
          {
            "title": "Send negative feedback with detailed comment",
            "input": {
              "caseId": "8403556009",
              "resultId": "inv-irutjfhgjk",
              "usefulness": "NOT_USEFUL",
              "comment": "The investigation results were too generic and didn't provide actionable insights for our specific incident."
            },
            "output": {}
          }
```

### `TagResource`

- Adds a tag(s) to a designated resource.
- HTTP: `POST /v1/tags/{resourceArn}` (success 204)
- CLI: `aws security-ir tag-resource`
- boto3: `tag_resource` (client `security-ir`)
- IAM actions: `security-ir:TagResource`

Request (`TagResourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 12..1010; pattern `^arn:aws:security-ir:\w+?-\w+?-\d+:[0-9]{12}:(membership/m-[a-z0-9]{10,32}\|case/[0-9]{10})$` | Required element for TagResource to identify the ARN for the resource to add a tag to. |
| `tags` | map<string, string> | body | yes | length ..200 | Required element for ListTagsForResource to provide the content for a tag. |

Response (`TagResourceOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `TagResource`, lines 5019-5029 of the model file, verbatim): Invoke TagResource

```json
          {
            "title": "Invoke TagResource",
            "input": {
              "resourceArn": "arn:aws:security-ir:us-west-1:123456789012:membership/m-abcd1234efgh",
              "tags": {
                "key": "example-tag-key",
                "value": "example-tag-value"
              }
            },
            "output": {}
          }
```

### `UntagResource`

- Removes a tag(s) from a designate resource.
- HTTP: `DELETE /v1/tags/{resourceArn}` (success 200)
- CLI: `aws security-ir untag-resource`
- boto3: `untag_resource` (client `security-ir`)
- IAM actions: `security-ir:UntagResource`
- Idempotent

Request (`UntagResourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 12..1010; pattern `^arn:aws:security-ir:\w+?-\w+?-\d+:[0-9]{12}:(membership/m-[a-z0-9]{10,32}\|case/[0-9]{10})$` | Required element for UnTagResource to identify the ARN for the resource to remove a tag from. |
| `tagKeys` | list<string> | query `tagKeys` | yes |  | Required element for UnTagResource to identify tag to remove. |

Response (`UntagResourceOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `UntagResource`, lines 5206-5214 of the model file, verbatim): Invoke UntagResource

```json
          {
            "title": "Invoke UntagResource",
            "input": {
              "resourceArn": "arn:aws:security-ir:us-west-1:123456789012:membership/m-abcd1234efgh",
              "tagKeys": [
                "example-tag-key"
              ]
            }
          }
```

### `UpdateCase`

- Updates an existing case.
- HTTP: `POST /v1/cases/{caseId}/update-case` (success 200)
- CLI: `aws security-ir update-case`
- boto3: `update_case` (client `security-ir`)
- IAM actions: `security-ir:UpdateCase`

Request (`UpdateCaseRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `caseId` | string | uri | yes | length 10..32; pattern `^\d{10,32}` | Required element for UpdateCase to identify the case ID for updates. |
| `title` | string | body | no | length 1..300; sensitive | Optional element for UpdateCase to provide content for the title field. |
| `description` | string | body | no | length 1..8000; sensitive | Optional element for UpdateCase to provide content for the description field. |
| `reportedIncidentStartDate` | timestamp | body | no |  | Optional element for UpdateCase to provide content for the customer reported incident start date field. |
| `actualIncidentStartDate` | timestamp | body | no |  | Optional element for UpdateCase to provide content for the incident start date field. |
| `engagementType` | [EngagementType](shapes-1.md#engagementtype) | body | no |  | Optional element for UpdateCase to provide content for the engagement type field. `Available engagement types include Security Incident \| Investigation`. |
| `watchersToAdd` | list<[Watcher](shapes-1.md#watcher)> | body | no | length 0..30 | Optional element for UpdateCase to provide content to add additional watchers to a case. |
| `watchersToDelete` | list<[Watcher](shapes-1.md#watcher)> | body | no | length 0..30 | Optional element for UpdateCase to provide content to remove existing watchers from a case. |
| `threatActorIpAddressesToAdd` | list<[ThreatActorIp](shapes-1.md#threatactorip)> | body | no | length 0..200 | Optional element for UpdateCase to provide content to add additional suspicious IP addresses related to a case. |
| `threatActorIpAddressesToDelete` | list<[ThreatActorIp](shapes-1.md#threatactorip)> | body | no | length 0..200 | Optional element for UpdateCase to provide content to remove suspicious IP addresses from a case. |
| `impactedServicesToAdd` | list<string> | body | no | length 0..600 | Optional element for UpdateCase to provide content to add services impacted. |
| `impactedServicesToDelete` | list<string> | body | no | length 0..600 | Optional element for UpdateCase to provide content to remove services impacted. |
| `impactedAwsRegionsToAdd` | list<[ImpactedAwsRegion](shapes-1.md#impactedawsregion)> | body | no | length 0..50 | Optional element for UpdateCase to provide content to add regions impacted. |
| `impactedAwsRegionsToDelete` | list<[ImpactedAwsRegion](shapes-1.md#impactedawsregion)> | body | no | length 0..50 | Optional element for UpdateCase to provide content to remove regions impacted. |
| `impactedAccountsToAdd` | list<string> | body | no | length 0..200 | Optional element for UpdateCase to provide content to add accounts impacted.<br>Note:<br>AWS account ID's may appear less than 12 characters and need to be zero-prepended. An example would be `123123123` which is nine digits, and with zero-prepend would be `000123123123`. Not zero-prepending to 12 digits could result in errors. |
| `impactedAccountsToDelete` | list<string> | body | no | length 0..200 | Optional element for UpdateCase to provide content to add accounts impacted.<br>Note:<br>AWS account ID's may appear less than 12 characters and need to be zero-prepended. An example would be `123123123` which is nine digits, and with zero-prepend would be `000123123123`. Not zero-prepending to 12 digits could result in errors. |
| `caseMetadata` | list<[CaseMetadataEntry](shapes-1.md#casemetadataentry)> | body | no | length 1..30 | Metadata entries to update for the case. This allows you to modify custom key-value pairs associated with the case for organizational and tracking purposes. |

Response (`UpdateCaseResponse`):

(no members)

Example from the model (`smithy.api#examples` of `UpdateCase`, lines 5297-5356 of the model file, verbatim): Invoke UpdateCase

```json
          {
            "title": "Invoke UpdateCase",
            "input": {
              "caseId": "8403556009",
              "title": "My sample case",
              "description": "Case description",
              "reportedIncidentStartDate": "2023-03-27T15:32:01.789Z",
              "actualIncidentStartDate": "2023-03-25T15:32:01.789Z",
              "engagementType": "Investigation",
              "watchersToAdd": [
                {
                  "email": "Sam@example.com",
                  "name": "Same",
                  "jobTitle": "CEO"
                }
              ],
              "watchersToDelete": [
                {
                  "email": "bob@example.com",
                  "name": "Bob",
                  "jobTitle": "CFO"
                }
              ],
              "threatActorIpAddressesToAdd": [
                {
                  "ipAddress": "190.160.190.160",
                  "userAgent": "Browser"
                }
              ],
              "threatActorIpAddressesToDelete": [
                {
                  "ipAddress": "192.168.192.168",
                  "userAgent": "Browser"
                }
              ],
              "impactedServicesToAdd": [
                "Amazon EC2"
              ],
              "impactedServicesToDelete": [
                "Amazon EKS"
              ],
              "impactedAwsRegionsToAdd": [
                {
                  "region": "ap-southeast-1"
                }
              ],
              "impactedAwsRegionsToDelete": [
                {
                  "region": "us-east-1"
                }
              ],
              "impactedAccountsToAdd": [
                "000000000000"
              ],
              "impactedAccountsToDelete": [
                "111111111111"
              ]
            },
            "output": {}
          }
```

### `UpdateCaseComment`

- Updates an existing case comment.
- HTTP: `PUT /v1/cases/{caseId}/update-case-comment/{commentId}` (success 200)
- CLI: `aws security-ir update-case-comment`
- boto3: `update_case_comment` (client `security-ir`)
- IAM actions: `security-ir:UpdateCaseComment`
- Idempotent

Request (`UpdateCaseCommentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `caseId` | string | uri | yes | length 10..32; pattern `^\d{10,32}` | Required element for UpdateCaseComment to identify the case ID containing the comment to be updated. |
| `commentId` | string | uri | yes | length 6..6; pattern `^\d{6}$` | Required element for UpdateCaseComment to identify the case ID to be updated. |
| `body` | string | body | yes | length 1..12000; sensitive | Required element for UpdateCaseComment to identify the content for the comment to be updated. |

Response (`UpdateCaseCommentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `commentId` | string | body | length 6..6; pattern `^\d{6}$` | Response element for UpdateCaseComment providing the updated comment ID. |
| `body` | string | body | length 1..12000; sensitive | Response element for UpdateCaseComment providing the updated comment content. |

Example from the model (`smithy.api#examples` of `UpdateCaseComment`, lines 5383-5394 of the model file, verbatim): Invoke UpdateCaseComment

```json
          {
            "title": "Invoke UpdateCaseComment",
            "input": {
              "caseId": "8403556009",
              "commentId": "000000",
              "body": "Updated case comment."
            },
            "output": {
              "body": "Updated case comment.",
              "commentId": "000000"
            }
          }
```

### `UpdateCaseStatus`

- Updates the state transitions for a designated cases.<br>Self-managed: the following states are available for self-managed cases.<br>- Submitted → Detection and Analysis<br>- Submitted → Post-incident Activities<br>- Submitted → Containment, Eradication, and Recovery<br>- Detection and Analysis → Containment, Eradication, and Recovery<br>- Detection and Analysis → Post-incident Activities<br>- Containment, Eradication, and Recovery → Detection and Analysis<br>- Containment, Eradication, and Recovery → Post-incident Activities<br>- Post-incident Activities → Containment, Eradication, and Recovery<br>- Post-incident Activities → Detection and Analysis<br>- Any → Closed<br>AWS supported: You must use the `CloseCase` API to close.
- HTTP: `POST /v1/cases/{caseId}/update-case-status` (success 201)
- CLI: `aws security-ir update-case-status`
- boto3: `update_case_status` (client `security-ir`)
- IAM actions: `security-ir:UpdateCaseStatus`

Request (`UpdateCaseStatusRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `caseId` | string | uri | yes | length 10..32; pattern `^\d{10,32}` | Required element for UpdateCaseStatus to identify the case to update. |
| `caseStatus` | [SelfManagedCaseStatus](shapes-1.md#selfmanagedcasestatus) | body | yes |  | Required element for UpdateCaseStatus to identify the status for a case. Options include `Submitted \| Detection and Analysis \| Containment, Eradication and Recovery \| Post-incident Activities`. |

Response (`UpdateCaseStatusResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `caseStatus` | [SelfManagedCaseStatus](shapes-1.md#selfmanagedcasestatus) | body |  | Response element for UpdateCaseStatus showing the newly configured status. |

Example from the model (`smithy.api#examples` of `UpdateCaseStatus`, lines 5659-5668 of the model file, verbatim): Invoke UpdateCaseStatus

```json
          {
            "title": "Invoke UpdateCaseStatus",
            "input": {
              "caseId": "8403556009",
              "caseStatus": "Post-incident Activities"
            },
            "output": {
              "caseStatus": "Post-incident Activities"
            }
          }
```

### `UpdateMembership`

- Updates membership configuration.
- HTTP: `PUT /v1/membership/{membershipId}/update-membership` (success 200)
- CLI: `aws security-ir update-membership`
- boto3: `update_membership` (client `security-ir`)
- IAM actions: `security-ir:UpdateMembership`
- Idempotent

Request (`UpdateMembershipRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `membershipId` | string | uri | yes | length 12..34; pattern `^m-[a-z0-9]{10,32}$` | Required element for UpdateMembership to identify the membership to update. |
| `membershipName` | string | body | no | length 3..50; sensitive | Optional element for UpdateMembership to update the membership name. |
| `incidentResponseTeam` | list<[IncidentResponder](shapes-1.md#incidentresponder)> | body | no | length 2..10 | Optional element for UpdateMembership to update the membership name. |
| `optInFeatures` | list<[OptInFeature](shapes-1.md#optinfeature)> | body | no | length 1..2 | Optional element for UpdateMembership to enable or disable opt-in features for the service. |
| `membershipAccountsConfigurationsUpdate` | [MembershipAccountsConfigurationsUpdate](shapes-1.md#membershipaccountsconfigurationsupdate) | body | no |  | The `membershipAccountsConfigurationsUpdate` field in the `UpdateMembershipRequest` structure allows you to update the configuration settings for accounts within a membership.<br>This field is optional and contains a structure of type `MembershipAccountsConfigurationsUpdate` that specifies the updated account configurations for the membership. |
| `undoMembershipCancellation` | boolean | body | no |  | When set to true, reverses a previous membership cancellation and restores the membership to active status. |

Response (`UpdateMembershipResponse`):

(no members)

Example from the model (`smithy.api#examples` of `UpdateMembership`, lines 5745-5770 of the model file, verbatim): Invoke UpdateMembership

```json
          {
            "title": "Invoke UpdateMembership",
            "input": {
              "membershipId": "m-abcd1234efgh",
              "membershipName": "New membership name",
              "incidentResponseTeam": [
                {
                  "name": "Bob Jones",
                  "jobTitle": "Security Responder",
                  "email": "bob.jones@gmail.com"
                },
                {
                  "email": "alice@example.com",
                  "name": "Alice",
                  "jobTitle": "CEO"
                }
              ],
              "optInFeatures": [
                {
                  "featureName": "Triage",
                  "isEnabled": true
                }
              ]
            },
            "output": {}
          }
```

### `UpdateResolverType`

- Updates the resolver type for a case.<br>Important:<br>This operation only supports changing a case from Self-managed to AWS-supported resolution. Once a case is changed to AWS-supported, it cannot be changed back to Self-managed.
- HTTP: `POST /v1/cases/{caseId}/update-resolver-type` (success 200)
- CLI: `aws security-ir update-resolver-type`
- boto3: `update_resolver_type` (client `security-ir`)
- IAM actions: `security-ir:UpdateResolverType`

Request (`UpdateResolverTypeRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `caseId` | string | uri | yes | length 10..32; pattern `^\d{10,32}` | Required element for UpdateResolverType to identify the case to update. |
| `resolverType` | [ResolverType](shapes-1.md#resolvertype) | body | yes |  | Required element for UpdateResolverType to identify the new resolver.<br>Valid values are `AWS` (for AWS-supported) or `Self` (for Self-managed). Note that you can only transition from Self-managed to AWS-supported. Attempting to change an AWS-supported case to Self-managed will result in an error. |

Response (`UpdateResolverTypeResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `caseId` | string | body | length 10..32; pattern `^\d{10,32}` | Response element for UpdateResolver identifying the case ID being updated. |
| `caseStatus` | [CaseStatus](shapes-1.md#casestatus) | body |  | Response element for UpdateResolver identifying the current status of the case. |
| `resolverType` | [ResolverType](shapes-1.md#resolvertype) | body |  | Response element for UpdateResolver identifying the current resolver of the case.<br>This value will be `AWS` after a successful transition from Self-managed to AWS-supported. |

Example from the model (`smithy.api#examples` of `UpdateResolverType`, lines 5869-5880 of the model file, verbatim): Invoke UpdateResolverType

```json
          {
            "title": "Invoke UpdateResolverType",
            "input": {
              "caseId": "8403556009",
              "resolverType": "AWS"
            },
            "output": {
              "caseStatus": "Detection and Analysis",
              "resolverType": "AWS",
              "caseId": "8403556009"
            }
          }
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/security-ir/service/2018-05-10/security-ir-2018-05-10.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_security-ir.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/security-ir/2018-05-10/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Source inconsistency: the member `coverEntireOrganization` of `CreateMembershipRequest` has the trait `smithy.api#default` set to `true` (line 1602 of the model file; the Constraints column shows it as model default `true`), while the description of the same member (line 1603) says "This parameter is optional. If not specified, the default value is false." The table keeps both the model default and the description verbatim; because they disagree, set `coverEntireOrganization` explicitly in the request.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Corrected from the official docs: the model documentation of `GetCaseAttachmentDownloadUrl` says "Returns a Pre-Signed URL for uploading attachments into a case."; the operation returns a URL for downloading an attachment: the model describes its request members `caseId` and `attachmentId` as "Required element for GetCaseAttachmentDownloadUrl to identify the case ID for downloading an attachment from." and "Required element for GetCaseAttachmentDownloadUrl to identify the attachment ID for downloading an attachment.", and uploading is the operation `GetCaseAttachmentUploadUrl`, whose response element `attachmentPresignedUrl` the model describes as "Response element providing the Amazon S3 presigned URL to upload the attachment."; the API Reference page repeats the model text in the operation summary. The AWS Security Incident Response API Reference (GetCaseAttachmentDownloadUrl, response element `attachmentPresignedUrl`) (https://docs.aws.amazon.com/security-ir/latest/APIReference/API_GetCaseAttachmentDownloadUrl.html, retrieved 2026-12-15) states "Response element providing the Amazon S3 presigned URL to download an attachment.". The page shows the corrected text "Returns a Pre-Signed URL for downloading attachments from a case." instead of the model text.
- 1 official example(s) of the operations on this page are not shown: the secret-pattern gate matched a value that is neither one of the documented AWS example credentials on its allowlist nor a value containing the uppercase placeholder marker `EXAMPLE`.
- Source: https://docs.aws.amazon.com/cli/latest/reference/security-ir/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
