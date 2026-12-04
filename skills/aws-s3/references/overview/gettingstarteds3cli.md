---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/GettingStartedS3CLI.html
---

# Getting started with Amazon S3 using the AWS CLI

## Signature / Usage

You can get started with Amazon S3 by using the AWS Command Line Interface (AWS CLI) to work with general purpose buckets and objects. A bucket is a container for objects. An object is a file and any metadata that describes that file.

To store an object in Amazon S3, you create a bucket and then upload the object to the bucket. When the object is in the bucket, you can open it, download it, and move it. When you no longer need an object or a bucket, you can clean up your resources.

With Amazon S3, you pay only for what you use. For more information about Amazon S3 features and pricing, see [Amazon S3](https://aws.amazon.com/s3/). If you are a new Amazon S3 customer, you can get started with Amazon S3 for free. For more information, see [AWS Free Tier](https://aws.amazon.com/free/).

> [!NOTE]
> For more information about using the Amazon S3 Express One Zone storage class with directory buckets, see [Tutorial: Getting started with S3 Express One Zone](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-getting-started.html) and [Working with directory buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-buckets-overview.html).

### Setting up

Before you begin using the AWS CLI with Amazon S3, make sure that you have:
- Signed up for an AWS account. For instructions, see [Setting up Amazon S3](https://docs.aws.amazon.com/AmazonS3/latest/userguide/GetStartedWithS3.html#setting-up-s3).
- Created a user with `s3:*` permissions. For instructions, see [Setting up Amazon S3](https://docs.aws.amazon.com/AmazonS3/latest/userguide/GetStartedWithS3.html#setting-up-s3).
- Installed and configured the AWS CLI. For instructions, see [Installing or updating the latest version of the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html) in the *AWS Command Line Interface User Guide*.

To verify that the AWS CLI is properly configured, run the following command:

```bash
aws sts get-caller-identity
```

For more information, see [get-caller-identity](https://docs.aws.amazon.com/cli/latest/reference/sts/get-caller-identity.html) in the *AWS CLI Command Reference*.

This command displays a list of available Amazon S3 commands if the AWS CLI is properly installed and configured.

### Step 1: Create your first Amazon S3 bucket

After you set up the AWS CLI, you're ready to create a bucket in Amazon S3. Every object in Amazon S3 is stored in a bucket. Before you can store data in Amazon S3, you must create a bucket.

> [!NOTE]
> You are not charged for creating a bucket. You are charged only for storing objects in the bucket and for transferring objects in and out of the bucket. The charges that you incur through following the examples in this guide are minimal (less than $1). For more information about storage charges, see [Amazon S3 pricing](https://aws.amazon.com/s3/pricing/).

**To create a bucket**

1. Create a bucket using the `s3api create-bucket` command. Replace `{{amzn-s3-demo-bucket}}` with a unique bucket name and `us-east-1` with your desired Region:

   ```bash
   aws s3api create-bucket --bucket {{amzn-s3-demo-bucket}} --region {{us-east-1}}
   ```

   For Regions other than us-east-1, you need to specify the location constraint:

   ```bash
   aws s3api create-bucket --bucket {{amzn-s3-demo-bucket}} --region {{us-west-2}} --create-bucket-configuration LocationConstraint={{us-west-2}}
   ```

   > [!NOTE]
   > After you create a bucket, you can't change its Region.
   > To minimize latency and costs and address regulatory requirements, choose a Region close to you. Objects stored in a Region never leave that Region unless you explicitly transfer them to another Region. For a list of Amazon S3 AWS Regions, see [AWS service endpoints](https://docs.aws.amazon.com/general/latest/gr/rande.html#s3_region) in the *Amazon Web Services General Reference*.
   > The bucket name must:
   > Be unique within a partition. A partition is a grouping of Regions. AWS currently has three partitions: `aws` (commercial Regions), `aws-cn` (China Regions), and `aws-us-gov` (AWS GovCloud (US) Regions).
   > Be between 3 and 63 characters long.
   > Consist only of lowercase letters, numbers, periods (.), and hyphens (-). For best compatibility, we recommend that you avoid using periods (.) in bucket names, except for buckets that are used only for static website hosting.
   > Begin and end with a letter or number.
   > After you create the bucket, you can't change its name.
   > Don't include sensitive information in the bucket name. The bucket name is visible in the URLs that point to the objects in the bucket.

1. Verify that your bucket was created by listing all buckets:

   ```bash
   aws s3 ls
   ```

1. For [Object Ownership](https://docs.aws.amazon.com/AmazonS3/latest/userguide/about-object-ownership.html), you can disable or enable ACLs and control ownership of objects uploaded to your bucket.

   **ACLs disabled**

   To set **Bucket owner enforced** (default) – ACLs are disabled, and the bucket owner automatically owns and has full control over every object in the general purpose bucket:

   ```bash
   aws s3api put-bucket-ownership-controls --bucket {{amzn-s3-demo-bucket}} --ownership-controls="Rules=[{ObjectOwnership=BucketOwnerEnforced}]"
   ```

   > [!NOTE]
   > By default, ACLs are disabled. A majority of modern use cases in Amazon S3 no longer require the use of ACLs. We recommend that you keep ACLs disabled, except in circumstances where you must control access for each object individually. For more information, see [Controlling ownership of objects and disabling ACLs for your bucket](https://docs.aws.amazon.com/AmazonS3/latest/userguide/about-object-ownership.html).

   **ACLs enabled**
   - To set **Bucket owner preferred** – The bucket owner owns and has full control over new objects that other accounts write to the bucket with the `bucket-owner-full-control` canned ACL:

     ```bash
     aws s3api put-bucket-ownership-controls --bucket {{amzn-s3-demo-bucket}} --ownership-controls="Rules=[{ObjectOwnership=BucketOwnerPreferred}]"
     ```

     If you apply the **Bucket owner preferred** setting and want to require all Amazon S3 uploads to include the `bucket-owner-full-control` canned ACL, you can [Requiring the bucket-owner-full-control canned ACL for Amazon S3 `PUT` operations (bucket owner preferred)](https://docs.aws.amazon.com/AmazonS3/latest/userguide/ensure-object-ownership.html#ensure-object-ownership-bucket-policy) that allows only object uploads that use this ACL.
   - To set **Object writer** – The AWS account that uploads an object owns the object, has full control over it, and can grant other users access to it through ACLs:

     ```bash
     aws s3api put-bucket-ownership-controls --bucket {{amzn-s3-demo-bucket}} --ownership-controls="Rules=[{ObjectOwnership=ObjectWriter}]"
     ```

   > [!NOTE]
   > The default setting is **Bucket owner enforced**. To apply the default setting and keep ACLs disabled, only the `s3:CreateBucket` permission is needed. To enable ACLs, you must have the `s3:PutBucketOwnershipControls` permission.

   To check the current Object Ownership setting for your bucket:

   ```bash
   aws s3api get-bucket-ownership-controls --bucket {{amzn-s3-demo-bucket}}
   ```

1. To verify that **Block Public Access** is enabled (it's enabled by default for new buckets):

   ```bash
   aws s3api get-public-access-block --bucket {{amzn-s3-demo-bucket}}
   ```

   By default, all four **Block Public Access** settings are enabled for new buckets. We recommend that you keep all settings enabled, unless you know that you need to turn off one or more of them for your specific use case. For more information about blocking public access, see [Blocking public access to your Amazon S3 storage](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-control-block-public-access.html).

   If you need to enable **Block Public Access**, use the following command:

   ```bash
   aws s3api put-public-access-block --bucket {{amzn-s3-demo-bucket}} --public-access-block-configuration "BlockPublicAcls=true,IgnorePublicAcls=true,BlockPublicPolicy=true,RestrictPublicBuckets=true"
   ```

   > [!NOTE]
   > To enable all Block Public Access settings, only the `s3:CreateBucket` permission is required. To turn off any Block Public Access settings, you must have the `s3:PutBucketPublicAccessBlock` permission.

1. To enable versioning for your bucket:

   ```bash
   aws s3api put-bucket-versioning --bucket {{amzn-s3-demo-bucket}} --versioning-configuration Status=Enabled
   ```

   By default, Bucket Versioning is disabled. Versioning is a means of keeping multiple variants of an object in the same bucket. You can use versioning to preserve, retrieve, and restore every version of every object stored in your bucket. With versioning, you can recover more easily from both unintended user actions and application failures. For more information about versioning, see [Retaining multiple versions of objects with S3 Versioning](https://docs.aws.amazon.com/AmazonS3/latest/userguide/Versioning.html).

1. Amazon S3 Object Lock helps protect new objects from being deleted or overwritten. For more information, see [Locking objects with Object Lock](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html). To enable [Locking objects with Object Lock](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html) (requires bucket versioning):

   For a new bucket:

   ```bash
   aws s3api create-bucket --bucket {{amzn-s3-demo-bucket}} --region {{us-east-1}} --object-lock-enabled-for-bucket
   ```

   For an existing bucket:

   ```bash
   aws s3api put-object-lock-configuration --bucket {{amzn-s3-demo-bucket}} --object-lock-configuration '{"ObjectLockEnabled": "Enabled"}'
   ```

   If you want to set a default [Locking objects with Object Lock](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html) along with enabling Object Lock, you can use:

   ```bash
   aws s3api put-object-lock-configuration --bucket {{amzn-s3-demo-bucket}} --object-lock-configuration '{"ObjectLockEnabled":"Enabled","Rule":{"DefaultRetention":{"Mode":"COMPLIANCE","Days":30}}}'
   ```

   You can replace `"COMPLIANCE"` with `"GOVERNANCE"` for a less restrictive mode, and adjust the number of days as needed.

   > [!NOTE]
   > To create an Object Lock enabled bucket, you must have the following permissions: `s3:CreateBucket`, `s3:PutBucketVersioning`, and `s3:PutBucketObjectLockConfiguration`.

1. You can add tags to your bucket. With AWS cost allocation, you can use bucket tags to annotate billing for your use of a bucket. A tag is a key-value pair that represents a label that you assign to a bucket. For more information, see [Using cost allocation S3 bucket tags](https://docs.aws.amazon.com/AmazonS3/latest/userguide/CostAllocTagging.html).

   To add tags to your bucket:

   ```bash
   aws s3api put-bucket-tagging --bucket {{amzn-s3-demo-bucket}} --tagging 'TagSet=[{Key=Purpose,Value=Testing},{Key=Environment,Value=Development}]'
   ```

1. Buckets and new objects are encrypted by using server-side encryption with Amazon S3 managed keys (`SSE-S3`) as the base level of encryption configuration. To verify the default encryption of your bucket, use the following command:

   ```bash
   aws s3api get-bucket-encryption --bucket {{amzn-s3-demo-bucket}}
   ```

   You can also configure server-side encryption with AWS KMS keys (`SSE-KMS`) and dual-layer server-side encryption with AWS KMS keys (`DSSE-KMS`) for your bucket. Both the AWS managed key (`aws/s3`) and your customer managed keys can be used as your AWS KMS key for `SSE-KMS` and `DSSE-KMS` encryption configuration. For more information about customer managed keys, see [Customer keys and AWS keys](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#key-mgmt) in the *AWS Key Management Service Developer Guide*. For more information about creating an AWS KMS key, see [Creating keys](https://docs.aws.amazon.com/kms/latest/developerguide/create-keys.html) in the *AWS Key Management Service Developer Guide*.

   > [!IMPORTANT]
   > The AWS KMS key must be in the same AWS Region as your Amazon S3 bucket. Cross-region KMS keys aren't supported for Amazon S3 bucket encryption.

   When you configure your bucket to use default encryption with SSE-KMS, you can also use Amazon S3 Bucket Keys. Amazon S3 Bucket Keys lower the cost of encryption by decreasing request traffic from Amazon S3 to AWS KMS. For more information, see [Reducing the cost of SSE-KMS with Amazon S3 Bucket Keys](https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucket-key.html). Amazon S3 Bucket Keys aren't supported for DSSE-KMS. In the AWS CLI, Amazon S3 Bucket Keys are NOT enabled by default when creating a new bucket. This is different from the console behavior where they are enabled by default.

   To configure `SSE-KMS` and enable Amazon S3 Bucket Keys:

   ```bash
   aws s3api put-bucket-encryption --bucket {{amzn-s3-demo-bucket}} --server-side-encryption-configuration "{\"Rules\":[{\"ApplyServerSideEncryptionByDefault\":{\"SSEAlgorithm\":\"aws:kms\",\"KMSMasterKeyID\":\"YOUR-KMS-KEY-ARN\"},\"BucketKeyEnabled\":true}]}"
   ```

   To check whether Amazon S3 Bucket Keys are enabled for a bucket:

   ```bash
   aws s3api get-bucket-encryption --bucket {{amzn-s3-demo-bucket}}
   ```

   The output will include a `BucketKeyEnabled` field set to either `true` or `false`.

   To configure `DSSE-KMS`, use the following command:

   ```bash
   aws s3api put-bucket-encryption --bucket {{amzn-s3-demo-bucket}} --server-side-encryption-configuration '{"Rules":[{"ApplyServerSideEncryptionByDefault":{"SSEAlgorithm":"aws:kms:dsse","KMSMasterKeyID":"{{YOUR-KMS-KEY-ARN}}"}}]}'
   ```

   For more information about default encryption, see [Setting default server-side encryption behavior for Amazon S3 buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucket-encryption.html). For more information about SSE-S3, see [Using server-side encryption with Amazon S3 managed keys (SSE-S3)](https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingServerSideEncryption.html).

   > [!IMPORTANT]
   > If you use the SSE-KMS or DSSE-KMS option for your default encryption configuration, you are subject to the requests per second (RPS) quota of AWS KMS. You can reduce KMS API calls by enabling Amazon S3 Bucket Keys, which decreases the number of requests sent to AWS KMS. For more information about AWS KMS quotas and how to request a quota increase, see [Quotas](https://docs.aws.amazon.com/kms/latest/developerguide/limits.html) in the *AWS Key Management Service Developer Guide*.

You've created a bucket in Amazon S3. Next step is to upload an object to your bucket.

### Step 2: Upload an object to your bucket

After creating a bucket in Amazon S3, you're ready to upload an object to the bucket. An object can be any kind of file: a text file, a photo, a video, and so on.

**To upload an object to a bucket**

1. Create a simple text file to upload. You can use any text editor or run the following command:

   ```
   echo 'Hello, Amazon S3!' > example.txt
   ```

1. Upload the file to your bucket using the s3 cp command:

   ```bash
   aws s3 cp example.txt s3://{{amzn-s3-demo-bucket}}/
   ```

   If the upload is successful, you'll see output similar to:

   ```
   upload: ./example.txt to s3://{{amzn-s3-demo-bucket}}/example.txt
   ```

1. Verify that the object was uploaded by listing the contents of your bucket:

   ```bash
   aws s3 ls s3://{{amzn-s3-demo-bucket}}/
   ```

You've successfully uploaded an object to your bucket. Next step is to download an object.

### Step 3: Download an object

After you upload an object to a bucket, you can view information about your object and download the object to your local computer.

**To download an object from an Amazon S3 bucket**

1. To get information about your object:

   ```bash
   aws s3api head-object --bucket {{amzn-s3-demo-bucket}} --key example.txt
   ```

   This command returns metadata about the object, including its content type, content length, and last modified date.

1. Download the object to your local computer:

   ```bash
   aws s3 cp s3://{{amzn-s3-demo-bucket}}/example.txt downloaded-example.txt
   ```

   If the download is successful, you'll see output similar to:

   ```
   download: s3://{{amzn-s3-demo-bucket}}/example.txt to ./downloaded-example.txt
   ```

1. Verify the contents of the downloaded file:

   ```
   cat downloaded-example.txt
   ```

> [!NOTE]
> Unlike the console, the AWS CLI can download multiple objects at once using wildcards or the `--recursive` flag.
> When downloading objects with the AWS CLI, periods (.) at the end of object key names are preserved, unlike in the console where they are removed. This is important if your object keys end with periods.

Example of downloading multiple objects:

To download multiple objects from an Amazon S3 bucket with specific file extensions, use the recursive copy command with `exclude` and `include` filters as shown in the example.

```bash
aws s3 cp s3://{{amzn-s3-demo-bucket}}/ . --recursive --exclude "*" --include "*.txt"
```

You've successfully downloaded your object. Next step is to copy your object to a folder.

### Step 4: Copy your object to a folder

You've already added an object to a bucket and downloaded the object. Now, you create a folder and copy the object to the folder.

**To copy an object to a folder**

1. In Amazon S3, folders are represented by prefixes in object keys. Create a "folder" by copying an object with a prefix:

   ```bash
   aws s3 cp s3://{{amzn-s3-demo-source-bucket}}/example.txt s3://{{amzn-s3-demo-destination-bucket}}/favorite-files/example.txt
   ```

   If the copy is successful, you'll see output similar to:

   ```
   copy: s3://{{amzn-s3-demo-source-bucket}}/example.txt to s3://{{amzn-s3-demo-destination-bucket}}/favorite-files/example.txt
   ```

1. Verify that the object was copied by listing the contents of the folder:

   ```bash
   aws s3 ls s3://{{amzn-s3-demo-destination-bucket}}/favorite-files/
   ```

You've successfully copied your object to a folder. Next step is to delete your objects and bucket.

### Step 5: Delete your objects and bucket

When you no longer need an object or a bucket, we recommend that you delete them to prevent further charges. If you completed this getting started walkthrough as a learning exercise, and you don't plan to use your bucket or objects, we recommend that you delete your bucket and objects so that charges no longer accrue.

Before you delete your bucket, empty the bucket or delete the objects in the bucket. After you delete your objects and bucket, they are no longer available.

If you want to continue to use the same bucket name, we recommend that you delete the objects or empty the bucket, but don't delete the bucket. After you delete a bucket, the name becomes available to reuse. However, another AWS account might create a bucket with the same name before you have a chance to reuse it.

#### Deleting an object

If you want to choose which objects you delete without emptying all the objects from your bucket, you can delete an object.

Delete a specific object:

```bash
aws s3 rm s3://{{amzn-s3-demo-bucket}}/example.txt
```

If the deletion is successful, you'll see output similar to:

```
delete: s3://{{amzn-s3-demo-bucket}}/example.txt
```

#### Emptying your bucket

If you plan to delete your bucket, you must first empty your bucket, which deletes all the objects, versions, and delete markers in the bucket.

**To empty a bucket**

   > [!IMPORTANT]
   > Emptying the bucket cannot be undone. Objects added to the bucket while the empty bucket action is in progress will be deleted.

1. **Option 1:** For smaller buckets, use the `rm` command with the `--recursive` flag to delete all objects in the bucket:

   ```bash
   aws s3 rm s3://{{amzn-s3-demo-bucket}} --recursive
   ```

   This command deletes all objects in the bucket, including objects in folders.

   > [!NOTE]
   > If your bucket contains many objects or large objects, this command might time out. For buckets with large amounts of data, use the Amazon S3 Lifecycle rule to expire objects in the buckets.

   **Option 2:** Use Amazon S3 Lifecycle rules (recommended for large buckets)

   For buckets with many objects or large objects, use an Amazon S3 Lifecycle rule to automatically expire and delete all objects. Wait for the lifecycle rule to process (this may take up to 24 hours). For more information about using lifecycle rules to empty buckets, see [How do I empty an Amazon S3 bucket using a lifecycle configuration rule?](https://repost.aws/knowledge-center/s3-empty-bucket-lifecycle-rule).

1. Verify that the bucket is empty:

   ```bash
   aws s3 ls s3://{{amzn-s3-demo-bucket}}
   ```

1. If your bucket has versioning enabled, use the following commands to delete versioned objects and delete markers.

   Remove versioned objects:

   Adapted (not in the official docs): the single `delete-objects` call is repeated in batches of at most 1,000 keys and stops when the listing is empty (`Objects` is `null` when nothing is left). The loop also stops, and reports the keys, when `delete-objects` fails or returns `Errors` (for example COMPLIANCE-mode retention or missing permissions), so the same objects are not retried forever.

   ```bash
   while true; do
     objects="$(aws s3api list-object-versions --bucket {{amzn-s3-demo-bucket}} --output json --query='{Objects: Versions[0:1000].{Key:Key,VersionId:VersionId}}')"
     case "${objects}" in *'"Key"'*) ;; *) break ;; esac
     errors="$(aws s3api delete-objects --bucket {{amzn-s3-demo-bucket}} --delete "${objects}" --query 'Errors[].[Key,Code]' --output text)" || { echo "delete-objects failed" >&2; break; }
     [ "${errors}" = "None" ] || [ -z "${errors}" ] || { echo "Could not delete:" >&2; echo "${errors}" >&2; break; }
   done
   ```

   Remove delete markers:

   Adapted (not in the official docs): the single `delete-objects` call is repeated in batches of at most 1,000 keys and stops when the listing is empty (`Objects` is `null` when nothing is left). The loop also stops, and reports the keys, when `delete-objects` fails or returns `Errors` (for example COMPLIANCE-mode retention or missing permissions), so the same objects are not retried forever.

   ```bash
   while true; do
     objects="$(aws s3api list-object-versions --bucket {{amzn-s3-demo-bucket}} --output json --query='{Objects: DeleteMarkers[0:1000].{Key:Key,VersionId:VersionId}}')"
     case "${objects}" in *'"Key"'*) ;; *) break ;; esac
     errors="$(aws s3api delete-objects --bucket {{amzn-s3-demo-bucket}} --delete "${objects}" --query 'Errors[].[Key,Code]' --output text)" || { echo "delete-objects failed" >&2; break; }
     [ "${errors}" = "None" ] || [ -z "${errors}" ] || { echo "Could not delete:" >&2; echo "${errors}" >&2; break; }
   done
   ```

1. Verify that the bucket is empty of all object versions and delete markers:

   ```bash
   aws s3api list-object-versions --bucket {{amzn-s3-demo-bucket}}
   ```

   The output should show no versions or delete markers remaining.

#### Deleting your bucket

After you empty your bucket or delete all the objects from your bucket, you can delete your bucket.

> [!IMPORTANT]
> Deleting a bucket can't be undone. Bucket names are unique. If you delete your bucket, another AWS user can use the name. If you want to continue to use the same bucket name, don't delete your bucket. Instead, empty and keep the bucket.

**To delete your bucket**

1. Delete your bucket:

   ```bash
   aws s3api delete-bucket --bucket {{amzn-s3-demo-bucket}}
   ```

1. Verify that the bucket was deleted by listing all your buckets:

   ```bash
   aws s3 ls
   ```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/GettingStartedS3CLI.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/GettingStartedS3CLI.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Source inconsistency: the source says "This command displays a list of available Amazon S3 commands if the AWS CLI is properly installed and configured."; `aws sts get-caller-identity` does not list S3 commands, it returns the `UserId`, `Account` and `Arn` of the calling identity (https://docs.aws.amazon.com/cli/latest/reference/sts/get-caller-identity.html, retrieved 2026-12-02). A successful identity response means the AWS CLI is installed and has working credentials; the command and the sentence are kept as in the source.
- Adapted (not in the official docs): the two `aws s3api delete-objects` commands that delete object versions and delete markers pass the whole `list-object-versions` result in one request; the `DeleteObjects` API accepts at most 1,000 keys per request (https://docs.aws.amazon.com/AmazonS3/latest/API/API_DeleteObjects.html, retrieved 2026-12-02) and the query returns `null` when no entries exist, so each command was changed into a loop that deletes up to 1,000 entries per request until none are left.
- Adapted (not in the official docs): each loop also stops and prints the keys when `delete-objects` exits non-zero or returns `Errors` (the command exits 0 even when individual keys fail, for example under COMPLIANCE-mode retention or without `s3:DeleteObjectVersion`), so objects that cannot be deleted are reported instead of being retried forever.
- Permissions: the two Notes in the Object Ownership and Block Public Access steps describe the permissions for the default settings applied when the bucket is created. Running `aws s3api put-bucket-ownership-controls` (any `ObjectOwnership` value) requires `s3:PutBucketOwnershipControls`, and running `aws s3api put-public-access-block` (even with all four settings `true`) requires `s3:PutBucketPublicAccessBlock` (https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutBucketOwnershipControls.html and https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutPublicAccessBlock.html, retrieved 2026-12-05); `s3:CreateBucket` alone is enough only when you keep the defaults at creation. The Notes are kept as in the source.
- Delete operations: `aws s3 rm` (single object and `--recursive`), `aws s3api delete-objects` (object versions and delete markers) and `aws s3api delete-bucket` delete resources; every command keeps its `--bucket` target, and the page runs them only on the example bucket.
- The Object Lock example sets a default retention of `COMPLIANCE` mode for 30 days; the page itself mentions `GOVERNANCE` for a less restrictive mode, so try the example only on a disposable bucket.
- The `ObjectWriter` / `BucketOwnerPreferred` Object Ownership examples enable ACLs for the bucket; the page's own Note recommends keeping ACLs disabled unless you need to control access for each object individually.

## Related

- [overview](./README.md)
- [getstartedwiths3](./getstartedwiths3.md)
- [creating-buckets-s3](./creating-buckets-s3.md)
- [uploading-downloading-objects](./uploading-downloading-objects.md)
