---
source: https://docs.aws.amazon.com/AmazonS3/latest/developerguide/Welcome.html
---

# What is Amazon S3?

## Signature / Usage

Amazon Simple Storage Service (Amazon S3) is an object storage service that offers industry-leading scalability, data availability, security, and performance. Customers of all sizes and industries can use Amazon S3 to store and protect any amount of data for a range of use cases, such as data lakes, websites, mobile applications, backup and restore, archive, enterprise applications, IoT devices, and big data analytics. Amazon S3 provides management features so that you can optimize, organize, and configure access to your data to meet your specific business, organizational, and compliance requirements.

This guide provides developer-focused information about using the Amazon S3 REST API to build applications that store and retrieve data in the cloud.

You can use any toolkit that supports HTTP to use the REST API. You can even use a browser to fetch objects, as long as they are anonymously readable.

The REST API uses the standard HTTP headers and status codes, so that standard browsers and toolkits work as expected. In some areas, we added functionality to HTTP (for example, we added headers to support access control). In these cases, we added the new functionality in a way that matches the style of standard HTTP usage.

> [!NOTE]
> As announced on May 5, 2025, SOAP API support is discontinued. Requests that use the SOAP API return an HTTP `400 Bad Request` error. Use this REST API or the AWS SDKs instead. For more information about the AWS SDKs, see the following link:
> [https://aws.amazon.com/developer/tools/](https://aws.amazon.com/developer/tools/?nc1=f_dr)

This developer guide includes:
- [Common request headers](https://docs.aws.amazon.com/AmazonS3/latest/developerguide/RESTCommonRequestHeaders.html) and [Common response headers](https://docs.aws.amazon.com/AmazonS3/latest/developerguide/RESTCommonResponseHeaders.html)
- [Error responses](https://docs.aws.amazon.com/AmazonS3/latest/developerguide/ErrorResponses.html) 
- [Browser-Based Uploads Using POST (AWS Signature Version 4)](https://docs.aws.amazon.com/AmazonS3/latest/developerguide/sigv4-UsingHTTPPOST.html) 

> [!IMPORTANT]
> Read the following about authentication and access control before going to specific API topics.

Requests to Amazon S3 can be authenticated or anonymous. Authenticated access requires credentials that AWS can use to authenticate your requests.

### API call recommendations

Making REST API calls directly from your code can be cumbersome. It requires you to write the necessary code to calculate a valid signature to authenticate your requests. We recommend the following alternatives instead:
- Use the [AWS SDKs](https://aws.amazon.com/developer/tools/?nc1=f_dr) to send your requests.

  Also, see the [Sample Code and Libraries](https://aws.amazon.com/code).

  If you use the SDKs, you don't need to write code to calculate a signature for request authentication because the SDK clients authenticate your requests by using access keys that you provide. Unless you have a good reason not to, you should always use the AWS SDKs.
- Use the AWS CLI to make Amazon S3 API calls. For information about setting up the AWS CLI and example Amazon S3 commands see the following topics:

   [Set Up the AWS CLI](https://docs.aws.amazon.com/AmazonS3/latest/userguide/setup-aws-cli.html) in the *Amazon Simple Storage Service User Guide*.

   [Using Amazon S3 with the AWS Command Line Interface](https://docs.aws.amazon.com/cli/latest/userguide/cli-s3.html) in the *AWS Command Line Interface User Guide*.

### Making direct REST API calls

> [!NOTE]
> The `PUT` request header is limited to 8 KB in size. Within the PUT request header, the system-defined metadata is limited to 2 KB in size. The size of system-defined metadata is measured by taking the sum of the number of bytes in the US-ASCII encoding of each key and value.

If you'd like to make your own REST API calls instead of using one of the above alternatives, there are some things to keep in mind.
- To make direct REST API calls from your code, create a signature using valid credentials and include the signature in your request. For information about various authentication methods and signature calculations, see [Authenticating Requests (AWS Signature Version 4)](https://docs.aws.amazon.com/AmazonS3/latest/developerguide/sig-v4-authenticating-requests.html).
- The REST API uses standard HTTP headers and status codes, so standard browsers and toolkits work as expected. In some areas, we added functionality to HTTP (for example, we added headers to support access control). In these cases, we added the new functionality in a way that matches the style of standard HTTP usage. For more information about making requests, see [Making requests](https://docs.aws.amazon.com/AmazonS3/latest/developerguide/MakingRequests.html).

### Permissions

You can have valid credentials to authenticate your requests, but unless you have S3 permissions from the account owner or bucket owner you cannot create or access Amazon S3 resources. These permissions are typically granted through an AWS Identity and Access Management (IAM) [policy](https://docs.aws.amazon.com/AmazonS3/latest/userguide/security-iam.html#security_iam_access-manage), such as a bucket policy. For example, you must have permissions to create an S3 bucket or get an object in a bucket. For a complete list of S3 permissions, see [Actions, resources, and condition keys for Amazon S3](https://docs.aws.amazon.com/service-authorization/latest/reference/list_amazons3.html).

For more information about the permissions to S3 API operations by S3 resource types, see [Required permissions for Amazon S3 API operations](https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-with-s3-policy-actions.html) in the *Amazon Simple Storage Service User Guide*.

If you use the root user credentials of your AWS account, you have all the permissions. However, using root user credentials is not recommended. Instead, we recommend that you create AWS Identity and Access Management (IAM) roles in your account and manage user permissions. For more information, see [Access Management](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-management.html) in the *Amazon Simple Storage Service User Guide*.

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/developerguide/RESTAPI.html

Adapted (not in the official docs): the display line numbers at the start of each line of the source code are removed; `x-amz-date` was changed from an HTTP-date to ISO 8601 basic format (`20160411T120000Z`), as `x-amz-date` requires; the block is otherwise unchanged.

```http
DELETE /puppy.jpg HTTP/1.1
Host: examplebucket.s3.us-west-2.amazonaws.com
Date: Mon, 11 Apr 2016 12:00:00 GMT
x-amz-date: 20160411T120000Z
Authorization: {{authorization string}}
```

## Options / Props

### Amazon S3 Resources

Following is a table that lists related resources that you'll find useful as you work with this service.

|  Resource  |  Description  | 
| --- | --- | 
| [Amazon Simple Storage Service User Guide](https://docs.aws.amazon.com/AmazonS3/latest/userguide/) | The getting started guide provides a quick tutorial of the service based on a simple use case. | 
| [Amazon Simple Storage Service User Guide](https://docs.aws.amazon.com/AmazonS3/latest/userguide/) | The developer guide describes how to accomplish tasks using Amazon S3 operations. | 
| [Amazon S3 Technical FAQ](https://aws.amazon.com/s3/faqs/) | The FAQ covers the top 20 questions developers have asked about this product.  | 
|  [Amazon S3 Release Notes](https://aws.amazon.com/releasenotes/Amazon-S3?browse=1)  | The Release Notes give a high-level overview of the current release. They specifically note any new features, corrections, and known issues.  | 
|  [Tools for Amazon Web Services](https://aws.amazon.com/tools/)  | A central starting point to find documentation, code samples, release notes, and other information to help you build innovative applications with AWS SDKs and tools.  | 
| [AWS Management Console](https://console.aws.amazon.com/console/) | The console allows you to perform most of the functions of Amazon S3 without programming. | 
| [Discussion Forums](https://forums.aws.amazon.com/forum.jspa?forumID=24) | A community-based forum for developers to discuss technical questions related to Amazon Web Services.  | 
| [Support Center](https://console.aws.amazon.com/support/home) | The home page for AWS Technical Support, including access to our Developer Forums, Technical FAQs, Service Status page, and Premium Support.  | 
| [Support](https://aws.amazon.com/premiumsupport) | The primary web page for information about Support, a one-on-one, fast-response support channel to help you build and run applications on AWS Infrastructure Services. | 
| [Amazon S3 product information](https://aws.amazon.com/s3/) | The primary web page for information about Amazon S3.  | 
| [Contact Us](https://aws.amazon.com/contact-us/) | A central contact point for inquiries concerning AWS billing, account, events, abuse, etc.  | 
| [Conditions of Use](https://aws.amazon.com/terms) | Detailed information about the copyright and trademark usage at Amazon.com and other topics.  | 

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/developerguide/Welcome.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/developerguide/Welcome.md; retrieved 2026-12-02; guide Document history latest entry 2026-06-15)
- Source: https://docs.aws.amazon.com/AmazonS3/latest/developerguide/RelatedResources.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/developerguide/RelatedResources.md; retrieved 2026-12-02; guide Document history latest entry 2026-06-15): merged as "Amazon S3 Resources" (decision 2026-12-02).
- Adapted (not in the official docs): the Markdown twin of the page that the snippet is taken from puts display line numbers (`1.`, `2.`, ...) at the start of every line of 1 code block; they are removed so the code can be copied as it is (the rendered page shows the same code without them). The code is otherwise unchanged unless another Adapted line says so.
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/developerguide/RESTAPI.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this guide is borrowed because the page recommends the SDKs and the AWS CLI over direct REST API calls, and the borrowed request shows what a direct REST API request looks like.
- Adapted (not in the official docs): the source says "/service-authorization/latest/reference/list_amazons3.html"; changed to an absolute `https://docs.aws.amazon.com` URL because a root-relative link does not resolve outside docs.aws.amazon.com.
- Distance line: Cloudflare R2 is covered by cloudflare-storage, Google Cloud Storage by gcp-storage, and Supabase Storage by supabase; this page covers the Amazon S3 REST API only.
- Adapted (not in the official docs): the `x-amz-date` header value in the examples was changed from `Mon, 11 Apr 2016 12:00:00 GMT` to `20160411T120000Z`; `x-amz-date` must be in ISO 8601 basic format (see `restcommonresponseheaders.md`).

## Related

- [s3-developer](./README.md)
- [Making requests](./makingrequests.md)
- [Making requests using the REST API](./restapi.md)
- [Authenticating Requests (AWS Signature Version 4)](./sig-v4-authenticating-requests.md)
