---
source: https://docs.aws.amazon.com/AmazonS3/latest/developerguide/ErrorBestPractices.html
---

# Amazon S3 error best practices

## Signature / Usage

Many error responses contain additional structured data meant to be read and understood by a developer diagnosing programming errors. For example, if you send a Content-MD5 header with a REST PUT request that doesn't match the digest calculated on the server, you receive a BadDigest error. The error response also includes as detail elements the digest that was calculated, and the digest that you provided to expect. During development, you can use this information to diagnose the error. In production, a well-behaved program might include this information in its error log.

When designing an application for use with Amazon S3, it is important to handle Amazon S3 errors appropriately. This section describes issues to consider when designing your application.

### Retry InternalErrors

Internal errors are errors that occur within the Amazon S3 environment.

Requests that receive an InternalError response might not have processed. For example, if a PUT request returns InternalError, a subsequent GET might retrieve the old value or the updated value.

If Amazon S3 returns an InternalError response, retry the request.

### Tune application for repeated SlowDown errors

As with any distributed system, S3 has protection mechanisms which detect intentional or unintentional resource over-consumption and react accordingly. SlowDown errors can occur when a high request rate triggers one of these mechanisms. Reducing your request rate will decrease or eliminate errors of this type. Generally speaking, most users will not experience these errors regularly; however, if you would like more information or are experiencing high or unexpected SlowDown errors, please post to our [Amazon S3 developer forum](https://forums.aws.amazon.com/) or sign up for Support [https://aws.amazon.com/premiumsupport/](https://aws.amazon.com/premiumsupport/).

### Isolate errors

 Amazon S3 provides a set of error codes. The REST API is designed to look like a standard HTTP server and interact with existing HTTP clients (e.g., browsers, HTTP client libraries, proxies, caches, and so on). To ensure the HTTP clients handle errors properly, Amazon S3 maps each Amazon S3 error to an HTTP status code.

 HTTP status codes are less expressive than Amazon S3 error codes and contain less information about the error. For example, the `NoSuchKey` and `NoSuchBucket` Amazon S3 errors both map to the `HTTP 404 Not Found` status code.

 Although the HTTP status codes contain less information about the error, clients that understand HTTP, but not the Amazon S3 API, will usually handle the error correctly.

 Therefore, when handling errors or reporting Amazon S3 errors to end users, use the Amazon S3 error code instead of the HTTP status code as it contains the most information about the error. Additionally, when debugging your application, you should also consult the human readable <Details> element of the XML error response.

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/developerguide/ErrorResponses.html

Adapted (not in the official docs): the display line numbers at the start of each line of the source code are removed.

```xml
<?xml version="1.0" encoding="UTF-8"?>
<Error>
  <Code>NoSuchKey</Code>
  <Message>The resource you requested does not exist</Message>
  <Resource>/mybucket/myfoto.jpg</Resource> 
  <RequestId>4442587FB7D0A2F9</RequestId>
</Error>
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/developerguide/ErrorBestPractices.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/developerguide/ErrorBestPractices.md; retrieved 2026-12-02; guide Document history latest entry 2026-06-15)
- Adapted (not in the official docs): the Markdown twin of the page that the snippet is taken from puts display line numbers (`1.`, `2.`, ...) at the start of every line of 1 code block; they are removed so the code can be copied as it is (the rendered page shows the same code without them). The code is otherwise unchanged unless another Adapted line says so.
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/developerguide/ErrorResponses.html (retrieved 2026-12-02): the source page has no code, so a block from the related page "Error responses" is borrowed.

## Related

- [s3-developer](./README.md)
- [Error responses](./errorresponses.md)
