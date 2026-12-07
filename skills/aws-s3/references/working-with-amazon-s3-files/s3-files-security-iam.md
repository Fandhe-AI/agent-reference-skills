---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-security-iam.html
---

# How S3 Files works with IAM

## Signature / Usage

This page describes how AWS Identity and Access Management (IAM) works with S3 Files and how you can use IAM policies to control access to your file systems.

S3 Files uses IAM for two distinct types of access control:
- **API access** — Controls who can create, manage, and delete S3 Files resources such as file systems, mount targets, and access points. You control this access using identity-based policies attached to IAM users, groups, or roles.
- **Client access** — Controls what clients (your mounted compute resources) can do with the file system once they connect, such as reading, writing, or accessing files as the root user. You control this access using a combination of resource-based policies, identity-based policies, access points, and POSIX permissions. Client access also depends on the network path the client uses: a mount target from within a VPC, or S3 Files Endpoints from outside a VPC. For more information, see [Connecting to your file system over VPC mount targets and S3 Files Endpoints](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-networking.html).

Using IAM, you can permit clients to perform specific actions on a file system, including read-only, write, and root access. An "allow" permission on an action in either an IAM identity policy or a file system resource policy allows access for that action. The permission does not need to be granted in both an identity and a resource policy.

Your S3 bucket policies on your linked S3 bucket also govern access from your compute resource and your file system to your S3 bucket. You must also make sure that the bucket policies of your source bucket don't deny access from your compute resource or file system. For more details, see [Bucket policies for Amazon S3](https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucket-policies.html).

### Identity-based policies

Identity-based policies are JSON policies that you attach to IAM users, groups, or roles. You can provide these permissions by writing custom policies or by attaching an AWS managed policy. For more information about available managed policies for both API access and client access, see [AWS managed policies for Amazon S3 Files](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-security-iam-awsmanpol.html).

S3 Files also optimizes read performance by allowing clients to read file data directly from the source S3 bucket. When you mount an S3 file system on your compute resource, you must add an inline policy to the IAM role of your compute resource which grants permissions to read objects from the specified S3 bucket. The mount helper uses these permissions to read the S3 data. For more details on this policy, see [IAM role for attaching your file system to AWS compute resources](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-prereq-policies.html#s3-files-prereq-iam-compute-role).

### Resource-based policies

A file system policy is an IAM resource-based policy that you attach directly to a file system to control client access. You can use file system policies to grant or deny permissions for clients to perform operations such as mounting, writing, and root access.

A file system either has an empty (default) file system policy or exactly one explicit policy. S3 file system policies have a 20,000 character limit. For information on creating and managing file system policies, see [Creating file system policies](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-file-system-policies-creating.html).

### S3 Files actions for clients

You can specify the following actions in a file system policy to control client access. Actions in the `s3files` IAM name apply to every connection. Connections from outside a VPC through S3 Files Endpoints also require the matching action in the `s3files-endpoint` IAM name.

| Action | Description | Network path |
| --- | --- | --- |
| s3files:ClientMount | Provides read-only access to a file system. | VPC mount targets and S3 Files Endpoints |
| s3files:ClientWrite | Provides write permissions on a file system. | VPC mount targets and S3 Files Endpoints |
| s3files:ClientRootAccess | Provides use of the root user when accessing a file system. | VPC mount targets and S3 Files Endpoints |
| s3files-endpoint:ClientMount | Provides read-only access to a file system through S3 Files Endpoints. Required in addition to s3files:ClientMount. | S3 Files Endpoints |
| s3files-endpoint:ClientWrite | Provides write permissions on a file system through S3 Files Endpoints. Required in addition to s3files:ClientWrite. | S3 Files Endpoints |
| s3files-endpoint:ClientRootAccess | Provides use of the root user when accessing a file system through S3 Files Endpoints. Required in addition to s3files:ClientRootAccess. | S3 Files Endpoints |

Because permissions for S3 Files Endpoints use a separate IAM name, policies that grant `s3files:*` or `s3files:Client*` allow access only through VPC mount targets. To connect through S3 Files Endpoints, the mount helper also needs `s3files:CreateMountSession` in the identity policy. For more information, see [Permissions for S3 Files Endpoints](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-networking-endpoint-permissions.html).

### S3 Files condition keys for clients

You can use the following condition keys in the `Condition` element of a file system policy to further refine access control:

| Condition key | Description | Operator |
| --- | --- | --- |
| s3files:AccessPointArn | ARN of the S3 Files access point to which the client is connecting. | String |
| s3files:AccessedViaMountTarget | Whether the client connects through a VPC mount target. | Bool |
| s3files:AccessedViaRegionalEndpoint | Whether the client connects through S3 Files Endpoints. | Bool |

The `AccessedViaMountTarget` and `AccessedViaRegionalEndpoint` condition keys apply to client actions in both the `s3files` and `s3files-endpoint` IAM names. They don't apply to `s3files:CreateMountSession`.

### File system policy examples

#### Example: Grant read-only access

The following file system policy grants only `ClientMount` (read-only) permissions to the `ReadOnly` IAM role. Replace the Region, account ID, and file system ID with your values.

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Sid": "AllowReadOnly",
            "Effect": "Allow",
            "Principal": {
                "AWS": "arn:aws:iam::111122223333:role/ReadOnly"
            },
            "Action": [
                "s3files:ClientMount"
            ],
            "Resource": "arn:aws:s3files:us-east-1:111122223333:file-system/fs-0123456789abcdef0"
        }
    ]
}
```

#### Example: Grant access to an S3 Files access point

The following file system policy uses a condition element to grant a specific access point full access to the file system when mounting through the access point specified. Replace the access point ARN and account ID with your values. For more information, see [Creating access points for an S3 file system](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-access-points-creating.html).

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Sid": "AllowAccessPointFullAccess",
            "Effect": "Allow",
            "Principal": {
                "AWS": "arn:aws:iam::444455556666:role/S3FilesAccessPointFullAccess"
            },
            "Action": [
                "s3files:ClientMount",
                "s3files:ClientWrite",
                "s3files:ClientRootAccess"
            ],
            "Resource": "arn:aws:s3files:us-east-1:111122223333:file-system/fs-0123456789abcdef0",
            "Condition": {
                "StringEquals": {
                    "s3files:AccessPointArn": "arn:aws:s3files:us-east-1:111122223333:file-system/fs-0123456789abcdef0/access-point/fsap-0123456789abcdef0"
                }
            }
        }
    ]
}
```

