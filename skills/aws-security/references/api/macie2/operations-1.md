---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/macie2/service/2020-01-01/macie2-2020-01-01.json
---

# Amazon Macie 2 operations (macie2) (part 1/2)

## Signature / Usage

Operations of `macie2` (sdkId `Macie2`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AcceptInvitation`, built from the `smithy.api#http` trait; no values or body.

```http
POST /invitations/accept HTTP/1.1
```

## Options / Props

### `AcceptInvitation`

- Accepts an Amazon Macie membership invitation that was received from a specific account.
- HTTP: `POST /invitations/accept` (success 200)
- CLI: `aws macie2 accept-invitation`
- boto3: `accept_invitation` (client `macie2`)
- IAM actions: `macie2:AcceptInvitation`

Request (`AcceptInvitationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `administratorAccountId` | string | body | no |  | The Amazon Web Services account ID for the account that sent the invitation. |
| `invitationId` | string | body | yes |  | The unique identifier for the invitation to accept. |
| `masterAccount` | string | body | no |  | (Deprecated) The Amazon Web Services account ID for the account that sent the invitation. This property has been replaced by the administratorAccountId property and is retained only for backward compatibility. |

Response (`AcceptInvitationResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `BatchGetCustomDataIdentifiers`

- Retrieves information about one or more custom data identifiers.
- HTTP: `POST /custom-data-identifiers/get` (success 200)
- CLI: `aws macie2 batch-get-custom-data-identifiers`
- boto3: `batch_get_custom_data_identifiers` (client `macie2`)
- IAM actions: `macie2:BatchGetCustomDataIdentifiers`

Request (`BatchGetCustomDataIdentifiersRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ids` | list<string> | body | no |  | An array of custom data identifier IDs, one for each custom data identifier to retrieve information about. |

Response (`BatchGetCustomDataIdentifiersResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `customDataIdentifiers` | list<[BatchGetCustomDataIdentifierSummary](shapes-1.md#batchgetcustomdataidentifiersummary)> | body |  | An array of objects, one for each custom data identifier that matches the criteria specified in the request. |
| `notFoundIdentifierIds` | list<string> | body |  | An array of custom data identifier IDs, one for each custom data identifier that was specified in the request but doesn't correlate to an existing custom data identifier. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `BatchUpdateAutomatedDiscoveryAccounts`

- Changes the status of automated sensitive data discovery for one or more accounts.
- HTTP: `PATCH /automated-discovery/accounts` (success 200)
- CLI: `aws macie2 batch-update-automated-discovery-accounts`
- boto3: `batch_update_automated_discovery_accounts` (client `macie2`)
- IAM actions: `macie2:BatchUpdateAutomatedDiscoveryAccounts`

Request (`BatchUpdateAutomatedDiscoveryAccountsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `accounts` | list<[AutomatedDiscoveryAccountUpdate](shapes-1.md#automateddiscoveryaccountupdate)> | body | no |  | An array of objects, one for each account to change the status of automated sensitive data discovery for. Each object specifies the Amazon Web Services account ID for an account and a new status for that account. |

Response (`BatchUpdateAutomatedDiscoveryAccountsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `errors` | list<[AutomatedDiscoveryAccountUpdateError](shapes-1.md#automateddiscoveryaccountupdateerror)> | body |  | An array of objects, one for each account whose status wasn't changed. Each object identifies the account and explains why the status of automated sensitive data discovery wasn't changed for the account. This value is null if the request succeeded for all specified accounts. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateAllowList`

- Creates and defines the settings for an allow list.
- HTTP: `POST /allow-lists` (success 200)
- CLI: `aws macie2 create-allow-list`
- boto3: `create_allow_list` (client `macie2`)
- IAM actions: `macie2:CreateAllowList`, `macie2:TagResource`

Request (`CreateAllowListRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clientToken` | string | body | yes |  | A unique, case-sensitive token that you provide to ensure the idempotency of the request. |
| `criteria` | [AllowListCriteria](shapes-1.md#allowlistcriteria) | body | yes |  | The criteria that specify the text or text pattern to ignore. The criteria can be the location and name of an S3 object that lists specific text to ignore (s3WordsList), or a regular expression (regex) that defines a text pattern to ignore. |
| `description` | string | body | no | length 1..512; pattern `^[\s\S]+$` | A custom description of the allow list. The description can contain as many as 512 characters. |
| `name` | string | body | yes | length 1..128; pattern `^.+$` | A custom name for the allow list. The name can contain as many as 128 characters. |
| `tags` | map<string, string> | body | no |  | A map of key-value pairs that specifies the tags to associate with the allow list.<br>An allow list can have a maximum of 50 tags. Each tag consists of a tag key and an associated tag value. The maximum length of a tag key is 128 characters. The maximum length of a tag value is 256 characters. |

Response (`CreateAllowListResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | body | length 71..89; pattern `^arn:(aws\|aws-cn\|aws-us-gov):macie2:[a-z1-9-]{9,20}:\d{12}:allow-list\/[a-z0-9]{22}$` | The Amazon Resource Name (ARN) of the allow list. |
| `id` | string | body | length 22..22; pattern `^[a-z0-9]{22}$` | The unique identifier for the allow list. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateClassificationJob`

- Creates and defines the settings for a classification job.
- HTTP: `POST /jobs` (success 200)
- CLI: `aws macie2 create-classification-job`
- boto3: `create_classification_job` (client `macie2`)
- IAM actions: `macie2:CreateClassificationJob`, `macie2:TagResource`

Request (`CreateClassificationJobRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `allowListIds` | list<string> | body | no |  | An array of unique identifiers, one for each allow list for the job to use when it analyzes data. |
| `clientToken` | string | body | yes |  | A unique, case-sensitive token that you provide to ensure the idempotency of the request. |
| `customDataIdentifierIds` | list<string> | body | no |  | An array of unique identifiers, one for each custom data identifier for the job to use when it analyzes data. To use only managed data identifiers, don't specify a value for this property and specify a value other than NONE for the managedDataIdentifierSelector property. |
| `description` | string | body | no |  | A custom description of the job. The description can contain as many as 200 characters. |
| `initialRun` | boolean | body | no |  | For a recurring job, specifies whether to analyze all existing, eligible objects immediately after the job is created (true). To analyze only those objects that are created or changed after you create the job and before the job's first scheduled run, set this value to false.<br>If you configure the job to run only once, don't specify a value for this property. |
| `jobType` | [JobType](shapes-1.md#jobtype) | body | yes |  | The schedule for running the job. Valid values are:<br>- ONE_TIME - Run the job only once. If you specify this value, don't specify a value for the scheduleFrequency property.<br>- SCHEDULED - Run the job on a daily, weekly, or monthly basis. If you specify this value, use the scheduleFrequency property to specify the recurrence pattern for the job. |
| `managedDataIdentifierIds` | list<string> | body | no |  | An array of unique identifiers, one for each managed data identifier for the job to include (use) or exclude (not use) when it analyzes data. Inclusion or exclusion depends on the managed data identifier selection type that you specify for the job (managedDataIdentifierSelector).<br>To retrieve a list of valid values for this property, use the ListManagedDataIdentifiers operation. |
| `managedDataIdentifierSelector` | [ManagedDataIdentifierSelector](shapes-1.md#manageddataidentifierselector) | body | no |  | The selection type to apply when determining which managed data identifiers the job uses to analyze data. Valid values are:<br>- ALL - Use all managed data identifiers. If you specify this value, don't specify any values for the managedDataIdentifierIds property.<br>- EXCLUDE - Use all managed data identifiers except the ones specified by the managedDataIdentifierIds property.<br>- INCLUDE - Use only the managed data identifiers specified by the managedDataIdentifierIds property.<br>- NONE - Don't use any managed data identifiers. If you specify this value, specify at least one value for the customDataIdentifierIds property and don't specify any values for the managedDataIdentifierIds property.<br>- RECOMMENDED (default) - Use the recommended set of managed data identifiers. If you specify this value, don't specify any values for the managedDataIdentifierIds property.<br>If you don't specify a value for this property, the job uses the recommended set of managed data identifiers.<br>If the job is a recurring job and you specify ALL or EXCLUDE, each job run automatically uses new managed data identifiers that are released. If you don't specify a value for this property or you specify RECOMMENDED for a recurring job, each job run automatically uses all the managed data identifiers that are in the recommended set when the run starts.<br>To learn about individual managed data identifiers or determine which ones are in the recommended set, see [Using managed data identifiers](https://docs.aws.amazon.com/macie/latest/user/managed-data-identifiers.html) or [Recommended managed data identifiers](https://docs.aws.amazon.com/macie/latest/user/discovery-jobs-mdis-recommended.html) in the Amazon Macie User Guide. |
| `name` | string | body | yes |  | A custom name for the job. The name can contain as many as 500 characters. |
| `s3JobDefinition` | [S3JobDefinition](shapes-2.md#s3jobdefinition) | body | yes |  | The S3 buckets that contain the objects to analyze, and the scope of that analysis. |
| `samplingPercentage` | integer | body | no |  | The sampling depth, as a percentage, for the job to apply when processing objects. This value determines the percentage of eligible objects that the job analyzes. If this value is less than 100, Amazon Macie selects the objects to analyze at random, up to the specified percentage, and analyzes all the data in those objects. |
| `scheduleFrequency` | [JobScheduleFrequency](shapes-2.md#jobschedulefrequency) | body | no |  | The recurrence pattern for running the job. To run the job only once, don't specify a value for this property and set the value for the jobType property to ONE_TIME. |
| `tags` | map<string, string> | body | no |  | A map of key-value pairs that specifies the tags to associate with the job.<br>A job can have a maximum of 50 tags. Each tag consists of a tag key and an associated tag value. The maximum length of a tag key is 128 characters. The maximum length of a tag value is 256 characters. |

Response (`CreateClassificationJobResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `jobArn` | string | body |  | The Amazon Resource Name (ARN) of the job. |
| `jobId` | string | body |  | The unique identifier for the job. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateCustomDataIdentifier`

- Creates and defines the criteria and other settings for a custom data identifier.
- HTTP: `POST /custom-data-identifiers` (success 200)
- CLI: `aws macie2 create-custom-data-identifier`
- boto3: `create_custom_data_identifier` (client `macie2`)
- IAM actions: `macie2:CreateCustomDataIdentifier`, `macie2:TagResource`

Request (`CreateCustomDataIdentifierRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clientToken` | string | body | no |  | A unique, case-sensitive token that you provide to ensure the idempotency of the request. |
| `description` | string | body | no |  | A custom description of the custom data identifier. The description can contain as many as 512 characters.<br>We strongly recommend that you avoid including any sensitive data in the description of a custom data identifier. Other users of your account might be able to see this description, depending on the actions that they're allowed to perform in Amazon Macie. |
| `ignoreWords` | list<string> | body | no |  | An array that lists specific character sequences (ignore words) to exclude from the results. If the text matched by the regular expression contains any string in this array, Amazon Macie ignores it. The array can contain as many as 10 ignore words. Each ignore word can contain 4-90 UTF-8 characters. Ignore words are case sensitive. |
| `keywords` | list<string> | body | no |  | An array that lists specific character sequences (keywords), one of which must precede and be within proximity (maximumMatchDistance) of the regular expression to match. The array can contain as many as 50 keywords. Each keyword can contain 3-90 UTF-8 characters. Keywords aren't case sensitive. |
| `maximumMatchDistance` | integer | body | no |  | The maximum number of characters that can exist between the end of at least one complete character sequence specified by the keywords array and the end of the text that matches the regex pattern. If a complete keyword precedes all the text that matches the pattern and the keyword is within the specified distance, Amazon Macie includes the result. The distance can be 1-300 characters. The default value is 50. |
| `name` | string | body | yes |  | A custom name for the custom data identifier. The name can contain as many as 128 characters.<br>We strongly recommend that you avoid including any sensitive data in the name of a custom data identifier. Other users of your account might be able to see this name, depending on the actions that they're allowed to perform in Amazon Macie. |
| `regex` | string | body | yes |  | The regular expression (regex) that defines the pattern to match. The expression can contain as many as 512 characters. |
| `severityLevels` | list<[SeverityLevel](shapes-2.md#severitylevel)> | body | no |  | The severity to assign to findings that the custom data identifier produces, based on the number of occurrences of text that match the custom data identifier's detection criteria. You can specify as many as three SeverityLevel objects in this array, one for each severity: LOW, MEDIUM, or HIGH. If you specify more than one, the occurrences thresholds must be in ascending order by severity, moving from LOW to HIGH. For example, 1 for LOW, 50 for MEDIUM, and 100 for HIGH. If an S3 object contains fewer occurrences than the lowest specified threshold, Amazon Macie doesn't create a finding.<br>If you don't specify any values for this array, Macie creates findings for S3 objects that contain at least one occurrence of text that matches the detection criteria, and Macie assigns the MEDIUM severity to those findings. |
| `tags` | map<string, string> | body | no |  | A map of key-value pairs that specifies the tags to associate with the custom data identifier.<br>A custom data identifier can have a maximum of 50 tags. Each tag consists of a tag key and an associated tag value. The maximum length of a tag key is 128 characters. The maximum length of a tag value is 256 characters. |

Response (`CreateCustomDataIdentifierResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `customDataIdentifierId` | string | body |  | The unique identifier for the custom data identifier that was created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateFindingsFilter`

- Creates and defines the criteria and other settings for a findings filter.
- HTTP: `POST /findingsfilters` (success 200)
- CLI: `aws macie2 create-findings-filter`
- boto3: `create_findings_filter` (client `macie2`)
- IAM actions: `macie2:CreateFindingsFilter`, `macie2:TagResource`

Request (`CreateFindingsFilterRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `action` | [FindingsFilterAction](shapes-1.md#findingsfilteraction) | body | yes |  | The action to perform on findings that match the filter criteria (findingCriteria). Valid values are: ARCHIVE, suppress (automatically archive) the findings; and, NOOP, don't perform any action on the findings. |
| `clientToken` | string | body | no |  | A unique, case-sensitive token that you provide to ensure the idempotency of the request. |
| `description` | string | body | no |  | A custom description of the filter. The description can contain as many as 512 characters.<br>We strongly recommend that you avoid including any sensitive data in the description of a filter. Other users of your account might be able to see this description, depending on the actions that they're allowed to perform in Amazon Macie. |
| `findingCriteria` | [FindingCriteria](shapes-1.md#findingcriteria) | body | yes |  | The criteria to use to filter findings. |
| `name` | string | body | yes |  | A custom name for the filter. The name must contain at least 3 characters and can contain as many as 64 characters.<br>We strongly recommend that you avoid including any sensitive data in the name of a filter. Other users of your account might be able to see this name, depending on the actions that they're allowed to perform in Amazon Macie. |
| `position` | integer | body | no |  | The position of the filter in the list of saved filters on the Amazon Macie console. This value also determines the order in which the filter is applied to findings, relative to other filters that are also applied to the findings. |
| `tags` | map<string, string> | body | no |  | A map of key-value pairs that specifies the tags to associate with the filter.<br>A findings filter can have a maximum of 50 tags. Each tag consists of a tag key and an associated tag value. The maximum length of a tag key is 128 characters. The maximum length of a tag value is 256 characters. |

Response (`CreateFindingsFilterResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | body |  | The Amazon Resource Name (ARN) of the filter that was created. |
| `id` | string | body |  | The unique identifier for the filter that was created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateInvitations`

- Sends an Amazon Macie membership invitation to one or more accounts.
- HTTP: `POST /invitations` (success 200)
- CLI: `aws macie2 create-invitations`
- boto3: `create_invitations` (client `macie2`)
- IAM actions: `macie2:CreateInvitations`

Request (`CreateInvitationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `accountIds` | list<string> | body | yes |  | An array that lists Amazon Web Services account IDs, one for each account to send the invitation to. |
| `disableEmailNotification` | boolean | body | no |  | Specifies whether to send the invitation as an email message. If this value is false, Amazon Macie sends the invitation (as an email message) to the email address that you specified for the recipient's account when you associated the account with your account. The default value is false. |
| `message` | string | body | no |  | Custom text to include in the email message that contains the invitation. The text can contain as many as 80 alphanumeric characters. |

Response (`CreateInvitationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `unprocessedAccounts` | list<[UnprocessedAccount](shapes-2.md#unprocessedaccount)> | body |  | An array of objects, one for each account whose invitation hasn't been processed. Each object identifies the account and explains why the invitation hasn't been processed for the account. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateMember`

- Associates an account with an Amazon Macie administrator account.
- HTTP: `POST /members` (success 200)
- CLI: `aws macie2 create-member`
- boto3: `create_member` (client `macie2`)
- IAM actions: `macie2:CreateMember`, `macie2:TagResource`

Request (`CreateMemberRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `account` | [AccountDetail](shapes-1.md#accountdetail) | body | yes |  | The details of the account to associate with the administrator account. |
| `tags` | map<string, string> | body | no |  | A map of key-value pairs that specifies the tags to associate with the account in Amazon Macie.<br>An account can have a maximum of 50 tags. Each tag consists of a tag key and an associated tag value. The maximum length of a tag key is 128 characters. The maximum length of a tag value is 256 characters. |

Response (`CreateMemberResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | body |  | The Amazon Resource Name (ARN) of the account that was associated with the administrator account. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateSampleFindings`

- Creates sample findings.
- HTTP: `POST /findings/sample` (success 200)
- CLI: `aws macie2 create-sample-findings`
- boto3: `create_sample_findings` (client `macie2`)
- IAM actions: `macie2:CreateSampleFindings`

Request (`CreateSampleFindingsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `findingTypes` | list<[FindingType](shapes-1.md#findingtype)> | body | no |  | An array of finding types, one for each type of sample finding to create. To create a sample of every type of finding that Amazon Macie supports, don't include this array in your request. |

Response (`CreateSampleFindingsResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeclineInvitations`

- Declines Amazon Macie membership invitations that were received from specific accounts.
- HTTP: `POST /invitations/decline` (success 200)
- CLI: `aws macie2 decline-invitations`
- boto3: `decline_invitations` (client `macie2`)
- IAM actions: `macie2:DeclineInvitations`

Request (`DeclineInvitationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `accountIds` | list<string> | body | yes |  | An array that lists Amazon Web Services account IDs, one for each account that sent an invitation to decline. |

Response (`DeclineInvitationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `unprocessedAccounts` | list<[UnprocessedAccount](shapes-2.md#unprocessedaccount)> | body |  | An array of objects, one for each account whose invitation hasn't been declined. Each object identifies the account and explains why the request hasn't been processed for that account. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteAllowList`

- Deletes an allow list.
- HTTP: `DELETE /allow-lists/{id}` (success 200)
- CLI: `aws macie2 delete-allow-list`
- boto3: `delete_allow_list` (client `macie2`)
- IAM actions: `macie2:DeleteAllowList`

Request (`DeleteAllowListRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `id` | string | uri | yes |  | The unique identifier for the Amazon Macie resource that the request applies to. |
| `ignoreJobChecks` | string | query `ignoreJobChecks` | no |  | Specifies whether to force deletion of the allow list, even if active classification jobs are configured to use the list.<br>When you try to delete an allow list, Amazon Macie checks for classification jobs that use the list and have a status other than COMPLETE or CANCELLED. By default, Macie rejects your request if any jobs meet these criteria. To skip these checks and delete the list, set this value to true. To delete the list only if no active jobs are configured to use it, set this value to false. |

Response (`DeleteAllowListResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteCustomDataIdentifier`

- Soft deletes a custom data identifier.
- HTTP: `DELETE /custom-data-identifiers/{id}` (success 200)
- CLI: `aws macie2 delete-custom-data-identifier`
- boto3: `delete_custom_data_identifier` (client `macie2`)
- IAM actions: `macie2:DeleteCustomDataIdentifier`

Request (`DeleteCustomDataIdentifierRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `id` | string | uri | yes |  | The unique identifier for the Amazon Macie resource that the request applies to. |

Response (`DeleteCustomDataIdentifierResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteFindingsFilter`

- Deletes a findings filter.
- HTTP: `DELETE /findingsfilters/{id}` (success 200)
- CLI: `aws macie2 delete-findings-filter`
- boto3: `delete_findings_filter` (client `macie2`)
- IAM actions: `macie2:DeleteFindingsFilter`

Request (`DeleteFindingsFilterRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `id` | string | uri | yes |  | The unique identifier for the Amazon Macie resource that the request applies to. |

Response (`DeleteFindingsFilterResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteInvitations`

- Deletes Amazon Macie membership invitations that were received from specific accounts.
- HTTP: `POST /invitations/delete` (success 200)
- CLI: `aws macie2 delete-invitations`
- boto3: `delete_invitations` (client `macie2`)
- IAM actions: `macie2:DeleteInvitations`

Request (`DeleteInvitationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `accountIds` | list<string> | body | yes |  | An array that lists Amazon Web Services account IDs, one for each account that sent an invitation to delete. |

Response (`DeleteInvitationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `unprocessedAccounts` | list<[UnprocessedAccount](shapes-2.md#unprocessedaccount)> | body |  | An array of objects, one for each account whose invitation hasn't been deleted. Each object identifies the account and explains why the request hasn't been processed for that account. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteMember`

- Deletes the association between an Amazon Macie administrator account and an account.
- HTTP: `DELETE /members/{id}` (success 200)
- CLI: `aws macie2 delete-member`
- boto3: `delete_member` (client `macie2`)
- IAM actions: `macie2:DeleteMember`

Request (`DeleteMemberRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `id` | string | uri | yes |  | The unique identifier for the Amazon Macie resource that the request applies to. |

Response (`DeleteMemberResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DescribeBuckets`

- Retrieves (queries) statistical data and other information about one or more S3 buckets that Amazon Macie monitors and analyzes for an account.
- HTTP: `POST /datasources/s3` (success 200)
- CLI: `aws macie2 describe-buckets`
- boto3: `describe_buckets` (client `macie2`)
- IAM actions: `macie2:DescribeBuckets`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `buckets`, pageSize `maxResults`

Request (`DescribeBucketsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `criteria` | map<string, [BucketCriteriaAdditionalProperties](shapes-1.md#bucketcriteriaadditionalproperties)> | body | no |  | The criteria to use to filter the query results. |
| `maxResults` | integer | body | no |  | The maximum number of items to include in each page of the response. The default value is 50. |
| `nextToken` | string | body | no |  | The nextToken string that specifies which page of results to return in a paginated response. |
| `sortCriteria` | [BucketSortCriteria](shapes-1.md#bucketsortcriteria) | body | no |  | The criteria to use to sort the query results. |

Response (`DescribeBucketsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `buckets` | list<[BucketMetadata](shapes-2.md#bucketmetadata)> | body |  | An array of objects, one for each bucket that matches the filter criteria specified in the request. |
| `nextToken` | string | body |  | The string to use in a subsequent request to get the next page of results in a paginated response. This value is null if there are no additional pages. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DescribeClassificationJob`

- Retrieves the status and settings for a classification job.
- HTTP: `GET /jobs/{jobId}` (success 200)
- CLI: `aws macie2 describe-classification-job`
- boto3: `describe_classification_job` (client `macie2`)
- IAM actions: `macie2:DescribeClassificationJob`

Request (`DescribeClassificationJobRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `jobId` | string | uri | yes |  | The unique identifier for the classification job. |

Response (`DescribeClassificationJobResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `allowListIds` | list<string> | body |  | An array of unique identifiers, one for each allow list that the job is configured to use when it analyzes data. |
| `clientToken` | string | body |  | The token that was provided to ensure the idempotency of the request to create the job. |
| `createdAt` | timestamp | body |  | The date and time, in UTC and extended ISO 8601 format, when the job was created. |
| `customDataIdentifierIds` | list<string> | body |  | An array of unique identifiers, one for each custom data identifier that the job is configured to use when it analyzes data. This value is null if the job is configured to use only managed data identifiers to analyze data. |
| `description` | string | body |  | The custom description of the job. |
| `initialRun` | boolean | body |  | For a recurring job, specifies whether you configured the job to analyze all existing, eligible objects immediately after the job was created (true). If you configured the job to analyze only those objects that were created or changed after the job was created and before the job's first scheduled run, this value is false. This value is also false for a one-time job. |
| `jobArn` | string | body |  | The Amazon Resource Name (ARN) of the job. |
| `jobId` | string | body |  | The unique identifier for the job. |
| `jobStatus` | [JobStatus](shapes-1.md#jobstatus) | body |  | The current status of the job. Possible values are:<br>- CANCELLED - You cancelled the job or, if it's a one-time job, you paused the job and didn't resume it within 30 days.<br>- COMPLETE - For a one-time job, Amazon Macie finished processing the data specified for the job. This value doesn't apply to recurring jobs.<br>- IDLE - For a recurring job, the previous scheduled run is complete and the next scheduled run is pending. This value doesn't apply to one-time jobs.<br>- PAUSED - Macie started running the job but additional processing would exceed the monthly sensitive data discovery quota for your account or one or more member accounts that the job analyzes data for.<br>- RUNNING - For a one-time job, the job is in progress. For a recurring job, a scheduled run is in progress.<br>- USER_PAUSED - You paused the job. If you paused the job while it had a status of RUNNING and you don't resume it within 30 days of pausing it, the job or job run will expire and be cancelled, depending on the job's type. To check the expiration date, refer to the UserPausedDetails.jobExpiresAt property. |
| `jobType` | [JobType](shapes-1.md#jobtype) | body |  | The schedule for running the job. Possible values are:<br>- ONE_TIME - The job runs only once.<br>- SCHEDULED - The job runs on a daily, weekly, or monthly basis. The scheduleFrequency property indicates the recurrence pattern for the job. |
| `lastRunErrorStatus` | [LastRunErrorStatus](shapes-1.md#lastrunerrorstatus) | body |  | Specifies whether any account- or bucket-level access errors occurred when the job ran. For a recurring job, this value indicates the error status of the job's most recent run. |
| `lastRunTime` | timestamp | body |  | The date and time, in UTC and extended ISO 8601 format, when the job started. If the job is a recurring job, this value indicates when the most recent run started or, if the job hasn't run yet, when the job was created. |
| `managedDataIdentifierIds` | list<string> | body |  | An array of unique identifiers, one for each managed data identifier that the job is explicitly configured to include (use) or exclude (not use) when it analyzes data. Inclusion or exclusion depends on the managed data identifier selection type specified for the job (managedDataIdentifierSelector).<br>This value is null if the job's managed data identifier selection type is ALL, NONE, or RECOMMENDED. |
| `managedDataIdentifierSelector` | [ManagedDataIdentifierSelector](shapes-1.md#manageddataidentifierselector) | body |  | The selection type that determines which managed data identifiers the job uses when it analyzes data. Possible values are:<br>- ALL - Use all managed data identifiers.<br>- EXCLUDE - Use all managed data identifiers except the ones specified by the managedDataIdentifierIds property.<br>- INCLUDE - Use only the managed data identifiers specified by the managedDataIdentifierIds property.<br>- NONE - Don't use any managed data identifiers. Use only custom data identifiers (customDataIdentifierIds).<br>- RECOMMENDED (default) - Use the recommended set of managed data identifiers.<br>If this value is null, the job uses the recommended set of managed data identifiers.<br>If the job is a recurring job and this value is ALL or EXCLUDE, each job run automatically uses new managed data identifiers that are released. If this value is null or RECOMMENDED for a recurring job, each job run uses all the managed data identifiers that are in the recommended set when the run starts.<br>To learn about individual managed data identifiers or determine which ones are in the recommended set, see [Using managed data identifiers](https://docs.aws.amazon.com/macie/latest/user/managed-data-identifiers.html) or [Recommended managed data identifiers](https://docs.aws.amazon.com/macie/latest/user/discovery-jobs-mdis-recommended.html) in the Amazon Macie User Guide. |
| `name` | string | body |  | The custom name of the job. |
| `s3JobDefinition` | [S3JobDefinition](shapes-2.md#s3jobdefinition) | body |  | The S3 buckets that contain the objects to analyze, and the scope of that analysis. |
| `samplingPercentage` | integer | body |  | The sampling depth, as a percentage, that determines the percentage of eligible objects that the job analyzes. |
| `scheduleFrequency` | [JobScheduleFrequency](shapes-2.md#jobschedulefrequency) | body |  | The recurrence pattern for running the job. This value is null if the job is configured to run only once. |
| `statistics` | [Statistics](shapes-2.md#statistics) | body |  | The number of times that the job has run and processing statistics for the job's current run. |
| `tags` | map<string, string> | body |  | A map of key-value pairs that specifies which tags (keys and values) are associated with the job. |
| `userPausedDetails` | [UserPausedDetails](shapes-2.md#userpauseddetails) | body |  | If the current status of the job is USER_PAUSED, specifies when the job was paused and when the job or job run will expire and be cancelled if it isn't resumed. This value is present only if the value for jobStatus is USER_PAUSED. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DescribeOrganizationConfiguration`

- Retrieves the Amazon Macie configuration settings for an organization in Organizations.
- HTTP: `GET /admin/configuration` (success 200)
- CLI: `aws macie2 describe-organization-configuration`
- boto3: `describe_organization_configuration` (client `macie2`)
- IAM actions: `macie2:DescribeOrganizationConfiguration`

Request (`DescribeOrganizationConfigurationRequest`):

(no members)

Response (`DescribeOrganizationConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `autoEnable` | boolean | body |  | Specifies whether Amazon Macie is enabled automatically for accounts that are added to the organization. |
| `maxAccountLimitReached` | boolean | body |  | Specifies whether the maximum number of Amazon Macie member accounts are part of the organization. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DisableMacie`

- Disables Amazon Macie and deletes all settings and resources for a Macie account.
- HTTP: `DELETE /macie` (success 200)
- CLI: `aws macie2 disable-macie`
- boto3: `disable_macie` (client `macie2`)
- IAM actions: `macie2:DisableMacie`

Request (`DisableMacieRequest`):

(no members)

Response (`DisableMacieResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DisableOrganizationAdminAccount`

- Disables an account as the delegated Amazon Macie administrator account for an organization in Organizations.
- HTTP: `DELETE /admin` (success 200)
- CLI: `aws macie2 disable-organization-admin-account`
- boto3: `disable_organization_admin_account` (client `macie2`)
- IAM actions: `macie2:DisableOrganizationAdminAccount`

Request (`DisableOrganizationAdminAccountRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `adminAccountId` | string | query `adminAccountId` | yes |  | The Amazon Web Services account ID of the delegated Amazon Macie administrator account. |

Response (`DisableOrganizationAdminAccountResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DisassociateFromAdministratorAccount`

- Disassociates a member account from its Amazon Macie administrator account.
- HTTP: `POST /administrator/disassociate` (success 200)
- CLI: `aws macie2 disassociate-from-administrator-account`
- boto3: `disassociate_from_administrator_account` (client `macie2`)
- IAM actions: `macie2:DisassociateFromAdministratorAccount`

Request (`DisassociateFromAdministratorAccountRequest`):

(no members)

Response (`DisassociateFromAdministratorAccountResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DisassociateFromMasterAccount`

- (Deprecated) Disassociates a member account from its Amazon Macie administrator account. This operation has been replaced by the \<link linkend="DisassociateFromAdministratorAccount">DisassociateFromAdministratorAccount\</link> operation.
- HTTP: `POST /master/disassociate` (success 200)
- CLI: `aws macie2 disassociate-from-master-account`
- boto3: `disassociate_from_master_account` (client `macie2`)
- IAM actions: `macie2:DisassociateFromMasterAccount`

Request (`DisassociateFromMasterAccountRequest`):

(no members)

Response (`DisassociateFromMasterAccountResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DisassociateMember`

- Disassociates an Amazon Macie administrator account from a member account.
- HTTP: `POST /members/disassociate/{id}` (success 200)
- CLI: `aws macie2 disassociate-member`
- boto3: `disassociate_member` (client `macie2`)
- IAM actions: `macie2:DisassociateMember`

Request (`DisassociateMemberRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `id` | string | uri | yes |  | The unique identifier for the Amazon Macie resource that the request applies to. |

Response (`DisassociateMemberResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `EnableMacie`

- Enables Amazon Macie and specifies the configuration settings for a Macie account.
- HTTP: `POST /macie` (success 200)
- CLI: `aws macie2 enable-macie`
- boto3: `enable_macie` (client `macie2`)
- IAM actions: `macie2:EnableMacie`

Request (`EnableMacieRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clientToken` | string | body | no |  | A unique, case-sensitive token that you provide to ensure the idempotency of the request. |
| `findingPublishingFrequency` | [FindingPublishingFrequency](shapes-1.md#findingpublishingfrequency) | body | no |  | Specifies how often to publish updates to policy findings for the account. This includes publishing updates to Security Hub and Amazon EventBridge (formerly Amazon CloudWatch Events). |
| `status` | [MacieStatus](shapes-1.md#maciestatus) | body | no |  | Specifies the new status for the account. To enable Amazon Macie and start all Macie activities for the account, set this value to ENABLED. |

Response (`EnableMacieResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `EnableOrganizationAdminAccount`

- Designates an account as the delegated Amazon Macie administrator account for an organization in Organizations.
- HTTP: `POST /admin` (success 200)
- CLI: `aws macie2 enable-organization-admin-account`
- boto3: `enable_organization_admin_account` (client `macie2`)
- IAM actions: `macie2:EnableOrganizationAdminAccount`

Request (`EnableOrganizationAdminAccountRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `adminAccountId` | string | body | yes |  | The Amazon Web Services account ID for the account to designate as the delegated Amazon Macie administrator account for the organization. |
| `clientToken` | string | body | no |  | A unique, case-sensitive token that you provide to ensure the idempotency of the request. |

Response (`EnableOrganizationAdminAccountResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetAdministratorAccount`

- Retrieves information about the Amazon Macie administrator account for an account.
- HTTP: `GET /administrator` (success 200)
- CLI: `aws macie2 get-administrator-account`
- boto3: `get_administrator_account` (client `macie2`)
- IAM actions: `macie2:GetAdministratorAccount`

Request (`GetAdministratorAccountRequest`):

(no members)

Response (`GetAdministratorAccountResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `administrator` | [Invitation](shapes-1.md#invitation) | body |  | The Amazon Web Services account ID for the administrator account. If the accounts are associated by an Amazon Macie membership invitation, this object also provides details about the invitation that was sent to establish the relationship between the accounts. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetAllowList`

- Retrieves the settings and status of an allow list.
- HTTP: `GET /allow-lists/{id}` (success 200)
- CLI: `aws macie2 get-allow-list`
- boto3: `get_allow_list` (client `macie2`)
- IAM actions: `macie2:GetAllowList`

Request (`GetAllowListRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `id` | string | uri | yes |  | The unique identifier for the Amazon Macie resource that the request applies to. |

Response (`GetAllowListResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | body | length 71..89; pattern `^arn:(aws\|aws-cn\|aws-us-gov):macie2:[a-z1-9-]{9,20}:\d{12}:allow-list\/[a-z0-9]{22}$` | The Amazon Resource Name (ARN) of the allow list. |
| `createdAt` | timestamp | body |  | The date and time, in UTC and extended ISO 8601 format, when the allow list was created in Amazon Macie. |
| `criteria` | [AllowListCriteria](shapes-1.md#allowlistcriteria) | body |  | The criteria that specify the text or text pattern to ignore. The criteria can be the location and name of an S3 object that lists specific text to ignore (s3WordsList), or a regular expression (regex) that defines a text pattern to ignore. |
| `description` | string | body | length 1..512; pattern `^[\s\S]+$` | The custom description of the allow list. |
| `id` | string | body | length 22..22; pattern `^[a-z0-9]{22}$` | The unique identifier for the allow list. |
| `name` | string | body | length 1..128; pattern `^.+$` | The custom name of the allow list. |
| `status` | [AllowListStatus](shapes-1.md#allowliststatus) | body |  | The current status of the allow list, which indicates whether Amazon Macie can access and use the list's criteria. |
| `tags` | map<string, string> | body |  | A map of key-value pairs that specifies which tags (keys and values) are associated with the allow list. |
| `updatedAt` | timestamp | body |  | The date and time, in UTC and extended ISO 8601 format, when the allow list's settings were most recently changed in Amazon Macie. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetAutomatedDiscoveryConfiguration`

- Retrieves the configuration settings and status of automated sensitive data discovery for an organization or standalone account.
- HTTP: `GET /automated-discovery/configuration` (success 200)
- CLI: `aws macie2 get-automated-discovery-configuration`
- boto3: `get_automated_discovery_configuration` (client `macie2`)
- IAM actions: `macie2:GetAutomatedDiscoveryConfiguration`

Request (`GetAutomatedDiscoveryConfigurationRequest`):

(no members)

Response (`GetAutomatedDiscoveryConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `autoEnableOrganizationMembers` | [AutoEnableMode](shapes-1.md#autoenablemode) | body |  | Specifies whether automated sensitive data discovery is enabled automatically for accounts in the organization. Possible values are: ALL, enable it for all existing accounts and new member accounts; NEW, enable it only for new member accounts; and, NONE, don't enable it for any accounts. |
| `classificationScopeId` | string | body | pattern `^[0-9a-z]*$` | The unique identifier for the classification scope that's used when performing automated sensitive data discovery. The classification scope specifies S3 buckets to exclude from analyses. |
| `disabledAt` | timestamp | body |  | The date and time, in UTC and extended ISO 8601 format, when automated sensitive data discovery was most recently disabled. This value is null if automated sensitive data discovery is currently enabled. |
| `firstEnabledAt` | timestamp | body |  | The date and time, in UTC and extended ISO 8601 format, when automated sensitive data discovery was initially enabled. This value is null if automated sensitive data discovery has never been enabled. |
| `lastUpdatedAt` | timestamp | body |  | The date and time, in UTC and extended ISO 8601 format, when the configuration settings or status of automated sensitive data discovery was most recently changed. |
| `sensitivityInspectionTemplateId` | string | body |  | The unique identifier for the sensitivity inspection template that's used when performing automated sensitive data discovery. The template specifies which allow lists, custom data identifiers, and managed data identifiers to use when analyzing data. |
| `status` | [AutomatedDiscoveryStatus](shapes-1.md#automateddiscoverystatus) | body |  | The current status of automated sensitive data discovery for the organization or account. Possible values are: ENABLED, use the specified settings to perform automated sensitive data discovery activities; and, DISABLED, don't perform automated sensitive data discovery activities. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetBucketStatistics`

- Retrieves (queries) aggregated statistical data about all the S3 buckets that Amazon Macie monitors and analyzes for an account.
- HTTP: `POST /datasources/s3/statistics` (success 200)
- CLI: `aws macie2 get-bucket-statistics`
- boto3: `get_bucket_statistics` (client `macie2`)
- IAM actions: `macie2:GetBucketStatistics`

Request (`GetBucketStatisticsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `accountId` | string | body | no |  | The unique identifier for the Amazon Web Services account. |

Response (`GetBucketStatisticsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `bucketCount` | long | body |  | The total number of buckets. |
| `bucketCountByEffectivePermission` | [BucketCountByEffectivePermission](shapes-1.md#bucketcountbyeffectivepermission) | body |  | The total number of buckets that are publicly accessible due to a combination of permissions settings for each bucket. |
| `bucketCountByEncryptionType` | [BucketCountByEncryptionType](shapes-1.md#bucketcountbyencryptiontype) | body |  | The total number of buckets whose settings do or don't specify default server-side encryption behavior for objects that are added to the buckets. |
| `bucketCountByObjectEncryptionRequirement` | [BucketCountPolicyAllowsUnencryptedObjectUploads](shapes-1.md#bucketcountpolicyallowsunencryptedobjectuploads) | body |  | The total number of buckets whose bucket policies do or don't require server-side encryption of objects when objects are added to the buckets. |
| `bucketCountBySharedAccessType` | [BucketCountBySharedAccessType](shapes-1.md#bucketcountbysharedaccesstype) | body |  | The total number of buckets that are or aren't shared with other Amazon Web Services accounts, Amazon CloudFront origin access identities (OAIs), or CloudFront origin access controls (OACs). |
| `bucketStatisticsBySensitivity` | [BucketStatisticsBySensitivity](shapes-2.md#bucketstatisticsbysensitivity) | body |  | The aggregated sensitive data discovery statistics for the buckets. If automated sensitive data discovery is currently disabled for your account, the value for most statistics is 0. |
| `classifiableObjectCount` | long | body |  | The total number of objects that Amazon Macie can analyze in the buckets. These objects use a supported storage class and have a file name extension for a supported file or storage format. |
| `classifiableSizeInBytes` | long | body |  | The total storage size, in bytes, of all the objects that Amazon Macie can analyze in the buckets. These objects use a supported storage class and have a file name extension for a supported file or storage format.<br>If versioning is enabled for any of the buckets, this value is based on the size of the latest version of each applicable object in the buckets. This value doesn't reflect the storage size of all versions of all applicable objects in the buckets. |
| `lastUpdated` | timestamp | body |  | The date and time, in UTC and extended ISO 8601 format, when Amazon Macie most recently retrieved bucket or object metadata from Amazon S3 for the buckets. |
| `objectCount` | long | body |  | The total number of objects in the buckets. |
| `sizeInBytes` | long | body |  | The total storage size, in bytes, of the buckets.<br>If versioning is enabled for any of the buckets, this value is based on the size of the latest version of each object in the buckets. This value doesn't reflect the storage size of all versions of the objects in the buckets. |
| `sizeInBytesCompressed` | long | body |  | The total storage size, in bytes, of the objects that are compressed (.gz, .gzip, .zip) files in the buckets.<br>If versioning is enabled for any of the buckets, this value is based on the size of the latest version of each applicable object in the buckets. This value doesn't reflect the storage size of all versions of the applicable objects in the buckets. |
| `unclassifiableObjectCount` | [ObjectLevelStatistics](shapes-1.md#objectlevelstatistics) | body |  | The total number of objects that Amazon Macie can't analyze in the buckets. These objects don't use a supported storage class or don't have a file name extension for a supported file or storage format. |
| `unclassifiableObjectSizeInBytes` | [ObjectLevelStatistics](shapes-1.md#objectlevelstatistics) | body |  | The total storage size, in bytes, of the objects that Amazon Macie can't analyze in the buckets. These objects don't use a supported storage class or don't have a file name extension for a supported file or storage format. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetClassificationExportConfiguration`

- Retrieves the configuration settings for storing data classification results.
- HTTP: `GET /classification-export-configuration` (success 200)
- CLI: `aws macie2 get-classification-export-configuration`
- boto3: `get_classification_export_configuration` (client `macie2`)
- IAM actions: `macie2:GetClassificationExportConfiguration`

Request (`GetClassificationExportConfigurationRequest`):

(no members)

Response (`GetClassificationExportConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `configuration` | [ClassificationExportConfiguration](shapes-1.md#classificationexportconfiguration) | body |  | The location where data classification results are stored, and the encryption settings that are used when storing results in that location. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetClassificationScope`

- Retrieves the classification scope settings for an account.
- HTTP: `GET /classification-scopes/{id}` (success 200)
- CLI: `aws macie2 get-classification-scope`
- boto3: `get_classification_scope` (client `macie2`)
- IAM actions: `macie2:GetClassificationScope`

Request (`GetClassificationScopeRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `id` | string | uri | yes |  | The unique identifier for the Amazon Macie resource that the request applies to. |

Response (`GetClassificationScopeResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | pattern `^[0-9a-z]*$` | The unique identifier for the classification scope. |
| `name` | string | body | pattern `^[0-9a-zA-Z_\\-]*$` | The name of the classification scope: automated-sensitive-data-discovery. |
| `s3` | [S3ClassificationScope](shapes-1.md#s3classificationscope) | body |  | The S3 buckets that are excluded from automated sensitive data discovery. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetCustomDataIdentifier`

- Retrieves the criteria and other settings for a custom data identifier.
- HTTP: `GET /custom-data-identifiers/{id}` (success 200)
- CLI: `aws macie2 get-custom-data-identifier`
- boto3: `get_custom_data_identifier` (client `macie2`)
- IAM actions: `macie2:GetCustomDataIdentifier`

Request (`GetCustomDataIdentifierRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `id` | string | uri | yes |  | The unique identifier for the Amazon Macie resource that the request applies to. |

Response (`GetCustomDataIdentifierResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | body |  | The Amazon Resource Name (ARN) of the custom data identifier. |
| `createdAt` | timestamp | body |  | The date and time, in UTC and extended ISO 8601 format, when the custom data identifier was created. |
| `deleted` | boolean | body |  | Specifies whether the custom data identifier was deleted. If you delete a custom data identifier, Amazon Macie doesn't delete it permanently. Instead, it soft deletes the identifier. |
| `description` | string | body |  | The custom description of the custom data identifier. |
| `id` | string | body |  | The unique identifier for the custom data identifier. |
| `ignoreWords` | list<string> | body |  | An array that lists specific character sequences (ignore words) to exclude from the results. If the text matched by the regular expression contains any string in this array, Amazon Macie ignores it. Ignore words are case sensitive. |
| `keywords` | list<string> | body |  | An array that lists specific character sequences (keywords), one of which must precede and be within proximity (maximumMatchDistance) of the regular expression to match. Keywords aren't case sensitive. |
| `maximumMatchDistance` | integer | body |  | The maximum number of characters that can exist between the end of at least one complete character sequence specified by the keywords array and the end of the text that matches the regex pattern. If a complete keyword precedes all the text that matches the pattern and the keyword is within the specified distance, Amazon Macie includes the result. Otherwise, Macie excludes the result. |
| `name` | string | body |  | The custom name of the custom data identifier. |
| `regex` | string | body |  | The regular expression (regex) that defines the pattern to match. |
| `severityLevels` | list<[SeverityLevel](shapes-2.md#severitylevel)> | body |  | Specifies the severity that's assigned to findings that the custom data identifier produces, based on the number of occurrences of text that match the custom data identifier's detection criteria. By default, Amazon Macie creates findings for S3 objects that contain at least one occurrence of text that matches the detection criteria, and Macie assigns the MEDIUM severity to those findings. |
| `tags` | map<string, string> | body |  | A map of key-value pairs that identifies the tags (keys and values) that are associated with the custom data identifier. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetFindingStatistics`

- Retrieves (queries) aggregated statistical data about findings.
- HTTP: `POST /findings/statistics` (success 200)
- CLI: `aws macie2 get-finding-statistics`
- boto3: `get_finding_statistics` (client `macie2`)
- IAM actions: `macie2:GetFindingStatistics`

Request (`GetFindingStatisticsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `findingCriteria` | [FindingCriteria](shapes-1.md#findingcriteria) | body | no |  | The criteria to use to filter the query results. |
| `groupBy` | [GroupBy](shapes-1.md#groupby) | body | yes |  | The finding property to use to group the query results. Valid values are:<br>- classificationDetails.jobId - The unique identifier for the classification job that produced the finding.<br>- resourcesAffected.s3Bucket.name - The name of the S3 bucket that the finding applies to.<br>- severity.description - The severity level of the finding, such as High or Medium.<br>- type - The type of finding, such as Policy:IAMUser/S3BucketPublic and SensitiveData:S3Object/Personal. |
| `size` | integer | body | no |  | The maximum number of items to include in each page of the response. |
| `sortCriteria` | [FindingStatisticsSortCriteria](shapes-1.md#findingstatisticssortcriteria) | body | no |  | The criteria to use to sort the query results. |

Response (`GetFindingStatisticsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `countsByGroup` | list<[GroupCount](shapes-1.md#groupcount)> | body |  | An array of objects, one for each group of findings that matches the filter criteria specified in the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetFindings`

- Retrieves the details of one or more findings.
- HTTP: `POST /findings/describe` (success 200)
- CLI: `aws macie2 get-findings`
- boto3: `get_findings` (client `macie2`)
- IAM actions: `macie2:GetFindings`

Request (`GetFindingsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `findingIds` | list<string> | body | yes |  | An array of strings that lists the unique identifiers for the findings to retrieve. You can specify as many as 50 unique identifiers in this array. |
| `sortCriteria` | [SortCriteria](shapes-2.md#sortcriteria) | body | no |  | The criteria for sorting the results of the request. |

Response (`GetFindingsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `findings` | list<[Finding](shapes-2.md#finding)> | body |  | An array of objects, one for each finding that matches the criteria specified in the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetFindingsFilter`

- Retrieves the criteria and other settings for a findings filter.
- HTTP: `GET /findingsfilters/{id}` (success 200)
- CLI: `aws macie2 get-findings-filter`
- boto3: `get_findings_filter` (client `macie2`)
- IAM actions: `macie2:GetFindingsFilter`

Request (`GetFindingsFilterRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `id` | string | uri | yes |  | The unique identifier for the Amazon Macie resource that the request applies to. |

Response (`GetFindingsFilterResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `action` | [FindingsFilterAction](shapes-1.md#findingsfilteraction) | body |  | The action that's performed on findings that match the filter criteria (findingCriteria). Possible values are: ARCHIVE, suppress (automatically archive) the findings; and, NOOP, don't perform any action on the findings. |
| `arn` | string | body |  | The Amazon Resource Name (ARN) of the filter. |
| `description` | string | body |  | The custom description of the filter. |
| `findingCriteria` | [FindingCriteria](shapes-1.md#findingcriteria) | body |  | The criteria that's used to filter findings. |
| `id` | string | body |  | The unique identifier for the filter. |
| `name` | string | body |  | The custom name of the filter. |
| `position` | integer | body |  | The position of the filter in the list of saved filters on the Amazon Macie console. This value also determines the order in which the filter is applied to findings, relative to other filters that are also applied to the findings. |
| `tags` | map<string, string> | body |  | A map of key-value pairs that specifies which tags (keys and values) are associated with the filter. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetFindingsPublicationConfiguration`

- Retrieves the configuration settings for publishing findings to Security Hub.
- HTTP: `GET /findings-publication-configuration` (success 200)
- CLI: `aws macie2 get-findings-publication-configuration`
- boto3: `get_findings_publication_configuration` (client `macie2`)
- IAM actions: `macie2:GetFindingsPublicationConfiguration`

Request (`GetFindingsPublicationConfigurationRequest`):

(no members)

Response (`GetFindingsPublicationConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `securityHubConfiguration` | [SecurityHubConfiguration](shapes-2.md#securityhubconfiguration) | body |  | The configuration settings that determine which findings are published to Security Hub. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetInvitationsCount`

- Retrieves the count of Amazon Macie membership invitations that were received by an account.
- HTTP: `GET /invitations/count` (success 200)
- CLI: `aws macie2 get-invitations-count`
- boto3: `get_invitations_count` (client `macie2`)
- IAM actions: `macie2:GetInvitationsCount`

Request (`GetInvitationsCountRequest`):

(no members)

Response (`GetInvitationsCountResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `invitationsCount` | long | body |  | The total number of invitations that were received by the account, not including the currently accepted invitation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetMacieSession`

- Retrieves the status and configuration settings for an Amazon Macie account.
- HTTP: `GET /macie` (success 200)
- CLI: `aws macie2 get-macie-session`
- boto3: `get_macie_session` (client `macie2`)
- IAM actions: `macie2:GetMacieSession`

Request (`GetMacieSessionRequest`):

(no members)

Response (`GetMacieSessionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `createdAt` | timestamp | body |  | The date and time, in UTC and extended ISO 8601 format, when the Amazon Macie account was created. |
| `findingPublishingFrequency` | [FindingPublishingFrequency](shapes-1.md#findingpublishingfrequency) | body |  | The frequency with which Amazon Macie publishes updates to policy findings for the account. This includes publishing updates to Security Hub and Amazon EventBridge (formerly Amazon CloudWatch Events). |
| `serviceRole` | string | body |  | The Amazon Resource Name (ARN) of the service-linked role that allows Amazon Macie to monitor and analyze data in Amazon Web Services resources for the account. |
| `status` | [MacieStatus](shapes-1.md#maciestatus) | body |  | The current status of the Amazon Macie account. Possible values are: PAUSED, the account is enabled but all Macie activities are suspended (paused) for the account; and, ENABLED, the account is enabled and all Macie activities are enabled for the account. |
| `updatedAt` | timestamp | body |  | The date and time, in UTC and extended ISO 8601 format, of the most recent change to the status or configuration settings for the Amazon Macie account. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetMasterAccount`

- (Deprecated) Retrieves information about the Amazon Macie administrator account for an account. This operation has been replaced by the \<link linkend="GetAdministratorAccount">GetAdministratorAccount\</link> operation.
- HTTP: `GET /master` (success 200)
- CLI: `aws macie2 get-master-account`
- boto3: `get_master_account` (client `macie2`)
- IAM actions: `macie2:GetMasterAccount`

Request (`GetMasterAccountRequest`):

(no members)

Response (`GetMasterAccountResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `master` | [Invitation](shapes-1.md#invitation) | body |  | (Deprecated) The Amazon Web Services account ID for the administrator account. If the accounts are associated by a Macie membership invitation, this object also provides details about the invitation that was sent to establish the relationship between the accounts. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetMember`

- Retrieves information about an account that's associated with an Amazon Macie administrator account.
- HTTP: `GET /members/{id}` (success 200)
- CLI: `aws macie2 get-member`
- boto3: `get_member` (client `macie2`)
- IAM actions: `macie2:GetMember`

Request (`GetMemberRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `id` | string | uri | yes |  | The unique identifier for the Amazon Macie resource that the request applies to. |

Response (`GetMemberResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | body |  | The Amazon Web Services account ID for the account. |
| `administratorAccountId` | string | body |  | The Amazon Web Services account ID for the administrator account. |
| `arn` | string | body |  | The Amazon Resource Name (ARN) of the account. |
| `email` | string | body |  | The email address for the account. This value is null if the account is associated with the administrator account through Organizations. |
| `invitedAt` | timestamp | body |  | The date and time, in UTC and extended ISO 8601 format, when an Amazon Macie membership invitation was last sent to the account. This value is null if a Macie membership invitation hasn't been sent to the account. |
| `masterAccountId` | string | body |  | (Deprecated) The Amazon Web Services account ID for the administrator account. This property has been replaced by the administratorAccountId property and is retained only for backward compatibility. |
| `relationshipStatus` | [RelationshipStatus](shapes-1.md#relationshipstatus) | body |  | The current status of the relationship between the account and the administrator account. |
| `tags` | map<string, string> | body |  | A map of key-value pairs that specifies which tags (keys and values) are associated with the account in Amazon Macie. |
| `updatedAt` | timestamp | body |  | The date and time, in UTC and extended ISO 8601 format, of the most recent change to the status of the relationship between the account and the administrator account. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetResourceProfile`

- Retrieves (queries) sensitive data discovery statistics and the sensitivity score for an S3 bucket.
- HTTP: `GET /resource-profiles` (success 200)
- CLI: `aws macie2 get-resource-profile`
- boto3: `get_resource_profile` (client `macie2`)
- IAM actions: `macie2:GetResourceProfile`

Request (`GetResourceProfileRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | query `resourceArn` | yes |  | The Amazon Resource Name (ARN) of the S3 bucket that the request applies to. |

Response (`GetResourceProfileResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `profileUpdatedAt` | timestamp | body |  | The date and time, in UTC and extended ISO 8601 format, when Amazon Macie most recently recalculated sensitive data discovery statistics and details for the bucket. If the bucket's sensitivity score is calculated automatically, this includes the score. |
| `sensitivityScore` | integer | body |  | The current sensitivity score for the bucket, ranging from -1 (classification error) to 100 (sensitive). By default, this score is calculated automatically based on the amount of data that Amazon Macie has analyzed in the bucket and the amount of sensitive data that Macie has found in the bucket. |
| `sensitivityScoreOverridden` | boolean | body |  | Specifies whether the bucket's current sensitivity score was set manually. If this value is true, the score was manually changed to 100. If this value is false, the score was calculated automatically by Amazon Macie. |
| `statistics` | [ResourceStatistics](shapes-1.md#resourcestatistics) | body |  | The sensitive data discovery statistics for the bucket. The statistics capture the results of automated sensitive data discovery activities that Amazon Macie has performed for the bucket. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetRevealConfiguration`

- Retrieves the status and configuration settings for retrieving occurrences of sensitive data reported by findings.
- HTTP: `GET /reveal-configuration` (success 200)
- CLI: `aws macie2 get-reveal-configuration`
- boto3: `get_reveal_configuration` (client `macie2`)
- IAM actions: `macie2:GetRevealConfiguration`

Request (`GetRevealConfigurationRequest`):

(no members)

Response (`GetRevealConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `configuration` | [RevealConfiguration](shapes-1.md#revealconfiguration) | body |  | The KMS key that's used to encrypt the sensitive data, and the status of the configuration for the Amazon Macie account. |
| `retrievalConfiguration` | [RetrievalConfiguration](shapes-1.md#retrievalconfiguration) | body |  | The access method and settings that are used to retrieve the sensitive data. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetSensitiveDataOccurrences`

- Retrieves occurrences of sensitive data reported by a finding.
- HTTP: `GET /findings/{findingId}/reveal` (success 200)
- CLI: `aws macie2 get-sensitive-data-occurrences`
- boto3: `get_sensitive_data_occurrences` (client `macie2`)
- IAM actions: `macie2:GetSensitiveDataOccurrences`

Request (`GetSensitiveDataOccurrencesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `findingId` | string | uri | yes |  | The unique identifier for the finding. |

Response (`GetSensitiveDataOccurrencesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `error` | string | body |  | If an error occurred when Amazon Macie attempted to retrieve occurrences of sensitive data reported by the finding, a description of the error that occurred. This value is null if the status (status) of the request is PROCESSING or SUCCESS. |
| `sensitiveDataOccurrences` | map<string, list<[DetectedDataDetails](shapes-1.md#detecteddatadetails)>> | body |  | A map that specifies 1-100 types of sensitive data reported by the finding and, for each type, 1-10 occurrences of sensitive data. |
| `status` | [RevealRequestStatus](shapes-1.md#revealrequeststatus) | body |  | The status of the request to retrieve occurrences of sensitive data reported by the finding. Possible values are:<br>- ERROR - An error occurred when Amazon Macie attempted to locate, retrieve, or encrypt the sensitive data. The error value indicates the nature of the error that occurred.<br>- PROCESSING - Macie is processing the request.<br>- SUCCESS - Macie successfully located, retrieved, and encrypted the sensitive data. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`UnprocessableEntityException`](shapes-2.md#unprocessableentityexception)

### `GetSensitiveDataOccurrencesAvailability`

- Checks whether occurrences of sensitive data can be retrieved for a finding.
- HTTP: `GET /findings/{findingId}/reveal/availability` (success 200)
- CLI: `aws macie2 get-sensitive-data-occurrences-availability`
- boto3: `get_sensitive_data_occurrences_availability` (client `macie2`)
- IAM actions: `macie2:GetSensitiveDataOccurrencesAvailability`

Request (`GetSensitiveDataOccurrencesAvailabilityRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `findingId` | string | uri | yes |  | The unique identifier for the finding. |

Response (`GetSensitiveDataOccurrencesAvailabilityResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `code` | [AvailabilityCode](shapes-1.md#availabilitycode) | body |  | Specifies whether occurrences of sensitive data can be retrieved for the finding. Possible values are: AVAILABLE, the sensitive data can be retrieved; and, UNAVAILABLE, the sensitive data can't be retrieved. If this value is UNAVAILABLE, the reasons array indicates why the data can't be retrieved. |
| `reasons` | list<[UnavailabilityReasonCode](shapes-2.md#unavailabilityreasoncode)> | body | length 0.. | Specifies why occurrences of sensitive data can't be retrieved for the finding. Possible values are:<br>- ACCOUNT_NOT_IN_ORGANIZATION - The affected account isn't currently part of your organization. Or the account is part of your organization but Macie isn't currently enabled for the account. You're not allowed to access the affected S3 object by using Macie.<br>- INVALID_CLASSIFICATION_RESULT - There isn't a corresponding sensitive data discovery result for the finding. Or the corresponding sensitive data discovery result isn't available in the current Amazon Web Services Region, is malformed or corrupted, or uses an unsupported storage format. Macie can't verify the location of the sensitive data to retrieve.<br>- INVALID_RESULT_SIGNATURE - The corresponding sensitive data discovery result is stored in an S3 object that wasn't signed by Macie. Macie can't verify the integrity and authenticity of the sensitive data discovery result. Therefore, Macie can't verify the location of the sensitive data to retrieve.<br>- MEMBER_ROLE_TOO_PERMISSIVE - The trust or permissions policy for the IAM role in the affected member account doesn't meet Macie requirements for restricting access to the role. Or the role's trust policy doesn't specify the correct external ID for your organization. Macie can't assume the role to retrieve the sensitive data.<br>- MISSING_GET_MEMBER_PERMISSION - You're not allowed to retrieve information about the association between your account and the affected account. Macie can't determine whether you’re allowed to access the affected S3 object as the delegated Macie administrator for the affected account.<br>- OBJECT_EXCEEDS_SIZE_QUOTA - The storage size of the affected S3 object exceeds the size quota for retrieving occurrences of sensitive data from this type of file.<br>- OBJECT_UNAVAILABLE - The affected S3 object isn't available. The object was renamed, moved, deleted, or changed after Macie created the finding. Or the object is encrypted with an KMS key that isn’t available. For example, the key is disabled, is scheduled for deletion, or was deleted.<br>- RESULT_NOT_SIGNED - The corresponding sensitive data discovery result is stored in an S3 object that hasn't been signed. Macie can't verify the integrity and authenticity of the sensitive data discovery result. Therefore, Macie can't verify the location of the sensitive data to retrieve.<br>- ROLE_TOO_PERMISSIVE - Your account is configured to retrieve occurrences of sensitive data by using an IAM role whose trust or permissions policy doesn't meet Macie requirements for restricting access to the role. Macie can’t assume the role to retrieve the sensitive data.<br>- UNSUPPORTED_FINDING_TYPE - The specified finding isn't a sensitive data finding.<br>- UNSUPPORTED_OBJECT_TYPE - The affected S3 object uses a file or storage format that Macie doesn't support for retrieving occurrences of sensitive data.<br>This value is null if sensitive data can be retrieved for the finding. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `GetSensitivityInspectionTemplate`

- Retrieves the settings for the sensitivity inspection template for an account.
- HTTP: `GET /templates/sensitivity-inspections/{id}` (success 200)
- CLI: `aws macie2 get-sensitivity-inspection-template`
- boto3: `get_sensitivity_inspection_template` (client `macie2`)
- IAM actions: `macie2:GetSensitivityInspectionTemplate`

Request (`GetSensitivityInspectionTemplateRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `id` | string | uri | yes |  | The unique identifier for the Amazon Macie resource that the request applies to. |

Response (`GetSensitivityInspectionTemplateResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `description` | string | body |  | The custom description of the template. |
| `excludes` | [SensitivityInspectionTemplateExcludes](shapes-2.md#sensitivityinspectiontemplateexcludes) | body |  | The managed data identifiers that are explicitly excluded (not used) when performing automated sensitive data discovery. |
| `includes` | [SensitivityInspectionTemplateIncludes](shapes-2.md#sensitivityinspectiontemplateincludes) | body |  | The allow lists, custom data identifiers, and managed data identifiers that are explicitly included (used) when performing automated sensitive data discovery. |
| `name` | string | body |  | The name of the template: automated-sensitive-data-discovery. |
| `sensitivityInspectionTemplateId` | string | body |  | The unique identifier for the template. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetUsageStatistics`

- Retrieves (queries) quotas and aggregated usage data for one or more accounts.
- HTTP: `POST /usage/statistics` (success 200)
- CLI: `aws macie2 get-usage-statistics`
- boto3: `get_usage_statistics` (client `macie2`)
- IAM actions: `macie2:GetUsageStatistics`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `records`, pageSize `maxResults`

Request (`GetUsageStatisticsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `filterBy` | list<[UsageStatisticsFilter](shapes-2.md#usagestatisticsfilter)> | body | no |  | An array of objects, one for each condition to use to filter the query results. If you specify more than one condition, Amazon Macie uses an AND operator to join the conditions. |
| `maxResults` | integer | body | no |  | The maximum number of items to include in each page of the response. |
| `nextToken` | string | body | no |  | The nextToken string that specifies which page of results to return in a paginated response. |
| `sortBy` | [UsageStatisticsSortBy](shapes-2.md#usagestatisticssortby) | body | no |  | The criteria to use to sort the query results. |
| `timeRange` | [TimeRange](shapes-2.md#timerange) | body | no |  | The inclusive time period to query usage data for. Valid values are: MONTH_TO_DATE, for the current calendar month to date; and, PAST_30_DAYS, for the preceding 30 days. If you don't specify a value, Amazon Macie provides usage data for the preceding 30 days. |

Response (`GetUsageStatisticsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body |  | The string to use in a subsequent request to get the next page of results in a paginated response. This value is null if there are no additional pages. |
| `records` | list<[UsageRecord](shapes-2.md#usagerecord)> | body |  | An array of objects that contains the results of the query. Each object contains the data for an account that matches the filter criteria specified in the request. |
| `timeRange` | [TimeRange](shapes-2.md#timerange) | body |  | The inclusive time period that the usage data applies to. Possible values are: MONTH_TO_DATE, for the current calendar month to date; and, PAST_30_DAYS, for the preceding 30 days. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetUsageTotals`

- Retrieves (queries) aggregated usage data for an account.
- HTTP: `GET /usage` (success 200)
- CLI: `aws macie2 get-usage-totals`
- boto3: `get_usage_totals` (client `macie2`)
- IAM actions: `macie2:GetUsageTotals`

Request (`GetUsageTotalsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `timeRange` | string | query `timeRange` | no |  | The inclusive time period to retrieve the data for. Valid values are: MONTH_TO_DATE, for the current calendar month to date; and, PAST_30_DAYS, for the preceding 30 days. If you don't specify a value for this parameter, Amazon Macie provides aggregated usage data for the preceding 30 days. |

Response (`GetUsageTotalsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `timeRange` | [TimeRange](shapes-2.md#timerange) | body |  | The inclusive time period that the usage data applies to. Possible values are: MONTH_TO_DATE, for the current calendar month to date; and, PAST_30_DAYS, for the preceding 30 days. |
| `usageTotals` | list<[UsageTotal](shapes-2.md#usagetotal)> | body |  | An array of objects that contains the results of the query. Each object contains the data for a specific usage metric. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListAllowLists`

- Retrieves a subset of information about all the allow lists for an account.
- HTTP: `GET /allow-lists` (success 200)
- CLI: `aws macie2 list-allow-lists`
- boto3: `list_allow_lists` (client `macie2`)
- IAM actions: `macie2:ListAllowLists`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `allowLists`, pageSize `maxResults`

Request (`ListAllowListsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `maxResults` | no | range 1..25 | The maximum number of items to include in each page of a paginated response. |
| `nextToken` | string | query `nextToken` | no |  | The nextToken string that specifies which page of results to return in a paginated response. |

Response (`ListAllowListsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `allowLists` | list<[AllowListSummary](shapes-1.md#allowlistsummary)> | body |  | An array of objects, one for each allow list. |
| `nextToken` | string | body |  | The string to use in a subsequent request to get the next page of results in a paginated response. This value is null if there are no additional pages. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListAutomatedDiscoveryAccounts`

- Retrieves the status of automated sensitive data discovery for one or more accounts.
- HTTP: `GET /automated-discovery/accounts` (success 200)
- CLI: `aws macie2 list-automated-discovery-accounts`
- boto3: `list_automated_discovery_accounts` (client `macie2`)
- IAM actions: `macie2:ListAutomatedDiscoveryAccounts`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `items`, pageSize `maxResults`

Request (`ListAutomatedDiscoveryAccountsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `accountIds` | list<string> | query `accountIds` | no |  | The Amazon Web Services account ID for each account, for as many as 50 accounts. To retrieve the status for multiple accounts, append the accountIds parameter and argument for each account, separated by an ampersand (&). To retrieve the status for all the accounts in an organization, omit this parameter. |
| `maxResults` | integer | query `maxResults` | no | range 1..25 | The maximum number of items to include in each page of a paginated response. |
| `nextToken` | string | query `nextToken` | no |  | The nextToken string that specifies which page of results to return in a paginated response. |

Response (`ListAutomatedDiscoveryAccountsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[AutomatedDiscoveryAccount](shapes-1.md#automateddiscoveryaccount)> | body |  | An array of objects, one for each account specified in the request. Each object specifies the Amazon Web Services account ID for an account and the current status of automated sensitive data discovery for that account. |
| `nextToken` | string | body |  | The string to use in a subsequent request to get the next page of results in a paginated response. This value is null if there are no additional pages. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListClassificationJobs`

- Retrieves a subset of information about one or more classification jobs.
- HTTP: `POST /jobs/list` (success 200)
- CLI: `aws macie2 list-classification-jobs`
- boto3: `list_classification_jobs` (client `macie2`)
- IAM actions: `macie2:ListClassificationJobs`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `items`, pageSize `maxResults`

Request (`ListClassificationJobsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `filterCriteria` | [ListJobsFilterCriteria](shapes-1.md#listjobsfiltercriteria) | body | no |  | The criteria to use to filter the results. |
| `maxResults` | integer | body | no |  | The maximum number of items to include in each page of the response. |
| `nextToken` | string | body | no |  | The nextToken string that specifies which page of results to return in a paginated response. |
| `sortCriteria` | [ListJobsSortCriteria](shapes-1.md#listjobssortcriteria) | body | no |  | The criteria to use to sort the results. |

Response (`ListClassificationJobsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[JobSummary](shapes-2.md#jobsummary)> | body |  | An array of objects, one for each job that matches the filter criteria specified in the request. |
| `nextToken` | string | body |  | The string to use in a subsequent request to get the next page of results in a paginated response. This value is null if there are no additional pages. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListClassificationScopes`

- Retrieves a subset of information about the classification scope for an account.
- HTTP: `GET /classification-scopes` (success 200)
- CLI: `aws macie2 list-classification-scopes`
- boto3: `list_classification_scopes` (client `macie2`)
- IAM actions: `macie2:ListClassificationScopes`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `classificationScopes`

Request (`ListClassificationScopesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | query `name` | no |  | The name of the classification scope to retrieve the unique identifier for. |
| `nextToken` | string | query `nextToken` | no |  | The nextToken string that specifies which page of results to return in a paginated response. |

Response (`ListClassificationScopesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `classificationScopes` | list<[ClassificationScopeSummary](shapes-1.md#classificationscopesummary)> | body |  | An array that specifies the unique identifier and name of the classification scope for the account. |
| `nextToken` | string | body | pattern `^.*$` | The string to use in a subsequent request to get the next page of results in a paginated response. This value is null if there are no additional pages. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListCustomDataIdentifiers`

- Retrieves a subset of information about the custom data identifiers for an account.
- HTTP: `POST /custom-data-identifiers/list` (success 200)
- CLI: `aws macie2 list-custom-data-identifiers`
- boto3: `list_custom_data_identifiers` (client `macie2`)
- IAM actions: `macie2:ListCustomDataIdentifiers`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `items`, pageSize `maxResults`

Request (`ListCustomDataIdentifiersRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | body | no |  | The maximum number of items to include in each page of the response. |
| `nextToken` | string | body | no |  | The nextToken string that specifies which page of results to return in a paginated response. |

Response (`ListCustomDataIdentifiersResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[CustomDataIdentifierSummary](shapes-1.md#customdataidentifiersummary)> | body |  | An array of objects, one for each custom data identifier. |
| `nextToken` | string | body |  | The string to use in a subsequent request to get the next page of results in a paginated response. This value is null if there are no additional pages. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListFindings`

- Retrieves a subset of information about one or more findings.
- HTTP: `POST /findings` (success 200)
- CLI: `aws macie2 list-findings`
- boto3: `list_findings` (client `macie2`)
- IAM actions: `macie2:ListFindings`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `findingIds`, pageSize `maxResults`

Request (`ListFindingsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `findingCriteria` | [FindingCriteria](shapes-1.md#findingcriteria) | body | no |  | The criteria to use to filter the results. |
| `maxResults` | integer | body | no |  | The maximum number of items to include in each page of the response. |
| `nextToken` | string | body | no |  | The nextToken string that specifies which page of results to return in a paginated response. |
| `sortCriteria` | [SortCriteria](shapes-2.md#sortcriteria) | body | no |  | The criteria to use to sort the results. |

Response (`ListFindingsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `findingIds` | list<string> | body |  | An array of strings, where each string is the unique identifier for a finding that matches the filter criteria specified in the request. |
| `nextToken` | string | body |  | The string to use in a subsequent request to get the next page of results in a paginated response. This value is null if there are no additional pages. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListFindingsFilters`

- Retrieves a subset of information about all the findings filters for an account.
- HTTP: `GET /findingsfilters` (success 200)
- CLI: `aws macie2 list-findings-filters`
- boto3: `list_findings_filters` (client `macie2`)
- IAM actions: `macie2:ListFindingsFilters`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `findingsFilterListItems`, pageSize `maxResults`

Request (`ListFindingsFiltersRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `maxResults` | no | range 1..25 | The maximum number of items to include in each page of a paginated response. |
| `nextToken` | string | query `nextToken` | no |  | The nextToken string that specifies which page of results to return in a paginated response. |

Response (`ListFindingsFiltersResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `findingsFilterListItems` | list<[FindingsFilterListItem](shapes-1.md#findingsfilterlistitem)> | body |  | An array of objects, one for each filter that's associated with the account. |
| `nextToken` | string | body |  | The string to use in a subsequent request to get the next page of results in a paginated response. This value is null if there are no additional pages. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListInvitations`

- Retrieves information about Amazon Macie membership invitations that were received by an account.
- HTTP: `GET /invitations` (success 200)
- CLI: `aws macie2 list-invitations`
- boto3: `list_invitations` (client `macie2`)
- IAM actions: `macie2:ListInvitations`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `invitations`, pageSize `maxResults`

Request (`ListInvitationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `maxResults` | no | range 1..25 | The maximum number of items to include in each page of a paginated response. |
| `nextToken` | string | query `nextToken` | no |  | The nextToken string that specifies which page of results to return in a paginated response. |

Response (`ListInvitationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `invitations` | list<[Invitation](shapes-1.md#invitation)> | body |  | An array of objects, one for each invitation that was received by the account. |
| `nextToken` | string | body |  | The string to use in a subsequent request to get the next page of results in a paginated response. This value is null if there are no additional pages. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListManagedDataIdentifiers`

- Retrieves information about all the managed data identifiers that Amazon Macie currently provides.
- HTTP: `POST /managed-data-identifiers/list` (success 200)
- CLI: `aws macie2 list-managed-data-identifiers`
- boto3: `list_managed_data_identifiers` (client `macie2`)
- IAM actions: `macie2:ListManagedDataIdentifiers`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `items`

Request (`ListManagedDataIdentifiersRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | body | no |  | The nextToken string that specifies which page of results to return in a paginated response. |

Response (`ListManagedDataIdentifiersResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[ManagedDataIdentifierSummary](shapes-2.md#manageddataidentifiersummary)> | body |  | An array of objects, one for each managed data identifier. |
| `nextToken` | string | body |  | The string to use in a subsequent request to get the next page of results in a paginated response. This value is null if there are no additional pages. |

### `ListMembers`

- Retrieves information about the accounts that are associated with an Amazon Macie administrator account.
- HTTP: `GET /members` (success 200)
- CLI: `aws macie2 list-members`
- boto3: `list_members` (client `macie2`)
- IAM actions: `macie2:ListMembers`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `members`, pageSize `maxResults`

Request (`ListMembersRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `maxResults` | no | range 1..25 | The maximum number of items to include in each page of a paginated response. |
| `nextToken` | string | query `nextToken` | no |  | The nextToken string that specifies which page of results to return in a paginated response. |
| `onlyAssociated` | string | query `onlyAssociated` | no |  | Specifies which accounts to include in the response, based on the status of an account's relationship with the administrator account. By default, the response includes only current member accounts. To include all accounts, set this value to false. |

Response (`ListMembersResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `members` | list<[Member](shapes-1.md#member)> | body |  | An array of objects, one for each account that's associated with the administrator account and matches the criteria specified in the request. |
| `nextToken` | string | body |  | The string to use in a subsequent request to get the next page of results in a paginated response. This value is null if there are no additional pages. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListOrganizationAdminAccounts`

- Retrieves information about the delegated Amazon Macie administrator account for an organization in Organizations.
- HTTP: `GET /admin` (success 200)
- CLI: `aws macie2 list-organization-admin-accounts`
- boto3: `list_organization_admin_accounts` (client `macie2`)
- IAM actions: `macie2:ListOrganizationAdminAccounts`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `adminAccounts`, pageSize `maxResults`

Request (`ListOrganizationAdminAccountsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `maxResults` | no | range 1..25 | The maximum number of items to include in each page of a paginated response. |
| `nextToken` | string | query `nextToken` | no |  | The nextToken string that specifies which page of results to return in a paginated response. |

Response (`ListOrganizationAdminAccountsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `adminAccounts` | list<[AdminAccount](shapes-1.md#adminaccount)> | body |  | An array of objects, one for each delegated Amazon Macie administrator account for the organization. Only one of these accounts can have a status of ENABLED. |
| `nextToken` | string | body |  | The string to use in a subsequent request to get the next page of results in a paginated response. This value is null if there are no additional pages. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListResourceProfileArtifacts`

- Retrieves information about objects that Amazon Macie selected from an S3 bucket for automated sensitive data discovery.
- HTTP: `GET /resource-profiles/artifacts` (success 200)
- CLI: `aws macie2 list-resource-profile-artifacts`
- boto3: `list_resource_profile_artifacts` (client `macie2`)
- IAM actions: `macie2:ListResourceProfileArtifacts`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `artifacts`

Request (`ListResourceProfileArtifactsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no |  | The nextToken string that specifies which page of results to return in a paginated response. |
| `resourceArn` | string | query `resourceArn` | yes |  | The Amazon Resource Name (ARN) of the S3 bucket that the request applies to. |

Response (`ListResourceProfileArtifactsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `artifacts` | list<[ResourceProfileArtifact](shapes-1.md#resourceprofileartifact)> | body |  | An array of objects, one for each of 1-100 S3 objects that Amazon Macie selected for analysis.<br>If Macie has analyzed more than 100 objects in the bucket, Macie populates the array based on the value for the ResourceProfileArtifact.sensitive field for an object: true (sensitive), followed by false (not sensitive). Macie then populates any remaining items in the array with information about objects where the value for the ResourceProfileArtifact.classificationResultStatus field is SKIPPED. |
| `nextToken` | string | body |  | The string to use in a subsequent request to get the next page of results in a paginated response. This value is null if there are no additional pages. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/macie2/service/2020-01-01/macie2-2020-01-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: input members of the operation `AcceptInvitation`: the model description of `masterAccount` says "(Deprecated) The Amazon Web Services account ID for the account that sent the invitation. This property has been replaced by the administratorAccountId property and is retained only for backward compatibility.".
- Deprecated: the model description of the operation `DisassociateFromMasterAccount` says "(Deprecated) Disassociates a member account from its Amazon Macie administrator account. This operation has been replaced by the DisassociateFromAdministratorAccount operation.".
- Deprecated: the model description of the operation `GetMasterAccount` says "(Deprecated) Retrieves information about the Amazon Macie administrator account for an account. This operation has been replaced by the GetAdministratorAccount operation.".
- Deprecated: output members of the operation `GetMasterAccount`: the model description of `master` says "(Deprecated) The Amazon Web Services account ID for the administrator account. If the accounts are associated by a Macie membership invitation, this object also provides details about the invitation that was sent to establish the relationship between the accounts.".
- Deprecated: output members of the operation `GetMember`: the model description of `masterAccountId` says "(Deprecated) The Amazon Web Services account ID for the administrator account. This property has been replaced by the administratorAccountId property and is retained only for backward compatibility.".
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_macie2.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/macie2/2020-01-01/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/macie2/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
