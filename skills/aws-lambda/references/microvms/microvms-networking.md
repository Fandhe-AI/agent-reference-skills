---
source: https://docs.aws.amazon.com/lambda/latest/dg/microvms-networking.html
---

# Networking

## Signature / Usage

You configure network access for your AWS Lambda MicroVMs by associating Network Connector resources with your MicroVM at run time. Network connectors are specified when you call `run-microvm` and cannot be changed while a MicroVM is running.

### Overview

Each MicroVM can have independent ingress (inbound) and egress (outbound) network configurations:
- **Ingress network connectors** enable inbound connectivity. Clients connect to a service-managed HTTPS endpoint, and Lambda forwards traffic to ports you configure within the MicroVM. Ingress connectors are AWS managed – you reference them by ARN when running a MicroVM.
- **Egress network connectors** enable outbound traffic. By default, MicroVMs have public internet access. You can create a customer-managed VPC egress connector to route outbound traffic through your VPC instead.

A single connector can be reused across many MicroVMs – this is the intended usage pattern.

### Inbound connectivity

Each Lambda MicroVM is reachable at a unique HTTPS endpoint URL, assigned when you call `run-microvm`. Clients send requests to this endpoint over HTTPS. Lambda routes each request to a port inside your MicroVM, where your application receives it.

