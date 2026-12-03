---
source: https://docs.aws.amazon.com/lambda/latest/dg/lambda-security.html
---

# Security in AWS Lambda

## Signature / Usage

This chapter covers security, governance, and compliance for AWS Lambda. The data protection, compliance, resilience, and infrastructure security guidance applies to all Lambda compute types. Access control and encryption have compute-type-specific details: for Lambda Web Functions, see [Lambda Web Function permissions](https://docs.aws.amazon.com/lambda/latest/dg/web-functions-permissions.html), [Lambda Web Function endpoint access control](https://docs.aws.amazon.com/lambda/latest/dg/web-functions-endpoint-access-control.html), and [Encryption at rest for Web Functions](https://docs.aws.amazon.com/lambda/latest/dg/web-functions-encryption.html); for Lambda MicroVMs, see [Security and permissions](https://docs.aws.amazon.com/lambda/latest/dg/microvms-security.html). The remaining topics in this chapter describe Lambda Event Functions.

Cloud security at AWS is the highest priority. As an AWS customer, you benefit from a data center and network architecture that is built to meet the requirements of the most security-sensitive organizations.

Security is a shared responsibility between AWS and you. The [shared responsibility model](https://aws.amazon.com/compliance/shared-responsibility-model/) describes this as security *of* the cloud and security *in* the cloud:
- **Security of the cloud** – AWS is responsible for protecting the infrastructure that runs AWS services in the AWS Cloud. AWS also provides you with services that you can use securely. Third-party auditors regularly test and verify the effectiveness of our security as part of the [AWS compliance programs](https://aws.amazon.com/compliance/programs/). To learn about the compliance programs that apply to AWS Lambda, see [AWS services in Scope by Compliance Program](https://aws.amazon.com/compliance/services-in-scope/).
- **Security in the cloud** – Your responsibility is determined by the AWS service that you use. You are also responsible for other factors including the sensitivity of your data, your company's requirements, and applicable laws and regulations. 

This documentation helps you understand how to apply the shared responsibility model when using Lambda. The following topics show you how to configure Lambda to meet your security and compliance objectives. You also learn how to use other AWS services that help you to monitor and secure your Lambda resources. Topics include [compliance validation](https://docs.aws.amazon.com/lambda/latest/dg/security-compliance.html), [data protection](https://docs.aws.amazon.com/lambda/latest/dg/security-dataprotection.html), [identity and access management](https://docs.aws.amazon.com/lambda/latest/dg/security-iam.html), [interface VPC endpoints](https://docs.aws.amazon.com/lambda/latest/dg/security-public-endpoints.html), and [resilience](https://docs.aws.amazon.com/lambda/latest/dg/security-resilience.html).

For more information about applying security principles to Lambda applications, see [Security](https://serverlessland.com/content/service/lambda/guides/aws-lambda-operator-guide/security-ops) in Serverless Land.

Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/lambda-intro-execution-role.html

```
aws iam attach-role-policy --role-name lambda-ex --policy-arn arn:aws:iam::aws:policy/service-role/AWSLambdaBasicExecutionRole
```

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/lambda-security.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/lambda-security.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/lambda-intro-execution-role.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed because the page introduces security in Lambda, and the borrowed command attaches an AWS managed policy to a function execution role.
- Omitted: the Topics link list (page navigation).

## Related

- [overview](./README.md)
- [welcome](./welcome.md)
- [lambda-functions-chapter](./lambda-functions-chapter.md)
