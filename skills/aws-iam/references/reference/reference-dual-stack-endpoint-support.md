---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_dual-stack_endpoint_support.html
---

# Dual-stack endpoint support

## Signature / Usage

Dual-stack endpoints enable clients to communicate with AWS services using either IPv4 or IPv6 addresses. Both IAM and AWS STS provide dual-stack endpoint support. For more information about how to configure your VPC for dual-stack mode, see [IPv6 support for your VPC](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-migrate-ipv6.html) in the *Amazon VPC User Guide*.

If you use IAM policies that include the `aws:sourceIp` or `aws:vpcSourceIp` condition keys, you need to update these policies to support IPv6 clients. For more information about IPv6 addressing for your VPCs, see [IP addressing for your VPCs and subnets](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-ip-addressing.html) in the *Amazon VPC User Guide*.

### IAM dual-stack endpoint support

IAM provides a dual-stack public endpoint that supports both IPv4 and IPv6 clients. The IAM dual-stack public endpoint can also be accessed privately from your virtual private cloud (VPC) using AWS PrivateLink. For more information about creating private interface VPC endpoints for IAM, see [Create a VPC endpoint for IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_iam_vpc_endpoint_create.html).

The IAM dual-stack public endpoint is `https://iam.global.api.aws`. 

The IAM public endpoint at `https://iam.amazonaws.com`, unlike the dual-stack public endpoint, supports only IPv4 clients. When accessed privately from your VPC using AWS PrivateLink, the IAM public endpoint can support both IPv4 and IPv6 clients.

### AWS STS dual-stack endpoint support

AWS STS provides dual-stack regional endpoints that support both IPv4 and IPv6 clients. The AWS STS dual-stack regional endpoints can also be accessed privately from your virtual private cloud (VPC) using AWS PrivateLink. For more information about creating private interface VPC endpoints for AWS STS, see [Create a VPC endpoint for AWS STS](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_sts_vpc_endpoint_create.html).

The following table shows the AWS STS dual-stack regional endpoints by partition:

> [!NOTE]
> FIPS endpoints only apply to US and Canada regions.

**Limitations**  
The following limitations apply to AWS STS dual-stack endpoint support:
- IPv6 clients are not supported on the global endpoint `https://sts.amazonaws.com`. You must use dual-stack regional endpoints for IPv6 client support.
- IPv6-only AWS STS VPC endpoints are not supported. VPC endpoints can be configured for IPv4 or dual-stack connectivity.

Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_aws_deny-ip.html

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

## Options / Props

### AWS STS dual-stack endpoint support

| Partition | Dual-stack endpoint URL | 
| --- | --- | 
| Commercial AWS Regions | **Regular endpoints:** `https://sts.{{<region>}}.api.aws`<br />**FIPS endpoints:** `https://sts-fips.{{<region>}}.api.aws` | 
| AWS GovCloud (US) Regions | **Regular endpoints:** `https://sts.{{<region>}}.api.aws` | 
| China Regions | **Regular endpoints:** `https://sts.{{<region>}}.api.amazonwebservices.com.cn` | 

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_dual-stack_endpoint_support.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_dual-stack_endpoint_support.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_aws_deny-ip.html (retrieved 2026-12-02): the source page has no code; this policy uses `aws:SourceIp`, one of the condition keys that the page says must be updated to support IPv6 clients. The donor page is in the `access-management` category.
- The borrowed policy is intentionally broad (`"Action": "*"`, `"Resource": "*"`) because it denies every action from outside the listed IPv4 ranges; it grants no permission by itself, and the ranges shown are placeholders to scope before real use. It lists IPv4 ranges only, and the page above says to update such policies for IPv6 clients.

## Related

- [reference](./README.md)
- [Interface VPC endpoints](./reference-interface-vpc-endpoints.md)
- [AWS: Denies access to AWS based on the source IP](../access-management/reference-policies-examples-aws-deny-ip.md)
