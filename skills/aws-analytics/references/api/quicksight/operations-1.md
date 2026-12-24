---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/quicksight/service/2018-04-01/quicksight-2018-04-01.json
---

# Amazon QuickSight operations (quicksight) (part 1/7)

## Signature / Usage

Operations of `quicksight` (sdkId `QuickSight`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `BatchCreateTopicReviewedAnswer`, built from the `smithy.api#http` trait; no values or body.

```http
POST /accounts/{AwsAccountId}/topics/{TopicId}/batch-create-reviewed-answers HTTP/1.1
```

## Options / Props

### `BatchCreateTopicReviewedAnswer`

- Creates new reviewed answers for a Q Topic.
- HTTP: `POST /accounts/{AwsAccountId}/topics/{TopicId}/batch-create-reviewed-answers` (success 200)
- CLI: `aws quicksight batch-create-topic-reviewed-answer`
- boto3: `batch_create_topic_reviewed_answer` (client `quicksight`)
- IAM actions: `quicksight:BatchCreateTopicReviewedAnswer`

Request (`BatchCreateTopicReviewedAnswerRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that you want to create a reviewed answer in. |
| `TopicId` | string | uri | yes | length 0..256; pattern `^[A-Za-z0-9-_.\\+]*$` | The ID for the topic reviewed answer that you want to create. This ID is unique per Amazon Web Services Region for each Amazon Web Services account. |
| `Answers` | list<[CreateTopicReviewedAnswer](shapes-12.md#createtopicreviewedanswer)> | body | yes | length 0..100 | The definition of the Answers to be created. |

Response (`BatchCreateTopicReviewedAnswerResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TopicId` | string | body | length 0..256; pattern `^[A-Za-z0-9-_.\\+]*$` | The ID for the topic reviewed answer that you want to create. This ID is unique per Amazon Web Services Region for each Amazon Web Services account. |
| `TopicArn` | string | body |  | The Amazon Resource Name (ARN) of the topic. |
| `SucceededAnswers` | list<[SucceededTopicReviewedAnswer](shapes-8.md#succeededtopicreviewedanswer)> | body |  | The definition of Answers that are successfully created. |
| `InvalidAnswers` | list<[InvalidTopicReviewedAnswer](shapes-6.md#invalidtopicreviewedanswer)> | body |  | The definition of Answers that are invalid and not created. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `BatchDeleteKnowledgeBase`

- Deletes one or more knowledge bases.
- HTTP: `POST /v1/accounts/{AwsAccountId}/knowledge-bases/batch-delete` (success 202)
- CLI: `aws quicksight batch-delete-knowledge-base`
- boto3: `batch_delete_knowledge_base` (client `quicksight`)
- IAM actions: `quicksight:BatchDeleteKnowledgeBase`, `quicksight:DeleteKnowledgeBase`

Request (`BatchDeleteKnowledgeBaseRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]*$` | The ID of the Amazon Web Services account that contains the knowledge base. |
| `KnowledgeBaseIds` | list<string> | body | yes | length 1..10 | A list of knowledge base identifiers to delete. |

Response (`BatchDeleteKnowledgeBaseResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Deleted` | list<[BatchDeleteKnowledgeBaseSuccess](shapes-1.md#batchdeleteknowledgebasesuccess)> | body |  | A list of knowledge bases that were successfully deleted. |
| `Errors` | list<[BatchDeleteKnowledgeBaseFailure](shapes-1.md#batchdeleteknowledgebasefailure)> | body |  | A list of knowledge bases that failed to be deleted. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code |  | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`InvalidRequestException`](shapes-5.md#invalidrequestexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`PreconditionNotMetException`](shapes-6.md#preconditionnotmetexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `BatchDeletePolicyAssignmentByPolicy`

- Removes a governance policy from multiple Amazon Quick Sight principals in a single request. A principal that doesn't have the policy is reported as a success.<br>Each entry succeeds or fails independently. Check the `Errors` list in the response for entries that failed.
- HTTP: `POST /governance-policy-mgmt/accounts/{AccountId}/policy-assignments/batch-delete` (success 200)
- CLI: `aws quicksight batch-delete-policy-assignment-by-policy`
- boto3: `batch_delete_policy_assignment_by_policy` (client `quicksight`)
- IAM actions: `quicksight:BatchDeletePolicyAssignmentByPolicy`

Request (`BatchDeletePolicyAssignmentByPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the policy and the principals. |
| `PolicyArn` | string | body | yes | length 1..2048; pattern `^arn:[\x21-\x39\x3b-\x7e]+:[\x21-\x39\x3b-\x7e]+:[\x21-\x39\x3b-\x7e]*:[0-9]{12}:[\x21-\x7e]+$` | The ARN of the policy to remove. For each principal, the operation removes the assignment only if the principal currently has this policy. |
| `PrincipalArns` | list<string> | body | yes | length 1..50 | A list of 1–50 principal ARNs to remove the policy from. Each ARN must be unique within the request. |

Response (`BatchDeletePolicyAssignmentByPolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `PolicyArn` | string | body | length 1..2048; pattern `^arn:[\x21-\x39\x3b-\x7e]+:[\x21-\x39\x3b-\x7e]+:[\x21-\x39\x3b-\x7e]*:[0-9]{12}:[\x21-\x7e]+$` | The ARN of the policy from the request. |
| `Success` | list<[BatchDeletePolicyAssignmentSuccess](shapes-1.md#batchdeletepolicyassignmentsuccess)> | body |  | A list of principals that no longer have the policy. |
| `Errors` | list<[BatchDeletePolicyAssignmentError](shapes-1.md#batchdeletepolicyassignmenterror)> | body |  | A list of principals that the operation couldn't remove the policy from, with the reason for each failure. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`ValidationException`](shapes-10.md#validationexception)

### `BatchDeleteTopicReviewedAnswer`

- Deletes reviewed answers for Q Topic.
- HTTP: `POST /accounts/{AwsAccountId}/topics/{TopicId}/batch-delete-reviewed-answers` (success 200)
- CLI: `aws quicksight batch-delete-topic-reviewed-answer`
- boto3: `batch_delete_topic_reviewed_answer` (client `quicksight`)
- IAM actions: `quicksight:BatchDeleteTopicReviewedAnswer`

Request (`BatchDeleteTopicReviewedAnswerRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that you want to delete a reviewed answers in. |
| `TopicId` | string | uri | yes | length 0..256; pattern `^[A-Za-z0-9-_.\\+]*$` | The ID for the topic reviewed answer that you want to delete. This ID is unique per Amazon Web Services Region for each Amazon Web Services account. |
| `AnswerIds` | list<string> | body | no |  | The Answer IDs of the Answers to be deleted. |

Response (`BatchDeleteTopicReviewedAnswerResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TopicId` | string | body | length 0..256; pattern `^[A-Za-z0-9-_.\\+]*$` | The ID of the topic reviewed answer that you want to delete. This ID is unique per Amazon Web Services Region for each Amazon Web Services account. |
| `TopicArn` | string | body |  | The Amazon Resource Name (ARN) of the topic. |
| `SucceededAnswers` | list<[SucceededTopicReviewedAnswer](shapes-8.md#succeededtopicreviewedanswer)> | body |  | The definition of Answers that are successfully deleted. |
| `InvalidAnswers` | list<[InvalidTopicReviewedAnswer](shapes-6.md#invalidtopicreviewedanswer)> | body |  | The definition of Answers that are invalid and not deleted. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `BatchDescribeUserLimits`

- Describes the effective resource limits for one or more Amazon Quick Sight users, including the limits that apply to each user based on their profile assignments.
- HTTP: `POST /governance/limits/accounts/{accountId}/user-limits` (success 200)
- CLI: `aws quicksight batch-describe-user-limits`
- boto3: `batch_describe_user_limits` (client `quicksight`)
- IAM actions: `quicksight:BatchDescribeUserLimits`

Request (`BatchDescribeUserLimitsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `accountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the users. |
| `users` | list<[UserLimitsEntry](shapes-9.md#userlimitsentry)> | body | no | length 1..100 | A list of users to describe limits for. Each entry contains a user name and namespace. |
| `resourceTypes` | list<[ResourceType](shapes-6.md#resourcetype)> | body | no |  | An optional filter that limits the results to specific resource types. If you don't specify a value, the operation returns limits for all resource types. |

Response (`BatchDescribeUserLimitsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `userLimits` | list<[UserLimits](shapes-9.md#userlimits)> | body |  | A list of user limits results. Each entry contains the effective limits for a user. |
| `errors` | list<[BatchDescribeUserLimitsError](shapes-1.md#batchdescribeuserlimitserror)> | body |  | A list of errors for users whose limits could not be described. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `BatchPutPolicyAssignmentByPolicy`

- Assigns a governance policy to multiple Amazon Quick Sight principals in a single request. If a principal already has a policy of the same type, this operation replaces it.<br>Each entry succeeds or fails independently. Check the `Errors` list in the response for entries that failed.
- HTTP: `POST /governance-policy-mgmt/accounts/{AccountId}/policy-assignments/batch-put` (success 200)
- CLI: `aws quicksight batch-put-policy-assignment-by-policy`
- boto3: `batch_put_policy_assignment_by_policy` (client `quicksight`)
- IAM actions: `quicksight:BatchPutPolicyAssignmentByPolicy`

Request (`BatchPutPolicyAssignmentByPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the policy and the principals. |
| `PolicyArn` | string | body | yes | length 1..2048; pattern `^arn:[\x21-\x39\x3b-\x7e]+:[\x21-\x39\x3b-\x7e]+:[\x21-\x39\x3b-\x7e]*:[0-9]{12}:[\x21-\x7e]+$` | The ARN of the policy to assign. |
| `Assignments` | list<[PutAssignmentEntry](shapes-6.md#putassignmententry)> | body | yes | length 1..50 | A list of 1–50 principals to assign the policy to. Each principal ARN must be unique within the request. |

Response (`BatchPutPolicyAssignmentByPolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `PolicyArn` | string | body | length 1..2048; pattern `^arn:[\x21-\x39\x3b-\x7e]+:[\x21-\x39\x3b-\x7e]+:[\x21-\x39\x3b-\x7e]*:[0-9]{12}:[\x21-\x7e]+$` | The ARN of the policy from the request. |
| `Success` | list<[BatchPutPolicyAssignmentSuccess](shapes-1.md#batchputpolicyassignmentsuccess)> | body |  | A list of principals that the policy was assigned to. |
| `Errors` | list<[BatchPutPolicyAssignmentError](shapes-1.md#batchputpolicyassignmenterror)> | body |  | A list of principals that the policy couldn't be assigned to, with the reason for each failure. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`ValidationException`](shapes-10.md#validationexception)

### `CancelIngestion`

- Cancels an ongoing ingestion of data into SPICE.
- HTTP: `DELETE /accounts/{AwsAccountId}/data-sets/{DataSetId}/ingestions/{IngestionId}` (success 200)
- CLI: `aws quicksight cancel-ingestion`
- boto3: `cancel_ingestion` (client `quicksight`)
- IAM actions: `quicksight:CancelIngestion`

Request (`CancelIngestionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The Amazon Web Services account ID. |
| `DataSetId` | string | uri | yes |  | The ID of the dataset used in the ingestion. |
| `IngestionId` | string | uri | yes | length 1..128; pattern `^[a-zA-Z0-9-_]+$` | An ID for the ingestion. |

Response (`CancelIngestionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body |  | The Amazon Resource Name (ARN) for the data ingestion. |
| `IngestionId` | string | body | length 1..128; pattern `^[a-zA-Z0-9-_]+$` | An ID for the ingestion. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceExistsException`](shapes-6.md#resourceexistsexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `CreateAccessControlApplication`

- Creates an access control application in an Amazon Quick Sight account. You use an access control application to define how an external client signs in to Quick Sight with OAuth 2.0.<br>To connect a client to Quick Sight through an inbound connector, associate the access control application with the connector by using the `UpdateInboundConnectorApplicationAssociations` operation.
- HTTP: `POST /accounts/{AwsAccountId}/access-control-applications` (success 201)
- CLI: `aws quicksight create-access-control-application`
- boto3: `create_access_control_application` (client `quicksight`)
- IAM actions: `quicksight:CreateAccessControlApplication`, `quicksight:TagResource`, `iam:PassRole`

Request (`CreateAccessControlApplicationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the Quick Sight account. |
| `ApplicationId` | string | body | yes | length 1..512; pattern `^[\w\-]+$` | The ID for the access control application. This ID is unique per Amazon Web Services Region for each Amazon Web Services account.<br>Quick Sight reserves IDs that start with `quick-aca-` for the access control application of the Quick Sight desktop application. To create one, the ID must be `quick-aca-` followed by your Amazon Web Services account ID and the namespace, separated by a hyphen. For example, `quick-aca-111122223333-default`. In addition, `QuickAuthenticationType` must be `QUICK_MANAGED_PUBLIC_AUTH_CODE` with `http://localhost:18080` as the only redirect URI, and `IdpAuthorizingType` must be `IDC_AUTH_CODE` or `QUICK_MANAGED_AUTH_CODE`. |
| `Name` | string | body | yes | length 1..128 | The name of the access control application. |
| `Description` | string | body | no | length 1..256; pattern `^[A-Za-z0-9 _.,!?\-]*$` | The description of the access control application. |
| `Namespace` | string | body | yes | length 0..64; pattern `^[a-zA-Z0-9._-]*$` | The Quick Sight namespace for the access control application. |
| `AuthenticationType` | [AccessControlApplicationAuthenticationType](shapes-1.md#accesscontrolapplicationauthenticationtype) | body | yes |  | The authentication protocol that the access control application uses. |
| `IdpAuthorizingConfiguration` | [IdpAuthorizingConfigInput](shapes-4.md#idpauthorizingconfiginput) | body | yes |  | The identity provider configuration of the access control application. |
| `QuickAuthenticationConfiguration` | [QuickAuthenticationConfigInput](shapes-6.md#quickauthenticationconfiginput) | body | yes |  | The Quick Sight authentication configuration of the access control application. You provide redirect URIs, and Quick Sight generates the client ID. |
| `Tags` | list<[Tag](shapes-8.md#tag)> | body | no | length 1..200 | The tags to assign to the access control application. |

Response (`CreateAccessControlApplicationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Status` | integer | status code |  | The HTTP status of the request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `ApplicationId` | string | body |  | The ID of the access control application. |
| `Arn` | string | body |  | The ARN of the access control application. |
| `AccessControlApplicationStatus` | [AccessControlApplicationStatus](shapes-1.md#accesscontrolapplicationstatus) | body |  | The status of the access control application. A new application is always `ENABLED`. |
| `CreatedTime` | timestamp | body |  | The time when the access control application was created. |
| `TenantUrl` | string | body |  | The tenant URL of the access control application. |
| `IdcApplicationArn` | string | body |  | The ARN of the Amazon Web Services IAM Identity Center application that Quick Sight manages for this access control application. This value is present when the `IdpAuthorizingType` is `IDC_AUTH_CODE`, or when a trusted token issuer is configured. |
| `QuickAuthenticationConfiguration` | [QuickAuthenticationConfigCreateOutput](shapes-6.md#quickauthenticationconfigcreateoutput) | body |  | The generated Quick Sight authentication configuration. It contains the generated client ID. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `CreateAccessControlApplicationSecret`

- Creates a client secret for an access control application. An access control application can have up to two client secrets, so that you can rotate a secret without downtime.<br>Provide the Amazon Web Services Secrets Manager (Secrets Manager) secret ARN for each Region where the client secret, issued by your identity provider (IdP), is stored.
- HTTP: `POST /accounts/{AwsAccountId}/access-control-applications/{ApplicationId}/client-secrets` (success 201)
- CLI: `aws quicksight create-access-control-application-secret`
- boto3: `create_access_control_application_secret` (client `quicksight`)
- IAM actions: `quicksight:CreateAccessControlApplicationSecret`

Request (`CreateAccessControlApplicationSecretRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the Quick Sight account. |
| `ApplicationId` | string | uri | yes | length 1..512; pattern `^[\w\-]+$` | The ID of the access control application. |
| `Description` | string | body | no | length 1..256; pattern `^[A-Za-z0-9 _.,!?\-]*$` | A description of the client secret, for example `rotation-june-2026`. If you don't provide a description, the client secret has no description. |
| `ClientSecretConfiguration` | [ClientSecretConfiguration](shapes-4.md#clientsecretconfiguration) | body | yes |  | The source of the client secret, which is your IdP, and the Amazon Web Services Secrets Manager ARNs of the secret. |

Response (`CreateAccessControlApplicationSecretResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Status` | integer | status code |  | The HTTP status of the request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `ClientSecretId` | string | body | length 1..512; pattern `^[\w\-]+$` | The ID of the client secret. |
| `CreatedAt` | timestamp | body |  | The time when the client secret was created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `CreateAccountCustomization`

- Creates Amazon Quick Sight customizations. Currently, you can add a custom default theme by using the `CreateAccountCustomization` or `UpdateAccountCustomization` API operation. To further customize Amazon Quick Sight by removing Amazon Quick Sight sample assets and videos for all new users, see [Customizing Quick Sight](https://docs.aws.amazon.com/quicksight/latest/user/customizing-quicksight.html) in the Amazon Quick Sight User Guide.<br>You can create customizations for your Amazon Web Services account or, if you specify a namespace, for a Quick Sight namespace instead. Customizations that apply to a namespace always override customizations that apply to an Amazon Web Services account. To find out which customizations apply, use the `DescribeAccountCustomization` API operation.<br>Before you use the `CreateAccountCustomization` API operation to add a theme as the namespace default, make sure that you first share the theme with the namespace. If you don't share it with the namespace, the theme isn't visible to your users even if you make it the default theme. To check if the theme is shared, view the current permissions by using the `[DescribeThemePermissions](https://docs.aws.amazon.com/quicksight/latest/APIReference/API_DescribeThemePermissions.html)` API operation. To share the theme, grant permissions by using the `[UpdateThemePermissions](https://docs.aws.amazon.com/quicksight/latest/APIReference/API_UpdateThemePermissions.html)` API operation.
- HTTP: `POST /accounts/{AwsAccountId}/customizations` (success 200)
- CLI: `aws quicksight create-account-customization`
- boto3: `create_account_customization` (client `quicksight`)
- IAM actions: `quicksight:CreateAccountCustomization`, `quicksight:TagResource`

Request (`CreateAccountCustomizationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID for the Amazon Web Services account that you want to customize Quick Sight for. |
| `Namespace` | string | query `namespace` | no | length 0..64; pattern `^[a-zA-Z0-9._-]*$` | The Quick Sight namespace that you want to add customizations to. |
| `AccountCustomization` | [AccountCustomization](shapes-1.md#accountcustomization) | body | yes |  | The Quick Sight customizations you're adding. You can add these to an Amazon Web Services account and a QuickSight namespace.<br>For example, you can add a default theme by setting `AccountCustomization` to the midnight theme: `"AccountCustomization": { "DefaultTheme": "arn:aws:quicksight::aws:theme/MIDNIGHT" }`. Or, you can add a custom theme by specifying `"AccountCustomization": { "DefaultTheme": "arn:aws:quicksight:us-west-2:111122223333:theme/bdb844d0-0fe9-4d9d-b520-0fe602d93639" }`. |
| `Tags` | list<[Tag](shapes-8.md#tag)> | body | no | length 1..200 | A list of the tags that you want to attach to this resource. |

Response (`CreateAccountCustomizationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body |  | The Amazon Resource Name (ARN) for the customization that you created for this Amazon Web Services account. |
| `AwsAccountId` | string | body | length 12..12; pattern `^[0-9]{12}$` | The ID for the Amazon Web Services account that you want to customize Quick Sight for. |
| `Namespace` | string | body | length 0..64; pattern `^[a-zA-Z0-9._-]*$` | The namespace associated with the customization you're creating. |
| `AccountCustomization` | [AccountCustomization](shapes-1.md#accountcustomization) | body |  | The Quick Sight customizations you're adding. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceExistsException`](shapes-6.md#resourceexistsexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ResourceUnavailableException`](shapes-6.md#resourceunavailableexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `CreateAccountSubscription`

- Creates an Amazon Quick Sight account, or subscribes to Amazon Quick Sight Q.<br>The Amazon Web Services Region for the account is derived from what is configured in the CLI or SDK.<br>Before you use this operation, make sure that you can connect to an existing Amazon Web Services account. If you don't have an Amazon Web Services account, see [Sign up for Amazon Web Services](https://docs.aws.amazon.com/quicksight/latest/user/setting-up-aws-sign-up.html) in the Amazon Quick Sight User Guide. The person who signs up for Amazon Quick Sight needs to have the correct Identity and Access Management (IAM) permissions. For more information, see [IAM Policy Examples for Amazon Quick Sight](https://docs.aws.amazon.com/quicksight/latest/user/iam-policy-examples.html) in the Amazon Quick Sight User Guide.<br>If your IAM policy includes both the `Subscribe` and `CreateAccountSubscription` actions, make sure that both actions are set to `Allow`. If either action is set to `Deny`, the `Deny` action prevails and your API call fails.<br>You can't pass an existing IAM role to access other Amazon Web Services services using this API operation. To pass your existing IAM role to Amazon Quick Sight, see [Passing IAM roles to Amazon Quick Sight](https://docs.aws.amazon.com/quicksight/latest/user/security_iam_service-with-iam.html#security-create-iam-role) in the Amazon Quick Sight User Guide.<br>You can't set default resource access on the new account from the Amazon Quick Sight API. Instead, add default resource access from the Amazon Quick Sight console. For more information about setting default resource access to Amazon Web Services services, see [Setting default resource access to Amazon Web Services services](https://docs.aws.amazon.com/quicksight/latest/user/scoping-policies-defaults.html) in the Amazon Quick Sight User Guide.
- HTTP: `POST /account/{AwsAccountId}` (success 200)
- CLI: `aws quicksight create-account-subscription`
- boto3: `create_account_subscription` (client `quicksight`)
- IAM actions: `quicksight:CreateAccountSubscription`, `quicksight:Subscribe`, `quicksight:TagResource`

Request (`CreateAccountSubscriptionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Edition` | [Edition](shapes-3.md#edition) | body | no |  | The edition of Amazon Quick Sight that you want your account to have. Currently, you can choose from `ENTERPRISE` or `ENTERPRISE_AND_Q`.<br>If you choose `ENTERPRISE_AND_Q`, the following parameters are required:<br>- `FirstName`<br>- `LastName`<br>- `EmailAddress`<br>- `ContactNumber` |
| `AuthenticationMethod` | [AuthenticationMethodOption](shapes-1.md#authenticationmethodoption) | body | yes |  | The method that you want to use to authenticate your Quick Sight account.<br>If you choose `ACTIVE_DIRECTORY`, provide an `ActiveDirectoryName` and an `AdminGroup` associated with your Active Directory.<br>If you choose `IAM_IDENTITY_CENTER`, provide an `AdminGroup` associated with your IAM Identity Center account. |
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The Amazon Web Services account ID of the account that you're using to create your Quick Sight account. |
| `AccountName` | string | body | yes | length 1..62; pattern `^(?!D-\|d-)([\da-zA-Z]+)([-]*[\da-zA-Z])*$` | The name of your Amazon Quick Sight account. This name is unique over all of Amazon Web Services, and it appears only when users sign in. You can't change `AccountName` value after the Amazon Quick Sight account is created. |
| `NotificationEmail` | string | body | yes |  | The email address that you want Quick Sight to send notifications to regarding your Quick Sight account or Quick Sight subscription. |
| `ActiveDirectoryName` | string | body | no |  | The name of your Active Directory. This field is required if `ACTIVE_DIRECTORY` is the selected authentication method of the new Quick Sight account. |
| `Realm` | string | body | no |  | The realm of the Active Directory that is associated with your Quick Sight account. This field is required if `ACTIVE_DIRECTORY` is the selected authentication method of the new Quick Sight account. |
| `DirectoryId` | string | body | no |  | The ID of the Active Directory that is associated with your Quick Sight account. |
| `AdminGroup` | list<string> | body | no |  | The admin group associated with your Active Directory or IAM Identity Center account. Either this field or the `AdminProGroup` field is required if `ACTIVE_DIRECTORY` or `IAM_IDENTITY_CENTER` is the selected authentication method of the new Quick Sight account.<br>For more information about using IAM Identity Center in Amazon Quick Sight, see [Using IAM Identity Center with Amazon Quick Sight Enterprise Edition](https://docs.aws.amazon.com/quicksight/latest/user/sec-identity-management-identity-center.html) in the Amazon Quick Sight User Guide. For more information about using Active Directory in Amazon Quick Sight, see [Using Active Directory with Amazon Quick Sight Enterprise Edition](https://docs.aws.amazon.com/quicksight/latest/user/aws-directory-service.html) in the Amazon Quick Sight User Guide. |
| `AuthorGroup` | list<string> | body | no |  | The author group associated with your Active Directory or IAM Identity Center account.<br>For more information about using IAM Identity Center in Amazon Quick Sight, see [Using IAM Identity Center with Amazon Quick Sight Enterprise Edition](https://docs.aws.amazon.com/quicksight/latest/user/sec-identity-management-identity-center.html) in the Amazon Quick Sight User Guide. For more information about using Active Directory in Amazon Quick Sight, see [Using Active Directory with Amazon Quick Sight Enterprise Edition](https://docs.aws.amazon.com/quicksight/latest/user/aws-directory-service.html) in the Amazon Quick Sight User Guide. |
| `ReaderGroup` | list<string> | body | no |  | The reader group associated with your Active Directory or IAM Identity Center account.<br>For more information about using IAM Identity Center in Amazon Quick Sight, see [Using IAM Identity Center with Amazon Quick Sight Enterprise Edition](https://docs.aws.amazon.com/quicksight/latest/user/sec-identity-management-identity-center.html) in the Amazon Quick Sight User Guide. For more information about using Active Directory in Amazon Quick Sight, see [Using Active Directory with Amazon Quick Sight Enterprise Edition](https://docs.aws.amazon.com/quicksight/latest/user/aws-directory-service.html) in the Amazon Quick Sight User Guide. |
| `AdminProGroup` | list<string> | body | no |  | The admin pro group associated with your Active Directory or IAM Identity Center account. Either this field or the `AdminGroup` field is required if `ACTIVE_DIRECTORY` or `IAM_IDENTITY_CENTER` is the selected authentication method of the new Quick Sight account.<br>For more information about using IAM Identity Center in Amazon Quick Sight, see [Using IAM Identity Center with Amazon Quick Sight Enterprise Edition](https://docs.aws.amazon.com/quicksight/latest/user/sec-identity-management-identity-center.html) in the Amazon Quick Sight User Guide. For more information about using Active Directory in Amazon Quick Sight, see [Using Active Directory with Amazon Quick Sight Enterprise Edition](https://docs.aws.amazon.com/quicksight/latest/user/aws-directory-service.html) in the Amazon Quick Sight User Guide. |
| `AuthorProGroup` | list<string> | body | no |  | The author pro group associated with your Active Directory or IAM Identity Center account.<br>For more information about using IAM Identity Center in Amazon Quick Sight, see [Using IAM Identity Center with Amazon Quick Sight Enterprise Edition](https://docs.aws.amazon.com/quicksight/latest/user/sec-identity-management-identity-center.html) in the Amazon Quick Sight User Guide. For more information about using Active Directory in Amazon Quick Sight, see [Using Active Directory with Amazon Quick Sight Enterprise Edition](https://docs.aws.amazon.com/quicksight/latest/user/aws-directory-service.html) in the Amazon Quick Sight User Guide. |
| `ReaderProGroup` | list<string> | body | no |  | The reader pro group associated with your Active Directory or IAM Identity Center account.<br>For more information about using IAM Identity Center in Amazon Quick Sight, see [Using IAM Identity Center with Amazon Quick Sight Enterprise Edition](https://docs.aws.amazon.com/quicksight/latest/user/sec-identity-management-identity-center.html) in the Amazon Quick Sight User Guide. For more information about using Active Directory in Amazon Quick Sight, see [Using Active Directory with Amazon Quick Sight Enterprise Edition](https://docs.aws.amazon.com/quicksight/latest/user/aws-directory-service.html) in the Amazon Quick Sight User Guide. |
| `FirstName` | string | body | no |  | The first name of the author of the Amazon Quick Sight account to use for future communications. This field is required if `ENTERPPRISE_AND_Q` is the selected edition of the new Amazon Quick Sight account. |
| `LastName` | string | body | no |  | The last name of the author of the Amazon Quick Sight account to use for future communications. This field is required if `ENTERPPRISE_AND_Q` is the selected edition of the new Amazon Quick Sight account. |
| `EmailAddress` | string | body | no |  | The email address of the author of the Amazon Quick Sight account to use for future communications. This field is required if `ENTERPPRISE_AND_Q` is the selected edition of the new Amazon Quick Sight account. |
| `ContactNumber` | string | body | no |  | A 10-digit phone number for the author of the Amazon Quick Sight account to use for future communications. This field is required if `ENTERPPRISE_AND_Q` is the selected edition of the new Amazon Quick Sight account. |
| `IAMIdentityCenterInstanceArn` | string | body | no |  | The Amazon Resource Name (ARN) for the IAM Identity Center instance. |

Response (`CreateAccountSubscriptionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `SignupResponse` | [SignupResponse](shapes-7.md#signupresponse) | body |  | A `SignupResponse` object that returns information about a newly created Quick Sight account. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`PreconditionNotMetException`](shapes-6.md#preconditionnotmetexception), [`ResourceExistsException`](shapes-6.md#resourceexistsexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ResourceUnavailableException`](shapes-6.md#resourceunavailableexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `CreateActionConnector`

- Creates an action connector that enables Amazon Quick Sight to connect to external services and perform actions. Action connectors support various authentication methods and can be configured with specific actions from supported connector types like Amazon S3, Salesforce, JIRA.
- HTTP: `POST /accounts/{AwsAccountId}/action-connectors` (success 200)
- CLI: `aws quicksight create-action-connector`
- boto3: `create_action_connector` (client `quicksight`)
- IAM actions: `quicksight:CreateActionConnector`, `quicksight:TagResource`, `iam:PassRole`
- Idempotent

Request (`CreateActionConnectorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The Amazon Web Services account ID associated with the action connector. |
| `ActionConnectorId` | string | body | yes | length 1..512; pattern `^[\w\-]+$` | A unique identifier for the action connector. This ID must be unique within the Amazon Web Services account. The `ActionConnectorId` must not start with the prefix `quicksuite-` |
| `Name` | string | body | yes | length 1..255; pattern `^[A-Za-z0-9](?:[\w- ]*[A-Za-z0-9])?$`; sensitive | A descriptive name for the action connector. |
| `Type` | [ActionConnectorType](shapes-1.md#actionconnectortype) | body | yes |  | The type of action connector. |
| `AuthenticationConfig` | [AuthConfig](shapes-5.md#authconfig) | body | yes |  | The authentication configuration for connecting to the external service. This includes the authentication type, base URL, and authentication metadata such as client credentials or API keys. |
| `Description` | string | body | no | length 1..2048; pattern `^[A-Za-z0-9 _.,!?-]*$`; sensitive | An optional description of the action connector. |
| `Permissions` | list<[ResourcePermission](shapes-6.md#resourcepermission)> | body | no | length 1..64 | The permissions configuration that defines which users, groups, or namespaces can access this action connector and what operations they can perform. |
| `VpcConnectionArn` | string | body | no |  | The ARN of the VPC connection to use for secure connectivity to the external service. |
| `Tags` | list<[Tag](shapes-8.md#tag)> | body | no | length 1..200 | A list of tags to apply to the action connector for resource management and organization. |

Response (`CreateActionConnectorResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body |  | The Amazon Resource Name (ARN) of the created action connector. |
| `CreationStatus` | [ResourceStatus](shapes-6.md#resourcestatus) | body |  | The creation status of the action connector. |
| `ActionConnectorId` | string | body |  | The unique identifier of the created action connector. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status code of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceExistsException`](shapes-6.md#resourceexistsexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `CreateAgent`

- Creates an agent in Amazon QuickSight.
- HTTP: `POST /accounts/{AwsAccountId}/agents` (success 200)
- CLI: `aws quicksight create-agent`
- boto3: `create_agent` (client `quicksight`)
- IAM actions: `quicksight:CreateAgent`, `quicksight:TagResource`

Request (`CreateAgentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Spaces` | list<string> | body | no | length 0..10 | The Amazon Resource Names (ARNs) of the spaces to attach to the agent. |
| `ActionConnectors` | list<string> | body | no | length 0..10 | The Amazon Resource Names (ARNs) of the action connectors to attach to the agent. |
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the agent. |
| `AgentId` | string | body | yes | length 1..256; pattern `^[0-9a-zA-Z-_.+]+$` | A unique identifier for the agent. |
| `Name` | string | body | yes | length 1..50; pattern `^(?!\s*$).+$` | The name of the agent. |
| `Description` | string | body | no | length 0..1000; pattern `^\P{C}*$` | A description of the agent. |
| `IconId` | string | body | no | length 1..200 | The icon identifier for the agent. |
| `StarterPrompts` | list<string> | body | no | length 0..3; sensitive | A list of starter prompts that are displayed to users when they begin interacting with the agent. |
| `WelcomeMessage` | string | body | no | length 0..300; sensitive | The welcome message that is displayed when a user starts a conversation with the agent. |
| `AgentLifecycle` | [AgentLifecycle](shapes-1.md#agentlifecycle) | body | no |  | The lifecycle state of the agent. Valid values are `PREVIEW` and `PUBLISHED`. |
| `CustomPromptInput` | [CustomPromptInput](shapes-13.md#custompromptinput) | body | no | sensitive | The custom prompt configuration for the agent. |

Response (`CreateAgentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body | length 0..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the agent. |
| `AgentId` | string | body | length 1..256; pattern `^[0-9a-zA-Z-_.+]+$` | The unique identifier for the agent. |
| `AgentStatus` | [AgentStatus](shapes-1.md#agentstatus) | body |  | The status of the agent. |
| `AgentName` | string | body | length 1..50; pattern `^(?!\s*$).+$` | The name of the agent. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`PreconditionNotMetException`](shapes-6.md#preconditionnotmetexception), [`ResourceExistsException`](shapes-6.md#resourceexistsexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `CreateAnalysis`

- Creates an analysis in Amazon Quick Sight. Analyses can be created either from a template or from an `AnalysisDefinition`.
- HTTP: `POST /accounts/{AwsAccountId}/analyses/{AnalysisId}` (success 200)
- CLI: `aws quicksight create-analysis`
- boto3: `create_analysis` (client `quicksight`)
- IAM actions: `quicksight:CreateAnalysis`, `quicksight:CreateFolderMembership`, `quicksight:DescribeTemplate`, `quicksight:DescribeTheme`, `quicksight:PassDataSet`, `quicksight:PassTopic`, `quicksight:TagResource`

Request (`CreateAnalysisRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account where you are creating an analysis. |
| `AnalysisId` | string | uri | yes | length 1..512; pattern `^[\w\-]+$` | The ID for the analysis that you're creating. This ID displays in the URL of the analysis. |
| `Name` | string | body | yes | length 1..2048 | A descriptive name for the analysis that you're creating. This name displays for the analysis in the Amazon Quick Sight console. |
| `Parameters` | [Parameters](shapes-8.md#parameters) | body | no |  | The parameter names and override values that you want to use. An analysis can have any parameter type, and some parameters might accept multiple values. |
| `Permissions` | list<[ResourcePermission](shapes-6.md#resourcepermission)> | body | no | length 1..64 | A structure that describes the principals and the resource-level permissions on an analysis. You can use the `Permissions` structure to grant permissions by providing a list of Identity and Access Management (IAM) action information for each principal listed by Amazon Resource Name (ARN).<br>To specify no permissions, omit `Permissions`. |
| `SourceEntity` | [AnalysisSourceEntity](shapes-9.md#analysissourceentity) | body | no |  | A source entity to use for the analysis that you're creating. This metadata structure contains details that describe a source template and one or more datasets or topics.<br>Either a `SourceEntity` or a `Definition` must be provided in order for the request to be valid. |
| `ThemeArn` | string | body | no |  | The ARN for the theme to apply to the analysis that you're creating. To see the theme in the Amazon Quick Sight console, make sure that you have access to it. |
| `Tags` | list<[Tag](shapes-8.md#tag)> | body | no | length 1..200 | Contains a map of the key-value pairs for the resource tag or tags assigned to the analysis. |
| `Definition` | [AnalysisDefinition](shapes-13.md#analysisdefinition) | body | no |  | The definition of an analysis.<br>A definition is the data model of all features in a Dashboard, Template, or Analysis.<br>Either a `SourceEntity` or a `Definition` must be provided in order for the request to be valid. |
| `ValidationStrategy` | [ValidationStrategy](shapes-10.md#validationstrategy) | body | no |  | The option to relax the validation needed to create an analysis with definition objects. This skips the validation step for specific errors. |
| `FolderArns` | list<string> | body | no | length 0..1 | When you create the analysis, Amazon Quick Sight adds the analysis to these folders. |

Response (`CreateAnalysisResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body |  | The ARN for the analysis. |
| `AnalysisId` | string | body | length 1..512; pattern `^[\w\-]+$` | The ID of the analysis. |
| `CreationStatus` | [ResourceStatus](shapes-6.md#resourcestatus) | body |  | The status of the creation of the analysis. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`ResourceExistsException`](shapes-6.md#resourceexistsexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `CreateApprovalPolicy`

- Creates an approval policy in Quick Sight.
- HTTP: `POST /governance/approvalworkflows/policies` (success 200)
- CLI: `aws quicksight create-approval-policy`
- boto3: `create_approval_policy` (client `quicksight`)
- IAM actions: `quicksight:CreateApprovalPolicy`

Request (`CreateApprovalPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `PolicyId` | string | body | yes | length 1..64; pattern `^[a-zA-Z0-9\-_]+$` | The unique identifier to assign to the approval policy. You cannot change this value after you create the policy. |
| `Name` | string | body | yes | length 1..256 | The name of the approval policy. |
| `Description` | string | body | no | length 0..1024 | A description of the approval policy. |
| `Actions` | list<[GovernedAction](shapes-4.md#governedaction)> | body | yes | length 1..10 | The list of governed actions that trigger the approval workflow. |
| `AssetTypes` | list<[AssetType](shapes-1.md#assettype)> | body | yes | length 1.. | The list of asset types that the approval policy applies to. |
| `ApplicableTo` | [ApplicableTo](shapes-1.md#applicableto) | body | yes |  | The scoping configuration that determines who the approval policy applies to. |
| `ApprovalGroups` | list<string> | body | yes | length 1.. | The list of group ARNs whose members can approve requests. |

Response (`CreateApprovalPolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Policy` | [ApprovalPolicy](shapes-4.md#approvalpolicy) | body |  | The approval policy that was created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `CreateBrand`

- Creates an Quick Sight brand.
- HTTP: `POST /accounts/{AwsAccountId}/brands/{BrandId}` (success 200)
- CLI: `aws quicksight create-brand`
- boto3: `create_brand` (client `quicksight`)
- IAM actions: `quicksight:CreateBrand`, `quicksight:TagResource`

Request (`CreateBrandRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that owns the brand. |
| `BrandId` | string | uri | yes | length 1..512; pattern `^[\w\-]+$` | The ID of the Quick brand. |
| `BrandDefinition` | [BrandDefinition](shapes-5.md#branddefinition) | body | no |  | The definition of the brand. |
| `Tags` | list<[Tag](shapes-8.md#tag)> | body | no | length 1..200 | A map of the key-value pairs that are assigned to the brand. |

Response (`CreateBrandResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `BrandDetail` | [BrandDetail](shapes-5.md#branddetail) | body |  | The details of the brand. |
| `BrandDefinition` | [BrandDefinition](shapes-5.md#branddefinition) | body |  | The definition of the brand. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalServerException`](shapes-5.md#internalserverexception), [`InvalidRequestException`](shapes-5.md#invalidrequestexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `CreateCustomPermissions`

- Creates a custom permissions profile.
- HTTP: `POST /accounts/{AwsAccountId}/custom-permissions` (success 200)
- CLI: `aws quicksight create-custom-permissions`
- boto3: `create_custom_permissions` (client `quicksight`)
- IAM actions: `quicksight:CreateCustomPermissions`, `quicksight:TagResource`

Request (`CreateCustomPermissionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that you want to create the custom permissions profile in. |
| `CustomPermissionsName` | string | body | yes | length 1..64; pattern `^[a-zA-Z0-9+=,.@_-]+$` | The name of the custom permissions profile that you want to create. |
| `Capabilities` | [Capabilities](shapes-2.md#capabilities) | body | no |  | A set of actions to include in the custom permissions profile. |
| `Governance` | [Governance](shapes-4.md#governance) | body | no |  | The governance configuration for the custom permissions profile. When governance controls are defined for a category, any capabilities in that category not explicitly set to `ALLOW` in `Capabilities` are denied. Even newly added capabilities in the category are implicitly disabled when Amazon Quick releases them. |
| `Tags` | list<[Tag](shapes-8.md#tag)> | body | no | length 1..200 | The tags to associate with the custom permissions profile. |

Response (`CreateCustomPermissionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Status` | integer | body | model default `0` | The HTTP status of the request. |
| `Arn` | string | body |  | The Amazon Resource Name (ARN) of the custom permissions profile. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`PreconditionNotMetException`](shapes-6.md#preconditionnotmetexception), [`ResourceExistsException`](shapes-6.md#resourceexistsexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ResourceUnavailableException`](shapes-6.md#resourceunavailableexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `CreateDashboard`

- Creates a dashboard from either a template or directly with a `DashboardDefinition`. To first create a template, see the `[CreateTemplate](https://docs.aws.amazon.com/quicksight/latest/APIReference/API_CreateTemplate.html)` API operation.<br>A dashboard is an entity in Amazon Quick Sight that identifies Amazon Quick Sight reports, created from analyses. You can share Amazon Quick Sight dashboards. With the right permissions, you can create scheduled email reports from them. If you have the correct permissions, you can create a dashboard from a template that exists in a different Amazon Web Services account.
- HTTP: `POST /accounts/{AwsAccountId}/dashboards/{DashboardId}` (success 200)
- CLI: `aws quicksight create-dashboard`
- boto3: `create_dashboard` (client `quicksight`)
- IAM actions: `quicksight:CreateDashboard`, `quicksight:CreateFolderMembership`, `quicksight:DescribeTemplate`, `quicksight:DescribeTheme`, `quicksight:PassDataSet`, `quicksight:PassTopic`, `quicksight:TagResource`

Request (`CreateDashboardRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account where you want to create the dashboard. |
| `DashboardId` | string | uri | yes | length 1..512; pattern `^[\w\-]+$` | The ID for the dashboard, also added to the IAM policy. |
| `Name` | string | body | yes | length 1..2048 | The display name of the dashboard. |
| `Parameters` | [Parameters](shapes-8.md#parameters) | body | no |  | The parameters for the creation of the dashboard, which you want to use to override the default settings. A dashboard can have any type of parameters, and some parameters might accept multiple values. |
| `Permissions` | list<[ResourcePermission](shapes-6.md#resourcepermission)> | body | no | length 1..64 | A structure that contains the permissions of the dashboard. You can use this structure for granting permissions by providing a list of IAM action information for each principal ARN.<br>To specify no permissions, omit the permissions list. |
| `SourceEntity` | [DashboardSourceEntity](shapes-9.md#dashboardsourceentity) | body | no |  | The entity that you are using as a source when you create the dashboard. In `SourceEntity`, you specify the type of object you're using as source. You can only create a dashboard from a template, so you use a `SourceTemplate` entity. If you need to create a dashboard from an analysis, first convert the analysis to a template by using the `[CreateTemplate](https://docs.aws.amazon.com/quicksight/latest/APIReference/API_CreateTemplate.html)` API operation. For `SourceTemplate`, specify the Amazon Resource Name (ARN) of the source template. The `SourceTemplate`ARN can contain any Amazon Web Services account and any Amazon Quick Sight-supported Amazon Web Services Region.<br>Use the `DataSetReferences` entity within `SourceTemplate` to list the replacement datasets for the placeholders listed in the original. The schema in each dataset must match its placeholder. Use the `TopicReferences` entity to list the replacement topics for the topic placeholders listed in the original. The schema in each topic must match its placeholder.<br>Either a `SourceEntity` or a `Definition` must be provided in order for the request to be valid. |
| `Tags` | list<[Tag](shapes-8.md#tag)> | body | no | length 1..200 | Contains a map of the key-value pairs for the resource tag or tags assigned to the dashboard. |
| `VersionDescription` | string | body | no | length 1..512 | A description for the first version of the dashboard being created. |
| `DashboardPublishOptions` | [DashboardPublishOptions](shapes-12.md#dashboardpublishoptions) | body | no |  | Options for publishing the dashboard when you create it:<br>- `AvailabilityStatus` for `AdHocFilteringOption` - This status can be either `ENABLED` or `DISABLED`. When this is set to `DISABLED`, Amazon Quick Sight disables the left filter pane on the published dashboard, which can be used for ad hoc (one-time) filtering. This option is `ENABLED` by default.<br>- `AvailabilityStatus` for `ExportToCSVOption` - This status can be either `ENABLED` or `DISABLED`. The visual option to export data to .CSV format isn't enabled when this is set to `DISABLED`. This option is `ENABLED` by default.<br>- `VisibilityState` for `SheetControlsOption` - This visibility state can be either `COLLAPSED` or `EXPANDED`. This option is `COLLAPSED` by default.<br>- `AvailabilityStatus` for `QuickSuiteActionsOption` - This status can be either `ENABLED` or `DISABLED`. Features related to Actions in Amazon Quick Suite on dashboards are disabled when this is set to `DISABLED`. This option is `DISABLED` by default.<br>- `AvailabilityStatus` for `ExecutiveSummaryOption` - This status can be either `ENABLED` or `DISABLED`. The option to build an executive summary is disabled when this is set to `DISABLED`. This option is `ENABLED` by default.<br>- `AvailabilityStatus` for `DataStoriesSharingOption` - This status can be either `ENABLED` or `DISABLED`. The option to share a data story is disabled when this is set to `DISABLED`. This option is `ENABLED` by default. |
| `ThemeArn` | string | body | no |  | The Amazon Resource Name (ARN) of the theme that is being used for this dashboard. If you add a value for this field, it overrides the value that is used in the source entity. The theme ARN must exist in the same Amazon Web Services account where you create the dashboard. |
| `Definition` | [DashboardVersionDefinition](shapes-13.md#dashboardversiondefinition) | body | no |  | The definition of a dashboard.<br>A definition is the data model of all features in a Dashboard, Template, or Analysis.<br>Either a `SourceEntity` or a `Definition` must be provided in order for the request to be valid. |
| `ValidationStrategy` | [ValidationStrategy](shapes-10.md#validationstrategy) | body | no |  | The option to relax the validation needed to create a dashboard with definition objects. This option skips the validation step for specific errors. |
| `FolderArns` | list<string> | body | no | length 0..1 | When you create the dashboard, Amazon Quick Sight adds the dashboard to these folders. |
| `LinkSharingConfiguration` | [LinkSharingConfiguration](shapes-6.md#linksharingconfiguration) | body | no |  | A structure that contains the permissions of a shareable link to the dashboard. |
| `LinkEntities` | list<string> | body | no | length 0..5 | A list of analysis Amazon Resource Names (ARNs) to be linked to the dashboard. |

Response (`CreateDashboardResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body |  | The ARN of the dashboard. |
| `VersionArn` | string | body |  | The ARN of the dashboard, including the version number of the first version that is created. |
| `DashboardId` | string | body | length 1..512; pattern `^[\w\-]+$` | The ID for the dashboard. |
| `CreationStatus` | [ResourceStatus](shapes-6.md#resourcestatus) | body |  | The status of the dashboard creation request. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`ResourceExistsException`](shapes-6.md#resourceexistsexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `CreateDataSet`

- Creates a dataset.
- HTTP: `POST /accounts/{AwsAccountId}/data-sets` (success 200)
- CLI: `aws quicksight create-data-set`
- boto3: `create_data_set` (client `quicksight`)
- IAM actions: `quicksight:CreateDataSet`, `quicksight:CreateFolderMembership`, `quicksight:PassDataSet`, `quicksight:PassDataSource`, `quicksight:TagResource`

Request (`CreateDataSetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The Amazon Web Services account ID. |
| `DataSetId` | string | body | yes |  | An ID for the dataset that you want to create. This ID is unique per Amazon Web Services Region for each Amazon Web Services account. |
| `Name` | string | body | yes | length 1..128 | The display name for the dataset. |
| `PhysicalTableMap` | map<string, [PhysicalTable](shapes-9.md#physicaltable)> | body | yes | length 0..32 | Declares the physical tables that are available in the underlying data sources. |
| `LogicalTableMap` | map<string, [LogicalTable](shapes-9.md#logicaltable)> | body | no | length 1..64; deprecated: Only used in the legacy data preparation experience. | Configures the combination and transformation of the data from the physical tables. This parameter is used with the legacy data preparation experience. |
| `ImportMode` | [DataSetImportMode](shapes-3.md#datasetimportmode) | body | yes |  | Indicates whether you want to import the data into SPICE. |
| `ColumnGroups` | list<[ColumnGroup](shapes-4.md#columngroup)> | body | no | length 1..8 | Groupings of columns that work together in certain Amazon Quick Sight features. Currently, only geospatial hierarchy is supported. |
| `FieldFolders` | map<string, [FieldFolder](shapes-3.md#fieldfolder)> | body | no |  | The folder that contains fields and nested subfolders for your dataset. |
| `Permissions` | list<[ResourcePermission](shapes-6.md#resourcepermission)> | body | no | length 1..64 | A list of resource permissions on the dataset. |
| `RowLevelPermissionDataSet` | [RowLevelPermissionDataSet](shapes-8.md#rowlevelpermissiondataset) | body | no | deprecated: Only used in the legacy data preparation experience. | The row-level security configuration for the data that you want to create. This parameter is used with the legacy data preparation experience. |
| `RowLevelPermissionTagConfiguration` | [RowLevelPermissionTagConfiguration](shapes-8.md#rowlevelpermissiontagconfiguration) | body | no | deprecated: Only used in the legacy data preparation experience. | The configuration of tags on a dataset to set row-level security. Row-level security tags are currently supported for anonymous embedding only. This parameter is used with the legacy data preparation experience. |
| `ColumnLevelPermissionRules` | list<[ColumnLevelPermissionRule](shapes-2.md#columnlevelpermissionrule)> | body | no | length 1.. | A set of one or more definitions of a `[ColumnLevelPermissionRule](https://docs.aws.amazon.com/quicksight/latest/APIReference/API_ColumnLevelPermissionRule.html)`. |
| `Tags` | list<[Tag](shapes-8.md#tag)> | body | no | length 1..200 | Contains a map of the key-value pairs for the resource tag or tags assigned to the dataset. |
| `DataSetUsageConfiguration` | [DataSetUsageConfiguration](shapes-3.md#datasetusageconfiguration) | body | no |  |  |
| `DatasetParameters` | list<[DatasetParameter](shapes-8.md#datasetparameter)> | body | no | length 1..32 | The parameter declarations of the dataset. |
| `FolderArns` | list<string> | body | no | length 0..1 | When you create the dataset, Amazon Quick Sight adds the dataset to these folders. |
| `PerformanceConfiguration` | [PerformanceConfiguration](shapes-9.md#performanceconfiguration) | body | no |  | The configuration for the performance optimization of the dataset that contains a `UniqueKey` configuration. |
| `UseAs` | [DataSetUseAs](shapes-3.md#datasetuseas) | body | no |  | The usage of the dataset. `RLS_RULES` must be specified for RLS permission datasets. |
| `DataPrepConfiguration` | [DataPrepConfiguration](shapes-10.md#dataprepconfiguration) | body | no |  | The data preparation configuration for the dataset. This configuration defines the source tables, transformation steps, and destination tables used to prepare the data. Required when using the new data preparation experience. |
| `SemanticModelConfiguration` | [SemanticModelConfiguration](shapes-9.md#semanticmodelconfiguration) | body | no |  | The semantic model configuration for the dataset. This configuration defines how the prepared data is structured for an analysis, including table mappings and row-level security configurations. Required when using the new data preparation experience. |
| `UnmaterializedCalculatedColumns` | list<[UnmaterializedCalculatedColumn](shapes-9.md#unmaterializedcalculatedcolumn)> | body | no | length 0..512 | A list of unmaterialized calculated columns for the dataset. These columns are computed at analysis time and are not stored in the prepared data. You can only use this with the new data preparation experience. |

Response (`CreateDataSetResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body |  | The Amazon Resource Name (ARN) of the dataset. |
| `DataSetId` | string | body |  | The ID for the dataset that you want to create. This ID is unique per Amazon Web Services Region for each Amazon Web Services account. |
| `IngestionArn` | string | body |  | The ARN for the ingestion, which is triggered as a result of dataset creation if the import mode is SPICE. |
| `IngestionId` | string | body |  | The ID of the ingestion, which is triggered as a result of dataset creation if the import mode is SPICE. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidDataSetParameterValueException`](shapes-5.md#invaliddatasetparametervalueexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`ResourceExistsException`](shapes-6.md#resourceexistsexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `CreateDataSource`

- Creates a data source.
- HTTP: `POST /accounts/{AwsAccountId}/data-sources` (success 200)
- CLI: `aws quicksight create-data-source`
- boto3: `create_data_source` (client `quicksight`)
- IAM actions: `quicksight:CreateDataSource`, `quicksight:CreateFolderMembership`, `quicksight:TagResource`, `iam:PassRole`

Request (`CreateDataSourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The Amazon Web Services account ID. |
| `DataSourceId` | string | body | yes |  | An ID for the data source. This ID is unique per Amazon Web Services Region for each Amazon Web Services account. |
| `Name` | string | body | yes | length 1..128 | A display name for the data source. |
| `Type` | [DataSourceType](shapes-3.md#datasourcetype) | body | yes |  | The type of the data source. To return a list of all data sources, use `ListDataSources`.<br>Use `AMAZON_ELASTICSEARCH` for Amazon OpenSearch Service. |
| `DataSourceParameters` | [DataSourceParameters](shapes-12.md#datasourceparameters) | body | no |  | The parameters that Amazon Quick Sight uses to connect to your underlying source. |
| `Credentials` | [DataSourceCredentials](shapes-12.md#datasourcecredentials) | body | no | sensitive | The credentials Amazon Quick Sight that uses to connect to your underlying source. Currently, only credentials based on user name and password are supported. |
| `Permissions` | list<[ResourcePermission](shapes-6.md#resourcepermission)> | body | no | length 1..64 | A list of resource permissions on the data source. |
| `VpcConnectionProperties` | [VpcConnectionProperties](shapes-12.md#vpcconnectionproperties) | body | no |  | Use this parameter only when you want Amazon Quick Sight to use a VPC connection when connecting to your underlying source. |
| `SslProperties` | [SslProperties](shapes-8.md#sslproperties) | body | no |  | Secure Socket Layer (SSL) properties that apply when Amazon Quick Sight connects to your underlying source. |
| `Tags` | list<[Tag](shapes-8.md#tag)> | body | no | length 1..200 | Contains a map of the key-value pairs for the resource tag or tags assigned to the data source. |
| `FolderArns` | list<string> | body | no | length 0..1 | When you create the data source, Amazon Quick Sight adds the data source to these folders. |

Response (`CreateDataSourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body |  | The Amazon Resource Name (ARN) of the data source. |
| `DataSourceId` | string | body |  | The ID of the data source. This ID is unique per Amazon Web Services Region for each Amazon Web Services account. |
| `CreationStatus` | [ResourceStatus](shapes-6.md#resourcestatus) | body |  | The status of creating the data source. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`CustomerManagedKeyUnavailableException`](shapes-13.md#customermanagedkeyunavailableexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`ResourceExistsException`](shapes-6.md#resourceexistsexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `CreateDlpSetting`

- Creates a data loss prevention (DLP) setting configuration for an Amazon Web Services account. A DLP setting defines the DLP provider, the enforcement behavior, and the Quick capabilities that the setting applies to.
- HTTP: `POST /accounts/{AwsAccountId}/data-loss-prevention/settings/{DlpSettingId}` (success 200)
- CLI: `aws quicksight create-dlp-setting`
- boto3: `create_dlp_setting` (client `quicksight`)
- IAM actions: `quicksight:CreateDlpSetting`, `quicksight:TagResource`

Request (`CreateDlpSettingRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account in which to create the DLP setting. |
| `DlpSettingId` | string | uri | yes | length 1..256; pattern `^[a-zA-Z0-9\-_]+$` | A unique identifier for the DLP setting. |
| `Name` | string | body | yes | length 1..255; pattern `^[A-Za-z0-9](?:[\w- &]*[A-Za-z0-9])?$` | A human-readable display name for the DLP setting. |
| `ProviderType` | [DlpProviderType](shapes-3.md#dlpprovidertype) | body | yes |  | The type of external DLP provider to use for sensitivity label classification. Currently, the only supported value is `MICROSOFT_PURVIEW`. |
| `ProviderConfig` | [ProviderConfig](shapes-6.md#providerconfig) | body | yes |  | The provider-specific configuration for the DLP integration. This is a union type structure. For this structure to be valid, only one of the attributes can be defined. |
| `ProviderOutageAction` | [DlpAction](shapes-3.md#dlpaction) | body | yes |  | The behavior to apply when the DLP provider is unreachable. Valid values are `ALLOW`, `WARN`, and `BLOCK`. |
| `Enabled` | boolean | body | yes | model default `false` | Specifies whether DLP enforcement is active for this setting. Set to `true` to enable enforcement, or `false` to disable it at time of setting creation. |
| `Tags` | list<[Tag](shapes-8.md#tag)> | body | no | length 1..200 | A list of resource tags to apply to the DLP setting. You can use tags to manage access to your Amazon Web Services resources. |

Response (`CreateDlpSettingResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body |  | The Amazon Resource Name (ARN) of the created DLP setting. |
| `DlpSettingId` | string | body | length 1..256; pattern `^[a-zA-Z0-9\-_]+$` | The ID of the created DLP setting. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidRequestException`](shapes-5.md#invalidrequestexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`ResourceExistsException`](shapes-6.md#resourceexistsexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `CreateFlow`

- Creates a new flow in the specified Amazon Web Services account. Creates both a DRAFT and PUBLISHED (auto-published) version.<br>This operation is idempotent. Supply a `ClientToken` to safely retry without creating duplicate resources.
- HTTP: `POST /accounts/{AwsAccountId}/flows` (success 200)
- CLI: `aws quicksight create-flow`
- boto3: `create_flow` (client `quicksight`)
- IAM actions: `quicksight:CreateFlow`, `quicksight:TagResource`

Request (`CreateFlowRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account where you want to create the flow. |
| `Name` | string | body | yes | length 1..128; pattern `^(?!\s+$)[^{}"\\<>]*$` | The display name for the flow. |
| `Description` | string | body | no | length 0..1024; pattern `^(?!\s+$)[^{}"\\<>]*$` | The description for the flow. |
| `FlowDefinition` | document | body | yes | sensitive | The definition of the flow, specifying the steps and configurations. This is the flow definition in Quick Flow's internal format. The format is subject to change.<br>Note:<br>Always derive or depend on the flow definition from the `DescribeFlow` operation to ensure you are working with the latest format. |
| `Permissions` | list<[Permission](shapes-5.md#permission)> | body | no |  | Initial permissions for the flow. If omitted, the flow is created without any permissions. |
| `ClientToken` | string | body | no | length 1..128 | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |

Response (`CreateFlowResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body |  | The Amazon Resource Name (ARN) of the flow. |
| `FlowId` | string | body | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier of the flow. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`ResourceExistsException`](shapes-6.md#resourceexistsexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `CreateFolder`

- Creates an empty shared folder.
- HTTP: `POST /accounts/{AwsAccountId}/folders/{FolderId}` (success 200)
- CLI: `aws quicksight create-folder`
- boto3: `create_folder` (client `quicksight`)
- IAM actions: `quicksight:CreateFolder`, `quicksight:TagResource`

Request (`CreateFolderRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID for the Amazon Web Services account where you want to create the folder. |
| `FolderId` | string | uri | yes | length 1..2048; pattern `^[\w\-]+$` | The ID of the folder. |
| `Name` | string | body | no | length 1..200 | The name of the folder. |
| `FolderType` | [FolderType](shapes-4.md#foldertype) | body | no |  | The type of folder. By default, `folderType` is `SHARED`. |
| `ParentFolderArn` | string | body | no |  | The Amazon Resource Name (ARN) for the parent folder.<br>`ParentFolderArn` can be null. An empty `parentFolderArn` creates a root-level folder. |
| `Permissions` | list<[ResourcePermission](shapes-6.md#resourcepermission)> | body | no | length 1..64 | A structure that describes the principals and the resource-level permissions of a folder.<br>To specify no permissions, omit `Permissions`. |
| `Tags` | list<[Tag](shapes-8.md#tag)> | body | no | length 1..200 | Tags for the folder. |
| `SharingModel` | [SharingModel](shapes-7.md#sharingmodel) | body | no |  | An optional parameter that determines the sharing scope of the folder. The default value for this parameter is `ACCOUNT`. |

Response (`CreateFolderResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `Arn` | string | body |  | The Amazon Resource Name (ARN) for the newly created folder. |
| `FolderId` | string | body | length 1..2048; pattern `^[\w\-]+$` | The folder ID for the newly created folder. |
| `RequestId` | string | body |  | The request ID for the newly created folder. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`ResourceExistsException`](shapes-6.md#resourceexistsexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `CreateFolderMembership`

- Adds an asset, such as a dashboard, analysis, or dataset into a folder.
- HTTP: `PUT /accounts/{AwsAccountId}/folders/{FolderId}/members/{MemberType}/{MemberId}` (success 200)
- CLI: `aws quicksight create-folder-membership`
- boto3: `create_folder_membership` (client `quicksight`)
- IAM actions: `quicksight:CreateFolderMembership`, `quicksight:UpdateAnalysisPermissions`, `quicksight:UpdateDashboardPermissions`, `quicksight:UpdateDataSetPermissions`, `quicksight:UpdateDataSourcePermissions`, `quicksight:UpdateTopicPermissions`

Request (`CreateFolderMembershipRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID for the Amazon Web Services account that contains the folder. |
| `FolderId` | string | uri | yes | length 1..2048; pattern `^[\w\-]+$` | The ID of the folder. |
| `MemberId` | string | uri | yes | length 1..2048; pattern `^[\w\-]+$` | The ID of the asset that you want to add to the folder. |
| `MemberType` | [MemberType](shapes-5.md#membertype) | uri | yes |  | The member type of the asset that you want to add to a folder. |

Response (`CreateFolderMembershipResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Status` | integer | body | model default `0` | The HTTP status of the request. |
| `FolderMember` | [FolderMember](shapes-5.md#foldermember) | body |  | Information about the member in the folder. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`ResourceExistsException`](shapes-6.md#resourceexistsexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `CreateGroup`

- Use the `CreateGroup` operation to create a group in Quick Sight. You can create up to 10,000 groups in a namespace. If you want to create more than 10,000 groups in a namespace, contact Amazon Web Services Support.<br>The permissions resource is `arn:aws:quicksight:<your-region>:<relevant-aws-account-id>:group/default/<group-name>`.<br>The response is a group object.
- HTTP: `POST /accounts/{AwsAccountId}/namespaces/{Namespace}/groups` (success 200)
- CLI: `aws quicksight create-group`
- boto3: `create_group` (client `quicksight`)
- IAM actions: `quicksight:CreateGroup`

Request (`CreateGroupRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GroupName` | string | body | yes | length 1..; pattern `^[\u0020-\u00FF]+$` | A name for the group that you want to create. |
| `Description` | string | body | no | length 1..512 | A description for the group that you want to create. |
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID for the Amazon Web Services account that the group is in. Currently, you use the ID for the Amazon Web Services account that contains your Amazon Quick Sight account. |
| `Namespace` | string | uri | yes | length 0..64; pattern `^[a-zA-Z0-9._-]*$` | The namespace that you want the group to be a part of. |

Response (`CreateGroupResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Group` | [Group](shapes-4.md#group) | body |  | The name of the group. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`PreconditionNotMetException`](shapes-6.md#preconditionnotmetexception), [`ResourceExistsException`](shapes-6.md#resourceexistsexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ResourceUnavailableException`](shapes-6.md#resourceunavailableexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `CreateGroupMembership`

- Adds an Amazon Quick Sight user to an Amazon Quick Sight group.
- HTTP: `PUT /accounts/{AwsAccountId}/namespaces/{Namespace}/groups/{GroupName}/members/{MemberName}` (success 200)
- CLI: `aws quicksight create-group-membership`
- boto3: `create_group_membership` (client `quicksight`)
- IAM actions: `quicksight:CreateGroupMembership`

Request (`CreateGroupMembershipRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MemberName` | string | uri | yes | length 1..256; pattern `^[\u0020-\u00FF]+$` | The name of the user that you want to add to the group membership. |
| `GroupName` | string | uri | yes | length 1..; pattern `^[\u0020-\u00FF]+$` | The name of the group that you want to add the user to. |
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID for the Amazon Web Services account that the group is in. Currently, you use the ID for the Amazon Web Services account that contains your Amazon Quick Sight account. |
| `Namespace` | string | uri | yes | length 0..64; pattern `^[a-zA-Z0-9._-]*$` | The namespace that you want the user to be a part of. |

Response (`CreateGroupMembershipResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `GroupMember` | [GroupMember](shapes-4.md#groupmember) | body |  | The group member. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`PreconditionNotMetException`](shapes-6.md#preconditionnotmetexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ResourceUnavailableException`](shapes-6.md#resourceunavailableexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `CreateIAMPolicyAssignment`

- Creates an assignment with one specified IAM policy, identified by its Amazon Resource Name (ARN). This policy assignment is attached to the specified groups or users of Amazon Quick Sight. Assignment names are unique per Amazon Web Services account. To avoid overwriting rules in other namespaces, use assignment names that are unique.
- HTTP: `POST /accounts/{AwsAccountId}/namespaces/{Namespace}/iam-policy-assignments` (success 200)
- CLI: `aws quicksight create-iam-policy-assignment`
- boto3: `create_iam_policy_assignment` (client `quicksight`)
- IAM actions: `quicksight:CreateIAMPolicyAssignment`

Request (`CreateIAMPolicyAssignmentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account where you want to assign an IAM policy to Amazon Quick Sight users or groups. |
| `AssignmentName` | string | body | yes | length 1..; pattern `^(?=^.{2,256}$)(?!.*\s)[0-9a-zA-Z-_.:=+@]*$` | The name of the assignment, also called a rule. The name must be unique within the Amazon Web Services account. |
| `AssignmentStatus` | [AssignmentStatus](shapes-1.md#assignmentstatus) | body | yes |  | The status of the assignment. Possible values are as follows:<br>- `ENABLED` - Anything specified in this assignment is used when creating the data source.<br>- `DISABLED` - This assignment isn't used when creating the data source.<br>- `DRAFT` - This assignment is an unfinished draft and isn't used when creating the data source. |
| `PolicyArn` | string | body | no |  | The ARN for the IAM policy to apply to the Amazon Quick Sight users and groups specified in this assignment. |
| `Identities` | map<string, list<string>> | body | no |  | The Amazon Quick Sight users, groups, or both that you want to assign the policy to. |
| `Namespace` | string | uri | yes | length 0..64; pattern `^[a-zA-Z0-9._-]*$` | The namespace that contains the assignment. |

Response (`CreateIAMPolicyAssignmentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AssignmentName` | string | body | length 1..; pattern `^(?=^.{2,256}$)(?!.*\s)[0-9a-zA-Z-_.:=+@]*$` | The name of the assignment. The name must be unique within the Amazon Web Services account. |
| `AssignmentId` | string | body |  | The ID for the assignment. |
| `AssignmentStatus` | [AssignmentStatus](shapes-1.md#assignmentstatus) | body |  | The status of the assignment. Possible values are as follows:<br>- `ENABLED` - Anything specified in this assignment is used when creating the data source.<br>- `DISABLED` - This assignment isn't used when creating the data source.<br>- `DRAFT` - This assignment is an unfinished draft and isn't used when creating the data source. |
| `PolicyArn` | string | body |  | The ARN for the IAM policy that is applied to the Amazon Quick Sight users and groups specified in this assignment. |
| `Identities` | map<string, list<string>> | body |  | The Amazon Quick Sight users, groups, or both that the IAM policy is assigned to. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConcurrentUpdatingException`](shapes-2.md#concurrentupdatingexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceExistsException`](shapes-6.md#resourceexistsexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `CreateInboundConnector`

- Creates an inbound connector in a Quick Sight account. An inbound connector is the endpoint that an external client, such as the Quick Sight desktop application, uses to reach Quick Sight in your account.<br>Your users authenticate through the access control applications that are associated with the connector. To manage these associations, use `UpdateInboundConnectorApplicationAssociations`.<br>An account can have one `QUICK_DESKTOP` inbound connector in each Region.
- HTTP: `POST /accounts/{AwsAccountId}/inbound-connectors` (success 201)
- CLI: `aws quicksight create-inbound-connector`
- boto3: `create_inbound_connector` (client `quicksight`)
- IAM actions: `quicksight:CreateInboundConnector`, `quicksight:TagResource`

Request (`CreateInboundConnectorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the Quick Sight account. |
| `InboundConnectorId` | string | body | yes | length 1..512; pattern `^[\w\-]+$` | The ID for the inbound connector. This ID is unique per Amazon Web Services Region for each Amazon Web Services account.<br>For a `QUICK_DESKTOP` inbound connector, the ID must be `ibc-desktop-` followed by your Amazon Web Services account ID and the Region that you call, separated by a hyphen. For example, `ibc-desktop-111122223333-us-east-1`. Quick Sight reserves IDs that start with `ibc-desktop-` for `QUICK_DESKTOP` inbound connectors. |
| `Name` | string | body | yes | length 1..128 | The name of the inbound connector. |
| `Description` | string | body | no | length 1..512; pattern `^[A-Za-z0-9 _.,!?\-]*$` | The description of the inbound connector. |
| `InboundConnectorConfiguration` | [InboundConnectorConfig](shapes-4.md#inboundconnectorconfig) | body | yes |  | The configuration of the inbound connector. |
| `Tags` | list<[Tag](shapes-8.md#tag)> | body | no | length 1..200 | The tags to assign to the inbound connector. |

Response (`CreateInboundConnectorResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Status` | integer | status code |  | The HTTP status of the request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `InboundConnectorId` | string | body |  | The ID of the inbound connector. |
| `Arn` | string | body |  | The ARN of the inbound connector. |
| `TenantUrl` | string | body |  | The endpoint URL that clients use to reach Quick Sight through the inbound connector. |
| `InboundConnectorStatus` | [InboundConnectorStatus](shapes-4.md#inboundconnectorstatus) | body |  | The status of the inbound connector. A new connector is always `ENABLED`. |
| `CreatedTime` | timestamp | body |  | The time when the inbound connector was created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `CreateIngestion`

- Creates and starts a new SPICE ingestion for a dataset. You can manually refresh datasets in an Enterprise edition account 32 times in a 24-hour period. You can manually refresh datasets in a Standard edition account 8 times in a 24-hour period. Each 24-hour period is measured starting 24 hours before the current date and time.<br>Any ingestions operating on tagged datasets inherit the same tags automatically for use in access control. For an example, see [How do I create an IAM policy to control access to Amazon EC2 resources using tags?](http://aws.amazon.com/premiumsupport/knowledge-center/iam-ec2-resource-tags/) in the Amazon Web Services Knowledge Center. Tags are visible on the tagged dataset, but not on the ingestion resource.
- HTTP: `PUT /accounts/{AwsAccountId}/data-sets/{DataSetId}/ingestions/{IngestionId}` (success 200)
- CLI: `aws quicksight create-ingestion`
- boto3: `create_ingestion` (client `quicksight`)
- IAM actions: `quicksight:CreateIngestion`

Request (`CreateIngestionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DataSetId` | string | uri | yes |  | The ID of the dataset used in the ingestion. |
| `IngestionId` | string | uri | yes | length 1..128; pattern `^[a-zA-Z0-9-_]+$` | An ID for the ingestion. |
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The Amazon Web Services account ID. |
| `IngestionType` | [IngestionType](shapes-4.md#ingestiontype) | body | no |  | The type of ingestion that you want to create. |

Response (`CreateIngestionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body |  | The Amazon Resource Name (ARN) for the data ingestion. |
| `IngestionId` | string | body | length 1..128; pattern `^[a-zA-Z0-9-_]+$` | An ID for the ingestion. |
| `IngestionStatus` | [IngestionStatus](shapes-4.md#ingestionstatus) | body |  | The ingestion status. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`ResourceExistsException`](shapes-6.md#resourceexistsexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `CreateKnowledgeBase`

- Creates a knowledge base from a specified data source. Supported data source connector types include:<br>- `S3_KNOWLEDGE_BASE` – Uses an Amazon S3 bucket as the data source.<br>- `WEB_CRAWLER` – Uses web pages indexed by the built-in web crawler as the data source.<br>- `GOOGLE_DRIVE` – Uses Google Drive as the data source. Supports service account authentication only.<br>- `SHAREPOINT` – Uses SharePoint as the data source. Supports two-legged OAuth only.<br>- `ONE_DRIVE` – Uses OneDrive as the data source. Supports two-legged OAuth only.
- HTTP: `POST /v1/accounts/{AwsAccountId}/knowledge-bases` (success 202)
- CLI: `aws quicksight create-knowledge-base`
- boto3: `create_knowledge_base` (client `quicksight`)
- IAM actions: `quicksight:CreateKnowledgeBase`, `quicksight:PassDataSource`, `quicksight:TagResource`

Request (`CreateKnowledgeBaseRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]*$` | The ID of the Amazon Web Services account that contains the knowledge base. |
| `KnowledgeBaseId` | string | body | yes | length 1..1024; pattern `^[0-9a-zA-Z-_=.+]+$` | The unique identifier for the knowledge base. |
| `Name` | string | body | yes | length 0..128; pattern `^[\p{L}\p{N}][\p{L}\p{N} _\-\.]*$` | The name of the knowledge base. |
| `DataSourceArn` | string | body | yes | length 0..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the data source for the knowledge base. |
| `KnowledgeBaseConfiguration` | [KnowledgeBaseConfiguration](shapes-5.md#knowledgebaseconfiguration) | body | yes | sensitive |  |
| `Description` | string | body | no | length 0..1000; pattern `^\P{C}*$` | A description for the knowledge base. If you don't specify a description, the knowledge base is created without one. |
| `Permissions` | list<[ResourcePermission](shapes-6.md#resourcepermission)> | body | no | length 1..64 | A list of resource permissions on the knowledge base. Each entry grants a specified Amazon QuickSight principal either owner or viewer access. If you don't specify permissions, only the primary owner (if provided) receives owner access. |
| `MediaExtractionConfiguration` | [MediaExtractionConfiguration](shapes-10.md#mediaextractionconfiguration) | body | no |  |  |
| `AccessControlConfiguration` | [AccessControlConfiguration](shapes-1.md#accesscontrolconfiguration) | body | no |  | The access control configuration for the knowledge base. If you don't specify this parameter, document-level ACLs are disabled. |
| `PrimaryOwnerArn` | string | body | no |  | The Amazon Resource Name (ARN) of the Amazon QuickSight user or group to set as the primary owner of the knowledge base. The specified principal is always granted owner access, regardless of what is specified in the `Permissions` field.<br>This must be an Amazon QuickSight principal ARN, not an IAM user or role ARN. The API caller is never assigned as the owner automatically. If you don't specify a primary owner and don't grant owner access in `Permissions`, the knowledge base is created without an owner, even when you call the operation as an Amazon QuickSight user.<br>When you call `CreateKnowledgeBase` as an IAM user or an assumed IAM role, specify `PrimaryOwnerArn` (as an Amazon QuickSight principal ARN) or an owner entry in `Permissions` so that the knowledge base has an owner. Although optional, specifying a primary owner is recommended. |
| `Tags` | list<[Tag](shapes-8.md#tag)> | body | no | length 1..200 | The tags to assign to the knowledge base. If you don't specify tags, the knowledge base is created without tags. |

Response (`CreateKnowledgeBaseResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `KnowledgeBaseArn` | string | body | length 0..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the knowledge base. |
| `KnowledgeBaseId` | string | body | length 1..1024; pattern `^[0-9a-zA-Z-_=.+]+$` | The unique identifier for the knowledge base. |
| `CreationStatus` | [DataSetStatus](shapes-3.md#datasetstatus) | body |  | The creation status of the knowledge base. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code |  | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`InvalidRequestException`](shapes-5.md#invalidrequestexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`PreconditionNotMetException`](shapes-6.md#preconditionnotmetexception), [`ResourceExistsException`](shapes-6.md#resourceexistsexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `CreateKnowledgeBaseRefreshSchedule`

- Creates a schedule that periodically refreshes an Amazon Quick Sight knowledge base at the frequency that you specify.<br>A knowledge base can have only one refresh schedule. If the knowledge base already has a refresh schedule, the request fails with a `LimitExceededException`.
- HTTP: `POST /v1/accounts/{AwsAccountId}/knowledge-bases/{KnowledgeBaseId}/kb-refresh-schedules` (success 201)
- CLI: `aws quicksight create-knowledge-base-refresh-schedule`
- boto3: `create_knowledge_base_refresh_schedule` (client `quicksight`)
- IAM actions: `quicksight:CreateKnowledgeBaseRefreshSchedule`, `quicksight:PassDataSource`

Request (`CreateKnowledgeBaseRefreshScheduleRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]*$` | The ID of the Amazon Web Services account that contains the knowledge base. |
| `KnowledgeBaseId` | string | uri | yes | length 1..1024; pattern `^[0-9a-zA-Z-_=.+]+$` | The unique identifier for the knowledge base. |
| `ScheduleId` | string | body | yes | length 1..1024; pattern `^[0-9a-zA-Z_=-][0-9a-zA-Z_=.-]*$` | A unique identifier for the knowledge base refresh schedule. |
| `ScheduleFrequency` | [KnowledgeBaseRefreshFrequency](shapes-5.md#knowledgebaserefreshfrequency) | body | yes |  | The frequency configuration for the refresh schedule. The frequency configuration specifies how often the schedule runs and, for weekly or monthly schedules, the day on which it runs. |
| `StartTime` | timestamp | body | no |  | The date and time, in ISO 8601 format, after which the schedule can start refreshing the knowledge base. The first refresh runs at the next scheduled time after this date and time. If you don't specify a value, the schedule becomes active immediately, and the first refresh runs at the next scheduled time. |
| `State` | [ScheduleState](shapes-7.md#schedulestate) | body | no |  | The state that you want the refresh schedule to have when you create it. If you don't specify a state, the schedule is created in the `ENABLED` state. A schedule that isn't `ENABLED` doesn't run refreshes. |

Response (`CreateKnowledgeBaseRefreshScheduleResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ScheduleId` | string | body | length 1..1024; pattern `^[0-9a-zA-Z_=-][0-9a-zA-Z_=.-]*$` | The unique identifier for the refresh schedule. |
| `KnowledgeBaseArn` | string | body | length 0..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the knowledge base that the schedule applies to. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code |  | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`InvalidRequestException`](shapes-5.md#invalidrequestexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`PreconditionNotMetException`](shapes-6.md#preconditionnotmetexception), [`ResourceExistsException`](shapes-6.md#resourceexistsexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `CreateLimitsProfile`

- Creates a limits profile that defines resource usage limits for Amazon Quick Sight users.
- HTTP: `POST /governance/limits/accounts/{accountId}/profiles` (success 200)
- CLI: `aws quicksight create-limits-profile`
- boto3: `create_limits_profile` (client `quicksight`)
- IAM actions: `quicksight:CreateLimitsProfile`

Request (`CreateLimitsProfileRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `accountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the limits profile. |
| `profileName` | string | body | yes | length 1..256 | A display name for the limits profile. |
| `description` | string | body | no | length 0..1024 | A description for the limits profile. |
| `resourceLimits` | map<[ResourceType](shapes-6.md#resourcetype), [ProfileLimitValue](shapes-6.md#profilelimitvalue)> | body | yes | length 1.. | A map of resource types to their limit values for this profile. |
| `clientToken` | string | body | yes | length 1..128 | A unique, case-sensitive identifier to ensure that the operation completes no more than one time. If this token matches a previous request, the service ignores the request, but does not return an error. |

Response (`CreateLimitsProfileResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | body |  | The Amazon Resource Name (ARN) of the created limits profile. |
| `profileId` | string | body | length 1..128; pattern `^lp-[a-f0-9-]+$` | The unique identifier for the created limits profile. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `CreateNamespace`

- (Enterprise edition only) Creates a new namespace for you to use with Amazon Quick Sight.<br>A namespace allows you to isolate the Quick Sight users and groups that are registered for that namespace. Users that access the namespace can share assets only with other users or groups in the same namespace. They can't see users and groups in other namespaces. You can create a namespace after your Amazon Web Services account is subscribed to Quick Sight. The namespace must be unique within the Amazon Web Services account. By default, there is a limit of 100 namespaces per Amazon Web Services account. To increase your limit, create a ticket with Amazon Web Services Support.
- HTTP: `POST /accounts/{AwsAccountId}` (success 200)
- CLI: `aws quicksight create-namespace`
- boto3: `create_namespace` (client `quicksight`)
- IAM actions: `quicksight:CreateNamespace`, `quicksight:TagResource`

Request (`CreateNamespaceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID for the Amazon Web Services account that you want to create the Quick Sight namespace in. |
| `Namespace` | string | body | yes | length 0..64; pattern `^[a-zA-Z0-9._-]*$` | The name that you want to use to describe the new namespace. |
| `IdentityStore` | [IdentityStore](shapes-4.md#identitystore) | body | yes |  | Specifies the type of your user identity directory. Currently, this supports users with an identity type of `QUICKSIGHT`. |
| `Tags` | list<[Tag](shapes-8.md#tag)> | body | no | length 1..200 | The tags that you want to associate with the namespace that you're creating. |

Response (`CreateNamespaceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body |  | The ARN of the Quick Sight namespace you created. |
| `Name` | string | body | length 0..64; pattern `^[a-zA-Z0-9._-]*$` | The name of the new namespace that you created. |
| `CapacityRegion` | string | body |  | The Amazon Web Services Region; that you want to use for the free SPICE capacity for the new namespace. This is set to the region that you run CreateNamespace in. |
| `CreationStatus` | [NamespaceStatus](shapes-5.md#namespacestatus) | body |  | The status of the creation of the namespace. This is an asynchronous process. A status of `CREATED` means that your namespace is ready to use. If an error occurs, it indicates if the process is `retryable` or `non-retryable`. In the case of a non-retryable error, refer to the error message for follow-up tasks. |
| `IdentityStore` | [IdentityStore](shapes-4.md#identitystore) | body |  | Specifies the type of your user identity directory. Currently, this supports users with an identity type of `QUICKSIGHT`. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`PreconditionNotMetException`](shapes-6.md#preconditionnotmetexception), [`ResourceExistsException`](shapes-6.md#resourceexistsexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ResourceUnavailableException`](shapes-6.md#resourceunavailableexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `CreateOAuthClientApplication`

- Creates an OAuthClientApplication.
- HTTP: `POST /accounts/{AwsAccountId}/oauth-client-applications` (success 200)
- CLI: `aws quicksight create-o-auth-client-application`
- boto3: `create_o_auth_client_application` (client `quicksight`)
- IAM actions: `quicksight:CreateOAuthClientApplication`, `quicksight:TagResource`

Request (`CreateOAuthClientApplicationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The Amazon Web Services account ID. |
| `OAuthClientApplicationId` | string | body | yes | length 1..256; pattern `^[^/][^\p{Cc}]*$` | An ID for the OAuthClientApplication that you want to create. This ID is unique per Amazon Web Services Region for each Amazon Web Services account. |
| `Name` | string | body | yes | length 1..128 | The display name for the OAuthClientApplication. |
| `OAuthClientAuthenticationType` | [OAuthClientAuthenticationType](shapes-5.md#oauthclientauthenticationtype) | body | yes |  | The authentication type to use for the OAuthClientApplication. This determines the OAuth 2.0 grant flow that is used when the data source connects to the identity provider. Valid values are `TOKEN`. |
| `ClientId` | string | body | yes | length 1..256; pattern `^[^\p{Cc}]+$`; sensitive | The client ID of the OAuth application that is registered with the identity provider. |
| `ClientSecret` | string | body | yes | length 1..2048; pattern `^[^\p{Cc}]+$`; sensitive | The client secret of the OAuth application that is registered with the identity provider. |
| `OAuthTokenEndpointUrl` | string | body | yes | length 1..2048; pattern `^https://[^\p{Cc}]+$`; sensitive | The token endpoint URL of the identity provider that is used to obtain access tokens. |
| `OAuthAuthorizationEndpointUrl` | string | body | no | length 1..2048; pattern `^https://[^\p{Cc}]+$`; sensitive | The authorization endpoint URL of the identity provider that is used to obtain authorization codes. |
| `OAuthScopes` | string | body | no | length 1..4096; pattern `^[^\p{Cc}]+$` | The OAuth scopes that are requested when the OAuthClientApplication obtains an access token from the identity provider. |
| `DataSourceType` | [DataSourceType](shapes-3.md#datasourcetype) | body | no |  | The type of data source that the OAuthClientApplication is used with. Valid values are `SNOWFLAKE`. |
| `IdentityProviderVpcConnectionProperties` | [VpcConnectionProperties](shapes-12.md#vpcconnectionproperties) | body | no |  |  |
| `Tags` | list<[Tag](shapes-8.md#tag)> | body | no | length 1..200 | Contains a map of the key-value pairs for the resource tag or tags assigned to the OAuthClientApplication. |

Response (`CreateOAuthClientApplicationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body |  | The Amazon Resource Name (ARN) of the OAuthClientApplication. |
| `OAuthClientApplicationId` | string | body | length 1..256; pattern `^[^/][^\p{Cc}]*$` | The ID of the OAuthClientApplication. This ID is unique per Amazon Web Services Region for each Amazon Web Services account. |
| `CreationStatus` | [ResourceStatus](shapes-6.md#resourcestatus) | body |  | The status of creating the OAuthClientApplication. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`ResourceExistsException`](shapes-6.md#resourceexistsexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `CreateRefreshSchedule`

- Creates a refresh schedule for a dataset. You can create up to 5 different schedules for a single dataset.
- HTTP: `POST /accounts/{AwsAccountId}/data-sets/{DataSetId}/refresh-schedules` (success 200)
- CLI: `aws quicksight create-refresh-schedule`
- boto3: `create_refresh_schedule` (client `quicksight`)
- IAM actions: `quicksight:CreateRefreshSchedule`

Request (`CreateRefreshScheduleRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DataSetId` | string | uri | yes |  | The ID of the dataset. |
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The Amazon Web Services account ID. |
| `Schedule` | [RefreshSchedule](shapes-7.md#refreshschedule) | body | yes |  | The refresh schedule. |

Response (`CreateRefreshScheduleResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `ScheduleId` | string | body |  | The ID of the refresh schedule. |
| `Arn` | string | body |  | The Amazon Resource Name (ARN) for the refresh schedule. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`PreconditionNotMetException`](shapes-6.md#preconditionnotmetexception), [`ResourceExistsException`](shapes-6.md#resourceexistsexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `CreateRoleMembership`

- Use `CreateRoleMembership` to add an existing Quick Sight group to an existing role.
- HTTP: `POST /accounts/{AwsAccountId}/namespaces/{Namespace}/roles/{Role}/members/{MemberName}` (success 200)
- CLI: `aws quicksight create-role-membership`
- boto3: `create_role_membership` (client `quicksight`)
- IAM actions: `quicksight:CreateRoleMembership`, `quicksight:SetGroupMapping`

Request (`CreateRoleMembershipRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MemberName` | string | uri | yes | length 1..; pattern `^[\u0020-\u00FF]+$` | The name of the group that you want to add to the role. |
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID for the Amazon Web Services account that you want to create a group in. The Amazon Web Services account ID that you provide must be the same Amazon Web Services account that contains your Amazon Quick Sight account. |
| `Namespace` | string | uri | yes | length 0..64; pattern `^[a-zA-Z0-9._-]*$` | The namespace that the role belongs to. |
| `Role` | [Role](shapes-6.md#role) | uri | yes |  | The role that you want to add a group to. |

Response (`CreateRoleMembershipResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`PreconditionNotMetException`](shapes-6.md#preconditionnotmetexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ResourceUnavailableException`](shapes-6.md#resourceunavailableexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `CreateSpace`

- Creates a new Amazon QuickSight space. A space is a collection of resources that can be used to organize and manage QuickSight assets.
- HTTP: `POST /v1/accounts/{AwsAccountId}/spaces` (success 200)
- CLI: `aws quicksight create-space`
- boto3: `create_space` (client `quicksight`)
- IAM actions: `quicksight:CreateSpace`, `quicksight:TagResource`
- Idempotent

Request (`CreateSpaceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the space. |
| `SpaceId` | string | body | yes | length 1..256; pattern `^[0-9a-zA-Z-_=.+]+$` | The ID of the space. This ID is unique per Amazon Web Services Region for each Amazon Web Services account. |
| `Name` | string | body | yes | length 1..1000; pattern `^[\P{C}\n\r\t\f\v\p{Cf}]*$` | A display name for the space. |
| `Description` | string | body | no | length 0..1000; pattern `^[\P{C}\n\r\t\f\v\p{Cf}]*$`; sensitive | A description of the space. |

Response (`CreateSpaceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `spaceId` | string | body | length 1..256; pattern `^[0-9a-zA-Z-_=.+]+$` | The ID of the space. |
| `spaceArn` | string | body | length 0..512; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The ARN of the space. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`ResourceExistsException`](shapes-6.md#resourceexistsexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `CreateTemplate`

- Creates a template either from a `TemplateDefinition` or from an existing Quick Sight analysis or template. You can use the resulting template to create additional dashboards, templates, or analyses.<br>A template is an entity in Quick Sight that encapsulates the metadata required to create an analysis and that you can use to create s dashboard. A template adds a layer of abstraction by using placeholders to replace the dataset associated with the analysis. You can use templates to create dashboards by replacing dataset placeholders with datasets that follow the same schema that was used to create the source analysis and template.
- HTTP: `POST /accounts/{AwsAccountId}/templates/{TemplateId}` (success 200)
- CLI: `aws quicksight create-template`
- boto3: `create_template` (client `quicksight`)
- IAM actions: `quicksight:CreateTemplate`, `quicksight:DescribeAnalysis`, `quicksight:DescribeTemplate`, `quicksight:TagResource`

Request (`CreateTemplateRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID for the Amazon Web Services account that the group is in. You use the ID for the Amazon Web Services account that contains your Amazon Quick Sight account. |
| `TemplateId` | string | uri | yes | length 1..512; pattern `^[\w\-]+$` | An ID for the template that you want to create. This template is unique per Amazon Web Services Region; in each Amazon Web Services account. |
| `Name` | string | body | no | length 1..2048 | A display name for the template. |
| `Permissions` | list<[ResourcePermission](shapes-6.md#resourcepermission)> | body | no | length 1..64 | A list of resource permissions to be set on the template. |
| `SourceEntity` | [TemplateSourceEntity](shapes-9.md#templatesourceentity) | body | no |  | The entity that you are using as a source when you create the template. In `SourceEntity`, you specify the type of object you're using as source: `SourceTemplate` for a template or `SourceAnalysis` for an analysis. Both of these require an Amazon Resource Name (ARN). For `SourceTemplate`, specify the ARN of the source template. For `SourceAnalysis`, specify the ARN of the source analysis. The `SourceTemplate` ARN can contain any Amazon Web Services account and any Quick Sight-supported Amazon Web Services Region.<br>Use the `DataSetReferences` entity within `SourceTemplate` or `SourceAnalysis` to list the replacement datasets for the placeholders listed in the original. The schema in each dataset must match its placeholder. Use the `TopicReferences` entity to list the replacement topics for the topic placeholders listed in the original. The schema in each topic must match its placeholder.<br>Either a `SourceEntity` or a `Definition` must be provided in order for the request to be valid. |
| `Tags` | list<[Tag](shapes-8.md#tag)> | body | no | length 1..200 | Contains a map of the key-value pairs for the resource tag or tags assigned to the resource. |
| `VersionDescription` | string | body | no | length 1..512 | A description of the current template version being created. This API operation creates the first version of the template. Every time `UpdateTemplate` is called, a new version is created. Each version of the template maintains a description of the version in the `VersionDescription` field. |
| `Definition` | [TemplateVersionDefinition](shapes-13.md#templateversiondefinition) | body | no |  | The definition of a template.<br>A definition is the data model of all features in a Dashboard, Template, or Analysis.<br>Either a `SourceEntity` or a `Definition` must be provided in order for the request to be valid. |
| `ValidationStrategy` | [ValidationStrategy](shapes-10.md#validationstrategy) | body | no |  | TThe option to relax the validation needed to create a template with definition objects. This skips the validation step for specific errors. |

Response (`CreateTemplateResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body |  | The ARN for the template. |
| `VersionArn` | string | body |  | The ARN for the template, including the version information of the first version. |
| `TemplateId` | string | body | length 1..512; pattern `^[\w\-]+$` | The ID of the template. |
| `CreationStatus` | [ResourceStatus](shapes-6.md#resourcestatus) | body |  | The template creation status. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`ResourceExistsException`](shapes-6.md#resourceexistsexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `CreateTemplateAlias`

- Creates a template alias for a template.
- HTTP: `POST /accounts/{AwsAccountId}/templates/{TemplateId}/aliases/{AliasName}` (success 200)
- CLI: `aws quicksight create-template-alias`
- boto3: `create_template_alias` (client `quicksight`)
- IAM actions: `quicksight:CreateTemplateAlias`

Request (`CreateTemplateAliasRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the template that you creating an alias for. |
| `TemplateId` | string | uri | yes | length 1..512; pattern `^[\w\-]+$` | An ID for the template. |
| `AliasName` | string | uri | yes | length 1..2048; pattern `^[\w\-]+\|(\$LATEST)\|(\$PUBLISHED)$` | The name that you want to give to the template alias that you're creating. Don't start the alias name with the `$` character. Alias names that start with `$` are reserved by Quick Sight. |
| `TemplateVersionNumber` | long | body | yes | range 1.. | The version number of the template. |

Response (`CreateTemplateAliasResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TemplateAlias` | [TemplateAlias](shapes-8.md#templatealias) | body |  | Information about the template alias. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`ResourceExistsException`](shapes-6.md#resourceexistsexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `CreateTheme`

- Creates a theme.<br>A theme is set of configuration options for color and layout. Themes apply to analyses and dashboards. For more information, see [Using Themes in Amazon Quick Sight](https://docs.aws.amazon.com/quicksight/latest/user/themes-in-quicksight.html) in the Amazon Quick Sight User Guide.
- HTTP: `POST /accounts/{AwsAccountId}/themes/{ThemeId}` (success 200)
- CLI: `aws quicksight create-theme`
- boto3: `create_theme` (client `quicksight`)
- IAM actions: `quicksight:CreateTheme`, `quicksight:TagResource`

Request (`CreateThemeRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account where you want to store the new theme. |
| `ThemeId` | string | uri | yes | length 1..512; pattern `^[\w\-]+$` | An ID for the theme that you want to create. The theme ID is unique per Amazon Web Services Region in each Amazon Web Services account. |
| `Name` | string | body | yes | length 1..2048 | A display name for the theme. |
| `BaseThemeId` | string | body | yes | length 1..512; pattern `^[\w\-]+$` | The ID of the theme that a custom theme will inherit from. All themes inherit from one of the starting themes defined by Amazon Quick Sight. For a list of the starting themes, use `ListThemes` or choose Themes from within an analysis. |
| `VersionDescription` | string | body | no | length 1..512 | A description of the first version of the theme that you're creating. Every time `UpdateTheme` is called, a new version is created. Each version of the theme has a description of the version in the `VersionDescription` field. |
| `Configuration` | [ThemeConfiguration](shapes-12.md#themeconfiguration) | body | yes |  | The theme configuration, which contains the theme display properties. |
| `Permissions` | list<[ResourcePermission](shapes-6.md#resourcepermission)> | body | no | length 1..64 | A valid grouping of resource permissions to apply to the new theme. |
| `Tags` | list<[Tag](shapes-8.md#tag)> | body | no | length 1..200 | A map of the key-value pairs for the resource tag or tags that you want to add to the resource. |

Response (`CreateThemeResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body |  | The Amazon Resource Name (ARN) for the theme. |
| `VersionArn` | string | body |  | The Amazon Resource Name (ARN) for the new theme. |
| `ThemeId` | string | body | length 1..512; pattern `^[\w\-]+$` | The ID of the theme. |
| `CreationStatus` | [ResourceStatus](shapes-6.md#resourcestatus) | body |  | The theme creation status. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`ResourceExistsException`](shapes-6.md#resourceexistsexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `CreateThemeAlias`

- Creates a theme alias for a theme.
- HTTP: `POST /accounts/{AwsAccountId}/themes/{ThemeId}/aliases/{AliasName}` (success 200)
- CLI: `aws quicksight create-theme-alias`
- boto3: `create_theme_alias` (client `quicksight`)
- IAM actions: `quicksight:CreateThemeAlias`

Request (`CreateThemeAliasRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the theme for the new theme alias. |
| `ThemeId` | string | uri | yes | length 1..512; pattern `^[\w\-]+$` | An ID for the theme alias. |
| `AliasName` | string | uri | yes | length 1..2048; pattern `^[\w\-]+\|(\$LATEST)\|(\$PUBLISHED)$` | The name that you want to give to the theme alias that you are creating. The alias name can't begin with a `$`. Alias names that start with `$` are reserved by Amazon Quick Sight. |
| `ThemeVersionNumber` | long | body | yes | range 1.. | The version number of the theme. |

Response (`CreateThemeAliasResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ThemeAlias` | [ThemeAlias](shapes-8.md#themealias) | body |  | Information about the theme alias. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`ResourceExistsException`](shapes-6.md#resourceexistsexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `CreateTopic`

- Creates a new Q topic.
- HTTP: `POST /accounts/{AwsAccountId}/topics` (success 200)
- CLI: `aws quicksight create-topic`
- boto3: `create_topic` (client `quicksight`)
- IAM actions: `quicksight:CreateFolderMembership`, `quicksight:CreateTopic`, `quicksight:PassDataSet`, `quicksight:TagResource`

Request (`CreateTopicRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that you want to create a topic in. |
| `TopicId` | string | body | yes | length 0..256; pattern `^[A-Za-z0-9-_.\\+]*$` | The ID for the topic that you want to create. This ID is unique per Amazon Web Services Region for each Amazon Web Services account. |
| `Topic` | [TopicDetails](shapes-9.md#topicdetails) | body | yes |  | The definition of a topic to create. |
| `Tags` | list<[Tag](shapes-8.md#tag)> | body | no | length 1..200 | Contains a map of the key-value pairs for the resource tag or tags that are assigned to the dataset. |
| `FolderArns` | list<string> | body | no | length 0..1 | The Folder ARN of the folder that you want the topic to reside in. |
| `CustomInstructions` | [CustomInstructions](shapes-2.md#custominstructions) | body | no |  | Custom instructions for the topic. |

Response (`CreateTopicResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body |  | The Amazon Resource Name (ARN) of the topic. |
| `TopicId` | string | body | length 0..256; pattern `^[A-Za-z0-9-_.\\+]*$` | The ID for the topic that you want to create. This ID is unique per Amazon Web Services Region for each Amazon Web Services account. |
| `RefreshArn` | string | body |  | The Amazon Resource Name (ARN) of the topic refresh. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`ResourceExistsException`](shapes-6.md#resourceexistsexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `CreateTopicRefreshSchedule`

- Creates a topic refresh schedule.
- HTTP: `POST /accounts/{AwsAccountId}/topics/{TopicId}/schedules` (success 200)
- CLI: `aws quicksight create-topic-refresh-schedule`
- boto3: `create_topic_refresh_schedule` (client `quicksight`)
- IAM actions: `quicksight:CreateTopicRefreshSchedule`

Request (`CreateTopicRefreshScheduleRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the topic you're creating a refresh schedule for. |
| `TopicId` | string | uri | yes | length 0..256; pattern `^[A-Za-z0-9-_.\\+]*$` | The ID of the topic that you want to modify. This ID is unique per Amazon Web Services Region for each Amazon Web Services account. |
| `DatasetArn` | string | body | yes |  | The Amazon Resource Name (ARN) of the dataset. |
| `DatasetName` | string | body | no |  | The name of the dataset. |
| `RefreshSchedule` | [TopicRefreshSchedule](shapes-9.md#topicrefreshschedule) | body | yes |  | The definition of a refresh schedule. |

Response (`CreateTopicRefreshScheduleResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TopicId` | string | body | length 0..256; pattern `^[A-Za-z0-9-_.\\+]*$` | The ID of the topic that you want to modify. This ID is unique per Amazon Web Services Region for each Amazon Web Services account. |
| `TopicArn` | string | body |  | The Amazon Resource Name (ARN) of the topic. |
| `DatasetArn` | string | body |  | The Amazon Resource Name (ARN) of the dataset. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`ResourceExistsException`](shapes-6.md#resourceexistsexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `CreateTopicV2`

- Creates a new Q topic.
- HTTP: `POST /accounts/{AwsAccountId}/topicsV2` (success 200)
- CLI: `aws quicksight create-topic-v2`
- boto3: `create_topic_v2` (client `quicksight`)
- IAM actions: `quicksight:CreateFolderMembership`, `quicksight:CreateTopic`, `quicksight:PassDataSet`, `quicksight:TagResource`

Request (`CreateTopicV2Request`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that you want to create a topic in. |
| `TopicId` | string | body | yes | length 0..256; pattern `^[A-Za-z0-9-_.\\+]*$` | The ID for the topic that you want to create. This ID is unique per Amazon Web Services Region for each Amazon Web Services account. |
| `Topic` | [TopicV2Details](shapes-9.md#topicv2details) | body | yes |  | The definition of a topic to create. |
| `Tags` | list<[Tag](shapes-8.md#tag)> | body | no | length 1..200 | Contains a map of the key-value pairs for the resource tag or tags that are assigned to the topic. |
| `FolderArns` | list<string> | body | no | length 0..1 | The Amazon Resource Names (ARNs) of the folders that you want the topic to reside in. |
| `CustomInstructions` | [CustomInstructions](shapes-2.md#custominstructions) | body | no |  |  |

Response (`CreateTopicV2Response`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body |  | The Amazon Resource Name (ARN) of the topic. |
| `TopicId` | string | body | length 0..256; pattern `^[A-Za-z0-9-_.\\+]*$` | The ID for the topic that you want to create. This ID is unique per Amazon Web Services Region for each Amazon Web Services account. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`ResourceExistsException`](shapes-6.md#resourceexistsexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `CreateVPCConnection`

- Creates a new VPC connection.
- HTTP: `POST /accounts/{AwsAccountId}/vpc-connections` (success 200)
- CLI: `aws quicksight create-vpc-connection`
- boto3: `create_vpc_connection` (client `quicksight`)
- IAM actions: `quicksight:CreateVPCConnection`, `quicksight:TagResource`, `iam:PassRole`

Request (`CreateVPCConnectionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The Amazon Web Services account ID of the account where you want to create a new VPC connection. |
| `VPCConnectionId` | string | body | yes | length 1..1000; pattern `^[\w\-]+$` | The ID of the VPC connection that you're creating. This ID is a unique identifier for each Amazon Web Services Region in an Amazon Web Services account. |
| `Name` | string | body | yes | length 1..128 | The display name for the VPC connection. |
| `SubnetIds` | list<string> | body | yes | length 2..15 | A list of subnet IDs for the VPC connection. |
| `SecurityGroupIds` | list<string> | body | yes | length 1..16 | A list of security group IDs for the VPC connection. |
| `DnsResolvers` | list<string> | body | no | length 0..15 | A list of IP addresses of DNS resolver endpoints for the VPC connection. |
| `RoleArn` | string | body | yes | length 20..2048 | The IAM role to associate with the VPC connection. |
| `Tags` | list<[Tag](shapes-8.md#tag)> | body | no | length 1..200 | A map of the key-value pairs for the resource tag or tags assigned to the VPC connection. |

Response (`CreateVPCConnectionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body |  | The Amazon Resource Name (ARN) of the VPC connection. |
| `VPCConnectionId` | string | body | length 1..1000; pattern `^[\w\-]+$` | The ID for the VPC connection that you're creating. This ID is unique per Amazon Web Services Region for each Amazon Web Services account. |
| `CreationStatus` | [VPCConnectionResourceStatus](shapes-10.md#vpcconnectionresourcestatus) | body |  | The status of the creation of the VPC connection. |
| `AvailabilityStatus` | [VPCConnectionAvailabilityStatus](shapes-10.md#vpcconnectionavailabilitystatus) | body |  | The availability status of the VPC connection. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`ResourceExistsException`](shapes-6.md#resourceexistsexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `DeleteAccessControlApplication`

- Deletes an access control application. You can't delete an access control application that is associated with an inbound connector whose status is `ENABLED`.<br>If another update to the same application is in progress, Quick Sight returns a `ConflictException`. Retry the request.
- HTTP: `DELETE /accounts/{AwsAccountId}/access-control-applications` (success 200)
- CLI: `aws quicksight delete-access-control-application`
- boto3: `delete_access_control_application` (client `quicksight`)
- IAM actions: `quicksight:DeleteAccessControlApplication`
- Idempotent

Request (`DeleteAccessControlApplicationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the Quick Sight account. |
| `ApplicationId` | string | query `ApplicationId` | no | length 1..512; pattern `^[\w\-]+$` | The ID of the access control application to delete. |
| `IdcApplicationArn` | string | query `IdcApplicationArn` | no |  | The ARN of an IAM Identity Center application that Quick Sight created for an access control application that has already been deleted. Provide this ARN to clean up the IAM Identity Center application. |

Response (`DeleteAccessControlApplicationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Status` | integer | status code |  | The HTTP status of the request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `ApplicationId` | string | body |  | The ID of the deleted access control application. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DeleteAccessControlApplicationSecret`

- Deletes a client secret from an access control application.
- HTTP: `DELETE /accounts/{AwsAccountId}/access-control-applications/{ApplicationId}/client-secrets/{ClientSecretId}` (success 200)
- CLI: `aws quicksight delete-access-control-application-secret`
- boto3: `delete_access_control_application_secret` (client `quicksight`)
- IAM actions: `quicksight:DeleteAccessControlApplicationSecret`
- Idempotent

Request (`DeleteAccessControlApplicationSecretRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the Quick Sight account. |
| `ApplicationId` | string | uri | yes | length 1..512; pattern `^[\w\-]+$` | The ID of the access control application. |
| `ClientSecretId` | string | uri | yes | length 1..512; pattern `^[\w\-]+$` | The ID of the client secret. |

Response (`DeleteAccessControlApplicationSecretResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Status` | integer | status code |  | The HTTP status of the request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/quicksight/service/2018-04-01/quicksight-2018-04-01.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: input members of the operation `CreateDataSet`: `LogicalTableMap` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Only used in the legacy data preparation experience.", since "2025-10-23"); `RowLevelPermissionDataSet` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Only used in the legacy data preparation experience.", since "2025-10-23"); `RowLevelPermissionTagConfiguration` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Only used in the legacy data preparation experience.", since "2025-10-23").
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_quicksight.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/quicksight/2018-04-01/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/quicksight/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
