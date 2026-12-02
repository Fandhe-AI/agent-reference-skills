---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/accessanalyzer/service/2019-11-01/accessanalyzer-2019-11-01.json
---

# Access Analyzer operations (accessanalyzer)

## Signature / Usage

Operations of `accessanalyzer` (sdkId `AccessAnalyzer`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `ApplyArchiveRule`

- Retroactively applies the archive rule to existing findings that meet the archive rule criteria.
- HTTP: `PUT /archive-rule` (success 200)
- CLI: `aws accessanalyzer apply-archive-rule`
- boto3: `apply_archive_rule` (client `accessanalyzer`)
- IAM actions: `access-analyzer:ApplyArchiveRule`
- Idempotent

Request (`ApplyArchiveRuleRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `analyzerArn` | string | body | yes | pattern `^[^:]*:[^:]*:[^:]*:[^:]*:[^:]*:analyzer/.{1,255}$` | The Amazon resource name (ARN) of the analyzer. |
| `ruleName` | string | body | yes | length 1..255; pattern `^[A-Za-z][A-Za-z0-9_.-]*$` | The name of the rule to apply. |
| `clientToken` | string | body | no |  | A client token. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CancelPolicyGeneration`

- Cancels the requested policy generation.
- HTTP: `PUT /policy/generation/{jobId}` (success 200)
- CLI: `aws accessanalyzer cancel-policy-generation`
- boto3: `cancel_policy_generation` (client `accessanalyzer`)
- IAM actions: `access-analyzer:CancelPolicyGeneration`
- Idempotent

Request (`CancelPolicyGenerationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `jobId` | string | uri | yes |  | The `JobId` that is returned by the `StartPolicyGeneration` operation. The `JobId` can be used with `GetGeneratedPolicy` to retrieve the generated policies or used with `CancelPolicyGeneration` to cancel the policy generation request. |

Response (`CancelPolicyGenerationResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CheckAccessNotGranted`

- Checks whether the specified access isn't allowed by a policy.
- HTTP: `POST /policy/check-access-not-granted` (success 200)
- CLI: `aws accessanalyzer check-access-not-granted`
- boto3: `check_access_not_granted` (client `accessanalyzer`)
- IAM actions: `access-analyzer:CheckAccessNotGranted`
- Read-only

Request (`CheckAccessNotGrantedRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `policyDocument` | string | body | yes | sensitive | The JSON policy document to use as the content for the policy. |
| `access` | list<[Access](shapes-1.md#access)> | body | yes | length ..1 | An access object containing the permissions that shouldn't be granted by the specified policy. If only actions are specified, IAM Access Analyzer checks for access to peform at least one of the actions on any resource in the policy. If only resources are specified, then IAM Access Analyzer checks for access to perform any action on at least one of the resources. If both actions and resources are specified, IAM Access Analyzer checks for access to perform at least one of the specified actions on at least one of the specified resources. |
| `policyType` | string | body | yes |  | The type of policy. Identity policies grant permissions to IAM principals. Identity policies include managed and inline policies for IAM roles, users, and groups.<br>Resource policies grant permissions on Amazon Web Services resources. Resource policies include trust policies for IAM roles and bucket policies for Amazon S3 buckets. |

Response (`CheckAccessNotGrantedResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `result` | string | body |  | The result of the check for whether the access is allowed. If the result is `PASS`, the specified policy doesn't allow any of the specified permissions in the access object. If the result is `FAIL`, the specified policy might allow some or all of the permissions in the access object. |
| `message` | string | body |  | The message indicating whether the specified access is allowed. |
| `reasons` | list<[ReasonSummary](shapes-1.md#reasonsummary)> | body |  | A description of the reasoning of the result. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UnprocessableEntityException`](shapes-1.md#unprocessableentityexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `CheckAccessNotGranted`, lines 2406-2423 of the model file, verbatim): Passing check. Restrictive identity policy.

```json
          {
            "title": "Passing check. Restrictive identity policy.",
            "input": {
              "access": [
                {
                  "actions": [
                    "s3:PutObject"
                  ]
                }
              ],
              "policyDocument": "{\"Version\":\"2012-10-17\",\"Id\":\"123\",\"Statement\":[{\"Sid\":\"AllowJohnDoe\",\"Effect\":\"Allow\",\"Principal\":{\"AWS\":\"arn:aws:iam::123456789012:user/JohnDoe\"},\"Action\":\"s3:GetObject\",\"Resource\":\"*\"}]}",
              "policyType": "RESOURCE_POLICY"
            },
            "output": {
              "result": "PASS",
              "message": "The policy document does not grant access to perform the listed actions or resources."
            }
          },
```

Example from the model (`smithy.api#examples` of `CheckAccessNotGranted`, lines 2424-2441 of the model file, verbatim): Passing check. Restrictive S3 Bucket resource policy.

```json
          {
            "title": "Passing check. Restrictive S3 Bucket resource policy.",
            "input": {
              "access": [
                {
                  "resources": [
                    "arn:aws:s3:::sensitive-bucket/*"
                  ]
                }
              ],
              "policyDocument": "{\"Version\":\"2012-10-17\",\"Id\":\"123\",\"Statement\":[{\"Sid\":\"AllowJohnDoe\",\"Effect\":\"Allow\",\"Principal\":{\"AWS\":\"arn:aws:iam::123456789012:user/JohnDoe\"},\"Action\":\"s3:PutObject\",\"Resource\":\"arn:aws:s3:::non-sensitive-bucket/*\"}]}",
              "policyType": "RESOURCE_POLICY"
            },
            "output": {
              "result": "PASS",
              "message": "The policy document does not grant access to perform the listed actions or resources."
            }
          },
```

Example from the model (`smithy.api#examples` of `CheckAccessNotGranted`, lines 2442-2466 of the model file, verbatim): Failing check. Permissive S3 Bucket resource policy.

```json
          {
            "title": "Failing check. Permissive S3 Bucket resource policy.",
            "input": {
              "access": [
                {
                  "resources": [
                    "arn:aws:s3:::my-bucket/*"
                  ]
                }
              ],
              "policyDocument": "{\"Version\":\"2012-10-17\",\"Id\":\"123\",\"Statement\":[{\"Sid\":\"AllowJohnDoe\",\"Effect\":\"Allow\",\"Principal\":{\"AWS\":\"arn:aws:iam::123456789012:user/JohnDoe\"},\"Action\":\"s3:PutObject\",\"Resource\":\"arn:aws:s3:::my-bucket/*\"}]}",
              "policyType": "RESOURCE_POLICY"
            },
            "output": {
              "result": "FAIL",
              "message": "The policy document grants access to perform one or more of the listed actions or resources.",
              "reasons": [
                {
                  "description": "One or more of the listed actions or resources in the statement with sid: AllowJohnDoe.",
                  "statementIndex": 0,
                  "statementId": "AllowJohnDoe"
                }
              ]
            }
          }
```

### `CheckNoNewAccess`

- Checks whether new access is allowed for an updated policy when compared to the existing policy.<br>You can find examples for reference policies and learn how to set up and run a custom policy check for new access in the [IAM Access Analyzer custom policy checks samples](https://github.com/aws-samples/iam-access-analyzer-custom-policy-check-samples) repository on GitHub. The reference policies in this repository are meant to be passed to the `existingPolicyDocument` request parameter.
- HTTP: `POST /policy/check-no-new-access` (success 200)
- CLI: `aws accessanalyzer check-no-new-access`
- boto3: `check_no_new_access` (client `accessanalyzer`)
- IAM actions: `access-analyzer:CheckNoNewAccess`
- Read-only

Request (`CheckNoNewAccessRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `newPolicyDocument` | string | body | yes | sensitive | The JSON policy document to use as the content for the updated policy. |
| `existingPolicyDocument` | string | body | yes | sensitive | The JSON policy document to use as the content for the existing policy. |
| `policyType` | string | body | yes |  | The type of policy to compare. Identity policies grant permissions to IAM principals. Identity policies include managed and inline policies for IAM roles, users, and groups.<br>Resource policies grant permissions on Amazon Web Services resources. Resource policies include trust policies for IAM roles and bucket policies for Amazon S3 buckets. You can provide a generic input such as identity policy or resource policy or a specific input such as managed policy or Amazon S3 bucket policy. |

Response (`CheckNoNewAccessResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `result` | string | body |  | The result of the check for new access. If the result is `PASS`, no new access is allowed by the updated policy. If the result is `FAIL`, the updated policy might allow new access. |
| `message` | string | body |  | The message indicating whether the updated policy allows new access. |
| `reasons` | list<[ReasonSummary](shapes-1.md#reasonsummary)> | body |  | A description of the reasoning of the result. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UnprocessableEntityException`](shapes-1.md#unprocessableentityexception), [`ValidationException`](shapes-1.md#validationexception)

### `CheckNoPublicAccess`

- Checks whether a resource policy can grant public access to the specified resource type.
- HTTP: `POST /policy/check-no-public-access` (success 200)
- CLI: `aws accessanalyzer check-no-public-access`
- boto3: `check_no_public_access` (client `accessanalyzer`)
- IAM actions: `access-analyzer:CheckNoPublicAccess`
- Read-only

Request (`CheckNoPublicAccessRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `policyDocument` | string | body | yes | sensitive | The JSON policy document to evaluate for public access. |
| `resourceType` | string | body | yes |  | The type of resource to evaluate for public access. For example, to check for public access to Amazon S3 buckets, you can choose `AWS::S3::Bucket` for the resource type.<br>For resource types not supported as valid values, IAM Access Analyzer will return an error. |

Response (`CheckNoPublicAccessResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `result` | string | body |  | The result of the check for public access to the specified resource type. If the result is `PASS`, the policy doesn't allow public access to the specified resource type. If the result is `FAIL`, the policy might allow public access to the specified resource type. |
| `message` | string | body |  | The message indicating whether the specified policy allows public access to resources. |
| `reasons` | list<[ReasonSummary](shapes-1.md#reasonsummary)> | body |  | A list of reasons why the specified resource policy grants public access for the resource type. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UnprocessableEntityException`](shapes-1.md#unprocessableentityexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `CheckNoPublicAccess`, lines 2694-2704 of the model file, verbatim): Passing check. S3 Bucket policy without public access.

```json
          {
            "title": "Passing check. S3 Bucket policy without public access.",
            "input": {
              "policyDocument": "{\"Version\":\"2012-10-17\",\"Statement\":[{\"Sid\":\"Bob\",\"Effect\":\"Allow\",\"Principal\":{\"AWS\":\"arn:aws:iam::111122223333:user/JohnDoe\"},\"Action\":[\"s3:GetObject\"]}]}",
              "resourceType": "AWS::S3::Bucket"
            },
            "output": {
              "result": "PASS",
              "message": "The resource policy does not grant public access for the given resource type."
            }
          },
```

Example from the model (`smithy.api#examples` of `CheckNoPublicAccess`, lines 2705-2722 of the model file, verbatim): Failing check. S3 Bucket policy with public access.

```json
          {
            "title": "Failing check. S3 Bucket policy with public access.",
            "input": {
              "policyDocument": "{\"Version\":\"2012-10-17\",\"Statement\":[{\"Sid\":\"Bob\",\"Effect\":\"Allow\",\"Principal\":\"*\",\"Action\":[\"s3:GetObject\"]}]}",
              "resourceType": "AWS::S3::Bucket"
            },
            "output": {
              "result": "FAIL",
              "message": "The resource policy grants public access for the given resource type.",
              "reasons": [
                {
                  "description": "Public access granted in the following statement with sid: Bob.",
                  "statementIndex": 0,
                  "statementId": "Bob"
                }
              ]
            }
          }
```

### `CreateAccessPreview`

- Creates an access preview that allows you to preview IAM Access Analyzer findings for your resource before deploying resource permissions.
- HTTP: `PUT /access-preview` (success 200)
- CLI: `aws accessanalyzer create-access-preview`
- boto3: `create_access_preview` (client `accessanalyzer`)
- IAM actions: `access-analyzer:CreateAccessPreview`
- Idempotent

Request (`CreateAccessPreviewRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `analyzerArn` | string | body | yes | pattern `^[^:]*:[^:]*:[^:]*:[^:]*:[^:]*:analyzer/.{1,255}$` | The [ARN of the account analyzer](https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-getting-started.html#permission-resources) used to generate the access preview. You can only create an access preview for analyzers with an `Account` type and `Active` status. |
| `configurations` | map<string, [Configuration](shapes-1.md#configuration)> | body | yes |  | Access control configuration for your resource that is used to generate the access preview. The access preview includes findings for external access allowed to the resource with the proposed access control configuration. The configuration must contain exactly one element. |
| `clientToken` | string | body | no |  | A client token. |

Response (`CreateAccessPreviewResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique ID for the access preview. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateAnalyzer`

- Creates an analyzer for your account.
- HTTP: `PUT /analyzer` (success 200)
- CLI: `aws accessanalyzer create-analyzer`
- boto3: `create_analyzer` (client `accessanalyzer`)
- IAM actions: `access-analyzer:CreateAnalyzer`, `access-analyzer:TagResource`
- Idempotent

Request (`CreateAnalyzerRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `analyzerName` | string | body | yes | length 1..255; pattern `^[A-Za-z_][A-Za-z0-9_.-]*$` | The name of the analyzer to create. |
| `type` | string | body | yes |  | The type of analyzer to create. You can create only one analyzer per account per Region. You can create up to 5 analyzers per organization per Region. |
| `archiveRules` | list<[InlineArchiveRule](shapes-1.md#inlinearchiverule)> | body | no |  | Specifies the archive rules to add for the analyzer. Archive rules automatically archive findings that meet the criteria you define for the rule. |
| `tags` | map<string, string> | body | no |  | An array of key-value pairs to apply to the analyzer. You can use the set of Unicode letters, digits, whitespace, `_`, `.`, `/`, `=`, `+`, and `-`.<br>For the tag key, you can specify a value that is 1 to 128 characters in length and cannot be prefixed with `aws:`.<br>For the tag value, you can specify a value that is 0 to 256 characters in length. |
| `clientToken` | string | body | no |  | A client token. |
| `configuration` | [AnalyzerConfiguration](shapes-1.md#analyzerconfiguration) | body | no |  | Specifies the configuration of the analyzer. If the analyzer is an unused access analyzer, the specified scope of unused access is used for the configuration. If the analyzer is an internal access analyzer, the specified internal access analysis rules are used for the configuration. |

Response (`CreateAnalyzerResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | body | pattern `^[^:]*:[^:]*:[^:]*:[^:]*:[^:]*:analyzer/.{1,255}$` | The ARN of the analyzer that was created by the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateArchiveRule`

- Creates an archive rule for the specified analyzer. Archive rules automatically archive new findings that meet the criteria you define when you create the rule.<br>To learn about filter keys that you can use to create an archive rule, see [IAM Access Analyzer filter keys](https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-reference-filter-keys.html) in the IAM User Guide.
- HTTP: `PUT /analyzer/{analyzerName}/archive-rule` (success 200)
- CLI: `aws accessanalyzer create-archive-rule`
- boto3: `create_archive_rule` (client `accessanalyzer`)
- IAM actions: `access-analyzer:CreateArchiveRule`
- Idempotent

Request (`CreateArchiveRuleRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `analyzerName` | string | uri | yes | length 1..255; pattern `^[A-Za-z_][A-Za-z0-9_.-]*$` | The name of the created analyzer. |
| `ruleName` | string | body | yes | length 1..255; pattern `^[A-Za-z][A-Za-z0-9_.-]*$` | The name of the rule to create. |
| `filter` | map<string, [Criterion](shapes-1.md#criterion)> | body | yes |  | The criteria for the rule. |
| `clientToken` | string | body | no |  | A client token. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateServiceLinkedAnalyzer`

- Creates a service-linked analyzer managed by an Amazon Web Services service. This operation can only be invoked by authorized Amazon Web Services services. Direct customer invocation returns `AccessDeniedException`.<br>Service-linked analyzers enable Amazon Web Services services to create and manage analyzers on behalf of customers. The lifecycle of these analyzers is managed by the calling service.
- HTTP: `PUT /service-linked-analyzer` (success 200)
- CLI: `aws accessanalyzer create-service-linked-analyzer`
- boto3: `create_service_linked_analyzer` (client `accessanalyzer`)
- IAM actions: `access-analyzer:CreateServiceLinkedAnalyzer`
- Idempotent

Request (`CreateServiceLinkedAnalyzerRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `type` | string | body | yes |  | The type of analyzer to create. Valid values are `ACCOUNT_UNUSED_ACCESS` and `ORGANIZATION_UNUSED_ACCESS`. |
| `archiveRules` | list<[InlineArchiveRule](shapes-1.md#inlinearchiverule)> | body | no |  | Specifies the archive rules to add for the analyzer. Archive rules automatically archive findings that meet the criteria you define for the rule. |
| `clientToken` | string | body | no |  | A client token. |
| `configuration` | [AnalyzerConfiguration](shapes-1.md#analyzerconfiguration) | body | no |  | Specifies the configuration of the analyzer. The specified scope of unused access is used for the configuration. |

Response (`CreateServiceLinkedAnalyzerResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | body | pattern `^[^:]*:[^:]*:[^:]*:[^:]*:[^:]*:analyzer/.{1,255}$` | The ARN of the service-linked analyzer that was created by the request. The analyzer name follows the format `_AccessAnalyzerFor{ServiceName}-{Id}` where `Id` is a randomly generated identifier. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteAnalyzer`

- Deletes the specified analyzer. When you delete an analyzer, IAM Access Analyzer is disabled for the account or organization in the current or specific Region. All findings that were generated by the analyzer are deleted. You cannot undo this action.
- HTTP: `DELETE /analyzer/{analyzerName}` (success 200)
- CLI: `aws accessanalyzer delete-analyzer`
- boto3: `delete_analyzer` (client `accessanalyzer`)
- IAM actions: `access-analyzer:DeleteAnalyzer`
- Idempotent

Request (`DeleteAnalyzerRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `analyzerName` | string | uri | yes | length 1..255; pattern `^[A-Za-z_][A-Za-z0-9_.-]*$` | The name of the analyzer to delete. |
| `clientToken` | string | query `clientToken` | no |  | A client token. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteArchiveRule`

- Deletes the specified archive rule.
- HTTP: `DELETE /analyzer/{analyzerName}/archive-rule/{ruleName}` (success 200)
- CLI: `aws accessanalyzer delete-archive-rule`
- boto3: `delete_archive_rule` (client `accessanalyzer`)
- IAM actions: `access-analyzer:DeleteArchiveRule`
- Idempotent

Request (`DeleteArchiveRuleRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `analyzerName` | string | uri | yes | length 1..255; pattern `^[A-Za-z_][A-Za-z0-9_.-]*$` | The name of the analyzer that associated with the archive rule to delete. |
| `ruleName` | string | uri | yes | length 1..255; pattern `^[A-Za-z][A-Za-z0-9_.-]*$` | The name of the rule to delete. |
| `clientToken` | string | query `clientToken` | no |  | A client token. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteServiceLinkedAnalyzer`

- Deletes a service-linked analyzer. This operation can be invoked by both authorized Amazon Web Services services and customers.<br>When invoked by a customer, IAM Access Analyzer performs a callback to the managing service to verify whether the analyzer is still in use and can be deleted. If the service indicates the analyzer is still in use, the deletion is rejected with `ConflictException`.
- HTTP: `DELETE /service-linked-analyzer/{analyzerName}` (success 200)
- CLI: `aws accessanalyzer delete-service-linked-analyzer`
- boto3: `delete_service_linked_analyzer` (client `accessanalyzer`)
- IAM actions: `access-analyzer:DeleteServiceLinkedAnalyzer`
- Idempotent

Request (`DeleteServiceLinkedAnalyzerRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `analyzerName` | string | uri | yes | length 1..255; pattern `^[A-Za-z_][A-Za-z0-9_.-]*$` | The name of the service-linked analyzer to delete. Service-linked analyzer names follow the format `_AccessAnalyzerFor{ServiceName}-{Id}`. |
| `clientToken` | string | query `clientToken` | no |  | A client token. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GenerateFindingRecommendation`

- Creates a recommendation for an unused permissions finding.
- HTTP: `POST /recommendation/{id}` (success 200)
- CLI: `aws accessanalyzer generate-finding-recommendation`
- boto3: `generate_finding_recommendation` (client `accessanalyzer`)
- IAM actions: `access-analyzer:GenerateFindingRecommendation`

Request (`GenerateFindingRecommendationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `analyzerArn` | string | query `analyzerArn` | yes | pattern `^[^:]*:[^:]*:[^:]*:[^:]*:[^:]*:analyzer/.{1,255}$` | The [ARN of the analyzer](https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-getting-started.html#permission-resources) used to generate the finding recommendation. |
| `id` | string | uri | yes | length 1..2048 | The unique ID for the finding recommendation. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `GenerateFindingRecommendation`, lines 4381-4388 of the model file, verbatim): Successfully started generating finding recommendation

```json
          {
            "title": "Successfully started generating finding recommendation",
            "input": {
              "analyzerArn": "arn:aws:access-analyzer:us-east-1:111122223333:analyzer/a",
              "id": "finding-id"
            },
            "output": {}
          },
```

Example from the model (`smithy.api#examples` of `GenerateFindingRecommendation`, lines 4389-4403 of the model file, verbatim): Failed field validation for id value

```json
          {
            "title": "Failed field validation for id value",
            "input": {
              "analyzerArn": "arn:aws:access-analyzer:us-east-1:111122223333:analyzer/a",
              "id": "!"
            },
            "error": {
              "shapeId": "com.amazonaws.accessanalyzer#ValidationException",
              "content": {
                "reason": "fieldValidationFailed",
                "message": "Invalid id."
              }
            },
            "allowConstraintErrors": true
          }
```

### `GetAccessPreview`

- Retrieves information about an access preview for the specified analyzer.
- HTTP: `GET /access-preview/{accessPreviewId}` (success 200)
- CLI: `aws accessanalyzer get-access-preview`
- boto3: `get_access_preview` (client `accessanalyzer`)
- IAM actions: `access-analyzer:GetAccessPreview`
- Read-only

Request (`GetAccessPreviewRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `accessPreviewId` | string | uri | yes | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique ID for the access preview. |
| `analyzerArn` | string | query `analyzerArn` | yes | pattern `^[^:]*:[^:]*:[^:]*:[^:]*:[^:]*:analyzer/.{1,255}$` | The [ARN of the analyzer](https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-getting-started.html#permission-resources) used to generate the access preview. |

Response (`GetAccessPreviewResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `accessPreview` | [AccessPreview](shapes-1.md#accesspreview) | body |  | An object that contains information about the access preview. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetAnalyzedResource`

- Retrieves information about a resource that was analyzed.<br>Note:<br>This action is supported only for external access analyzers.
- HTTP: `GET /analyzed-resource` (success 200)
- CLI: `aws accessanalyzer get-analyzed-resource`
- boto3: `get_analyzed_resource` (client `accessanalyzer`)
- IAM actions: `access-analyzer:GetAnalyzedResource`
- Read-only

Request (`GetAnalyzedResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `analyzerArn` | string | query `analyzerArn` | yes | pattern `^[^:]*:[^:]*:[^:]*:[^:]*:[^:]*:analyzer/.{1,255}$` | The [ARN of the analyzer](https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-getting-started.html#permission-resources) to retrieve information from. |
| `resourceArn` | string | query `resourceArn` | yes | pattern `^arn:[^:]*:[^:]*:[^:]*:[^:]*:.*$` | The ARN of the resource to retrieve information about. |

Response (`GetAnalyzedResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `resource` | [AnalyzedResource](shapes-1.md#analyzedresource) | body |  | An `AnalyzedResource` object that contains information that IAM Access Analyzer found when it analyzed the resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetAnalyzer`

- Retrieves information about the specified analyzer.
- HTTP: `GET /analyzer/{analyzerName}` (success 200)
- CLI: `aws accessanalyzer get-analyzer`
- boto3: `get_analyzer` (client `accessanalyzer`)
- IAM actions: `access-analyzer:GetAnalyzer`
- Read-only

Request (`GetAnalyzerRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `analyzerName` | string | uri | yes | length 1..255; pattern `^[A-Za-z_][A-Za-z0-9_.-]*$` | The name of the analyzer retrieved. |

Response (`GetAnalyzerResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `analyzer` | [AnalyzerSummary](shapes-1.md#analyzersummary) | body |  | An `AnalyzerSummary` object that contains information about the analyzer. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetArchiveRule`

- Retrieves information about an archive rule.<br>To learn about filter keys that you can use to create an archive rule, see [IAM Access Analyzer filter keys](https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-reference-filter-keys.html) in the IAM User Guide.
- HTTP: `GET /analyzer/{analyzerName}/archive-rule/{ruleName}` (success 200)
- CLI: `aws accessanalyzer get-archive-rule`
- boto3: `get_archive_rule` (client `accessanalyzer`)
- IAM actions: `access-analyzer:GetArchiveRule`
- Read-only

Request (`GetArchiveRuleRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `analyzerName` | string | uri | yes | length 1..255; pattern `^[A-Za-z_][A-Za-z0-9_.-]*$` | The name of the analyzer to retrieve rules from. |
| `ruleName` | string | uri | yes | length 1..255; pattern `^[A-Za-z][A-Za-z0-9_.-]*$` | The name of the rule to retrieve. |

Response (`GetArchiveRuleResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `archiveRule` | [ArchiveRuleSummary](shapes-1.md#archiverulesummary) | body |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetFinding`

- Retrieves information about the specified finding. GetFinding and GetFindingV2 both use `access-analyzer:GetFinding` in the `Action` element of an IAM policy statement. You must have permission to perform the `access-analyzer:GetFinding` action.<br>Note:<br>GetFinding is supported only for external access analyzers. You must use GetFindingV2 for internal and unused access analyzers.
- HTTP: `GET /finding/{id}` (success 200)
- CLI: `aws accessanalyzer get-finding`
- boto3: `get_finding` (client `accessanalyzer`)
- IAM actions: `access-analyzer:GetFinding`
- Read-only

Request (`GetFindingRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `analyzerArn` | string | query `analyzerArn` | yes | pattern `^[^:]*:[^:]*:[^:]*:[^:]*:[^:]*:analyzer/.{1,255}$` | The [ARN of the analyzer](https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-getting-started.html#permission-resources) that generated the finding. |
| `id` | string | uri | yes |  | The ID of the finding to retrieve. |

Response (`GetFindingResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `finding` | [Finding](shapes-1.md#finding) | body |  | A `finding` object that contains finding details. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetFindingRecommendation`

- Retrieves information about a finding recommendation for the specified analyzer.
- HTTP: `GET /recommendation/{id}` (success 200)
- CLI: `aws accessanalyzer get-finding-recommendation`
- boto3: `get_finding_recommendation` (client `accessanalyzer`)
- IAM actions: `access-analyzer:GetFindingRecommendation`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `recommendedSteps`
- Read-only

Request (`GetFindingRecommendationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `analyzerArn` | string | query `analyzerArn` | yes | pattern `^[^:]*:[^:]*:[^:]*:[^:]*:[^:]*:analyzer/.{1,255}$` | The [ARN of the analyzer](https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-getting-started.html#permission-resources) used to generate the finding recommendation. |
| `id` | string | uri | yes | length 1..2048 | The unique ID for the finding recommendation. |
| `maxResults` | integer | query `maxResults` | no | range 1..1000 | The maximum number of results to return in the response. |
| `nextToken` | string | query `nextToken` | no |  | A token used for pagination of results returned. |

Response (`GetFindingRecommendationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `startedAt` | timestamp | body |  | The time at which the retrieval of the finding recommendation was started. |
| `completedAt` | timestamp | body |  | The time at which the retrieval of the finding recommendation was completed. |
| `nextToken` | string | body |  | A token used for pagination of results returned. |
| `error` | [RecommendationError](shapes-1.md#recommendationerror) | body |  | Detailed information about the reason that the retrieval of a recommendation for the finding failed. |
| `resourceArn` | string | body | pattern `^arn:[^:]*:[^:]*:[^:]*:[^:]*:.*$` | The ARN of the resource of the finding. |
| `recommendedSteps` | list<[RecommendedStep](shapes-1.md#recommendedstep)> | body |  | A group of recommended steps for the finding. |
| `recommendationType` | string | body |  | The type of recommendation for the finding. |
| `status` | string | body |  | The status of the retrieval of the finding recommendation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `GetFindingRecommendation`, lines 4852-4882 of the model file, verbatim): Successfully fetched finding recommendation

```json
          {
            "title": "Successfully fetched finding recommendation",
            "input": {
              "analyzerArn": "arn:aws:access-analyzer:us-east-1:111122223333:analyzer/a",
              "id": "finding-id",
              "maxResults": 3,
              "nextToken": "token"
            },
            "output": {
              "startedAt": "2000-01-01T00:00:00Z",
              "completedAt": "2000-01-01T00:00:01Z",
              "resourceArn": "arn:aws:iam::111122223333:role/test",
              "recommendedSteps": [
                {
                  "unusedPermissionsRecommendedStep": {
                    "recommendedAction": "DETACH_POLICY",
                    "existingPolicyId": "policy-id"
                  }
                },
                {
                  "unusedPermissionsRecommendedStep": {
                    "recommendedAction": "CREATE_POLICY",
                    "existingPolicyId": "policy-id",
                    "recommendedPolicy": "policy-content"
                  }
                }
              ],
              "recommendationType": "UnusedPermissionRecommendation",
              "status": "SUCCEEDED"
            }
          },
```

Example from the model (`smithy.api#examples` of `GetFindingRecommendation`, lines 4883-4896 of the model file, verbatim): In progress finding recommendation

```json
          {
            "title": "In progress finding recommendation",
            "input": {
              "analyzerArn": "arn:aws:access-analyzer:us-east-1:111122223333:analyzer/a",
              "id": "finding-id",
              "maxResults": 3
            },
            "output": {
              "startedAt": "2000-01-01T00:00:00Z",
              "resourceArn": "arn:aws:iam::111122223333:role/test",
              "recommendationType": "UnusedPermissionRecommendation",
              "status": "IN_PROGRESS"
            }
          },
```

Example from the model (`smithy.api#examples` of `GetFindingRecommendation`, lines 4897-4915 of the model file, verbatim): Failed finding recommendation

```json
          {
            "title": "Failed finding recommendation",
            "input": {
              "analyzerArn": "arn:aws:access-analyzer:us-east-1:111122223333:analyzer/a",
              "id": "finding-id",
              "maxResults": 3
            },
            "output": {
              "startedAt": "2000-01-01T00:00:00Z",
              "completedAt": "2000-01-01T00:00:01Z",
              "error": {
                "code": "SERVICE_ERROR",
                "message": "Service error. Please try again."
              },
              "resourceArn": "arn:aws:iam::111122223333:role/test",
              "recommendationType": "UnusedPermissionRecommendation",
              "status": "FAILED"
            }
          },
```

Example from the model (`smithy.api#examples` of `GetFindingRecommendation`, lines 4916-4930 of the model file, verbatim): Failed field validation for id value

```json
          {
            "title": "Failed field validation for id value",
            "input": {
              "analyzerArn": "arn:aws:access-analyzer:us-east-1:111122223333:analyzer/a",
              "id": "!"
            },
            "error": {
              "shapeId": "com.amazonaws.accessanalyzer#ValidationException",
              "content": {
                "reason": "fieldValidationFailed",
                "message": "Invalid id."
              }
            },
            "allowConstraintErrors": true
          }
```

### `GetFindingV2`

- Retrieves information about the specified finding. GetFinding and GetFindingV2 both use `access-analyzer:GetFinding` in the `Action` element of an IAM policy statement. You must have permission to perform the `access-analyzer:GetFinding` action.
- HTTP: `GET /findingv2/{id}` (success 200)
- CLI: `aws accessanalyzer get-finding-v2`
- boto3: `get_finding_v2` (client `accessanalyzer`)
- IAM actions: `access-analyzer:GetFinding`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `findingDetails`
- Read-only

Request (`GetFindingV2Request`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `analyzerArn` | string | query `analyzerArn` | yes | pattern `^[^:]*:[^:]*:[^:]*:[^:]*:[^:]*:analyzer/.{1,255}$` | The [ARN of the analyzer](https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-getting-started.html#permission-resources) that generated the finding. |
| `id` | string | uri | yes |  | The ID of the finding to retrieve. |
| `maxResults` | integer | query `maxResults` | no |  | The maximum number of results to return in the response. |
| `nextToken` | string | query `nextToken` | no |  | A token used for pagination of results returned. |

Response (`GetFindingV2Response`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `analyzedAt` | timestamp | body |  | The time at which the resource-based policy or IAM entity that generated the finding was analyzed. |
| `createdAt` | timestamp | body |  | The time at which the finding was created. |
| `error` | string | body |  | An error. |
| `id` | string | body |  | The ID of the finding to retrieve. |
| `nextToken` | string | body |  | A token used for pagination of results returned. |
| `resource` | string | body |  | The resource that generated the finding. |
| `resourceType` | string | body |  | The type of the resource identified in the finding. |
| `resourceOwnerAccount` | string | body |  | Tye Amazon Web Services account ID that owns the resource. |
| `status` | string | body |  | The status of the finding. |
| `updatedAt` | timestamp | body |  | The time at which the finding was updated. |
| `findingDetails` | list<[FindingDetails](shapes-1.md#findingdetails)> | body |  | A localized message that explains the finding and provides guidance on how to address it. |
| `findingType` | string | body |  | The type of the finding. For external access analyzers, the type is `ExternalAccess`. For unused access analyzers, the type can be `UnusedIAMRole`, `UnusedIAMUserAccessKey`, `UnusedIAMUserPassword`, or `UnusedPermission`. For internal access analyzers, the type is `InternalAccess`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetFindingsStatistics`

- Retrieves a list of aggregated finding statistics for an external access or unused access analyzer.
- HTTP: `POST /analyzer/findings/statistics` (success 200)
- CLI: `aws accessanalyzer get-findings-statistics`
- boto3: `get_findings_statistics` (client `accessanalyzer`)
- IAM actions: `access-analyzer:GetFindingsStatistics`
- Read-only

Request (`GetFindingsStatisticsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `analyzerArn` | string | body | yes | pattern `^[^:]*:[^:]*:[^:]*:[^:]*:[^:]*:analyzer/.{1,255}$` | The [ARN of the analyzer](https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-getting-started.html#permission-resources) used to generate the statistics. |

Response (`GetFindingsStatisticsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `findingsStatistics` | list<[FindingsStatistics](shapes-1.md#findingsstatistics)> | body |  | A group of external access or unused access findings statistics. |
| `lastUpdatedAt` | timestamp | body |  | The time at which the retrieval of the findings statistics was last updated. If the findings statistics have not been previously retrieved for the specified analyzer, this field will not be populated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetGeneratedPolicy`

- Retrieves the policy that was generated using `StartPolicyGeneration`.
- HTTP: `GET /policy/generation/{jobId}` (success 200)
- CLI: `aws accessanalyzer get-generated-policy`
- boto3: `get_generated_policy` (client `accessanalyzer`)
- IAM actions: `access-analyzer:GetGeneratedPolicy`
- Read-only

Request (`GetGeneratedPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `jobId` | string | uri | yes |  | The `JobId` that is returned by the `StartPolicyGeneration` operation. The `JobId` can be used with `GetGeneratedPolicy` to retrieve the generated policies or used with `CancelPolicyGeneration` to cancel the policy generation request. |
| `includeResourcePlaceholders` | boolean | query `includeResourcePlaceholders` | no |  | The level of detail that you want to generate. You can specify whether to generate policies with placeholders for resource ARNs for actions that support resource level granularity in policies.<br>For example, in the resource section of a policy, you can receive a placeholder such as `"Resource":"arn:aws:s3:::${BucketName}"` instead of `"*"`. |
| `includeServiceLevelTemplate` | boolean | query `includeServiceLevelTemplate` | no |  | The level of detail that you want to generate. You can specify whether to generate service-level policies.<br>IAM Access Analyzer uses `iam:servicelastaccessed` to identify services that have been used recently to create this service-level template. |

Response (`GetGeneratedPolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `jobDetails` | [JobDetails](shapes-1.md#jobdetails) | body |  | A `GeneratedPolicyDetails` object that contains details about the generated policy. |
| `generatedPolicyResult` | [GeneratedPolicyResult](shapes-1.md#generatedpolicyresult) | body |  | A `GeneratedPolicyResult` object that contains the generated policies and associated details. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListAccessPreviewFindings`

- Retrieves a list of access preview findings generated by the specified access preview.
- HTTP: `POST /access-preview/{accessPreviewId}` (success 200)
- CLI: `aws accessanalyzer list-access-preview-findings`
- boto3: `list_access_preview_findings` (client `accessanalyzer`)
- IAM actions: `access-analyzer:ListAccessPreviewFindings`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `findings`
- Read-only

Request (`ListAccessPreviewFindingsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `accessPreviewId` | string | uri | yes | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique ID for the access preview. |
| `analyzerArn` | string | body | yes | pattern `^[^:]*:[^:]*:[^:]*:[^:]*:[^:]*:analyzer/.{1,255}$` | The [ARN of the analyzer](https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-getting-started.html#permission-resources) used to generate the access. |
| `filter` | map<string, [Criterion](shapes-1.md#criterion)> | body | no |  | Criteria to filter the returned findings. |
| `nextToken` | string | body | no |  | A token used for pagination of results returned. |
| `maxResults` | integer | body | no |  | The maximum number of results to return in the response. |

Response (`ListAccessPreviewFindingsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `findings` | list<[AccessPreviewFinding](shapes-1.md#accesspreviewfinding)> | body |  | A list of access preview findings that match the specified filter criteria. |
| `nextToken` | string | body |  | A token used for pagination of results returned. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListAccessPreviews`

- Retrieves a list of access previews for the specified analyzer.
- HTTP: `GET /access-preview` (success 200)
- CLI: `aws accessanalyzer list-access-previews`
- boto3: `list_access_previews` (client `accessanalyzer`)
- IAM actions: `access-analyzer:ListAccessPreviews`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `accessPreviews`
- Read-only

Request (`ListAccessPreviewsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `analyzerArn` | string | query `analyzerArn` | yes | pattern `^[^:]*:[^:]*:[^:]*:[^:]*:[^:]*:analyzer/.{1,255}$` | The [ARN of the analyzer](https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-getting-started.html#permission-resources) used to generate the access preview. |
| `nextToken` | string | query `nextToken` | no |  | A token used for pagination of results returned. |
| `maxResults` | integer | query `maxResults` | no |  | The maximum number of results to return in the response. |

Response (`ListAccessPreviewsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `accessPreviews` | list<[AccessPreviewSummary](shapes-1.md#accesspreviewsummary)> | body |  | A list of access previews retrieved for the analyzer. |
| `nextToken` | string | body |  | A token used for pagination of results returned. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListAnalyzedResources`

- Retrieves a list of resources of the specified type that have been analyzed by the specified analyzer.
- HTTP: `POST /analyzed-resource` (success 200)
- CLI: `aws accessanalyzer list-analyzed-resources`
- boto3: `list_analyzed_resources` (client `accessanalyzer`)
- IAM actions: `access-analyzer:ListAnalyzedResources`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `analyzedResources`
- Read-only

Request (`ListAnalyzedResourcesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `analyzerArn` | string | body | yes | pattern `^[^:]*:[^:]*:[^:]*:[^:]*:[^:]*:analyzer/.{1,255}$` | The [ARN of the analyzer](https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-getting-started.html#permission-resources) to retrieve a list of analyzed resources from. |
| `resourceType` | string | body | no |  | The type of resource. |
| `nextToken` | string | body | no |  | A token used for pagination of results returned. |
| `maxResults` | integer | body | no |  | The maximum number of results to return in the response. |

Response (`ListAnalyzedResourcesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `analyzedResources` | list<[AnalyzedResourceSummary](shapes-1.md#analyzedresourcesummary)> | body |  | A list of resources that were analyzed. |
| `nextToken` | string | body |  | A token used for pagination of results returned. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListAnalyzers`

- Retrieves a list of analyzers.
- HTTP: `GET /analyzer` (success 200)
- CLI: `aws accessanalyzer list-analyzers`
- boto3: `list_analyzers` (client `accessanalyzer`)
- IAM actions: `access-analyzer:ListAnalyzers`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `analyzers`
- Read-only

Request (`ListAnalyzersRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no |  | A token used for pagination of results returned. |
| `maxResults` | integer | query `maxResults` | no |  | The maximum number of results to return in the response. |
| `type` | string | query `type` | no |  | The type of analyzer. |

Response (`ListAnalyzersResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `analyzers` | list<[AnalyzerSummary](shapes-1.md#analyzersummary)> | body |  | The analyzers retrieved. |
| `nextToken` | string | body |  | A token used for pagination of results returned. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListArchiveRules`

- Retrieves a list of archive rules created for the specified analyzer.
- HTTP: `GET /analyzer/{analyzerName}/archive-rule` (success 200)
- CLI: `aws accessanalyzer list-archive-rules`
- boto3: `list_archive_rules` (client `accessanalyzer`)
- IAM actions: `access-analyzer:ListArchiveRules`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `archiveRules`
- Read-only

Request (`ListArchiveRulesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `analyzerName` | string | uri | yes | length 1..255; pattern `^[A-Za-z_][A-Za-z0-9_.-]*$` | The name of the analyzer to retrieve rules from. |
| `nextToken` | string | query `nextToken` | no |  | A token used for pagination of results returned. |
| `maxResults` | integer | query `maxResults` | no |  | The maximum number of results to return in the request. |

Response (`ListArchiveRulesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `archiveRules` | list<[ArchiveRuleSummary](shapes-1.md#archiverulesummary)> | body |  | A list of archive rules created for the specified analyzer. |
| `nextToken` | string | body |  | A token used for pagination of results returned. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListFindings`

- Retrieves a list of findings generated by the specified analyzer. ListFindings and ListFindingsV2 both use `access-analyzer:ListFindings` in the `Action` element of an IAM policy statement. You must have permission to perform the `access-analyzer:ListFindings` action.<br>To learn about filter keys that you can use to retrieve a list of findings, see [IAM Access Analyzer filter keys](https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-reference-filter-keys.html) in the IAM User Guide.<br>Note:<br>ListFindings is supported only for external access analyzers. You must use ListFindingsV2 for internal and unused access analyzers.
- HTTP: `POST /finding` (success 200)
- CLI: `aws accessanalyzer list-findings`
- boto3: `list_findings` (client `accessanalyzer`)
- IAM actions: `access-analyzer:ListFindings`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `findings`
- Read-only

Request (`ListFindingsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `analyzerArn` | string | body | yes | pattern `^[^:]*:[^:]*:[^:]*:[^:]*:[^:]*:analyzer/.{1,255}$` | The [ARN of the analyzer](https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-getting-started.html#permission-resources) to retrieve findings from. |
| `filter` | map<string, [Criterion](shapes-1.md#criterion)> | body | no |  | A filter to match for the findings to return. |
| `sort` | [SortCriteria](shapes-1.md#sortcriteria) | body | no |  | The sort order for the findings returned. |
| `nextToken` | string | body | no |  | A token used for pagination of results returned. |
| `maxResults` | integer | body | no |  | The maximum number of results to return in the response. |

Response (`ListFindingsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `findings` | list<[FindingSummary](shapes-1.md#findingsummary)> | body |  | A list of findings retrieved from the analyzer that match the filter criteria specified, if any. |
| `nextToken` | string | body |  | A token used for pagination of results returned. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListFindingsV2`

- Retrieves a list of findings generated by the specified analyzer. ListFindings and ListFindingsV2 both use `access-analyzer:ListFindings` in the `Action` element of an IAM policy statement. You must have permission to perform the `access-analyzer:ListFindings` action.<br>To learn about filter keys that you can use to retrieve a list of findings, see [IAM Access Analyzer filter keys](https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-reference-filter-keys.html) in the IAM User Guide.
- HTTP: `POST /findingv2` (success 200)
- CLI: `aws accessanalyzer list-findings-v2`
- boto3: `list_findings_v2` (client `accessanalyzer`)
- IAM actions: `access-analyzer:ListFindings`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `findings`
- Read-only

Request (`ListFindingsV2Request`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `analyzerArn` | string | body | yes | pattern `^[^:]*:[^:]*:[^:]*:[^:]*:[^:]*:analyzer/.{1,255}$` | The [ARN of the analyzer](https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-getting-started.html#permission-resources) to retrieve findings from. |
| `filter` | map<string, [Criterion](shapes-1.md#criterion)> | body | no |  | A filter to match for the findings to return. |
| `maxResults` | integer | body | no |  | The maximum number of results to return in the response. |
| `nextToken` | string | body | no |  | A token used for pagination of results returned. |
| `sort` | [SortCriteria](shapes-1.md#sortcriteria) | body | no |  |  |

Response (`ListFindingsV2Response`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `findings` | list<[FindingSummaryV2](shapes-1.md#findingsummaryv2)> | body |  | A list of findings retrieved from the analyzer that match the filter criteria specified, if any. |
| `nextToken` | string | body |  | A token used for pagination of results returned. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListPolicyGenerations`

- Lists all of the policy generations requested in the last seven days.
- HTTP: `GET /policy/generation` (success 200)
- CLI: `aws accessanalyzer list-policy-generations`
- boto3: `list_policy_generations` (client `accessanalyzer`)
- IAM actions: `access-analyzer:ListPolicyGenerations`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `policyGenerations`
- Read-only

Request (`ListPolicyGenerationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `principalArn` | string | query `principalArn` | no | pattern `^arn:[^:]*:iam::[^:]*:(role\|user)/.{1,576}$` | The ARN of the IAM entity (user or role) for which you are generating a policy. Use this with `ListGeneratedPolicies` to filter the results to only include results for a specific principal. |
| `maxResults` | integer | query `maxResults` | no | range 1.. | The maximum number of results to return in the response. |
| `nextToken` | string | query `nextToken` | no |  | A token used for pagination of results returned. |

Response (`ListPolicyGenerationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `policyGenerations` | list<[PolicyGeneration](shapes-1.md#policygeneration)> | body |  | A `PolicyGeneration` object that contains details about the generated policy. |
| `nextToken` | string | body |  | A token used for pagination of results returned. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTagsForResource`

- Retrieves a list of tags applied to the specified resource.
- HTTP: `GET /tags/{resourceArn}`
- CLI: `aws accessanalyzer list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `accessanalyzer`)
- IAM actions: `access-analyzer:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes |  | The ARN of the resource to retrieve tags from. |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tags` | map<string, string> | body |  | The tags that are applied to the specified resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `StartPolicyGeneration`

- Starts the policy generation request.
- HTTP: `PUT /policy/generation` (success 200)
- CLI: `aws accessanalyzer start-policy-generation`
- boto3: `start_policy_generation` (client `accessanalyzer`)
- IAM actions: `access-analyzer:StartPolicyGeneration`, `iam:PassRole`
- Idempotent

Request (`StartPolicyGenerationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `policyGenerationDetails` | [PolicyGenerationDetails](shapes-1.md#policygenerationdetails) | body | yes |  | Contains the ARN of the IAM entity (user or role) for which you are generating a policy. |
| `cloudTrailDetails` | [CloudTrailDetails](shapes-1.md#cloudtraildetails) | body | no |  | A `CloudTrailDetails` object that contains details about a `Trail` that you want to analyze to generate policies. |
| `clientToken` | string | body | no |  | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. Idempotency ensures that an API request completes only once. With an idempotent request, if the original request completes successfully, the subsequent retries with the same client token return the result from the original successful request and they have no additional effect.<br>If you do not specify a client token, one is automatically generated by the Amazon Web Services SDK. |

Response (`StartPolicyGenerationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `jobId` | string | body |  | The `JobId` that is returned by the `StartPolicyGeneration` operation. The `JobId` can be used with `GetGeneratedPolicy` to retrieve the generated policies or used with `CancelPolicyGeneration` to cancel the policy generation request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `StartResourceScan`

- Immediately starts a scan of the policies applied to the specified resource.<br>Note:<br>This action is supported only for external access analyzers.
- HTTP: `POST /resource/scan` (success 200)
- CLI: `aws accessanalyzer start-resource-scan`
- boto3: `start_resource_scan` (client `accessanalyzer`)
- IAM actions: `access-analyzer:StartResourceScan`

Request (`StartResourceScanRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `analyzerArn` | string | body | yes | pattern `^[^:]*:[^:]*:[^:]*:[^:]*:[^:]*:analyzer/.{1,255}$` | The [ARN of the analyzer](https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-getting-started.html#permission-resources) to use to scan the policies applied to the specified resource. |
| `resourceArn` | string | body | yes | pattern `^arn:[^:]*:[^:]*:[^:]*:[^:]*:.*$` | The ARN of the resource to scan. |
| `resourceOwnerAccount` | string | body | no |  | The Amazon Web Services account ID that owns the resource. For most Amazon Web Services resources, the owning account is the account in which the resource was created. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `TagResource`

- Adds a tag to the specified resource.
- HTTP: `POST /tags/{resourceArn}`
- CLI: `aws accessanalyzer tag-resource`
- boto3: `tag_resource` (client `accessanalyzer`)
- IAM actions: `access-analyzer:TagResource`
- Idempotent

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes |  | The ARN of the resource to add the tag to. |
| `tags` | map<string, string> | body | yes |  | The tags to add to the resource. |

Response (`TagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UntagResource`

- Removes a tag from the specified resource.
- HTTP: `DELETE /tags/{resourceArn}`
- CLI: `aws accessanalyzer untag-resource`
- boto3: `untag_resource` (client `accessanalyzer`)
- IAM actions: `access-analyzer:UntagResource`
- Idempotent

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes |  | The ARN of the resource to remove the tag from. |
| `tagKeys` | list<string> | query `tagKeys` | yes |  | The key for the tag to add. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateAnalyzer`

- Modifies the configuration of an existing analyzer.<br>Note:<br>This action is not supported for external access analyzers.
- HTTP: `PUT /analyzer/{analyzerName}` (success 200)
- CLI: `aws accessanalyzer update-analyzer`
- boto3: `update_analyzer` (client `accessanalyzer`)
- IAM actions: `access-analyzer:UpdateAnalyzer`
- Idempotent

Request (`UpdateAnalyzerRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `analyzerName` | string | uri | yes | length 1..255; pattern `^[A-Za-z_][A-Za-z0-9_.-]*$` | The name of the analyzer to modify. |
| `configuration` | [AnalyzerConfiguration](shapes-1.md#analyzerconfiguration) | body | no |  |  |

Response (`UpdateAnalyzerResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `configuration` | [AnalyzerConfiguration](shapes-1.md#analyzerconfiguration) | body |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateArchiveRule`

- Updates the criteria and values for the specified archive rule.
- HTTP: `PUT /analyzer/{analyzerName}/archive-rule/{ruleName}` (success 200)
- CLI: `aws accessanalyzer update-archive-rule`
- boto3: `update_archive_rule` (client `accessanalyzer`)
- IAM actions: `access-analyzer:UpdateArchiveRule`
- Idempotent

Request (`UpdateArchiveRuleRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `analyzerName` | string | uri | yes | length 1..255; pattern `^[A-Za-z_][A-Za-z0-9_.-]*$` | The name of the analyzer to update the archive rules for. |
| `ruleName` | string | uri | yes | length 1..255; pattern `^[A-Za-z][A-Za-z0-9_.-]*$` | The name of the rule to update. |
| `filter` | map<string, [Criterion](shapes-1.md#criterion)> | body | yes |  | A filter to match for the rules to update. Only rules that match the filter are updated. |
| `clientToken` | string | body | no |  | A client token. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateFindings`

- Updates the status for the specified findings.
- HTTP: `PUT /finding` (success 200)
- CLI: `aws accessanalyzer update-findings`
- boto3: `update_findings` (client `accessanalyzer`)
- IAM actions: `access-analyzer:UpdateFindings`
- Idempotent

Request (`UpdateFindingsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `analyzerArn` | string | body | yes | pattern `^[^:]*:[^:]*:[^:]*:[^:]*:[^:]*:analyzer/.{1,255}$` | The [ARN of the analyzer](https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-getting-started.html#permission-resources) that generated the findings to update. |
| `status` | string | body | yes |  | The state represents the action to take to update the finding Status. Use `ARCHIVE` to change an Active finding to an Archived finding. Use `ACTIVE` to change an Archived finding to an Active finding. |
| `ids` | list<string> | body | no |  | The IDs of the findings to update. |
| `resourceArn` | string | body | no | pattern `^arn:[^:]*:[^:]*:[^:]*:[^:]*:.*$` | The ARN of the resource identified in the finding. |
| `clientToken` | string | body | no |  | A client token. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ValidatePolicy`

- Requests the validation of a policy and returns a list of findings. The findings help you identify issues and provide actionable recommendations to resolve the issue and enable you to author functional policies that meet security best practices.
- HTTP: `POST /policy/validation` (success 200)
- CLI: `aws accessanalyzer validate-policy`
- boto3: `validate_policy` (client `accessanalyzer`)
- IAM actions: `access-analyzer:ValidatePolicy`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `findings`
- Read-only

Request (`ValidatePolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `locale` | string | body | no |  | The locale to use for localizing the findings. |
| `maxResults` | integer | query `maxResults` | no |  | The maximum number of results to return in the response. |
| `nextToken` | string | query `nextToken` | no |  | A token used for pagination of results returned. |
| `policyDocument` | string | body | yes |  | The JSON policy document to use as the content for the policy. |
| `policyType` | string | body | yes |  | The type of policy to validate. Identity policies grant permissions to IAM principals. Identity policies include managed and inline policies for IAM roles, users, and groups.<br>Resource policies grant permissions on Amazon Web Services resources. Resource policies include trust policies for IAM roles and bucket policies for Amazon S3 buckets. You can provide a generic input such as identity policy or resource policy or a specific input such as managed policy or Amazon S3 bucket policy.<br>Service control policies (SCPs) are a type of organization policy attached to an Amazon Web Services organization, organizational unit (OU), or an account. |
| `validatePolicyResourceType` | string | body | no |  | The type of resource to attach to your resource policy. Specify a value for the policy validation resource type only if the policy type is `RESOURCE_POLICY`. For example, to validate a resource policy to attach to an Amazon S3 bucket, you can choose `AWS::S3::Bucket` for the policy validation resource type.<br>For resource types not supported as valid values, IAM Access Analyzer runs policy checks that apply to all resource policies. For example, to validate a resource policy to attach to a KMS key, do not specify a value for the policy validation resource type and IAM Access Analyzer will run policy checks that apply to all resource policies. |

Response (`ValidatePolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `findings` | list<[ValidatePolicyFinding](shapes-1.md#validatepolicyfinding)> | body |  | The list of findings in a policy returned by IAM Access Analyzer based on its suite of policy checks. |
| `nextToken` | string | body |  | A token used for pagination of results returned. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/accessanalyzer/service/2019-11-01/accessanalyzer-2019-11-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_accessanalyzer.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/accessanalyzer/2019-11-01/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source inconsistency: the model documentation of `GetGeneratedPolicyResponse.jobDetails` says "A GeneratedPolicyDetails object"; the IAM Access Analyzer API Reference (GetGeneratedPolicy, `jobDetails`) (https://docs.aws.amazon.com/access-analyzer/latest/APIReference/API_GetGeneratedPolicy.html, retrieved 2026-12-02) states "Type: JobDetails object"; the member's type is `JobDetails`; the model has no shape `GeneratedPolicyDetails`. The table keeps the model text.
- Corrected from the official docs: the model documentation of `ListPolicyGenerationsRequest.principalArn` says "Use this with ListGeneratedPolicies"; the operation is `ListPolicyGenerations`; the model has no operation `ListGeneratedPolicies`. The IAM Access Analyzer API Reference (ListPolicyGenerations) (https://docs.aws.amazon.com/access-analyzer/latest/APIReference/API_ListPolicyGenerations.html, retrieved 2026-12-02) states "Lists all of the policy generations requested in the last seven days.". The table keeps the model text.
- Source: https://docs.aws.amazon.com/cli/latest/reference/accessanalyzer/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
