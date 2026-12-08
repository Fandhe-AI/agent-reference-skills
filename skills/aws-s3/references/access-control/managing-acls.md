---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/managing-acls.html
---

# Configuring ACLs

## Signature / Usage

This section explains how to manage access permissions for S3 buckets and objects using access control lists (ACLs). You can add grants to your resource ACL using the AWS Management Console, AWS Command Line Interface (CLI), REST API, or AWS SDKs.

Bucket and object permissions are independent of each other. An object does not inherit the permissions from its bucket. For example, if you create a bucket and grant write access to an account, you can't access that account’s objects unless the account explicitly grants you access.

You can grant permissions to other AWS accounts or to predefined groups. The account or group that you are granting permissions to is called the *grantee*. By default, the owner, which is the AWS account that created the bucket, has full permissions.

Each permission you grant for an account or group adds an entry in the ACL that is associated with the bucket. The ACL lists grants, which identify the grantee and the permission granted.

S3 Object Ownership is an Amazon S3 bucket-level setting that you can use to both control ownership of the objects that are uploaded to your bucket and to disable or enable ACLs. By default, Object Ownership is set to the Bucket owner enforced setting, and all ACLs are disabled. When ACLs are disabled, the bucket owner owns all the objects in the bucket and manages access to them exclusively by using access-management policies.

 A majority of modern use cases in Amazon S3 no longer require the use of ACLs. We recommend that you keep ACLs disabled, except in circumstances where you need to control access for each object individually. With ACLs disabled, you can use policies to control access to all objects in your bucket, regardless of who uploaded the objects to your bucket. For more information, see [Controlling ownership of objects and disabling ACLs for your bucket](https://docs.aws.amazon.com/AmazonS3/latest/userguide/about-object-ownership.html).

 > [!IMPORTANT]
 > If your general purpose bucket uses the Bucket owner enforced setting for S3 Object Ownership, you must use policies to grant access to your general purpose bucket and the objects in it. With the Bucket owner enforced setting enabled, requests to set access control lists (ACLs) or update ACLs fail and return the `AccessControlListNotSupported` error code. Requests to read ACLs are still supported.

 > [!WARNING]
 > Do not grant write access to the **Everyone (public access)** or **Authenticated Users group (all AWS authenticated users)** groups. For more information about the effects of granting write access to these groups, see [Amazon S3 predefined groups](https://docs.aws.amazon.com/AmazonS3/latest/userguide/acl-overview.html#specifying-grantee-predefined-groups).

### Using the S3 console to set ACL permissions for a bucket

The console displays combined access grants for duplicate grantees. To see the full list of ACLs, use the Amazon S3 REST API, AWS CLI, or AWS SDKs.

The following table shows the ACL permissions that you can configure for buckets in the Amazon S3 console.

**Amazon S3 console ACL permissions for buckets**  

| Console permission | ACL permission | Access | 
| --- | --- | --- | 
| Objects - List | READ | Allows grantee to list the objects in the bucket. | 
| Objects - Write | WRITE | Allows grantee to create new objects in the bucket. For the bucket and object owners of existing objects, also allows deletions and overwrites of those objects. | 
| Bucket ACL - Read | READ\_ACP | Allows grantee to read the bucket ACL. | 
| Bucket ACL - Write | WRITE\_ACP | Allows grantee to write the ACL for the applicable bucket. | 
| Everyone (public access): Objects - List | READ | Grants public list access for the objects in the bucket. When you grant list access to Everyone (public access), anyone in the world can list the objects in the bucket. | 
| Everyone (public access): Bucket ACL - Read | READ\_ACP | Grants public read access for the bucket ACL. When you grant read access to Everyone (public access), anyone in the world can access the bucket ACL. | 

For more information about ACL permissions, see [Access control list (ACL) overview](https://docs.aws.amazon.com/AmazonS3/latest/userguide/acl-overview.html).

> [!IMPORTANT]
> If your general purpose bucket uses the Bucket owner enforced setting for S3 Object Ownership, you must use policies to grant access to your general purpose bucket and the objects in it. With the Bucket owner enforced setting enabled, requests to set access control lists (ACLs) or update ACLs fail and return the `AccessControlListNotSupported` error code. Requests to read ACLs are still supported.

**To set ACL permissions for a bucket**

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the left navigation pane, choose **General purpose buckets**.

1. In the **Buckets** list, choose the name of the bucket that you want to set permissions for.

1. Choose **Permissions**.

1. Under **Access control list**, choose **Edit**.

   You can edit the following ACL permissions for the bucket:

   **Objects**
   - **List** – Allows a grantee to list the objects in the bucket.
   - **Write** – Allows grantee to create new objects in the bucket. For the bucket and object owners of existing objects, also allows deletions and overwrites of those objects. 

     In the S3 console, you can only grant write access to the S3 log delivery group and the bucket owner (your AWS account). Do not grant write access for other grantees. However, if you need to grant write access, you can use the AWS CLI, AWS SDKs, or the REST API. 

   **Bucket ACL**
   - **Read** – Allows grantee to read the bucket ACL.
   - **Write** – Allows grantee to write the ACL for the applicable bucket.

1. To change the bucket owner's permissions, beside **Bucket owner (your AWS account)**, clear or select from the following ACL permissions:
   - **Objects** – **List** or **Write**
   - **Bucket ACL** – **Read** or **Write**

   The *owner* refers to the AWS account root user, not an AWS Identity and Access Management IAM user. For more information about the root user, see [The AWS account root user](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_root-user.html) in the *IAM User Guide*.

1. To grant or undo permissions for the general public (everyone on the internet), beside **Everyone (public access)**, clear or select from the following ACL permissions:
   - **Objects** – **List**
   - **Bucket ACL** – **Read**

     > [!WARNING]
     > Use caution when granting the **Everyone** group public access to your S3 bucket. When you grant access to this group, anyone in the world can access your bucket. Never grant any kind of public write access to your S3 bucket.

1. To grant or undo permissions for anyone with an AWS account, beside **Authenticated Users group (anyone with an AWS account)**, clear or select from the following ACL permissions:
   - **Objects** – **List**
   - **Bucket ACL** – **Read**

1. To grant or undo permissions for Amazon S3 to write server access logs to the bucket, under **S3 log delivery group**, clear or select from the following ACL permissions:
   - **Objects** – **List** or **Write** 
   - **Bucket ACL** – **Read** or **Write** 

     If a bucket is set up as the target to receive access logs, the bucket permissions must allow the **Log Delivery** group write access. When you enable server access logging on a bucket, the Amazon S3 console grants write access to the **Log Delivery** group for the target bucket that you choose. For more information about server access logging, see [Enabling Amazon S3 server access logging](https://docs.aws.amazon.com/AmazonS3/latest/userguide/enable-server-access-logging.html).

1. To grant access to another AWS account, do the following:

   1. Choose **Add grantee**.

   1. In the **Grantee** box, enter the canonical ID of the other AWS account.

   1. Select from the following ACL permissions:
      - **Objects** – **List** or **Write**
      - **Bucket ACL** – **Read** or **Write**

        > [!WARNING]
        > When you grant other AWS accounts access to your resources, be aware that the AWS accounts can delegate their permissions to users under their accounts. This is known as *cross-account access*. For information about using cross-account access, see [Creating a Role to Delegate Permissions to an IAM User](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_create_for-user.html) in the *IAM User Guide*. 

1. To remove access to another AWS account, under **Access for other AWS accounts**, choose **Remove**.

1. To save your changes, choose **Save changes**.

### Using the S3 console to set ACL permissions for an object

The console displays combined access grants for duplicate grantees. To see the full list of ACLs, use the Amazon S3 REST API, AWS CLI, or AWS SDKs. The following table shows the ACL permissions that you can configure for objects in the Amazon S3 console.

**Amazon S3 console ACL permissions for objects**  

| Console permission | ACL permission | Access | 
| --- | --- | --- | 
| Object - Read | READ | Allows grantee to read the object data and its metadata. | 
| Object ACL - Read | READ\_ACP | Allows grantee to read the object ACL. | 
| Object ACL - Write | WRITE\_ACP | Allows grantee to write the ACL for the applicable object | 

For more information about ACL permissions, see [Access control list (ACL) overview](https://docs.aws.amazon.com/AmazonS3/latest/userguide/acl-overview.html).

> [!IMPORTANT]
> If your general purpose bucket uses the Bucket owner enforced setting for S3 Object Ownership, you must use policies to grant access to your general purpose bucket and the objects in it. With the Bucket owner enforced setting enabled, requests to set access control lists (ACLs) or update ACLs fail and return the `AccessControlListNotSupported` error code. Requests to read ACLs are still supported.

**To set ACL permissions for an object**

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the **Buckets** list, choose the name of the bucket that contains the object.

1. In the **objects** list, choose the name of the object for which you want to set permissions.

1. Choose **Permissions**.

1. Under Access control list (ACL), choose **Edit**.

   You can edit the following ACL permissions for the object:

   **Object**
   - **Read** – Allows grantee to read the object data and its metadata.

   **Object ACL**
   - **Read** – Allows grantee to read the object ACL.
   - **Write** – Allows grantee to write the ACL for the applicable object. In the S3 console, you can only grant write access to the bucket owner (your AWS account). Do not grant write access for other grantees. However, if you need to grant write access, you can use the AWS CLI, AWS SDKs, or the REST API. 

1. You can manage object access permissions for the following: 

   1. **Access for object owner**

      The *owner* refers to the AWS account root user, and not an AWS Identity and Access Management IAM user. For more information about the root user, see [The AWS account root user](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_root-user.html) in the *IAM User Guide*.

      To change the owner's object access permissions, under **Access for object owner**, choose **Your AWS Account (owner)**.

      Select the check boxes for the permissions that you want to change, and then choose **Save**.

   1. **Access for other AWS accounts**

      To grant permissions to a different AWS account, under **Access for other AWS accounts**, choose **Add account**. In the **Enter an ID** field, enter the canonical ID of the AWS account that you want to grant object permissions to. For information about finding a canonical ID, see [Your AWS account identifiers](https://docs.aws.amazon.com/general/latest/gr/acct-identifiers.html) in the *Amazon Web Services General Reference*. You can add as many as 99 accounts.

      Select the check boxes for the permissions that you want to grant to the account, and then choose **Save**. To display information about the permissions, choose the Help icons. 

   1. **Public access**

      To grant access to your object to the general public (everyone in the world), under **Public access**, choose **Everyone**. Granting public access permissions means that anyone in the world can access the object.

      Select the check boxes for the permissions that you want to grant, and then choose **Save**. 

      > [!WARNING]
      > Use caution when granting the **Everyone** group anonymous access to your Amazon S3 objects. When you grant access to this group, anyone in the world can access your object. If you need to grant access to everyone, we highly recommend that you only grant permissions to **Read objects**.
      > *Do not* grant the **Everyone** group write object permissions. Doing so allows anyone to overwrite the ACL permissions for the object.

### Using the REST API

Amazon S3 APIs enable you to set an ACL when you create a bucket or an object. Amazon S3 also provides API to set an ACL on an existing bucket or an object. These APIs provide the following methods to set an ACL:
- **Set ACL using request headers—** When you send a request to create a resource (bucket or object), you set an ACL using the request headers. Using these headers, you can either specify a canned ACL or specify grants explicitly (identifying grantee and permissions explicitly). 
- **Set ACL using request body—** When you send a request to set an ACL on an existing resource, you can set the ACL either in the request header or in the body. 

For information on the REST API support for managing ACLs, see the following sections in the *Amazon Simple Storage Service API Reference*:
- [GetBucketAcl](https://docs.aws.amazon.com/AmazonS3/latest/API/RESTBucketGETacl.html) 
- [PutBucketAcl](https://docs.aws.amazon.com/AmazonS3/latest/API/RESTBucketPUTacl.html) 
- [GetObjectAcl](https://docs.aws.amazon.com/AmazonS3/latest/API/RESTObjectGETacl.html) 
- [PutObjectAcl](https://docs.aws.amazon.com/AmazonS3/latest/API/RESTObjectPUTacl.html) 
- [PutObject](https://docs.aws.amazon.com/AmazonS3/latest/API/RESTObjectPUT.html) 
- [CreateBucket](https://docs.aws.amazon.com/AmazonS3/latest/API/RESTBucketPUT.html) 
- [CopyObject](https://docs.aws.amazon.com/AmazonS3/latest/API/RESTObjectCOPY.html) 
- [CreateMultipartUpload](https://docs.aws.amazon.com/AmazonS3/latest/API/mpUploadInitiate.html) 

  > [!IMPORTANT]
  > If your general purpose bucket uses the Bucket owner enforced setting for S3 Object Ownership, you must use policies to grant access to your general purpose bucket and the objects in it. With the Bucket owner enforced setting enabled, requests to set access control lists (ACLs) or update ACLs fail and return the `AccessControlListNotSupported` error code. Requests to read ACLs are still supported.

#### Access Control List (ACL)-Specific Request Headers

You can use headers to grant access control list (ACL)-based permissions. By default, all objects are private. Only the owner has full access control. When you add a new object, you can grant permissions to individual AWS accounts or to predefined groups that Amazon S3 defines. These permissions are then added to the ACL on the object. For more information, see [Access control list (ACL) overview](https://docs.aws.amazon.com/AmazonS3/latest/userguide/acl-overview.html).

With this operation, you can grant access permissions using one these two methods:
- **Canned ACL (`x-amz-acl`)** — Amazon S3 supports a set of predefined ACLs, known as canned ACLs. Each canned ACL has a predefined set of grantees and permissions. For more information, see [Canned ACL](https://docs.aws.amazon.com/AmazonS3/latest/userguide/acl-overview.html#canned-acl).
- **Access Permissions** — To explicitly grant access permissions to specific AWS accounts or groups, use the following headers. Each header maps to specific permissions that Amazon S3 supports in an ACL. For more information, see [Access control list (ACL) overview](https://docs.aws.amazon.com/AmazonS3/latest/userguide/acl-overview.html). In the header, you specify a list of grantees who get the specific permission. 
  - x-amz-grant-read
  - x-amz-grant-write
  - x-amz-grant-read-acp
  - x-amz-grant-write-acp
  - x-amz-grant-full-control

### Using the AWS CLI

For more information about managing ACLs using the AWS CLI, see [put-bucket-acl](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/put-bucket-acl.html) in the *AWS CLI Command Reference*.

> [!IMPORTANT]
> If your general purpose bucket uses the Bucket owner enforced setting for S3 Object Ownership, you must use policies to grant access to your general purpose bucket and the objects in it. With the Bucket owner enforced setting enabled, requests to set access control lists (ACLs) or update ACLs fail and return the `AccessControlListNotSupported` error code. Requests to read ACLs are still supported.

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-ownership-migrating-acls-prerequisites.html.

```bash
aws s3api get-bucket-acl --bucket {{amzn-s3-demo-bucket}}
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/managing-acls.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/managing-acls.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Corrected from the official docs: the source says "Grants public read access for the objects in the bucket. When you grant list access to Everyone (public access), anyone in the world can access the objects in the bucket."; https://docs.aws.amazon.com/AmazonS3/latest/userguide/acl-overview.html (retrieved 2026-12-02) shows that the bucket `READ` permission "Allows grantee to list the objects in the bucket", so the row now says list access.
- Dropped languages: .NET, Java (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- The source marks user input placeholders with `{{...}}` (and `{{{{...}}}}` where the value sits inside another placeholder); they are kept verbatim.
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-ownership-migrating-acls-prerequisites.html (retrieved 2026-12-02): the source page has no code block left after the Java and .NET examples were dropped; this read-only command returns the ACL of a bucket, the same S3 API operation family (`GetBucketAcl` / `PutBucketAcl`) that the "Using the AWS CLI" section above points to.
- Corrected from the official docs: the source says "To grant permissions to an AWS user from a different AWS account, under **Access for other AWS accounts**, choose **Add account**. In the **Enter an ID** field, enter the canonical ID of the AWS user that you want to grant object permissions to. For information about finding a canonical ID, see [Your AWS account identifiers](https://docs.aws.amazon.com/general/latest/gr/acct-identifiers.html) in the *Amazon Web Services General Reference*. You can add as many as 99 users."; https://docs.aws.amazon.com/AmazonS3/latest/userguide/acl-overview.html (retrieved 2026-12-02) shows that "a grantee can be an AWS account or one of the predefined Amazon S3 groups. However, the grantee cannot be an IAM user", so the grantee is an AWS account.
- Corrected from the official docs: the source says "other AWS account users or to predefined groups. The user or group"; https://docs.aws.amazon.com/AmazonS3/latest/userguide/acl-overview.html (retrieved 2026-12-02) shows that "a grantee can be an AWS account or one of the predefined Amazon S3 groups. However, the grantee cannot be an IAM user", so the grantee is an AWS account or group.
- Corrected from the official docs: the source says "for a user or group"; https://docs.aws.amazon.com/AmazonS3/latest/userguide/acl-overview.html (retrieved 2026-12-02) shows that the grantee cannot be an IAM user, so the grant is for an account or group.
- Corrected from the official docs: the source says "grant to the user"; https://docs.aws.amazon.com/AmazonS3/latest/userguide/acl-overview.html (retrieved 2026-12-02) shows that the grantee cannot be an IAM user, so the permissions are granted to the account.
- Caution: the console steps and the Warning notes in the source describe granting access to the `Everyone (public access)` and `Authenticated Users group` groups; grant these only for data that is meant to be public, and never grant write access to them.
- Corrected from the official docs: the source says "grant write access to a user, you can't access that user’s objects unless the user explicitly"; https://docs.aws.amazon.com/AmazonS3/latest/userguide/acl-overview.html (retrieved 2026-12-02) shows that "a grantee can be an AWS account or one of the predefined Amazon S3 groups. However, the grantee cannot be an IAM user", so the grantee is an account.

## Related

- [README](./README.md)
- [Access control list (ACL) overview](./acl-overview.md)
- [Policy examples for ACLs](./example-bucket-policies-condition-keys.md)
- [Controlling ownership of objects and disabling ACLs for your bucket](./about-object-ownership.md)
