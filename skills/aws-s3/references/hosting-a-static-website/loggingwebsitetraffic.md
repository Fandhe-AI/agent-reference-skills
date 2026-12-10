---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/LoggingWebsiteTraffic.html
---

# (Optional) Logging web traffic

## Signature / Usage

You can optionally enable Amazon S3 server access logging for a bucket that is configured as a static website. Server access logging provides detailed records for the requests that are made to your bucket. For more information, see [Logging requests with server access logging](https://docs.aws.amazon.com/AmazonS3/latest/userguide/ServerLogs.html). If you plan to use Amazon CloudFront to [speed up your website](https://docs.aws.amazon.com/AmazonS3/latest/userguide/website-hosting-cloudfront-walkthrough.html), you can also use CloudFront logging. For more information, see [Configuring and Using Access Logs](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/AccessLogs.html) in the *Amazon CloudFront Developer Guide*.

**To enable server access logging for your static website bucket**

1. Open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the same Region where you created the bucket that is configured as a static website, create a general purpose bucket for logging, for example `logs.example.com`.

1. Create a folder for the server access logging log files (for example, `logs`).

1. (Optional) If you want to use CloudFront to improve your website performance, create a folder for the CloudFront log files (for example, `cdn`).

   For more information, see [Speeding up your website with Amazon CloudFront](https://docs.aws.amazon.com/AmazonS3/latest/userguide/website-hosting-cloudfront-walkthrough.html).

1. In the **Buckets** list, choose your bucket.

1. Choose **Properties**.

1. Under **Server access logging**, choose **Edit**.

1. Choose **Enable**.

1. Under the **Target bucket**, choose the bucket and folder destination for the server access logs:
   - Browse to the folder and bucket location:

     1. Choose **Browse S3**.

     1. Choose the bucket name, and then choose the logs folder.

     1. Choose **Choose path**.
   - Enter the S3 bucket path, for example, **s3://logs.example.com/logs/**.

1. Choose **Save changes**.

   In your log bucket, you can now access your logs. Amazon S3 delivers website access logs to your log bucket on a best-effort basis.

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/enable-server-access-logging.html

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "S3ServerAccessLogsPolicy",
            "Effect": "Allow",
            "Principal": {
                "Service": "logging.s3.amazonaws.com"
            },
            "Action": [
                "s3:PutObject"
            ],
            "Resource": "arn:aws:s3:::amzn-s3-demo-destination-bucket/{{EXAMPLE-LOGGING-PREFIX}}*",
            "Condition": {
                "ArnLike": {
                    "aws:SourceArn": "arn:aws:s3:::amzn-s3-demo-source-bucket"
                },
                "StringEquals": {
                    "aws:SourceAccount": "{{SOURCE-ACCOUNT-ID}}"
                }
            }
        }
    ]
}
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/LoggingWebsiteTraffic.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/LoggingWebsiteTraffic.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/enable-server-access-logging.html (retrieved 2026-12-02): the source page has no code, so the destination bucket policy for server access logs is borrowed from the page "Enabling Amazon S3 server access logging" of this skill, which is the feature that the steps enable.
- Corrected from the official docs: the source says "writes website access logs to your log bucket every 2 hours"; https://docs.aws.amazon.com/AmazonS3/latest/userguide/ServerLogs.html (the page "Logging requests with server access logging" of this skill, `s3-logging-and-monitoring/serverlogs.md`, retrieved 2026-12-10) states that "Server access log records are delivered on a best-effort basis", so no 2-hour interval is guaranteed.
- Caution: the borrowed policy lets the S3 logging service principal write objects to the destination bucket and is restricted by `aws:SourceArn` and `aws:SourceAccount`; replace the placeholders with your own source bucket and account before use.

## Related

- [hosting-a-static-website](./README.md)
- [Website endpoints](./websiteendpoints.md)
- [Enabling website hosting](./enablewebsitehosting.md)
- [Configuring an index document](./indexdocumentsupport.md)
- [Configuring a custom error document](./customerrordocsupport.md)
- [Setting permissions for website access](./websiteaccesspermissionsreqd.md)
- [(Optional) Configuring a webpage redirect](./how-to-page-redirect.md)
- [Using cross-origin resource sharing (CORS)](./cors.md)
- [Elements of a CORS configuration](./managecorsusing.md)
- [Configuring cross-origin resource sharing (CORS)](./enabling-cors-examples.md)
- [Testing CORS](./testing-cors.md)
- [Troubleshooting CORS](./cors-troubleshooting.md)
- [Tutorial: Configuring a static website on Amazon S3](./hostingwebsiteons3setup.md)
- [Speeding up your website with Amazon CloudFront](./website-hosting-cloudfront-walkthrough.md)
- [Cleaning up your example resources](./getting-started-cleanup.md)
- [Deploying a static website to AWS Amplify Hosting from an S3 general purpose bucket](./website-hosting-amplify.md)