By default, requests received at the endpoint are routed to port 8080 inside the MicroVM. To route to a different port, see [Port routing](https://docs.aws.amazon.com/lambda/latest/dg/microvms-networking.html#microvms-networking-port-routing).

The following protocols are supported on the inbound endpoint:
- HTTP/1.1
- HTTP/2
- WebSockets
- gRPC
- Server-Sent Events (SSE)

> [!NOTE]
> Traffic between your client and the MicroVM endpoint is always encrypted with TLS. Your application can serve requests over either HTTP or HTTPS internally.

#### Ingress connectors

Ingress connectors control which inbound connectivity features a MicroVM uses. You specify connectors when calling `run-microvm` using the `--ingress-network-connectors` parameter.

The following table describes the available ingress connectors.

| Connector | Description |
| --- | --- |
| HTTP\_INGRESS | With HTTP\_INGRESS, you can send authenticated HTTP traffic to the MicroVM through its dedicated HTTPS endpoint. You generate authentication tokens using create-microvm-auth-token and scope them to specific ports with the allowedPorts parameter. |
| SHELL\_INGRESS | With SHELL\_INGRESS, you can access the MicroVM through a shell. You generate shell authentication tokens using create-microvm-shell-auth-token. Shell access is intended for development and troubleshooting. Don't attach SHELL\_INGRESS to production MicroVMs. |
| NO\_INGRESS | With NO\_INGRESS, the MicroVM has no inbound connectivity. Specify NO\_INGRESS when you don't need inbound connectivity to your MicroVM. Lambda calls your MicroVM's lifecycle hooks, so they continue to function when you use NO\_INGRESS. |

You can combine some connectors, such as `HTTP_INGRESS` and `SHELL_INGRESS`, to get additional ingress connectivity capabilities.

#### Port routing

Lambda selects the target port inside your MicroVM using the following order of priority:

1. **`X-aws-proxy-port` header** – For standard HTTP requests, include this header with the target port number.

1. **WebSocket subprotocol** – If your WebSocket client can't set custom headers, specify the target port as a subprotocol named `lambda-microvms.port.{{N}}`, where {{N}} is the port number. You provide subprotocols when you open the WebSocket connection. For an example, see [Protocols](https://docs.aws.amazon.com/lambda/latest/dg/microvms-launching.html#microvms-launching-websocket).

1. **Default (8080)** – If neither is specified, requests route to port 8080.

> [!IMPORTANT]
> The target port must be within the `allowedPorts` defined in the authentication token. Requests to unauthorized ports receive a 403 Forbidden response.

#### Authentication

All requests to a MicroVM endpoint require a valid authentication token in the `X-aws-proxy-auth` header. You generate tokens using `create-microvm-auth-token`. Each token is an encrypted JWE (JSON Web Encryption) string scoped to:
- A specific MicroVM (identified by ID).
- A set of allowed ports (single port, range, or all ports).
- An expiration time (configured at token creation).

> [!NOTE]
> Lambda routes inbound requests based on their port and does not filter them by URL path. For this reason, a caller that holds a valid authentication token to the port used for lifecycle hooks can send requests to the URL paths for lifecycle hooks (for example, path `/aws/lambda-microvms/runtime/v1/run` on port 9000). During development, you can invoke hooks directly to validate and troubleshoot your application's behavior. For production workloads, we recommend that you host hooks on a dedicated port. You can then scope the tokens you issue to callers using the `allowedPorts` field.

The following example creates a token and uses it to send an authenticated request:

```bash
aws lambda-microvms create-microvm-auth-token \
  --microvm-identifier {{microvm-id}} \
  --expiration-in-minutes 30 \
  --allowed-ports '[{"port":8080}]'
```

```bash
curl 'https://{{microvm-endpoint}}' \
  -H 'X-aws-proxy-auth: {{TOKEN}}' \
  -H 'X-aws-proxy-port: 8080'
```

For a complete walkthrough of creating tokens and connecting to a MicroVM, including WebSocket connections, see [Connecting to a MicroVM](https://docs.aws.amazon.com/lambda/latest/dg/microvms-launching.html#microvms-launching-connecting).

#### Error responses

The following HTTP status codes are returned by the MicroVM endpoint when it cannot process or deliver a request to your application. These responses come from the endpoint, not from your application.

| Code | Status | Cause and resolution |
| --- | --- | --- |
| 400 | Bad Request | Malformed request, or an invalid port header or WebSocket subprotocol. Verify the format. |
| 403 | Forbidden | Missing, expired, or invalid token; or the requested port is not in the token's allowedPorts. Generate a new token, or use an allowed port. |
| 429 | Too Many Requests | Rate limit exceeded (account-level or per-MicroVM). Retry with exponential backoff. |
| 500 | Internal Server Error | An internal error occurred. Retry the request. |
| 502 | Bad Gateway | Application not responding, or auto-resume did not succeed within the maximum number of retry attempts. See [Auto-resume](https://docs.aws.amazon.com/lambda/latest/dg/microvms-launching.html#microvms-launching-auto-resume). |

#### Request headers

The `X-aws-proxy-*` header namespace is reserved by Lambda for request metadata, such as the authentication token (`X-aws-proxy-auth`) and target port (`X-aws-proxy-port`). Lambda removes `X-aws-proxy-*` headers before forwarding the request to your application.

#### Request/response bandwidth

Each Lambda MicroVM has an ingress bandwidth that scales with its peak vCPU size at 2 MB/s per vCPU, with a burst allowance of 10 MB per vCPU. This bandwidth applies to all traffic through the MicroVM endpoint, both inbound requests and outbound responses.

| MicroVM size (baseline) | Peak vCPU | Sustained bandwidth | Burst allowance |
| --- | --- | --- | --- |
| 0.5 GB, 0.25 vCPU | 1 vCPU | 2 MB/s | 10 MB |
| 1 GB, 0.5 vCPU | 2 vCPU | 4 MB/s | 20 MB |
| 2 GB, 1 vCPU | 4 vCPU | 8 MB/s | 40 MB |
| 4 GB, 2 vCPU | 8 vCPU | 16 MB/s | 80 MB |
| 8 GB, 4 vCPU | 16 vCPU | 32 MB/s | 160 MB |

If you experience increased request latency due to network saturation, either reduce your request concurrency or payload size, or select a larger MicroVM size to increase the available bandwidth.

#### HTTP/2 support

Lambda MicroVMs supports HTTP/2 on the inbound endpoint. Lambda negotiates the protocol through ALPN (Application-Layer Protocol Negotiation) during the TLS handshake, preferring HTTP/2 and falling back to HTTP/1.1. An HTTP/2-capable client uses it automatically.

To use HTTP/2 between the endpoint and your application inside the MicroVM:
- **Your application serves TLS** – Lambda negotiates HTTP/2 with your application through ALPN, falling back to HTTP/1.1 if HTTP/2 isn't supported.
- **Your application serves plaintext HTTP** – Include the `X-aws-proxy-force-h2: true` header in your request to use HTTP/2 on the connection to your application.

### Outbound connectivity

By default, Lambda MicroVMs have public internet access on the egress path. To connect MicroVMs with resources in your private VPCs – such as RDS, ElastiCache, internal APIs, and on-premises systems through Direct Connect or VPN – create a Lambda Network Connector with your VPC configuration.

When using VPC egress, outbound traffic is subject to security group rules and network ACLs governing traffic in your VPC. To reach the public internet from a VPC egress connector, route traffic through your VPC's existing internet path, such as a NAT gateway. Alternatively, you can use service-managed Elastic IP addresses on your connector to reach the internet from public subnets without having to set up a NAT gateway. For more information, see [Using Elastic IP addresses for outbound traffic](https://docs.aws.amazon.com/lambda/latest/dg/microvms-networking.html#microvms-networking-connectors-elastic-ip). You can also allocate the connector's Elastic IP addresses from IP address pools that you manage. For more information, see [Allocating Elastic IP addresses with IPAM](https://docs.aws.amazon.com/lambda/latest/dg/microvms-networking.html#microvms-networking-connectors-ipam).

### Working with egress network connectors

Egress network connectors route outbound traffic from your MicroVM through your VPC. You create a connector once, then reference it by ARN when starting MicroVMs through the `run-microvm` command.

#### Prerequisites

Before creating a network connector, you need an IAM role that allows Lambda to create elastic network interfaces (ENIs) in your VPC. The role requires the following permissions:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "CreateENI",
      "Effect": "Allow",
      "Action": "ec2:CreateNetworkInterface",
      "Resource": [
        "arn:aws:ec2:*:*:network-interface/*",
        "arn:aws:ec2:*:*:subnet/*",
        "arn:aws:ec2:*:*:security-group/*"
      ]
    },
    {
      "Sid": "TagENI",
      "Effect": "Allow",
      "Action": "ec2:CreateTags",
      "Resource": "arn:aws:ec2:*:*:network-interface/*",
      "Condition": {
        "StringEquals": {
          "ec2:ManagedResourceOperator": "network-connectors.lambda.amazonaws.com"
        }
      }
    }
  ]
}
```

If the connector uses service-managed Elastic IP addresses, the role also requires the following additional permissions. Add these statements to the policy's `Statement` array. The second statement lets the role associate only the addresses that Lambda tags with a connector ID, and the third limits the network interface permissions to the connector's own network interfaces.

```json
{
  "Sid": "AllocateEIP",
  "Effect": "Allow",
  "Action": "ec2:AllocateAddress",
  "Resource": "arn:aws:ec2:*:*:elastic-ip/*"
},
{
  "Sid": "AssociateConnectorEIP",
  "Effect": "Allow",
  "Action": "ec2:AssociateAddress",
  "Resource": "arn:aws:ec2:*:*:elastic-ip/*",
  "Condition": {
    "StringLike": {
      "aws:ResourceTag/aws:lambda:networkConnectorId": "nc-*"
    }
  }
},
{
  "Sid": "ManageEIPOnConnectorENI",
  "Effect": "Allow",
  "Action": [
    "ec2:AllocateAddress",
    "ec2:AssociateAddress"
  ],
  "Resource": "arn:aws:ec2:*:*:network-interface/*",
  "Condition": {
    "StringEquals": {
      "ec2:ManagedResourceOperator": "network-connectors.lambda.amazonaws.com"
    }
  }
}
```

#### Creating a network connector

Create a connector by specifying your VPC subnets, security groups, and network protocol (`IPv4` or `DualStack`):

```bash
aws lambda-core create-network-connector \
  --name my-connector \
  --configuration '{
    "VpcEgressConfiguration": {
      "SubnetIds": ["{{subnet-xxx}}"],
      "SecurityGroupIds": ["{{sg-xxx}}"],
      "NetworkProtocol": "IPv4",
      "AssociatedComputeResourceTypes": ["MicroVm"]
    }
  }' \
  --operator-role arn:aws:iam::{{123456789012}}:role/NetworkConnectorOperatorRole
