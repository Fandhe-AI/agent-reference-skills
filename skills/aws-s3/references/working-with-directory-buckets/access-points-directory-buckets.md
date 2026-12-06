---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-directory-buckets.html
---

# Managing access to shared datasets in directory buckets with access points

## Signature / Usage

Amazon S3 Access Points simplify managing data access at scale for shared datasets in Amazon S3. Access points are unique hostnames you create to enforce distinct permissions and network controls for all requests made through an access point. You can create hundreds of access points per bucket, each with a distinct name and permissions customized for each application. Each access point works in conjunction with the bucket policy that is attached to the underlying bucket.

In directory buckets, an access point name consists of a base name you provide, followed by the Zone ID (AWS Availability Zone or Local Zone) of your directory bucket location, and then `--xa-s3`. For example, `{{accesspointname}}--{{zoneID}}--xa-s3`. After you create an access point, you can't change the name or the Zone ID.

With access points for directory buckets, you can use the access point scope to restrict access to specific prefixes or API operations. You can specify any amount of prefixes, but the total length of characters of all prefixes must be less than 256 bytes.

You can configure any access point to accept requests only from a virtual private cloud (VPC). This restricts Amazon S3 data access to a private network.

In this section, the topics explain how to use access points for directory buckets. For information about directory buckets, see [Working with directory buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-buckets-overview.html).

**Topics**

- [Access points for directory buckets naming rules, restrictions, and limitations](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-directory-buckets-restrictions-limitations-naming-rules.html)
- [Referencing access points for directory buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-directory-buckets-naming.html)
- [Object operations for access points for directory buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-directory-buckets-service-api-support.html)
- [Configuring IAM policies for using access points for directory buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-directory-buckets-policies.html)
- [Monitoring and logging access points for directory buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-directory-buckets-monitoring-logging.html)
- [Creating access points for directory buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/creating-access-points-directory-buckets.html)
- [Managing your access points for directory buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-directory-buckets-manage.html)
- [Using tags with S3 Access Points for directory buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-db-tagging.html)

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/creating-access-points-directory-buckets.html

```bash,sh,zsh
aws s3control create-access-point --name {{example-ap}}--{{zoneID}}--xa-s3 --account-id {{111122223333}} --bucket {{{{amzn-s3-demo-bucket}}--{{zone-id}}--x-s3}}
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-directory-buckets.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-directory-buckets.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/creating-access-points-directory-buckets.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed because it shows an AWS CLI `create-access-point` command for a directory bucket.

## Related

- [Working with directory buckets](../overview/directory-buckets-overview.md)
- [Access points for directory buckets naming rules, restrictions, and limitations](./access-points-directory-buckets-restrictions-limitations-naming-rules.md)
- [Configuring IAM policies for using access points for directory buckets](./access-points-directory-buckets-policies.md)
- [Monitoring and logging access points for directory buckets](./access-points-directory-buckets-monitoring-logging.md)
- [working-with-directory-buckets](./README.md)
