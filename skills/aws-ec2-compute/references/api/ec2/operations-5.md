---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ec2/service/2016-11-15/ec2-2016-11-15.json
---

# Amazon Elastic Compute Cloud operations (ec2) (part 5/19)

## Signature / Usage

Operations of `ec2` (sdkId `EC2`, protocol `ec2Query`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `CreateVpcBlockPublicAccessExclusion`

- Create a VPC Block Public Access (BPA) exclusion. A VPC BPA exclusion is a mode that can be applied to a single VPC or subnet that exempts it from the account’s BPA mode and will allow bidirectional or egress-only access. You can create BPA exclusions for VPCs and subnets even when BPA is not enabled on the account to ensure that there is no traffic disruption to the exclusions when VPC BPA is turned on. To learn more about VPC BPA, see [Block public access to VPCs and subnets](https://docs.aws.amazon.com/vpc/latest/userguide/security-vpc-bpa.html) in the Amazon VPC User Guide.
- HTTP: `POST /` with `Action=CreateVpcBlockPublicAccessExclusion`
- CLI: `aws ec2 create-vpc-block-public-access-exclusion`
- boto3: `create_vpc_block_public_access_exclusion` (client `ec2`)
- IAM actions: `ec2:CreateTags`, `ec2:CreateVpcBlockPublicAccessExclusion`

Request (`CreateVpcBlockPublicAccessExclusionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `SubnetId` | string | no |  | A subnet ID. |
| `VpcId` | string | no |  | A VPC ID. |
| `InternetGatewayExclusionMode` | [InternetGatewayExclusionMode](shapes-6.md#internetgatewayexclusionmode) | yes |  | The exclusion mode for internet gateway traffic.<br>- `allow-bidirectional`: Allow all internet traffic to and from the excluded VPCs and subnets.<br>- `allow-egress`: Allow outbound internet traffic from the excluded VPCs and subnets. Block inbound internet traffic to the excluded VPCs and subnets. Only applies when VPC Block Public Access is set to Bidirectional. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | `tag` - The key/value combination of a tag assigned to the resource. Use the tag key in the filter name and the tag value as the filter value. For example, to find all resources that have a tag with the key `Owner` and the value `TeamA`, specify `tag:Owner` for the filter name and `TeamA` for the filter value. |

Response (`CreateVpcBlockPublicAccessExclusionResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VpcBlockPublicAccessExclusion` | [VpcBlockPublicAccessExclusion](shapes-15.md#vpcblockpublicaccessexclusion) |  | Details about an exclusion. |

### `CreateVpcEncryptionControl`

- Creates a VPC Encryption Control configuration for a specified VPC. VPC Encryption Control enables you to enforce encryption for all data in transit within and between VPCs to meet compliance requirements for standards like HIPAA, FedRAMP, and PCI DSS.<br>For more information, see [Enforce VPC encryption in transit](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-encryption-controls.html) in the Amazon VPC User Guide.
- HTTP: `POST /` with `Action=CreateVpcEncryptionControl`
- CLI: `aws ec2 create-vpc-encryption-control`
- boto3: `create_vpc_encryption_control` (client `ec2`)
- IAM actions: `ec2:CreateTags`, `ec2:CreateVpcEncryptionControl`

Request (`CreateVpcEncryptionControlRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `VpcId` | string | yes |  | The ID of the VPC for which to create the encryption control configuration. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to apply to the VPC Encryption Control resource. |

Response (`CreateVpcEncryptionControlResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VpcEncryptionControl` | [VpcEncryptionControl](shapes-15.md#vpcencryptioncontrol) |  | Information about the VPC Encryption Control configuration. |

### `CreateVpcEndpoint`

- Creates a VPC endpoint. A VPC endpoint provides a private connection between the specified VPC and the specified endpoint service. You can use an endpoint service provided by Amazon Web Services, an Amazon Web Services Marketplace Partner, or another Amazon Web Services account. For more information, see the [Amazon Web Services PrivateLink User Guide](https://docs.aws.amazon.com/vpc/latest/privatelink/).
- HTTP: `POST /` with `Action=CreateVpcEndpoint`
- CLI: `aws ec2 create-vpc-endpoint`
- boto3: `create_vpc_endpoint` (client `ec2`)
- IAM actions: `ec2:CreateTags`, `ec2:CreateVpcEndpoint`

Request (`CreateVpcEndpointRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `VpcEndpointType` | [VpcEndpointType](shapes-15.md#vpcendpointtype) | no |  | The type of endpoint.<br>For more information about the types of VPC endpoints, see [VPC endpoints](https://docs.aws.amazon.com/vpc/latest/privatelink/concepts.html#concepts-vpc-endpoints) in the Amazon Web Services PrivateLink User Guide.<br>Default: Gateway |
| `VpcId` | string | yes |  | The ID of the VPC. |
| `ServiceName` | string | no |  | The name of the endpoint service. |
| `PolicyDocument` | string | no |  | (Interface and gateway endpoints) A policy to attach to the endpoint that controls access to the service. The policy must be in valid JSON format. If this parameter is not specified, we attach a default policy that allows full access to the service. |
| `RouteTableIds` | list<string> | no |  | (Gateway endpoint) The route table IDs. |
| `SubnetIds` | list<string> | no |  | (Interface, Gateway Load Balancer endpoints, Resource, ServiceNetwork, and Tunnel endpoints only) The IDs of the subnets in which to create endpoint network interfaces. For a Gateway Load Balancer endpoint, you can specify only one subnet. For a `Tunnel` endpoint, the subnets must be in the Availability Zones of the resource gateway associated with the shared resource configuration. An endpoint network interface is created only in an Availability Zone that the resource gateway is also in. |
| `SecurityGroupIds` | list<string> | no |  | (Interface, Resource, ServiceNetwork, and Tunnel endpoints only) The IDs of the security groups to associate with the endpoint network interfaces. If this parameter is not specified, we use the default security group for the VPC. |
| `IpAddressType` | [IpAddressType](shapes-6.md#ipaddresstype) | no |  | The IP address type for the endpoint. |
| `DnsOptions` | [DnsOptionsSpecification](shapes-2.md#dnsoptionsspecification) | no |  | The DNS options for the endpoint. |
| `ClientToken` | string | no |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [How to ensure idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html). |
| `PrivateDnsEnabled` | boolean | no |  | (Interface endpoint) Indicates whether to associate a private hosted zone with the specified VPC. The private hosted zone contains a record set for the default public DNS name for the service for the Region (for example, `kinesis.us-east-1.amazonaws.com`), which resolves to the private IP addresses of the endpoint network interfaces in the VPC. This enables you to make requests to the default public DNS name for the service instead of the public DNS names that are automatically generated by the VPC endpoint service.<br>To use a private hosted zone, you must set the following VPC attributes to `true`: `enableDnsHostnames` and `enableDnsSupport`. Use ModifyVpcAttribute to set the VPC attributes. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to associate with the endpoint. |
| `SubnetConfigurations` | list<[SubnetConfiguration](shapes-10.md#subnetconfiguration)> | no |  | The subnet configurations for the endpoint. |
| `ServiceNetworkArn` | string | no |  | The Amazon Resource Name (ARN) of a service network that will be associated with the VPC endpoint of type service-network. |
| `ResourceConfigurationArn` | string | no |  | (Resource and Tunnel endpoints only) The Amazon Resource Name (ARN) of a resource configuration associated with the VPC endpoint. The type of resource configuration depends on the endpoint type:<br>- For a Resource endpoint, you can specify a resource configuration that is of type `SINGLE`, `GROUP`, or `ARN`. To reach a resource that belongs to a group, specify the parent `GROUP` resource configuration.<br>- For a Tunnel endpoint, you can specify a resource configuration that is of type `CIDR`.<br>For more information about the types of resource configurations, see [Types of resource configurations](https://docs.aws.amazon.com/vpc/latest/privatelink/resource-configuration.html) in the Amazon Web Services PrivateLink User Guide.<br>This request fails if a VPC endpoint owned by a different Amazon Web Services account already exists on a resource gateway that is enabled for `ResourceGatewayCharges` payer responsibility. |
| `ServiceRegion` | string | no |  | The Region where the service is hosted. The default is the current Region. |

Response (`CreateVpcEndpointResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VpcEndpoint` | [VpcEndpoint](shapes-15.md#vpcendpoint) |  | Information about the endpoint. |
| `ClientToken` | string |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |

### `CreateVpcEndpointConnectionNotification`

- Creates a connection notification for a specified VPC endpoint or VPC endpoint service. A connection notification notifies you of specific endpoint events. You must create an SNS topic to receive notifications. For more information, see [Creating an Amazon SNS topic](https://docs.aws.amazon.com/sns/latest/dg/CreateTopic.html) in the Amazon SNS Developer Guide.<br>You can create a connection notification for interface endpoints only.
- HTTP: `POST /` with `Action=CreateVpcEndpointConnectionNotification`
- CLI: `aws ec2 create-vpc-endpoint-connection-notification`
- boto3: `create_vpc_endpoint_connection_notification` (client `ec2`)
- IAM actions: `ec2:CreateVpcEndpointConnectionNotification`

Request (`CreateVpcEndpointConnectionNotificationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `ServiceId` | string | no |  | The ID of the endpoint service. |
| `VpcEndpointId` | string | no |  | The ID of the endpoint. |
| `ConnectionNotificationArn` | string | yes |  | The ARN of the SNS topic for the notifications. |
| `ConnectionEvents` | list<string> | yes |  | The endpoint events for which to receive notifications. Valid values are `Accept`, `Connect`, `Delete`, and `Reject`. |
| `ClientToken` | string | no |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [How to ensure idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html). |

Response (`CreateVpcEndpointConnectionNotificationResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ConnectionNotification` | [ConnectionNotification](shapes-2.md#connectionnotification) |  | Information about the notification. |
| `ClientToken` | string |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |

### `CreateVpcEndpointServiceConfiguration`

- Creates a VPC endpoint service to which service consumers (Amazon Web Services accounts, users, and IAM roles) can connect.<br>Before you create an endpoint service, you must create one of the following for your service:<br>- A [Network Load Balancer](https://docs.aws.amazon.com/elasticloadbalancing/latest/network/). Service consumers connect to your service using an interface endpoint.<br>- A [Gateway Load Balancer](https://docs.aws.amazon.com/elasticloadbalancing/latest/gateway/). Service consumers connect to your service using a Gateway Load Balancer endpoint.<br>If you set the private DNS name, you must prove that you own the private DNS domain name.<br>For more information, see the [Amazon Web Services PrivateLink Guide](https://docs.aws.amazon.com/vpc/latest/privatelink/).
- HTTP: `POST /` with `Action=CreateVpcEndpointServiceConfiguration`
- CLI: `aws ec2 create-vpc-endpoint-service-configuration`
- boto3: `create_vpc_endpoint_service_configuration` (client `ec2`)
- IAM actions: `ec2:CreateTags`, `ec2:CreateVpcEndpointServiceConfiguration`

Request (`CreateVpcEndpointServiceConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `AcceptanceRequired` | boolean | no |  | Indicates whether requests from service consumers to create an endpoint to your service must be accepted manually. |
| `PrivateDnsName` | string | no |  | (Interface endpoint configuration) The private DNS name to assign to the VPC endpoint service. |
| `NetworkLoadBalancerArns` | list<string> | no |  | The Amazon Resource Names (ARNs) of the Network Load Balancers. |
| `GatewayLoadBalancerArns` | list<string> | no |  | The Amazon Resource Names (ARNs) of the Gateway Load Balancers. |
| `SupportedIpAddressTypes` | list<string> | no |  | The supported IP address types. The possible values are `ipv4` and `ipv6`. |
| `SupportedRegions` | list<string> | no |  | The Regions from which service consumers can access the service. |
| `ClientToken` | string | no |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [How to ensure idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html). |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to associate with the service. |

Response (`CreateVpcEndpointServiceConfigurationResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ServiceConfiguration` | [ServiceConfiguration](shapes-11.md#serviceconfiguration) |  | Information about the service configuration. |
| `ClientToken` | string |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |

### `CreateVpcPeeringConnection`

- Requests a VPC peering connection between two VPCs: a requester VPC that you own and an accepter VPC with which to create the connection. The accepter VPC can belong to another Amazon Web Services account and can be in a different Region to the requester VPC. The requester VPC and accepter VPC cannot have overlapping CIDR blocks.<br>Note:<br>Limitations and rules apply to a VPC peering connection. For more information, see the [VPC peering limitations](https://docs.aws.amazon.com/vpc/latest/peering/vpc-peering-basics.html#vpc-peering-limitations) in the VPC Peering Guide.<br>The owner of the accepter VPC must accept the peering request to activate the peering connection. The VPC peering connection request expires after 7 days, after which it cannot be accepted or rejected.<br>Multipath resilience replicates the traffic of an inter-Region VPC peering connection across multiple network paths.<br>If you create a VPC peering connection request between VPCs with overlapping CIDR blocks, the VPC peering connection has a status of `failed`.
- HTTP: `POST /` with `Action=CreateVpcPeeringConnection`
- CLI: `aws ec2 create-vpc-peering-connection`
- boto3: `create_vpc_peering_connection` (client `ec2`)
- IAM actions: `ec2:CreateTags`, `ec2:CreateVpcPeeringConnection`

Request (`CreateVpcPeeringConnectionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PeerRegion` | string | no |  | The Region code for the accepter VPC, if the accepter VPC is located in a Region other than the Region in which you make the request.<br>Default: The Region in which you make the request. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to assign to the peering connection. |
| `RequesterPeeringConnectionOptions` | [CreatePeeringConnectionOptionsRequest](shapes-7.md#createpeeringconnectionoptionsrequest) | no |  | The VPC peering connection options to apply to the requester VPC. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `VpcId` | string | yes |  | The ID of the requester VPC. You must specify this parameter in the request. |
| `PeerVpcId` | string | no |  | The ID of the VPC with which you are creating the VPC peering connection. You must specify this parameter in the request. |
| `PeerOwnerId` | string | no |  | The Amazon Web Services account ID of the owner of the accepter VPC.<br>Default: Your Amazon Web Services account ID |

Response (`CreateVpcPeeringConnectionResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VpcPeeringConnection` | [VpcPeeringConnection](shapes-15.md#vpcpeeringconnection) |  | Information about the VPC peering connection. |

### `CreateVpnConcentrator`

- Creates a VPN concentrator that aggregates multiple VPN connections to a transit gateway.
- HTTP: `POST /` with `Action=CreateVpnConcentrator`
- CLI: `aws ec2 create-vpn-concentrator`
- boto3: `create_vpn_concentrator` (client `ec2`)
- IAM actions: `ec2:CreateTags`, `ec2:CreateVpnConcentrator`

Request (`CreateVpnConcentratorRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [VpnConcentratorType](shapes-15.md#vpnconcentratortype) | yes |  | The type of VPN concentrator to create. |
| `TransitGatewayId` | string | no |  | The ID of the transit gateway to attach the VPN concentrator to. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to apply to the VPN concentrator during creation. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`CreateVpnConcentratorResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VpnConcentrator` | [VpnConcentrator](shapes-15.md#vpnconcentrator) |  | Information about the VPN concentrator. |

### `CreateVpnConnection`

- Creates a VPN connection between an existing virtual private gateway or transit gateway and a customer gateway. The supported connection type is `ipsec.1`.<br>The response includes information that you need to give to your network administrator to configure your customer gateway.<br>Important:<br>We strongly recommend that you use HTTPS when calling this operation because the response contains sensitive cryptographic information for configuring your customer gateway device.<br>If you decide to shut down your VPN connection for any reason and later create a new VPN connection, you must reconfigure your customer gateway with the new information returned from this call.<br>This is an idempotent operation. If you perform the operation more than once, Amazon EC2 doesn't return an error.<br>For more information, see [Amazon Web Services Site-to-Site VPN](https://docs.aws.amazon.com/vpn/latest/s2svpn/VPC_VPN.html) in the Amazon Web Services Site-to-Site VPN User Guide.
- HTTP: `POST /` with `Action=CreateVpnConnection`
- CLI: `aws ec2 create-vpn-connection`
- boto3: `create_vpn_connection` (client `ec2`)
- IAM actions: `ec2:CreateTags`, `ec2:CreateVpnConnection`

Request (`CreateVpnConnectionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CustomerGatewayId` | string | yes |  | The ID of the customer gateway. |
| `Type` | string | yes |  | The type of VPN connection (`ipsec.1`). |
| `VpnGatewayId` | string | no |  | The ID of the virtual private gateway. If you specify a virtual private gateway, you cannot specify a transit gateway. |
| `TransitGatewayId` | string | no |  | The ID of the transit gateway. If you specify a transit gateway, you cannot specify a virtual private gateway. |
| `VpnConcentratorId` | string | no |  | The ID of the VPN concentrator to associate with the VPN connection. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to apply to the VPN connection. |
| `PreSharedKeyStorage` | string | no |  | Specifies the storage mode for the pre-shared key (PSK). Valid values are `Standard`" (stored in the Site-to-Site VPN service) or `SecretsManager` (stored in Amazon Web Services Secrets Manager). |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Options` | [VpnConnectionOptionsSpecification](shapes-15.md#vpnconnectionoptionsspecification) | no |  | The options for the VPN connection. |

Response (`CreateVpnConnectionResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VpnConnection` | [VpnConnection](shapes-15.md#vpnconnection) |  | Information about the VPN connection. |

### `CreateVpnConnectionRoute`

- Creates a static route associated with a VPN connection between an existing virtual private gateway and a VPN customer gateway. The static route allows traffic to be routed from the virtual private gateway to the VPN customer gateway.<br>For more information, see [Amazon Web Services Site-to-Site VPN](https://docs.aws.amazon.com/vpn/latest/s2svpn/VPC_VPN.html) in the Amazon Web Services Site-to-Site VPN User Guide.
- HTTP: `POST /` with `Action=CreateVpnConnectionRoute`
- CLI: `aws ec2 create-vpn-connection-route`
- boto3: `create_vpn_connection_route` (client `ec2`)
- IAM actions: `ec2:CreateVpnConnectionRoute`

Request (`CreateVpnConnectionRouteRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DestinationCidrBlock` | string | yes |  | The CIDR block associated with the local subnet of the customer network. |
| `VpnConnectionId` | string | yes |  | The ID of the VPN connection. |

Response: none

### `CreateVpnGateway`

- Creates a virtual private gateway. A virtual private gateway is the endpoint on the VPC side of your VPN connection. You can create a virtual private gateway before creating the VPC itself.<br>For more information, see [Amazon Web Services Site-to-Site VPN](https://docs.aws.amazon.com/vpn/latest/s2svpn/VPC_VPN.html) in the Amazon Web Services Site-to-Site VPN User Guide.
- HTTP: `POST /` with `Action=CreateVpnGateway`
- CLI: `aws ec2 create-vpn-gateway`
- boto3: `create_vpn_gateway` (client `ec2`)
- IAM actions: `ec2:CreateTags`, `ec2:CreateVpnGateway`

Request (`CreateVpnGatewayRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AvailabilityZone` | string | no |  | The Availability Zone for the virtual private gateway. |
| `Type` | [GatewayType](shapes-3.md#gatewaytype) | yes |  | The type of VPN connection this virtual private gateway supports. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to apply to the virtual private gateway. |
| `AmazonSideAsn` | long | no |  | A private Autonomous System Number (ASN) for the Amazon side of a BGP session. If you're using a 16-bit ASN, it must be in the 64512 to 65534 range. If you're using a 32-bit ASN, it must be in the 4200000000 to 4294967294 range.<br>Default: 64512 |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`CreateVpnGatewayResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VpnGateway` | [VpnGateway](shapes-15.md#vpngateway) |  | Information about the virtual private gateway. |

### `DeleteApplicationStatusCheck`

- Deletes an application status check. The following rules apply:<br>- Deleting a check automatically removes all of its associations.<br>- Use `DescribeApplicationStatusChecks` to view existing checks before deleting.
- HTTP: `POST /` with `Action=DeleteApplicationStatusCheck`
- CLI: `aws ec2 delete-application-status-check`
- boto3: `delete_application_status_check` (client `ec2`)
- IAM actions: `ec2:DeleteApplicationStatusCheck`

Request (`DeleteApplicationStatusCheckRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationStatusCheckId` | string | yes |  | The ID of the application status check to delete. |
| `ClientToken` | string | no |  | A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one time. If you retry a request with the same token, the service ignores the request but does not return an error. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html). |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the operation, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DeleteApplicationStatusCheckResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ApplicationStatusCheck` | [ApplicationStatusCheckResponseObject](shapes-11.md#applicationstatuscheckresponseobject) |  | Information about the deleted application status check. |

Example from the model (`smithy.api#examples` of `DeleteApplicationStatusCheck`, lines 33164-33179 of the model file, verbatim): To delete an application status check

```json
          {
            "title": "To delete an application status check",
            "documentation": "This example deletes the specified application status check.",
            "input": {
              "ApplicationStatusCheckId": "asc-0123456789abcdef0"
            },
            "output": {
              "ApplicationStatusCheck": {
                "ApplicationStatusCheckId": "asc-0123456789abcdef0",
                "Protocol": "http",
                "Port": 80,
                "Path": "/health",
                "Aggregation": "included"
              }
            }
          }
```

### `DeleteCapacityManagerDataExport`

- Deletes an existing Capacity Manager data export configuration. This stops future scheduled exports but does not delete previously exported files from S3.
- HTTP: `POST /` with `Action=DeleteCapacityManagerDataExport`
- CLI: `aws ec2 delete-capacity-manager-data-export`
- boto3: `delete_capacity_manager_data_export` (client `ec2`)
- IAM actions: `ec2:DeleteCapacityManagerDataExport`

Request (`DeleteCapacityManagerDataExportRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CapacityManagerDataExportId` | string | yes |  | The unique identifier of the data export configuration to delete. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DeleteCapacityManagerDataExportResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CapacityManagerDataExportId` | string |  | The unique identifier of the deleted data export configuration. |

### `DeleteCarrierGateway`

- Deletes a carrier gateway.<br>Important:<br>If you do not delete the route that contains the carrier gateway as the Target, the route is a blackhole route. For information about how to delete a route, see [DeleteRoute](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_DeleteRoute.html).
- HTTP: `POST /` with `Action=DeleteCarrierGateway`
- CLI: `aws ec2 delete-carrier-gateway`
- boto3: `delete_carrier_gateway` (client `ec2`)
- IAM actions: `ec2:DeleteCarrierGateway`

Request (`DeleteCarrierGatewayRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CarrierGatewayId` | string | yes |  | The ID of the carrier gateway. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DeleteCarrierGatewayResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CarrierGateway` | [CarrierGateway](shapes-11.md#carriergateway) |  | Information about the carrier gateway. |

### `DeleteClientVpnEndpoint`

- Deletes the specified Client VPN endpoint. You must disassociate all target networks before you can delete a Client VPN endpoint.
- HTTP: `POST /` with `Action=DeleteClientVpnEndpoint`
- CLI: `aws ec2 delete-client-vpn-endpoint`
- boto3: `delete_client_vpn_endpoint` (client `ec2`)
- IAM actions: `ec2:DeleteClientVpnEndpoint`

Request (`DeleteClientVpnEndpointRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientVpnEndpointId` | string | yes |  | The ID of the Client VPN to be deleted. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DeleteClientVpnEndpointResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Status` | [ClientVpnEndpointStatus](shapes-2.md#clientvpnendpointstatus) |  | The current state of the Client VPN endpoint. |

### `DeleteClientVpnEndpointAuthorizationPolicy`

- Deletes the authorization policy for a Client VPN endpoint.
- HTTP: `POST /` with `Action=DeleteClientVpnEndpointAuthorizationPolicy`
- CLI: `aws ec2 delete-client-vpn-endpoint-authorization-policy`
- boto3: `delete_client_vpn_endpoint_authorization_policy` (client `ec2`)
- IAM actions: `ec2:DeleteClientVpnEndpointAuthorizationPolicy`

Request (`DeleteClientVpnEndpointAuthorizationPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientVpnEndpointId` | string | yes |  | The ID of the Client VPN endpoint. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DeleteClientVpnEndpointAuthorizationPolicyResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Status` | [ClientVpnAuthorizationPolicyStatus](shapes-2.md#clientvpnauthorizationpolicystatus) |  | The current state of the authorization policy. |

### `DeleteClientVpnRoute`

- Deletes a route from a Client VPN endpoint. You can only delete routes that you manually added using the CreateClientVpnRoute action. You cannot delete routes that were automatically added when associating a subnet. To remove routes that have been automatically added, disassociate the target subnet from the Client VPN endpoint.
- HTTP: `POST /` with `Action=DeleteClientVpnRoute`
- CLI: `aws ec2 delete-client-vpn-route`
- boto3: `delete_client_vpn_route` (client `ec2`)
- IAM actions: `ec2:DeleteClientVpnRoute`

Request (`DeleteClientVpnRouteRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientVpnEndpointId` | string | yes |  | The ID of the Client VPN endpoint from which the route is to be deleted. |
| `TargetVpcSubnetId` | string | no |  | The ID of the target subnet used by the route. |
| `DestinationCidrBlock` | string | yes |  | The IPv4 address range, in CIDR notation, of the route to be deleted. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DeleteClientVpnRouteResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Status` | [ClientVpnRouteStatus](shapes-2.md#clientvpnroutestatus) |  | The current state of the route. |

### `DeleteCoipCidr`

- Deletes a range of customer-owned IP addresses.
- HTTP: `POST /` with `Action=DeleteCoipCidr`
- CLI: `aws ec2 delete-coip-cidr`
- boto3: `delete_coip_cidr` (client `ec2`)
- IAM actions: `ec2:DeleteCoipCidr`

Request (`DeleteCoipCidrRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Cidr` | string | yes |  | A customer-owned IP address range that you want to delete. |
| `CoipPoolId` | string | yes |  | The ID of the customer-owned address pool. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DeleteCoipCidrResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CoipCidr` | [CoipCidr](shapes-2.md#coipcidr) |  | Information about a range of customer-owned IP addresses. |

### `DeleteCoipPool`

- Deletes a pool of customer-owned IP (CoIP) addresses.
- HTTP: `POST /` with `Action=DeleteCoipPool`
- CLI: `aws ec2 delete-coip-pool`
- boto3: `delete_coip_pool` (client `ec2`)
- IAM actions: `ec2:DeleteCoipPool`

Request (`DeleteCoipPoolRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CoipPoolId` | string | yes |  | The ID of the CoIP pool that you want to delete. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DeleteCoipPoolResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CoipPool` | [CoipPool](shapes-11.md#coippool) |  | Information about the CoIP address pool. |

### `DeleteCustomerGateway`

- Deletes the specified customer gateway. You must delete the VPN connection before you can delete the customer gateway.
- HTTP: `POST /` with `Action=DeleteCustomerGateway`
- CLI: `aws ec2 delete-customer-gateway`
- boto3: `delete_customer_gateway` (client `ec2`)
- IAM actions: `ec2:DeleteCustomerGateway`

Request (`DeleteCustomerGatewayRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CustomerGatewayId` | string | yes |  | The ID of the customer gateway. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response: none

Example from the model (`smithy.api#examples` of `DeleteCustomerGateway`, lines 33611-33617 of the model file, verbatim): To delete a customer gateway

```json
          {
            "title": "To delete a customer gateway",
            "documentation": "This example deletes the specified customer gateway.",
            "input": {
              "CustomerGatewayId": "cgw-0e11f167"
            }
          }
```

### `DeleteDhcpOptions`

- Deletes the specified set of DHCP options. You must disassociate the set of DHCP options before you can delete it. You can disassociate the set of DHCP options by associating either a new set of options or the default set of options with the VPC.
- HTTP: `POST /` with `Action=DeleteDhcpOptions`
- CLI: `aws ec2 delete-dhcp-options`
- boto3: `delete_dhcp_options` (client `ec2`)
- IAM actions: `ec2:DeleteDhcpOptions`

Request (`DeleteDhcpOptionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DhcpOptionsId` | string | yes |  | The ID of the DHCP options set. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response: none

Example from the model (`smithy.api#examples` of `DeleteDhcpOptions`, lines 33657-33663 of the model file, verbatim): To delete a DHCP options set

```json
          {
            "title": "To delete a DHCP options set",
            "documentation": "This example deletes the specified DHCP options set.",
            "input": {
              "DhcpOptionsId": "dopt-d9070ebb"
            }
          }
```

### `DeleteEgressOnlyInternetGateway`

- Deletes an egress-only internet gateway.
- HTTP: `POST /` with `Action=DeleteEgressOnlyInternetGateway`
- CLI: `aws ec2 delete-egress-only-internet-gateway`
- boto3: `delete_egress_only_internet_gateway` (client `ec2`)
- IAM actions: `ec2:DeleteEgressOnlyInternetGateway`

Request (`DeleteEgressOnlyInternetGatewayRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `EgressOnlyInternetGatewayId` | string | yes |  | The ID of the egress-only internet gateway. |

Response (`DeleteEgressOnlyInternetGatewayResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ReturnCode` | boolean |  | Returns `true` if the request succeeds; otherwise, it returns an error. |

### `DeleteFleets`

- Deletes the specified EC2 Fleet request.<br>After you delete an EC2 Fleet request, it launches no new instances.<br>You must also specify whether a deleted EC2 Fleet request should terminate its instances. If you choose to terminate the instances, the EC2 Fleet request enters the `deleted_terminating` state. Otherwise, it enters the `deleted_running` state, and the instances continue to run until they are interrupted or you terminate them manually.<br>A deleted `instant` fleet with running instances is not supported. When you delete an `instant` fleet, Amazon EC2 automatically terminates all its instances. For fleets with more than 1000 instances, the deletion request might fail. If your fleet has more than 1000 instances, first terminate most of the instances manually, leaving 1000 or fewer. Then delete the fleet, and the remaining instances will be terminated automatically.<br>Important:<br>Terminating an instance is permanent and irreversible.<br>After you terminate an instance, you can no longer connect to it, and it can't be recovered. All attached Amazon EBS volumes that are configured to be deleted on termination are also permanently deleted and can't be recovered. All data stored on instance store volumes is permanently lost. For more information, see [How instance termination works](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/how-ec2-instance-termination-works.html).<br>Before you terminate an instance, ensure that you have backed up all data that you need to retain after the termination to persistent storage.<br>Restrictions<br>- You can delete up to 25 fleets of type `instant` in a single request.<br>- You can delete up to 100 fleets of type `maintain` or `request` in a single request.<br>- You can delete up to 125 fleets in a single request, provided you do not exceed the quota for each fleet type, as specified above.<br>- If you exceed the specified number of fleets to delete, no fleets are deleted.<br>For more information, see [Delete an EC2 Fleet request and the instances in the fleet](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/delete-fleet.html) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=DeleteFleets`
- CLI: `aws ec2 delete-fleets`
- boto3: `delete_fleets` (client `ec2`)
- IAM actions: `ec2:DeleteFleets`

Request (`DeleteFleetsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `FleetIds` | list<string> | yes |  | The IDs of the EC2 Fleets.<br>Constraints: In a single request, you can specify up to 25 `instant` fleet IDs and up to 100 `maintain` or `request` fleet IDs. |
| `TerminateInstances` | boolean | yes |  | Indicates whether to terminate the associated instances when the EC2 Fleet is deleted. The default is to terminate the instances.<br>To let the instances continue to run after the EC2 Fleet is deleted, specify `no-terminate-instances`. Supported only for fleets of type `maintain` and `request`.<br>For `instant` fleets, you cannot specify `NoTerminateInstances`. A deleted `instant` fleet with running instances is not supported. |

Response (`DeleteFleetsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SuccessfulFleetDeletions` | list<[DeleteFleetSuccessItem](shapes-3.md#deletefleetsuccessitem)> |  | Information about the EC2 Fleets that are successfully deleted. |
| `UnsuccessfulFleetDeletions` | list<[DeleteFleetErrorItem](shapes-2.md#deletefleeterroritem)> |  | Information about the EC2 Fleets that are not successfully deleted. |

### `DeleteFlowLogs`

- Deletes one or more flow logs.
- HTTP: `POST /` with `Action=DeleteFlowLogs`
- CLI: `aws ec2 delete-flow-logs`
- boto3: `delete_flow_logs` (client `ec2`)
- IAM actions: `ec2:DeleteFlowLogs`

Request (`DeleteFlowLogsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `FlowLogIds` | list<string> | yes |  | One or more flow log IDs.<br>Constraint: Maximum of 1000 flow log IDs. |

Response (`DeleteFlowLogsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Unsuccessful` | list<[UnsuccessfulItem](shapes-13.md#unsuccessfulitem)> |  | Information about the flow logs that could not be deleted successfully. |

### `DeleteFpgaImage`

- Deletes the specified Amazon FPGA Image (AFI).
- HTTP: `POST /` with `Action=DeleteFpgaImage`
- CLI: `aws ec2 delete-fpga-image`
- boto3: `delete_fpga_image` (client `ec2`)
- IAM actions: `ec2:DeleteFpgaImage`

Request (`DeleteFpgaImageRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `FpgaImageId` | string | yes |  | The ID of the AFI. |

Response (`DeleteFpgaImageResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Return` | boolean |  | Is `true` if the request succeeds, and an error otherwise. |

### `DeleteImageUsageReport`

- Deletes the specified image usage report.<br>For more information, see [View your AMI usage](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/your-ec2-ami-usage.html) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=DeleteImageUsageReport`
- CLI: `aws ec2 delete-image-usage-report`
- boto3: `delete_image_usage_report` (client `ec2`)
- IAM actions: `ec2:DeleteImageUsageReport`

Request (`DeleteImageUsageReportRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReportId` | string | yes |  | The ID of the report to delete. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DeleteImageUsageReportResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Return` | boolean |  | Returns `true` if the request succeeds; otherwise, it returns an error. |

### `DeleteInstanceConnectEndpoint`

- Deletes the specified EC2 Instance Connect Endpoint.
- HTTP: `POST /` with `Action=DeleteInstanceConnectEndpoint`
- CLI: `aws ec2 delete-instance-connect-endpoint`
- boto3: `delete_instance_connect_endpoint` (client `ec2`)
- IAM actions: `ec2:DeleteInstanceConnectEndpoint`

Request (`DeleteInstanceConnectEndpointRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `InstanceConnectEndpointId` | string | yes |  | The ID of the EC2 Instance Connect Endpoint to delete. |

Response (`DeleteInstanceConnectEndpointResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InstanceConnectEndpoint` | [Ec2InstanceConnectEndpoint](shapes-11.md#ec2instanceconnectendpoint) |  | Information about the EC2 Instance Connect Endpoint. |

### `DeleteInstanceEventWindow`

- Deletes the specified event window.<br>For more information, see [Define event windows for scheduled events](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/event-windows.html) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=DeleteInstanceEventWindow`
- CLI: `aws ec2 delete-instance-event-window`
- boto3: `delete_instance_event_window` (client `ec2`)
- IAM actions: `ec2:DeleteInstanceEventWindow`

Request (`DeleteInstanceEventWindowRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `ForceDelete` | boolean | no |  | Specify `true` to force delete the event window. Use the force delete parameter if the event window is currently associated with targets. |
| `InstanceEventWindowId` | string | yes |  | The ID of the event window. |

Response (`DeleteInstanceEventWindowResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InstanceEventWindowState` | [InstanceEventWindowStateChange](shapes-4.md#instanceeventwindowstatechange) |  | The state of the event window. |

### `DeleteInternetGateway`

- Deletes the specified internet gateway. You must detach the internet gateway from the VPC before you can delete it.
- HTTP: `POST /` with `Action=DeleteInternetGateway`
- CLI: `aws ec2 delete-internet-gateway`
- boto3: `delete_internet_gateway` (client `ec2`)
- IAM actions: `ec2:DeleteInternetGateway`

Request (`DeleteInternetGatewayRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `InternetGatewayId` | string | yes |  | The ID of the internet gateway. |

Response: none

Example from the model (`smithy.api#examples` of `DeleteInternetGateway`, lines 34204-34210 of the model file, verbatim): To delete an Internet gateway

```json
          {
            "title": "To delete an Internet gateway",
            "documentation": "This example deletes the specified Internet gateway.",
            "input": {
              "InternetGatewayId": "igw-c0a643a9"
            }
          }
```

### `DeleteIpam`

- Delete an IPAM. Deleting an IPAM removes all monitored data associated with the IPAM including the historical data for CIDRs.<br>For more information, see [Delete an IPAM](https://docs.aws.amazon.com/vpc/latest/ipam/delete-ipam.html) in the Amazon VPC IPAM User Guide.
- HTTP: `POST /` with `Action=DeleteIpam`
- CLI: `aws ec2 delete-ipam`
- boto3: `delete_ipam` (client `ec2`)
- IAM actions: `ec2:DeleteIpam`

Request (`DeleteIpamRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `IpamId` | string | yes |  | The ID of the IPAM to delete. |
| `Cascade` | boolean | no |  | Enables you to quickly delete an IPAM, private scopes, pools in private scopes, and any allocations in the pools in private scopes. You cannot delete the IPAM with this option if there is a pool in your public scope. If you use this option, IPAM does the following:<br>- Deallocates any CIDRs allocated to VPC resources (such as VPCs) in pools in private scopes.<br>Note:<br>No VPC resources are deleted as a result of enabling this option. The CIDR associated with the resource will no longer be allocated from an IPAM pool, but the CIDR itself will remain unchanged.<br>- Deprovisions all IPv4 CIDRs provisioned to IPAM pools in private scopes.<br>- Deletes all IPAM pools in private scopes.<br>- Deletes all non-default private scopes in the IPAM.<br>- Deletes the default public and private scopes and the IPAM. |

Response (`DeleteIpamResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Ipam` | [Ipam](shapes-11.md#ipam) |  | Information about the results of the deletion. |

### `DeleteIpamExternalResourceVerificationToken`

- Delete a verification token.<br>A verification token is an Amazon Web Services-generated random value that you can use to prove ownership of an external resource. For example, you can use a verification token to validate that you control a public IP address range when you bring an IP address range to Amazon Web Services (BYOIP).
- HTTP: `POST /` with `Action=DeleteIpamExternalResourceVerificationToken`
- CLI: `aws ec2 delete-ipam-external-resource-verification-token`
- boto3: `delete_ipam_external_resource_verification_token` (client `ec2`)
- IAM actions: `ec2:DeleteIpamExternalResourceVerificationToken`

Request (`DeleteIpamExternalResourceVerificationTokenRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `IpamExternalResourceVerificationTokenId` | string | yes |  | The token ID. |

Response (`DeleteIpamExternalResourceVerificationTokenResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IpamExternalResourceVerificationToken` | [IpamExternalResourceVerificationToken](shapes-12.md#ipamexternalresourceverificationtoken) |  | The verification token. |

### `DeleteIpamInternetRegistryAssociation`

- Deletes an IPAM internet registry association. Before deleting, you must remove all routing policy registrations associated with the internet registry.
- HTTP: `POST /` with `Action=DeleteIpamInternetRegistryAssociation`
- CLI: `aws ec2 delete-ipam-internet-registry-association`
- boto3: `delete_ipam_internet_registry_association` (client `ec2`)
- IAM actions: `ec2:DeleteIpamInternetRegistryAssociation`

Request (`DeleteIpamInternetRegistryAssociationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the operation, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `IpamInternetRegistryAssociationId` | string | yes |  | The ID of the IPAM internet registry association to delete. |

Response (`DeleteIpamInternetRegistryAssociationResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IpamInternetRegistryAssociation` | [IpamInternetRegistryAssociation](shapes-11.md#ipaminternetregistryassociation) |  | Information about the deleted internet registry association. |

### `DeleteIpamPolicy`

- Deletes an IPAM policy.<br>An IPAM policy is a set of rules that define how public IPv4 addresses from IPAM pools are allocated to Amazon Web Services resources. Each rule maps an Amazon Web Services service to IPAM pools that the service will use to get IP addresses. A single policy can have multiple rules and be applied to multiple Amazon Web Services Regions. If the IPAM pool run out of addresses then the services fallback to Amazon-provided IP addresses. A policy can be applied to an individual Amazon Web Services account or an entity within Amazon Web Services Organizations.
- HTTP: `POST /` with `Action=DeleteIpamPolicy`
- CLI: `aws ec2 delete-ipam-policy`
- boto3: `delete_ipam_policy` (client `ec2`)
- IAM actions: `ec2:DeleteIpamPolicy`

Request (`DeleteIpamPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `IpamPolicyId` | string | yes |  | The ID of the IPAM policy to delete. |

Response (`DeleteIpamPolicyResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IpamPolicy` | [IpamPolicy](shapes-11.md#ipampolicy) |  | Information about the deleted IPAM policy.<br>An IPAM policy is a set of rules that define how public IPv4 addresses from IPAM pools are allocated to Amazon Web Services resources. Each rule maps an Amazon Web Services service to IPAM pools that the service will use to get IP addresses. A single policy can have multiple rules and be applied to multiple Amazon Web Services Regions. If the IPAM pool run out of addresses then the services fallback to Amazon-provided IP addresses. A policy can be applied to an individual Amazon Web Services account or an entity within Amazon Web Services Organizations. |

### `DeleteIpamPool`

- Delete an IPAM pool.<br>Note:<br>You cannot delete an IPAM pool if there are allocations in it or CIDRs provisioned to it. To release allocations, see [ReleaseIpamPoolAllocation](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_ReleaseIpamPoolAllocation.html). To deprovision pool CIDRs, see [DeprovisionIpamPoolCidr](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_DeprovisionIpamPoolCidr.html).<br>For more information, see [Delete a pool](https://docs.aws.amazon.com/vpc/latest/ipam/delete-pool-ipam.html) in the Amazon VPC IPAM User Guide.
- HTTP: `POST /` with `Action=DeleteIpamPool`
- CLI: `aws ec2 delete-ipam-pool`
- boto3: `delete_ipam_pool` (client `ec2`)
- IAM actions: `ec2:DeleteIpamPool`

Request (`DeleteIpamPoolRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `IpamPoolId` | string | yes |  | The ID of the pool to delete. |
| `Cascade` | boolean | no |  | Enables you to quickly delete an IPAM pool and all resources within that pool, including provisioned CIDRs, allocations, and other pools.<br>Important:<br>You can only use this option to delete pools in the private scope or pools in the public scope with a source resource. A source resource is a resource used to provision CIDRs to a resource planning pool. |

Response (`DeleteIpamPoolResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IpamPool` | [IpamPool](shapes-11.md#ipampool) |  | Information about the results of the deletion. |

### `DeleteIpamPrefixListResolver`

- Deletes an IPAM prefix list resolver. Before deleting a resolver, you must first delete all resolver targets associated with it.
- HTTP: `POST /` with `Action=DeleteIpamPrefixListResolver`
- CLI: `aws ec2 delete-ipam-prefix-list-resolver`
- boto3: `delete_ipam_prefix_list_resolver` (client `ec2`)
- IAM actions: `ec2:DeleteIpamPrefixListResolver`

Request (`DeleteIpamPrefixListResolverRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `IpamPrefixListResolverId` | string | yes |  | The ID of the IPAM prefix list resolver to delete. |

Response (`DeleteIpamPrefixListResolverResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IpamPrefixListResolver` | [IpamPrefixListResolver](shapes-11.md#ipamprefixlistresolver) |  | Information about the IPAM prefix list resolver that was deleted. |

### `DeleteIpamPrefixListResolverTarget`

- Deletes an IPAM prefix list resolver target. This removes the association between the resolver and the managed prefix list, stopping automatic CIDR synchronization.<br>For more information about IPAM prefix list resolver, see [Automate prefix list updates with IPAM](https://docs.aws.amazon.com/vpc/latest/ipam/automate-prefix-list-updates.html) in the Amazon VPC IPAM User Guide.
- HTTP: `POST /` with `Action=DeleteIpamPrefixListResolverTarget`
- CLI: `aws ec2 delete-ipam-prefix-list-resolver-target`
- boto3: `delete_ipam_prefix_list_resolver_target` (client `ec2`)
- IAM actions: `ec2:DeleteIpamPrefixListResolverTarget`

Request (`DeleteIpamPrefixListResolverTargetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `IpamPrefixListResolverTargetId` | string | yes |  | The ID of the IPAM prefix list resolver target to delete. |

Response (`DeleteIpamPrefixListResolverTargetResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IpamPrefixListResolverTarget` | [IpamPrefixListResolverTarget](shapes-11.md#ipamprefixlistresolvertarget) |  | Information about the IPAM prefix list resolver target that was deleted. |

### `DeleteIpamResourceDiscovery`

- Deletes an IPAM resource discovery. A resource discovery is an IPAM component that enables IPAM to manage and monitor resources that belong to the owning account.
- HTTP: `POST /` with `Action=DeleteIpamResourceDiscovery`
- CLI: `aws ec2 delete-ipam-resource-discovery`
- boto3: `delete_ipam_resource_discovery` (client `ec2`)
- IAM actions: `ec2:DeleteIpamResourceDiscovery`

Request (`DeleteIpamResourceDiscoveryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `IpamResourceDiscoveryId` | string | yes |  | The IPAM resource discovery ID. |

Response (`DeleteIpamResourceDiscoveryResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IpamResourceDiscovery` | [IpamResourceDiscovery](shapes-11.md#ipamresourcediscovery) |  | The IPAM resource discovery. |

### `DeleteIpamRoutingPolicyRegistration`

- Deletes a routing policy registration for a specified CIDR prefix.
- HTTP: `POST /` with `Action=DeleteIpamRoutingPolicyRegistration`
- CLI: `aws ec2 delete-ipam-routing-policy-registration`
- boto3: `delete_ipam_routing_policy_registration` (client `ec2`)
- IAM actions: `ec2:DeleteIpamRoutingPolicyRegistration`

Request (`DeleteIpamRoutingPolicyRegistrationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the operation, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `IpamInternetRegistryAssociationId` | string | yes |  | The ID of the IPAM internet registry association. |
| `Cidr` | string | yes |  | The IP address prefix in CIDR notation identifying the routing policy registration to delete. |
| `Force` | boolean | no |  | Forces the deletion even if it conflicts with an announced route. Default: `false`. |
| `ClientToken` | string | no |  | A unique, case-sensitive identifier to ensure that the operation completes no more than one time. If this token matches a previous request, the operation ignores the request, but does not return an error. |

Response (`DeleteIpamRoutingPolicyRegistrationResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IpamRoutingPolicyRegistrationDelta` | [IpamRoutingPolicyRegistrationDelta](shapes-6.md#ipamroutingpolicyregistrationdelta) |  | Information about the routing policy registration delta created by this deletion. |

### `DeleteIpamScope`

- Delete the scope for an IPAM. You cannot delete the default scopes.<br>For more information, see [Delete a scope](https://docs.aws.amazon.com/vpc/latest/ipam/delete-scope-ipam.html) in the Amazon VPC IPAM User Guide.
- HTTP: `POST /` with `Action=DeleteIpamScope`
- CLI: `aws ec2 delete-ipam-scope`
- boto3: `delete_ipam_scope` (client `ec2`)
- IAM actions: `ec2:DeleteIpamScope`

Request (`DeleteIpamScopeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `IpamScopeId` | string | yes |  | The ID of the scope to delete. |

Response (`DeleteIpamScopeResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IpamScope` | [IpamScope](shapes-11.md#ipamscope) |  | Information about the results of the deletion. |

### `DeleteKeyPair`

- Deletes the specified key pair, by removing the public key from Amazon EC2.
- HTTP: `POST /` with `Action=DeleteKeyPair`
- CLI: `aws ec2 delete-key-pair`
- boto3: `delete_key_pair` (client `ec2`)
- IAM actions: `ec2:DeleteKeyPair`

Request (`DeleteKeyPairRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyName` | string | no |  | The name of the key pair. |
| `KeyPairId` | string | no |  | The ID of the key pair. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DeleteKeyPairResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Return` | boolean |  | Is `true` if the request succeeds, and an error otherwise. |
| `KeyPairId` | string |  | The ID of the key pair. |

Example from the model (`smithy.api#examples` of `DeleteKeyPair`, lines 34784-34790 of the model file, verbatim): To delete a key pair

```json
          {
            "title": "To delete a key pair",
            "documentation": "This example deletes the specified key pair.",
            "input": {
              "KeyName": "my-key-pair"
            }
          }
```

### `DeleteLaunchTemplate`

- Deletes a launch template. Deleting a launch template deletes all of its versions.
- HTTP: `POST /` with `Action=DeleteLaunchTemplate`
- CLI: `aws ec2 delete-launch-template`
- boto3: `delete_launch_template` (client `ec2`)
- IAM actions: `ec2:DeleteLaunchTemplate`

Request (`DeleteLaunchTemplateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `LaunchTemplateId` | string | no |  | The ID of the launch template.<br>You must specify either the launch template ID or the launch template name, but not both. |
| `LaunchTemplateName` | string | no | length 3..128; pattern `^[a-zA-Z0-9\(\)\.\-/_]+$` | The name of the launch template.<br>You must specify either the launch template ID or the launch template name, but not both. |

Response (`DeleteLaunchTemplateResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LaunchTemplate` | [LaunchTemplate](shapes-11.md#launchtemplate) |  | Information about the launch template. |

Example from the model (`smithy.api#examples` of `DeleteLaunchTemplate`, lines 34857-34873 of the model file, verbatim): To delete a launch template

```json
          {
            "title": "To delete a launch template",
            "documentation": "This example deletes the specified launch template.",
            "input": {
              "LaunchTemplateId": "lt-0abcd290751193123"
            },
            "output": {
              "LaunchTemplate": {
                "LatestVersionNumber": 2,
                "LaunchTemplateId": "lt-0abcd290751193123",
                "LaunchTemplateName": "my-template",
                "DefaultVersionNumber": 2,
                "CreatedBy": "arn:aws:iam::123456789012:root",
                "CreateTime": "2017-11-23T16:46:25.000Z"
              }
            }
          }
```

### `DeleteLaunchTemplateVersions`

- Deletes one or more versions of a launch template.<br>You can't delete the default version of a launch template; you must first assign a different version as the default. If the default version is the only version for the launch template, you must delete the entire launch template using DeleteLaunchTemplate.<br>You can delete up to 200 launch template versions in a single request. To delete more than 200 versions in a single request, use DeleteLaunchTemplate, which deletes the launch template and all of its versions.<br>For more information, see [Delete a launch template version](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/delete-launch-template.html#delete-launch-template-version) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=DeleteLaunchTemplateVersions`
- CLI: `aws ec2 delete-launch-template-versions`
- boto3: `delete_launch_template_versions` (client `ec2`)
- IAM actions: `ec2:DeleteLaunchTemplateVersions`

Request (`DeleteLaunchTemplateVersionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `LaunchTemplateId` | string | no |  | The ID of the launch template.<br>You must specify either the launch template ID or the launch template name, but not both. |
| `LaunchTemplateName` | string | no | length 3..128; pattern `^[a-zA-Z0-9\(\)\.\-/_]+$` | The name of the launch template.<br>You must specify either the launch template ID or the launch template name, but not both. |
| `Versions` | list<string> | yes |  | The version numbers of one or more launch template versions to delete. You can specify up to 200 launch template version numbers. |

Response (`DeleteLaunchTemplateVersionsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SuccessfullyDeletedLaunchTemplateVersions` | list<[DeleteLaunchTemplateVersionsResponseSuccessItem](shapes-2.md#deletelaunchtemplateversionsresponsesuccessitem)> |  | Information about the launch template versions that were successfully deleted. |
| `UnsuccessfullyDeletedLaunchTemplateVersions` | list<[DeleteLaunchTemplateVersionsResponseErrorItem](shapes-9.md#deletelaunchtemplateversionsresponseerroritem)> |  | Information about the launch template versions that could not be deleted. |

Example from the model (`smithy.api#examples` of `DeleteLaunchTemplateVersions`, lines 34930-34949 of the model file, verbatim): To delete a launch template version

```json
          {
            "title": "To delete a launch template version",
            "documentation": "This example deletes the specified launch template version.",
            "input": {
              "LaunchTemplateId": "lt-0abcd290751193123",
              "Versions": [
                "1"
              ]
            },
            "output": {
              "SuccessfullyDeletedLaunchTemplateVersions": [
                {
                  "LaunchTemplateName": "my-template",
                  "VersionNumber": 1,
                  "LaunchTemplateId": "lt-0abcd290751193123"
                }
              ],
              "UnsuccessfullyDeletedLaunchTemplateVersions": []
            }
          }
```

### `DeleteLocalGatewayRoute`

- Deletes the specified route from the specified local gateway route table.
- HTTP: `POST /` with `Action=DeleteLocalGatewayRoute`
- CLI: `aws ec2 delete-local-gateway-route`
- boto3: `delete_local_gateway_route` (client `ec2`)
- IAM actions: `ec2:DeleteLocalGatewayRoute`

Request (`DeleteLocalGatewayRouteRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DestinationCidrBlock` | string | no |  | The CIDR range for the route. This must match the CIDR for the route exactly. |
| `LocalGatewayRouteTableId` | string | yes |  | The ID of the local gateway route table. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `DestinationPrefixListId` | string | no |  | Use a prefix list in place of `DestinationCidrBlock`. You cannot use `DestinationPrefixListId` and `DestinationCidrBlock` in the same request. |

Response (`DeleteLocalGatewayRouteResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Route` | [LocalGatewayRoute](shapes-7.md#localgatewayroute) |  | Information about the route. |

### `DeleteLocalGatewayRouteTable`

- Deletes a local gateway route table.
- HTTP: `POST /` with `Action=DeleteLocalGatewayRouteTable`
- CLI: `aws ec2 delete-local-gateway-route-table`
- boto3: `delete_local_gateway_route_table` (client `ec2`)
- IAM actions: `ec2:DeleteLocalGatewayRouteTable`

Request (`DeleteLocalGatewayRouteTableRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LocalGatewayRouteTableId` | string | yes |  | The ID of the local gateway route table. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DeleteLocalGatewayRouteTableResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LocalGatewayRouteTable` | [LocalGatewayRouteTable](shapes-11.md#localgatewayroutetable) |  | Information about the local gateway route table. |

### `DeleteLocalGatewayRouteTableVirtualInterfaceGroupAssociation`

- Deletes a local gateway route table virtual interface group association.
- HTTP: `POST /` with `Action=DeleteLocalGatewayRouteTableVirtualInterfaceGroupAssociation`
- CLI: `aws ec2 delete-local-gateway-route-table-virtual-interface-group-association`
- boto3: `delete_local_gateway_route_table_virtual_interface_group_association` (client `ec2`)
- IAM actions: `ec2:DeleteLocalGatewayRouteTableVirtualInterfaceGroupAssociation`

Request (`DeleteLocalGatewayRouteTableVirtualInterfaceGroupAssociationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LocalGatewayRouteTableVirtualInterfaceGroupAssociationId` | string | yes |  | The ID of the local gateway route table virtual interface group association. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DeleteLocalGatewayRouteTableVirtualInterfaceGroupAssociationResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LocalGatewayRouteTableVirtualInterfaceGroupAssociation` | [LocalGatewayRouteTableVirtualInterfaceGroupAssociation](shapes-11.md#localgatewayroutetablevirtualinterfacegroupassociation) |  | Information about the association. |

### `DeleteLocalGatewayRouteTableVpcAssociation`

- Deletes the specified association between a VPC and local gateway route table.
- HTTP: `POST /` with `Action=DeleteLocalGatewayRouteTableVpcAssociation`
- CLI: `aws ec2 delete-local-gateway-route-table-vpc-association`
- boto3: `delete_local_gateway_route_table_vpc_association` (client `ec2`)
- IAM actions: `ec2:DeleteLocalGatewayRouteTableVpcAssociation`

Request (`DeleteLocalGatewayRouteTableVpcAssociationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LocalGatewayRouteTableVpcAssociationId` | string | yes |  | The ID of the association. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DeleteLocalGatewayRouteTableVpcAssociationResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LocalGatewayRouteTableVpcAssociation` | [LocalGatewayRouteTableVpcAssociation](shapes-11.md#localgatewayroutetablevpcassociation) |  | Information about the association. |

### `DeleteLocalGatewayVirtualInterface`

- Deletes the specified local gateway virtual interface.
- HTTP: `POST /` with `Action=DeleteLocalGatewayVirtualInterface`
- CLI: `aws ec2 delete-local-gateway-virtual-interface`
- boto3: `delete_local_gateway_virtual_interface` (client `ec2`)
- IAM actions: `ec2:DeleteLocalGatewayVirtualInterface`

Request (`DeleteLocalGatewayVirtualInterfaceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LocalGatewayVirtualInterfaceId` | string | yes |  | The ID of the local virtual interface to delete. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DeleteLocalGatewayVirtualInterfaceResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LocalGatewayVirtualInterface` | [LocalGatewayVirtualInterface](shapes-11.md#localgatewayvirtualinterface) |  | Information about the deleted local gateway virtual interface. |

### `DeleteLocalGatewayVirtualInterfaceGroup`

- Delete the specified local gateway interface group.
- HTTP: `POST /` with `Action=DeleteLocalGatewayVirtualInterfaceGroup`
- CLI: `aws ec2 delete-local-gateway-virtual-interface-group`
- boto3: `delete_local_gateway_virtual_interface_group` (client `ec2`)
- IAM actions: `ec2:DeleteLocalGatewayVirtualInterfaceGroup`

Request (`DeleteLocalGatewayVirtualInterfaceGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LocalGatewayVirtualInterfaceGroupId` | string | yes |  | The ID of the local gateway virtual interface group to delete. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DeleteLocalGatewayVirtualInterfaceGroupResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LocalGatewayVirtualInterfaceGroup` | [LocalGatewayVirtualInterfaceGroup](shapes-11.md#localgatewayvirtualinterfacegroup) |  | Information about the deleted local gateway virtual interface group. |

### `DeleteManagedPrefixList`

- Deletes the specified managed prefix list. You must first remove all references to the prefix list in your resources.
- HTTP: `POST /` with `Action=DeleteManagedPrefixList`
- CLI: `aws ec2 delete-managed-prefix-list`
- boto3: `delete_managed_prefix_list` (client `ec2`)
- IAM actions: `ec2:DeleteManagedPrefixList`

Request (`DeleteManagedPrefixListRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `PrefixListId` | string | yes |  | The ID of the prefix list. |

Response (`DeleteManagedPrefixListResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PrefixList` | [ManagedPrefixList](shapes-11.md#managedprefixlist) |  | Information about the prefix list. |

### `DeleteMetricCategory`

- Deletes the specified metric category. Associations between the metric category and your instances are removed asynchronously.<br>For more information, see [Use metric categories for additional metrics](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/manage-detailed-monitoring.html#detailed-monitoring-metric-categories) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=DeleteMetricCategory`
- CLI: `aws ec2 delete-metric-category`
- boto3: `delete_metric_category` (client `ec2`)
- IAM actions: not listed in the Service Authorization Reference

Request (`DeleteMetricCategoryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MetricCategoryId` | string | yes |  | The ID of the metric category. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the operation, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DeleteMetricCategoryResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `MetricCategoryId` | string |  | The ID of the metric category that was deleted. |

### `DeleteNatGateway`

- Deletes the specified NAT gateway. Deleting a public NAT gateway disassociates its Elastic IP address, but does not release the address from your account. Deleting a NAT gateway does not delete any NAT gateway routes in your route tables.
- HTTP: `POST /` with `Action=DeleteNatGateway`
- CLI: `aws ec2 delete-nat-gateway`
- boto3: `delete_nat_gateway` (client `ec2`)
- IAM actions: `ec2:DeleteNatGateway`

Request (`DeleteNatGatewayRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `NatGatewayId` | string | yes |  | The ID of the NAT gateway. |

Response (`DeleteNatGatewayResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NatGatewayId` | string |  | The ID of the NAT gateway. |

Example from the model (`smithy.api#examples` of `DeleteNatGateway`, lines 35525-35534 of the model file, verbatim): To delete a NAT gateway

```json
          {
            "title": "To delete a NAT gateway",
            "documentation": "This example deletes the specified NAT gateway.",
            "input": {
              "NatGatewayId": "nat-04ae55e711cec5680"
            },
            "output": {
              "NatGatewayId": "nat-04ae55e711cec5680"
            }
          }
```

### `DeleteNetworkAcl`

- Deletes the specified network ACL. You can't delete the ACL if it's associated with any subnets. You can't delete the default network ACL.
- HTTP: `POST /` with `Action=DeleteNetworkAcl`
- CLI: `aws ec2 delete-network-acl`
- boto3: `delete_network_acl` (client `ec2`)
- IAM actions: `ec2:DeleteNetworkAcl`

Request (`DeleteNetworkAclRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `NetworkAclId` | string | yes |  | The ID of the network ACL. |

Response: none

Example from the model (`smithy.api#examples` of `DeleteNetworkAcl`, lines 35588-35594 of the model file, verbatim): To delete a network ACL

```json
          {
            "title": "To delete a network ACL",
            "documentation": "This example deletes the specified network ACL.",
            "input": {
              "NetworkAclId": "acl-5fb85d36"
            }
          }
```

### `DeleteNetworkAclEntry`

- Deletes the specified ingress or egress entry (rule) from the specified network ACL.
- HTTP: `POST /` with `Action=DeleteNetworkAclEntry`
- CLI: `aws ec2 delete-network-acl-entry`
- boto3: `delete_network_acl_entry` (client `ec2`)
- IAM actions: `ec2:DeleteNetworkAclEntry`

Request (`DeleteNetworkAclEntryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `NetworkAclId` | string | yes |  | The ID of the network ACL. |
| `RuleNumber` | integer | yes |  | The rule number of the entry to delete. |
| `Egress` | boolean | yes |  | Indicates whether the rule is an egress rule. |

Response: none

Example from the model (`smithy.api#examples` of `DeleteNetworkAclEntry`, lines 35609-35617 of the model file, verbatim): To delete a network ACL entry

```json
          {
            "title": "To delete a network ACL entry",
            "documentation": "This example deletes ingress rule number 100 from the specified network ACL.",
            "input": {
              "NetworkAclId": "acl-5fb85d36",
              "RuleNumber": 100,
              "Egress": true
            }
          }
```

### `DeleteNetworkInsightsAccessScope`

- Deletes the specified Network Access Scope.
- HTTP: `POST /` with `Action=DeleteNetworkInsightsAccessScope`
- CLI: `aws ec2 delete-network-insights-access-scope`
- boto3: `delete_network_insights_access_scope` (client `ec2`)
- IAM actions: `ec2:DeleteNetworkInsightsAccessScope`

Request (`DeleteNetworkInsightsAccessScopeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `NetworkInsightsAccessScopeId` | string | yes |  | The ID of the Network Access Scope. |

Response (`DeleteNetworkInsightsAccessScopeResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NetworkInsightsAccessScopeId` | string |  | The ID of the Network Access Scope. |

### `DeleteNetworkInsightsAccessScopeAnalysis`

- Deletes the specified Network Access Scope analysis.
- HTTP: `POST /` with `Action=DeleteNetworkInsightsAccessScopeAnalysis`
- CLI: `aws ec2 delete-network-insights-access-scope-analysis`
- boto3: `delete_network_insights_access_scope_analysis` (client `ec2`)
- IAM actions: `ec2:DeleteNetworkInsightsAccessScopeAnalysis`

Request (`DeleteNetworkInsightsAccessScopeAnalysisRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NetworkInsightsAccessScopeAnalysisId` | string | yes |  | The ID of the Network Access Scope analysis. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DeleteNetworkInsightsAccessScopeAnalysisResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NetworkInsightsAccessScopeAnalysisId` | string |  | The ID of the Network Access Scope analysis. |

### `DeleteNetworkInsightsAnalysis`

- Deletes the specified network insights analysis.
- HTTP: `POST /` with `Action=DeleteNetworkInsightsAnalysis`
- CLI: `aws ec2 delete-network-insights-analysis`
- boto3: `delete_network_insights_analysis` (client `ec2`)
- IAM actions: `ec2:DeleteNetworkInsightsAnalysis`

Request (`DeleteNetworkInsightsAnalysisRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `NetworkInsightsAnalysisId` | string | yes |  | The ID of the network insights analysis. |

Response (`DeleteNetworkInsightsAnalysisResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NetworkInsightsAnalysisId` | string |  | The ID of the network insights analysis. |

### `DeleteNetworkInsightsPath`

- Deletes the specified path.
- HTTP: `POST /` with `Action=DeleteNetworkInsightsPath`
- CLI: `aws ec2 delete-network-insights-path`
- boto3: `delete_network_insights_path` (client `ec2`)
- IAM actions: `ec2:DeleteNetworkInsightsPath`

Request (`DeleteNetworkInsightsPathRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `NetworkInsightsPathId` | string | yes |  | The ID of the path. |

Response (`DeleteNetworkInsightsPathResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NetworkInsightsPathId` | string |  | The ID of the path. |

### `DeleteNetworkInterface`

- Deletes the specified network interface. You must detach the network interface before you can delete it.
- HTTP: `POST /` with `Action=DeleteNetworkInterface`
- CLI: `aws ec2 delete-network-interface`
- boto3: `delete_network_interface` (client `ec2`)
- IAM actions: `ec2:DeleteNetworkInterface`

Request (`DeleteNetworkInterfaceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `NetworkInterfaceId` | string | yes |  | The ID of the network interface. |

Response: none

Example from the model (`smithy.api#examples` of `DeleteNetworkInterface`, lines 35904-35910 of the model file, verbatim): To delete a network interface

```json
          {
            "title": "To delete a network interface",
            "documentation": "This example deletes the specified network interface.",
            "input": {
              "NetworkInterfaceId": "eni-e5aa89a3"
            }
          }
```

### `DeleteNetworkInterfacePermission`

- Deletes a permission for a network interface. By default, you cannot delete the permission if the account for which you're removing the permission has attached the network interface to an instance. However, you can force delete the permission, regardless of any attachment.
- HTTP: `POST /` with `Action=DeleteNetworkInterfacePermission`
- CLI: `aws ec2 delete-network-interface-permission`
- boto3: `delete_network_interface_permission` (client `ec2`)
- IAM actions: `ec2:DeleteNetworkInterfacePermission`

Request (`DeleteNetworkInterfacePermissionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NetworkInterfacePermissionId` | string | yes |  | The ID of the network interface permission. |
| `Force` | boolean | no |  | Specify `true` to remove the permission even if the network interface is attached to an instance. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DeleteNetworkInterfacePermissionResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Return` | boolean |  | Is `true` if the request succeeds and an error otherwise. |

### `DeleteNetworkingFlexCostAllocationPolicies`

- Deletes one or more flex cost allocation policies.
- HTTP: `POST /` with `Action=DeleteNetworkingFlexCostAllocationPolicies`
- CLI: `aws ec2 delete-networking-flex-cost-allocation-policies`
- boto3: `delete_networking_flex_cost_allocation_policies` (client `ec2`)
- IAM actions: not listed in the Service Authorization Reference

Request (`DeleteNetworkingFlexCostAllocationPoliciesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FcaPolicyIds` | list<string> | yes | length 1..50 | The IDs of the flex cost allocation policies to delete. You can specify up to 50 policy IDs. This parameter is required. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DeleteNetworkingFlexCostAllocationPoliciesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Successful` | list<string> | length 1..50 | The IDs of the policies that were successfully deleted. |
| `Failed` | list<[FlexCostAllocationOperationFailure](shapes-3.md#flexcostallocationoperationfailure)> |  | Information about the policies that could not be deleted. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ec2/service/2016-11-15/ec2-2016-11-15.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ec2.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/ec2/2016-11-15/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published (counts for the whole service): the Service Authorization Reference JSON maps 5 operation(s) of this service to IAM actions that the documentation does not map (shown as "not listed"). The JSON states no license, so it is used only for a local cross-check and nothing from it is shown.
- Source: https://docs.aws.amazon.com/cli/latest/reference/ec2/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
