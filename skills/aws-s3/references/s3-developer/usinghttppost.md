---
source: https://docs.aws.amazon.com/AmazonS3/latest/developerguide/UsingHTTPPOST.html
---

# Browser-based uploads using POST (AWS signature version 2)

## Signature / Usage

Amazon S3 supports POST, which allows your users to upload content directly to Amazon S3. POST is designed to simplify uploads, reduce upload latency, and save you money on applications where users upload data to store in Amazon S3.

> [!NOTE]
> The request authentication discussed in this section is based on AWS Signature Version 2, a protocol for authenticating inbound API requests to AWS services.
> Amazon S3 now supports Signature Version 4, a protocol for authenticating inbound API requests to AWS services, in all AWS Regions. At this time, AWS Regions created before January 30, 2014 will continue to support the previous protocol, Signature Version 2. Any new regions after January 30, 2014 will support only Signature Version 4 and therefore all requests to those regions must be made with Signature Version 4. For more information, see [Authenticating Requests in Browser-Based Uploads Using POST (AWS Signature Version 4)](https://docs.aws.amazon.com/AmazonS3/latest/API/sigv4-authentication-HTTPPOST.html) in the *Amazon Simple Storage Service API Reference*.

The following figure shows an upload using Amazon S3 POST.

**Uploading using POST**

|  |  |
| --- |--- |
| 1 | The user opens a web browser and accesses your web page. |
| 2 | Your web page contains an HTTP form that contains all the information necessary for the user to upload content to Amazon S3. |
| 3 | The user uploads content directly to Amazon S3. |

> [!NOTE]
> Query string authentication is not supported for POST.

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/developerguide/HTTPPOSTForms.html

Adapted (not in the official docs): the display line numbers at the start of each line of the source code are removed.

```xml
<html>
  <head>
    ...
    <meta http-equiv="Content-Type" content="text/html; charset=UTF-8" />
    ...
  </head>
  <body>
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/developerguide/UsingHTTPPOST.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/developerguide/UsingHTTPPOST.md; retrieved 2026-12-02; guide Document history latest entry 2026-06-15)
- Adapted (not in the official docs): the Markdown twin of the page that the snippet is taken from puts display line numbers (`1.`, `2.`, ...) at the start of every line of 1 code block; they are removed so the code can be copied as it is (the rendered page shows the same code without them). The code is otherwise unchanged unless another Adapted line says so.
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/developerguide/HTTPPOSTForms.html (retrieved 2026-12-02): the source page has no code, so a block from the related page "HTML forms (AWS signature version 2)" is borrowed.
- The image "An upload using Amazon S3 POST" of the source is not reproduced.
- Signature Version 2 is being turned off (deprecated) in Amazon S3 and new implementations should use Signature Version 4; https://docs.aws.amazon.com/AmazonS3/latest/developerguide/specify-signature-version.html (retrieved 2026-12-02) states that "Signature Version 2 is being turned off (deprecated) in Amazon S3." This page documents the Signature Version 2 protocol as the source does.
- Source inconsistency: the source says "At this time, AWS Regions created before January 30, 2014 will continue to support the previous protocol, Signature Version 2."; the "Appendix: Authenticating requests (AWS signature version 2)" section of the same guide (https://docs.aws.amazon.com/AmazonS3/latest/developerguide/Appendix-Sigv2.html, retrieved 2026-12-02) states that "Signature Version 2 is being turned off (deprecated), Amazon S3 will only accept API requests that are signed using Signature Version 4", and https://docs.aws.amazon.com/AmazonS3/latest/developerguide/specify-signature-version.html (retrieved 2026-12-02) states that "Signature Version 2 is being turned off (deprecated) in Amazon S3." The source text is kept verbatim.

## Related

- [s3-developer](./README.md)
- [HTML forms (AWS signature version 2)](./httppostforms.md)
- [Upload examples (AWS signature version 2)](./httppostexamples.md)
- [POST with adobe flash (AWS signature version 2)](./httppostflash.md)
- [Browser-Based Uploads Using POST (AWS Signature Version 4)](./sigv4-usinghttppost.md)
