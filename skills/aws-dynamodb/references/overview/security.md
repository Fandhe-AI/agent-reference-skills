---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/security.html
---

# Security and compliance in Amazon DynamoDB

## Signature / Usage

Cloud security at AWS is the highest priority. As an AWS customer, you benefit from a data center and network architecture that is built to meet the requirements of the most security-sensitive organizations.

Security is a shared responsibility between AWS and you. The [shared responsibility model](https://aws.amazon.com/compliance/shared-responsibility-model/) describes this as security *of* the cloud and security *in* the cloud:
- **Security of the cloud** – AWS is responsible for protecting the infrastructure that runs AWS services in the AWS Cloud. AWS also provides you with services that you can use securely. The effectiveness of our security is regularly tested and verified by third-party auditors as part of the [AWS compliance programs](https://aws.amazon.com/compliance/programs/). To learn about the compliance programs that apply to DynamoDB, see [AWS Services in Scope by Compliance Program](https://aws.amazon.com/compliance/services-in-scope/).
- **Security in the cloud** – Your responsibility is determined by the AWS service that you use. You are also responsible for other factors including the sensitivity of your data, your organization’s requirements, and applicable laws and regulations.

This documentation will help you understand how to apply the shared responsibility model when using DynamoDB. The following topics show you how to configure DynamoDB to meet your security and compliance objectives. You'll also learn how to use other AWS services that can help you to monitor and secure your DynamoDB resources.

Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/iam-policy-specific-table-indexes.html

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "AccessTableAllIndexesOnBooks",
            "Effect": "Allow",
            "Action": [
              "dynamodb:PutItem",
              "dynamodb:UpdateItem",
              "dynamodb:DeleteItem",
              "dynamodb:BatchWriteItem",
              "dynamodb:GetItem",
              "dynamodb:BatchGetItem",
              "dynamodb:Scan",
              "dynamodb:Query",
              "dynamodb:ConditionCheckItem"
            ],
            "Resource": [
                "arn:aws:dynamodb:us-west-2:123456789012:table/Books",
                "arn:aws:dynamodb:us-west-2:123456789012:table/Books/index/*"
            ]
        }
    ]
}
```

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/security.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/security.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/iam-policy-specific-table-indexes.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed because the page introduces security and access management for DynamoDB and the borrowed identity-based policy limits access to one table and its indexes (no `*` action or resource).
- IAM policy syntax and the other IAM topics are covered by the aws-iam skill; this skill covers the `dynamodb:` actions in references/iam-actions/.

## Related

- [overview](./README.md)
- [introduction](./introduction.md)
- [migration-guide](./migration-guide.md)
- [gettingstarteddynamodb](./gettingstarteddynamodb.md)
- [capacity-mode](./capacity-mode.md)
- [dax](./dax.md)