```

#### Using Elastic IP addresses for outbound traffic

To give MicroVM traffic a public `IPv4` source address through an Elastic IP address, set `ElasticIpConfiguration` in `VpcEgressConfiguration` with `Type` set to `ServiceManaged`. You get a service-managed Elastic IP address in your account for each connector network interface, associated with that interface. Each address stays the same for the life of its network interface, and Lambda releases it when it deletes the network interface. Lambda assigns Elastic IP addresses only when `Type` is `ServiceManaged`.

Lambda manages these addresses for you. They appear in Amazon EC2 `DescribeAddresses` output and on the Elastic IP addresses page of the Amazon EC2 console with `ServiceManaged` set to `lambda-network-connector`. Each address is tagged with `aws:lambda:networkConnectorName` and `aws:lambda:networkConnectorId`, so you can find the addresses of a specific connector. The addresses don't count toward your account's Elastic IP address quota, and you can't modify or release them.

To use service-managed Elastic IP addresses, you must meet the following requirements:
- The VPC of the connector subnets must have an internet gateway attached, or the connector will fail with `InternetGatewayNotAttached`. For traffic to reach the internet through the Elastic IP addresses, the connector subnets also need a route to the internet gateway.
- The operator role must allow `ec2:AllocateAddress` and `ec2:AssociateAddress`. For more information, see [Prerequisites](https://docs.aws.amazon.com/lambda/latest/dg/microvms-networking.html#microvms-networking-connectors-prereqs).
- If VPC Block Public Access is turned on for your account in the connector's Region, the connector subnets must have a bidirectional exclusion. Without one, the connector still creates successfully, but outbound connections through its Elastic IP addresses time out. An egress-only exclusion isn't enough: it allows outbound traffic only through NAT gateways and egress-only internet gateways, and the connector's Elastic IP addresses send traffic directly through the internet gateway.

  A bidirectional exclusion also allows inbound internet traffic to other resources in the excluded subnets, so use subnets dedicated to the connector. For more information, see [Create and delete exclusions](https://docs.aws.amazon.com/vpc/latest/userguide/security-vpc-bpa-basics.html#security-vpc-bpa-exclusions) in the *Amazon VPC User Guide*.

The following AWS CLI command creates a connector with service-managed Elastic IP addresses. Replace the subnet ID, security group ID, and account ID with your own values.

```bash
aws lambda-core create-network-connector \
  --name my-connector \
  --configuration '{
    "VpcEgressConfiguration": {
      "SubnetIds": ["{{subnet-0ab1c2d3e4f5a6b78}}"],
      "SecurityGroupIds": ["{{sg-0123456789abcdef0}}"],
      "NetworkProtocol": "IPv4",
      "AssociatedComputeResourceTypes": ["MicroVm"],
      "ElasticIpConfiguration": {"Type": "ServiceManaged"}
    }
  }' \
  --operator-role arn:aws:iam::{{111122223333}}:role/NetworkConnectorOperatorRole
