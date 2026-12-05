---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/tip-usecase-redshift.html
---

# Trusted identity propagation with Amazon Redshift (legacy experience)

## Signature / Usage

The steps to enable trusted identity propagation depend on whether your users interact with AWS managed applications or customer managed applications. The following diagram shows a trusted identity propagation configuration for client-facing applications - either AWS managed or external to AWS - that query Amazon Redshift data with access control provided either by Amazon Redshift or by authorization services, such as AWS Lake Formation or Amazon S3 Access Grants.

![Diagram of trusted identity propagation using Amazon Redshift, Quick, Lake Formation, and IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/rs-tip-diagram.png)

When trusted identity propagation to Amazon Redshift is enabled, Redshift administrators can configure Redshift to [automatically create roles](https://docs.aws.amazon.com/redshift/latest/mgmt/redshift-iam-access-control-sso-autocreate.html) for IAM Identity Center as the identity provider, map Redshift roles to groups in IAM Identity Center, and use [Redshift role-based access control to grant access](https://docs.aws.amazon.com/redshift/latest/dg/r_tutorial-RBAC.html).

### Supported client-facing applications

**AWS managed applications**
The following AWS managed client-facing applications support trusted identity propagation to Amazon Redshift:
- [Amazon Redshift Query Editor V2](https://docs.aws.amazon.com/singlesignon/latest/userguide/setting-up-tip-redshift.html)
- [Quick](https://docs.aws.amazon.com/quicksight/latest/user/redshift-trusted-identity-propagation.html)

> [!NOTE]
> If you are using Amazon Redshift Spectrum to access external databases or tables in AWS Glue Data Catalog, consider setting up [Lake Formation](https://docs.aws.amazon.com/singlesignon/latest/userguide/tip-tutorial-lf.html) and [Amazon S3 Access Grants](https://docs.aws.amazon.com/singlesignon/latest/userguide/tip-tutorial-s3.html) to provide fine-grain access control.

**Customer managed applications**
The following customer managed applications support trusted identity propagation to Amazon Redshift:
- **Tableau** including Tableau Desktop, Tableau Server, and Tableau Prep
  - To enable trusted identity propagation for users of Tableau, refer to [Integrate Tableau and Okta with Amazon Redshift using IAM Identity Center](https://aws.amazon.com/blogs/big-data/integrate-tableau-and-okta-with-amazon-redshift-using-aws-iam-identity-center/) in the *AWS Big Data Blog*.
- **SQL Clients** (DBeaver and DBVisualizer)
  - To enable trusted identity propagation for users of SQL Clients (DBeaver and DBVisualizer), refer to [Integrate Identity Provider (IdP) with Amazon Redshift Query Editor V2 and SQL Client using IAM Identity Center for seamless Single Sign-On](https://aws.amazon.com/blogs/big-data/integrate-identity-provider-idp-with-amazon-redshift-query-editor-v2-and-sql-client-using-aws-iam-identity-center-for-seamless-single-sign-on/) in the *AWS Big Data Blog*.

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

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/tip-usecase-redshift.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/tip-usecase-redshift.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13)
- Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/setting-up-tip-redshift.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; the borrowed policy is the Amazon Redshift setup example of the legacy experience.
- Caution: the example is intentionally broad (`"Resource": "*"` in the `Allow` statements); narrow the resources and the `{{...}}` placeholders to your own environment before real use.

## Related

- [identity-center-application-access](./README.md)
- [Trusted identity propagation use cases (legacy experience)](./trustedidentitypropagation-integrations.md)
- [Setting up trusted identity propagation with Amazon Redshift Query Editor V2 (legacy experience)](./setting-up-tip-redshift.md)
- [Setting up trusted identity propagation with Amazon EMR Studio (legacy experience)](./setting-up-tip-emr.md)
