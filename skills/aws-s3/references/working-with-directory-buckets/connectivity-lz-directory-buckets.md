---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/connectivity-lz-directory-buckets.html
---

# Private connectivity from your VPC

## Signature / Usage

To reduce network latency, configure your virtual private cloud (VPC) with a gateway endpoint to access directory buckets in Availability Zones. This keeps traffic within the AWS network at no additional cost.

**To configure a gateway VPC endpoint**

1. Open the [Amazon VPC Console](https://console.aws.amazon.com/vpc/).

1. In the navigation pane, choose **Endpoints**.

1. Choose **Create endpoint**.

1. Create a name for your endpoint.

1. For **Service category**, choose **AWS services**.

1. For **Services**, add the filter **Type=Gateway** and then choose the option button next to **com.amazonaws.{{region}}.s3express**.

1. For **VPC**, choose the VPC in which to create the endpoint.

1. For **Route tables**, choose the route table in your VPC to be used by the endpoint. After the endpoint is created, a route record will be added to the route table that you select in this step.

1. For **Policy**, choose **Full access** to allow all operations by all principals on all resources over the VPC endpoint. Otherwise, choose **Custom** to attach a VPC endpoint policy that controls the principals' permissions to perform actions on resources over the VPC endpoint.

1. For **IP address type**, choose from the following options:
   - **IPv4** – Assign IPv4 addresses to the endpoint network interfaces. This option is supported only if all selected subnets have IPv4 address ranges and the service accepts IPv4 requests.
   - **IPv6** – Assign IPv6 addresses to the endpoint network interfaces. This option is supported only if all selected subnets are IPv6 only subnets and the service accepts IPv6 requests.
   - **Dualstack** – Assign both IPv4 and IPv6 addresses to the endpoint network interfaces. This option is supported only if all selected subnets have both IPv4 and IPv6 address ranges and the service accepts both IPv4 and IPv6 requests.

1. (Optional) To add a tag, choose **Add new tag**, and enter the tag key and the tag value.

1. Choose **Create endpoint**.

To learn more about gateway VPC endpoints, see [Gateway endpoints](https://docs.aws.amazon.com/vpc/latest/privatelink/gateway-endpoints.html) in the *AWS PrivateLink Guide*. For data residency use cases, enable access to your buckets only from your VPC using gateway VPC endpoints. When access is restricted to a VPC or a VPC endpoint, you can access the objects through the AWS Management Console, the REST API, AWS CLI, and AWS SDKs.

> [!NOTE]
> To restrict access to a VPC or a VPC endpoint using the AWS Management Console, you must use the AWS Management Console Private Access. For more information, see [AWS Management Console Private Access](https://docs.aws.amazon.com/awsconsolehelpdocs/latest/gsg/console-private-access.html) in the *AWS Management Console guide*.

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/iam-directory-bucket-LZ.html

Adapted (not in the official docs): an `Allow` statement for `s3express:*` is added before the `Deny` statement, because a custom VPC endpoint policy that contains only a `Deny` statement allows nothing (implicit deny).

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "Allow-s3express-access",
            "Principal": "*",
            "Action": "s3express:*",
            "Effect": "Allow",
            "Resource": "*"
        },
        {       
            "Sid": "Access-to-specific-LocalZones-only",
            "Principal": "*",
            "Action": "s3express:CreateSession",
            "Effect": "Deny",
            "Resource": "*",
            "Condition": {
                 "StringNotEqualsIfExists": {
                     "s3express:AllAccessRestrictedToLocalZoneGroup": [
                         "{{local-zone-network-border-group-value}}"
                     ]
                 }   
            }
        }
    ]
}
```

### Data residency workloads

S3 directory buckets are available in AWS Dedicated Local Zones and in select AWS Local Zones. AWS Dedicated Local Zones (Dedicated Local Zones) are a type of AWS infrastructure that is fully managed by AWS, built for exclusive use by you or your community, and placed in a location or data center specified by you to help comply with regulatory requirements. Dedicated Local Zones are a type of AWS Local Zones (Local Zones) offering. For more information, see [AWS Dedicated Local Zones](https://aws.amazon.com/dedicatedlocalzones/).

In Dedicated Local Zones, you can create S3 directory buckets to store data in a specific data perimeter, which helps support data residency and isolation use cases. Directory buckets in Dedicated Local Zones can support the S3 Express One Zone and S3 One Zone-Infrequent Access (S3 One Zone-IA; Z-IA) storage classes.

A Local Zone is a type of AWS infrastructure that places select compute, storage, and other services near large populations and industry centers. To learn more, see [AWS Local Zones](https://aws.amazon.com/about-aws/global-infrastructure/localzones/). You can create S3 directory buckets to store data in a specific data perimeter, which helps support data residency use cases. Directory buckets in Local Zones support the S3 One Zone-Infrequent Access (S3 One Zone-IA; Z-IA) storage class. For more information about supported locations, see [AWS Local Zones](https://aws.amazon.com/about-aws/global-infrastructure/localzones/locations/).

You can use the directory buckets in Local Zones using the AWS Management Console, REST API, AWS Command Line Interface (AWS CLI), and AWS SDKs.

### Concepts for directory buckets in Local Zones

Before creating a directory bucket in a Local Zone, you must have the Local Zone ID where you want to create a bucket. You can find all Local Zone information by using the [DescribeAvailabilityZones](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_DescribeAvailabilityZones.html) API operation. This API operation lists information about Local Zones, including their Local Zone IDs, parent Region names, network border groups, and opt-in status. After you have your Local Zone ID and you are opted in, you can create a directory bucket in the Local Zone. A directory bucket name consists of a base name that you provide and a suffix that contains the Zone ID of your bucket location, followed by `--x-s3`.

A Local Zone is connected to the **parent Region** using the Amazon redundant and very high-bandwidth private network. This gives applications running in the Local Zone fast, secure, and seamless access to the rest of the AWS services in the parent Region. **Parent Zone ID** is the ID of the zone that handles the Local Zone control plane operations. **Network Border Group** is a unique group from which AWS advertises public IP addresses. For more information about Local Zones, parent Region, and parent Zone ID, see [AWS Local Zones concepts](https://docs.aws.amazon.com/local-zones/latest/ug/concepts-local-zones.html) in the AWS Local Zones *User Guide*.

All directory buckets use the `s3express` namespace, which is separate from the `s3` namespace for general purpose buckets. For directory buckets, requests are routed to either a **Regional endpoint** or a **Zonal endpoint**. The routing is handled automatically for you if you use the AWS Management Console, AWS CLI, or AWS SDKs.

Most bucket-level API operations (such as `CreateBucket` and `DeleteBucket`) are routed to Regional endpoints, and are referred to as Regional endpoint API operations. Regional endpoints are in the format of `s3express-control.ParentRegionCode.amazonaws.com`. All object-level API operations (such as `PutObject`) and two bucket-level API operations (`CreateSession` and `HeadBucket`) are routed to Zonal endpoints, and are referred to as Zonal endpoint API operations. Zonal endpoints are in the format of `s3express-LocalZoneID.ParentRegionCode.amazonaws.com`. For a complete list of API operations by endpoint type, see [Directory bucket API operations](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-differences.html#s3-express-differences-api-operations).

To access directory buckets in Local Zones from your virtual private cloud (VPC), you can use gateway VPC endpoints. There is no additional charge for using gateway endpoints. To configure gateway VPC endpoints to access directory buckets and objects in Local Zones, see [Private connectivity from your VPC](https://docs.aws.amazon.com/AmazonS3/latest/userguide/connectivity-lz-directory-buckets.html).

### Enable accounts for Local Zones

The following topics describe how accounts are enabled for AWS Local Zones:

#### AWS Local Zones

To get started using AWS Local Zones, you must first opt in to a Local Zone through the AWS Global View console or the AWS CLI. To learn more, see [Getting started with AWS Local Zones](https://docs.aws.amazon.com/local-zones/latest/ug/getting-started.html). You can use the [DescribeAvailabilityZones](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_DescribeAvailabilityZones.html) API operation to confirm your account ID access to a list of AWS Local Zones.

#### AWS Dedicated Local Zones

For all the services in AWS Dedicated Local Zones (Dedicated Local Zones), including Amazon S3, your administrator must enable your AWS account before you can create or access any resource in the Dedicated Local Zone. You can use the [DescribeAvailabilityZones](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_DescribeAvailabilityZones.html) API operation to confirm your account ID access to a Local Zone.

#### Data protection for directory buckets in Local Zones

To further protect your data in Amazon S3, by default, you only have access to the S3 resources that you create. Buckets in Local Zones have all S3 Block Public Access settings enabled by default and S3 Object Ownership is set to bucket owner enforced. These settings can't be modified. Optionally, to restrict access to only within the Local Zone network border groups, you can use the condition key `s3express:AllAccessRestrictedToLocalZoneGroup` in your IAM policies. For more information, see [Authenticating and authorizing for directory buckets in Local Zones](https://docs.aws.amazon.com/AmazonS3/latest/userguide/iam-directory-bucket-LZ.html).

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/connectivity-lz-directory-buckets.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/connectivity-lz-directory-buckets.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-bucket-data-residency.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-bucket-data-residency.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29): merged as "Data residency workloads" (decision 2026-12-02).
- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-lzs-for-directory-buckets.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-lzs-for-directory-buckets.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29): merged as "Concepts for directory buckets in Local Zones" (decision 2026-12-02).
- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/opt-in-directory-bucket-lz.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/opt-in-directory-bucket-lz.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29): merged as "Enable accounts for Local Zones" (decision 2026-12-02).
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/iam-directory-bucket-LZ.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed because it shows a VPC endpoint policy for directory buckets.
<!-- markdownlint-disable MD037 -->
- Corrected from the official docs: the source says "AWS Local Zones* User Guide*"; written as "AWS Local Zones *User Guide*" so that the emphasis markers enclose the text (MD037).
<!-- markdownlint-enable MD037 -->
- Adapted (not in the official docs): the VPC endpoint policy example has an added `Allow` statement (`Principal` `*`, `Action` `s3express:*`, `Resource` `*`) ahead of the source's `Deny` statement, because a custom endpoint policy with only a `Deny` statement denies everything by default. The `Allow` statement is intentionally broad; narrow the principals, actions and resources for real use.

## Related

- [Creating a directory bucket in a Local Zone](./create-directory-bucket-lz.md)
- [Authenticating and authorizing for directory buckets in Local Zones](./iam-directory-bucket-lz.md)
- [Networking for directory buckets](./s3-express-networking.md)
- [Networking for directory buckets in an Availability Zone](./directory-bucket-az-networking.md)
- [working-with-directory-buckets](./README.md)
