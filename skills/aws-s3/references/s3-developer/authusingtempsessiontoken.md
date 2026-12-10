---
source: https://docs.aws.amazon.com/AmazonS3/latest/developerguide/AuthUsingTempSessionToken.html
---

# Making requests using IAM user temporary credentials

## Signature / Usage

 An AWS account or an IAM user can request temporary security credentials and use them to send authenticated requests to Amazon S3. This section provides examples of how to use the AWS SDK for Java, .NET, and PHP to obtain temporary security credentials and use them to authenticate your requests to Amazon S3.

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/developerguide/AuthUsingAcctOrUserCredentials.html

   ```
   ~/.aws
   ```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/developerguide/AuthUsingTempSessionToken.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/developerguide/AuthUsingTempSessionToken.md; retrieved 2026-12-02; guide Document history latest entry 2026-06-15)
- Dropped languages: the SDK tabs "Java", ".NET", "PHP" and "Ruby" (the whole body of the page, code and prose); only the introductory paragraph remains (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/developerguide/AuthUsingAcctOrUserCredentials.html (retrieved 2026-12-02): all code on the source page is in language tabs that are out of scope, so a snippet from a related page of this guide is borrowed because both pages cover sending authenticated requests with IAM credentials, and the borrowed block is the location of the local AWS credentials directory that the SDKs read.

## Related

- [s3-developer](./README.md)
- [Making requests using AWS account or IAM user credentials](./authusingacctorusercredentials.md)
- [Making requests using federated user temporary credentials](./authusingtempfederationtoken.md)
- [Making requests](./makingrequests.md)
