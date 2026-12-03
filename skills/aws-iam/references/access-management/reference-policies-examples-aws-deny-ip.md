---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_aws_deny-ip.html
---

# AWS: Denies access to AWS based on the source IP

## Signature / Usage

This example shows how you might create an identity-based policy that denies access to all AWS actions in the account when the request comes from *principals* outside the specified IP range. The policy is useful when the IP addresses for your company are within the specified ranges. In this example, the request will be denied unless it originates from the CIDR range 192.0.2.0/24 or 203.0.113.0/24. The policy does not deny requests made by AWS services using [Forward access sessions](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_forward_access_sessions.html) only when the original requester’s IP address is preserved; see Notes.

Be careful using negative conditions in the same policy statement as `"Effect": "Deny"`. When you do, the actions specified in the policy statement are explicitly denied in all conditions *except* for the ones specified.

> [!IMPORTANT]
> This policy does not allow any actions. Use this policy in combination with other policies that allow specific actions. 

When other policies allow actions, principals can make requests from within the IP address range. An AWS service can also make requests using the principal's credentials. When a principal makes a request from outside the IP range, the request is denied.

For more information about using the `aws:SourceIp` condition key, including information about when `aws:SourceIp` may not work in your policy, see [AWS global condition context keys](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.html).

### JSON

```json
{
    "Version":"2012-10-17",
    "Statement": {
        "Effect": "Deny",
        "Action": "*",
        "Resource": "*",
        "Condition": {
            "NotIpAddress": {
                "aws:SourceIp": [
                    "{{192.0.2.0/24}}",
                    "{{203.0.113.0/24}}"
                ]
            }
        }
    }
}
```

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_aws_deny-ip.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_aws_deny-ip.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Caution: the `Deny` statements use `"Action": "*"` and `"Resource": "*"`, limited only by their `Condition`; they are intentionally broad official examples, so check the condition and the identities they are attached to before real use.
- Corrected from the official docs: the source says "as the original requester’s IP address is preserved"; the source gives this as the reason the policy does not deny forward access sessions (FAS) requests, but it holds only where the IP is preserved. The policy has no FAS exception, so requests through a VPC endpoint (where `aws:SourceIp` is not available) or from AWS services that call with their own IP are evaluated by the `NotIpAddress` Deny and can be denied. A network-condition Deny needs an exception for FAS requests: use `aws:ViaAWSService` (all FAS requests) or `aws:CalledVia` (specific services). `aws:SourceVpc` / `aws:SourceVpce` can exempt only direct requests through a given VPC endpoint; their values from the original request are not carried into FAS requests, so they cannot exempt FAS. See [Forward access sessions](./access-forward-access-sessions.md).

## Related

- [access-management](./README.md)
- [Example IAM identity-based policies](./access-policies-examples.md)
- [AWS: Denies access to AWS based on the requested Region](./reference-policies-examples-aws-deny-requested-region.md)
- [AWS: Deny access to Amazon S3 resources outside your account except AWS Data Exchange](./reference-policies-examples-resource-account-data-exch.md)
