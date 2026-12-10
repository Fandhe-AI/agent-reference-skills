---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/EnableWebsiteHosting.html
---

# Enabling website hosting

## Signature / Usage

When you configure a bucket as a static website, you must enable static website hosting, configure an index document, and set permissions.

You can enable static website hosting using the Amazon S3 console, REST API, the AWS SDKs, the AWS CLI, or CloudFormation.

To configure your website with a custom domain, see [Tutorial: Configuring a static website using a custom domain registered with Route 53](https://docs.aws.amazon.com/AmazonS3/latest/userguide/website-hosting-custom-domain-walkthrough.html).

### Using the S3 console

**To enable static website hosting**

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the left navigation pane, choose **General purpose buckets**.

1. In the buckets list, choose the name of the bucket that you want to enable static website hosting for.

1. Choose **Properties**.

1. Under **Static website hosting**, choose **Edit**.

1. Choose **Use this bucket to host a website**.

1. Under **Static website hosting**, choose **Enable**.

1. In **Index document**, enter the file name of the index document, typically `index.html`.

   The index document name is case sensitive and must exactly match the file name of the HTML index document that you plan to upload to your S3 bucket. When you configure a bucket for website hosting, you must specify an index document. Amazon S3 returns this index document when requests are made to the root domain or any of the subfolders. For more information, see [Configuring an index document](https://docs.aws.amazon.com/AmazonS3/latest/userguide/IndexDocumentSupport.html).

1. To provide your own custom error document for 4XX class errors, in **Error document**, enter the custom error document file name.

   The error document name is case sensitive and must exactly match the file name of the HTML error document that you plan to upload to your S3 bucket. If you don't specify a custom error document and an error occurs, Amazon S3 returns a default HTML error document. For more information, see [Configuring a custom error document](https://docs.aws.amazon.com/AmazonS3/latest/userguide/CustomErrorDocSupport.html).

1. (Optional) If you want to specify advanced redirection rules, in **Redirection rules**, enter JSON to describe the rules.

   For example, you can conditionally route requests according to specific object key names or prefixes in the request. For more information, see [Configure redirection rules to use advanced conditional redirects](https://docs.aws.amazon.com/AmazonS3/latest/userguide/how-to-page-redirect.html#advanced-conditional-redirects).

1. Choose **Save changes**.

   Amazon S3 enables static website hosting for your bucket. At the bottom of the page, under **Static website hosting**, you see the website endpoint for your bucket.

1. Under **Static website hosting**, note the **Endpoint**.

   The **Endpoint** is the Amazon S3 website endpoint for your bucket. After you finish configuring your bucket as a static website, you can use this endpoint to test your website.

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/WebsiteEndpoints.html

```
http://{{bucket-name}}.s3-website.{{Region}}.amazonaws.com/{{object-name}}
```

### Using the REST API

For more information about sending REST requests directly to enable static website hosting, see the following sections in the Amazon Simple Storage Service API Reference:
- [PUT Bucket website](https://docs.aws.amazon.com/AmazonS3/latest/API/RESTBucketPUTwebsite.html)
- [GET Bucket website](https://docs.aws.amazon.com/AmazonS3/latest/API/RESTBucketGETwebsite.html)
- [DELETE Bucket website](https://docs.aws.amazon.com/AmazonS3/latest/API/RESTBucketDELETEwebsite.html)

### Using the AWS SDKs

To host a static website on Amazon S3, you configure an Amazon S3 bucket for website hosting and then upload your website content to the bucket. You can also use the AWS SDKs to create, update, and delete the website configuration programmatically. The SDKs provide wrapper classes around the Amazon S3 REST API. If your application requires it, you can send REST API requests directly from your application.

### Using the AWS CLI

For more information about using the AWS CLI to configure an S3 bucket as a static website, see [website](https://docs.aws.amazon.com/cli/latest/reference/s3/website.html) in the *AWS CLI Command Reference*.

Next, you must configure your index document and set permissions. For information, see [Configuring an index document](https://docs.aws.amazon.com/AmazonS3/latest/userguide/IndexDocumentSupport.html) and [Setting permissions for website access](https://docs.aws.amazon.com/AmazonS3/latest/userguide/WebsiteAccessPermissionsReqd.html).

You can also optionally configure an [error document](https://docs.aws.amazon.com/AmazonS3/latest/userguide/CustomErrorDocSupport.html), [web traffic logging](https://docs.aws.amazon.com/AmazonS3/latest/userguide/LoggingWebsiteTraffic.html), or a [redirect](https://docs.aws.amazon.com/AmazonS3/latest/userguide/how-to-page-redirect.html).

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/EnableWebsiteHosting.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/EnableWebsiteHosting.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Dropped languages: .NET, PHP (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- Omitted: the AWS SDK for .NET and PHP examples under "Using the AWS SDKs"; the general paragraph that introduces them is kept.
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/WebsiteEndpoints.html (retrieved 2026-12-02): the only code on the source page is in the dropped languages, so the website endpoint URL format that the enabled bucket serves is borrowed from the page "Website endpoints" of this skill.
- Caution: enabling static website hosting exposes the bucket at its website endpoint, which supports HTTP only; the source says to set permissions next, and granting public read access is covered in `websiteaccesspermissionsreqd.md`.

## Related

- [hosting-a-static-website](./README.md)
- [Website endpoints](./websiteendpoints.md)
- [Configuring an index document](./indexdocumentsupport.md)
- [Configuring a custom error document](./customerrordocsupport.md)
- [Setting permissions for website access](./websiteaccesspermissionsreqd.md)
- [(Optional) Logging web traffic](./loggingwebsitetraffic.md)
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
