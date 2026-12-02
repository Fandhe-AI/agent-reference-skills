---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/account-access-runtime/service/2018-05-10/account-access-runtime-2018-05-10.json
---

# Account Access Runtime operations (account-access-runtime)

## Signature / Usage

Operations of `account-access-runtime` (sdkId `Account Access Runtime`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `GetRoleCredentials`, built from the `smithy.api#http` trait; no values or body.

```http
GET /access/credentials HTTP/1.1
```

## Options / Props

### `GetRoleCredentials`

- Returns temporary Amazon Web Services credentials for a role that you are entitled to assume within a tenant. You can use these credentials for programmatic access with the CLI or an Amazon Web Services SDK. If you aren't entitled to the role, the request fails with an `AccessDeniedException` error.
- HTTP: `GET /access/credentials` (success 200)
- CLI: `aws account-access-runtime get-role-credentials`
- boto3: `get_role_credentials` (client `account-access-runtime`)
- IAM actions: not listed in the Service Authorization Reference
- Read-only

Request (`GetRoleCredentialsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `tenantId` | string | query `tenantId` | yes | length 3..24; pattern `^[a-z0-9-]+$` | The identifier of the tenant that the request applies to. A tenant ID begins with `aa-` and is 3 to 24 characters long. It can contain lowercase letters, numbers, and hyphens. |
| `roleArn` | string | query `roleArn` | yes |  | The Amazon Resource Name (ARN) of the role to retrieve credentials for. You must be entitled to assume this role. |
| `accessType` | [AccessType](shapes-1.md#accesstype) | query `accessType` | yes |  | The type of access to request for the role. Specify `PROGRAMMATIC_ACCESS` to receive access key credentials for use with the CLI or an Amazon Web Services SDK. |
| `sessionName` | string | query `sessionName` | no | pattern `^[a-zA-Z0-9_+=,.@-]{2,64}$` | An optional name for the role session. The name can be 2 to 64 characters and can contain alphanumeric characters and the following symbols: plus (+), equal (=), comma (,), period (.), at (@), and hyphen (-). The session name appears in CloudTrail logs for the assumed role session. |
| `sessionDuration` | integer | query `sessionDuration` | no |  | The duration, in seconds, that the returned credentials remain valid. If you don't specify a value, the service uses the default session duration. The maximum value can't exceed the maximum session duration configured for the role. |

Response (`GetRoleCredentialsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `credentialsDetails` | [CredentialsDetails](shapes-1.md#credentialsdetails) | body | sensitive | The temporary credentials that the service returns for the requested role. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListRoles`

- Returns the roles that you are entitled to access within a tenant. The results are paginated. Use a returned role with `GetRoleCredentials` to obtain temporary credentials.
- HTTP: `GET /access` (success 200)
- CLI: `aws account-access-runtime list-roles`
- boto3: `list_roles` (client `account-access-runtime`)
- IAM actions: not listed in the Service Authorization Reference
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `roles`
- Read-only

Request (`ListRolesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `tenantId` | string | query `tenantId` | yes | length 3..24; pattern `^[a-z0-9-]+$` | The identifier of the tenant whose roles you want to list. A tenant ID begins with `aa-` and is 3 to 24 characters long. It can contain lowercase letters, numbers, and hyphens. |
| `maxResults` | integer | query `maxResults` | no |  | The maximum number of roles to return in a single response. If more roles are available than the specified value, the response includes a `nextToken` value that you can use to retrieve the next page of results. If you don't specify a value, the service uses a default page size. |
| `nextToken` | string | query `nextToken` | no |  | The pagination token from a previous `ListRoles` response. Use it to retrieve the next page of results. Omit this parameter on the first call. |

Response (`ListRolesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `roles` | list<[AccessDetails](shapes-1.md#accessdetails)> | body |  | The list of roles that you can access in the tenant. Each entry describes an Amazon Web Services account and a role. |
| `nextToken` | string | body |  | The pagination token to include in a subsequent `ListRoles` request to retrieve the next page of results. This value is absent when there are no more results to return. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/account-access-runtime/service/2018-05-10/account-access-runtime-2018-05-10.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/reference_policies_actions-resources-contextkeys.html (no section maps operations of this service) (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/account-access-runtime/2018-05-10/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/account-access-runtime/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
