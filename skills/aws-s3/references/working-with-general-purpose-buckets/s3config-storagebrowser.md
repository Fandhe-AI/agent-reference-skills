---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3config-storagebrowser.html
---

# Configuring Storage Browser for S3

## Signature / Usage

To allow Storage Browser for S3 access to S3 buckets, the Storage Browser component makes the REST API calls to Amazon S3. By default, [cross-origin resource sharing (CORS)](https://docs.aws.amazon.com/AmazonS3/latest/userguide/cors.html) isn’t enabled on S3 buckets. As a result, you must enable CORS for each S3 bucket that Storage Browser is accessing data from.

For example, to enable CORS on your S3 bucket, you can update your CORS policy like this:

```json
[
    {
        "ID": "S3CORSRuleId1",
        "AllowedHeaders": [
            "*"
        ],
        "AllowedMethods": [
            "GET",
            "HEAD",
            "PUT",
            "POST",
            "DELETE"
        ],
        "AllowedOrigins": [
            "*"
        ],
        "ExposeHeaders": [
            "last-modified",
            "content-type",
            "content-length",
            "etag",
            "x-amz-version-id",
            "x-amz-request-id",
            "x-amz-id-2",
            "x-amz-cf-id",
            "x-amz-storage-class",
            "date",
            "access-control-expose-headers"
        ],
        "MaxAgeSeconds": 3000
    }
]
```

### Troubleshooting Storage Browser for S3

If you’re experiencing issues with Storage Browser for S3, make sure to review the following troubleshooting tips:

- Avoid trying to use the same token (`idToken` or `accessToken`) for multiple requests. Tokens can't be reused. This will result in a request failure.
- Adapted (not in the official docs): the one-time restriction above applies to the IdP JWT that is exchanged for IAM Identity Center tokens through `CreateTokenWithIAM`; do not reuse that JWT for a second exchange.
- Make sure that the IAM credentials that you provide to the Storage Browser component includes permissions to invoke the `s3:GetDataAccess` operation. Otherwise, your end users won’t be able to access your data.

Alternatively, you can check the following resources:

- Storage Browser for S3 is backed by AWS Support. If you need assistance, contact the [AWS Support Center](https://console.aws.amazon.com/support/home#/).
- If you’re having trouble with Storage Browser for S3 or would like to submit feedback, visit the [Amplify GitHub page](https://github.com/aws-amplify/amplify-ui).
- If you discover a potential security issue in this project, you can notify AWS Security through the [AWS Vulnerability Reporting](https://aws.amazon.com/security/vulnerability-reporting/) page.

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3config-storagebrowser.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3config-storagebrowser.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/troubleshooting-storagebrowser.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/troubleshooting-storagebrowser.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29): merged as "Troubleshooting Storage Browser for S3" (decision 2026-12-02).
- The CORS example allows every origin and header (`"AllowedOrigins": ["*"]`, `"AllowedHeaders": ["*"]`) and the `DELETE` method; it is intentionally broad, so narrow the origins to your application's origin for real use.
- Adapted (not in the official docs): the troubleshooting bullet on token reuse is followed by a bullet scoping it to the IdP JWT exchanged through `CreateTokenWithIAM`.

## Related

- [working-with-general-purpose-buckets](./README.md)
- [setup-storagebrowser](./setup-storagebrowser.md)
- [transfer-acceleration](./transfer-acceleration.md)
- [transfer-acceleration-getting-started](./transfer-acceleration-getting-started.md)
