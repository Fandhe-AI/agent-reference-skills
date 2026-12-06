---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-directory-buckets-restrictions-limitations-naming-rules.html
---

# Access points for directory buckets naming rules, restrictions, and limitations

## Signature / Usage

Access points simplify managing data access at scale for shared datasets in Amazon S3. The following topics provide information about access point naming rules and restrictions and limitations.

**Topics**

- [Naming rules for access points for directory buckets](#access-points-directory-buckets-names)
- [Restrictions and limitations for access points for directory buckets](#access-points-directory-buckets-restrictions-limitations)

### Naming rules for access points for directory buckets

An access point must be created in the same zone that the bucket is in. An access point name must be unique within the zone.

Access point names must be DNS-compliant and must meet the following conditions:
- Must begin with a number or lowercase letter
- The base name you provide must be between 3 and 50 characters long
- Can't begin or end with a hyphen (`-`)
- Can't contain underscores (`_`), uppercase letters, spaces, or periods (`.`)
- Must end with the suffix `{{zoneid}}--xa-s3`.

### Restrictions and limitations for access points for directory buckets

Access points for directory buckets have the following restrictions and limitations:
- Each access point is associated to one directory bucket. After you create an access point, you can't associate it to a different bucket. However, you can delete an access point, and then create a new one with the same name and associate it to a different bucket.
- After you create an access point, you can't change its virtual private cloud (VPC) configuration.
- Access point policies are limited to 20 KB in size.
- Access point scope prefixes are limited to 256 bytes in total size.
- You can create a maximum of 10,000 access points per AWS account per AWS Region. If you need more than 10,000 access points for a single account in a single Region, you can request a service quota increase. For more information about service quotas and requesting an increase, see [AWS service quotas](https://docs.aws.amazon.com/general/latest/gr/aws_service_limits.html) in the *AWS General Reference*.
- You can only use access points to perform operations on objects. You can't use access points to perform Amazon S3 bucket operations, such as modifying or deleting buckets. For a complete list of supported operations, see [Object operations for access points for directory buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-directory-buckets-service-api-support.html).
- You can refer to access points by name, access point alias, or virtual-hosted-style URI. You cannot address access points by ARN. For more information, see [Referencing access points for directory buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-directory-buckets-naming.html).
- API operations that control access point functionality (for example, `PutAccessPointPolicy` and `GetAccessPointPolicy`) must specify the AWS account that owns the access point.
- You must use AWS Signature Version 4 when making requests to an access point by using the REST API. For more information about authenticating requests, see [Authenticating Requests (AWS Signature Version 4)](https://docs.aws.amazon.com/AmazonS3/latest/API/sig-v4-authenticating-requests.html) in the *Amazon Simple Storage Service API Reference*.
- Access points only support requests over HTTPS. Amazon S3 will automatically respond with an HTTP redirect for any requests made through HTTP, to upgrade the request to HTTPS.
- Access points don't support anonymous access.
- If you create an access point to a bucket that's owned by another account (a cross-account access point), the cross-account access point doesn't grant you access to data until the bucket owner grants you permission to access the bucket. The bucket owner always retains ultimate control over access to the data and must update the bucket policy to authorize requests from the cross-account access point. To view a bucket policy example, see [Configuring IAM policies for using access points for directory buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-directory-buckets-policies.html).

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/creating-access-points-directory-buckets.html

```bash,sh,zsh
aws s3control create-access-point --name {{example-ap}}--{{zoneID}}--xa-s3 --account-id {{111122223333}} --bucket {{{{amzn-s3-demo-bucket}}--{{zone-id}}--x-s3}}
```

### Referencing access points for directory buckets

After you create an access point, you can use it as an endpoint to preform object operations. For access points for directory buckets, the access point alias is the same as the access point name. You can use the access point name instead of a bucket name for all data operations. For a list of these supported operations, see [Object operations for access points for directory buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-directory-buckets-service-api-support.html).

#### Referring to access points by virtual-hosted-style URIs

Access points only support virtual-host-style addressing. Access points use the same format as directory bucket endpoints. For more information, see [Regional and Zonal endpoints for directory buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-Regions-and-Zones.html).

S3 access points don't support access through HTTP. Access points support only secure access through HTTPS.

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-directory-buckets-restrictions-limitations-naming-rules.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-directory-buckets-restrictions-limitations-naming-rules.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-directory-buckets-naming.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-directory-buckets-naming.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29): merged as "Referencing access points for directory buckets" (decision 2026-12-02).
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/creating-access-points-directory-buckets.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed because it shows the access point name format with the `--xa-s3` suffix that these naming rules describe.
- In-page links of the form `#anchor` are kept as in the source; they point to section anchors of the original HTML page, which this skill does not reproduce, so they may not resolve here.
- Corrected from the official docs: the source says "--xa--s3"; the Managing access to shared datasets in directory buckets with access points page (https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-directory-buckets.html, retrieved 2026-12-02) states that an access point name consists of a base name, the Zone ID, "and then `--xa-s3`" (for example, `{{accesspointname}}--{{zoneID}}--xa-s3`).
<!-- markdownlint-disable-file MD051 -->

## Related

- [Configuring IAM policies for using access points for directory buckets](./access-points-directory-buckets-policies.md)
- [Creating access points for directory buckets](./creating-access-points-directory-buckets.md)
- [working-with-directory-buckets](./README.md)
