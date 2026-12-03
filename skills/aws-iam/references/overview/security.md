---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/security.html
---

# Security in IAM and AWS STS

## Signature / Usage

Cloud security at AWS is the highest priority. As an AWS customer, you benefit from data centers and network architectures that are built to meet the requirements of the most security-sensitive organizations.

Security is a shared responsibility between AWS and you. The [shared responsibility model](https://aws.amazon.com/compliance/shared-responsibility-model/) describes this as security *of* the cloud and security *in* the cloud:

- **Security of the cloud** – AWS is responsible for protecting the infrastructure that runs AWS services in the AWS Cloud. AWS also provides you with services that you can use securely. Third-party auditors regularly test and verify the effectiveness of our security as part of the [AWS Compliance Programs](https://aws.amazon.com/compliance/programs/). To learn about the compliance programs that apply to AWS Identity and Access Management (IAM), see [AWS Services in Scope by Compliance Program](https://aws.amazon.com/compliance/services-in-scope/).
- **Security in the cloud** – Your responsibility is determined by the AWS service that you use. You are also responsible for other factors including the sensitivity of your data, your company's requirements, and applicable laws and regulations.

This documentation helps you understand how to apply the shared responsibility model when using AWS Identity and Access Management (IAM) and AWS Security Token Service (AWS STS). The following topics show you how to configure IAM and AWS STS to meet your security and compliance objectives. You also learn how to use other AWS services that help you to monitor and secure your IAM resources.

Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/security-iam-awsmanpol.html

```json
{
  "Version":"2012-10-17",
  "Statement": [
    {
      "Sid": "IAMAccessAnalyzerReadOnlyAccess",
      "Effect": "Allow",
      "Action": [
        "access-analyzer:CheckAccessNotGranted",
        "access-analyzer:CheckNoNewAccess",
        "access-analyzer:Get*",
        "access-analyzer:List*",
        "access-analyzer:ValidatePolicy"
      ],
      "Resource": "*"
    }
  ]
}
```

### Security best practices and use cases in AWS Identity and Access Management

AWS Identity and Access Management (IAM) offers several security features to consider as you develop and implement your own security policies. The following best practices are general guidelines and don't represent a complete security solution.

These best practices may not be appropriate or sufficient for your specific environment. Therefore, treat them as helpful considerations rather than requirements.

To get the most out of IAM, take the time to learn the recommended best practices. One effective way to do this is to see how IAM is used in real-world scenarios to work with other AWS services.

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/security.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/security.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices-use-cases.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices-use-cases.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01): merged as "Security best practices and use cases in AWS Identity and Access Management" (decision 2026-12-02).
- Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/security-iam-awsmanpol.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed because the page lists AWS managed policies among its topics, and the borrowed policy is the `IAMAccessAnalyzerReadOnlyAccess` managed policy from that page.
- Caution: the borrowed policy uses `"Resource": "*"`; it is an AWS managed policy example that is intentionally broad (read-only access-analyzer actions) and must be narrowed for real use.
- Omitted: the Topics link list of "Security in IAM and AWS STS" and of "Security best practices and use cases in AWS Identity and Access Management" (page navigation).

## Related

- [overview](./README.md)
- [Access management for AWS resources](./access.md)
- [Using AWS Identity and Access Management Access Analyzer](./what-is-access-analyzer.md)
