---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/trustedidentitypropagation-integrations.html
---

# Trusted identity propagation use cases (legacy experience)

## Signature / Usage

As an IAM Identity Center administrator, you might be asked to help configure trusted identity propagation from user facing applications to AWS services. To support this request, you'll need the following information:
- What client-facing application will your users interface with?
- Which AWS services are used to query the data and to authorize access to the data?
- Which AWS service authorizes access to the data?

Your role in enabling **trusted identity propagation use cases that do not involve third-party applications or custom-developed applications** is to:

1. [Enable IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/enable-identity-center.html).

1. [Connect your existing source of identities to IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/tutorials.html).

The remaining steps of the trusted identity configuration for these use cases are performed within the connected AWS services and applications. The administrators of the connected AWS services or applications should refer to the respective user guides for comprehensive service-specific guidance.

Your role in enabling **trusted identity propagation use cases that involve third-party applications or custom-developed applications** includes the steps of [Enable IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/enable-identity-center.html) and [connecting your source of identities](https://docs.aws.amazon.com/singlesignon/latest/userguide/tutorials.html) as well as:

1. Configuring the connection of your identity provider (IdP) to the third-party party or custom-developed application.

1. Enabling IAM Identity Center to recognize the third-party or custom-developed application.

1. Configuring your IdP as a trusted token issuer in IAM Identity Center. For more information, see [Using applications with a trusted token issuer](https://docs.aws.amazon.com/singlesignon/latest/userguide/using-apps-with-trusted-token-issuer.html).

The administrators of the connected applications and AWS services should refer to the respective user guides for comprehensive service-specific guidance.

### Analytics, data lakehouse, and machine learning use cases

You can enable trusted propagation use cases with the following analytics and machine learning services:
- **Amazon Redshift** - For guidance, see [Trusted identity propagation with Amazon Redshift (legacy experience)](https://docs.aws.amazon.com/singlesignon/latest/userguide/tip-usecase-redshift.html).
- **Amazon EMR** - For guidance, see [Trusted identity propagation with Amazon EMR (legacy experience)](https://docs.aws.amazon.com/singlesignon/latest/userguide/tip-usecase-emr.html).
- **Amazon Athena** - For guidance, see [Trusted identity propagation with Amazon Athena (legacy experience)](https://docs.aws.amazon.com/singlesignon/latest/userguide/tip-usecase-ate.html).
- **SageMaker Studio** - For guidance, see [Trusted identity propagation with Amazon SageMaker Studio (legacy experience)](https://docs.aws.amazon.com/singlesignon/latest/userguide/trusted-identity-propagation-usecase-sagemaker-studio.html).

### Additional use cases

You can enable IAM Identity Center and trusted identity propagation with these additional AWS services:
- **Amazon Q Business** - for guidance, see:
  - [Admin workflow for apps using IAM Identity Center](https://docs.aws.amazon.com/amazonq/latest/qbusiness-ug/how-it-works.html#admin-flow-idc).
  - [Configuring an Amazon Q Business application using IAM Identity Center](https://docs.aws.amazon.com/amazonq/latest/qbusiness-ug/create-application.html).
  - [Configure Amazon Q Business with IAM Identity Center trusted identity propagation](https://aws.amazon.com/blogs/machine-learning/configuring-amazon-q-business-with-aws-iam-identity-center-trusted-identity-propagation/).
- **Amazon OpenSearch Service** - for guidance, see:
  - [IAM Identity Center Trusted Identity Propagation Support for Amazon OpenSearch Service](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/idc-aos.html).
  - [Centralized OpenSearch user interface (Dashboards) with Amazon OpenSearch Service](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/application.html).
- **AWS Transfer Family** - for guidance, see:
  - [Transfer Family web apps](https://docs.aws.amazon.com/transfer/latest/userguide/web-app.html).

### Trusted identity propagation with Amazon SageMaker Studio (legacy experience)

[Amazon SageMaker Studio](https://docs.aws.amazon.com/sagemaker/latest/dg/studio-updated.html) integrates with IAM Identity Center, and it supports [user background sessions](https://docs.aws.amazon.com/singlesignon/latest/userguide/user-background-sessions.html) and trusted identity propagation. User background sessions allow a user to initiate a long-running job on SageMaker Studio, without that user having to remain signed in while the job runs. The job runs immediately and in the background, using the permissions of the user who initiated the job. The job can continue to run even if the user turns off their computer, their IAM Identity Center sign-in session expires, or the user signs out of the AWS access portal. The default session duration for user background sessions is 7 days, but you can specify a maximum duration of 90 days. Trusted identity propagation allows fine-grained access to be provided to AWS resources such as Amazon S3 buckets based on the user's identity or group membership.

The following diagram shows a trusted identity propagation configuration for SageMaker Studio, with access to data stored in an Amazon S3 bucket. User background sessions are enabled for IAM Identity Center, which allows the SageMaker Studio training job to run in the background. Access control for the training data is provided by Amazon S3 Access Grants.

![Diagram of trusted identity propagation for SageMaker Studio, with a SageMaker Studio training job running in a user background session, and access to the training data in Amazon S3 provided by Amazon S3 Access Grants.](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/sagemaker-studio-s3-user-background-session-training-job-s3-access-grants-diagram.png)

**AWS managed application**

The following AWS managed client-facing application supports trusted identity propagation:
- [Amazon SageMaker Studio](https://docs.aws.amazon.com/singlesignon/latest/userguide/setting-up-trusted-identity-propagation-sagemaker-studio.html)

**To enable trusted identity propagation and user background sessions, follow these steps:**
- [Set up SageMaker Studio as the client-facing application.](https://docs.aws.amazon.com/singlesignon/latest/userguide/setting-up-trusted-identity-propagation-sagemaker-studio.html)
- [Set up Amazon S3 Access Grants](https://docs.aws.amazon.com/singlesignon/latest/userguide/tip-tutorial-s3.html) to enable temporary access to the underlying data locations in Amazon S3.

Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/setting-up-tip-redshift.html

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "AllowRedshiftApplication",
            "Effect": "Allow",
            "Action": [
                "redshift:DescribeQev2IdcApplications",
                "redshift-serverless:ListNamespaces",
                "redshift-serverless:ListWorkgroups",
                "redshift-serverless:GetWorkgroup"
            ],
            "Resource": "*"
        },
        {
            "Sid": "AllowIDCPermissions",
            "Effect": "Allow",
            "Action": [
                "sso:DescribeApplication",
                "sso:DescribeInstance"
            ],
            "Resource": [
                "arn:aws:sso:::instance/{{Your-IAM-Identity-Center-Instance ID}}",
                "arn:aws:sso::{{111122223333}}:application/{{Your-IAM-Identity-Center-Instance-ID}}/*"
            ]
        }
    ]
}
```

## Notes

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/trustedidentitypropagation-integrations.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/trustedidentitypropagation-integrations.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13)
- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/trusted-identity-propagation-usecase-sagemaker-studio.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/trusted-identity-propagation-usecase-sagemaker-studio.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13): merged as "Trusted identity propagation with Amazon SageMaker Studio (legacy experience)" (decision 2026-12-02).
- Omitted: the Topics link list (page navigation).
- Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/setting-up-tip-redshift.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; the borrowed policy is a legacy-experience trusted identity propagation example for a use case.
- Caution: the example is intentionally broad (`"Resource": "*"` in the `Allow` statements); narrow the resources and the `{{...}}` placeholders to your own environment before real use.

## Related

- [identity-center-application-access](./README.md)
- [Trusted identity propagation with Amazon Redshift (legacy experience)](./tip-usecase-redshift.md)
- [Setting up trusted identity propagation with Amazon Redshift Query Editor V2 (legacy experience)](./setting-up-tip-redshift.md)
