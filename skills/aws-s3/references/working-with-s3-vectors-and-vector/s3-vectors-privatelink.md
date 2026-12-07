---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-privatelink.html
---

# VPC endpoints for S3 Vectors

## Signature / Usage

To access S3 Vectors from your virtual private cloud (VPC), Amazon S3 supports interface VPC endpoints by using AWS PrivateLink (PrivateLink). PrivateLink provides private connectivity between your VPC and S3 Vectors without requiring an internet gateway or NAT device. Interface endpoints are represented by one ore more elastic network interfaces (ENIs) that are assigned private IP addresses from subnets in your VPC. Requests to S3 Vectors over interface endpoints stay on the AWS network.

You can also access interface endpoints in your VPC from on-premises applications through AWS Direct Connect or AWS Virtual Private Network (AWS VPN). For more information about how to connect your VPC with your on-premises network, see the *[AWS Direct Connect User Guide](https://docs.aws.amazon.com/directconnect/latest/UserGuide/Welcome.html)* and the *[AWS Site-to-Site VPN User Guide](https://docs.aws.amazon.com/vpn/latest/s2svpn/VPC_VPN.html)*. For general information about interface endpoints, see [Access an AWS service using an interface VPC endpoint](https://docs.aws.amazon.com/vpc/latest/privatelink/create-interface-endpoint.html) in the *AWS PrivateLink Guide*.

### Benefits of using PrivateLink with S3 Vectors

Using PrivateLink with S3 Vectors provides several security and operational benefits:
- **Enhanced security**: Traffic between your VPC and S3 Vectors remains within the AWS network and doesn't traverse the internet.
- **Simplified network architecture**: Access S3 Vectors without configuring internet gateways, NAT devices, or VPN connections.
- **Granular access control**: Use VPC endpoint policies to control which vector buckets and vector indexes can be accessed through the endpoint.
- **Compliance support**: Meet regulatory requirements that mandate private network connectivity for sensitive data.

### VPC endpoint DNS names and resolution

When you create a VPC endpoint, S3 Vectors generates two types of endpoint-specific DNS names: Regional and Zonal.

The Regional and Zonal DNS names of interface VPC endpoints for S3 Vectors are as follows:
- **Regional DNS name**: `vpce-{{1a2b3c4d-5e6f}}.s3vectors.{{region}}.vpce.amazonaws.com` - The regional VPC endpoint DNS name. Always resolve to private IP addresses.
- **Zonal DNS name**: `vpce-{{1a2b3c4d-5e6f}}-{{availability_zone_code}}.s3vectors.{{region}}.vpce.amazonaws.com` - Zone-specific VPC endpoint DNS names. Always resolve to private IP addresses.

You can also use the DNS name of the public endpoint `s3vectors.{{region}}.api.aws` as the private DNS name of the endpoint service if you have private DNS enabled for the VPC endpoint.

### IP addressing for interface endpoints

S3 Vectors regional, zonal, and private DNS endpoints support IPv4, IPv6, and dualstack IP types for AWS PrivateLink. For more information, see [IP address types](https://docs.aws.amazon.com/vpc/latest/privatelink/privatelink-access-aws-services.html#aws-service-ip-address-type) and [DNS record IP type for AWS services](https://docs.aws.amazon.com/vpc/latest/privatelink/privatelink-access-aws-services.html#aws-services-dns-record-ip-type) in the *AWS PrivateLink Guide*.

The following are some things you should know before trying to access S3 Vectors vector indexes and vector buckets over IPv6 in your VPC:
- The client you use to access vectors and your S3 Vectors client must both have dual-stack enabled.
- If your VPC security group doesn't have IPv6 set up, you'll need to configure a rule to allow IPv6 traffic. For more information, see [Step 3: Update your security group rules](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-migrate-ipv6-add.html#vpc-migrate-ipv6-sg-rules) in the *VPC User Guide* and [Configure security group rules](https://docs.aws.amazon.com/vpc/latest/userguide/working-with-security-group-rules.html) in the *VPC User Guide*.
- If your VPC doesn't have IPv6 CIDRs assigned, you will need to manually add an IPv6 CIDR block to your VPC. For more information, see [Add IPv6 support for your VPC](https://docs.aws.amazon.com/vpc/latest/privatelink/vpc-endpoints-access.html#vpc-endpoint-ipv6) in the *AWS PrivateLink Guide*.
- If you use IP address filtering IAM policies, they must be updated to handle IPv6 addresses. For more information about managing access permissions with IAM, see [Identity and Access management in S3 Vectors](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-access-management.html).

### Creating a VPC interface endpoint for S3 Vectors

You can create a VPC interface endpoint for S3 Vectors using the VPC console, AWS CLI, AWS SDKs, or AWS API.

#### Using the S3 console

1. Open the VPC console at [https://console.aws.amazon.com/vpc/](https://console.aws.amazon.com/vpc/).

1. In the navigation pane, choose **Endpoints**.

1. Choose **Create endpoint**.

1. For **Service category**, choose **AWS services**.

1. For **Services**, search for `s3vectors` and select `com.amazonaws.{{region}}.s3vectors`.

1. For **VPC**, select the VPC where you want to create the endpoint.

1. (Optional) Under **Additional settings**, for **Enable DNS name**, choose whether to enable the private DNS feature. When enabled, requests that use the public service endpoint (`s3vectors.{{region}}.api.aws`), such as requests made through AWS SDKs, resolve to your VPC endpoint instead of the public endpoint.

1. For **Subnets**, select the subnets where you want to create the endpoint network interfaces.

1. For **IP address type**, choose the IP address type for the endpoint:
   - **IPv4**: Assign IPv4 addresses to the endpoint network interfaces. This option is supported only if all selected subnets have IPv4 address ranges.
   - **IPv6**: Assign IPv6 addresses to the endpoint network interfaces. This option is supported only if all selected subnets are IPv6 only subnets.
   - **Dualstack**: Assign both IPv4 and IPv6 addresses to the endpoint network interfaces. This option is supported only if all selected subnets have both IPv4 and IPv6 address ranges.

1. For **Security groups**, select the security groups to associate with the endpoint network interfaces.

1. (Optional) For **Policy**, you can attach a VPC endpoint policy to control access to S3 Vectors through the endpoint. To allow all operations by all principals on all S3 Vectors resources over the interface endpoint, choose **Full access**. To restrict access, choose **Custom** and enter a policy. For more information, see [Control access to VPC endpoints using endpoint policies](https://docs.aws.amazon.com/vpc/latest/privatelink/vpc-endpoints-access.html) in the AWS PrivateLink Guide. If you don't attach a policy, the default policy allows full access.

1. Choose **Create endpoint**.

#### Using the AWS CLI

To create a new VPC endpoint that returns both IPv4 and IPv6 for S3 Vectors, use the following example CLI command. For more information, see [create-vpc-endpoint](https://docs.aws.amazon.com/cli/latest/reference/ec2/create-vpc-endpoint.html).

```bash
aws ec2 create-vpc-endpoint \
    --vpc-id {{vpc-12345678}} \
    --service-name com.amazonaws.{{region}}.s3vectors \
    --vpc-endpoint-type Interface \
    --subnet-ids {{subnet-12345678}} {{subnet-87654321}} \
    --security-group-ids {{sg-12345678}} \
    --ip-address-type dualstack \
    --private-dns-enabled
```

The `--private-dns-enabled` parameter enables the private DNS feature. When enabled, requests to `s3vectors.{{region}}.api.aws` will route through your VPC endpoint.

For more information about creating VPC endpoints, see [Create a VPC endpoint](https://docs.aws.amazon.com/vpc/latest/privatelink/create-interface-endpoint.html#create-interface-endpoint-aws) in the *VPC User Guide*.

### VPC endpoint policies for S3 Vectors

Similar to resource-based policies, you can attach an endpoint policy to your VPC endpoint to control access to vector indexes and vector buckets. For more information about the endpoint policies, see [Control access to VPC endpoints using endpoint policies](https://docs.aws.amazon.com/vpc/latest/privatelink/vpc-endpoints-access.html) in the AWS PrivateLink Guide.

#### Example VPC endpoint policies

The following example VPC endpoint policy allows access to all S3 Vectors operations for all principals:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Principal": "*",
      "Action": [
        "s3vectors:*"
      ],
      "Resource": "*"
    }
  ]
}
```

The following example VPC endpoint policy restricts access to a specific vector bucket:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Principal": "*",
      "Action": [
        "s3vectors:GetVectorBucket",
        "s3vectors:ListIndexes",
        "s3vectors:GetIndex",
        "s3vectors:QueryVectors",
        "s3vectors:GetVectors"
      ],
      "Resource": [
        "arn:aws:s3vectors:{{us-west-2}}:{{111122223333}}:bucket/{{amzn-s3-demo-vector-bucket}}",
        "arn:aws:s3vectors:{{us-west-2}}:{{111122223333}}:bucket/{{amzn-s3-demo-vector-bucket}}/*"
      ]
    }
  ]
}
```

The following example VPC endpoint policy allows access only during business hours using the `aws:CurrentTime` condition key:

Adapted (not in the official docs): the official example used time-of-day values (`08:00Z` / `18:00Z`), which are not valid date/time values for `aws:CurrentTime`; replaced with full date-time values. This restricts access to one specific window, not a daily recurring one.

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Principal": "*",
      "Action": "s3vectors:*",
      "Resource": "*",
      "Condition": {
        "DateGreaterThan": {
          "aws:CurrentTime": "2026-01-01T08:00:00Z"
        },
        "DateLessThan": {
          "aws:CurrentTime": "2026-01-01T18:00:00Z"
        }
      }
    }
  ]
}
```

### Configuring S3 Vectors clients for VPC endpoints

When using VPC endpoints with S3 Vectors, you can configure your S3 Vectors clients to use either the service DNS name or the VPC endpoint DNS name.

#### Using the AWS SDKs

##### SDK for Python (Boto3)

The following example shows how to configure the S3 Vectors client in SDK for Python (Boto3) to use a VPC endpoint:

```Python
import boto3

# Using service DNS name (requires private DNS feature enabled on VPC endpoint)
s3vectors_client = boto3.client(
    's3vectors',
    region_name='us-west-2',
    endpoint_url='https://s3vectors.us-west-2.api.aws'
)

# Using VPC endpoint DNS name
s3vectors_client = boto3.client(
    's3vectors',
    region_name='us-west-2',
    endpoint_url='https://vpce-12345678.s3vectors.us-west-2.vpce.amazonaws.com'
)
```

### Troubleshooting VPC endpoints

If you're experiencing issues with your interface VPC endpoint, consider the following troubleshooting steps:
- **DNS resolution**: Verify that DNS queries for the endpoint resolve to private IP addresses within your VPC CIDR range when using private DNS.
- **Security groups**: Ensure that the security group associated with the VPC endpoint allows inbound HTTPS traffic (port 443) from your VPC resources.
- **Route tables**: Verify that your subnet route tables don't have conflicting routes that might redirect traffic away from the VPC endpoint.
- **VPC endpoint policy**: Check that your VPC endpoint policy allows the necessary S3 Vectors actions and resources.
- **Client configuration**: If the private DNS feature is disabled, configure your S3 Vectors client to use the VPC endpoint DNS name instead of the service DNS name.

### Monitoring VPC endpoint usage

You can monitor your S3 Vectors VPC endpoint usage through CloudTrail [NetworkActivity](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/logging-network-events-with-cloudtrail.html) events logs.

For more information about S3 Vectors logging, see [Logging with AWS CloudTrail for S3 Vectors](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-logging.html).

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-privatelink.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-privatelink.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Corrected from the official docs: `DateGreaterThan` / `DateLessThan` on `aws:CurrentTime` compare full date-time values, so the official time-of-day example cannot express a recurring daily business-hours limit; the example now shows a single specific window.
- The endpoint policy examples use `"Principal": "*"`, and the first and the business-hours examples use `"Resource": "*"` (the first also uses `s3vectors:*`); they are intentionally broad as in the source and must be narrowed for real use.

## Related

- [working-with-s3-vectors-and-vector](./README.md)
- [Tutorial: Getting started with S3 Vectors](./s3-vectors-getting-started.md)
- [Vector buckets](./s3-vectors-buckets.md)
- [Creating a vector bucket](./s3-vectors-buckets-create.md)
- [Listing vector buckets](./s3-vectors-buckets-list.md)
- [Viewing vector bucket attributes](./s3-vectors-buckets-details.md)
- [Deleting an empty vector bucket](./s3-vectors-buckets-delete.md)
- [Managing vector bucket policies](./s3-vectors-bucket-policy.md)
- [Using tags with S3 vector buckets](./s3-vectors-tags.md)
- [Creating vector buckets with tags](./creating-vector-buckets-with-tags.md)
- [Adding a tag to a vector bucket](./adding-tag-vector-bucket.md)
- [Viewing vector bucket tags](./viewing-vector-bucket-tags.md)
- [Deleting a tag from a vector bucket](./deleting-tag-vector-bucket.md)
- [Vector indexes](./s3-vectors-indexes.md)
- [Creating a vector index in a vector bucket](./s3-vectors-create-index.md)
- [Changing a vector index's mode](./s3-vectors-index-mode.md)
- [Listing vector indexes](./s3-vectors-index-list.md)
- [Deleting a vector index](./s3-vectors-index-delete.md)
- [Using tags with S3 vector indexes](./vector-index-tagging.md)
- [Creating vector indexes with tags](./creating-vector-indexes-with-tags.md)
- [Adding a tag to a vector index](./adding-tag-vector-index.md)
- [Viewing vector index tags](./viewing-vector-index-tags.md)
- [Deleting a tag from a vector index](./deleting-tag-vector-index.md)
- [Vectors](./s3-vectors-vectors.md)
- [Inserting vectors into a vector index](./s3-vectors-index-create.md)
- [Listing vectors](./s3-vectors-list.md)
- [Querying vectors](./s3-vectors-query.md)
- [Deleting vectors from a vector index](./s3-vectors-delete.md)
- [Metadata filtering](./s3-vectors-metadata-filtering.md)
- [Hybrid search with Amazon S3 Vectors](./s3-vectors-hybrid-search.md)
- [Configuring full-text search](./s3-vectors-configuring-full-text-search.md)
- [Adding full-text searchable content to your vectors](./s3-vectors-ingesting-full-text-data.md)
- [Querying with full-text and vector search](./s3-vectors-querying-full-text-and-vector-search.md)
- [Limitations and restrictions](./s3-vectors-limitations.md)
- [S3 Vectors best practices](./s3-vectors-best-practices.md)
- [Using S3 Vectors with other AWS services](./s3-vectors-integration.md)
- [Using S3 Vectors with OpenSearch Service](./s3-vectors-opensearch.md)
- [Using S3 Vectors with Amazon Bedrock Knowledge Bases](./s3-vectors-bedrock-kb.md)
- [AWS Regions, endpoints, and quotas for S3 Vectors](./s3-vectors-regions-quotas.md)
- [Identity and Access management in S3 Vectors](./s3-vectors-access-management.md)
- [S3 Vectors identity-based policy examples](./s3-vectors-iam-policies.md)
- [S3 Vectors resource-based policy examples](./s3-vectors-resource-based-policies.md)
- [Data protection and encryption in S3 Vectors](./s3-vectors-data-encryption.md)
- [Setting encryption in S3 Vectors](./s3-vectors-sectting-encryption.md)
- [Viewing encryption configuration in S3 Vectors](./s3-vectors-viewing-encryption.md)
- [Logging with AWS CloudTrail for S3 Vectors](./s3-vectors-logging.md)
- [CloudTrail log file example for S3 Vectors](./s3-vectors-cloudtrail-log-example.md)
