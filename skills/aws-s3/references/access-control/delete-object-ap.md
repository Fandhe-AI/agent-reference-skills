---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/delete-object-ap.html
---

# Delete an object through an access point for a general purpose bucket

## Signature / Usage

This section explains how to delete an object through an access point for a general purpose bucket using the AWS Management Console, AWS Command Line Interface, or REST API.

### Using the S3 console

**To delete an object or objects through an access point in your AWS account**

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the navigation bar on the top of the page, choose the name of the currently displayed AWS Region. Next, choose the Region that you want to list access points for. 

1. In the navigation pane on the left side of the console, choose **Access Points**.

1. (Optional) Search for access points by name. Only access points in your selected AWS Region will appear here.

1. Choose the name of the access point you want to manage or use.

1. Under the **Objects** tab, select the name of the object or objects you wish to delete.

1. Review the objects listed for deletion, and type *delete* in the confirmation box.

1. Choose **Delete objects**.

### Using the AWS CLI

The following `delete-object` example command shows how you can use the AWS CLI to delete an object through an access point.

The following command deletes the existing object `puppy.jpg` using access point {{my-access-point}}.

```bash
aws s3api delete-object --bucket arn:aws:s3:{{AWS Region}}:111122223333:accesspoint/{{my-access-point}} --key {{puppy.jpg}}      
```

> [!NOTE]
> S3 automatically generate access point aliases for all access points and access point aliases can be used anywhere a bucket name is used to perform object-level operations. For more information, see [Access point aliases](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-naming.html#access-points-alias).

For more information and examples, see [delete-object](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/delete-object.html) in the *AWS CLI Command Reference*.

### Using the REST API

You can use the REST API to delete an object through an access point. For more information, see [DeleteObject](https://docs.aws.amazon.com/AmazonS3/latest/API/API_DeleteObject.html) in the *Amazon Simple Storage Service API Reference*.

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/delete-object-ap.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/delete-object-ap.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- The `delete-object` command deletes the object; when adapting the example, keep the `--bucket` (access point ARN) and `--key` targets.

## Related

- [README](./README.md)
- [Managing access to shared datasets with access points](./access-points.md)
- [Add a tag-set through an access point for a general purpose bucket](./add-tag-set-ap.md)
