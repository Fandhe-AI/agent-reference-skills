---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-list.html
---

# List your access points for general purpose buckets

## Signature / Usage

This section explains how to list your access points for general purpose buckets using the AWS Management Console, AWS Command Line Interface, or REST API.

### Using the S3 console

**To list access points in your AWS account**

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the navigation bar on the top of the page, choose the name of the currently displayed AWS Region. Next, choose the Region that you want to list access points for. 

1. In the navigation pane on the left side of the console, choose **Access Points**.

1. (Optional) Search for access points by name. Only access points in your selected AWS Region will appear here.

1. Choose the name of the access point you want to manage or use.

### Using the AWS CLI

The following `list-access-points` example command shows how you can use the AWS CLI to list your access points.

The following command lists access points for AWS account {{111122223333}}.

```bash
aws s3control list-access-points --account-id {{111122223333}}      
```

The following command lists access points for AWS account {{111122223333}} that are attached to bucket {{amzn-s3-demo-bucket}}.

```bash
aws s3control list-access-points --account-id {{111122223333}} --bucket {{amzn-s3-demo-bucket}}     
```

For more information and examples, see [list-access-points](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3control/list-access-points.html) in the *AWS CLI Command Reference*.

### Using the REST API

You can use the REST API to list your access points. For more information, see [ListAccessPoints](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_ListAccessPoints.html) in the *Amazon Simple Storage Service API Reference*.

### Managing your Amazon S3 access points for general purpose buckets

This section explains how to manage your Amazon S3 access points for general purpose buckets using the AWS Management Console, AWS Command Line Interface, or REST API. For information on managing access points attached to an FSx for OpenZFS volume, see [Managing your Amazon S3 access points](https://docs.aws.amazon.com/fsx/latest/OpenZFSGuide/access-points-manage.html) in the *FSx for OpenZFS User Guide*.

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-list.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-list.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Omitted: the note that begins "You can only use access points to perform operations on objects." https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-service-api-support.html (this skill's page "Access point compatibility", retrieved 2026-12-02) lists bucket operations such as `GetBucketLocation` and `GetBucketAcl` as supported for an access point attached to an S3 bucket, and the `GetBucketLocation` definition in this skill's `references/api/s3/` pages states "When you use this API operation with an access point, provide the alias of the access point in place of the bucket name."
- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-manage.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-manage.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29): merged as "Managing your Amazon S3 access points for general purpose buckets" (decision 2026-12-02).

## Related

- [README](./README.md)
- [Managing access to shared datasets with access points](./access-points.md)
- [Managing public access to access points for general purpose buckets](./access-points-bpa-settings.md)
- [View details for your access point for general purpose buckets](./access-points-details.md)
