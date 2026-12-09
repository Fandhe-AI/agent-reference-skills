---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/MultiRegionAccessPoints.html
---

# Managing multi-Region traffic with Multi-Region Access Points

## Signature / Usage

Amazon S3 Multi-Region Access Points provides a global endpoint that applications can use to fulfill requests from S3 buckets that are located in multiple AWS Regions. You can use Multi-Region Access Points to build multi-Region applications with the same architecture that's used in a single Region, and then run those applications anywhere in the world. Instead of sending requests over the congested public internet, Multi-Region Access Points provides built-in network resilience with acceleration of internet-based requests to Amazon S3. Application requests made to a Multi-Region Access Point global endpoint uses [AWS Global Accelerator](https://docs.aws.amazon.com/global-accelerator/latest/dg/) to automatically route over the AWS global network to the closest proximity S3 bucket with an active routing status.

If a Regional traffic disruption occurs, you can use Multi-Region Access Points failover controls to shift the S3 data request traffic between AWS Regions and redirect S3 traffic away from the disruptions within minutes. You can also test the application resiliency against a disruption to conduct application failover and perform disaster recovery simulations. If you need to connect and accelerate requests to S3 from outside of a VPC, you can simplify applications and network architecture with Amazon S3 Multi-Region Access Points. Your Multi-Region Access Points requests will be routed over the AWS global network and then back to S3 within the AWS Region, without having to traverse the public internet. As a result, you can build more highly available applications.

During your Multi-Region Access Points creation and setup, you'll specify a set of AWS Regions where you want to store data to be served through that Multi-Region Access Point. You can use the provided Multi-Region Access Points endpoint name to connect your clients. After you've established your client connections, you can select the existing or new buckets that you'd like to route the Multi-Region Access Points requests between. Then, use [S3 Cross-Region Replication (CRR)](https://aws.amazon.com/s3/features/replication/) rules to synchronize data among buckets in those Regions.

After you've set up your Multi-Region Access Point. you can then request or write data through the Multi-Region Access Points global endpoint. Amazon S3 automatically serves requests to the replicated data set from the closest available Region. Within the AWS Management Console, you're also able to view the underlying replication topology and replication metrics related to your Multi-Region Access Points requests. This gives you an even easier way to build, manage, and monitor storage for multi-Region applications. Alternatively, you can use AWS CloudFormation to automate the creation and configuration of S3 Multi-Region Access Points.

The following image is a graphical representation of an Amazon S3 Multi-Region Access Point in an active-active configuration. The graphic shows how Amazon S3 requests are automatically routed to buckets in the closest active AWS Region.

The following image is a graphical representation of an Amazon S3 Multi-Region Access Point in an active-passive configuration. The graphic shows how you can control Amazon S3 data-access traffic to fail over between active and passive AWS Regions.

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/multi-region-access-point-create-examples.html

```bash
aws s3control create-multi-region-access-point --account-id {{111122223333}} --details '{
        "Name": "{{simple-multiregionaccesspoint-with-two-regions}}",
        "PublicAccessBlock": {
            "BlockPublicAcls": true,
            "IgnorePublicAcls": true,
            "BlockPublicPolicy": true,
            "RestrictPublicBuckets": true
        },
        "Regions": [
            { "Bucket": "{{{{amzn-s3-demo-bucket1}}}}" }, 
            { "Bucket": "{{{{amzn-s3-demo-bucket2}}}}" } 
        ]
    }' --region {{us-west-2}}
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/MultiRegionAccessPoints.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/MultiRegionAccessPoints.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Omitted: the diagram images, because this skill does not keep images.
- Omitted: the source's **Topics** list, which only links to other pages of the guide and to headings of this page.
- Distance: this page is about Amazon S3 Multi-Region Access Points; for Cloudflare R2 see cloudflare-storage, for Google Cloud Storage see gcp-storage, and for Supabase Storage see supabase.
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/multi-region-access-point-create-examples.html (retrieved 2026-12-02): the source page has no code, so the `create-multi-region-access-point` command is borrowed from the page "Create an Amazon S3 Multi-Region Access Point" of this skill.
- Corrected from the official docs: the source says that Amazon CloudFront automates the creation and configuration of Multi-Region Access Points; CloudFront is a content delivery service and does not create them. The automation is done with AWS CloudFormation (`AWS::S3::MultiRegionAccessPoint`), so the sentence names AWS CloudFormation.

## Related

- [data-protection](./README.md)
- [Creating Multi-Region Access Points](./creatingmultiregionaccesspoints.md)
- [Configuring a Multi-Region Access Point for use with AWS PrivateLink](./multiregionaccesspointsprivatelink.md)
- [Making requests through a Multi-Region Access Point](./multiregionaccesspointrequests.md)
- [Amazon S3 Multi-Region Access Points failover controls](./mrapfailover.md)
- [Replicating objects within and across Regions](./replication.md)
