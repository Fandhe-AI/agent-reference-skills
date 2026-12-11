---
source: https://docs.aws.amazon.com/AmazonS3/latest/developerguide/sigv4-UsingHTTPPOST.html
---

# Browser-Based Uploads Using POST (AWS Signature Version 4)

## Signature / Usage

This section discusses how to upload files directly to Amazon S3 through a browser using HTTP POST requests. It also contains information about how to use the AWS Amplify JavaScript library for browser-based file uploads to Amazon S3.

### Browser-Based Uploads Using HTTP POST

Amazon S3 supports HTTP POST requests so that users can upload content directly to Amazon S3. By using POST, end users can authenticate requests without having to pass data through a secure intermediary node that protects your credentials. Thus, HTTP POST has the potential to reduce latency.

The following figure shows an Amazon S3 upload using a POST request.

1. The user accesses your page from a web browser. 

1. Your webpage contains an HTML form that contains all the information necessary for the user to upload content to Amazon S3. 

1. The user uploads content to Amazon S3 through the web browser. 

The process for sending browser-based POST requests is as follows:

1. Create a security policy specifying conditions that restrict what you want to allow in the request, such as the bucket name where objects can be uploaded, and key name prefixes that you want to allow for the object that is being created.

1. Create a signature that is based on the policy. For authenticated requests, the form must include a valid signature and the policy.

1. Create an HTML form that your users can access in order to upload objects to your Amazon S3 bucket.

The following section describes how to create a signature to authenticate a request. For information about creating forms and security policies, see [Creating an HTML Form (Using AWS Signature Version 4)](https://docs.aws.amazon.com/AmazonS3/latest/developerguide/sigv4-HTTPPOSTForms.html).

### Calculating a Signature

For authenticated requests, the HTML form must include fields for a security policy and a signature. 

- A security policy (see [POST Policy](https://docs.aws.amazon.com/AmazonS3/latest/developerguide/sigv4-HTTPPOSTConstructPolicy.html)) controls what is allowed in the request.
- The security policy is the `StringToSign` (see [Introduction to Signing Requests](https://docs.aws.amazon.com/AmazonS3/latest/developerguide/sig-v4-authenticating-requests.html#signing-request-intro)) in your signature calculation.

**To Calculate a signature**

1. Create a policy using UTF-8 encoding.

1. Convert the UTF-8-encoded policy bytes to base64. The result is the `StringToSign`.

1. Create a signing key.

1. Use the signing key to sign the `StringToSign` using HMAC-SHA256 signing algorithm.

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/developerguide/RESTObjectPOST.html

Adapted (not in the official docs): the display line numbers at the start of each line of the source code are removed; `x-amz-version-id: default` was changed to `x-amz-version-id: null` (the sample response is for a bucket with versioning suspended, where the version ID is `null`).

```http
HTTP/1.1 100 Continue
HTTP/1.1 200 OK
x-amz-id-2: LriYPLdmOdAiIfgSm/F1YsViT1LW94/xUQxMsF7xiEb1a0wiIOIxl+zbwZ163pt7
x-amz-request-id: 0A49CE4060975EAC
x-amz-version-id: null
Date: Wed, 12 Oct 2009 17:50:00 GMT
ETag: "1b2cf535f27731c974343645a3985328"
Content-Length: 0
Connection: close
Server: AmazonS3
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/developerguide/sigv4-UsingHTTPPOST.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/developerguide/sigv4-UsingHTTPPOST.md; retrieved 2026-12-02; guide Document history latest entry 2026-06-15)
- Adapted (not in the official docs): the Markdown twin of the page that the snippet is taken from puts display line numbers (`1.`, `2.`, ...) at the start of every line of 1 code block; they are removed so the code can be copied as it is (the rendered page shows the same code without them). The code is otherwise unchanged unless another Adapted line says so.
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/developerguide/RESTObjectPOST.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this guide is borrowed because the page introduces browser-based uploads with `POST`, and the borrowed block is a sample response to a `POST` request.
- Adapted (not in the official docs): in the borrowed sample response, `x-amz-version-id: default` was changed to `null`, matching `restobjectpost.md`.
- The figure referenced by "The following figure shows an Amazon S3 upload using a POST request." and the signature diagram are not reproduced.

## Related

- [s3-developer](./README.md)
- [Authenticating Requests: Browser-Based Uploads Using POST (AWS Signature Version 4)](./sigv4-authentication-httppost.md)
- [POST Object](./restobjectpost.md)
- [Authenticating Requests (AWS Signature Version 4)](./sig-v4-authenticating-requests.md)
