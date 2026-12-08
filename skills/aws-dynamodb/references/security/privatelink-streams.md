---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/privatelink-streams.html
---

# AWS PrivateLink for DynamoDB Streams

## Signature / Usage

With AWS PrivateLink for Amazon DynamoDB Streams, you can provision interface Amazon VPC endpoints (interface endpoints) in your virtual private cloud (Amazon VPC). These endpoints are directly accessible from applications that are on premises over VPN and Direct Connect, or in a different AWS Region over Amazon VPC peering. Using AWS PrivateLink and interface endpoints, you can simplify private network connectivity from your applications to DynamoDB Streams.

Applications in your Amazon VPC do not need public IP addresses to communicate with DynamoDB Streams using Amazon VPC interface endpoints for DynamoDB Streams operations. Interface endpoints are represented by one or more elastic network interfaces (ENIs) that are assigned private IP addresses from subnets in your Amazon VPC. Requests to DynamoDB Streams over interface endpoints stay on the Amazon network. You can also access interface endpoints in your Amazon VPC from on-premises applications through Direct Connect or AWS Virtual Private Network (AWS VPN). For more information about how to connect your AWS Virtual Private Network with your on-premises network, see the [*Direct Connect User Guide*](https://docs.aws.amazon.com/directconnect/latest/UserGuide/Welcome.html) and the [*AWS Site-to-Site VPN User Guide*](https://docs.aws.amazon.com/vpn/latest/s2svpn/VPC_VPN.html).

For general information about interface endpoints, see [Interface Amazon VPC endpoints](https://docs.aws.amazon.com/vpc/latest/privatelink/create-interface-endpoint.html) (AWS PrivateLink).

> [!NOTE]
> Only interface endpoints are supported for DynamoDB Streams. Gateway endpoints are not supported.

### Considerations when using AWS PrivateLink for Amazon DynamoDB Streams

Amazon VPC considerations apply to AWS PrivateLink for Amazon DynamoDB Streams. For more information, see [interface endpoint considerations](https://docs.aws.amazon.com/vpc/latest/privatelink/create-interface-endpoint.html) and [AWS PrivateLink quotas](https://docs.aws.amazon.com/vpc/latest/privatelink/vpc-limits-endpoints.html). The following restrictions apply.

AWS PrivateLink for Amazon DynamoDB Streams doesn't support the following:
- Transport Layer Security (TLS) 1.1
- Private and Hybrid Domain Name System (DNS) services

> [!IMPORTANT]
> Do not create private hosted zones to override DynamoDB Streams endpoint DNS names to route traffic to your interface endpoints. DynamoDB DNS configurations might change over time and custom DNS overrides can cause requests to unexpectedly route over public IP addresses instead of your interface endpoints.
> To access DynamoDB Streams through AWS PrivateLink, configure your clients to use the Amazon VPC endpoint URL directly (for example, `https://vpce-1a2b3c4d-5e6f.streams.dynamodb.{{region}}.vpce.amazonaws.com`).

> [!NOTE]
> Network connectivity timeouts to AWS PrivateLink endpoints are not within the scope of DynamoDB Streams error responses and need to be appropriately handled by your applications connecting to the AWS PrivateLink endpoints.

### Creating an Amazon VPC endpoint

To create an Amazon VPC interface endpoint, see [Create an Amazon VPC endpoint](https://docs.aws.amazon.com/vpc/latest/privatelink/create-interface-endpoint.html#create-interface-endpoint-aws) in the *AWS PrivateLink Guide*.

### Accessing Amazon DynamoDB Streams interface endpoints

When you create an interface endpoint, DynamoDB generates two types of endpoint-specific, DynamoDB Streams DNS names: *Regional* and *Zonal*.
- A *Regional* DNS name includes a unique Amazon VPC endpoint ID, a service identifier, the AWS Region, and `vpce.amazonaws.com` in its name. For example, for Amazon VPC endpoint ID `{{vpce-1a2b3c4d}}`, the DNS name generated might be similar to `{{vpce-1a2b3c4d-5e6f}}.streams.dynamodb.us-east-1.vpce.amazonaws.com`.
- A *Zonal* DNS name includes the Availability Zone—for example, `{{vpce-1a2b3c4d-5e6f}}-us-east-1a.streams.dynamodb.us-east-1.vpce.amazonaws.com`. You might use this option if your architecture isolates Availability Zones. For example, you could use it for fault containment or to reduce Regional data transfer costs.

### Accessing DynamoDB Streams API operations from DynamoDB Streams interface endpoints

You can use the AWS CLI or AWS SDKs to access DynamoDB Streams API operations through DynamoDB Streams interface endpoints.

#### AWS CLI examples

To access DynamoDB Streams or API operations through DynamoDB Streams interface endpoints in AWS CLI commands, use the `--region` and `--endpoint-url` parameters.

**Example: Create a VPC endpoint**

```
aws ec2 create-vpc-endpoint \
--region us-east-1 \
--service-name com.amazonaws.us-east-1.dynamodb-streams \
--vpc-id client-vpc-id \
--subnet-ids client-subnet-id \
--vpc-endpoint-type Interface \
--security-group-ids client-sg-id
```

**Example: Modify a VPC endpoint**

Adapted (not in the official docs): the `#` comments that followed the `\` line continuations were moved to their own lines, because a comment after a line-continuation backslash splits the command.

```
# --policy-document and --add-security-group-ids are example optional parameters
# any additional parameters needed, see Privatelink documentation for more details
aws ec2 modify-vpc-endpoint \
--region us-east-1 \
--vpc-endpoint-id client-vpc-endpoint-id \
--policy-document policy-document \
--add-security-group-ids security-group-ids
```

**Example: List streams using an endpoint URL**

In the following example, replace the Region `us-east-1` and the DNS name of the VPC endpoint ID `vpce-1a2b3c4d-5e6f.streams.dynamodb.us-east-1.vpce.amazonaws.com` with your own information.

```
aws dynamodbstreams --region us-east-1 --endpoint-url https://vpce-1a2b3c4d-5e6f.streams.dynamodb.us-east-1.vpce.amazonaws.com list-streams
```

### AWS SDK examples

To access Amazon DynamoDB Streams API operations through DynamoDB Streams interface endpoints when using the AWS SDKs, update your SDKs to the latest version. Then, configure your clients to use an endpoint URL for DynamoDB Streams API operation through DynamoDB Streams interface endpoints.

#### SDK for Python (Boto3)

**Example: Use an endpoint URL to access a DynamoDB stream**
In the following example, replace the Region `us-east-1` and VPC endpoint ID `https://vpce-1a2b3c4d-5e6f.streams.dynamodb.us-east-1.vpce.amazonaws.com` with your own information.

```python
ddb_streams_client = session.client(
service_name='dynamodbstreams',
region_name='us-east-1',
endpoint_url='https://vpce-1a2b3c4d-5e6f.streams.dynamodb.us-east-1.vpce.amazonaws.com'
)
```

### Creating an Amazon VPC endpoint policy for DynamoDB Streams

You can attach an endpoint policy to your Amazon VPC endpoint that controls access to DynamoDB Streams. The policy specifies the following information:
- The AWS Identity and Access Management (IAM) principal that can perform actions
- The actions that can be performed
- The resources on which actions can be performed

#### Example: Restricting access to a specific stream from an Amazon VPC endpoint

You can create an endpoint policy that restricts access to only specific DynamoDB Streams. This type of policy is useful if you have other AWS services in your Amazon VPC that use DynamoDB Streams. The following stream policy restricts access to only the stream `{{2025-02-20T11:22:33.444}}` attached to `{{DOC-EXAMPLE-TABLE}}`. To use this endpoint policy, replace `{{DOC-EXAMPLE-TABLE}}` with the name of your table and `{{2025-02-20T11:22:33.444}}` with the stream label.

##### JSON

```json
{
"Version":"2012-10-17",
  "Id": "Policy1216114807515",
  "Statement": [
    { "Sid": "Access-to-specific-stream-only",
      "Principal": "*",
      "Action": [
        "dynamodb:DescribeStream",
        "dynamodb:GetRecords"
      ],
      "Effect": "Allow",
      "Resource": ["arn:aws:dynamodb:{{us-east-1}}:{{111122223333}}:table/{{table-name}}/stream/{{2025-02-20T11:22:33.444}}"]
    }
  ]
}
```

> [!NOTE]
> Gateway endpoints aren't supported in DynamoDB Streams.

### Using DynamoDB endpoints with AWS Management Console Private Access

You must set up DNS configuration for DynamoDB and DynamoDB Streams when using VPC endpoints with the [DynamoDB console](https://console.aws.amazon.com/dynamodb) in [AWS Management Console Private Access](https://docs.aws.amazon.com/awsconsolehelpdocs/latest/gsg/console-private-access.html).

To configure DynamoDB to be accessible in AWS Management Console Private Access, you must create the following two VPC endpoints:
- `com.amazonaws.<region>.dynamodb`
- `com.amazonaws.<region>.dynamodb-streams`

When you create the VPC endpoints, navitage to the Route53 console and create a private hosted zone for DynamoDB using the regional endpoint `dynamodb.us-east-1.amazonaws.com`.

Create the following two alias records in the private hosted zone:
- `dynamodb.<region>.amazonaws.com` that routes traffic to the VPC endpoint `com.amazonaws.<region>.dynamodb`.
- `streams.dynamodb.<region>.amazonaws.com` that routes traffic to the VPC endpoint `com.amazonaws.<region>.dynamodb-streams`.

Adapted (not in the official docs): the two records cannot live in one hosted zone, because a record must be inside its zone's domain. Create two private hosted zones, `dynamodb.<region>.amazonaws.com` with the first alias record and `streams.dynamodb.<region>.amazonaws.com` with the second. Do not use a zone named `<region>.amazonaws.com`, which would override every AWS endpoint in the Region. The caution against private hosted zones that override DynamoDB endpoint DNS names applies to application traffic through endpoint-specific DNS names; these zones are the configuration the source requires only for AWS Management Console Private Access, so associate them only with the VPCs used for it.

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/privatelink-streams.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/privatelink-streams.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Dropped languages: SDK for Java 1.x, SDK for Java 2.x (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- The figures that the text refers to are not reproduced.
- Caution: the policy in this page uses `"Principal": "*"` in the endpoint policy example (limited to `dynamodb:DescribeStream` and `dynamodb:GetRecords` on one stream); the source gives it as an intentionally broad example. Narrow the `Resource`, `Principal` and `Action` values before you use it.
- Corrected from the official docs: the source writes `—endpoint` (an em dash) in the "List streams using an endpoint URL" example; the AWS CLI option is `--endpoint-url` (as the text of the same section says), so the example uses `--endpoint-url`.
- Mechanical change (MD039): spaces inside link text such as `[ text]` were removed; the wording is unchanged.
- Adapted from the official docs: in the "Modify a VPC endpoint" example the source puts `#` comments after the `\` line continuations, which splits the command in a shell; the comments are on their own lines before the command.
- Corrected from the official docs: the Console Private Access steps create a hosted zone for `dynamodb.us-east-1.amazonaws.com` and then two alias records, one of which (`streams.dynamodb.<region>.amazonaws.com`) is outside that zone and cannot be created there; see the Adapted line in that section.

## Related

- [AWS PrivateLink for DynamoDB](./privatelink-interface-endpoints.md)
- [Using AWS PrivateLink for DynamoDB Accelerator (DAX)](./dax-private-link.md)
- [Infrastructure security in Amazon DynamoDB](./network-isolation.md)
- [security](./README.md)
