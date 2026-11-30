---
source: https://docs.cloud.google.com/migration-center/docs/discover-aws-assets
---

# Run an AWS inventory discovery with the mcdc CLI

Run an inventory discovery on an AWS account with the Migration Center discovery client CLI (`mcdc`). It collects asset data and sends it to Migration Center, where you complete the assessment. The CLI downloads to Linux or Windows machines; a Windows EC2 instance is recommended because it supports all available collection methods.

## Signature / Usage

### AWS IAM policy for the mcdc CLI

Create an AWS IAM policy with these permissions (read-only inventory actions on all resources) and attach it to the IAM user, or run from AWS CloudShell with your existing credentials.

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": [
        "apigateway:GetRestApis",
        "apigateway:GetTags",
        "appsync:ListGraphqlApis",
        "appsync:ListTagsForResource",
        "athena:GetWorkGroup",
        "athena:ListTagsForResource",
        "athena:ListWorkGroups",
        "autoscaling:DescribeAutoScalingGroups",
        "batch:DescribeComputeEnvironments",
        "cloudfront:ListDistributions",
        "cloudfront:ListTagsForResource",
        "cloudwatch:DescribeAlarms",
        "cloudwatch:GetMetricData",
        "cloudwatch:ListTagsForResource",
        "dynamodb:DescribeContinuousBackups",
        "dynamodb:DescribeTable",
        "dynamodb:ListTables",
        "dynamodb:ListTagsOfResource",
        "ec2:DescribeAddresses",
        "ec2:DescribeInstances",
        "ec2:DescribeInstanceTypes",
        "ec2:DescribeInternetGateways",
        "ec2:DescribeNatGateways",
        "ec2:DescribeNetworkAcls",
        "ec2:DescribeNetworkInterfaces",
        "ec2:DescribeRegions",
        "ec2:DescribeSubnets",
        "ec2:DescribeVolumes",
        "ec2:DescribeVpcs",
        "ecr:DescribeRepositories",
        "ecr:GetEncryptionConfiguration",
        "ecr:ListTagsForResource",
        "ecs:DescribeClusters",
        "ecs:DescribeContainerInstances",
        "ecs:DescribeServices",
        "ecs:DescribeTasks",
        "ecs:ListClusters",
        "ecs:ListContainerInstances",
        "ecs:ListServices",
        "ecs:ListTasks",
        "efs:DescribeAccessPoints",
        "efs:DescribeBackupPolicy",
        "efs:DescribeFileSystems",
        "efs:DescribeLifecycleConfiguration",
        "efs:DescribeMountTargets",
        "efs:DescribeReplicationConfigurations",
        "efs:ListTagsForResource",
        "eks:DescribeCluster",
        "eks:DescribeFargateProfile",
        "eks:DescribeNodegroup",
        "eks:ListClusters",
        "eks:ListFargateProfiles",
        "eks:ListNodegroups",
        "elasticache:DescribeCacheClusters",
        "elasticache:ListTagsForResource",
        "elasticloadbalancing:DescribeInstanceHealth",
        "elasticloadbalancing:DescribeListeners",
        "elasticloadbalancing:DescribeLoadBalancers",
        "elasticloadbalancing:DescribeRules",
        "elasticloadbalancing:DescribeTags",
        "elasticloadbalancing:DescribeTargetGroups",
        "elasticloadbalancing:DescribeTargetHealth",
        "elasticmapreduce:DescribeCluster",
        "elasticmapreduce:ListClusters",
        "elasticmapreduce:ListInstanceGroups",
        "firehose:DescribeDeliveryStream",
        "firehose:ListDeliveryStreams",
        "firehose:ListTagsForDeliveryStream",
        "glue:GetJobs",
        "glue:GetTags",
        "kinesis:DescribeStreamSummary",
        "kinesis:ListStreams",
        "kinesis:ListTagsForStream",
        "lambda:GetFunctionConcurrency",
        "lambda:ListEventSourceMappings",
        "lambda:ListFunctions",
        "lambda:ListTags",
        "pi:GetResourceMetrics",
        "rds:DescribeDBEngineVersions",
        "rds:DescribeDBInstances",
        "redshift:DescribeClusters",
        "redshift-serverless:GetNamespace",
        "redshift-serverless:ListSnapshotCopyConfigurations",
        "redshift-serverless:ListTagsForResource",
        "redshift-serverless:ListWorkgroups",
        "route53:GetHostedZone",
        "route53:ListHostedZones",
        "route53:ListResourceRecordSets",
        "route53:ListTagsForResource",
        "s3:GetBucketLocation",
        "s3:GetBucketTagging",
        "s3:GetBucketVersioning",
        "s3:GetLifecycleConfiguration",
        "s3:ListAllMyBuckets",
        "sns:GetTopicAttributes",
        "sns:ListTagsForResource",
        "sns:ListTopics",
        "ssm:DescribeInstanceInformation"
      ],
      "Resource": "*"
    }
  ]
}
```

### Discover assets (Linux)

Run from the directory where you downloaded `mcdc`. With AWS CloudShell or existing credentials:

Adapted (not in the official docs): removed the stray spaces after the line-continuation backslashes and the square brackets (bash reads them as globs); `--services` and `--region` are optional and can be omitted.

```bash
./mcdc discover aws --host-config --services AWS_SERVICE_NAMES --region AWS_REGION
```

With an AWS access key (create a dedicated IAM user, attach the policy, then create an access key):

Adapted (not in the official docs): same continuation and bracket fix as above.

```bash
./mcdc discover aws --access-key-id AWS_ACCESS_KEY_ID --secret-access-key AWS_ACCESS_KEY --services AWS_SERVICE_NAMES --region AWS_REGION
```

Review the collected data, optionally for one type:

```bash
./mcdc discover ls
```

```bash
./mcdc discover ls --asset-types=vm
```

Then export the collected data to Migration Center to view the assets.

## Options / Props

### Placeholders

| Name | Description |
|------|-------------|
| `AWS_SERVICE_NAMES` | Comma-separated asset types. Supported: `alb`, `apigateway`, `appsync`, `athena`, `autoscaling`, `batch`, `cloudfront`, `db` (RDS), `dynamodb`, `ebs`, `ecr`, `ecs`, `efs`, `eip`, `eks`, `elasticache`, `elb`, `emr`, `eni`, `firehose`, `glue`, `internetgateway`, `kinesis`, `lambda`, `natgateway`, `redshift`, `route53`, `s3`, `sns`, `vm` (EC2), `vpc`. If omitted, all supported types are discovered. |
| `AWS_REGION` | Optional AWS region of your assets. If omitted, assets from all enabled AWS regions are discovered. |
| `AWS_ACCESS_KEY_ID` / `AWS_ACCESS_KEY` | Access key ID and access key of the IAM user you created. |
| `--asset-types` (`discover ls`) | Only `db` (RDS) and `vm` (EC2) are supported. |

### Supported services

| Level | Services |
|-------|----------|
| Supported | Amazon EC2, Amazon RDS (Microsoft SQL Server, MySQL, PostgreSQL) |
| Preview | CloudFront, DynamoDB, ECS, EFS, EKS, Redshift, Route53, S3, VPC, API Gateway, ALB, AppSync, Lambda, Batch, ECR, EC2 Auto Scaling, EBS, VPC Internet Gateway, VPC NAT Gateway, SNS, Athena workgroups, Data Firehose, ElastiCache, EMR, Kinesis Data Streams, Glue, EIP, ELB, ENI |

### Limitations and limits

| Item | Detail |
|------|--------|
| TCO report | Only EC2 and RDS asset types are included; export the inventory to analyze all types elsewhere |
| EC2 memory usage | Not collected; install and configure the Amazon CloudWatch agent |
| EC2 free disk space | Not collected; run a guest discovery |
| Windows EC2 instances | Cannot be collected from a Linux machine; run `mcdc` on Windows |
| Metrics window | Last 30 days; database memory usage only the last 7 days (AWS default retention) |
| Guest OS data (optional) | The workstation must reach target EC2 instances: port 22 (SSH) for Linux, port 135 (WMI) for Windows |

## Notes

- The data collected per asset type is the same table as in [aws-import-data.md](./aws-import-data.md).
- Permissive: the policy grants read-only Describe / List / Get actions with `"Resource": "*"` across the AWS account.
- Secret: the source passes the secret access key as a command-line argument; it can land in shell history. The CLI prompts for the key when it is not given (see the collection tutorial). Store the access key ID and access key only as needed, and use the AWS CloudShell route when possible.
- Corrected from the official docs: the discover commands were `./mcdc discover aws --host-config \ ` followed by `[--services AWS_SERVICE_NAMES] \ ` and `[--region AWS_REGION]`.
- The source also shows Windows forms of every command (`mcdc.exe` instead of `./mcdc`), the example command output, and AWS console steps.
- Source: https://docs.cloud.google.com/migration-center/docs/discover-aws-assets (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [aws-import-data.md](./aws-import-data.md)
- [mcdc-aws-collection-tutorial.md](./mcdc-aws-collection-tutorial.md)
