---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/multi-region-application-use.html
---

# Deploying and managing applications across multiple AWS Regions

## Signature / Usage

The topic of application access through IAM Identity Center is covered extensively in [Configure access to applications](https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-your-applications.html). This section provides additional details relevant to the deployment and management of applications across multiple AWS Regions.

### Deploying and managing AWS managed applications across multiple AWS Regions

With a single-Region IAM Identity Center instance, you can deploy AWS managed applications in the same Region as your instance. Some applications such as Amazon Q Business support a cross-Region connection to IAM Identity Center, which enables their deployment outside the IAM Identity Center's Region if the application of interest is available there. However, cross-Region calls can cause slower application performance, and most AWS managed applications don't support this type of connection.

A multi-Region IAM Identity Center instance lets you deploy AWS managed applications in any enabled Region with a connection to IAM Identity Center in the same Region ("Region-local connection"). Deployment in the primary Region is supported by all integrated AWS managed applications. To confirm which AWS managed applications support deployment in additional Regions of IAM Identity Center, see the applications table in [AWS managed applications that you can use with IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/awsapps-that-work-with-identity-center.html). In any case, the AWS managed application has to be available in the Region where you want to deploy it.

With a Region-local connection to IAM Identity Center, AWS managed applications access workforce identities in the same Region for optimal performance and reliability. We recommend choosing a Region-local connection when deploying an AWS managed application whenever the [prerequisites](https://docs.aws.amazon.com/singlesignon/latest/userguide/multi-region-iam-identity-center.html#multi-region-prerequisites) are met.

To deploy an AWS managed application in an additional Region of IAM Identity Center, start the deployment in that Region through the application console or API in the same way that you deploy in the primary Region.

**Considerations:**

- If you haven't replicated your IAM Identity Center to that Region yet, we recommend that you do this first so that the application deployment can complete right away.
- AWS managed applications will, in many cases, automatically establish a Region-local connection if you've already replicated IAM Identity Center to the Region.
- If an AWS managed application offers a cross-Region connection to IAM Identity Center, we recommend that you choose a Region-local connection provided that the [prerequisites](https://docs.aws.amazon.com/singlesignon/latest/userguide/multi-region-iam-identity-center.html#multi-region-prerequisites) are met.
- If the application doesn't support deployment in additional Regions, you can deploy it in the primary Region provided that the application is available there.

> [!IMPORTANT]
> If your IAM Identity Center instance is multi-regional, all AWS managed applications in use by your organization must support IAM Identity Center configured with a customer-managed KMS key regardless of the application deployment Region. Confirm this in the [AWS managed applications that you can use with IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/awsapps-that-work-with-identity-center.html) before deploying an application and before configuring a customer-managed KMS key in your IAM Identity Center.

#### An application's management Region

After you deploy an AWS managed application in an additional Region of IAM Identity Center using a Region-local connection, you manage the application and its assignments to users and groups in the same Region. IAM Identity Center replicates the application metadata including assignments to users and groups to other enabled Regions so that your workforce can launch applications from any enabled Region.

If your AWS managed application is using a cross-Region connection to IAM Identity Center, you can manage the application details such as name and description, and application assignments to users and groups through IAM Identity Center console and API in the connected Region. Regardless of the connection type, you can manage the application through its console in its deployment Region.

#### Trusted identity propagation

With a multi-Region IAM Identity Center instance, you can use trusted identity propagation across the Regions where you replicated your instance. When your users authenticate in one Region and access an AWS service, you can propagate their identity context to AWS services in other AWS Regions. The AWS service in the receiving Region authorizes access based on user attributes such as group associations. This gives you fine-grained, identity-based access control for cross-Region workloads.

Cross-Region trusted identity propagation requires a multi-Region IAM Identity Center instance with a multi-Region customer managed KMS key. If you have already enabled multi-Region replication and set up trusted identity propagation for your AWS services, cross-Region trusted identity propagation works across the additional Regions automatically.

#### An application’s dependency on its connected IAM Identity Center Region

Each AWS managed application connects to a specific IAM Identity Center Region during deployment. The application then depends on that Region for user sign-in, even if your IAM Identity Center is enabled in multiple Regions. If your IAM Identity Center is experiencing a disruption in that Region, users might not be able to access AWS managed applications connected to the Region.

### Deploying and managing customer managed applications across multiple AWS Regions

IAM Identity Center supports SAML and OAuth2 [customer managed applications](https://docs.aws.amazon.com/singlesignon/latest/userguide/customermanagedapps.html). You can choose to create them in any enabled Region of your IAM Identity Center instance. After you create one, you manage the application and its assignments to users and groups in the same Region.

Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/replicate-to-additional-region.html

```bash
aws sso-admin add-region \
    --instance-arn arn:aws:sso:::instance/ssoins-1234567890abcdef \
    --region-name eu-west-1
```

## Notes

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/multi-region-application-use.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/multi-region-application-use.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13)
- Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/replicate-to-additional-region.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; it is the AWS CLI command that replicates the instance to an additional Region, the prerequisite for deploying an application there.

## Related

- [identity-center-aws-access-portal](./README.md)
- [Using IAM Identity Center across multiple AWS Regions](./multi-region-iam-identity-center.md)
- [Replicate IAM Identity Center to an additional Region](./replicate-to-additional-region.md)
- [Workforce access through an additional Region](./multi-region-workforce-access.md)
