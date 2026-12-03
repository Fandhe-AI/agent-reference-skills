---
source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/security.html
---

# Security in CloudFormation

## Signature / Usage

Cloud security at AWS is the highest priority. As an AWS customer, you benefit from data centers and network architectures that are built to meet the requirements of the most security-sensitive organizations.

Security is a shared responsibility between AWS and you. The [shared responsibility model](https://aws.amazon.com/compliance/shared-responsibility-model/) describes this as security *of* the cloud and security *in* the cloud:
- **Security of the cloud** – AWS is responsible for protecting the infrastructure that runs AWS services in the AWS Cloud. AWS also provides you with services that you can use securely. Third-party auditors regularly test and verify the effectiveness of our security as part of the [AWS Compliance Programs](https://aws.amazon.com/compliance/programs/). To learn about the compliance programs that apply to CloudFormation, see [AWS Services in Scope by Compliance Program](https://aws.amazon.com/compliance/services-in-scope/).
- **Security in the cloud** – Your responsibility is determined by the AWS service that you use. You are also responsible for other factors including the sensitivity of your data, your company’s requirements, and applicable laws and regulations.

This documentation helps you understand how to apply the shared responsibility model when using CloudFormation. The following topics show you how to configure CloudFormation to meet your security and compliance objectives. You also learn how to use other AWS services that help you to monitor and secure your CloudFormation resources.

Snippet taken from https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-protect-stacks.html

```json
{
    "Version":"2012-10-17",
    "Statement":[{
        "Effect":"Allow",
        "Action":[
            "cloudformation:UpdateTerminationProtection"
        ],
        "Resource":"*"
    }]
}
```

## Notes

- Source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/security.html (Markdown twin https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/security.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Omitted: the Topics link list (page navigation and thumbnails).
- Snippet taken from https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-protect-stacks.html (retrieved 2026-12-02): the source page has no code, so an IAM policy from the related stack protection page is borrowed because the page introduces security in CloudFormation.
- Intentionally broad: the borrowed policy uses `"Resource":"*"` for `cloudformation:UpdateTerminationProtection`; in practice scope `Resource` to specific stack ARNs.

## Related

- [overview](./README.md)
