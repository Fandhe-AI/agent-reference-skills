---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/coda-access/service/2026-10-07/coda-access-2026-10-07.json
---

# AWS IAM CODA Access operations (coda-access)

## Signature / Usage

Operations of `coda-access` (sdkId `CODA Access`, protocol `awsJson1_0`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `IssueGrantContext`, built from the `awsJson1_0` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: CODAAccess_20261007.IssueGrantContext
```

## Options / Props

### `IssueGrantContext`

- Returns a grant context for a capability grant. To assume the grant's role, call the STS AssumeRole operation with the grant context's `RoleArn` as the role to assume and its `ProvidedContext` as an entry in `ProvidedContexts`. You must have permission for `sts:AssumeRole` and `sts:SetContext` on the role.<br>The access group's resource policy must allow you, and the grant must be associated with the access group. The grant must be `ACTIVE` and of type `DELEGATION_AND_ACCESS`, and its delegation must be `ACCEPTED` and not about to expire. Otherwise, or if the access group or the grant does not exist or is not in your account, the operation fails with `AccessDeniedException`. The session context mapping of your account must set `Operator` and `OperatorEntity`, and both must resolve for the calling principal; otherwise, the operation fails with `ValidationException`.<br>The grant context is valid only for the calling principal and only for the role in its `RoleArn`. The session that you obtain lasts up to 1 hour and ends no later than the delegation's `ExpiresAt`. IAM CODA does not issue credentials, and a grant context does not guarantee that the role's trust policy allows you to assume the role. Each call returns a new grant context, and an unused grant context expires.
- HTTP: `POST /` with `X-Amz-Target: CODAAccess_20261007.IssueGrantContext`
- CLI: `aws coda-access issue-grant-context`
- boto3: `issue_grant_context` (client `coda-access`)
- IAM actions: `coda-access:IssueGrantContext`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `sts:AssumeRole`, `sts:SetContext`

Request (`IssueGrantContextInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccessGroupArn` | string | yes | length 1..1011; pattern `^arn:aws[a-z0-9-]*:coda::[0-9]{12}:access-group/[a-z0-9]{1,64}$` | The ARN of the access group to issue the grant context for. |
| `CapabilityGrantArn` | string | yes | length 1..1011; pattern `^arn:aws[a-z0-9-]*:coda::[0-9]{12}:capability-grant/[a-z0-9]{1,64}$` | The ARN of the capability grant to issue the grant context for. |

Response (`IssueGrantContextOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GrantContext` | [GrantContext](shapes-1.md#grantcontext) |  | The issued grant context. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/coda-access/service/2026-10-07/coda-access-2026-10-07.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_coda-access.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation. "Also named in the description" lists permissions that the operation's own description names but the reference does not map to it.
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/coda-access/2026-10-07/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/coda-access/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
