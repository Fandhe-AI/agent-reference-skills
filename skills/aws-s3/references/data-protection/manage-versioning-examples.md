---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/manage-versioning-examples.html
---

# Enabling versioning on buckets

## Signature / Usage

You can use S3 Versioning to keep multiple versions of an object in one bucket. This section provides examples of how to enable versioning on a bucket using the console, REST API, AWS SDKs, and AWS Command Line Interface (AWS CLI). 

> [!NOTE]
> After enabling versioning on a bucket for the first time, it may take up to 15 minutes for the change to fully propagate across the S3 system. During this time, `GET` requests for objects created or updated after enabling versioning may result in `HTTP 404 NoSuchKey` errors. We recommend waiting 15 minutes after enabling versioning before performing any write operations (`PUT` or `DELETE`) on objects in the bucket. This waiting period helps avoid potential issues with object visibility and version tracking.

For more information about S3 Versioning, see [Retaining multiple versions of objects with S3 Versioning](https://docs.aws.amazon.com/AmazonS3/latest/userguide/Versioning.html). For information about working with objects that are in versioning-enabled buckets, see [Working with objects in a versioning-enabled bucket](https://docs.aws.amazon.com/AmazonS3/latest/userguide/manage-objects-versioned-bucket.html).

To learn more about how to use S3 Versioning to protect data, see [Tutorial: Protecting data on Amazon S3 against accidental deletion or application bugs using S3 Versioning, S3 Object Lock, and S3 Replication](https://aws.amazon.com/getting-started/hands-on/protect-data-on-amazon-s3/?ref=docs_gateway/amazons3/manage-versioning-examples.html).

Each S3 bucket that you create has a *versioning* subresource associated with it. (For more information, see [General purpose buckets configuration options](https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingBucket.html#bucket-config-options-intro).) By default, your bucket is *unversioned*, and the versioning subresource stores the empty versioning configuration, as follows.

```xml
<VersioningConfiguration xmlns="http://s3.amazonaws.com/doc/2006-03-01/"> 
</VersioningConfiguration>
```

To enable versioning, you can send a request to Amazon S3 with a versioning configuration that includes a status. 

```xml
<VersioningConfiguration xmlns="http://s3.amazonaws.com/doc/2006-03-01/"> 
  <Status>Enabled</Status> 
</VersioningConfiguration>
```

To suspend versioning, you set the status value to `Suspended`.

The bucket owner and all authorized users can enable versioning. The bucket owner is the AWS account that created the bucket (the root account). For more information about permissions, see [Identity and Access Management for Amazon S3](https://docs.aws.amazon.com/AmazonS3/latest/userguide/security-iam.html).

The following sections provide more detail about enabling S3 Versioning using the console, AWS CLI, and the AWS SDKs.

### Using the S3 console

Follow these steps to use the AWS Management Console to enable versioning on an S3 bucket.

**To enable or disable versioning on an S3 general purpose bucket**

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the left navigation pane, choose **General purpose buckets**.

1. In the buckets list, choose the name of the bucket that you want to enable versioning for.

1. Choose **Properties**.

1. Under **Bucket Versioning**, choose **Edit**.

1. Choose **Suspend** or **Enable**, and then choose **Save changes**.

> [!NOTE]
> You can use AWS multi-factor authentication (MFA) with versioning. When you use MFA with versioning, you must provide your AWS account’s access keys and a valid code from the account’s MFA device to permanently delete an object version or suspend or reactivate versioning.   
> To use MFA with versioning, you enable `MFA Delete`. However, you can't enable `MFA Delete` using the AWS Management Console. You must use the AWS Command Line Interface (AWS CLI) or the API. For more information, see [Configuring MFA delete](https://docs.aws.amazon.com/AmazonS3/latest/userguide/MultiFactorAuthenticationDelete.html).

### Using the AWS CLI

The following example enables versioning on an S3 general purpose bucket. 

```bash
aws s3api put-bucket-versioning --bucket {{amzn-s3-demo-bucket1}} --versioning-configuration Status=Enabled
```

The following example enables S3 Versioning and multi-factor authentication (MFA) delete on a bucket for a physical MFA device. For physical MFA devices, in the `--mfa` parameter, pass a concatenation of the MFA device serial number, a space character, and the value that is displayed on your authentication device.

```
aws s3api put-bucket-versioning --bucket {{amzn-s3-demo-bucket1}} --versioning-configuration Status=Enabled,MFADelete=Enabled --mfa "{{SerialNumber 123456}}"
```

The following example enables S3 Versioning and multi-factor authentication (MFA) delete on a bucket for a virtual MFA device. For virtual MFA devices, in the `--mfa` parameter, pass a concatenation of the MFA device ARN, a space character, and the value that is displayed on your authentication device.

```
aws s3api put-bucket-versioning --bucket {{amzn-s3-demo-bucket1}} --versioning-configuration Status=Enabled,MFADelete=Enabled --mfa "arn:aws:iam::{{account-id}}:mfa/root-account-mfa-device {{123789}}"
```

> [!NOTE]
> Using MFA delete requires an approved physical or virtual authentication device. For more information about using MFA delete in Amazon S3, see [Configuring MFA delete](https://docs.aws.amazon.com/AmazonS3/latest/userguide/MultiFactorAuthenticationDelete.html).

For more information about enabling versioning using the AWS CLI, see [put-bucket-versioning](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/put-bucket-versioning.html) in the *AWS CLI Command Reference*.

### Using the AWS SDKs

#### Python

The following Python code example creates an Amazon S3 bucket, enables it for versioning, and configures a lifecycle that expires noncurrent object versions after 7 days.

Adapted (not in the official docs): the function first checks with `head_bucket` and stops when the bucket already exists instead of reusing it (in `us-east-1`, `CreateBucket` on an existing own bucket returns 200 and resets its ACL rather than raising `BucketAlreadyOwnedByYou`), because `LifecycleConfiguration().put` replaces the whole lifecycle configuration of an existing bucket. It also omits `CreateBucketConfiguration` in `us-east-1`, where passing a `LocationConstraint` fails with `InvalidLocationConstraint`.

```Python
def create_versioned_bucket(bucket_name, prefix):
    """
    Creates an Amazon S3 bucket, enables it for versioning, and configures a lifecycle
    that expires noncurrent object versions after 7 days.

    Adding a lifecycle configuration to a versioned bucket is a best practice.
    It helps prevent objects in the bucket from accumulating a large number of
    noncurrent versions, which can slow down request performance.

    Usage is shown in the usage_demo_single_object function at the end of this module.

    :param bucket_name: The name of the bucket to create.
    :param prefix: Identifies which objects are automatically expired under the
                   configured lifecycle rules.
    :return: The newly created bucket.
    """
    try:
        # In us-east-1, CreateBucket on a bucket you already own returns 200 instead of
        # BucketAlreadyOwnedByYou, so check for existence first.
        try:
            s3.meta.client.head_bucket(Bucket=bucket_name)
        except ClientError as head_error:
            if head_error.response["Error"]["Code"] not in ("404", "NoSuchBucket", "NotFound"):
                raise
        else:
            raise RuntimeError(
                f"Bucket {bucket_name} already exists; stopping so that its existing "
                "lifecycle configuration is not overwritten."
            )
        region = s3.meta.client.meta.region_name
        if region == "us-east-1":
            bucket = s3.create_bucket(Bucket=bucket_name)
        else:
            bucket = s3.create_bucket(
                Bucket=bucket_name,
                CreateBucketConfiguration={"LocationConstraint": region},
            )
        logger.info("Created bucket %s.", bucket.name)
    except ClientError as error:
        if error.response["Error"]["Code"] == "BucketAlreadyOwnedByYou":
            logger.error(
                "Bucket %s already exists; stopping so that its existing "
                "lifecycle configuration is not overwritten.",
                bucket_name,
            )
            raise
        else:
            logger.exception("Couldn't create bucket %s.", bucket_name)
            raise

    try:
        bucket.Versioning().enable()
        logger.info("Enabled versioning on bucket %s.", bucket.name)
    except ClientError:
        logger.exception("Couldn't enable versioning on bucket %s.", bucket.name)
        raise

    try:
        expiration = 7
        bucket.LifecycleConfiguration().put(
            LifecycleConfiguration={
                "Rules": [
                    {
                        "Status": "Enabled",
                        "Prefix": prefix,
                        "NoncurrentVersionExpiration": {"NoncurrentDays": expiration},
                    }
                ]
            }
        )
        logger.info(
            "Configured lifecycle to expire noncurrent versions after %s days "
            "on bucket %s.",
            expiration,
            bucket.name,
        )
    except ClientError as error:
        logger.warning(
            "Couldn't configure lifecycle on bucket %s because %s. "
            "Continuing anyway.",
            bucket.name,
            error,
        )

    return bucket
```

## Notes

- Adapted from the official docs: the Python example reused an existing bucket on `BucketAlreadyOwnedByYou` and then overwrote its lifecycle configuration; it now checks with `head_bucket` first and stops if the bucket exists (in `us-east-1`, `CreateBucket` on an own existing bucket returns 200 instead of `BucketAlreadyOwnedByYou`, and resets the ACL); `BucketAlreadyOwnedByYou` is still re-raised. `CreateBucketConfiguration` is also omitted in `us-east-1`, where a `LocationConstraint` is rejected with `InvalidLocationConstraint`.
- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/manage-versioning-examples.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/manage-versioning-examples.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Dropped languages: .NET, Java (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- Omitted: the paragraph that introduces the SDK examples ("The following examples enable versioning on a bucket and then retrieve versioning status using the AWS SDK for Java and the AWS SDK for .NET. ..."), because it names only the two dropped SDK languages; the Python example that remains creates a bucket, enables versioning and configures a lifecycle.
- The source marks user input placeholders with `{{...}}` (and `{{{{...}}}}` where the value sits inside another placeholder); they are kept verbatim.
- Caution: enabling MFA delete (the `MFADelete=Enabled` examples) requires the bucket owner's root credentials and an MFA device; see [Configuring MFA delete](./multifactorauthenticationdelete.md).
- Distance: this page is about Amazon S3 bucket versioning; for Cloudflare R2 see cloudflare-storage, for Google Cloud Storage see gcp-storage, and for Supabase Storage see supabase.

## Related

- [data-protection](./README.md)
- [Retaining multiple versions of objects with S3 Versioning](./versioning.md)
- [How S3 Versioning works](./versioning-workflows.md)
- [Configuring MFA delete](./multifactorauthenticationdelete.md)
