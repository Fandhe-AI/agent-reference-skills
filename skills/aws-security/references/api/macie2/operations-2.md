---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/macie2/service/2020-01-01/macie2-2020-01-01.json
---

# Amazon Macie 2 operations (macie2) (part 2/2)

## Signature / Usage

Operations of `macie2` (sdkId `Macie2`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `ListResourceProfileDetections`, built from the `smithy.api#http` trait; no values or body.

```http
GET /resource-profiles/detections HTTP/1.1
```

## Options / Props

### `ListResourceProfileDetections`

- Retrieves information about the types and amount of sensitive data that Amazon Macie found in an S3 bucket.
- HTTP: `GET /resource-profiles/detections` (success 200)
- CLI: `aws macie2 list-resource-profile-detections`
- boto3: `list_resource_profile_detections` (client `macie2`)
- IAM actions: `macie2:ListResourceProfileDetections`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `detections`, pageSize `maxResults`

Request (`ListResourceProfileDetectionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `maxResults` | no | range 1..25 | The maximum number of items to include in each page of a paginated response. |
| `nextToken` | string | query `nextToken` | no |  | The nextToken string that specifies which page of results to return in a paginated response. |
| `resourceArn` | string | query `resourceArn` | yes |  | The Amazon Resource Name (ARN) of the S3 bucket that the request applies to. |

Response (`ListResourceProfileDetectionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `detections` | list<[Detection](shapes-1.md#detection)> | body |  | An array of objects, one for each type of sensitive data that Amazon Macie found in the bucket. Each object reports the number of occurrences of the specified type and provides information about the custom data identifier or managed data identifier that detected the data. |
| `nextToken` | string | body |  | The string to use in a subsequent request to get the next page of results in a paginated response. This value is null if there are no additional pages. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListSensitivityInspectionTemplates`

- Retrieves a subset of information about the sensitivity inspection template for an account.
- HTTP: `GET /templates/sensitivity-inspections` (success 200)
- CLI: `aws macie2 list-sensitivity-inspection-templates`
- boto3: `list_sensitivity_inspection_templates` (client `macie2`)
- IAM actions: `macie2:ListSensitivityInspectionTemplates`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `sensitivityInspectionTemplates`, pageSize `maxResults`

Request (`ListSensitivityInspectionTemplatesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `maxResults` | no | range 1..25 | The maximum number of items to include in each page of a paginated response. |
| `nextToken` | string | query `nextToken` | no |  | The nextToken string that specifies which page of results to return in a paginated response. |

Response (`ListSensitivityInspectionTemplatesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body |  | The string to use in a subsequent request to get the next page of results in a paginated response. This value is null if there are no additional pages. |
| `sensitivityInspectionTemplates` | list<[SensitivityInspectionTemplatesEntry](shapes-2.md#sensitivityinspectiontemplatesentry)> | body |  | An array that specifies the unique identifier and name of the sensitivity inspection template for the account. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListTagsForResource`

- Retrieves the tags (keys and values) that are associated with an Amazon Macie resource.
- HTTP: `GET /tags/{resourceArn}` (success 200)
- CLI: `aws macie2 list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `macie2`)
- IAM actions: `macie2:ListTagsForResource`

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the resource. |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tags` | map<string, string> | body |  | A map of key-value pairs that specifies which tags (keys and values) are associated with the resource. |

### `PutClassificationExportConfiguration`

- Adds or updates the configuration settings for storing data classification results.
- HTTP: `PUT /classification-export-configuration` (success 200)
- CLI: `aws macie2 put-classification-export-configuration`
- boto3: `put_classification_export_configuration` (client `macie2`)
- IAM actions: `macie2:PutClassificationExportConfiguration`

Request (`PutClassificationExportConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `configuration` | [ClassificationExportConfiguration](shapes-1.md#classificationexportconfiguration) | body | yes |  | The location to store data classification results in, and the encryption settings to use when storing results in that location. |

Response (`PutClassificationExportConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `configuration` | [ClassificationExportConfiguration](shapes-1.md#classificationexportconfiguration) | body |  | The location where the data classification results are stored, and the encryption settings that are used when storing results in that location. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `PutFindingsPublicationConfiguration`

- Updates the configuration settings for publishing findings to Security Hub.
- HTTP: `PUT /findings-publication-configuration` (success 200)
- CLI: `aws macie2 put-findings-publication-configuration`
- boto3: `put_findings_publication_configuration` (client `macie2`)
- IAM actions: `macie2:PutFindingsPublicationConfiguration`

Request (`PutFindingsPublicationConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clientToken` | string | body | no |  | A unique, case-sensitive token that you provide to ensure the idempotency of the request. |
| `securityHubConfiguration` | [SecurityHubConfiguration](shapes-2.md#securityhubconfiguration) | body | no |  | The configuration settings that determine which findings to publish to Security Hub. |

Response (`PutFindingsPublicationConfigurationResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `SearchResources`

- Retrieves (queries) statistical data and other information about Amazon Web Services resources that Amazon Macie monitors and analyzes for an account.
- HTTP: `POST /datasources/search-resources` (success 200)
- CLI: `aws macie2 search-resources`
- boto3: `search_resources` (client `macie2`)
- IAM actions: `macie2:SearchResources`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `matchingResources`, pageSize `maxResults`

Request (`SearchResourcesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `bucketCriteria` | [SearchResourcesBucketCriteria](shapes-2.md#searchresourcesbucketcriteria) | body | no |  | The filter conditions that determine which S3 buckets to include or exclude from the query results. |
| `maxResults` | integer | body | no |  | The maximum number of items to include in each page of the response. The default value is 50. |
| `nextToken` | string | body | no |  | The nextToken string that specifies which page of results to return in a paginated response. |
| `sortCriteria` | [SearchResourcesSortCriteria](shapes-1.md#searchresourcessortcriteria) | body | no |  | The criteria to use to sort the results. |

Response (`SearchResourcesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `matchingResources` | list<[MatchingResource](shapes-1.md#matchingresource)> | body |  | An array of objects, one for each resource that matches the filter criteria specified in the request. |
| `nextToken` | string | body |  | The string to use in a subsequent request to get the next page of results in a paginated response. This value is null if there are no additional pages. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `TagResource`

- Adds or updates one or more tags (keys and values) that are associated with an Amazon Macie resource.
- HTTP: `POST /tags/{resourceArn}` (success 204)
- CLI: `aws macie2 tag-resource`
- boto3: `tag_resource` (client `macie2`)
- IAM actions: `macie2:TagResource`

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the resource. |
| `tags` | map<string, string> | body | yes |  | A map of key-value pairs that specifies the tags to associate with the resource.<br>A resource can have a maximum of 50 tags. Each tag consists of a tag key and an associated tag value. The maximum length of a tag key is 128 characters. The maximum length of a tag value is 256 characters. |

Response (`TagResourceResponse`):

(no members)

### `TestCustomDataIdentifier`

- Tests criteria for a custom data identifier.
- HTTP: `POST /custom-data-identifiers/test` (success 200)
- CLI: `aws macie2 test-custom-data-identifier`
- boto3: `test_custom_data_identifier` (client `macie2`)
- IAM actions: `macie2:TestCustomDataIdentifier`

Request (`TestCustomDataIdentifierRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ignoreWords` | list<string> | body | no |  | An array that lists specific character sequences (ignore words) to exclude from the results. If the text matched by the regular expression contains any string in this array, Amazon Macie ignores it. The array can contain as many as 10 ignore words. Each ignore word can contain 4-90 UTF-8 characters. Ignore words are case sensitive. |
| `keywords` | list<string> | body | no |  | An array that lists specific character sequences (keywords), one of which must precede and be within proximity (maximumMatchDistance) of the regular expression to match. The array can contain as many as 50 keywords. Each keyword can contain 3-90 UTF-8 characters. Keywords aren't case sensitive. |
| `maximumMatchDistance` | integer | body | no |  | The maximum number of characters that can exist between the end of at least one complete character sequence specified by the keywords array and the end of the text that matches the regex pattern. If a complete keyword precedes all the text that matches the pattern and the keyword is within the specified distance, Amazon Macie includes the result. The distance can be 1-300 characters. The default value is 50. |
| `regex` | string | body | yes |  | The regular expression (regex) that defines the pattern to match. The expression can contain as many as 512 characters. |
| `sampleText` | string | body | yes |  | The sample text to inspect by using the custom data identifier. The text can contain as many as 1,000 characters. |

Response (`TestCustomDataIdentifierResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `matchCount` | integer | body |  | The number of occurrences of sample text that matched the criteria specified by the custom data identifier. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UntagResource`

- Removes one or more tags (keys and values) from an Amazon Macie resource.
- HTTP: `DELETE /tags/{resourceArn}` (success 204)
- CLI: `aws macie2 untag-resource`
- boto3: `untag_resource` (client `macie2`)
- IAM actions: `macie2:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the resource. |
| `tagKeys` | list<string> | query `tagKeys` | yes |  | One or more tags (keys) to remove from the resource. In an HTTP request to remove multiple tags, append the tagKeys parameter and argument for each tag to remove, separated by an ampersand (&). |

Response (`UntagResourceResponse`):

(no members)

### `UpdateAllowList`

- Updates the settings for an allow list.
- HTTP: `PUT /allow-lists/{id}` (success 200)
- CLI: `aws macie2 update-allow-list`
- boto3: `update_allow_list` (client `macie2`)
- IAM actions: `macie2:UpdateAllowList`

Request (`UpdateAllowListRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `criteria` | [AllowListCriteria](shapes-1.md#allowlistcriteria) | body | yes |  | The criteria that specify the text or text pattern to ignore. The criteria can be the location and name of an S3 object that lists specific text to ignore (s3WordsList), or a regular expression that defines a text pattern to ignore (regex).<br>You can change a list's underlying criteria, such as the name of the S3 object or the regular expression to use. However, you can't change the type from s3WordsList to regex or the other way around. |
| `description` | string | body | no | length 1..512; pattern `^[\s\S]+$` | A custom description of the allow list. The description can contain as many as 512 characters. |
| `id` | string | uri | yes |  | The unique identifier for the Amazon Macie resource that the request applies to. |
| `name` | string | body | yes | length 1..128; pattern `^.+$` | A custom name for the allow list. The name can contain as many as 128 characters. |

Response (`UpdateAllowListResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | body | length 71..89; pattern `^arn:(aws\|aws-cn\|aws-us-gov):macie2:[a-z1-9-]{9,20}:\d{12}:allow-list\/[a-z0-9]{22}$` | The Amazon Resource Name (ARN) of the allow list. |
| `id` | string | body | length 22..22; pattern `^[a-z0-9]{22}$` | The unique identifier for the allow list. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateAutomatedDiscoveryConfiguration`

- Changes the configuration settings and status of automated sensitive data discovery for an organization or standalone account.
- HTTP: `PUT /automated-discovery/configuration` (success 200)
- CLI: `aws macie2 update-automated-discovery-configuration`
- boto3: `update_automated_discovery_configuration` (client `macie2`)
- IAM actions: `macie2:UpdateAutomatedDiscoveryConfiguration`

Request (`UpdateAutomatedDiscoveryConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `autoEnableOrganizationMembers` | [AutoEnableMode](shapes-1.md#autoenablemode) | body | no |  | Specifies whether to automatically enable automated sensitive data discovery for accounts in the organization. Valid values are: ALL (default), enable it for all existing accounts and new member accounts; NEW, enable it only for new member accounts; and, NONE, don't enable it for any accounts.<br>If you specify NEW or NONE, automated sensitive data discovery continues to be enabled for any existing accounts that it's currently enabled for. To enable or disable it for individual member accounts, specify NEW or NONE, and then enable or disable it for each account by using the BatchUpdateAutomatedDiscoveryAccounts operation. |
| `status` | [AutomatedDiscoveryStatus](shapes-1.md#automateddiscoverystatus) | body | yes |  | The new status of automated sensitive data discovery for the organization or account. Valid values are: ENABLED, start or resume all automated sensitive data discovery activities; and, DISABLED, stop performing all automated sensitive data discovery activities.<br>If you specify DISABLED for an administrator account, you also disable automated sensitive data discovery for all member accounts in the organization. |

Response (`UpdateAutomatedDiscoveryConfigurationResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateClassificationJob`

- Changes the status of a classification job.
- HTTP: `PATCH /jobs/{jobId}` (success 200)
- CLI: `aws macie2 update-classification-job`
- boto3: `update_classification_job` (client `macie2`)
- IAM actions: `macie2:UpdateClassificationJob`

Request (`UpdateClassificationJobRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `jobId` | string | uri | yes |  | The unique identifier for the classification job. |
| `jobStatus` | [JobStatus](shapes-1.md#jobstatus) | body | yes |  | The new status for the job. Valid values are:<br>- CANCELLED - Stops the job permanently and cancels it. This value is valid only if the job's current status is IDLE, PAUSED, RUNNING, or USER_PAUSED.<br>If you specify this value and the job's current status is RUNNING, Amazon Macie immediately begins to stop all processing tasks for the job. You can't resume or restart a job after you cancel it.<br>- RUNNING - Resumes the job. This value is valid only if the job's current status is USER_PAUSED.<br>If you paused the job while it was actively running and you specify this value less than 30 days after you paused the job, Macie immediately resumes processing from the point where you paused the job. Otherwise, Macie resumes the job according to the schedule and other settings for the job.<br>- USER_PAUSED - Pauses the job temporarily. This value is valid only if the job's current status is IDLE, PAUSED, or RUNNING. If you specify this value and the job's current status is RUNNING, Macie immediately begins to pause all processing tasks for the job.<br>If you pause a one-time job and you don't resume it within 30 days, the job expires and Macie cancels the job. If you pause a recurring job when its status is RUNNING and you don't resume it within 30 days, the job run expires and Macie cancels the run. To check the expiration date, refer to the UserPausedDetails.jobExpiresAt property. |

Response (`UpdateClassificationJobResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateClassificationScope`

- Updates the classification scope settings for an account.
- HTTP: `PATCH /classification-scopes/{id}` (success 200)
- CLI: `aws macie2 update-classification-scope`
- boto3: `update_classification_scope` (client `macie2`)
- IAM actions: `macie2:UpdateClassificationScope`

Request (`UpdateClassificationScopeRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `id` | string | uri | yes |  | The unique identifier for the Amazon Macie resource that the request applies to. |
| `s3` | [S3ClassificationScopeUpdate](shapes-1.md#s3classificationscopeupdate) | body | no |  | The S3 buckets to add or remove from the exclusion list defined by the classification scope. |

Response (`UpdateClassificationScopeResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateFindingsFilter`

- Updates the criteria and other settings for a findings filter.
- HTTP: `PATCH /findingsfilters/{id}` (success 200)
- CLI: `aws macie2 update-findings-filter`
- boto3: `update_findings_filter` (client `macie2`)
- IAM actions: `macie2:UpdateFindingsFilter`

Request (`UpdateFindingsFilterRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `action` | [FindingsFilterAction](shapes-1.md#findingsfilteraction) | body | no |  | The action to perform on findings that match the filter criteria (findingCriteria). Valid values are: ARCHIVE, suppress (automatically archive) the findings; and, NOOP, don't perform any action on the findings. |
| `clientToken` | string | body | no |  | A unique, case-sensitive token that you provide to ensure the idempotency of the request. |
| `description` | string | body | no |  | A custom description of the filter. The description can contain as many as 512 characters.<br>We strongly recommend that you avoid including any sensitive data in the description of a filter. Other users of your account might be able to see this description, depending on the actions that they're allowed to perform in Amazon Macie. |
| `findingCriteria` | [FindingCriteria](shapes-1.md#findingcriteria) | body | no |  | The criteria to use to filter findings. |
| `id` | string | uri | yes |  | The unique identifier for the Amazon Macie resource that the request applies to. |
| `name` | string | body | no |  | A custom name for the filter. The name must contain at least 3 characters and can contain as many as 64 characters.<br>We strongly recommend that you avoid including any sensitive data in the name of a filter. Other users of your account might be able to see this name, depending on the actions that they're allowed to perform in Amazon Macie. |
| `position` | integer | body | no |  | The position of the filter in the list of saved filters on the Amazon Macie console. This value also determines the order in which the filter is applied to findings, relative to other filters that are also applied to the findings. |

Response (`UpdateFindingsFilterResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | body |  | The Amazon Resource Name (ARN) of the filter that was updated. |
| `id` | string | body |  | The unique identifier for the filter that was updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateMacieSession`

- Suspends or re-enables Amazon Macie, or updates the configuration settings for a Macie account.
- HTTP: `PATCH /macie` (success 200)
- CLI: `aws macie2 update-macie-session`
- boto3: `update_macie_session` (client `macie2`)
- IAM actions: `macie2:UpdateMacieSession`

Request (`UpdateMacieSessionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `findingPublishingFrequency` | [FindingPublishingFrequency](shapes-1.md#findingpublishingfrequency) | body | no |  | Specifies how often to publish updates to policy findings for the account. This includes publishing updates to Security Hub and Amazon EventBridge (formerly Amazon CloudWatch Events). |
| `status` | [MacieStatus](shapes-1.md#maciestatus) | body | no |  | Specifies a new status for the account. Valid values are: ENABLED, resume all Amazon Macie activities for the account; and, PAUSED, suspend all Macie activities for the account. |

Response (`UpdateMacieSessionResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateMemberSession`

- Enables an Amazon Macie administrator to suspend or re-enable Macie for a member account.
- HTTP: `PATCH /macie/members/{id}` (success 200)
- CLI: `aws macie2 update-member-session`
- boto3: `update_member_session` (client `macie2`)
- IAM actions: `macie2:UpdateMemberSession`

Request (`UpdateMemberSessionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `id` | string | uri | yes |  | The unique identifier for the Amazon Macie resource that the request applies to. |
| `status` | [MacieStatus](shapes-1.md#maciestatus) | body | yes |  | Specifies the new status for the account. Valid values are: ENABLED, resume all Amazon Macie activities for the account; and, PAUSED, suspend all Macie activities for the account. |

Response (`UpdateMemberSessionResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateOrganizationConfiguration`

- Updates the Amazon Macie configuration settings for an organization in Organizations.
- HTTP: `PATCH /admin/configuration` (success 200)
- CLI: `aws macie2 update-organization-configuration`
- boto3: `update_organization_configuration` (client `macie2`)
- IAM actions: `macie2:UpdateOrganizationConfiguration`

Request (`UpdateOrganizationConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `autoEnable` | boolean | body | yes |  | Specifies whether to enable Amazon Macie automatically for accounts that are added to the organization in Organizations. |

Response (`UpdateOrganizationConfigurationResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateResourceProfile`

- Updates the sensitivity score for an S3 bucket.
- HTTP: `PATCH /resource-profiles` (success 200)
- CLI: `aws macie2 update-resource-profile`
- boto3: `update_resource_profile` (client `macie2`)
- IAM actions: `macie2:UpdateResourceProfile`

Request (`UpdateResourceProfileRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | query `resourceArn` | yes |  | The Amazon Resource Name (ARN) of the S3 bucket that the request applies to. |
| `sensitivityScoreOverride` | integer | body | no |  | The new sensitivity score for the bucket. Valid values are: 100, assign the maximum score and apply the Sensitive label to the bucket; and, null (empty), assign a score that Amazon Macie calculates automatically after you submit the request. |

Response (`UpdateResourceProfileResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateResourceProfileDetections`

- Updates the sensitivity scoring settings for an S3 bucket.
- HTTP: `PATCH /resource-profiles/detections` (success 200)
- CLI: `aws macie2 update-resource-profile-detections`
- boto3: `update_resource_profile_detections` (client `macie2`)
- IAM actions: `macie2:UpdateResourceProfileDetections`

Request (`UpdateResourceProfileDetectionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | query `resourceArn` | yes |  | The Amazon Resource Name (ARN) of the S3 bucket that the request applies to. |
| `suppressDataIdentifiers` | list<[SuppressDataIdentifier](shapes-2.md#suppressdataidentifier)> | body | no |  | An array of objects, one for each custom data identifier or managed data identifier that detected a type of sensitive data to exclude from the bucket's score. To include all sensitive data types in the score, don't specify any values for this array. |

Response (`UpdateResourceProfileDetectionsResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateRevealConfiguration`

- Updates the status and configuration settings for retrieving occurrences of sensitive data reported by findings.
- HTTP: `PUT /reveal-configuration` (success 200)
- CLI: `aws macie2 update-reveal-configuration`
- boto3: `update_reveal_configuration` (client `macie2`)
- IAM actions: `macie2:UpdateRevealConfiguration`, `iam:PassRole`

Request (`UpdateRevealConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `configuration` | [RevealConfiguration](shapes-1.md#revealconfiguration) | body | yes |  | The KMS key to use to encrypt the sensitive data, and the status of the configuration for the Amazon Macie account. |
| `retrievalConfiguration` | [UpdateRetrievalConfiguration](shapes-2.md#updateretrievalconfiguration) | body | no |  | The access method and settings to use when retrieving the sensitive data. |

Response (`UpdateRevealConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `configuration` | [RevealConfiguration](shapes-1.md#revealconfiguration) | body |  | The KMS key to use to encrypt the sensitive data, and the status of the configuration for the Amazon Macie account. |
| `retrievalConfiguration` | [RetrievalConfiguration](shapes-1.md#retrievalconfiguration) | body |  | The access method and settings to use when retrieving the sensitive data. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateSensitivityInspectionTemplate`

- Updates the settings for the sensitivity inspection template for an account.
- HTTP: `PUT /templates/sensitivity-inspections/{id}` (success 200)
- CLI: `aws macie2 update-sensitivity-inspection-template`
- boto3: `update_sensitivity_inspection_template` (client `macie2`)
- IAM actions: `macie2:UpdateSensitivityInspectionTemplate`

Request (`UpdateSensitivityInspectionTemplateRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `description` | string | body | no |  | A custom description of the template. The description can contain as many as 200 characters. |
| `excludes` | [SensitivityInspectionTemplateExcludes](shapes-2.md#sensitivityinspectiontemplateexcludes) | body | no |  | The managed data identifiers to explicitly exclude (not use) when performing automated sensitive data discovery.<br>To exclude an allow list or custom data identifier that's currently included by the template, update the values for the SensitivityInspectionTemplateIncludes.allowListIds and SensitivityInspectionTemplateIncludes.customDataIdentifierIds properties, respectively. |
| `id` | string | uri | yes |  | The unique identifier for the Amazon Macie resource that the request applies to. |
| `includes` | [SensitivityInspectionTemplateIncludes](shapes-2.md#sensitivityinspectiontemplateincludes) | body | no |  | The allow lists, custom data identifiers, and managed data identifiers to explicitly include (use) when performing automated sensitive data discovery. |

Response (`UpdateSensitivityInspectionTemplateResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/macie2/service/2020-01-01/macie2-2020-01-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_macie2.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/macie2/2020-01-01/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/macie2/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
