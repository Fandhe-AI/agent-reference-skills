---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/securityhub/service/2018-10-26/securityhub-2018-10-26.json
---

# AWS SecurityHub operations (securityhub) (part 5/5)

## Signature / Usage

Operations of `securityhub` (sdkId `SecurityHub`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `UpdateSecurityHubV2`, built from the `smithy.api#http` trait; no values or body.

```http
PATCH /hubv2 HTTP/1.1
```

## Options / Props

### `UpdateSecurityHubV2`

- Changes the Security Hub plan for your account in the current Amazon Web Services Region. To change the plan, you must first enable Security Hub by calling `EnableSecurityHubV2`.<br>The operation is idempotent: if the account already uses the plan that you specify, no change is made. If another request changes the plan at the same time, the request fails with a `ConflictException`, and you can retry it. After a successful request, `DescribeSecurityHubV2` can take a short time to return the new plan.<br>If an organization policy sets a plan for your account in the current Amazon Web Services Region, you must specify that same plan. To use a different plan, update the organization policy.<br>Some opt-in features, such as `NETWORK_SCANNING`, are available only with the `SECURITYHUB_ESSENTIALS` plan. When you change the plan to `SECURITYHUB`, Security Hub disables these features first, which requires permission to call the `DisableSecurityHubFeatureV2` operation; if a feature can't be disabled, for example because an organization policy manages it, the request fails with a `ConflictException` and the plan doesn't change.
- HTTP: `PATCH /hubv2` (success 200)
- CLI: `aws securityhub update-security-hub-v2`
- boto3: `update_security_hub_v2` (client `securityhub`)
- IAM actions: `securityhub:UpdateSecurityHubV2`

Request (`UpdateSecurityHubV2Request`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `SecurityHubPlan` | [SecurityHubPlan](shapes-9.md#securityhubplan) | body | yes |  | The Security Hub plan to use for the account in the current Amazon Web Services Region. Valid values are the following:<br>- `SECURITYHUB` - The standard Security Hub plan.<br>- `SECURITYHUB_ESSENTIALS` - The Security Hub Essentials plan, which includes opt-in capabilities you can use, such as network scanning (`NETWORK_SCANNING`), that aren't available with the `SECURITYHUB` plan. |

Response (`UpdateSecurityHubV2Response`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `HubV2Arn` | string | body | pattern `\S` | The ARN of the service resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-5.md#conflictexception), [`InternalServerException`](shapes-6.md#internalserverexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`ValidationException`](shapes-8.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/securityhub/service/2018-10-26/securityhub-2018-10-26.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_securityhub.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/securityhub/2018-10-26/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/securityhub/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