```
- Replace `subnet-0ab1c2d3e4f5a6b78` with the ID of a public subnet for the connector.
- Replace `sg-0123456789abcdef0` with the ID of the connector's security group.
- Replace `111122223333` in the operator role ARN with your AWS account ID.

When you change this setting with `update-network-connector`, it applies to the network interfaces of the new connector version. MicroVMs adopt the new version as described in [Network connector versioning](https://docs.aws.amazon.com/lambda/latest/dg/microvms-networking.html#microvms-networking-connectors-versioning).

To allocate these addresses from IP address pools that you manage, see [Allocating Elastic IP addresses with IPAM](https://docs.aws.amazon.com/lambda/latest/dg/microvms-networking.html#microvms-networking-connectors-ipam).

**Elastic IP address charges**  
Elastic IP addresses are charged differently depending on where they come from. For rates, see [Amazon VPC pricing](https://aws.amazon.com/vpc/pricing/). A connector's Elastic IP addresses are charged for as long as the connector has network interfaces, including when the connector is idle or in the `FAILED` state. To stop the charges, delete the connector. Earlier connector versions keep their Elastic IP addresses after an update, including an update that sets the Elastic IP configuration type to `None`, until you delete those versions.

##### Supported Regions

Service-managed Elastic IP addresses for Lambda MicroVMs are available in all commercial Regions where Lambda MicroVMs are available. They aren't available for Lambda MicroVMs in the China Regions.

#### Allocating Elastic IP addresses with IPAM

By default, service-managed Elastic IP addresses come from Amazon's pool of public `IPv4` addresses. You can instead allocate them from public `IPv4` pools that you manage in Amazon VPC IP Address Manager (IPAM). This lets you use IPAM features such as [Bring Your Own IP (BYOIP)](https://docs.aws.amazon.com/vpc/latest/ipam/tutorials-byoip-ipam.html), [Bring Your Own Autonomous System Number (BYOASN)](https://docs.aws.amazon.com/vpc/latest/ipam/tutorials-byoasn.html), and [Amazon-provided contiguous `IPv4` blocks](https://docs.aws.amazon.com/vpc/latest/ipam/tutorials-eip-pool.html). To do this, create and enable an IPAM policy with an allocation rule for the `lambda-network-connector` resource type. For more information, see [Define public IPv4 allocation strategy with IPAM policies](https://docs.aws.amazon.com/vpc/latest/ipam/define-public-ipv4-allocation-strategy-with-ipam-policies.html) in the *Amazon VPC IPAM User Guide*.

The IPAM pool and the allocation rule must use the connector's Region as their locale. The IPAM itself can be in a different AWS Region, as long as the connector's Region is one of the IPAM's operating Regions and both are in the same partition (a group of AWS Regions, such as the commercial Regions or the AWS GovCloud (US) Regions). For example, an IPAM in US West (N. California) can provide addresses for a connector in Europe (Frankfurt) from a pool with the locale `eu-central-1`. For more information, see [Modify IPAM operating Regions](https://docs.aws.amazon.com/vpc/latest/ipam/mod-ipam-region.html) in the *Amazon VPC IPAM User Guide*.

#### Network connector states

A connector must be in `ACTIVE` state before you can reference it in `run-microvm`.

| State | Description |
| --- | --- |
| PENDING | Connector is being created (underlying ENIs are being provisioned). |
| ACTIVE | Connector is ready to use. |
| INACTIVE | Connector is temporarily inactive. |
| FAILED | Provisioning or update failed. Check StateReason. |
| DELETING | Connector is being deleted; ENIs are being cleaned up. |
| DELETE\_FAILED | Deletion failed. |

#### Network connector versioning

Versioning applies to VPC egress network connectors (connector type `VPC_EGRESS`). A VPC egress connector is versioned: each successful `update-network-connector` call creates a new version, and earlier versions remain available.

When you run a MicroVM, you reference a VPC egress connector by ARN in `--egress-network-connectors`. You can use either form:
- **Unqualified ARN** – resolves to the latest version of the connector. A MicroVM picks up configuration changes automatically. `arn:aws:lambda:{{us-east-1}}:{{123456789012}}:network-connector:{{nc-id}}`
- **Qualified ARN** – pins the MicroVM to a specific version. Use this to hold a MicroVM on a known configuration for testing, troubleshooting, or rollback. `arn:aws:lambda:{{us-east-1}}:{{123456789012}}:network-connector:{{nc-id}}:{{version-number}}`

Example `run-microvm` call pinning a specific connector version:

```bash
aws lambda-microvms run-microvm \
  --image-identifier arn:aws:lambda:{{us-east-1}}:123456789012:microvm-image:my-microvm-image \
  --egress-network-connectors arn:aws:lambda:{{us-east-1}}:123456789012:network-connector:nc-id:version-number \
  --idle-policy '{"maxIdleDurationSeconds":900,"suspendedDurationSeconds":1800,"autoResumeEnabled":false}'
