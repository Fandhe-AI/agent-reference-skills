---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-bpa-settings.html
---

# Managing public access to access points for general purpose buckets

## Signature / Usage

Amazon S3 access points support independent *block public access* settings for each access point. When you create an access point, you can specify block public access settings that apply to that access point. For any request made through an access point, Amazon S3 evaluates the block public access settings for that access point, the underlying bucket, and the bucket owner's account. If any of these settings indicate that the request should be blocked, Amazon S3 rejects the request.

For more information about the S3 Block Public Access feature, see [Blocking public access to your Amazon S3 storage](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-control-block-public-access.html).

> [!IMPORTANT]
> All block public access settings are enabled by default for access points. You must explicitly disable any settings that you don't want during access point creation.
> You can not turn off any block public access settings when creating or using an access point attached to an Amazon FSx file system.
> After you create an access point, you can't change its block public access settings.

**Example**  
***Example: Create an access point with Custom Block Public Access Settings***  
This example creates an access point named `example-ap` for bucket `{{amzn-s3-demo-bucket}}` in account `123456789012` with non-default Block Public Access settings. The example then retrieves the new access point's configuration to verify its Block Public Access settings.  

Adapted (not in the official docs): inserted the missing space between the `--bucket` value and `--public-access-block-configuration`.

```
aws s3control create-access-point --name example-ap --account-id 123456789012 --bucket {{amzn-s3-demo-bucket}} --public-access-block-configuration BlockPublicAcls=false,IgnorePublicAcls=false,BlockPublicPolicy=true,RestrictPublicBuckets=true
```

```
aws s3control get-access-point --name example-ap --account-id 123456789012

{
    "Name": "example-ap",
    "Bucket": "{{amzn-s3-demo-bucket}}",
    "NetworkOrigin": "Internet",
    "PublicAccessBlockConfiguration": {
        "BlockPublicAcls": false,
        "IgnorePublicAcls": false,
        "BlockPublicPolicy": true,
        "RestrictPublicBuckets": true
    },
    "CreationDate": "2019-11-27T00:00:00Z"
}
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-bpa-settings.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-bpa-settings.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Adapted from the official docs: the `create-access-point` example had no space between the `--bucket` value and `--public-access-block-configuration`, which is not a valid command line; one space was inserted.
- Caution: the example sets `BlockPublicAcls=false,IgnorePublicAcls=false`, which turns off part of the access point's Block Public Access settings; relax these settings only when you have a specific need, and keep them enabled otherwise.

## Related

- [README](./README.md)
- [Managing access to shared datasets with access points](./access-points.md)
- [Creating access points restricted to a virtual private cloud](./access-points-vpc.md)
- [List your access points for general purpose buckets](./access-points-list.md)
