---
source: https://docs.aws.amazon.com/AmazonS3/latest/developerguide/AuthUsingTempFederationToken.html
---

# Making requests using federated user temporary credentials

## Signature / Usage

You can request temporary security credentials and provide them to your federated users or applications who need to access your AWS resources. This section provides examples of how you can use the AWS SDK to obtain temporary security credentials for your federated users or applications and send authenticated requests to Amazon S3 using those credentials. For a list of available AWS SDKs, see [Sample Code and Libraries](https://aws.amazon.com/code/). 

> [!NOTE]
> Both the AWS account and an IAM user can request temporary security credentials for federated users. However, for added security, only an IAM user with the necessary permissions should request these temporary credentials to ensure that the federated user gets at most the permissions of the requesting IAM user. In some applications, you might find it suitable to create an IAM user with specific permissions for the sole purpose of granting temporary security credentials to your federated users and applications.

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/developerguide/AuthUsingAcctOrUserCredentials.html

   ```
   ~/.aws
   ```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/developerguide/AuthUsingTempFederationToken.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/developerguide/AuthUsingTempFederationToken.md; retrieved 2026-12-02; guide Document history latest entry 2026-06-15)
- Dropped languages: the SDK tabs "Java", ".NET", "PHP" and "Ruby" (the whole tabbed body, including the IAM policy JSON blocks inside the Java and PHP tabs); only the introductory paragraph and the note remain (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/developerguide/AuthUsingAcctOrUserCredentials.html (retrieved 2026-12-02): all code on the source page is in language tabs that are out of scope, so a snippet from a related page of this guide is borrowed because both pages cover sending authenticated requests with IAM credentials, and the borrowed block is the location of the local AWS credentials directory that the SDKs read.

## Related

- [s3-developer](./README.md)
- [Making requests using AWS account or IAM user credentials](./authusingacctorusercredentials.md)
- [Making requests using IAM user temporary credentials](./authusingtempsessiontoken.md)
- [Making requests](./makingrequests.md)