```

#### Running a MicroVM with a network connector

Reference the connector ARN when running a MicroVM:

```bash
aws lambda-microvms run-microvm \
  --image-identifier arn:aws:lambda:{{us-east-1}}:{{123456789012}}:microvm-image:my-microvm-image \
  --egress-network-connectors {{connector-arn}} \
  --idle-policy '{"maxIdleDurationSeconds":900,"suspendedDurationSeconds":1800,"autoResumeEnabled":false}'
```

> [!NOTE]
> Before you update or delete a connector, ensure all MicroVMs using it have terminated. Modifying a connector that is actively in use can cause network connectivity issues for running MicroVMs.

### Using Lambda MicroVMs with interface VPC endpoints (AWS PrivateLink)

You can use AWS PrivateLink for private connectivity over the AWS network between your VPC resources and Lambda MicroVMs, without traversing the public internet. MicroVMs supports two VPC endpoints, depending on the desired traffic destination:
- **MicroVM management APIs** (create images, run, suspend, terminate) – uses the existing Lambda VPC endpoint (`com.amazonaws.{{region}}.lambda`).
- **Connectivity to MicroVMs** (HTTPS traffic to your running applications) – uses a separate endpoint (`com.amazonaws.{{region}}.lambda-microvm`).

#### VPC endpoint for MicroVM management APIs

Lambda MicroVMs shares the same VPC endpoint service as Lambda (`com.amazonaws.{{region}}.lambda`). For full instructions, see [Creating an interface endpoint for Lambda](https://docs.aws.amazon.com/lambda/latest/dg/configuration-vpc-endpoints.html#vpc-endpoint-create).

##### Endpoint policy for MicroVM management APIs

To control who can use your interface endpoint and which Lambda MicroVMs API actions they can perform, attach an endpoint policy. The policy specifies the principal that can perform actions, the actions they can perform, and the resources they can act on. Lambda MicroVMs actions use the `lambda:` IAM action prefix.

For more information, see [Controlling access to services with VPC endpoints](https://docs.aws.amazon.com/vpc/latest/privatelink/vpc-endpoints-access.html) in the *Amazon VPC User Guide*.

The following example policy allows user `MyUser` to list and get MicroVM images through the endpoint:

```json
{
  "Statement": [
    {
      "Principal": {
        "AWS": "arn:aws:iam::111122223333:user/MyUser"
      },
      "Effect": "Allow",
      "Action": [
        "lambda:ListMicrovmImages",
        "lambda:GetMicrovmImage"
      ],
      "Resource": "*"
    }
  ]
}
```

#### VPC endpoint for MicroVM connectivity

To keep HTTPS traffic to your running MicroVMs private, create an interface endpoint for the `com.amazonaws.{{region}}.lambda-microvm` service. This endpoint handles connections to MicroVM endpoint URLs (for example, `abc123def456.lambda-microvm.{{us-east-1}}.on.aws`).

To learn more about interface endpoint properties, review the [interface endpoints guide](https://docs.aws.amazon.com/vpc/latest/privatelink/interface-endpoints.html) in the *Amazon VPC documentation*.

##### Creating the endpoint

**To create an interface endpoint for MicroVM connectivity (console)**

1. Open the [Endpoints page](https://console.aws.amazon.com/vpc/home#Endpoints) of the Amazon VPC console.

1. Choose **Create endpoint**.

1. For **Service category**, verify that **AWS services** is selected.

1. For **Service Name**, choose `com.amazonaws.{{region}}.lambda-microvm`. Verify that the Type is **Interface**.

1. Choose a VPC and subnets.

1. To enable private DNS for the interface endpoint, select the **Enable DNS name** check box (recommended). This ensures that requests using the public MicroVM endpoint hostname automatically resolve to your interface endpoint, with no client-side changes required.

1. For **Security group**, choose one or more security groups. The security group must allow inbound TCP traffic on port 443 to the endpoint network interfaces.

1. Choose **Create endpoint**.

To use the private DNS option, you must set the `enableDnsHostnames` and `enableDnsSupport` attributes of your VPC. For more information, see [Viewing and updating DNS support for your VPC](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-dns.html#vpc-dns-updating) in the *Amazon VPC User Guide*.

**To create an interface endpoint for MicroVM connectivity (AWS CLI)**

```bash
aws ec2 create-vpc-endpoint \
  --vpc-id {{vpc-ec43eb89}} \
  --vpc-endpoint-type Interface \
  --service-name com.amazonaws.{{us-east-1}}.lambda-microvm \
  --subnet-id {{subnet-abababab}} \
  --security-group-id {{sg-1a2b3c4d}} \
  --private-dns-enabled
