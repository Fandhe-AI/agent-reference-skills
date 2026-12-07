---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-access-points-creating.html
---

# Creating access points for an S3 file system

## Signature / Usage

Access points are application-specific entry points to a file system that simplify managing data access at scale for shared datasets. You can use access points to enforce user identities and permissions for all file system requests that are made through the access point. Additionally, access points can restrict clients to only access data within a specified root directory and its subdirectories. When you create a file system using the AWS Management Console, S3 Files automatically creates one access point for the file system.

A file system can have a maximum of 25,000 access points. For more information, see [Unsupported features, limits, and quotas](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-quotas.html). You can create access points using the Amazon S3 console, AWS CLI, or AWS SDK.

Access points for an S3 file system cannot be edited after creation. If you want to make updates, you have to delete the existing access point and create a new one.

### Using the S3 console

This section explains how to use the Amazon S3 console to create an access point for an S3 file system.

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the navigation bar, verify you are in the AWS Region of the file system for which you want to create an access point.

1. In the left navigation pane, choose **File systems**.

1. Choose your desired file system.

1. Select the **Access points** tab and select **Create access point**.

1. On the Create page, enter a **Name** for the access point.

1. (Optional) Specify a root directory path for the access point. Clients using this access point will be limited to this directory and its subdirectories. By default, S3 Files assumes the root directory for the access point to be the root directory of the file system.

1. (Optional) In the **POSIX user** panel, you can specify the full POSIX identity to use to enforce user and group information for all file operations by clients that are using the access point.
   - **User ID** – Enter a numeric POSIX user ID for the user.
   - **Group ID** – Enter a numeric POSIX group ID for the user.
   - **Secondary group IDs** – Enter an optional comma-separated list of secondary group IDs.

1. (Optional) For **Root directory creation permissions**, you can specify the permissions to use when S3 Files creates the root directory path, if specified and the root directory doesn't already exist. If the root directory already exists, including a directory imported from the linked S3 bucket, S3 Files doesn't apply these permissions. To change the directory's owner or permissions, see [Setting POSIX metadata on a directory](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-posix-permissions.html#s3-files-posix-permissions-directories).

   > [!NOTE]
   > If you don't specify any root directory ownership and permissions, and the root directory does not already exist, S3 Files will not create the root directory. Any attempts to mount the file system by using the access point will fail.

   - **Owner user ID** – Enter the numeric POSIX user ID to use as the root directory owner.
   - **Owner group ID** – Enter the numeric POSIX group ID to use as the root directory owner group.
   - **Permissions** – Enter the Unix mode of the directory. A common configuration is 755. Ensure that the execute bit is set for the access point user so that they are able to mount.

1. (Optional) Under **Tags**, you can choose to add tags to your access point.

1. Choose **Create access point**.

### Using the AWS CLI

The following `create-access-point` example command shows how you can use the AWS CLI to create an access point for an S3 file system.

```bash
aws s3files create-access-point --file-system-id {{file-system-id}} --root-directory {{root-directory}} --posix-user {{posix-user}}
```

For example:

Adapted (not in the official docs): structure member names are lowercase-initial as in the S3 Files API (`path`, `creationPermissions`, `ownerUid`, `ownerGid`, `permissions`, `uid`, `gid`; tags use `key` / `value`).

```bash
aws s3files create-access-point --file-system-id fs-abcdef0123456789a --client-token 010102020-3 \
  --root-directory "path=/s3files/mobileapp/east,creationPermissions={ownerUid=0,ownerGid=11,permissions=775}" \
  --posix-user "uid=22,gid=4" \
  --tags key=Name,value=east-users
```

> [!NOTE]
> If multiple requests to create access points on the same file system are sent in quick succession, and the file system is nearing the access points limit, you may experience a throttling response for these requests. This is to ensure that the file system does not exceed the access point quota.

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-access-points-creating.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-access-points-creating.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Adapted from the official docs: the source example uses capitalized member names (`Path`, `CreationPermissions`, `OwnerUid`, `Key`, `Value`, ...); the S3 Files API defines them with lowercase initials, so the example uses those.

## Related

- [working-with-amazon-s3-files](./README.md)
- [Deleting mount targets](./s3-files-mount-targets-deleting.md)
- [Creating file system policies](./s3-files-file-system-policies-creating.md)
- [Deleting file system policies](./s3-files-file-system-policies-deleting.md)
- [Deleting access points for an S3 file system](./s3-files-access-points-deleting.md)
- [Tagging S3 Files resources](./s3-files-tagging.md)
- [Understanding how synchronization works](./s3-files-synchronization.md)
