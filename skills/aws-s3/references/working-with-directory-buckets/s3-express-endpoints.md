---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-Endpoints.html
---

# S3 Express One Zone Availability Zones and Regions

## Signature / Usage

An Availability Zone is one or more discrete data centers with redundant power, networking, and connectivity in an AWS Region. To optimize low-latency retrievals, objects in the Amazon S3 Express One Zone storage class are redundantly stored in S3 directory buckets in a single Availability Zone that's local to your compute workload. When you create a directory bucket, you choose the Availability Zone and AWS Region where your bucket will be located.

AWS maps the physical Availability Zones randomly to the Availability Zone names for each AWS account. This approach helps to distribute resources across the Availability Zones in an AWS Region, instead of resources likely being concentrated in the first Availability Zone for each Region. As a result, the Availability Zone `us-east-1a` for your AWS account might not represent the same physical location as `us-east-1a` for a different AWS account. For more information, see [Regions and Availability Zones](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/using-regions-availability-zones.html) in the *Amazon EC2 User Guide*.

To coordinate Availability Zones across accounts, you must use the *AZ ID*, which is a unique and consistent identifier for an Availability Zone. For example, `use1-az1` is an AZ ID for the `us-east-1` Region and it has the same physical location in every AWS account. The following illustration shows how the AZ IDs are the same for every account, even though the Availability Zone names might be mapped differently for each account.

With S3 Express One Zone, your data is redundantly stored on multiple devices within a single Availability Zone. S3 Express One Zone is designed for 99.95 percent availability within a single Availability Zone and is backed by the [Amazon S3 Service Level Agreement](https://aws.amazon.com/s3/sla/). For more information, see [Availability Zones](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-bucket-high-performance.html#s3-express-overview-az)

The following table shows the S3 Express One Zone supported Regions and Availability Zones.

- **US East (N. Virginia)**
  - **Region code:** us-east-1
  - **Availability Zone ID:**
    - use1-az4
    - use1-az5
    - use1-az6

- **US East (Ohio)**
  - **Region code:** us-east-2
  - **Availability Zone ID:**
    - use2-az1
    - use2-az2

- **US West (N. California)**
  - **Region code:** us-west-1
  - **Availability Zone ID:** usw1-az1

- **US West (Oregon)**
  - **Region code:** us-west-2
  - **Availability Zone ID:**
    - usw2-az1
    - usw2-az3
    - usw2-az4

- **Asia Pacific (Hong Kong)**
  - **Region code:** ap-east-1
  - **Availability Zone ID:** ape1-az1

- **Asia Pacific (Hyderabad)**
  - **Region code:** ap-south-2
  - **Availability Zone ID:** aps2-az2

- **Asia Pacific (Jakarta)**
  - **Region code:** ap-southeast-3
  - **Availability Zone ID:** apse3-az1

- **Asia Pacific (Melbourne)**
  - **Region code:** ap-southeast-4
  - **Availability Zone ID:** apse4-az2

- **Asia Pacific (Mumbai)**
  - **Region code:** ap-south-1
  - **Availability Zone ID:**
    - aps1-az1
    - aps1-az3

- **Asia Pacific (Osaka)**
  - **Region code:** ap-northeast-3
  - **Availability Zone ID:** apne3-az3

- **Asia Pacific (Seoul)**
  - **Region code:** ap-northeast-2
  - **Availability Zone ID:** apne2-az3

- **Asia Pacific (Singapore)**
  - **Region code:** ap-southeast-1
  - **Availability Zone ID:** apse1-az1

- **Asia Pacific (Sydney)**
  - **Region code:** ap-southeast-2
  - **Availability Zone ID:** apse2-az1

- **Asia Pacific (Thailand)**
  - **Region code:** ap-southeast-7
  - **Availability Zone ID:** apse7-az1

- **Asia Pacific (Tokyo)**
  - **Region code:** ap-northeast-1
  - **Availability Zone ID:**
    - apne1-az1
    - apne1-az4

- **Europe (Frankfurt)**
  - **Region code:** eu-central-1
  - **Availability Zone ID:**
    - euc1-az1
    - euc1-az2

- **Europe (Ireland)**
  - **Region code:** eu-west-1
  - **Availability Zone ID:**
    - euw1-az1
    - euw1-az3

- **Europe (London)**
  - **Region code:** eu-west-2
  - **Availability Zone ID:** euw2-az1

- **Europe (Milan)**
  - **Region code:** eu-south-1
  - **Availability Zone ID:** eus1-az3

- **Europe (Paris)**
  - **Region code:** eu-west-3
  - **Availability Zone ID:** euw3-az1

- **Europe (Stockholm)**
  - **Region code:**  eu-north-1
  - **Availability Zone ID:**
    - eun1-az1
    - eun1-az2
    - eun1-az3

- **Israel (Tel Aviv)**
  - **Region code:** il-central-1
  - **Availability Zone ID:** ilc1-az1

- **Canada (Central)**
  - **Region code:** ca-central-1
  - **Availability Zone ID:** cac1-az1

- **South America (São Paulo)**
  - **Region code:** sa-east-1
  - **Availability Zone ID:** sae1-az1

- **Africa (Cape Town)**
  - **Region code:** af-south-1
  - **Availability Zone ID:** afs1-az1

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-bucket-naming-rules.html

```
{{bucket-base-name}}--usw2-az1--x-s3
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-Endpoints.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-Endpoints.md; retrieved 2026-12-24; guide Document history latest entry 2026-12-17)
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-bucket-naming-rules.html (retrieved 2026-12-24): the source page has no code, so a snippet from a related page of this skill is borrowed because it shows a directory bucket name that contains an Availability Zone ID (`usw2-az1`) from the table on this page.
<!-- markdownlint-disable MD037 -->
- Corrected from the official docs: the source says "** Europe (Stockholm) **"; written as "**Europe (Stockholm)**" so that the emphasis markers enclose the text (MD037).
<!-- markdownlint-enable MD037 -->

## Related

- [Networking for directory buckets in an Availability Zone](./directory-bucket-az-networking.md)
- [Regional and Zonal endpoints for directory buckets in an Availability Zone](./endpoint-directory-buckets-az.md)
- [Creating directory buckets in an Availability Zone](./directory-bucket-create.md)
- [High performance workloads](./directory-bucket-high-performance.md)
- [working-with-directory-buckets](./README.md)