```

To verify that the endpoint is available and that private DNS is in effect:

```bash
aws ec2 describe-vpc-endpoints \
  --vpc-endpoint-ids {{vpce-1a2b3c4d5e6f7g8h9}} \
  --query 'VpcEndpoints[0].{State:State,PrivateDns:PrivateDnsEnabled,Dns:DnsEntries[*].DnsName}'
```

##### Private DNS behavior

**When private DNS is enabled** – The endpoint manages DNS resolution for `*.lambda-microvm.{{region}}.on.aws` inside your VPC. Your existing MicroVM endpoint hostnames (for example, `abc123def456.lambda-microvm.{{us-east-1}}.on.aws`) resolve to the private IP addresses of the endpoint network interfaces. No client change is required.

**When private DNS is disabled** – Amazon VPC generates an endpoint-specific DNS name for your endpoint in the form `{{vpce-id-hash}}.lambda-microvm.{{region}}.vpce.amazonaws.com`. To route traffic through this endpoint while still reaching the correct MicroVM, you must preserve the original MicroVM hostname in two places:
- **TLS Server Name Indication (SNI)** – The TLS handshake uses this value to identify which MicroVM the connection is for.
- **HTTP Host header** – The proxy uses this value to route the request to the correct MicroVM.

If either value is set to the VPC endpoint hostname instead of the MicroVM hostname, the connection cannot be routed to the correct MicroVM.

**Example: Connect through an endpoint-specific DNS name**

The following example uses [curl](https://curl.se/) with the `--connect-to` flag to redirect the TCP connection to your VPC endpoint while keeping the MicroVM hostname in the URL, SNI, and Host header:

```bash
ENDPOINT_HOST=abc123def456.lambda-microvm.{{us-east-1}}.on.aws
VPCE_HOST=vpce-0a1b2c3d4e5f67890-a1b2c3d4.lambda-microvm.{{us-east-1}}.vpce.amazonaws.com

