---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/awsapps-that-work-with-identity-center.html
---

# AWS managed applications that you can use with IAM Identity Center

## Signature / Usage

IAM Identity Center lets you connect your existing identity source or create users once. This enables application administrators to manage access to the following AWS managed applications without separate federation or user and group synchronization.

### AWS managed applications that integrate with IAM Identity Center

All of the AWS managed applications in the following table integrate with [organization instances of IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/organization-instances-identity-center.html). The table also provides information about the following for a supported AWS managed application:
- Whether the application also integrates with account instances of IAM Identity Center
- Whether the application can enable trusted identity propagation through IAM Identity Center (legacy experience)
- Whether the application supports IAM Identity Center configured with a customer managed KMS key
- Whether the application supports deployment in additional Regions of IAM Identity Center

> [!NOTE]
> Applications that support deployment in additional Regions of IAM Identity Center also support IAM Identity Center configured with a customer managed KMS key. Every AWS managed application listed here supports deployment in the primary Region. For more information, see [Deploying and managing AWS managed applications across multiple AWS Regions](https://docs.aws.amazon.com/singlesignon/latest/userguide/multi-region-application-use.html#multi-region-aws-managed-applications).

> [!NOTE]
> The trusted identity propagation column in this table refers to the legacy experience. For the AWS services that support the simplified experience for trusted identity propagation, see [Analytics and storage services that support the simplified experience](https://docs.aws.amazon.com/singlesignon/latest/userguide/simplified-tip-overview.html#simplified-tip-supported-services).

| AWS managed application | Integrated with [account instances of IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/account-instances-identity-center.html) | Enables [trusted identity propagation](https://docs.aws.amazon.com/singlesignon/latest/userguide/trustedidentitypropagation-overview.html) through IAM Identity Center (legacy experience) | Supports IAM Identity Center configured with a [customer managed KMS key](https://docs.aws.amazon.com/singlesignon/latest/userguide/encryption-at-rest.html) | Supports deployment in [additional Regions of IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/multi-region-iam-identity-center.html) |
| --- | --- | --- | --- | --- |
| Amazon Athena SQL | Yes | Yes | Yes | Yes |
| Amazon CodeCatalyst | Yes | No | Yes | No |
| Amazon DataZone | Yes | Yes | Yes | No |
| Amazon EKS Capabilities | Yes | Yes | Yes | No |
| Amazon EMR on EC2 | Yes | Yes | Yes | Yes |
| Amazon EMR on EKS | Yes | Yes | Yes | Yes |
| Amazon EMR Serverless | Yes | Yes | Yes | Yes |
| Amazon EMR Studio | Yes | Yes | Yes | Yes |
| Amazon Kendra | No | No | Yes | No |
| Amazon Managed Grafana | No | No | Yes | No |
| Amazon Monitron | No | No | Yes | No |
| Amazon OpenSearch Service | Yes | Yes | Yes | No |
| Amazon OpenSearch Service Serverless Service | Yes | Yes | Yes | No |
| Amazon Q Business | Yes | Yes | Yes | No |
| AWS Quick | Yes | Yes | Yes | Yes4 |
| Amazon Redshift | Yes2 | Yes | Yes | Yes |
| Amazon S3 Access Grants | Yes | Yes | Yes | Yes |
| Amazon SageMaker Studio | No | Yes | Yes | No |
| Amazon SageMaker Unified Studio | Yes | Yes | Yes | Yes |
| Amazon WorkMail | Yes | Yes | Yes | No |
| Amazon WorkSpaces | Yes | No | Yes | No |
| Amazon WorkSpaces Secure Browser | No | No | Yes | No |
| AWS account access ([account access manager](https://docs.aws.amazon.com/IAM/latest/UserGuide/account-access-manager.html)) | No | Yes | Yes | No3 |
| AWS App Studio  | Yes | No | No | No |
| AWS Deadline Cloud | Yes | No | Yes | Yes |
| AWS DevOps Agent | Yes | Yes | Yes | Yes |
| AWS Glue | Yes | Yes | Yes | Yes |
| AWS IoT Events | No | No | No | No |
| AWS IoT SiteWise | No | No | No | No |
| AWS Lake Formation | Yes | Yes | Yes | Yes |
| AWS re:Post Private | Yes | No | Yes | No |
| AWS Supply Chain | Yes | No | Yes | No |
| AWS Security Agent | Yes | Yes | Yes | No |
| AWS Systems Manager | No | No | Yes | Yes - Fleet Manager Remote Desktop |
| AWS Transfer Family web apps | Yes | Yes | Yes | Yes |
| AWS Transform | Yes | No | Yes | No |
| AWS Verified Access | No | No | Yes | No |
| Kiro | Yes1 | Yes | Yes | No |
| Multi-party approval | No | Yes | Yes | No |
| OpenSearch user interface (Dashboards) | Yes | Yes | Yes | No |

<sup>1</sup> For Kiro, account instances of IAM Identity Center are supported unless your users require access to the full set of Kiro features on AWS websites. For more information, see [Setting up Kiro](https://docs.aws.amazon.com/amazonq/latest/qdeveloper-ug/getting-started-q-dev.html) in the *Kiro User Guide*.

<sup>2</sup> For Amazon Redshift, account instances of IAM Identity Center are supported except for applications like Query Editor v2 that require permission sets, which are not supported by account instances.

<sup>3</sup> You enable account access manager in the primary Region of IAM Identity Center.

<sup>4</sup> AWS Quick can be deployed in additional Regions of IAM Identity Center through the AWS Command Line Interface (CLI). For more information about deploying AWS Quick in additional Regions, see [Using IAM Identity Center](https://docs.aws.amazon.com/quick/latest/userguide/setting-up-sso.html) in the *AWS Quick user guide*.

> [!NOTE]
> Some AWS services such as Connect Customer and AWS Client VPN are not listed in this table although you can use them with IAM Identity Center. This is because they integrate with IAM Identity Center exclusively using SAML and are therefore categorized as [customer managed applications](https://docs.aws.amazon.com/singlesignon/latest/userguide/customermanagedapps.html).

Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/awsapps.html

```json
{
  "Sid": "DenyIdCExceptInDesignatedAWSAccounts",
  "Effect": "Deny",
  "Action": [
    "identitystore:*",
    "sso:*",
    "sso-directory:*",
    "sso-oauth:*"
  ],
  "Resource": "*",
  "Condition": {
    "StringNotEquals": {
      "aws:PrincipalAccount": [
        "{{111111111111}}",
        "{{222222222222}}"
      ]
    }
  }
}
```

## Notes

<!-- markdownlint-disable MD045 -->

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/awsapps-that-work-with-identity-center.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/awsapps-that-work-with-identity-center.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-13)
- Adapted (not in the official docs): the source says "| Amazon Athena SQL | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes |"; the decorative icon images in the table cells are not reproduced (the Yes / No text is kept).
- Adapted (not in the official docs): the source says "| Amazon CodeCatalyst | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/negative_icon.png) No | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/negative_icon.png) No |"; the decorative icon images in the table cells are not reproduced (the Yes / No text is kept).
- Adapted (not in the official docs): the source says "| Amazon DataZone | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/negative_icon.png) No |"; the decorative icon images in the table cells are not reproduced (the Yes / No text is kept).
- Adapted (not in the official docs): the source says "| Amazon EKS Capabilities | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/negative_icon.png) No |"; the decorative icon images in the table cells are not reproduced (the Yes / No text is kept).
- Adapted (not in the official docs): the source says "| Amazon EMR on EC2 | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes |"; the decorative icon images in the table cells are not reproduced (the Yes / No text is kept).
- Adapted (not in the official docs): the source says "| Amazon EMR on EKS | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes |"; the decorative icon images in the table cells are not reproduced (the Yes / No text is kept).
- Adapted (not in the official docs): the source says "| Amazon EMR Serverless | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes |"; the decorative icon images in the table cells are not reproduced (the Yes / No text is kept).
- Adapted (not in the official docs): the source says "| Amazon EMR Studio | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes |"; the decorative icon images in the table cells are not reproduced (the Yes / No text is kept).
- Adapted (not in the official docs): the source says "| Amazon Kendra | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/negative_icon.png) No | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/negative_icon.png) No | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/negative_icon.png) No |"; the decorative icon images in the table cells are not reproduced (the Yes / No text is kept).
- Adapted (not in the official docs): the source says "| Amazon Managed Grafana | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/negative_icon.png) No | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/negative_icon.png) No | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/negative_icon.png) No |"; the decorative icon images in the table cells are not reproduced (the Yes / No text is kept).
- Adapted (not in the official docs): the source says "| Amazon Monitron | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/negative_icon.png) No | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/negative_icon.png) No | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/negative_icon.png) No |"; the decorative icon images in the table cells are not reproduced (the Yes / No text is kept).
- Adapted (not in the official docs): the source says "| Amazon OpenSearch Service | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/negative_icon.png) No |"; the decorative icon images in the table cells are not reproduced (the Yes / No text is kept).
- Adapted (not in the official docs): the source says "| Amazon OpenSearch Service Serverless Service | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/negative_icon.png) No |"; the decorative icon images in the table cells are not reproduced (the Yes / No text is kept).
- Adapted (not in the official docs): the source says "| Amazon Q Business | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/negative_icon.png) No |"; the decorative icon images in the table cells are not reproduced (the Yes / No text is kept).
- Adapted (not in the official docs): the source says "| AWS Quick | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes4 |"; the decorative icon images in the table cells are not reproduced (the Yes / No text is kept).
- Adapted (not in the official docs): the source says "| Amazon Redshift | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes2 | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes |"; the decorative icon images in the table cells are not reproduced (the Yes / No text is kept).
- Adapted (not in the official docs): the source says "| Amazon S3 Access Grants | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes |"; the decorative icon images in the table cells are not reproduced (the Yes / No text is kept).
- Adapted (not in the official docs): the source says "| Amazon SageMaker Studio | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/negative_icon.png) No | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/negative_icon.png) No |"; the decorative icon images in the table cells are not reproduced (the Yes / No text is kept).
- Adapted (not in the official docs): the source says "| Amazon SageMaker Unified Studio | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes |"; the decorative icon images in the table cells are not reproduced (the Yes / No text is kept).
- Adapted (not in the official docs): the source says "| Amazon WorkMail | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/negative_icon.png) No |"; the decorative icon images in the table cells are not reproduced (the Yes / No text is kept).
- Adapted (not in the official docs): the source says "| Amazon WorkSpaces | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/negative_icon.png) No | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/negative_icon.png) No |"; the decorative icon images in the table cells are not reproduced (the Yes / No text is kept).
- Adapted (not in the official docs): the source says "| Amazon WorkSpaces Secure Browser | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/negative_icon.png) No | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/negative_icon.png) No | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/negative_icon.png) No |"; the decorative icon images in the table cells are not reproduced (the Yes / No text is kept).
- Adapted (not in the official docs): the source says "| AWS account access ([account access manager](https://docs.aws.amazon.com/IAM/latest/UserGuide/account-access-manager.html)) | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/negative_icon.png) No | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/negative_icon.png) No3 |"; the decorative icon images in the table cells are not reproduced (the Yes / No text is kept).
- Adapted (not in the official docs): the source says "| AWS App Studio  | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/negative_icon.png) No | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/negative_icon.png) No | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/negative_icon.png) No |"; the decorative icon images in the table cells are not reproduced (the Yes / No text is kept).
- Adapted (not in the official docs): the source says "| AWS Deadline Cloud | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/negative_icon.png) No | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes |"; the decorative icon images in the table cells are not reproduced (the Yes / No text is kept).
- Adapted (not in the official docs): the source says "| AWS DevOps Agent | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes |"; the decorative icon images in the table cells are not reproduced (the Yes / No text is kept).
- Adapted (not in the official docs): the source says "| AWS Glue | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes |"; the decorative icon images in the table cells are not reproduced (the Yes / No text is kept).
- Adapted (not in the official docs): the source says "| AWS IoT Events | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/negative_icon.png) No | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/negative_icon.png) No | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/negative_icon.png) No | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/negative_icon.png) No |"; the decorative icon images in the table cells are not reproduced (the Yes / No text is kept).
- Adapted (not in the official docs): the source says "| AWS IoT SiteWise | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/negative_icon.png) No | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/negative_icon.png) No | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/negative_icon.png) No | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/negative_icon.png) No |"; the decorative icon images in the table cells are not reproduced (the Yes / No text is kept).
- Adapted (not in the official docs): the source says "| AWS Lake Formation | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes |"; the decorative icon images in the table cells are not reproduced (the Yes / No text is kept).
- Adapted (not in the official docs): the source says "| AWS re:Post Private | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/negative_icon.png) No | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/negative_icon.png) No |"; the decorative icon images in the table cells are not reproduced (the Yes / No text is kept).
- Adapted (not in the official docs): the source says "| AWS Supply Chain | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/negative_icon.png) No | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/negative_icon.png) No |"; the decorative icon images in the table cells are not reproduced (the Yes / No text is kept).
- Adapted (not in the official docs): the source says "| AWS Security Agent | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/negative_icon.png) No |"; the decorative icon images in the table cells are not reproduced (the Yes / No text is kept).
- Adapted (not in the official docs): the source says "| AWS Systems Manager | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/negative_icon.png) No | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/negative_icon.png) No | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes - Fleet Manager Remote Desktop |"; the decorative icon images in the table cells are not reproduced (the Yes / No text is kept).
- Adapted (not in the official docs): the source says "| AWS Transfer Family web apps | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes |"; the decorative icon images in the table cells are not reproduced (the Yes / No text is kept).
- Adapted (not in the official docs): the source says "| AWS Transform | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/negative_icon.png) No | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/negative_icon.png) No |"; the decorative icon images in the table cells are not reproduced (the Yes / No text is kept).
- Adapted (not in the official docs): the source says "| AWS Verified Access | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/negative_icon.png) No | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/negative_icon.png) No | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/negative_icon.png) No |"; the decorative icon images in the table cells are not reproduced (the Yes / No text is kept).
- Adapted (not in the official docs): the source says "| Kiro | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes1 | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/negative_icon.png) No |"; the decorative icon images in the table cells are not reproduced (the Yes / No text is kept).
- Adapted (not in the official docs): the source says "| Multi-party approval | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/negative_icon.png) No | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/negative_icon.png) No |"; the decorative icon images in the table cells are not reproduced (the Yes / No text is kept).
- Adapted (not in the official docs): the source says "| OpenSearch user interface (Dashboards) | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/success_icon.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/negative_icon.png) No |"; the decorative icon images in the table cells are not reproduced (the Yes / No text is kept).
- Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/awsapps.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; the borrowed SCP restricts the use of IAM Identity Center for AWS managed applications.
- Caution: the SCP is a `Deny` statement with `"Resource": "*"` and wildcard actions (`identitystore:*`, `sso:*`, `sso-directory:*`, `sso-oauth:*`) that is scoped only by its `Condition` on `aws:PrincipalAccount`; it restricts access instead of granting it, and the `{{...}}` account IDs must be replaced with your own before it is attached.

## Related

- [identity-center-application-access](./README.md)
- [AWS managed applications](./awsapps.md)
- [Quick start: Setting up IAM Identity Center to test AWS managed applications](./awsapps-identity-center-quick-start.md)
- [Viewing and changing details about an AWS managed application](./aws-managed-applications-view-details.md)
