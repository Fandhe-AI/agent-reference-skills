---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-mounting-ecs.html
---

# Mounting S3 file systems on Amazon ECS

## Signature / Usage

You can attach an S3 file system to an Amazon ECS task definition and then deploy the task to access your S3 data from your containers.

In Amazon ECS, S3 Files volume support is available for AWS Fargate and ECS Managed Instances at General Availability. S3 Files volumes are not supported on the Amazon EC2 launch type. If you configure an S3 Files volume in a task definition and attempt to run it on the EC2 launch type, the task will fail.

### Prerequisites

Before you attach an S3 file system to an ECS task, make sure that you have the following:
- You have an S3 file system with at least one mount target in available state.
- The ECS task must be in the same VPC as the mount target.
- Add the permissions to your ECS task IAM role to access S3 file systems. For details, see [IAM role for attaching your file system to AWS compute resources](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-prereq-policies.html#s3-files-prereq-iam-compute-role).
- You have configured the required [Security groups](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-prereq-policies.html#s3-files-prereq-security-groups).

### How to mount your S3 file system on an ECS task

- On the S3 Console, choose **File systems** in the left navigation pane.
- Select the file system you want to mount.
- In the **Overview** tab, choose **Attach** under **Attach to an ECS task**.
- Select your desired ECS task definition from the drop down.
- Specify the local mount path.
- You can optionally specify an access point, a root directory, and a transit encryption port.
- Once the file system is attached in the task definition, you can start a task using this task definition in following ways:
  - You can deploy the task as a standalone, one-time run. For details, see [Running an application as an Amazon ECS task](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/standalone-task-create.html) in the *Amazon ECS Developer Guide*.
  - You can also deploy the task definition as a service. For details, see [View service history using Amazon ECS service deployments](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/service-deployment.html) in the *Amazon ECS Developer Guide*.

For details, see [Using S3 file system storage with Amazon ECS](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/s3files-volumes.html).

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

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-mounting-ecs.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-mounting-ecs.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-prereq-policies.html (retrieved 2026-12-02): the IAM policy a compute resource needs to read the linked S3 bucket, which this page's prerequisites point to.

## Related

- [working-with-amazon-s3-files](./README.md)
- [Mounting S3 file systems on Amazon EC2](./s3-files-mounting.md)
- [Mounting S3 file systems on AWS Lambda functions](./s3-files-mounting-lambda.md)
- [Mounting S3 file systems on Amazon EKS](./s3-files-mounting-eks.md)
- [Tutorial: Mount an S3 file system across accounts](./s3-files-cross-account.md)
- [Creating and managing S3 Files resources](./s3-files-resources.md)
- [Creating file systems](./s3-files-file-systems-creating.md)
