---
source: https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/migrate/create-an-aws-source
---

# Create an AWS source for Migrate to Virtual Machines (5.0)

Migrate to Virtual Machines (5.0) migrates EC2 instances from an AWS account to Compute Engine instances. Before migrating, create an AWS IAM policy and an IAM user, optionally tag the EC2 instances to migrate, and create a source in Google Cloud. Prerequisites: review the getting-started document, enable the VM Migration API (`vmmigration.googleapis.com`) on the host project, and check the supported operating systems for AWS as a source.

## Signature / Usage

### AWS IAM policy

Use this JSON template for migration permissions:

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "ec2:DescribeInstances",
                "ec2:DescribeVolumes",
                "ec2:DescribeInstanceTypes",
                "ec2:DescribeSnapshots",
                "ec2:CreateTags",
                "ec2:CreateSnapshots",
                "ec2:StopInstances"
            ],
            "Resource": "*"
        },
        {
            "Effect": "Allow",
            "Action": [
                "ebs:ListSnapshotBlocks",
                "ebs:ListChangedBlocks",
                "ebs:GetSnapshotBlock",
                "ec2:DeleteSnapshot",
                "ec2:DeleteTags"
            ],
            "Resource": "*",
            "Condition": {
                "StringEquals": {
                    "aws:ResourceTag/m2vm-resource": "snapshot"
                }
            }
        }
    ]
}
```

If EC2 instances use encrypted volumes with non-AWS managed keys, add this statement to the policy (replace the KMS key ARN placeholder):

```json
{
    "Effect": "Allow",
    "Action": [
        "kms:Decrypt",
        "kms:DescribeKey"
    ],
    "Resource": "<<KMS key ARN>>"
}
```

### IAM user and tags

Create an IAM user with Programmatic access, attach the policy, and store the Access key ID and Secret access key. Alternatively, configure the source with temporary credentials through an AWS Security Token Service (STS) token (see `AwsSourceDetails` in the REST reference). Optionally tag the EC2 instances to migrate (the tags `wantToMigrate` and `true` in the source image are examples).

### Create the source

In the Console: Migrate to Virtual Machines, SOURCES tab, ADD SOURCE, Add AWS Source, fill in the panel, click CREATE, and wait (up to 15 minutes, usually less) until Source status is Active. Then check the inventory for instances matching your tags or security groups. Your project is added as a target project automatically. Next, follow "Migrating individual VM".

## Options / Props

### AWS source details

| Detail | Description |
|--------|-------------|
| Name (mandatory) | String identifying the source; must conform to Compute Engine naming conventions. Cannot be updated after creation. |
| GCP region (mandatory) | Google Cloud region to migrate instances to. Cannot be updated after creation. |
| AWS region (mandatory) | AWS region (for example `eu-west-1`) to migrate EC2 instances from; the inventory shows only instances from this region. Cannot be updated after creation. A typo makes the source fail to become active and you must create a new source; copy the region from the AWS console. |
| Access Key ID (mandatory) | Part of the IAM user credentials. |
| Secret access key (mandatory) | Part of the IAM user credentials. |
| Customer managed encryption key | CMEK used for all resources created under this source; by default Google-managed keys encrypt data at rest. |
| Optional: Filter inventory by security groups | Several group names show instances in any of the groups. |
| Recommended but optional: Filter inventory by VM tags | Tags to filter the inventory by; several tags show only instances that have all tags. You can add tags to instances later but cannot change the tags the source filters by. |
| Optional: User tags for migration resource | Custom tags for the EC2 snapshots that Migrate to Virtual Machines creates. |

### Limits

| Limit | Value |
|-------|-------|
| Cloud sources per host project (AWS sources, Azure sources, or both combined) | Maximum 15 at a time (for example 10 AWS and 5 Azure). To add another, delete an existing source or use a different host project. |
| Source activation | Up to 15 minutes |

## Notes

- Caution from the source: the GCP region and AWS region fields cannot be edited after creation. Access key ID and Secret access key can be edited, but editing credentials may interrupt an ongoing replication cycle; wait 24 hours before revoking the previous credentials.
- Permissive: the first policy statement allows `ec2:StopInstances`, `ec2:CreateSnapshots` and `ec2:CreateTags` on all resources (`"Resource": "*"`); deletion of snapshots and tags is limited by the `m2vm-resource` tag condition. The KMS statement in the source uses the placeholder `<<KMS key ARN>>`.
- The source also shows the Console steps and an EC2 tag image. The usage is almost identical to using Azure as a source.
- Distance line: `gcp-security` holds KMS / CMEK; `gcp-compute` holds Compute Engine.
- Try source creation and migrations in a disposable project first; creating a source and starting replication create snapshots in your AWS account and incur costs.
- Source: https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/migrate/create-an-aws-source (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [migrate-amazon-ec2-to-compute-engine.md](./migrate-amazon-ec2-to-compute-engine.md)
- [discover-aws-assets.md](./discover-aws-assets.md)
