---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/add-tag-set-ap.html
---

# Add a tag-set through an access point for a general purpose bucket

## Signature / Usage

This section explains how to add a tag-set through an access point for a general purpose bucket using the AWS Management Console, AWS Command Line Interface, or REST API. For more information, see [Tagging your objects](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-tagging.html).

### Using the S3 console

**To add a tag-set through an access point in your AWS account**

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the navigation bar on the top of the page, choose the name of the currently displayed AWS Region. Next, choose the Region that you want to list access points for. 

1. In the navigation pane on the left side of the console, choose **Access Points**.

1. (Optional) Search for access points by name. Only access points in your selected AWS Region will appear here.

1. Choose the name of the access point you want to manage or use.

1. Under the **Objects** tab, select the name of the object you wish to add a tag-set to.

1. Under the **Properties** tab, find the **Tags** sub-header and choose **Edit**.

1. Review the objects listed, and choose **Add tag**.

1. Each object tag is a key-value pair. Enter a **Key** and a **Value**. To add another tag, choose **Add Tag**.

   You can enter up to 10 tags for an object.

1. Choose **Save changes**.

### Using the AWS CLI

The following `put-object-tagging` example command shows how you can use the AWS CLI to add a tag-set through an access point.

The following command adds a tag-set for existing object `puppy.jpg` using access point {{my-access-point}}.

Adapted (not in the official docs): the `--tagging` value is enclosed in single quotes so that the shell does not apply brace expansion to the TagSet shorthand.

```bash
aws s3api put-object-tagging --bucket arn:aws:s3:{{AWS Region}}:111122223333:accesspoint/{{my-access-point}} --key {{puppy.jpg}} --tagging 'TagSet=[{Key="{{animal}}",Value="{{true}}"}]'     
```

> [!NOTE]
> S3 automatically generate access point aliases for all access points and access point aliases can be used anywhere a bucket name is used to perform object-level operations. For more information, see [Access point aliases](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-naming.html#access-points-alias).

For more information and examples, see [put-object-tagging](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/put-object-tagging.html) in the *AWS CLI Command Reference*.

### Using the REST API

You can use the REST API to add a tag-set to an object through an access point. For more information, see [PutObjectTagging](https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutObjectTagging.html) in the *Amazon Simple Storage Service API Reference*.

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/add-tag-set-ap.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/add-tag-set-ap.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Adapted (not in the official docs): the `--tagging` shorthand value is quoted with single quotes so that Bash brace expansion does not split it into several arguments.

## Related

- [README](./README.md)
- [Managing access to shared datasets with access points](./access-points.md)
- [Upload an object through an access point for a general purpose bucket](./put-object-ap.md)
- [Delete an object through an access point for a general purpose bucket](./delete-object-ap.md)
