---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-bucket-az-networking.html
---

# Networking for directory buckets in an Availability Zone

## Signature / Usage

To reduce the amount of time your packets spend on the network, configure your virtual private cloud (VPC) with a gateway endpoint to access directory buckets in Availability Zones while keeping traffic within the AWS network, and at no additional cost.

### Endpoints for directory buckets in Availability Zones

The following table shows the Regional and Zonal API endpoints that are available for each Region and Availability Zone.

| Region name | Region | Availability Zone IDs | Regional endpoint | Zonal endpoint |
| --- | --- | --- | --- | --- |
| US East (N. Virginia) | `us-east-1` | `use1-az4`<br />`use1-az5`<br />`use1-az6` | `s3express-control.us-east-1.amazonaws.com`<br />`s3express-control.dualstack.us-east-1.amazonaws.com ` | `s3express-use1-az4.us-east-1.amazonaws.com`<br />`s3express-use1-az4.dualstack.us-east-1.amazonaws.com`<br />`s3express-use1-az5.us-east-1.amazonaws.com`<br />`s3express-use1-az5.dualstack.us-east-1.amazonaws.com`<br />`s3express-use1-az6.us-east-1.amazonaws.com`<br />`s3express-use1-az6.dualstack.us-east-1.amazonaws.com` |
| US East (Ohio) | `us-east-2` | `use2-az1`<br />`use2-az2` | `s3express-control.us-east-2.amazonaws.com`<br />`s3express-control.dualstack.us-east-2.amazonaws.com` | `s3express-use2-az1.us-east-2.amazonaws.com`<br />`s3express-use2-az1.dualstack.us-east-2.amazonaws.com`<br />`s3express-use2-az2.us-east-2.amazonaws.com`<br />`s3express-use2-az2.dualstack.us-east-2.amazonaws.com` |
| US West (N. California) | `us-west-1` | `usw1-az1` | `s3express-control.us-west-1.amazonaws.com`<br />`s3express-control.dualstack.us-west-1.amazonaws.com` | `s3express-usw1-az1.us-west-1.amazonaws.com`<br />`s3express-usw1-az1.dualstack.us-west-1.amazonaws.com` |
| US West (Oregon) | `us-west-2` | `usw2-az1`<br />`usw2-az3`<br />`usw2-az4` | `s3express-control.us-west-2.amazonaws.com`<br />`s3express-control.dualstack.us-west-2.amazonaws.com` | `s3express-usw2-az1.us-west-2.amazonaws.com`<br />`s3express-usw2-az1.dualstack.us-west-2.amazonaws.com`<br />`s3express-usw2-az3.us-west-2.amazonaws.com`<br />`s3express-usw2-az3.dualstack.us-west-2.amazonaws.com`<br />`s3express-usw2-az4.us-west-2.amazonaws.com`<br />`s3express-usw2-az4.dualstack.us-west-2.amazonaws.com` |
| Asia Pacific (Hong Kong) | `ap-east-1` | `ape1-az1` | `s3express-control.ap-east-1.amazonaws.com`<br />`s3express-control.dualstack.ap-east-1.amazonaws.com` | `s3express-ape1-az1.ap-east-1.amazonaws.com`<br />`s3express-ape1-az1.dualstack.ap-east-1.amazonaws.com` |
| Asia Pacific (Hyderabad) | `ap-south-2` | `aps2-az2` | `s3express-control.ap-south-2.amazonaws.com`<br />`s3express-control.dualstack.ap-south-2.amazonaws.com` | `s3express-aps2-az2.ap-south-2.amazonaws.com`<br />`s3express-aps2-az2.dualstack.ap-south-2.amazonaws.com` |
| Asia Pacific (Jakarta) | `ap-southeast-3` | `apse3-az1` | `s3express-control.ap-southeast-3.amazonaws.com`<br />`s3express-control.dualstack.ap-southeast-3.amazonaws.com` | `s3express-apse3-az1.ap-southeast-3.amazonaws.com`<br />`s3express-apse3-az1.dualstack.ap-southeast-3.amazonaws.com` |
| Asia Pacific (Melbourne) | `ap-southeast-4` | `apse4-az2` | `s3express-control.ap-southeast-4.amazonaws.com`<br />`s3express-control.dualstack.ap-southeast-4.amazonaws.com` | `s3express-apse4-az2.ap-southeast-4.amazonaws.com`<br />`s3express-apse4-az2.dualstack.ap-southeast-4.amazonaws.com` |
| Asia Pacific (Mumbai) | `ap-south-1` | `aps1-az1`<br />`aps1-az3` | `s3express-control.ap-south-1.amazonaws.com`<br />`s3express-control.dualstack.ap-south-1.amazonaws.com` | `s3express-aps1-az1.ap-south-1.amazonaws.com`<br />`s3express-aps1-az1.dualstack.ap-south-1.amazonaws.com`<br />`s3express-aps1-az3.ap-south-1.amazonaws.com`<br />`s3express-aps1-az3.dualstack.ap-south-1.amazonaws.com` |
| Asia Pacific (Osaka) | `ap-northeast-3` | `apne3-az3` | `s3express-control.ap-northeast-3.amazonaws.com`<br />`s3express-control.dualstack.ap-northeast-3.amazonaws.com` | `s3express-apne3-az3.ap-northeast-3.amazonaws.com`<br />`s3express-apne3-az3.dualstack.ap-northeast-3.amazonaws.com` |
| Asia Pacific (Seoul) | `ap-northeast-2` | `apne2-az3` | `s3express-control.ap-northeast-2.amazonaws.com`<br />`s3express-control.dualstack.ap-northeast-2.amazonaws.com` | `s3express-apne2-az3.ap-northeast-2.amazonaws.com`<br />`s3express-apne2-az3.dualstack.ap-northeast-2.amazonaws.com` |
| Asia Pacific (Singapore) | `ap-southeast-1` | `apse1-az1` | `s3express-control.ap-southeast-1.amazonaws.com`<br />`s3express-control.dualstack.ap-southeast-1.amazonaws.com` | `s3express-apse1-az1.ap-southeast-1.amazonaws.com`<br />`s3express-apse1-az1.dualstack.ap-southeast-1.amazonaws.com` |
| Asia Pacific (Sydney) | `ap-southeast-2` | `apse2-az1` | `s3express-control.ap-southeast-2.amazonaws.com`<br />`s3express-control.dualstack.ap-southeast-2.amazonaws.com` | `s3express-apse2-az1.ap-southeast-2.amazonaws.com`<br />`s3express-apse2-az1.dualstack.ap-southeast-2.amazonaws.com` |
| Asia Pacific (Thailand) | `ap-southeast-7` | `apse7-az1` | `s3express-control.ap-southeast-7.amazonaws.com`<br />`s3express-control.dualstack.ap-southeast-7.amazonaws.com` | `s3express-apse7-az1.ap-southeast-7.amazonaws.com`<br />`s3express-apse7-az1.dualstack.ap-southeast-7.amazonaws.com` |
| Asia Pacific (Tokyo) | `ap-northeast-1` | `apne1-az1`<br />`apne1-az4` | `s3express-control.ap-northeast-1.amazonaws.com`<br />`s3express-control.dualstack.ap-northeast-1.amazonaws.com` | `s3express-apne1-az1.ap-northeast-1.amazonaws.com`<br />`s3express-apne1-az1.dualstack.ap-northeast-1.amazonaws.com`<br />`s3express-apne1-az4.ap-northeast-1.amazonaws.com`<br />`s3express-apne1-az4.dualstack.ap-northeast-1.amazonaws.com` |
| Europe (Frankfurt) | `eu-central-1` | `euc1-az1`<br />`euc1-az2` | `s3express-control.eu-central-1.amazonaws.com`<br />`s3express-control.dualstack.eu-central-1.amazonaws.com` | `s3express-euc1-az1.eu-central-1.amazonaws.com`<br />`s3express-euc1-az1.dualstack.eu-central-1.amazonaws.com`<br />`s3express-euc1-az2.eu-central-1.amazonaws.com`<br />`s3express-euc1-az2.dualstack.eu-central-1.amazonaws.com` |
| Europe (Ireland) | `eu-west-1` | `euw1-az1`<br />`euw1-az3` | `s3express-control.eu-west-1.amazonaws.com`<br />`s3express-control.dualstack.eu-west-1.amazonaws.com` | `s3express-euw1-az1.eu-west-1.amazonaws.com`<br />`s3express-euw1-az1.dualstack.eu-west-1.amazonaws.com`<br />`s3express-euw1-az3.eu-west-1.amazonaws.com`<br />`s3express-euw1-az3.dualstack.eu-west-1.amazonaws.com` |
| Europe (London) | `eu-west-2` | `euw2-az1` | `s3express-control.eu-west-2.amazonaws.com`<br />`s3express-control.dualstack.eu-west-2.amazonaws.com` | `s3express-euw2-az1.eu-west-2.amazonaws.com`<br />`s3express-euw2-az1.dualstack.eu-west-2.amazonaws.com` |
| Europe (Milan) | `eu-south-1` | `eus1-az3` | `s3express-control.eu-south-1.amazonaws.com`<br />`s3express-control.dualstack.eu-south-1.amazonaws.com` | `s3express-eus1-az3.eu-south-1.amazonaws.com`<br />`s3express-eus1-az3.dualstack.eu-south-1.amazonaws.com` |
| Europe (Paris) | `eu-west-3` | `euw3-az1` | `s3express-control.eu-west-3.amazonaws.com`<br />`s3express-control.dualstack.eu-west-3.amazonaws.com` | `s3express-euw3-az1.eu-west-3.amazonaws.com`<br />`s3express-euw3-az1.dualstack.eu-west-3.amazonaws.com` |
| Europe (Stockholm) | `eu-north-1` | `eun1-az1`<br />`eun1-az2`<br />`eun1-az3` | `s3express-control.eu-north-1.amazonaws.com`<br />`s3express-control.dualstack.eu-north-1.amazonaws.com` | `s3express-eun1-az1.eu-north-1.amazonaws.com`<br />`s3express-eun1-az1.dualstack.eu-north-1.amazonaws.com`<br />`s3express-eun1-az2.eu-north-1.amazonaws.com`<br />`s3express-eun1-az2.dualstack.eu-north-1.amazonaws.com`<br />`s3express-eun1-az3.eu-north-1.amazonaws.com`<br />`s3express-eun1-az3.dualstack.eu-north-1.amazonaws.com` |
| Israel (Tel Aviv) | `il-central-1` | `ilc1-az1` | `s3express-control.il-central-1.amazonaws.com`<br />`s3express-control.dualstack.il-central-1.amazonaws.com` | `s3express-ilc1-az1.il-central-1.amazonaws.com`<br />`s3express-ilc1-az1.dualstack.il-central-1.amazonaws.com` |
| Canada (Central) | `ca-central-1` | `cac1-az1` | `s3express-control.ca-central-1.amazonaws.com`<br />`s3express-control.dualstack.ca-central-1.amazonaws.com` | `s3express-cac1-az1.ca-central-1.amazonaws.com`<br />`s3express-cac1-az1.dualstack.ca-central-1.amazonaws.com` |
| South America (São Paulo) | `sa-east-1` | `sae1-az1` | `s3express-control.sa-east-1.amazonaws.com`<br />`s3express-control.dualstack.sa-east-1.amazonaws.com` | `s3express-sae1-az1.sa-east-1.amazonaws.com`<br />`s3express-sae1-az1.dualstack.sa-east-1.amazonaws.com` |
| Africa (Cape Town) | `af-south-1` | `afs1-az1` | `s3express-control.af-south-1.amazonaws.com`<br />`s3express-control.dualstack.af-south-1.amazonaws.com` | `s3express-afs1-az1.af-south-1.amazonaws.com`<br />`s3express-afs1-az1.dualstack.af-south-1.amazonaws.com` |

