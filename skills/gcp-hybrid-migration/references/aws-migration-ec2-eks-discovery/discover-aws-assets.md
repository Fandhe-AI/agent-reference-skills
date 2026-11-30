---
source: https://docs.cloud.google.com/migration-center/docs/discover-aws-assets
---

# Run an AWS inventory discovery with the mcdc CLI

Run an inventory discovery on an AWS account with the Migration Center discovery client CLI (`mcdc`). It collects asset data and sends it to Migration Center, where you complete the assessment. The CLI downloads to Linux or Windows machines; a Windows EC2 instance is recommended because it supports all available collection methods.

## Signature / Usage

### AWS IAM policy for the mcdc CLI

Create an AWS IAM policy with these permissions (read-only inventory actions on all resources) and attach it to the IAM user, or run from AWS CloudShell with your existing credentials.

Adapted (not in the official docs): `apigateway:GetRestApis` and `apigateway:GetTags` are replaced with the IAM action `apigateway:GET`, `ecr:GetEncryptionConfiguration` (not an IAM action) is removed, and the seven Amazon EFS actions use the service prefix `elasticfilesystem:` instead of `efs:`; the other actions are as the source writes them.

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": [
        "apigateway:GET",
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
        "ecr:ListTagsForResource",
        "ecs:DescribeClusters",
        "ecs:DescribeContainerInstances",
        "ecs:DescribeServices",
        "ecs:DescribeTasks",
        "ecs:ListClusters",
        "ecs:ListContainerInstances",
        "ecs:ListServices",
        "ecs:ListTasks",
        "elasticfilesystem:DescribeAccessPoints",
        "elasticfilesystem:DescribeBackupPolicy",
        "elasticfilesystem:DescribeFileSystems",
        "elasticfilesystem:DescribeLifecycleConfiguration",
        "elasticfilesystem:DescribeMountTargets",
        "elasticfilesystem:DescribeReplicationConfigurations",
        "elasticfilesystem:ListTagsForResource",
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

With an AWS access key (create a dedicated IAM user, attach the policy, then create an access key), run the command without the key flags and enter the access key ID and secret access key when `mcdc` prompts for them:

Adapted (not in the official docs): same continuation and bracket fix as above; `--access-key-id AWS_ACCESS_KEY_ID --secret-access-key AWS_ACCESS_KEY` are left out so the secret access key is entered at the prompt instead of on the command line (as in the collection tutorial's `./mcdc discover aws -r REGION`).

```bash
./mcdc discover aws --services AWS_SERVICE_NAMES --region AWS_REGION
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
| Access key ID / secret access key (prompt) | Access key ID and secret access key of the IAM user you created; the source also passes them as `--access-key-id AWS_ACCESS_KEY_ID` and `--secret-access-key AWS_ACCESS_KEY`. |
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
- Corrected from the official docs: the source lists the Amazon EFS actions as `efs:DescribeAccessPoints`, `efs:DescribeBackupPolicy`, `efs:DescribeFileSystems`, `efs:DescribeLifecycleConfiguration`, `efs:DescribeMountTargets`, `efs:DescribeReplicationConfigurations` and `efs:ListTagsForResource`. The Amazon EFS API model (API version 2015-02-01) bundled with AWS CLI 2.34.38 states the required permissions with the prefix `elasticfilesystem:` (for example "This operation requires permissions for the elasticfilesystem:DescribeFileSystems action"), and names `elasticfilesystem:DescribeAccessPoints`, `elasticfilesystem:DescribeFileSystems`, `elasticfilesystem:DescribeLifecycleConfiguration` and `elasticfilesystem:DescribeMountTargets` for the operations of the same names; for `ListTagsForResource` it states that the operation "requires permissions for the elasticfilesystem:DescribeAccessPoints action", which the policy already includes. The action names `DescribeBackupPolicy`, `DescribeReplicationConfigurations` and `ListTagsForResource` are kept from the source with the corrected prefix; that model does not name an IAM action for them.
- Corrected from the official docs: the source lists `apigateway:GetRestApis` and `apigateway:GetTags`. In the Service Authorization Reference for Amazon API Gateway Management (service prefix `apigateway`), the API operations `GetRestApis` and `GetTags` both map to the IAM action `apigateway:GET` ("Grants permission to read a particular resource", access level Read); the policy above lists `apigateway:GET` once in their place. With `"Resource": "*"`, `apigateway:GET` allows reading every API Gateway resource in the account; to narrow it, put it in a separate statement whose `Resource` lists the resource types the reference defines for these operations, such as `arn:${Partition}:apigateway:${Region}::/restapis`, `arn:${Partition}:apigateway:${Region}::/restapis/${RestApiId}` and `arn:${Partition}:apigateway:${Region}::/tags/${UrlEncodedResourceARN}`.
- Corrected from the official docs: the source lists `ecr:GetEncryptionConfiguration`. The Service Authorization Reference for Amazon Elastic Container Registry (service prefix `ecr`) defines no such action and no `GetEncryptionConfiguration` API operation, so the line is removed. A repository's `encryptionConfiguration` is part of the `Repository` object that `DescribeRepositories` returns (Amazon ECR API model, API version 2015-09-21, in AWS CLI 2.34.38), and `ecr:DescribeRepositories` is in the policy.
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_amazonapigatewaymanagement.html (retrieved 2026-11-30)
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_amazonelasticcontainerregistry.html (retrieved 2026-11-30)
- Permissive: the policy grants read-only Describe / List / Get actions with `"Resource": "*"` across the AWS account.
- Adapted from the official docs: the source's access-key command is `./mcdc discover aws --access-key-id AWS_ACCESS_KEY_ID --secret-access-key AWS_ACCESS_KEY --services AWS_SERVICE_NAMES --region AWS_REGION`, which puts the secret access key on the command line, where it can land in shell history and process listings. The example leaves out both key flags; the collection tutorial (https://docs.cloud.google.com/migrate/containers/docs/mcdc-aws-collection-tutorial, retrieved 2026-11-30) says "The `mcdc` CLI prompts you for your access key ID and secret access key" for `./mcdc discover aws -r REGION`. Store the access key ID and access key only as needed, and use the AWS CloudShell route when possible.
- Corrected from the official docs: the discover commands were `./mcdc discover aws --host-config \ ` followed by `[--services AWS_SERVICE_NAMES] \ ` and `[--region AWS_REGION]`.
- The source also shows Windows forms of every command (`mcdc.exe` instead of `./mcdc`), the example command output, and AWS console steps.
- Source: https://docs.cloud.google.com/migration-center/docs/discover-aws-assets (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [aws-import-data.md](./aws-import-data.md)
- [mcdc-aws-collection-tutorial.md](./mcdc-aws-collection-tutorial.md)