#### Example: Allow access only from within a VPC

The following file system policy denies every action in the `s3files-endpoint` IAM name, so clients can connect only through VPC mount targets. The deny applies even if another identity policy grants access through S3 Files Endpoints. For more examples, see [Policy examples for network access](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-networking-policy-examples.html).

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Sid": "DenyEndpointAccess",
            "Effect": "Deny",
            "Principal": "*",
            "Action": "s3files-endpoint:*",
            "Resource": "arn:aws:s3files:us-east-1:111122223333:file-system/fs-0123456789abcdef0"
        }
    ]
}
```

### POSIX permissions

After IAM authorization succeeds, S3 Files enforces standard POSIX (Unix-style) permissions at the file and directory level. POSIX permissions control access based on the user ID (UID), group ID (GID), and permission bits (read, write, execute) associated with each file and directory. Access points can enforce a specific POSIX user identity for all requests, simplifying access management for shared datasets. For more information, see [Creating access points for an S3 file system](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-access-points-creating.html).

### Security groups

Security groups act as a network-level firewall that controls traffic between your compute resources and the file system's mount targets. For details on configuring security groups to get started on S3 Files, see [Security groups](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-prereq-policies.html#s3-files-prereq-security-groups).

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-security-iam.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-security-iam.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Corrected from the official docs: the source says "AWS managed policies for S3 Tables"; the link target https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-security-iam-awsmanpol.html (retrieved 2026-12-02) is titled "AWS managed policies for Amazon S3 Files", so the link text uses that title.
- Caution: the `DenyEndpointAccess` example uses `"Effect": "Deny"` with `"Principal": "*"`; it is a deny statement that blocks S3 Files Endpoints access for every principal, not a public grant.

## Related

- [working-with-amazon-s3-files](./README.md)
- [Performance specifications](./s3-files-performance.md)
- [Security for S3 Files](./s3-files-security.md)
- [Encryption](./s3-files-encryption.md)
- [AWS managed policies for Amazon S3 Files](./s3-files-security-iam-awsmanpol.md)
- [Control client access to an S3 Files file system](./s3-files-access-point-policy-examples.md)
- [POSIX permissions in S3 Files](./s3-files-posix-permissions.md)
