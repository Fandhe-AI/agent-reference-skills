---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/setting-up-tip-emr.html
---

# Setting up trusted identity propagation with Amazon EMR Studio (legacy experience)

## Signature / Usage

The following procedure walks you through setting up Amazon EMR Studio for trusted identity propagation in queries against an Amazon Athena workgroups or Amazon EMR clusters running Apache Spark.

### Prerequisites

Before you can get started with this tutorial, you'll need to set up the following:

1. [Enable IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/enable-identity-center.html). [Organization instance](https://docs.aws.amazon.com/singlesignon/latest/userguide/organization-instances-identity-center.html) is recommended. For more information, see [Prerequisites and considerations](https://docs.aws.amazon.com/singlesignon/latest/userguide/trustedidentitypropagation-overall-prerequisites.html).

1. [Provision the users and groups from your source of identities into IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/tutorials.html).

To complete setting up trusted identity propagation from Amazon EMR Studio, the EMR Studio administrator must perform the following steps.

### Step 1. Create the required IAM roles for EMR Studio

In this step, the Amazon EMR Studio administrator creates and IAM service role and an IAM user role for EMR Studio.

1. **[Create an EMR Studio service role](https://docs.aws.amazon.com/emr/latest/ManagementGuide/emr-studio-service-role.html)** - EMR Studio assume this IAM role to securely manage workspaces and notebooks, connect to clusters, and handle data interactions.

   1. Navigate to the IAM console ([https://console.aws.amazon.com/iam/](https://console.aws.amazon.com/iam/)) and create an IAM role.

   1. Select **AWS service** as the trusted entity and then choose **Amazon EMR**. Attach the following policies to define the role's permissions and trust relationship.

      To use these policy, replace the {{italicized placeholder text}} in the example policy with your own information. For additional directions, see [Create a policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_create.html) or [Edit a policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_manage-edit.html).

      *JSON*

      ```json
      {
          "Version":"2012-10-17",
          "Statement": [
              {
                  "Sid": "ObjectActions",
                  "Effect": "Allow",
                  "Action": [
                      "s3:PutObject",
                      "s3:GetObject",
                      "s3:DeleteObject"
                  ],
                  "Resource": [
                      "arn:aws:s3:::{{Your-S3-Bucket-For-EMR-Studio}}/*"
                  ],
                  "Condition": {
                      "StringEquals": {
                          "aws:ResourceAccount": "{{Your-AWS-Account-ID}}"
                      }
                  }
              },
              {
                  "Sid": "BucketActions",
                  "Effect": "Allow",
                  "Action": [
                      "s3:ListBucket",
                      "s3:GetEncryptionConfiguration"
                  ],
                  "Resource": [
                      "arn:aws:s3:::{{Your-S3-Bucket-For-EMR-Studio}}"
                  ],
                  "Condition": {
                      "StringEquals": {
                          "aws:ResourceAccount": "{{Your-AWS-Account-ID}}"
                      }
                  }
              }
          ]
      }
      ```

      For a reference of all the service role permissions, see [EMR Studio service role permissions](https://docs.aws.amazon.com/emr/latest/ManagementGuide/emr-studio-service-role.html#emr-studio-service-role-permissions-table).

1. **[Create an EMR Studio user role for IAM Identity Center authentication](https://docs.aws.amazon.com/emr/latest/ManagementGuide/emr-studio-user-permissions.html#emr-studio-create-user-role)** - EMR Studio assumes this role when a user signs in through IAM Identity Center to manage workspaces, EMR clusters, jobs, git repositories. **This role is used to initiate the trusted identity propagation workflow**.
> [!NOTE]
> The EMR Studio user role does not need to include permissions to access the Amazon S3 locations of the tables in AWS Glue Catalog. AWS Lake Formation permissions and registered lake locations will be used to receive temporary permissions.

   The following example policy can be used in a role allowing a user of EMR Studio to use Athena workgroups to run queries.

   *JSON*

   Corrected (not in the official docs): `s3:ListAllMyBuckets` is in its own statement with `"Resource": "*"` (see Notes).

   ```json
   {
       "Version":"2012-10-17",
       "Statement": [
           {
               "Sid": "AllowDefaultEC2SecurityGroupsCreationInVPCWithEMRTags",
               "Effect": "Allow",
               "Action": [
                   "ec2:CreateSecurityGroup"
               ],
               "Resource": [
                   "arn:aws:ec2:*:*:vpc/*"
               ],
               "Condition": {
                   "StringEquals": {
                       "aws:ResourceTag/for-use-with-amazon-emr-managed-policies": "true"
                   }
               }
           },
           {
               "Sid": "AllowAddingEMRTagsDuringDefaultSecurityGroupCreation",
               "Effect": "Allow",
               "Action": [
                   "ec2:CreateTags"
               ],
               "Resource": "arn:aws:ec2:*:*:security-group/*",
               "Condition": {
                   "StringEquals": {
                       "aws:RequestTag/for-use-with-amazon-emr-managed-policies": "true",
                       "ec2:CreateAction": "CreateSecurityGroup"
                   }
               }
           },
           {
               "Sid": "AllowSecretManagerListSecrets",
               "Action": [
                   "secretsmanager:ListSecrets"
               ],
               "Resource": "*",
               "Effect": "Allow"
           },
           {
               "Sid": "AllowSecretCreationWithEMRTagsAndEMRStudioPrefix",
               "Effect": "Allow",
               "Action": "secretsmanager:CreateSecret",
               "Resource": "arn:aws:secretsmanager:*:*:secret:emr-studio-*",
               "Condition": {
                   "StringEquals": {
                       "aws:RequestTag/for-use-with-amazon-emr-managed-policies": "true"
                   }
               }
           },
           {
               "Sid": "AllowAddingTagsOnSecretsWithEMRStudioPrefix",
               "Effect": "Allow",
               "Action": "secretsmanager:TagResource",
               "Resource": "arn:aws:secretsmanager:*:*:secret:emr-studio-*"
           },
           {
               "Sid": "AllowPassingServiceRoleForWorkspaceCreation",
               "Action": "iam:PassRole",
               "Resource": [
                   "arn:aws:iam::{{111122223333}}:role/service-role/{{AmazonEMRStudio_ServiceRole_Name}}"
               ],
               "Effect": "Allow"
           },
           {
               "Effect": "Allow",
               "Action": [
                   "s3:ListAllMyBuckets"
               ],
               "Resource": "*"
           },
           {
               "Sid": "AllowS3ListAndLocationPermissions",
               "Action": [
                   "s3:ListBucket",
                   "s3:GetBucketLocation"
               ],
               "Resource": "arn:aws:s3:::*",
               "Effect": "Allow"
           },
           {
               "Sid": "AllowS3ReadOnlyAccessToLogs",
               "Action": [
                   "s3:GetObject"
               ],
               "Resource": [
                   "arn:aws:s3:::aws-logs-{{Your-AWS-Account-ID}}-{{Region}}/elasticmapreduce/*"
               ],
               "Effect": "Allow"
           },
           {
               "Sid": "AllowAthenaQueryExecutions",
               "Effect": "Allow",
               "Action": [
                   "athena:StartQueryExecution",
                   "athena:GetQueryExecution",
                   "athena:GetQueryResults",
                   "athena:StopQueryExecution",
                   "athena:ListQueryExecutions",
                   "athena:GetQueryResultsStream",
                   "athena:ListWorkGroups",
                   "athena:GetWorkGroup",
                   "athena:CreatePreparedStatement",
                   "athena:GetPreparedStatement",
                   "athena:DeletePreparedStatement"
               ],
               "Resource": "*"
           },
           {
               "Sid": "AllowGlueSchemaManipulations",
               "Effect": "Allow",
               "Action": [
                   "glue:GetDatabase",
                   "glue:GetDatabases",
                   "glue:GetTable",
                   "glue:GetTables",
                   "glue:GetPartition",
                   "glue:GetPartitions"
               ],
               "Resource": "*"
           },
           {
               "Sid": "AllowQueryEditorToAccessWorkGroup",
               "Effect": "Allow",
               "Action": "athena:GetWorkGroup",
               "Resource": "arn:aws:athena:*:{{111122223333}}:workgroup*"
           },
           {
               "Sid": "AllowConfigurationForWorkspaceCollaboration",
               "Action": [
                   "elasticmapreduce:UpdateEditor",
                   "elasticmapreduce:PutWorkspaceAccess",
                   "elasticmapreduce:DeleteWorkspaceAccess",
                   "elasticmapreduce:ListWorkspaceAccessIdentities"
               ],
               "Resource": "*",
               "Effect": "Allow",
               "Condition": {
                   "StringEquals": {
                       "elasticmapreduce:ResourceTag/creatorUserId": "${aws:userId}"
                   }
               }
           },
           {
               "Sid": "DescribeNetwork",
               "Effect": "Allow",
               "Action": [
                   "ec2:DescribeVpcs",
                   "ec2:DescribeSubnets",
                   "ec2:DescribeSecurityGroups"
               ],
               "Resource": "*"
           },
           {
               "Sid": "ListIAMRoles",
               "Effect": "Allow",
               "Action": [
                   "iam:ListRoles"
               ],
               "Resource": "*"
           },
           {
               "Sid": "AssumeRole",
               "Effect": "Allow",
               "Action": [
                   "sts:AssumeRole"
               ],
               "Resource": "*"
           }
       ]
   }
   ```

   The following trust policy allows EMR Studio to assume the role:

   Omitted (not in the official docs): the trust policy JSON is missing from the official page; see Notes.

> [!NOTE]
> Additional permissions are needed to leverage EMR Studio Workspaces and EMR Notebooks. See [Create permissions policies for EMR Studio users](https://docs.aws.amazon.com/emr/latest/ManagementGuide/emr-studio-user-permissions.html#emr-studio-permissions-policies) for more information.

**You can find more information with the following links:**
- [Define custom IAM permissions with customer managed policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_create.html)
- [EMR Studio service role permissions](https://docs.aws.amazon.com/emr/latest/ManagementGuide/emr-studio-service-role.html#emr-studio-service-role-permissions-table)

### Step 2. Create and configure your EMR Studio

In this step, you'll create an Amazon EMR Studio in the EMR Studio console and use the IAM roles you created in [Step 1. Create the required IAM roles for EMR Studio](https://docs.aws.amazon.com/singlesignon/latest/userguide/setting-up-tip-emr.html#setting-up-tip-emr-step1).

1. Navigate to the EMR Studio console, select **Create Studio** and the **Custom Setup** option. You can either create a new S3 bucket or use an existing bucket. You may check the box to **Encrypt workspace files with your own KMS keys**. For more information, see [AWS Key Management Service](https://docs.aws.amazon.com/kms/latest/developerguide/overview.html).
![Step 1 Create EMR Studio in the EMR console.](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/emr-tutorial-step-3.1.png)

1. Under **Service role to let Studio access your resources**, select the service role created in [Step 1. Create the required IAM roles for EMR Studio](https://docs.aws.amazon.com/singlesignon/latest/userguide/setting-up-tip-emr.html#setting-up-tip-emr-step1) from the menu.

1. Choose **IAM Identity Center** under **Authentication**. Select the user role created in [Step 1. Create the required IAM roles for EMR Studio](https://docs.aws.amazon.com/singlesignon/latest/userguide/setting-up-tip-emr.html#setting-up-tip-emr-step1).
![Step 3 Create EMR Studio in the EMR console, selecting IAM Identity Center for the authentication method.](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/emr-tutorial-step-3.3.png)

1. Check the **Trusted identity propagation** box. Choose **Only assigned users and groups** under the Application access section, which will allow you to grant only authorized user and groups to access this studio.

1. *(Optional)* - You can configure VPC and subnet if you are using this Studio with EMR clusters.
![Step 4 Create EMR Studio in the EMR console, selecting network and security settings.](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/emr-tutorial-step-3.4.png)

1. Review all the details and select **Create Studio**.

1. After configuring an Athena WorkGroup or EMR clusters, sign in to the Studio's URL to:

   1. Run Athena queries with the Query Editor.

   1. Run Spark jobs in the workspace using Jupyter notebook.

### Trusted identity propagation with Amazon EMR (legacy experience)

The following diagram shows a trusted identity propagation configuration for Amazon EMR Studio using Amazon EMR on Amazon EC2 with access control provided by AWS Lake Formation and Amazon S3 Access Grants.

![Diagram of trusted identity propagation using Amazon EMR, Lake Formation, and IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/emr-tip-diagram.png)

**Supported client-facing applications**
- Amazon EMR Studio

**To enable trusted identity propagation, follow these steps:**
- [Set up Amazon EMR Studio](https://docs.aws.amazon.com/singlesignon/latest/userguide/setting-up-tip-emr.html) as the client-facing application for Amazon EMR cluster.
- Set up [Amazon EMR Cluster on Amazon EC2 with Apache Spark](https://docs.aws.amazon.com/emr/latest/ManagementGuide/emr-idc-start.html).
- *Recommended*: [AWS Lake Formation](https://docs.aws.amazon.com/singlesignon/latest/userguide/tip-tutorial-lf.html) and [Amazon S3 Access Grants](https://docs.aws.amazon.com/singlesignon/latest/userguide/tip-tutorial-s3.html) to provide fine-grained access control to AWS Glue Data Catalog and underlying data locations in S3.

## Notes

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/setting-up-tip-emr.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/setting-up-tip-emr.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13)
- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/tip-usecase-emr.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/tip-usecase-emr.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13): merged as "Trusted identity propagation with Amazon EMR (legacy experience)" (decision 2026-12-02).
- Corrected from the official docs: the source says "groups **under"; the closing emphasis marker is moved before the space so that the bold text renders (markdownlint MD037).
- Adapted (not in the official docs): the source indents the two links under "You can find more information with the following links:" by three spaces; the list is written at the margin to satisfy markdownlint MD007.
- Source inconsistency: the source says "The following trust policy allows EMR Studio to assume the role:" but the page and its Markdown twin (retrieved 2026-12-02) contain no trust policy JSON after it (the preceding JSON is a permissions policy). Complete the trust relationship of the EMR Studio user role by following the official procedure in [Create an EMR Studio user role for IAM Identity Center authentication](https://docs.aws.amazon.com/emr/latest/ManagementGuide/emr-studio-user-permissions.html#emr-studio-create-user-role); no trust policy is reproduced here.
- Caution: the example is intentionally broad (`"Resource": "*"` and wildcard ARNs in several `Allow` statements, for example for Secrets Manager, Athena, AWS Glue, and Amazon EC2 describe actions); narrow the resources and the `{{...}}` placeholders to your own environment before real use.
- Corrected from the official docs: in the example policy of the EMR Studio user role, `s3:ListAllMyBuckets` is moved out of the `AllowS3ListAndLocationPermissions` statement (`arn:aws:s3:::*`) into its own statement with `"Resource": "*"`. The Service Authorization Reference lists no resource type for it (https://docs.aws.amazon.com/service-authorization/latest/reference/list_s3.html, retrieved 2026-12-24), and an action with an empty resource types column must be given all resources (https://docs.aws.amazon.com/service-authorization/latest/reference/reference_policies_actions-resources-contextkeys.html, retrieved 2026-12-24).

## Related

- [identity-center-application-access](./README.md)
- [Setting up trusted identity propagation with Amazon Redshift Query Editor V2 (legacy experience)](./setting-up-tip-redshift.md)
- [Trusted identity propagation with Amazon Athena (legacy experience)](./tip-usecase-ate.md)
- [Setting up trusted identity propagation with Amazon Athena workgroups (legacy experience)](./setting-up-tip-ate.md)
