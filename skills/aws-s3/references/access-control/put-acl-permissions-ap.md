---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/put-acl-permissions-ap.html
---

# Configure access control lists (ACLs) through an access point for a general purpose bucket

## Signature / Usage

This section explains how to configure ACLs through an access point for a general purpose bucket using the AWS Management Console, AWS Command Line Interface, or REST API. For more information about ACLs, see [Access control list (ACL) overview](https://docs.aws.amazon.com/AmazonS3/latest/userguide/acl-overview.html). 

Text taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/about-object-ownership.html

> [!NOTE]
> By default, Object Ownership is set to the Bucket owner enforced setting and all ACLs are disabled. When ACLs are disabled, the bucket owner owns all the objects in the bucket and manages access to data exclusively using access management policies.

### Using the S3 console

**To configure ACLs through an access point in your AWS account**

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the navigation bar on the top of the page, choose the name of the currently displayed AWS Region. Next, choose the Region that you want to list access points for. 

1. In the navigation pane on the left side of the console, choose **Access Points**.

1. (Optional) Search for access points by name. Only access points in your selected AWS Region will appear here.

1. Choose the name of the access point you want to manage or use.

1. Under the **Objects** tab, select the name of the object you wish to configure an ACL for.

1. Under the **Permissions** tab, select **Edit** to configure the object ACL.

   > [!NOTE]
   > Amazon S3 currently doesn't support changing an access point's block public access settings after the access point has been created.

### Using the AWS CLI

The following `put-object-acl` example command shows how you can use the AWS CLI to configure access permissions through an access point using an ACL.

The following command applies an ACL to an existing object `puppy.jpg` through an access point owned by AWS account {{111122223333}}.

```bash
aws s3api put-object-acl --bucket arn:aws:s3:{{AWS Region}}:111122223333:accesspoint/{{my-access-point}} --key puppy.jpg --acl private      
```

> [!NOTE]
> S3 automatically generate access point aliases for all access points and these aliases can be used anywhere a bucket name is used to perform object-level operations. For more information, see [Access point aliases](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-naming.html#access-points-alias).

For more information and examples, see [put-object-acl](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/put-object-acl.html) in the *AWS CLI Command Reference*.

### Using the REST API

You can use the REST API to configure access permissions through an access point using an ACL. For more information, see [PutObjectAcl](https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutObjectAcl.html) in the *Amazon Simple Storage Service API Reference*.

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/put-acl-permissions-ap.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/put-acl-permissions-ap.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Text taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/about-object-ownership.html (retrieved 2026-12-02): the note before the procedures quotes, verbatim, the second and third sentences of that page's first paragraph, which state the default Object Ownership setting (Bucket owner enforced).

## Related

- [README](./README.md)
- [Managing access to shared datasets with access points](./access-points.md)
- [Download an object through an access point for a general purpose bucket](./get-object-ap.md)
- [Upload an object through an access point for a general purpose bucket](./put-object-ap.md)
