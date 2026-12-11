---
source: https://docs.aws.amazon.com/AmazonS3/latest/developerguide/AuthUsingTempFederationToken.html
---

# Making requests using federated user temporary credentials

## Signature / Usage

You can request temporary security credentials and provide them to your federated users or applications who need to access your AWS resources. This section provides examples of how you can use the AWS SDK to obtain temporary security credentials for your federated users or applications and send authenticated requests to Amazon S3 using those credentials. For a list of available AWS SDKs, see [Sample Code and Libraries](https://aws.amazon.com/code/). 

> [!NOTE]
> Both the AWS account and an IAM user can request temporary security credentials for federated users. However, for added security, only an IAM user with the necessary permissions should request these temporary credentials to ensure that the federated user gets at most the permissions of the requesting IAM user. In some applications, you might find it suitable to create an IAM user with specific permissions for the sole purpose of granting temporary security credentials to your federated users and applications.

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/developerguide/sigv4-query-string-auth.html

Adapted (not in the official docs): `X-Amz-Date` was changed from `20200524T000000Z` to `20130524T000000Z` so that it matches the date of `X-Amz-Credential` (`20130524`); the block is otherwise unchanged.

```xml
https://examplebucket.s3.us-east-1.amazonaws.com/test.txt
?X-Amz-Algorithm=AWS4-HMAC-SHA256
&X-Amz-Credential=AKIAIOSFODNN7EXAMPLE%2F20130524%2Fus-east-1%2Fs3%2Faws4_request
&X-Amz-Date=20130524T000000Z&X-Amz-Expires=86400&X-Amz-SignedHeaders=host
&X-Amz-Security-Token=IQoJb3JpZ2luX2VjEMv%2F%2F%2F%2F%2F%2F%2F%2F%2F%2FwEaCXVzLWVhc3QtMSJGMEQCIBSUbVdj9YGs2g0HkHsOHFdkwOozjARSKHL987NhhOC8AiBPepRU1obMvIbGU0T%2BWphFPgK%2Fqpxaf5Snvm5M57XFkCqlAgjz%2F%2F%2F%2F%2F%2F%2F%2F%2F%2F8BEAAaDDQ3MjM4NTU0NDY2MCIM83pULBe5%2F%2BNm1GZBKvkBVslSaJVgwSef7SsoZCJlfJ56weYl3QCwEGr2F4BmCZZyFpmWEYzWnhNK1AnHMj5nkfKlKBx30XAT5PZGVrmq4Vkn9ewlXQy1Iu3QJRi9Tdod8Ef9%2FyajTaUGh76%2BF5u5a4O115jwultOQiKomVwO318CO4l8lv%2F3HhMOkpdanMXn%2B4PY8lvM8RgnzSu90jOUpGXEOAo%2F6G8OqlMim3%2BZmaQmasn4VYRvESEd7O72QGZ3%2BvDnDVnss0lSYjlv8PP7IujnvhZRnj0WoeOyMe1lL0wTG%2Fa9usH5hE52w%2FYUJccOn0OaZuyROuVsRV4Q70sbWQhUvYUt%2B0tUMKzm8vsFOp4BaNZFqobbjtb36Y92v%2Bx5kY6i0s8QE886jJtUWMP5ldMziClGx3p0mN5dzsYlM3GyiJ%2FO1mWkPQDwg3mtSpOA9oeeuAMPTA7qMqy9RNuTKBDSx9EW27wvPzBum3SJhEfxv48euadKgrIX3Z79ruQFSQOc9LUrDjR%2B4SoWAJqK%2BGX8Q3vPSjsLxhqhEMWd6U4TXcM7ku3gxMbzqfT8NDg%3D
&X-Amz-Signature={{<signature-value>}}
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/developerguide/AuthUsingTempFederationToken.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/developerguide/AuthUsingTempFederationToken.md; retrieved 2026-12-02; guide Document history latest entry 2026-06-15)
- Dropped languages: the SDK tabs "Java", ".NET", "PHP" and "Ruby" (the whole tabbed body, including the IAM policy JSON blocks inside the Java and PHP tabs); only the introductory paragraph and the note remain (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/developerguide/sigv4-query-string-auth.html (retrieved 2026-12-02): all code on the source page is in language tabs that are out of scope, so a snippet from a related page of this guide is borrowed because it shows a request that is authenticated with temporary security credentials (the `X-Amz-Security-Token` query parameter of a presigned URL).
- Adapted (not in the official docs): `X-Amz-Date=20200524T000000Z` was changed to `X-Amz-Date=20130524T000000Z` in the example so that it matches the date in `X-Amz-Credential` (`20130524`), as the credential scope must use the date of the request.

## Related

- [s3-developer](./README.md)
- [Making requests using AWS account or IAM user credentials](./authusingacctorusercredentials.md)
- [Making requests using IAM user temporary credentials](./authusingtempsessiontoken.md)
- [Making requests](./makingrequests.md)
