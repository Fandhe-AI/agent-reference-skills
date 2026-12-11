---
source: https://docs.aws.amazon.com/AmazonS3/latest/developerguide/sig-v4-examples-using-sdks.html
---

# Examples: Signature Calculations in AWS Signature Version 4

## Signature / Usage

 For authenticated requests, unless you are using the AWS SDKs, you have to write code to calculate signatures that provide authentication information in your requests. Signature calculation in AWS Signature Version 4 (see [Authenticating Requests (AWS Signature Version 4)](https://docs.aws.amazon.com/AmazonS3/latest/developerguide/sig-v4-authenticating-requests.html)) can be a complex undertaking, and we recommend that you use the AWS SDKs whenever possible. 

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/developerguide/sig-v4-header-based-auth.html

```http
GET /test.txt HTTP/1.1
Host: examplebucket.s3.amazonaws.com
Authorization: {{SignatureToBeCalculated}}
Range: bytes=0-9 
x-amz-content-sha256:e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
x-amz-date: 20130524T000000Z
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/developerguide/sig-v4-examples-using-sdks.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/developerguide/sig-v4-examples-using-sdks.md; retrieved 2026-12-02; guide Document history latest entry 2026-06-15)
- Dropped languages: Java and C# (the whole "Signature Calculation Examples Using Java" and "Examples of Signature Calculations Using C#" sections, including the sample code listings, the `javac` / `java` and `dotnet` instructions and the introductory text that only describes those samples) (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/developerguide/sig-v4-header-based-auth.html (retrieved 2026-12-02): all code on the source page is in Java and C# sections that are out of scope, so a snippet from a related page of this guide is borrowed because both pages show signature calculation examples, and the borrowed block is the HTTP request used in the first signature calculation example.

## Related

- [s3-developer](./README.md)
- [Signature Calculations for the Authorization Header: Transferring Payload in a Single Chunk (AWS Signature Version 4)](./sig-v4-header-based-auth.md)
- [Authenticating Requests: Using Query Parameters (AWS Signature Version 4)](./sigv4-query-string-auth.md)
- [Authenticating Requests (AWS Signature Version 4)](./sig-v4-authenticating-requests.md)
