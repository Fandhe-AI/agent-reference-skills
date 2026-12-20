---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_sagemaker.html
---

# Amazon SageMaker IAM actions, resources and condition keys (`sagemaker`) (part 4/4)

## Signature / Usage

Use `sagemaker:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `sagemaker` from the Service Authorization Reference. This prefix is split into 4 pages; each page continues the tables of the previous one.

Snippet taken from https://docs.aws.amazon.com/sagemaker/latest/dg/security_iam_id-based-policy-examples.html (lines 833-848 of its Markdown twin https://docs.aws.amazon.com/sagemaker/latest/dg/security_iam_id-based-policy-examples.md, retrieved 2026-12-01, verbatim except for the placeholder braces removed as noted below: a policy example from the service's own documentation):

Adapted (not in the official docs): the Markdown twin wraps 1 placeholder value in this policy in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "RestrictWorkteamType",
            "Effect": "Deny",
            "Action": "sagemaker:CreateLabelingJob",
            "Resource": "*",
            "Condition": {
                "StringEquals": {
                    "sagemaker:WorkteamType": "private-crowd"
                }
            }
        }
    ]
}
```

## Options / Props

### API operations and the actions they authorize (continued)

| Operation | SDK client | IAM actions |
|---|---|---|
| `InvokeEndpoint` | `sagemaker-runtime` | `sagemaker:CallWithBearerToken`, `sagemaker:InvokeEndpoint` |
| `InvokeEndpointAsync` | `sagemaker-runtime` | `sagemaker:InvokeEndpointAsync` |
| `InvokeEndpointWithResponseStream` | `sagemaker-runtime` | `sagemaker:CallWithBearerToken`, `sagemaker:InvokeEndpoint`, `sagemaker:InvokeEndpointWithResponseStream` |
| `CompleteRollout` | `sagemakerjobruntime` | `sagemaker:CallWithBearerToken`, `sagemaker:CompleteRollout` |
| `Sample` | `sagemakerjobruntime` | `sagemaker:CallWithBearerToken`, `sagemaker:Sample` |
| `SampleWithResponseStream` | `sagemakerjobruntime` | `sagemaker:CallWithBearerToken`, `sagemaker:SampleWithResponseStream` |
| `UpdateReward` | `sagemakerjobruntime` | `sagemaker:CallWithBearerToken`, `sagemaker:UpdateReward` |
| `ExecuteSamplingOperation` | `sagemakertrainingsessionruntime` | `sagemaker:ExecuteSamplingOperation` |
| `ExecuteTrainingOperation` | `sagemakertrainingsessionruntime` | `sagemaker:ExecuteTrainingOperation` |
| `GetSamplingOperationResult` | `sagemakertrainingsessionruntime` | `sagemaker:GetSamplingOperationResult` |
| `GetTrainingOperationResult` | `sagemakertrainingsessionruntime` | `sagemaker:GetTrainingOperationResult` |
| `SampleTrainingSession` | `sagemakertrainingsessionruntime` | `sagemaker:CallWithBearerToken`, `sagemaker:SampleTrainingSession` |
| `SampleTrainingSessionWithResponseStream` | `sagemakertrainingsessionruntime` | `sagemaker:CallWithBearerToken`, `sagemaker:SampleTrainingSessionWithResponseStream` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_sagemaker.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there, except the rows of "API operations and the actions they authorize" named under "Added from the actions table" below. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/sagemaker/latest/dg/security_iam_id-based-policy-examples.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/sagemaker/latest/dg/security_iam_id-based-policy-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation with the change described in the next line (code in the AWS documentation: MIT-0).
- Adapted from the official docs: in lines 833-848 the Markdown twin wraps 1 placeholder value of the policy example in double curly braces (for example `{{private-crowd}}`); only the braces were removed, leaving the values unchanged.
- Not published: the Service Authorization Reference JSON lists 27 actions, 6 action/resource-type pairs, 2 resource types, 1 condition keys for this prefix that the documentation page does not list. They are not on this page: the JSON states no license, so it is used only for a local cross-check (counts only).
- Added from the actions table: the "API operations defined by" entry of the reference does not list the following actions for these rows, but their own entries in the actions table link to the operation's API Reference page, so they are added to the row (the same mapping as the API reference pages generated from the service models). `InvokeEndpointWithResponseStream` (SDK client `sagemaker-runtime`): `sagemaker:InvokeEndpointWithResponseStream` (linked to https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_runtime_InvokeEndpointWithResponseStream.html).
- API operations without an entry: the "API operations defined by" section of the reference has 439 entries for this prefix (the rows of "API operations and the actions they authorize"). For 31 further operations of the service API, the actions table links a same-named action to the operation's API Reference page; the section has no entry for them, so they have no row here. The API reference pages generated from the service models show those actions on the operation's `IAM actions` line.
- Other parts of this prefix: [sagemaker-1.md](sagemaker-1.md), [sagemaker-2.md](sagemaker-2.md), [sagemaker-3.md](sagemaker-3.md).

## Related

- [README](README.md)
