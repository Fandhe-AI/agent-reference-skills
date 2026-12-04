---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_sigv-examples.html
---

# Request signature examples

## Signature / Usage

Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_sigv-authentication-methods.html

```
Authorization: AWS4-HMAC-SHA256
Credential=AKIAIOSFODNN7EXAMPLE/20130524/us-east-1/s3/aws4_request, 
SignedHeaders=host;range;x-amz-date, 
Signature=fe5f80f77d5fa3beca038a248ff027d0445342fe2855ddc963176630326f1024
```

The following examples of AWS signing requests show you how you can use SigV4 to sign requests sent without the AWS SDK or AWS command line tool.

### Browser based Amazon S3 upload using HTTP POST

 [Authenticating Requests: Browser-Based Uploads](https://docs.aws.amazon.com/AmazonS3/latest/API/sigv4-authentication-HTTPPOST.html) describes the signature and relevant information that Amazon S3 uses to calculate the signature upon receiving the request.

[Example: Browser-Based Upload using HTTP POST (Using AWS Signature Version 4)](https://docs.aws.amazon.com/AmazonS3/latest/API/sigv4-post-example.html) provides more information with a sample POST policy and a form that you can use to upload a file. The example policy and fictitious credentials show you the workflow and resulting signature and policy hash.

### VPC Lattice authenticated requests

 [Examples for Signature Version 4 (SigV4) authenticated requests](https://docs.aws.amazon.com/vpc-lattice/latest/ug/sigv4-authenticated-requests.html) provides Python and Java examples showing how you can perform request signing with and without custom interceptors.

### Using Signature Version 4 with Amazon Translate

 [Live Translations in the Metaverse](https://aws.amazon.com/blogs/spatial/live-translations-in-the-metaverse/) shows how to build an application that produces a near real-time translation solution. This speech-to-speech translator solution uses AWS SigV4 in event stream encoding to produce real-time transcriptions.

### Using Signature Version 4 with Neptune

[Example: Connecting to Neptune Using Python with Signature Version 4 Signing](https://docs.aws.amazon.com/neptune/latest/userguide/iam-auth-connecting-python.html) shows how to make signed requests to Neptune using Python. This example includes variations for using an access key or temporary credentials.

### Signing HTTP requests to Amazon Glacier

[Example Signature Calculation for Streaming API](https://docs.aws.amazon.com/amazonglacier/latest/dev/amazon-glacier-signing-requests.html) walks you through the details of creating a signature for Upload Archive (POST archive), one of the two streaming APIs in Amazon Glacier.

### Making HTTP Requests to Amazon SWF

[Making HTTP Requests to Amazon SWF](https://docs.aws.amazon.com/amazonswf/latest/developerguide/UsingJSON-swf.html#HTTPHeader) shows the header contents for a JSON request to Amazon SWF.

### Signature calculation for streaming APIs in Amazon OpenSearch Service

[Signing an Amazon OpenSearch Service search request with AWS SDK for PHP Version 3](https://docs.aws.amazon.com/sdk-for-php/v3/developer-guide/service_es-data-plane.html) includes an example of how to send signed HTTP requests to Amazon OpenSearch Service.

### Example projects in AWS samples repository

The following example projects show how to sign requests to make Rest API requests to AWS services with common languages such as Python, Node.js, Java, C\#, Go and Rust. 

#### Signature Version 4a projects

The [sigv4-signing-examples](https://github.com/aws-samples/sigv4-signing-examples) project provides examples of how to sign requests with SigV4 to make Rest API requests to AWS services with common languages such as Python, Node.js, Java, C\#, Go and Rust.

The [sigv4a-signing-examples](https://github.com/aws-samples/sigv4a-signing-examples) project provides examples for signing multi-Region API requests, for example [Multi-Region Access Points in Amazon S3](https://docs.aws.amazon.com/AmazonS3/latest/userguide/MultiRegionAccessPoints.html).

#### Publish to AWS IoT Core

[Python code to publish to AWS IoT Core using HTTPs protocol](https://github.com/aws-samples/aws-iot-core-python-node-sigv4-https) provides guidance on how to publish messages to AWS IoT Core using HTTPS protocol and AWS SigV4 authentication. It has two reference implementations - one in Python and other in NodeJs.

[.Net Framework application to publish to AWS IoT Core using HTTPs protocol](https://github.com/aws-samples/aws-iot-core-http-sigv4-dotnet-app) provides guidance on how to publish messages to AWS IoT Core using HTTPS protocol and AWS SigV4 authentication. This project also includes a .NET core equivalent implementation.

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_sigv-examples.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_sigv-examples.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_sigv-authentication-methods.html (retrieved 2026-12-02): the source page has no code; this is the `Authorization` header example it describes for SigV4 (placeholder access key ID `AKIAIOSFODNN7EXAMPLE`).
- The source page is a list of links to external examples; the linked content is not reproduced here.

## Related

- [reference](./README.md)
- [AWS Signature Version 4 for API requests](./reference-sigv.md)
- [Elements of an AWS API request signature](./reference-sigv-signing-elements.md)
- [Authentication methods](./reference-sigv-authentication-methods.md)
- [Create a signed AWS API request](./reference-sigv-create-signed-request.md)
- [Troubleshoot Signature Version 4 signing for AWS API requests](./reference-sigv-troubleshooting.md)
