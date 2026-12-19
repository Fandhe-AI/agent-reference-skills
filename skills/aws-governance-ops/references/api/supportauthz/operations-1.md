---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/supportauthz/service/2026-06-30/supportauthz-2026-06-30.json
---

# SupportAuthZ operations (supportauthz)

## Signature / Usage

Operations of `supportauthz` (sdkId `SupportAuthZ`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CreateSupportPermit`, built from the `smithy.api#http` trait; no values or body.

```http
POST /support-permits HTTP/1.1
```

## Options / Props

### `CreateSupportPermit`

- Creates a support permit that authorizes an AWS support operator to perform specified actions on specified resources. The permit is cryptographically signed using a customer-managed AWS KMS key (ECC_NIST_P384, SIGN_VERIFY) to ensure non-repudiation.
- HTTP: `POST /support-permits`
- CLI: `aws supportauthz create-support-permit`
- boto3: `create_support_permit` (client `supportauthz`)
- IAM actions: `supportauthz:CreateSupportPermit`, `supportauthz:TagResource`

Request (`CreateSupportPermitInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `permit` | [Permit](shapes-1.md#permit) | body | yes |  | The permit definition specifying the actions, resources, and time-window conditions that the support operator is authorized to use. |
| `name` | string | body | yes | length 1..256; pattern `^[a-zA-Z0-9]{1,256}$` | A customer-chosen name for the support permit. Must be between 1 and 256 alphanumeric characters. |
| `description` | string | body | no | length 1..1024 | A human-readable description of why this permit is being created. Maximum length of 1024 characters. |
| `signingKeyInfo` | [SigningKeyInfo](shapes-1.md#signingkeyinfo) | body | yes |  | The signing key information used to sign the permit. Must reference an AWS KMS key with key usage SIGN_VERIFY and key spec ECC_NIST_P384. |
| `supportCaseDisplayId` | string | body | no | length 1..512; pattern `^[a-zA-Z0-9:/-]{1,512}$` | The display identifier of the AWS Support case associated with this permit. |
| `clientToken` | string | body | no | length 1..128; pattern `^[!-~]+$` | A unique, case-sensitive identifier to ensure that the operation completes no more than one time. If this token matches a previous request, the service returns the existing permit without creating a duplicate. |
| `tags` | map<string, string> | body | no | length 0..50 | The tags to associate with the support permit on creation. |

Response (`CreateSupportPermitOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `name` | string | body | length 1..256; pattern `^[a-zA-Z0-9]{1,256}$` | The name of the support permit. |
| `arn` | string | body | length 1..512; pattern `^arn:[a-z0-9-]+:[a-z0-9-]+:[a-z0-9-]*:[0-9]{12}:.+$` | The Amazon Resource Name (ARN) of the support permit. |
| `description` | string | body | length 1..1024 | The description of the support permit. |
| `permit` | [Permit](shapes-1.md#permit) | body |  | The permit definition. |
| `status` | [SupportPermitStatus](shapes-1.md#supportpermitstatus) | body |  | The current status of the support permit. |
| `signingKeyInfo` | [SigningKeyInfo](shapes-1.md#signingkeyinfo) | body |  | The signing key information for the permit. |
| `createdAt` | timestamp | body |  | The timestamp when the permit was created. |
| `supportCaseDisplayId` | string | body | length 1..512; pattern `^[a-zA-Z0-9:/-]{1,512}$` | The display identifier of the support case associated with the permit. |
| `tags` | map<string, string> | body | length 0..50 | The tags associated with the support permit. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteSupportPermit`

- Deletes a support permit, revoking the authorization previously granted to the AWS support operator.
- HTTP: `DELETE /support-permits/{supportPermitIdentifier}`
- CLI: `aws supportauthz delete-support-permit`
- boto3: `delete_support_permit` (client `supportauthz`)
- IAM actions: `supportauthz:DeleteSupportPermit`
- Idempotent

Request (`DeleteSupportPermitInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `supportPermitIdentifier` | string | uri | yes | length 1..512; pattern `^arn:[a-z0-9-]+:[a-z0-9-]+:[a-z0-9-]*:[0-9]{12}:.+$` | The Amazon Resource Name (ARN) or name of the support permit to delete. |

Response (`DeleteSupportPermitOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `name` | string | body | length 1..256; pattern `^[a-zA-Z0-9]{1,256}$` | The name of the deleted support permit. |
| `arn` | string | body | length 1..512; pattern `^arn:[a-z0-9-]+:[a-z0-9-]+:[a-z0-9-]*:[0-9]{12}:.+$` | The ARN of the deleted support permit. |
| `description` | string | body | length 1..1024 | The description of the deleted support permit. |
| `permit` | [Permit](shapes-1.md#permit) | body |  | The permit definition of the deleted permit. |
| `status` | [SupportPermitStatus](shapes-1.md#supportpermitstatus) | body |  | The status of the support permit. Returns DELETING. |
| `signingKeyInfo` | [SigningKeyInfo](shapes-1.md#signingkeyinfo) | body |  | The signing key information for the deleted permit. |
| `createdAt` | timestamp | body |  | The timestamp when the permit was originally created. |
| `supportCaseDisplayId` | string | body | length 1..512; pattern `^[a-zA-Z0-9:/-]{1,512}$` | The display identifier of the support case associated with the deleted permit. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetAction`

- Retrieves the description of a specific support action.
- HTTP: `GET /actions/{action}`
- CLI: `aws supportauthz get-action`
- boto3: `get_action` (client `supportauthz`)
- IAM actions: `supportauthz:GetAction`
- Read-only

Request (`GetActionInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `action` | string | uri | yes | length 3..255; pattern `^[a-z][a-z0-9-]*:[A-Za-z0-9_.-]+$` | The name of the support action to retrieve. |

Response (`GetActionOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `action` | string | body | length 3..255; pattern `^[a-z][a-z0-9-]*:[A-Za-z0-9_.-]+$` | The name of the support action. |
| `service` | string | body | length 1..256; pattern `^[a-zA-Z0-9-]+$` | The AWS service associated with the support action. |
| `description` | string | body | length 1..10240 | A description of what the support action does. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetSupportPermit`

- Retrieves the details of a support permit by its ARN or name.
- HTTP: `GET /support-permits/{supportPermitIdentifier}`
- CLI: `aws supportauthz get-support-permit`
- boto3: `get_support_permit` (client `supportauthz`)
- IAM actions: `supportauthz:GetSupportPermit`
- Read-only

Request (`GetSupportPermitInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `supportPermitIdentifier` | string | uri | yes | length 1..512; pattern `^[a-zA-Z0-9:/-]{1,512}$` | The ARN or name of the support permit to retrieve. |

Response (`GetSupportPermitOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `name` | string | body | length 1..256; pattern `^[a-zA-Z0-9]{1,256}$` | The name of the support permit. |
| `arn` | string | body | length 1..512; pattern `^arn:[a-z0-9-]+:[a-z0-9-]+:[a-z0-9-]*:[0-9]{12}:.+$` | The ARN of the support permit. |
| `description` | string | body | length 1..1024 | The description of the support permit. |
| `permit` | [Permit](shapes-1.md#permit) | body |  | The permit definition. |
| `status` | [SupportPermitStatus](shapes-1.md#supportpermitstatus) | body |  | The current status of the support permit. |
| `signingKeyInfo` | [SigningKeyInfo](shapes-1.md#signingkeyinfo) | body |  | The signing key information for the permit. |
| `createdAt` | timestamp | body |  | The timestamp when the permit was created. |
| `supportCaseDisplayId` | string | body | length 1..512; pattern `^[a-zA-Z0-9:/-]{1,512}$` | The display identifier of the support case associated with the permit. |
| `tags` | map<string, string> | body | length 0..50 | The tags associated with the support permit. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListActions`

- Lists available support actions for a specified AWS service. Use pagination to ensure that the operation returns quickly and successfully.
- HTTP: `GET /actions`
- CLI: `aws supportauthz list-actions`
- boto3: `list_actions` (client `supportauthz`)
- IAM actions: `supportauthz:ListActions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `actionSummaries`
- Read-only

Request (`ListActionsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no | length 1..2048; pattern `^[a-zA-Z0-9/+=%_-]+$` | The token for the next page of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in a single call. Valid range is 1 to 100. |
| `service` | string | query `service` | yes | length 1..256; pattern `^[a-zA-Z0-9-]+$` | The name of the AWS service for which to list available support actions. |

Response (`ListActionsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `actionSummaries` | list<[ActionSummary](shapes-1.md#actionsummary)> | body | length 0..100 | The list of support actions. |
| `nextToken` | string | body | length 1..2048; pattern `^[a-zA-Z0-9/+=%_-]+$` | The token for the next page of results, or null if there are no more results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListSupportPermitRequests`

- Lists permit requests from AWS support operators. Use pagination to ensure that the operation returns quickly and successfully.
- HTTP: `GET /support-permit-requests`
- CLI: `aws supportauthz list-support-permit-requests`
- boto3: `list_support_permit_requests` (client `supportauthz`)
- IAM actions: `supportauthz:ListSupportPermitRequests`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `supportPermitRequests`
- Read-only

Request (`ListSupportPermitRequestsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no | length 1..2048; pattern `^[a-zA-Z0-9/+=%_-]+$` | The token for the next page of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in a single call. Valid range is 1 to 100. |
| `supportCaseDisplayId` | string | query `supportCaseDisplayId` | no | length 1..512; pattern `^[a-zA-Z0-9:/-]{1,512}$` | Filters the results by support case display identifier. |

Response (`ListSupportPermitRequestsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `supportPermitRequests` | list<[SupportPermitRequest](shapes-1.md#supportpermitrequest)> | body | length 0..100 | The list of permit requests. |
| `nextToken` | string | body | length 1..2048; pattern `^[a-zA-Z0-9/+=%_-]+$` | The token for the next page of results, or null if there are no more results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListSupportPermits`

- Lists all support permits in the caller's account. Use pagination to ensure that the operation returns quickly and successfully.
- HTTP: `GET /support-permits`
- CLI: `aws supportauthz list-support-permits`
- boto3: `list_support_permits` (client `supportauthz`)
- IAM actions: `supportauthz:ListSupportPermits`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `supportPermits`
- Read-only

Request (`ListSupportPermitsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no | length 1..2048; pattern `^[a-zA-Z0-9/+=%_-]+$` | The token for the next page of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in a single call. Valid range is 1 to 100. |
| `supportPermitStatuses` | list<[SupportPermitStatus](shapes-1.md#supportpermitstatus)> | query `supportPermitStatuses` | no | length 1..5 | Filters the results by support permit status. Valid values: ACTIVE, INACTIVE, DELETING. |

Response (`ListSupportPermitsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `supportPermits` | list<[SupportPermitSummary](shapes-1.md#supportpermitsummary)> | body | length 0..100 | The list of support permits. |
| `nextToken` | string | body | length 1..2048; pattern `^[a-zA-Z0-9/+=%_-]+$` | The token for the next page of results, or null if there are no more results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTagsForResource`

- Lists the tags associated with a support permit resource.
- HTTP: `GET /tags/{resourceArn}` (success 200)
- CLI: `aws supportauthz list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `supportauthz`)
- IAM actions: `supportauthz:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 1..512; pattern `^arn:[a-z0-9-]+:[a-z0-9-]+:[a-z0-9-]*:[0-9]{12}:.+$` | The ARN of the resource to list tags for. |

Response (`ListTagsForResourceOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tags` | map<string, string> | body | length 0..50 | The tags associated with the resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `RejectSupportPermitRequest`

- Rejects a permit request from an AWS support operator. The operator cannot proceed with the requested action.
- HTTP: `PUT /support-permit-requests/{requestArn}/reject`
- CLI: `aws supportauthz reject-support-permit-request`
- boto3: `reject_support_permit_request` (client `supportauthz`)
- IAM actions: `supportauthz:RejectSupportPermitRequest`
- Idempotent

Request (`RejectSupportPermitRequestInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `requestArn` | string | uri | yes | length 1..512; pattern `^[a-zA-Z0-9:/-]{1,512}$` | The ARN of the permit request to reject. |

Response (`RejectSupportPermitRequestOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `requestArn` | string | body | length 1..512; pattern `^[a-zA-Z0-9:/-]{1,512}$` | The ARN of the rejected permit request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `TagResource`

- Adds or overwrites one or more tags for a support permit resource.
- HTTP: `POST /tags/{resourceArn}` (success 204)
- CLI: `aws supportauthz tag-resource`
- boto3: `tag_resource` (client `supportauthz`)
- IAM actions: `supportauthz:TagResource`

Request (`TagResourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 1..512; pattern `^arn:[a-z0-9-]+:[a-z0-9-]+:[a-z0-9-]*:[0-9]{12}:.+$` | The ARN of the resource to tag. |
| `tags` | map<string, string> | body | yes | length 0..50 | The tags to add to the resource. Maximum of 50 tags. |

Response (`TagResourceOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UntagResource`

- Removes one or more tags from a support permit resource.
- HTTP: `DELETE /tags/{resourceArn}` (success 204)
- CLI: `aws supportauthz untag-resource`
- boto3: `untag_resource` (client `supportauthz`)
- IAM actions: `supportauthz:UntagResource`
- Idempotent

Request (`UntagResourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 1..512; pattern `^arn:[a-z0-9-]+:[a-z0-9-]+:[a-z0-9-]*:[0-9]{12}:.+$` | The ARN of the resource to untag. |
| `tagKeys` | list<string> | query `tagKeys` | yes |  | The tag keys to remove from the resource. |

Response (`UntagResourceOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/supportauthz/service/2026-06-30/supportauthz-2026-06-30.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_supportauthz.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/supportauthz/2026-06-30/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/supportauthz/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
