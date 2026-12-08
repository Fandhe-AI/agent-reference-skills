---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-integrations.html
---

# S3 Access Grants integrations

## Signature / Usage

S3 Access Grants can be used with the following AWS services and features. This page will be updated as new integrations become available.

> [!TIP]
> This [AWS workshop for S3 Access Grants](https://catalog.us-east-1.prod.workshops.aws/workshops/77b0af63-6ad2-4c94-bfc0-270eb9358c7a/en-US/0-getting-started) walks you through using S3 Access Grants with AWS Identity and Access Management (IAM) users, IAM Identity Center users, Amazon EMR, and AWS Transfer Family.

**Amazon Athena**
[Using IAM Identity Center enabled Athena workgroups](https://docs.aws.amazon.com/athena/latest/ug/workgroups-identity-center.html)

**Amazon EMR**
[Launch an Amazon EMR cluster with S3 Access Grants](https://docs.aws.amazon.com/emr/latest/ManagementGuide/emr-access-grants.html)

**Amazon EMR on EKS**
[Launch an Amazon EMR on EKS cluster with S3 Access Grants](https://docs.aws.amazon.com/emr/latest/EMR-on-EKS-DevelopmentGuide/access-grants.html)

**Amazon EMR Serverless application**
[Launch an Amazon EMR Serverless application with S3 Access Grants](https://docs.aws.amazon.com/emr/latest/EMR-Serverless-UserGuide/access-grants.html)

**Amazon Redshift**
[Amazon Redshift integration with Amazon S3 Access Grants](https://docs.aws.amazon.com/redshift/latest/mgmt/redshift-iam-access-control-sso-s3idc.html)

**Amazon SageMaker AI Studio**
[Adding Amazon S3 data to Amazon SageMaker AI Unified Studio](https://docs.aws.amazon.com/sagemaker-unified-studio/latest/userguide/adding-existing-s3-data.html)
Using S3 Access Grants in Amazon SageMaker AI Unified Studio, you can share your Amazon S3 data in multiple projects. To enable granting access to data using S3 Access Grants, an S3 Access Grants instance is required. Amazon SageMaker AI Unified Studio will use an S3 Access Grants instance if one is already available or can create an instance. First, you add your Amazon S3 data and then publish the data to the catalog or share it directly with consumers.
[Using Amazon S3 Access Grants with Amazon SageMaker AI Studio and the SDK for Python (Boto3) plugin](https://aws.amazon.com/about-aws/whats-new/2024/07/amazon-s3-access-grants-integrate-sagemaker-studio/)
Using S3 Access Grants in Amazon SageMaker AI Studio notebooks is now easier when using the SDK for Python (Boto3) plugin. Set up access grants for IAM principals and AWS IAM Identity Center directory users, beforehand. Although Amazon SageMaker AI Studio does not natively support identity provider directory users, you can write custom Python code, using the plugin that allows these identities to access S3 data through S3 Access Grants. The data access is taking place with the help of the plugin and not through Amazon SageMaker AI.

**AWS Glue**
[Amazon S3 Access Grants with AWS Glue](https://docs.aws.amazon.com/glue/latest/dg/security-s3-access-grants.html)

**AWS IAM Identity Center**
[Trusted identity propagation across applications](https://docs.aws.amazon.com/singlesignon/latest/userguide/trustedidentitypropagation.html)

**AWS Transfer Family**
[Configure Amazon S3 Access Grants](https://docs.aws.amazon.com/transfer/latest/userguide/webapp-access-grant.html) for AWS Transfer Family

**Storage Browser for S3**
[Managing data access at scale](https://docs.aws.amazon.com/AmazonS3/latest/userguide/setup-storagebrowser.html#setup-storagebrowser-method3) using Storage Browser for S3

**Open source Python frameworks**
[Amazon S3 Access Grants now integrates with open source Python frameworks](https://aws.amazon.com/about-aws/whats-new/2024/07/amazon-s3-access-grants-integrate-open-source-python/)

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-credentials.html.

Adapted (not in the official docs): the `--target` line ends with a plain line continuation, as on the rendered page.

```
aws s3control get-data-access \
--account-id {{111122223333}} \
--target {{s3://{{amzn-s3-demo-bucket}}/prefixA*}} \
--permission {{READ}} \
--privilege Default \
--region {{us-east-2}}
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-integrations.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-integrations.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Corrected from the official docs: the borrowed `get-data-access` example ends the `--target` line with `\{{}}` in the Markdown twin of https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-credentials.html, which breaks the line continuation; the rendered page (retrieved 2026-12-08) shows the line ending with `\`.
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-credentials.html (retrieved 2026-12-02): the source page has no code block of its own; it shows the AWS CLI command that requests temporary credentials, which integrated services use.

## Related

- [access-control](./README.md)
- [Managing access with S3 Access Grants](./access-grants.md)
- [S3 Access Grants cross-account access](./access-grants-cross-accounts.md)
- [Managing tags for S3 Access Grants](./access-grants-tagging.md)
- [S3 Access Grants limitations](./access-grants-limitations.md)
