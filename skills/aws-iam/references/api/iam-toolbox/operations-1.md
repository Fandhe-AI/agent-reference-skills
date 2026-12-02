---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/iam-toolbox/service/2018-05-10/iam-toolbox-2018-05-10.json
---

# IAM Toolbox (Preview) operations (iam-toolbox)

## Signature / Usage

Operations of `iam-toolbox` (sdkId `IAM Toolbox`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `GetRequestAuthorizationDetails`

- Retrieves the authorization details for a specific access denied request. The details include the request context, the evaluations performed, and the policies that were evaluated.<br>Use this operation to understand why a request was denied. Supported services include an authorization ID in the access denied error message. Pass that ID to this operation to retrieve the details.<br>To retrieve the content for a policy in the `policies` list, call `GetRequestAuthorizationPolicy`.<br>Authorization details are available for at least 24 hours after the denial.<br>To use this operation, you must have the `iam:GetRequestAuthorizationDetails` permission.
- HTTP: `GET /authorization-details/{authorizationId}`
- CLI: `aws iam-toolbox get-request-authorization-details`
- boto3: `get_request_authorization_details` (client `iam-toolbox`)
- IAM actions: `iam:GetRequestAuthorizationDetails`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `evaluations`
- Read-only

Request (`GetRequestAuthorizationDetailsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `authorizationId` | string | uri | yes | length ..256; pattern `^[0123456789abcdefghijklmnopqrstuvwxyz]+$` | The authorization ID received in the access denied error message. This ID identifies the specific request to retrieve details for. |
| `nextToken` | string | query `nextToken` | no |  | The pagination token from a previous call, used to retrieve the next page of evaluations. Omit this value on the first call. |

Response (`GetRequestAuthorizationDetailsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `requestContext` | map<string, document> | body |  | The request context is the set of context keys and values that apply to the entire request and are shared by all evaluations. |
| `evaluations` | list<[Evaluation](shapes-1.md#evaluation)> | body |  | The list of evaluations for this request. Each evaluation shows how a single action and resource pair was evaluated. This includes the context, the effect, and any policies that matched. |
| `policies` | list<[PolicyInfo](shapes-1.md#policyinfo)> | body |  | The list of policies that were evaluated. |
| `nextToken` | string | body |  | The pagination token for retrieving the next page of evaluations. This value is absent when there are no more results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetRequestAuthorizationPolicy`

- Retrieves a policy that was evaluated for a specific access denied request. The operation returns the structured JSON document of the policy that was captured with the original authorization request. It doesn't retrieve the current version of the policy.<br>For some AWS services and policy types, the returned policy document includes all actions relevant to the service that processed the denied request, but might omit actions for other services.<br>Specify the authorization ID from the access denied error message and the policy URI returned by `GetRequestAuthorizationDetails` for the same authorization ID.<br>Access depends on the account and organization recorded for the principal that made the denied request. If an organization was recorded, the calling principal must belong to that organization. Otherwise, the calling principal must belong to the recorded account.<br>To use this operation, you must have the `iam:GetRequestAuthorizationPolicy` permission.
- HTTP: `GET /authorization-details/{authorizationId}/policy`
- CLI: `aws iam-toolbox get-request-authorization-policy`
- boto3: `get_request_authorization_policy` (client `iam-toolbox`)
- IAM actions: `iam:GetRequestAuthorizationPolicy`
- Read-only

Request (`GetRequestAuthorizationPolicyInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `authorizationId` | string | uri | yes | length ..256; pattern `^[0123456789abcdefghijklmnopqrstuvwxyz]+$` | The authorization ID received in the access denied error message. This ID identifies the request whose evaluated policy you want to retrieve. |
| `policyUri` | string | query `policyUri` | yes | length 1..2048 | The URI of the policy to retrieve. Use the `uri` value from the `policies` list returned by `GetRequestAuthorizationDetails` for the same authorization ID. |

Response (`GetRequestAuthorizationPolicyOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `policyDocument` | document | body |  | The policy document evaluated for the denied request, returned as a JSON object.<br>For some AWS services and policy types, this document includes all actions relevant to the service that processed the denied request, but might omit actions for other services. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `GetRequestAuthorizationPolicy`, lines 1263-1282 of the model file, verbatim): Retrieve the policy for an explicitly denied request

```json
          {
            "title": "Retrieve the policy for an explicitly denied request",
            "input": {
              "authorizationId": "1a2b3c4d5e6f7g8h9i0j1k2l3",
              "policyUri": "arn:aws:iam::aws:policy/AWSDenyAll"
            },
            "output": {
              "policyDocument": {
                "Version": "2012-10-17",
                "Statement": [
                  {
                    "Sid": "DenyAll",
                    "Effect": "Deny",
                    "Action": "*",
                    "Resource": "*"
                  }
                ]
              }
            }
          }
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/iam-toolbox/service/2018-05-10/iam-toolbox-2018-05-10.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_iam.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/iam-toolbox/2018-05-10/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/iam-toolbox/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
