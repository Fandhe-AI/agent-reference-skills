---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/account-access/service/2018-05-10/account-access-2018-05-10.json
---

# Account Access operations (account-access)

## Signature / Usage

Operations of `account-access` (sdkId `Account Access`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CreateApplication`, built from the `smithy.api#http` trait; no values or body.

```http
POST /applications HTTP/1.1
```

## Options / Props

### `CreateApplication`

- Creates an account access manager instance and its Amazon Web Services account access application in the associated IAM Identity Center instance. This operation is idempotent; calling it multiple times with the same parameters returns the existing application.
- HTTP: `POST /applications` (success 200)
- CLI: `aws account-access create-application`
- boto3: `create_application` (client `account-access`)
- IAM actions: `account-access:CreateApplication`, `account-access:TagResource`
- Idempotent

Request (`CreateApplicationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `identitySource` | [IdentitySource](shapes-1.md#identitysource) | body | yes |  | Specifies the identity source for the application. The identity source defines the IAM Identity Center instance that provides principals for entitlements. |
| `tags` | map<string, string> | body | no |  | Specifies the tags to assign to the application. |

Response (`CreateApplicationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `applicationArn` | string | body | length 49..2048; pattern `^arn:[a-z0-9-]+:account-access:[a-z0-9]+(-[a-z0-9]+)*:[0-9]{12}:application/[a-zA-Z0-9-]+$` | The Amazon Resource Name (ARN) of the created application. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AlreadyCreatedException`](shapes-1.md#alreadycreatedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateEntitlement`

- Creates an entitlement (assignment) in account access manager. An entitlement (assignment) grants a principal (IAM Identity Center user or group) permission to assume a specified IAM role in an Amazon Web Services account. This operation is idempotent.
- HTTP: `POST /entitlements` (success 200)
- CLI: `aws account-access create-entitlement`
- boto3: `create_entitlement` (client `account-access`)
- IAM actions: `account-access:CreateEntitlement`
- Idempotent

Request (`CreateEntitlementRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationArn` | string | body | yes | length 49..2048; pattern `^arn:[a-z0-9-]+:account-access:[a-z0-9]+(-[a-z0-9]+)*:[0-9]{12}:application/[a-zA-Z0-9-]+$` | Specifies the ARN of the application to create the entitlement for. |
| `entitlement` | [Entitlement](shapes-1.md#entitlement) | body | yes |  | Specifies the entitlement configuration, including the principal and the IAM role to grant access to. |

Response (`CreateEntitlementResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `entitlementId` | string | body |  | The unique identifier of the created entitlement. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteApplication`

- Deletes an account access manager application. This operation is idempotent; deleting an application that has already been deleted does not return an error.
- HTTP: `DELETE /applications/{applicationArn}` (success 204)
- CLI: `aws account-access delete-application`
- boto3: `delete_application` (client `account-access`)
- IAM actions: `account-access:DeleteApplication`
- Idempotent

Request (`DeleteApplicationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationArn` | string | uri | yes | length 49..2048; pattern `^arn:[a-z0-9-]+:account-access:[a-z0-9]+(-[a-z0-9]+)*:[0-9]{12}:application/[a-zA-Z0-9-]+$` | Specifies the ARN of the application to delete. |

Response (`DeleteApplicationResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteEntitlement`

- Deletes an entitlement from an account access manager application. This operation is idempotent; deleting an entitlement that has already been deleted does not return an error.
- HTTP: `DELETE /entitlements/{entitlementId}` (success 204)
- CLI: `aws account-access delete-entitlement`
- boto3: `delete_entitlement` (client `account-access`)
- IAM actions: `account-access:DeleteEntitlement`
- Idempotent

Request (`DeleteEntitlementRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationArn` | string | query `applicationArn` | yes | length 49..2048; pattern `^arn:[a-z0-9-]+:account-access:[a-z0-9]+(-[a-z0-9]+)*:[0-9]{12}:application/[a-zA-Z0-9-]+$` | Specifies the ARN of the application that the entitlement belongs to. |
| `entitlementId` | string | uri | yes |  | Specifies the unique identifier of the entitlement to delete. |

Response (`DeleteEntitlementResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetApplication`

- Retrieves details about an account access manager application, including its status, identity source, and tags.
- HTTP: `GET /applications/{applicationArn}` (success 200)
- CLI: `aws account-access get-application`
- boto3: `get_application` (client `account-access`)
- IAM actions: `account-access:GetApplication`
- Read-only

Request (`GetApplicationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationArn` | string | uri | yes | length 49..2048; pattern `^arn:[a-z0-9-]+:account-access:[a-z0-9]+(-[a-z0-9]+)*:[0-9]{12}:application/[a-zA-Z0-9-]+$` | Specifies the ARN of the application to retrieve. |

Response (`GetApplicationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `identitySource` | [IdentitySourceDetails](shapes-1.md#identitysourcedetails) | body |  | The identity source details for the application, including the IAM Identity Center instance configuration. |
| `status` | [Status](shapes-1.md#status) | body |  | The current status of the application. |
| `tenantId` | string | body |  | The tenant identifier associated with the application. |
| `createdAt` | timestamp | body |  | The date and time when the application was created. |
| `updatedAt` | timestamp | body |  | The date and time when the application was last updated. |
| `tags` | map<string, string> | body |  | The tags associated with the application. |
| `error` | [ErrorDetails](shapes-1.md#errordetails) | body |  | The error details if the application is in a failed state. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetEntitlement`

- Retrieves details about a specific entitlement for an account access manager application, including the principal, IAM role, and target account.
- HTTP: `GET /entitlements/{entitlementId}` (success 200)
- CLI: `aws account-access get-entitlement`
- boto3: `get_entitlement` (client `account-access`)
- IAM actions: `account-access:GetEntitlement`
- Read-only

Request (`GetEntitlementRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationArn` | string | query `applicationArn` | yes | length 49..2048; pattern `^arn:[a-z0-9-]+:account-access:[a-z0-9]+(-[a-z0-9]+)*:[0-9]{12}:application/[a-zA-Z0-9-]+$` | Specifies the ARN of the application that the entitlement belongs to. |
| `entitlementId` | string | uri | yes |  | Specifies the unique identifier of the entitlement to retrieve. |

Response (`GetEntitlementResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `applicationArn` | string | body | length 49..2048; pattern `^arn:[a-z0-9-]+:account-access:[a-z0-9]+(-[a-z0-9]+)*:[0-9]{12}:application/[a-zA-Z0-9-]+$` | The ARN of the application that the entitlement belongs to. |
| `entitlementId` | string | body |  | The unique identifier of the entitlement. |
| `entitlement` | [EntitlementDetails](shapes-1.md#entitlementdetails) | body |  | The entitlement details, including the principal, IAM role, and target account. |
| `createdAt` | timestamp | body |  | The date and time when the entitlement was created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListApplications`

- Lists the account access manager applications in your account. Use pagination to ensure that the operation returns quickly and successfully.
- HTTP: `POST /applications-list` (success 200)
- CLI: `aws account-access list-applications`
- boto3: `list_applications` (client `account-access`)
- IAM actions: `account-access:ListApplications`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `applications`
- Read-only

Request (`ListApplicationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | body | no | range 1..100 | Specifies the maximum number of results to return in a single call. |
| `nextToken` | string | body | no |  | Specifies the pagination token from a previous call to retrieve the next set of results. |

Response (`ListApplicationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `applications` | list<[ApplicationSummary](shapes-1.md#applicationsummary)> | body |  | The list of applications. |
| `nextToken` | string | body |  | The pagination token to use in a subsequent request to retrieve the next set of results. This value is null when there are no more results to return. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListEntitlements`

- Lists the entitlements for a specified account access manager application. You can filter results by principal, IAM role, or account. Use pagination to ensure that the operation returns quickly and successfully.
- HTTP: `POST /entitlements-list` (success 200)
- CLI: `aws account-access list-entitlements`
- boto3: `list_entitlements` (client `account-access`)
- IAM actions: `account-access:ListEntitlements`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `entitlements`
- Read-only

Request (`ListEntitlementsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationArn` | string | body | yes | length 49..2048; pattern `^arn:[a-z0-9-]+:account-access:[a-z0-9]+(-[a-z0-9]+)*:[0-9]{12}:application/[a-zA-Z0-9-]+$` | Specifies the ARN of the application to list entitlements for. |
| `filter` | [EntitlementFilter](shapes-1.md#entitlementfilter) | body | yes |  | Specifies filter criteria to narrow the entitlements returned. You can filter by principal, IAM role, or account. |
| `nextToken` | string | body | no |  | Specifies the pagination token from a previous call to retrieve the next set of results. |
| `maxResults` | integer | body | no | range 1..100 | Specifies the maximum number of results to return in a single call. |

Response (`ListEntitlementsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `entitlements` | list<[EntitlementsListMember](shapes-1.md#entitlementslistmember)> | body |  | The list of entitlements for the specified application. |
| `nextToken` | string | body |  | The pagination token to use in a subsequent request to retrieve the next set of results. This value is null when there are no more results to return. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTagsForResource`

- Lists the tags associated with an account access manager resource.
- HTTP: `GET /tags/{resourceArn}`
- CLI: `aws account-access list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `account-access`)
- IAM actions: `account-access:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 49..2048; pattern `^arn:[a-z0-9-]+:account-access:[a-z0-9]+(-[a-z0-9]+)*:[0-9]{12}:application/[a-zA-Z0-9-]+$` | Specifies the ARN of the resource to list tags for. |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tags` | map<string, string> | body |  | The tags associated with the resource. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `TagResource`

- Adds tags to an account access manager resource.
- HTTP: `POST /tags/{resourceArn}`
- CLI: `aws account-access tag-resource`
- boto3: `tag_resource` (client `account-access`)
- IAM actions: `account-access:TagResource`

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 49..2048; pattern `^arn:[a-z0-9-]+:account-access:[a-z0-9]+(-[a-z0-9]+)*:[0-9]{12}:application/[a-zA-Z0-9-]+$` | Specifies the ARN of the resource to add tags to. |
| `tags` | map<string, string> | body | yes |  | Specifies the tags to add to the resource. |

Response (`TagResourceResponse`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UntagResource`

- Removes tags from an account access manager resource.
- HTTP: `DELETE /tags/{resourceArn}`
- CLI: `aws account-access untag-resource`
- boto3: `untag_resource` (client `account-access`)
- IAM actions: `account-access:UntagResource`
- Idempotent

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 49..2048; pattern `^arn:[a-z0-9-]+:account-access:[a-z0-9]+(-[a-z0-9]+)*:[0-9]{12}:application/[a-zA-Z0-9-]+$` | Specifies the ARN of the resource to remove tags from. |
| `tagKeys` | list<string> | query `tagKeys` | yes |  | Specifies the tag keys to remove from the resource. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/account-access/service/2018-05-10/account-access-2018-05-10.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_account-access-manager.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/account-access/2018-05-10/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/account-access/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
