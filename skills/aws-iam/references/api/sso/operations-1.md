---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sso/service/2019-06-10/sso-2019-06-10.json
---

# AWS Single Sign-On operations (sso)

## Signature / Usage

Operations of `sso` (sdkId `SSO`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `GetRoleCredentials`, built from the `smithy.api#http` trait; no values or body.

```http
GET /federation/credentials HTTP/1.1
```

## Options / Props

### `GetRoleCredentials`

- Returns the STS short-term credentials for a given role name that is assigned to the user.
- HTTP: `GET /federation/credentials` (success 200)
- CLI: `aws sso get-role-credentials`
- boto3: `get_role_credentials` (client `sso`)
- IAM actions: not listed in the Service Authorization Reference

Request (`GetRoleCredentialsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `roleName` | string | query `role_name` | yes |  | The friendly name of the role that is assigned to the user. |
| `accountId` | string | query `account_id` | yes |  | The identifier for the AWS account that is assigned to the user. |
| `accessToken` | string | header `x-amz-sso_bearer_token` | yes | sensitive | The token issued by the `CreateToken` API call. For more information, see [CreateToken](https://docs.aws.amazon.com/singlesignon/latest/OIDCAPIReference/API_CreateToken.html) in the IAM Identity Center OIDC API Reference Guide. |

Response (`GetRoleCredentialsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `roleCredentials` | [RoleCredentials](shapes-1.md#rolecredentials) | body |  | The credentials for the role that is assigned to the user. |

Errors: [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `ListAccountRoles`

- Lists all roles that are assigned to the user for a given AWS account.
- HTTP: `GET /assignment/roles` (success 200)
- CLI: `aws sso list-account-roles`
- boto3: `list_account_roles` (client `sso`)
- IAM actions: not listed in the Service Authorization Reference
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `roleList`, pageSize `maxResults`

Request (`ListAccountRolesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `next_token` | no |  | The page token from the previous response output when you request subsequent pages. |
| `maxResults` | integer | query `max_result` | no | range 1..100 | The number of items that clients can request per page. |
| `accessToken` | string | header `x-amz-sso_bearer_token` | yes | sensitive | The token issued by the `CreateToken` API call. For more information, see [CreateToken](https://docs.aws.amazon.com/singlesignon/latest/OIDCAPIReference/API_CreateToken.html) in the IAM Identity Center OIDC API Reference Guide. |
| `accountId` | string | query `account_id` | yes |  | The identifier for the AWS account that is assigned to the user. |

Response (`ListAccountRolesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body |  | The page token client that is used to retrieve the list of accounts. |
| `roleList` | list<[RoleInfo](shapes-1.md#roleinfo)> | body |  | A paginated response with the list of roles and the next token if more results are available. |

Errors: [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `ListAccounts`

- Lists all AWS accounts assigned to the user. These AWS accounts are assigned by the administrator of the account. For more information, see [Assign User Access](https://docs.aws.amazon.com/singlesignon/latest/userguide/useraccess.html#assignusers) in the IAM Identity Center User Guide. This operation returns a paginated response.
- HTTP: `GET /assignment/accounts` (success 200)
- CLI: `aws sso list-accounts`
- boto3: `list_accounts` (client `sso`)
- IAM actions: not listed in the Service Authorization Reference
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `accountList`, pageSize `maxResults`

Request (`ListAccountsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `next_token` | no |  | (Optional) When requesting subsequent pages, this is the page token from the previous response output. |
| `maxResults` | integer | query `max_result` | no | range 1..100 | This is the number of items clients can request per page. |
| `accessToken` | string | header `x-amz-sso_bearer_token` | yes | sensitive | The token issued by the `CreateToken` API call. For more information, see [CreateToken](https://docs.aws.amazon.com/singlesignon/latest/OIDCAPIReference/API_CreateToken.html) in the IAM Identity Center OIDC API Reference Guide. |

Response (`ListAccountsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body |  | The page token client that is used to retrieve the list of accounts. |
| `accountList` | list<[AccountInfo](shapes-1.md#accountinfo)> | body |  | A paginated response with the list of account information and the next token if more results are available. |

Errors: [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `Logout`

- Removes the locally stored SSO tokens from the client-side cache and sends an API call to the IAM Identity Center service to invalidate the corresponding server-side IAM Identity Center sign in session.<br>Note:<br>If a user uses IAM Identity Center to access the AWS CLI, the user’s IAM Identity Center sign in session is used to obtain an IAM session, as specified in the corresponding IAM Identity Center permission set. More specifically, IAM Identity Center assumes an IAM role in the target account on behalf of the user, and the corresponding temporary AWS credentials are returned to the client.<br>After user logout, any existing IAM role sessions that were created by using IAM Identity Center permission sets continue based on the duration configured in the permission set. For more information, see [User authentications](https://docs.aws.amazon.com/singlesignon/latest/userguide/authconcept.html) in the IAM Identity Center User Guide.
- HTTP: `POST /logout` (success 200)
- CLI: `aws sso logout`
- boto3: `logout` (client `sso`)
- IAM actions: not listed in the Service Authorization Reference

Request (`LogoutRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `accessToken` | string | header `x-amz-sso_bearer_token` | yes | sensitive | The token issued by the `CreateToken` API call. For more information, see [CreateToken](https://docs.aws.amazon.com/singlesignon/latest/OIDCAPIReference/API_CreateToken.html) in the IAM Identity Center OIDC API Reference Guide. |

Response: none

Errors: [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sso/service/2019-06-10/sso-2019-06-10.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/reference_policies_actions-resources-contextkeys.html (no section maps operations of this service) (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/sso/2019-06-10/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/sso/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
