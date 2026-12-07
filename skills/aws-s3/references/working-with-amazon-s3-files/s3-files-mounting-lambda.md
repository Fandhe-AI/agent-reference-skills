---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-mounting-lambda.html
---

# Mounting S3 file systems on AWS Lambda functions

## Signature / Usage

While AWS Lambda functions provide an ephemeral local storage available during execution, many serverless workloads, such as machine learning inference, data processing, and content management, require access to large reference datasets, shared files, or persistent storage. By attaching an S3 file system to your Lambda function, you can easily share data across function invocations, read large reference data files, and write function output to a persistent and shared store, all through a local mount path.

### Prerequisites

Before you mount an S3 file system on a Lambda function, make sure that you have the following:
- **File system, mount targets, and access point** — The S3 file system, at least one mount target, and one access point must be available. If you create a file system using the AWS Management Console, S3 Files automatically creates one mount target in every Availability Zone in your default VPC and one access point (UID/GID 1000/1000 and `/Lambda` as the access point scope) for the file system.
- **Lambda function** — A Lambda function with an execution role that has access to mount the file system. See [Execution role and user permissions](https://docs.aws.amazon.com/lambda/latest/dg/configuration-filesystem-s3files.html#configuration-filesystem-s3files-permissions) in the *AWS Lambda User Guide*.
- **VPC** — The Lambda function must be in the same VPC as your mount target. The subnets you assign to your Lambda function must be in the Availability Zone that has a mount target.
- You have configured the required [Security groups](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-prereq-policies.html#s3-files-prereq-security-groups).

### How to mount your S3 file system on a Lambda function

- On the S3 Console, choose **File systems** in the left navigation pane.
- Select the file system you want to mount on your Lambda function.
- In the **Overview** tab, choose **Attach** under **Attach to a Lambda function**.
- Select an available Lambda function from the drop down. The available list only shows functions within the same VPC and subnets where you have a mount target.
- Specify the local mount path.
- If you have more than one access points, select an access point.
- Choose **Attach**. Your file system will now be attached the next time you invoke your Lambda function.

For more details, see [Configuring Amazon S3 Files access with AWS Lambda](https://docs.aws.amazon.com/lambda/latest/dg/configuration-filesystem-s3files.html).

You can monitor your file system storage, performance, client connections, and synchronization errors using [Amazon CloudWatch](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-monitoring-cloudwatch.html).

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-prereq-policies.html

```JSON
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Sid": "S3ObjectReadAccess",
            "Effect": "Allow",
            "Action": [
                "s3:GetObject",
                "s3:GetObjectVersion"
            ],
            "Resource": "arn:aws:s3:::{{bucket}}/*"
        },
        {
            "Sid": "S3BucketListAccess",
            "Effect": "Allow",
            "Action": "s3:ListBucket",
            "Resource": "arn:aws:s3:::{{bucket}}"
        }
    ]
}
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-mounting-lambda.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-mounting-lambda.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-prereq-policies.html (retrieved 2026-12-02): the IAM policy a compute resource needs to read the linked S3 bucket, which this page's prerequisites point to.

## Related

- [working-with-amazon-s3-files](./README.md)
- [Prerequisites for S3 Files](./s3-files-prereq-policies.md)
- [Tutorial: Getting started with S3 Files](./s3-files-getting-started.md)
- [Mounting S3 file systems on Amazon EC2](./s3-files-mounting.md)
- [Mounting S3 file systems on Amazon EKS](./s3-files-mounting-eks.md)
- [Mounting S3 file systems on Amazon ECS](./s3-files-mounting-ecs.md)
- [Tutorial: Mount an S3 file system across accounts](./s3-files-cross-account.md)
