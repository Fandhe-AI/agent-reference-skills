---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/iam-toolbox/service/2018-05-10/iam-toolbox-2018-05-10.json
---

# IAM Toolbox operations (iam-toolbox)

## Signature / Usage

Operations of `iam-toolbox` (sdkId `IAM Toolbox`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `GetRequestAuthorizationDetails`

- Retrieves the authorization details for a specific access denied request. The details include the request context, the evaluations performed, and the policies that were evaluated.<br>Use this operation to understand why a request was denied. Supported services include an authorization ID in the access denied error message. Pass that ID to this operation to retrieve the details.<br>To retrieve the content for a policy in the `policies` list, call `GetRequestAuthorizationPolicy`.<br>To test how the request would evaluate with one or more replacement policy documents, call `TestRequestAuthorizationPolicies`.<br>Authorization details are available for at least 24 hours after the denial.<br>To use this operation, you must have the `iam:GetRequestAuthorizationDetails` permission.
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

- Retrieves a policy that was evaluated for a specific access denied request. The operation returns the structured JSON document of the policy that was captured with the original authorization request. It doesn't retrieve the current version of the policy.<br>For some AWS services and policy types, IAM might internally use an optimized version of the policy. The optimized policy contains only the parts of the policy that are necessary to evaluate the request. The optimization doesn't change the result of the evaluation. The returned policy document can differ from the original policy in the following ways:<br>- Statements that apply to services that aren't involved in the authorization might be missing.<br>- In the statements that remain, the `Action` element might list only the actions required by the service to authorize your request.<br>- If no statement is necessary to evaluate the request, IAM might replace the entire content of the policy with a single statement that has the `Sid` value `DummyImplicitDeny`. This statement uses `"Effect": "Allow"` with `"NotAction": "*"`, so it allows nothing.<br>A `DummyImplicitDeny` statement doesn't mean that your policy is empty. Don't conclude from an optimized policy that a statement is missing from your policy, and don't use the returned document as a new version of the policy. To see the complete policy, use its source or its current version.<br>Specify the authorization ID from the access denied error message and the policy URI returned by `GetRequestAuthorizationDetails` for the same authorization ID.<br>To call `GetRequestAuthorizationPolicy`, the calling principal must belong to the organization recorded for the principal that made the denied request. If no organization was recorded, the calling principal must belong to the recorded account.<br>To use this operation, you must have the `iam:GetRequestAuthorizationPolicy` permission.
- HTTP: `GET /authorization-details/{authorizationId}/policy`
- CLI: `aws iam-toolbox get-request-authorization-policy`
- boto3: `get_request_authorization_policy` (client `iam-toolbox`)
- IAM actions: `iam:GetRequestAuthorizationPolicy`
- Read-only

Request (`GetRequestAuthorizationPolicyInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `authorizationId` | string | uri | yes | length ..256; pattern `^[0123456789abcdefghijklmnopqrstuvwxyz]+$` | The authorization ID received in the access denied error message. This ID identifies the request whose evaluated policy you want to retrieve. |
| `policyUri` | string | query `policyUri` | yes | length 1..2048 | The URI that identifies the policy to retrieve. Use the `uri` value from the `policies` list returned by `GetRequestAuthorizationDetails` for the same authorization ID. For a managed policy, the URI is the policy ARN. For an inline policy, the URI is an identifier generated by AWS. |

Response (`GetRequestAuthorizationPolicyOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `policyDocument` | document | body |  | The policy document evaluated for the denied request, returned as a JSON object.<br>For some AWS services and policy types, this document might be an optimized version of the policy. Statements that apply to services that aren't involved in the authorization might be missing, and the `Action` element of the remaining statements might list only the actions required by the service to authorize your request. If no statement is necessary to evaluate the request, IAM might replace the entire content of the policy with a single statement that has the `Sid` value `DummyImplicitDeny`. This statement allows nothing, and doesn't mean that your policy is empty. The optimization doesn't change the result of the evaluation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `GetRequestAuthorizationPolicy`, lines 1266-1285 of the model file, verbatim): Retrieve the policy for an explicitly denied request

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

### `TestRequestAuthorizationPolicies`

- Re-evaluates a copy of a captured authorization request after replacing one or more policies that were evaluated for the request. The operation uses the replacement documents that you provide and the captured versions of policies that you don't replace.<br>This operation doesn't update any policy, change the captured authorization data, or make the original AWS API request.<br>For each replacement, specify a policy URI returned by `GetRequestAuthorizationDetails` for the same authorization ID. For a managed policy, the URI is the policy ARN. For an inline policy, the URI is an identifier generated by AWS. Provide a complete replacement policy document as a JSON object. You can replace up to 10 policies in one request.<br>Returns the request context and the evaluations the service produces with the replacement documents and the captured versions of policies that you don't replace. The response doesn't include the policy list. Call `GetRequestAuthorizationDetails` to retrieve the original policy list.<br>To call `TestRequestAuthorizationPolicies`, the calling principal must belong to the organization recorded for the principal that made the denied request. If no organization was recorded, the calling principal must belong to the recorded account.<br>To use this operation, you must have the `iam:TestRequestAuthorizationPolicies` permission.
- HTTP: `POST /authorization-details/{authorizationId}/test`
- CLI: `aws iam-toolbox test-request-authorization-policies`
- boto3: `test_request_authorization_policies` (client `iam-toolbox`)
- IAM actions: `iam:TestRequestAuthorizationPolicies`

Request (`TestRequestAuthorizationPoliciesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `authorizationId` | string | uri | yes | length ..256; pattern `^[0123456789abcdefghijklmnopqrstuvwxyz]+$` | The authorization ID received in the access denied error message. This ID identifies the request to test. |
| `policyOverrides` | list<[PolicyOverride](shapes-1.md#policyoverride)> | body | yes | length 1..10 | One to 10 policy replacements to use for the test. Each policy URI must be unique and must come from `GetRequestAuthorizationDetails` for the same authorization ID. |

Response (`TestRequestAuthorizationPoliciesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `requestContext` | map<string, document> | body |  | The request context for the captured authorization request. |
| `evaluations` | list<[Evaluation](shapes-1.md#evaluation)> | body |  | The evaluations produced with the replacement documents and the captured versions of policies that you don't replace. Each evaluation shows how a single action and resource pair was evaluated, including the context, effect, checks, and any policies that matched. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/iam-toolbox/service/2018-05-10/iam-toolbox-2018-05-10.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_iam.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/iam-toolbox/2018-05-10/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/iam-toolbox/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
