---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/tip-tutorial-lf.html
---

# Setting up AWS Lake Formation with IAM Identity Center

## Signature / Usage

[AWS Lake Formation](https://docs.aws.amazon.com/lake-formation/latest/dg/what-is-lake-formation.html) is a managed service that simplifies the creation and management of data lakes on AWS. It automates data collection, cataloging, and security, providing a centralized repository for storing and analyzing diverse data types. Lake Formation offers fine-grained access controls and integrates with various AWS analytics services, enabling organizations to efficiently set up, secure, and derive insights from their data lakes.

Follow these steps to enable Lake Formation to grant data permissions based on user identity using IAM Identity Center and trusted identity propagation.

### Prerequisites

Before you can get started with this tutorial, you'll need to set up the following:
- [Enable IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/enable-identity-center.html). [Organization instance](https://docs.aws.amazon.com/singlesignon/latest/userguide/organization-instances-identity-center.html) is recommended. For more information, see [Prerequisites and considerations](https://docs.aws.amazon.com/singlesignon/latest/userguide/trustedidentitypropagation-overall-prerequisites.html).

### Steps to set up trusted identity propagation

1. **Integrate IAM Identity Center with AWS Lake Formation** following the guidance in [Connecting Lake Formation with IAM Identity Center](https://docs.aws.amazon.com/lake-formation/latest/dg/connect-lf-identity-center.html).
> [!IMPORTANT]
> **If you do not have AWS Glue Data Catalog tables**, you must create them in order to use AWS Lake Formation to grant access to IAM Identity Center users and groups. See [Creating objects in AWS Glue Data Catalog](https://docs.aws.amazon.com/lake-formation/latest/dg/populating-catalog.html) for more information.

1. **Register data lake locations**.

   [Register the S3 locations](https://docs.aws.amazon.com/lake-formation/latest/dg/register-location.html) where the data of the Glue tables are stored. By doing this, Lake Formation will provision temporary access to the required S3 locations when the tables are queried, removing the need to include S3 permissions in the service role (e.g. the Athena service role configured on the WorkGroup).

   1. Navigate to the **Data lake locations** under the **Administration** section in the navigation pane in the AWS Lake Formation console. Select **Register location**.

      This will allow Lake Formation to provision temporary IAM credentials with the necessary permissions to access S3 data locations.

   1. Enter the S3 path of the data locations of the AWS Glue tables in the **Amazon S3 path** field.

   1. In the **IAM role** section, do not select the service linked role if you want to use it with trusted identity propagation. Create a separate role with the following permissions.

      To use these policies, replace the {{italicized placeholder text}} in the example policy with your own information. For additional directions, see [Create a policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_create.html) or [Edit a policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_manage-edit.html). The permission policy should grant access to the S3 location specified in the path:

      1. **Permission policy**:

         *JSON*

         Adapted (not in the official docs): `Resource` of the `s3:ListAllMyBuckets` statement is `"*"` instead of `"arn:aws:s3:::*"`, because this action does not support resource-level permissions.

         ```json
         {
             "Version":"2012-10-17",
             "Statement": [
                 {
                     "Sid": "LakeFormationDataAccessPermissionsForS3",
                     "Effect": "Allow",
                     "Action": [
                         "s3:PutObject",
                         "s3:GetObject",
                         "s3:DeleteObject"
                     ],
                     "Resource": [
                         "arn:aws:s3:::{{Your-S3-Bucket}}/*"
                     ]
                 },
                 {
                     "Sid": "LakeFormationDataAccessPermissionsForS3ListBucket",
                     "Effect": "Allow",
                     "Action": [
                         "s3:ListBucket"
                     ],
                     "Resource": [
                         "arn:aws:s3:::{{Your-S3-Bucket}}"
                     ]
                 },
                 {
                     "Sid": "LakeFormationDataAccessServiceRolePolicy",
                     "Effect": "Allow",
                     "Action": [
                         "s3:ListAllMyBuckets"
                     ],
                     "Resource": [
                         "*"
                     ]
                 }
             ]
         }
         ```

      1. **Trust relationship**: This should include `sts:SetContext`, which is required for trusted identity propagation.

         *JSON*

         ```json
         {
             "Version":"2012-10-17",
             "Statement": [
                 {
                     "Sid": "",
                     "Effect": "Allow",
                     "Principal": {
                         "Service": "lakeformation.amazonaws.com"
                     },
                     "Action": [
                         "sts:AssumeRole",
                         "sts:SetContext"
                     ]
                 }
             ]
         }
         ```

> [!NOTE]
> The IAM role created by the wizard is a service-linked role and does not include `sts:SetContext`.

   1. After creating the IAM role, select **Register location**.

### Trusted identity propagation with Lake Formation across AWS accounts

AWS Lake Formation supports using [AWS Resource Access Manager (RAM)](https://docs.aws.amazon.com/ram/latest/userguide/what-is.html) to share tables across AWS accounts and it works with trusted identity propagation when the grantor account and grantee account are in the same AWS Region, in the same AWS Organizations, and share the same organization instance of IAM Identity Center. See [Cross-account data sharing in Lake Formation](https://docs.aws.amazon.com/lake-formation/latest/dg/cross-data-sharing-lf.html) for more information.

### Authorization services

In all [analytics and data lakehouse use cases](https://docs.aws.amazon.com/singlesignon/latest/userguide/trustedidentitypropagation-integrations.html#tip-data-analytic-usecases-overview), you can achieve fine-grained access controls using:
- AWS Lake Formation - for guidance, see [Setting up AWS Lake Formation with IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/tip-tutorial-lf.html).
- Amazon S3 Access Grants - for guidance, see [Setting up Amazon S3 Access Grants with IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/tip-tutorial-s3.html).

## Notes

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/tip-tutorial-lf.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/tip-tutorial-lf.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13)
- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/authorization-services.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/authorization-services.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13): merged as "Authorization services" (decision 2026-12-02).
- Omitted: the images (screenshots and diagrams) of the source page; sentences that point to an image (for example "the following diagram" or "the following image") refer to a figure that is not reproduced here.
- Omitted: the JSON tab label and divider lines of the source; the label is kept as an italic `*JSON*` line before each policy.
- Corrected from the official docs: the source says "sts:SectContext"; https://docs.aws.amazon.com/service-authorization/latest/reference/list_sts.html (retrieved 2026-12-01) lists the action as `sts:SetContext`, and the trust policy shown on the same page also uses `sts:SetContext`.
- Adapted (not in the official docs): the source says `"arn:aws:s3:::*"` for the `s3:ListAllMyBuckets` statement; the Amazon S3 actions table of the `aws-s3` skill (`references/iam-actions/`, generated from https://docs.aws.amazon.com/service-authorization/latest/reference/list_amazons3.html) lists no resource type for `ListAllMyBuckets`, so the statement uses `"Resource": ["*"]`. This action cannot be limited to specific buckets.
- Caution: the other statements of the example permission policy use `{{Your-S3-Bucket}}` placeholders; replace the `{{...}}` placeholders with your own values and narrow `Resource` before real use.

## Related

- [identity-center-application-access](./README.md)
- [Setting up Amazon S3 Access Grants with IAM Identity Center](./tip-tutorial-s3.md)
- [Trusted identity propagation use cases (legacy experience)](./trustedidentitypropagation-integrations.md)
- [Setting up trusted identity propagation with Amazon EMR Studio (legacy experience)](./setting-up-tip-emr.md)