### Configuring VPC gateway endpoints

Use the following procedure to create a gateway endpoint that connects to Amazon S3 Express One Zone storage class objects and directory buckets.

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

After creating a gateway endpoint, you can use Regional API endpoints and Zonal API endpoints to access Amazon S3 Express One Zone storage class objects and directory buckets.

To learn more about gateway VPC endpoints, see [Gateway endpoints](https://docs.aws.amazon.com/vpc/latest/privatelink/gateway-endpoints.html) in the *AWS PrivateLink Guide*. For the data residency use cases, we recommend enabling access to your buckets only from your VPC using gateway VPC endpoints. When access is restricted to a VPC or a VPC endpoint, you can access the objects through the AWS Management Console, the REST API, AWS CLI, and AWS SDKs.

> [!NOTE]
> To restrict access to a VPC or a VPC endpoint using the AWS Management Console, you must use the AWS Management Console Private Access. For more information, see [AWS Management Console Private Access](https://docs.aws.amazon.com/awsconsolehelpdocs/latest/gsg/console-private-access.html) in the *AWS Management Console guide*AWS Management Console guide.

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-buckets-objects-HeadExamples.html

```bash
aws s3api head-bucket --bucket {{bucket-base-name}}--{{zone-id}}--x-s3 
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-bucket-az-networking.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-bucket-az-networking.md; retrieved 2026-12-24; guide Document history latest entry 2026-12-17)
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-buckets-objects-HeadExamples.html (retrieved 2026-12-24): the source page has no code, so a snippet from a related page of this skill is borrowed because it shows an AWS CLI command for `HeadBucket`, a Zonal endpoint API operation.

## Related

- [Networking for directory buckets](./s3-express-networking.md)
- [Regional and Zonal endpoints for directory buckets in an Availability Zone](./endpoint-directory-buckets-az.md)
- [S3 Express One Zone Availability Zones and Regions](./s3-express-endpoints.md)
- [Private connectivity from your VPC](./connectivity-lz-directory-buckets.md)
- [working-with-directory-buckets](./README.md)
