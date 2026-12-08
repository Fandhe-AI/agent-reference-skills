---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/list-object-ap.html
---

# List objects through an access point for a general purpose bucket

## Signature / Usage

This section explains how to list your objects through an access point for a general purpose bucket using the AWS Management Console, AWS Command Line Interface, or REST API.

### Using the S3 console

**To list your objects through an access point in your AWS account**

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the navigation bar on the top of the page, choose the name of the currently displayed AWS Region. Next, choose the Region that you want to list access points for. 

1. In the navigation pane on the left side of the console, choose **Access Points**.

1. (Optional) Search for access points by name. Only access points in your selected AWS Region will appear here.

1. Choose the name of the access point you want to manage or use.

1. Under the **Objects** tab, you can view the name of objects that you want to access through the access point. While you're using the access point, you can only perform the object operations that are allowed by the access point permissions.

   > [!NOTE]
   > The console view always shows all objects in the bucket. Using an access point as described in this procedure restricts the operations you can perform on those objects, but not whether you can see that they exist in the bucket.
   > The AWS Management Console doesn't support using virtual private cloud (VPC) access points to access bucket resources. To access bucket resources from a VPC access point, use the AWS CLI, AWS SDKs, or Amazon S3 REST APIs.

### Using the AWS CLI

The following `list-objects-v2` example command shows how you can use the AWS CLI to list your object through an access point.

The following command lists objects for AWS account {{111122223333}} using access point {{my-access-point}}.

```bash
aws s3api list-objects-v2 --bucket arn:aws:s3:{{AWS Region}}:111122223333:accesspoint/{{my-access-point}}      
```

> [!NOTE]
> S3 automatically generate access point aliases for all access points and these aliases can be used anywhere a bucket name is used to perform object-level operations. For more information, see [Access point aliases](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-naming.html#access-points-alias).

For more information and examples, see [list-objects-v2](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/list-objects-v2.html) in the *AWS CLI Command Reference*.

### Using the REST API

You can use the REST API to list the objects in a bucket. For more information, see [ListObjectsV2](https://docs.aws.amazon.com/AmazonS3/latest/API/API_ListObjectsV2.html) in the *Amazon Simple Storage Service API Reference*.

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/list-object-ap.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/list-object-ap.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Corrected from the official docs: the source says "[list-access-points]"; the linked https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/list-objects-v2.html (retrieved 2026-12-08) is the `list-objects-v2` command reference, so the link text is `list-objects-v2`.
- Corrected from the official docs: the source says "list your access points"; the linked https://docs.aws.amazon.com/AmazonS3/latest/API/API_ListObjectsV2.html (retrieved 2026-12-08) "Returns some or all (up to 1,000) of the objects in a bucket with each request", so the sentence says "list the objects in a bucket".

## Related

- [README](./README.md)
- [Managing access to shared datasets with access points](./access-points.md)
- [Delete your access point for a general purpose bucket](./access-points-delete.md)
- [Download an object through an access point for a general purpose bucket](./get-object-ap.md)