curl --connect-to "$ENDPOINT_HOST:443:$VPCE_HOST:443" \
  -H "x-aws-proxy-auth: $MICROVM_AUTH_TOKEN" \
  -H "x-aws-proxy-port: 8080" \
  "https://$ENDPOINT_HOST/"
```

The `--connect-to` flag tells curl to open the TCP connection to the VPC endpoint address, while the URL, TLS SNI, and Host header remain set to your MicroVM hostname.

For more information, see [Accessing a service through an interface endpoint](https://docs.aws.amazon.com/vpc/latest/privatelink/interface-endpoints.html#access-service-though-endpoint) in the *Amazon VPC User Guide*.

##### Endpoint policy for MicroVM connectivity

You can attach an endpoint policy to control which MicroVMs are reachable through the `lambda-microvm` VPC endpoint. An endpoint policy on the `lambda-microvm` service lets you scope connections to specific accounts or organizations. By default, the endpoint allows connections to MicroVMs in any AWS account. (Note: The client establishing the connection must still hold a valid MicroVM auth token to be granted access).

By default, a VPC endpoint has a full-access policy that allows all traffic. When you replace the default policy with a custom policy, Lambda MicroVMs evaluates that policy against the `lambda:ConnectMicrovm` action on every connection made through the endpoint. If the policy does not allow connecting to MicroVMs, the connection is rejected with an HTTP 403 Forbidden response. A policy that does not grant `lambda:ConnectMicrovm` denies all connections through the endpoint.

> [!NOTE]
> The `lambda:ConnectMicrovm` action authorizes a connection to a MicroVM endpoint through the interface endpoint. It is not a Lambda API operation and cannot be used in IAM identity-based or resource-based policies – it is valid only in a VPC endpoint policy.

**Principal and resource**

Connections to a MicroVM endpoint are authenticated with a MicroVM auth token rather than AWS Signature Version 4. For this reason, no IAM principal is associated with the connection. Instead, Lambda MicroVMs evaluates the endpoint policy with an anonymous principal. This means:
- `Principal` must be `"*"`. A policy that names a specific principal matches nothing and denies every connection.
- Condition keys that depend on requester identity (such as `aws:PrincipalArn`, `aws:PrincipalOrgID`, and `aws:userid`) are not populated and will not match.
- `Resource` must also be `"*"`. Lambda MicroVMs does not scope endpoint policy evaluation to individual MicroVM resource ARNs. To restrict which MicroVMs the endpoint can reach, use the `aws:ResourceAccount` condition key rather than the `Resource` element.

**Supported condition keys**

| Condition key | Description |
| --- | --- |
| aws:ResourceAccount | The AWS account that owns the MicroVM being connected to. |
| aws:ResourceOrgID | The AWS Organizations organization ID of the account that owns the MicroVM. |
| aws:SourceVpce | The ID of the interface endpoint the connection passed through. |
| aws:SourceVpc | The ID of the VPC the connection originated from. |
| aws:VpcSourceIp | The private IP address of the client that made the connection. |

**Example: Allow connections only to MicroVMs in your own account**

The following endpoint policy allows connections through the endpoint only to MicroVMs owned by account 111122223333. Connections to MicroVMs owned by any other account are denied.

```json
{
  "Statement": [
    {
      "Principal": "*",
      "Effect": "Allow",
      "Action": "lambda:ConnectMicrovm",
      "Resource": "*",
      "Condition": {
        "StringEquals": {
          "aws:ResourceAccount": "111122223333"
        }
      }
    }
  ]
}
```

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/microvms-networking.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/microvms-networking.md; retrieved 2026-12-24; guide Document history latest entry 2026-12-17)
- The example endpoint policies use `"Resource": "*"`; endpoint policies for the VPC endpoint filter the actions and conditions that are allowed through the endpoint, so scope the actions and conditions to what your workload needs. The page states that `Principal` must be `"*"` for the `lambda:ConnectMicrovm` policy.
- Omitted: the paragraph after the two ARN forms under "Network connector versioning" ("A MicroVM moves to a new version only when you change the ARN it references, ..."), because a review raised as P1 that it contradicts the unqualified ARN item just above it, which picks up configuration changes automatically; the two items keep the behavior of each form.
- Corrected from the official docs: the source says "outbound"; the security groups chosen in this step are associated with the endpoint network interfaces, and the AWS PrivateLink Guide (https://docs.aws.amazon.com/vpc/latest/privatelink/create-interface-endpoint.html, retrieved 2026-12-08) states that the security group for the endpoint network interface must allow inbound HTTPS traffic from the resources that use it.

## Related

- [microvms](./README.md)
- [Running and using MicroVMs](./microvms-launching.md)
- [Security and permissions](./microvms-security.md)
- [Monitoring](./microvms-monitoring.md)
- [Troubleshooting](./microvms-troubleshooting.md)
