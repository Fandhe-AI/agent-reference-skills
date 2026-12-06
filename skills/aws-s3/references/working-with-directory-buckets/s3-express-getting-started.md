---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-getting-started.html
---

# Tutorial: Getting started with S3 Express One Zone

## Signature / Usage

Amazon S3 Express One Zone is the first S3 storage class where you can select a single Availability Zone with the option to co-locate your object storage with your compute resources which provides the highest possible access speed. Data in S3 Express One Zone is stored in directory buckets located in Availability Zones. For more information on directory buckets, see [Directory buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-buckets-overview.html).

S3 Express One Zone is ideal for any application where it's critical to minimize request latency. Such applications can be human-interactive workflows, like video editing, where creative professionals need responsive access to content from their user interfaces. S3 Express One Zone also benefits analytics and machine learning workloads that have similar responsiveness requirements from their data, especially workloads with a lot of smaller accesses or a large numbers of random accesses. S3 Express One Zone can be used with other AWS services such as Amazon EMR, Amazon Athena, AWS Glue Data Catalog and Amazon SageMaker Model Training to support analytics, artificial intelligence and machine learning (AI/ML) workloads,. You can work with the S3 Express One Zone storage class and directory buckets by using the Amazon S3 console, AWS SDKs, AWS Command Line Interface (AWS CLI), and Amazon S3 REST API. For more information, see [What is S3 Express One Zone?](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-one-zone.html) and [How is S3 Express One Zone different?](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-differences.html).

**Objective**
In this tutorial, you will learn how to create a gateway endpoint, create and attach an IAM policy, create a directory bucket and then use the Import action to populate your directory bucket with objects currently stored in your general purpose bucket. Alternatively, you can manually upload objects to your directory bucket.

### Prerequisites

Before you start this tutorial, you must have an AWS account that you can sign in to as an AWS Identity and Access Management (IAM) user with correct permissions.

#### Create an AWS account

