---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/inter-network-traffic-privacy.html
---

# Securing DynamoDB connections using VPC endpoints and IAM policies"

## Signature / Usage

Connections are protected both between Amazon DynamoDB and on-premises applications and between DynamoDB and other AWS resources within the same AWS Region.

### Required policy for endpoints

Amazon DynamoDB provides a [DescribeEndpoints](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_DescribeEndpoints.html) API that enables you to enumerate regional endpoint information. For requests to the public DynamoDB endpoints, the API responds regardless of the configured DynamoDB IAM policy, even if there is an explicit or implicit deny in the IAM or VPC endpoint policy. This is because DynamoDB intentionally skips authorization for the `DescribeEndpoints` API.

For requests from a VPC endpoint, both the IAM and Virtual Private Cloud (VPC) endpoint policies must authorize the `DescribeEndpoints` API call for the requesting Identity and Access Management (IAM) principal(s) using the IAM `dynamodb:DescribeEndpoints` action. Otherwise, access to the `DescribeEndpoints` API will be denied.

The following is an example of an endpoints policy.

#### JSON

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Principal": {
                "AWS": "arn:aws:iam::{{111122223333}}:root"
            },
            "Action": "dynamodb:DescribeEndpoints",
            "Resource": "*"
        }
    ]
}
```

### Traffic between service and on-premises clients and applications

You have two connectivity options between your private network and AWS:
- An AWS Site-to-Site VPN connection. For more information, see [What is AWS Site-to-Site VPN?](https://docs.aws.amazon.com/vpn/latest/s2svpn/VPC_VPN.html) in the *AWS Site-to-Site VPN User Guide*.
- An Direct Connect connection. For more information, see [What is Direct Connect?](https://docs.aws.amazon.com/directconnect/latest/UserGuide/Welcome.html) in the *Direct Connect User Guide*.

Access to DynamoDB over the network is through AWS published APIs. Clients must support Transport Layer Security (TLS) 1.2. We recommend TLS 1.3. Clients must also support cipher suites with Perfect Forward Secrecy (PFS), such as Ephemeral Diffie-Hellman (DHE) or Elliptic Curve Diffie-Hellman Ephemeral (ECDHE). Most modern systems such as Java 7 and later support these modes. Additionally, you must sign requests using an access key ID and a secret access key that are associated with an IAM principal, or you can use the [AWS Security Token Service (STS)](https://docs.aws.amazon.com/STS/latest/APIReference/Welcome.html) to generate temporary security credentials to sign requests.

### Traffic between AWS resources in the same Region

An Amazon Virtual Private Cloud (Amazon VPC) endpoint for DynamoDB is a logical entity within a VPC that allows connectivity only to DynamoDB. The Amazon VPC routes requests to DynamoDB and routes responses back to the VPC. For more information, see [VPC endpoints](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-endpoints.html) in the *Amazon VPC User Guide*. For example policies that you can use to control access from VPC endpoints, see [Using IAM policies to control access to DynamoDB](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-endpoints-ddb.html).

> [!NOTE]
> Amazon VPC gateway endpoints are not accessible through AWS Site-to-Site VPN or Direct Connect. For access from on-premises networks, use an interface endpoint; see [AWS PrivateLink for DynamoDB](./privatelink-interface-endpoints.md).

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/inter-network-traffic-privacy.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/inter-network-traffic-privacy.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- The page title is copied from the source, including its trailing double quote.
- Caution: the policy in this page uses `"Resource": "*"` (limited to the `dynamodb:DescribeEndpoints` action); the source gives it as an intentionally broad example. Narrow the `Resource`, `Principal` and `Action` values before you use it.
- Corrected from the official docs: the source says "Amazon VPC endpoints are not accessible through AWS Site-to-Site VPN or Direct Connect"; this restriction applies to gateway endpoints. Interface endpoints (AWS PrivateLink) can be reached over VPN or Direct Connect (see ./privatelink-interface-endpoints.md).

## Related

- [Infrastructure security in Amazon DynamoDB](./network-isolation.md)
- [AWS PrivateLink for DynamoDB](./privatelink-interface-endpoints.md)
- [security](./README.md)