To complete this tutorial, you need an AWS account. When you sign up for AWS, your AWS account is automatically signed up for all services in AWS, including Amazon S3. You are charged only for the services that you use. For more information about pricing, see [S3 pricing](https://aws.amazon.com/s3/pricing/).

#### Create an IAM user in your AWS account (console)

AWS Identity and Access Management (IAM) is an AWS service that helps administrators securely control access to AWS resources. IAM administrators control who can be authenticated (signed in) and authorized (have permissions) to access objects and use directory buckets in S3 Express One Zone. You can use IAM for no additional charge.

By default, users don't have permissions to access directory buckets and perform S3 Express One Zone operations. To grant access permissions for directory buckets and S3 Express One Zone operations, you can use IAM to create users or roles and attach permissions to those identities. For more information about how to create an IAM user, see [Creating IAM users (console)](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_users_create.html#id_users_create_console) in the *IAM User Guide*. For more information about how to create an IAM role, see [Creating a role to delegate permissions to an IAM user](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_create_for-user.html) in the *IAM User Guide*.

For simplicity, this tutorial creates and uses an IAM user. After completing this tutorial, remember to [Delete the IAM user](https://docs.aws.amazon.com/AmazonS3/latest/userguide/tutorial-s3-object-lambda-uppercase.html#ol-upper-step8-delete-user). For production use, we recommend that you follow the [Security best practices in IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html) in the *IAM User Guide*. A best practice requires human users to use federation with an identity provider to access AWS with temporary credentials. Another best practice is to require workloads to use temporary credentials with IAM roles to access AWS. To learn more about using AWS IAM Identity Center to create users with temporary credentials, see [Getting started](https://docs.aws.amazon.com/singlesignon/latest/userguide/getting-started.html) in the *AWS IAM Identity Center User Guide*.

> [!WARNING]
> IAM users have long-term credentials, which presents a security risk. To help mitigate this risk, we recommend that you provide these users with only the permissions they require to perform the task and that you remove these users when they are no longer needed.

#### Create an IAM policy and attach it to an IAM user or role (console)

By default, users don't have permissions for directory buckets and S3 Express One Zone operations. To grant access permissions for directory buckets, you can use IAM to create users, groups, or roles and attach permissions to those identities. Directory buckets are the only resource that you can include in bucket policies or IAM identity policies for S3 Express One Zone access.

To use Regional endpoint API operations (bucket-level or control plane operations) with S3 Express One Zone, you use the IAM authorization model, which doesn't involve session management. Permissions are granted for actions individually. To use Zonal endpoint API operations (object-level or data plane operations), you use [`CreateSession`](https://docs.aws.amazon.com/AmazonS3/latest/API/API_CreateSession.html) to create and manage sessions that are optimized for low-latency authorization of data requests. To retrieve and use a session token, you must allow the `s3express:CreateSession` action for your directory bucket in an identity-based policy or a bucket policy. If you're accessing S3 Express One Zone in the Amazon S3 console, through the AWS Command Line Interface (AWS CLI), or by using the AWS SDKs, S3 Express One Zone creates a session on your behalf. For more information, see [`CreateSession` authorization](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-create-session.html) and [AWS Identity and Access Management (IAM) for S3 Express One Zone](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-security-iam.html).

**To create an IAM policy and attach the policy to an IAM user (or role)**

1. Sign in to the AWS Management Console and open the IAM Management Console.

1. In the navigation pane, choose **Policies**.

1. Choose **Create Policy**.

1. Select **JSON**.

1. Copy the policy below into the **Policy editor** window. Before you can create directory buckets or use S3 Express One Zone, you must grant the necessary permissions to your AWS Identity and Access Management (IAM) role or users. This example policy allows access to the `CreateSession` API operation (for use with other Zonal or object-level API operations) and all of the Regional endpoint (bucket-level) API operations. This policy allows the `CreateSession` API operation for use with all directory buckets, but the Regional endpoint API operations are allowed only for use with the specified directory bucket. To use this example policy, replace the `{{user input placeholders}}` with your own information.

*JSON*

   Adapted (not in the official docs): the bucket-level actions use the bucket ARN without a trailing `/*`, and `s3express:ListAllMyDirectoryBuckets` is moved to its own statement with `"Resource": "*"`.

   ```json
   {
        "Version":"2012-10-17",
        "Statement": [
            {
                "Sid": "AllowAccessRegionalEndpointAPIs",
                "Effect": "Allow",
                "Action": [
                    "s3express:DeleteBucket",
                    "s3express:DeleteBucketPolicy",
                    "s3express:CreateBucket",
                    "s3express:PutBucketPolicy",
                    "s3express:GetBucketPolicy"
                ],

                "Resource": "arn:aws:s3express:{{us-east-1}}:{{111122223333}}:bucket/{{amzn-s3-demo-bucket--usw2-az1--x-s3}}"
            },
            {
                "Sid": "AllowListAllMyDirectoryBuckets",
                "Effect": "Allow",
                "Action": "s3express:ListAllMyDirectoryBuckets",
                "Resource": "*"
            },
            {
                "Sid": "AllowCreateSession",
                "Effect": "Allow",
                "Action": "s3express:CreateSession",
                "Resource": "*"
            }
        ]
    }
   ```

1. Choose **Next**.

1. Name the policy.

> [!NOTE]
> Object tags are not supported for S3 Express One Zone. Bucket tags are supported for directory buckets (`TagResource` / `UntagResource`, the `s3express:BucketTag/${TagKey}` condition key, and `Tags` in `CreateBucketConfiguration`).

1. Select **Create policy**.

1. Now that you've created an IAM policy, you can attach it to an IAM user. In the navigation pane, choose **Policies**.

1. In the **search bar**, enter the name of your policy.

1. From the **Actions** menu, select **Attach**.

1. Under **Filter by Entity Type**, select **IAM users** or **Roles**.

1. In the **search field**, type the name of the user or role you wish to use.

1. Choose **Attach Policy**.

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-getting-started.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-getting-started.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- The example IAM policy is a tutorial policy: it allows `s3express:CreateSession` on `"Resource": "*"` (every directory bucket) and the Regional endpoint actions on one bucket. The wide `CreateSession` grant is intentional in this example; scope it to specific directory bucket ARNs for real use.
- Adapted (not in the official docs): the bucket resource ends in `bucket/{{amzn-s3-demo-bucket--usw2-az1--x-s3}}` without the source's trailing `/*`, because the Service Authorization Reference (https://docs.aws.amazon.com/service-authorization/latest/reference/list_s3express.html, retrieved 2026-12-01; see `references/iam-actions/s3express.md`) gives the `bucket` resource type ARN as `arn:${Partition}:s3express:${Region}:${Account}:bucket/${BucketName}`; `s3express:ListAllMyDirectoryBuckets` is in its own statement with `"Resource": "*"` because that action has no resource type listed there.
- Caution: the example uses the Region placeholder `{{us-east-1}}` with the bucket name `{{amzn-s3-demo-bucket--usw2-az1--x-s3}}`, whose Availability Zone ID `usw2-az1` belongs to `us-west-2`. Use the Region of your own bucket.
- Corrected from the official docs: the source says "Bucket tags are not supported for S3 Express One Zone."; `references/iam-actions/s3express.md` (Service Authorization Reference, retrieved 2026-12-01) lists the condition key `s3express:BucketTag/${TagKey}` for bucket actions, so bucket tags are supported. The note above distinguishes bucket tags (supported) from object tags (not supported, see `s3-express-differences.md`).

## Related

- [Step 1: Configure a gateway VPC endpoint to reach S3 Express One Zone directory buckets](./s3-express-tutorial-endpoints.md)
- [Step 2: Create a S3 Express One Zone directory bucket](./s3-express-tutorial-create-directory-bucket.md)
- [Step 3: Importing data into a S3 Express One Zone directory bucket](./s3-express-tutorial-import.md)
- [Step 4: Manually upload objects to your S3 Express One Zone directory bucket](./s3-express-tutorial-upload.md)
- [Step 6: Delete your S3 Express One Zone directory bucket](./s3-express-tutoiral-delete.md)
- [High performance workloads](./directory-bucket-high-performance.md)
- [working-with-directory-buckets](./README.md)
