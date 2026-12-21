---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ec2/service/2016-11-15/ec2-2016-11-15.json
---

# Amazon Elastic Compute Cloud operations (ec2) (part 7/19)

## Signature / Usage

Operations of `ec2` (sdkId `EC2`, protocol `ec2Query`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `DeleteVpnConnectionRoute`

- Deletes the specified static route associated with a VPN connection between an existing virtual private gateway and a VPN customer gateway. The static route allows traffic to be routed from the virtual private gateway to the VPN customer gateway.
- HTTP: `POST /` with `Action=DeleteVpnConnectionRoute`
- CLI: `aws ec2 delete-vpn-connection-route`
- boto3: `delete_vpn_connection_route` (client `ec2`)
- IAM actions: `ec2:DeleteVpnConnectionRoute`

Request (`DeleteVpnConnectionRouteRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DestinationCidrBlock` | string | yes |  | The CIDR block associated with the local subnet of the customer network. |
| `VpnConnectionId` | string | yes |  | The ID of the VPN connection. |

Response: none

### `DeleteVpnGateway`

- Deletes the specified virtual private gateway. You must first detach the virtual private gateway from the VPC. Note that you don't need to delete the virtual private gateway if you plan to delete and recreate the VPN connection between your VPC and your network.
- HTTP: `POST /` with `Action=DeleteVpnGateway`
- CLI: `aws ec2 delete-vpn-gateway`
- boto3: `delete_vpn_gateway` (client `ec2`)
- IAM actions: `ec2:DeleteVpnGateway`

Request (`DeleteVpnGatewayRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpnGatewayId` | string | yes |  | The ID of the virtual private gateway. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response: none

### `DeprovisionByoipCidr`

- Releases the specified address range that you provisioned for use with your Amazon Web Services resources through bring your own IP addresses (BYOIP) and deletes the corresponding address pool.<br>Before you can release an address range, you must stop advertising it and you must not have any IP addresses allocated from its address range.
- HTTP: `POST /` with `Action=DeprovisionByoipCidr`
- CLI: `aws ec2 deprovision-byoip-cidr`
- boto3: `deprovision_byoip_cidr` (client `ec2`)
- IAM actions: `ec2:DeprovisionByoipCidr`

Request (`DeprovisionByoipCidrRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Cidr` | string | yes |  | The address range, in CIDR notation. The prefix must be the same prefix that you specified when you provisioned the address range. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DeprovisionByoipCidrResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ByoipCidr` | [ByoipCidr](shapes-1.md#byoipcidr) |  | Information about the address range. |

### `DeprovisionIpamByoasn`

- Deprovisions your Autonomous System Number (ASN) from your Amazon Web Services account. This action can only be called after any BYOIP CIDR associations are removed from your Amazon Web Services account with [DisassociateIpamByoasn](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_DisassociateIpamByoasn.html). For more information, see [Tutorial: Bring your ASN to IPAM](https://docs.aws.amazon.com/vpc/latest/ipam/tutorials-byoasn.html) in the Amazon VPC IPAM guide.
- HTTP: `POST /` with `Action=DeprovisionIpamByoasn`
- CLI: `aws ec2 deprovision-ipam-byoasn`
- boto3: `deprovision_ipam_byoasn` (client `ec2`)
- IAM actions: `ec2:DeprovisionIpamByoasn`

Request (`DeprovisionIpamByoasnRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `IpamId` | string | yes |  | The IPAM ID. |
| `Asn` | string | yes |  | An ASN. |

Response (`DeprovisionIpamByoasnResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Byoasn` | [Byoasn](shapes-1.md#byoasn) |  | An ASN and BYOIP CIDR association. |

### `DeprovisionIpamPoolCidr`

- Deprovision a CIDR provisioned from an IPAM pool. If you deprovision a CIDR from a pool that has a source pool, the CIDR is recycled back into the source pool. For more information, see [Deprovision pool CIDRs](https://docs.aws.amazon.com/vpc/latest/ipam/depro-pool-cidr-ipam.html) in the Amazon VPC IPAM User Guide.
- HTTP: `POST /` with `Action=DeprovisionIpamPoolCidr`
- CLI: `aws ec2 deprovision-ipam-pool-cidr`
- boto3: `deprovision_ipam_pool_cidr` (client `ec2`)
- IAM actions: `ec2:DeprovisionIpamPoolCidr`

Request (`DeprovisionIpamPoolCidrRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `IpamPoolId` | string | yes |  | The ID of the pool that has the CIDR you want to deprovision. |
| `Cidr` | string | no |  | The CIDR which you want to deprovision from the pool. |

Response (`DeprovisionIpamPoolCidrResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IpamPoolCidr` | [IpamPoolCidr](shapes-6.md#ipampoolcidr) |  | The deprovisioned pool CIDR. |

### `DeprovisionPublicIpv4PoolCidr`

- Deprovision a CIDR from a public IPv4 pool.
- HTTP: `POST /` with `Action=DeprovisionPublicIpv4PoolCidr`
- CLI: `aws ec2 deprovision-public-ipv4-pool-cidr`
- boto3: `deprovision_public_ipv4_pool_cidr` (client `ec2`)
- IAM actions: `ec2:DeprovisionPublicIpv4PoolCidr`

Request (`DeprovisionPublicIpv4PoolCidrRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `PoolId` | string | yes |  | The ID of the pool that you want to deprovision the CIDR from. |
| `Cidr` | string | yes |  | The CIDR you want to deprovision from the pool. |

Response (`DeprovisionPublicIpv4PoolCidrResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PoolId` | string |  | The ID of the pool that you deprovisioned the CIDR from. |
| `DeprovisionedAddresses` | list<string> |  | The deprovisioned CIDRs. |

### `DeregisterImage`

- Deregisters the specified AMI. A deregistered AMI can't be used to launch new instances.<br>If a deregistered EBS-backed AMI matches a Recycle Bin retention rule, it moves to the Recycle Bin for the specified retention period. It can be restored before its retention period expires, after which it is permanently deleted. If the deregistered AMI doesn't match a retention rule, it is permanently deleted immediately. For more information, see [Recover deleted Amazon EBS snapshots and EBS-backed AMIs with Recycle Bin](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/recycle-bin.html) in the Amazon EBS User Guide.<br>When deregistering an EBS-backed AMI, you can optionally delete its associated snapshots at the same time. However, if a snapshot is associated with multiple AMIs, it won't be deleted even if specified for deletion, although the AMI will still be deregistered.<br>Deregistering an AMI does not delete the following:<br>- Instances already launched from the AMI. You'll continue to incur usage costs for the instances until you terminate them.<br>- For EBS-backed AMIs: Snapshots that are associated with multiple AMIs. You'll continue to incur snapshot storage costs.<br>- For instance store-backed AMIs: The files uploaded to Amazon S3 during AMI creation. You'll continue to incur S3 storage costs.<br>For more information, see [Deregister an Amazon EC2 AMI](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/deregister-ami.html) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=DeregisterImage`
- CLI: `aws ec2 deregister-image`
- boto3: `deregister_image` (client `ec2`)
- IAM actions: `ec2:DeregisterImage`

Request (`DeregisterImageRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ImageId` | string | yes |  | The ID of the AMI. |
| `DeleteAssociatedSnapshots` | boolean | no |  | Specifies whether to delete the snapshots associated with the AMI during deregistration.<br>Note:<br>If a snapshot is associated with multiple AMIs, it is not deleted, regardless of this setting.<br>Default: The snapshots are not deleted. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DeregisterImageResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Return` | boolean |  | Returns `true` if the request succeeds; otherwise, it returns an error. |
| `DeleteSnapshotResults` | list<[DeleteSnapshotReturnCode](shapes-10.md#deletesnapshotreturncode)> |  | The deletion result for each snapshot associated with the AMI, including the snapshot ID and its success or error code. |

### `DeregisterInstanceEventNotificationAttributes`

- Deregisters tag keys to prevent tags that have the specified tag keys from being included in scheduled event notifications for resources in the Region.
- HTTP: `POST /` with `Action=DeregisterInstanceEventNotificationAttributes`
- CLI: `aws ec2 deregister-instance-event-notification-attributes`
- boto3: `deregister_instance_event_notification_attributes` (client `ec2`)
- IAM actions: `ec2:DeregisterInstanceEventNotificationAttributes`

Request (`DeregisterInstanceEventNotificationAttributesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `InstanceTagAttribute` | [DeregisterInstanceTagAttributeRequest](shapes-2.md#deregisterinstancetagattributerequest) | yes |  | Information about the tag keys to deregister. |

Response (`DeregisterInstanceEventNotificationAttributesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InstanceTagAttribute` | [InstanceTagNotificationAttribute](shapes-4.md#instancetagnotificationattribute) |  | The resulting set of tag keys. |

### `DeregisterTransitGatewayMulticastGroupMembers`

- Deregisters the specified members (network interfaces) from the transit gateway multicast group.
- HTTP: `POST /` with `Action=DeregisterTransitGatewayMulticastGroupMembers`
- CLI: `aws ec2 deregister-transit-gateway-multicast-group-members`
- boto3: `deregister_transit_gateway_multicast_group_members` (client `ec2`)
- IAM actions: `ec2:DeregisterTransitGatewayMulticastGroupMembers`

Request (`DeregisterTransitGatewayMulticastGroupMembersRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayMulticastDomainId` | string | no |  | The ID of the transit gateway multicast domain. |
| `GroupIpAddress` | string | no |  | The IP address assigned to the transit gateway multicast group. |
| `NetworkInterfaceIds` | list<string> | no |  | The IDs of the group members' network interfaces. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DeregisterTransitGatewayMulticastGroupMembersResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DeregisteredMulticastGroupMembers` | [TransitGatewayMulticastDeregisteredGroupMembers](shapes-12.md#transitgatewaymulticastderegisteredgroupmembers) |  | Information about the deregistered members. |

### `DeregisterTransitGatewayMulticastGroupSources`

- Deregisters the specified sources (network interfaces) from the transit gateway multicast group.
- HTTP: `POST /` with `Action=DeregisterTransitGatewayMulticastGroupSources`
- CLI: `aws ec2 deregister-transit-gateway-multicast-group-sources`
- boto3: `deregister_transit_gateway_multicast_group_sources` (client `ec2`)
- IAM actions: `ec2:DeregisterTransitGatewayMulticastGroupSources`

Request (`DeregisterTransitGatewayMulticastGroupSourcesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayMulticastDomainId` | string | no |  | The ID of the transit gateway multicast domain. |
| `GroupIpAddress` | string | no |  | The IP address assigned to the transit gateway multicast group. |
| `NetworkInterfaceIds` | list<string> | no |  | The IDs of the group sources' network interfaces. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DeregisterTransitGatewayMulticastGroupSourcesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DeregisteredMulticastGroupSources` | [TransitGatewayMulticastDeregisteredGroupSources](shapes-12.md#transitgatewaymulticastderegisteredgroupsources) |  | Information about the deregistered group sources. |

### `DescribeAccountAttributes`

- Describes attributes of your Amazon Web Services account. The following are the supported account attributes:<br>- `default-vpc`: The ID of the default VPC for your account, or `none`.<br>- `max-instances`: This attribute is no longer supported. The returned value does not reflect your actual vCPU limit for running On-Demand Instances. For more information, see [On-Demand Instance Limits](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-on-demand-instances.html#ec2-on-demand-instances-limits) in the Amazon Elastic Compute Cloud User Guide.<br>- `max-elastic-ips`: The maximum number of Elastic IP addresses that you can allocate.<br>- `supported-platforms`: This attribute is deprecated.<br>- `vpc-max-elastic-ips`: The maximum number of Elastic IP addresses that you can allocate.<br>- `vpc-max-security-groups-per-interface`: The maximum number of security groups that you can assign to a network interface.<br>Note:<br>The order of the elements in the response, including those within nested structures, might vary. Applications should not assume the elements appear in a particular order.
- HTTP: `POST /` with `Action=DescribeAccountAttributes`
- CLI: `aws ec2 describe-account-attributes`
- boto3: `describe_account_attributes` (client `ec2`)
- IAM actions: `ec2:DescribeAccountAttributes`

Request (`DescribeAccountAttributesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `AttributeNames` | list<[AccountAttributeName](shapes-1.md#accountattributename)> | no |  | The account attribute names. |

Response (`DescribeAccountAttributesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AccountAttributes` | list<[AccountAttribute](shapes-1.md#accountattribute)> |  | Information about the account attributes. |

Example from the model (`smithy.api#examples` of `DescribeAccountAttributes`, lines 40315-40338 of the model file, verbatim): To describe a single attribute for your AWS account

```json
          {
            "title": "To describe a single attribute for your AWS account",
            "documentation": "This example describes the supported-platforms attribute for your AWS account.",
            "input": {
              "AttributeNames": [
                "supported-platforms"
              ]
            },
            "output": {
              "AccountAttributes": [
                {
                  "AttributeName": "supported-platforms",
                  "AttributeValues": [
                    {
                      "AttributeValue": "EC2"
                    },
                    {
                      "AttributeValue": "VPC"
                    }
                  ]
                }
              ]
            }
          },
```

Example from the model (`smithy.api#examples` of `DescribeAccountAttributes`, lines 40339-40397 of the model file, verbatim): To describe all attributes for your AWS account

```json
          {
            "title": "To describe all attributes for your AWS account",
            "documentation": "This example describes the attributes for your AWS account.",
            "output": {
              "AccountAttributes": [
                {
                  "AttributeName": "supported-platforms",
                  "AttributeValues": [
                    {
                      "AttributeValue": "EC2"
                    },
                    {
                      "AttributeValue": "VPC"
                    }
                  ]
                },
                {
                  "AttributeName": "vpc-max-security-groups-per-interface",
                  "AttributeValues": [
                    {
                      "AttributeValue": "5"
                    }
                  ]
                },
                {
                  "AttributeName": "max-elastic-ips",
                  "AttributeValues": [
                    {
                      "AttributeValue": "5"
                    }
                  ]
                },
                {
                  "AttributeName": "max-instances",
                  "AttributeValues": [
                    {
                      "AttributeValue": "20"
                    }
                  ]
                },
                {
                  "AttributeName": "vpc-max-elastic-ips",
                  "AttributeValues": [
                    {
                      "AttributeValue": "5"
                    }
                  ]
                },
                {
                  "AttributeName": "default-vpc",
                  "AttributeValues": [
                    {
                      "AttributeValue": "none"
                    }
                  ]
                }
              ]
            }
          }
```

### `DescribeAccountVpcEncryptionControl`

- Describes the account-level VPC Encryption Control configuration for your account. VPC Encryption Control enables you to enforce encryption for all data in transit within and between VPCs to meet compliance requirements.<br>For more information, see [Enforce VPC encryption in transit](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-encryption-controls.html) in the Amazon VPC User Guide.
- HTTP: `POST /` with `Action=DescribeAccountVpcEncryptionControl`
- CLI: `aws ec2 describe-account-vpc-encryption-control`
- boto3: `describe_account_vpc_encryption_control` (client `ec2`)
- IAM actions: `ec2:DescribeAccountVpcEncryptionControl`

Request (`DescribeAccountVpcEncryptionControlRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DescribeAccountVpcEncryptionControlResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AccountVpcEncryptionControl` | [AccountVpcEncryptionControl](shapes-15.md#accountvpcencryptioncontrol) |  | Information about the account-level VPC Encryption Control configuration. |

### `DescribeAddressTransfers`

- Describes an Elastic IP address transfer. For more information, see [Transfer Elastic IP addresses](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-eips.html#transfer-EIPs-intro) in the Amazon VPC User Guide.<br>When you transfer an Elastic IP address, there is a two-step handshake between the source and transfer Amazon Web Services accounts. When the source account starts the transfer, the transfer account has seven days to accept the Elastic IP address transfer. During those seven days, the source account can view the pending transfer by using this action. After seven days, the transfer expires and ownership of the Elastic IP address returns to the source account. Accepted transfers are visible to the source account for 14 days after the transfers have been accepted.
- HTTP: `POST /` with `Action=DescribeAddressTransfers`
- CLI: `aws ec2 describe-address-transfers`
- boto3: `describe_address_transfers` (client `ec2`)
- IAM actions: `ec2:DescribeAddressTransfers`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `AddressTransfers`, pageSize `MaxResults`

Request (`DescribeAddressTransfersRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AllocationIds` | list<string> | no |  | The allocation IDs of Elastic IP addresses. |
| `NextToken` | string | no |  | Specify the pagination token from a previous request to retrieve the next page of results. |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of address transfers to return in one page of results. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DescribeAddressTransfersResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AddressTransfers` | list<[AddressTransfer](shapes-1.md#addresstransfer)> |  | The Elastic IP address transfer. |
| `NextToken` | string |  | Specify the pagination token from a previous request to retrieve the next page of results. |

### `DescribeAddresses`

- Describes the specified Elastic IP addresses or all of your Elastic IP addresses.
- HTTP: `POST /` with `Action=DescribeAddresses`
- CLI: `aws ec2 describe-addresses`
- boto3: `describe_addresses` (client `ec2`)
- IAM actions: `ec2:DescribeAddresses`

Request (`DescribeAddressesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PublicIps` | list<string> | no |  | One or more Elastic IP addresses.<br>Default: Describes all your Elastic IP addresses. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters. Filter names and values are case-sensitive.<br>- `allocation-id` - The allocation ID for the address.<br>- `association-id` - The association ID for the address.<br>- `instance-id` - The ID of the instance the address is associated with, if any.<br>- `network-border-group` - A unique set of Availability Zones, Local Zones, or Wavelength Zones from where Amazon Web Services advertises IP addresses.<br>- `network-interface-id` - The ID of the network interface that the address is associated with, if any.<br>- `network-interface-owner-id` - The Amazon Web Services account ID of the owner.<br>- `private-ip-address` - The private IP address associated with the Elastic IP address.<br>- `public-ip` - The Elastic IP address, or the carrier IP address.<br>- `tag`:\<key> - The key/value combination of a tag assigned to the resource. Use the tag key in the filter name and the tag value as the filter value. For example, to find all resources that have a tag with the key `Owner` and the value `TeamA`, specify `tag:Owner` for the filter name and `TeamA` for the filter value.<br>- `tag-key` - The key of a tag assigned to the resource. Use this filter to find all resources assigned a tag with a specific key, regardless of the tag value. |
| `AllocationIds` | list<string> | no |  | Information about the allocation IDs. |

Response (`DescribeAddressesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Addresses` | list<[Address](shapes-10.md#address)> |  | Information about the Elastic IP addresses. |

Example from the model (`smithy.api#examples` of `DescribeAddresses`, lines 40578-40600 of the model file, verbatim): To describe your Elastic IP addresses

```json
          {
            "title": "To describe your Elastic IP addresses",
            "documentation": "This example describes your Elastic IP addresses.",
            "output": {
              "Addresses": [
                {
                  "InstanceId": "i-1234567890abcdef0",
                  "PublicIp": "198.51.100.0",
                  "Domain": "standard"
                },
                {
                  "Domain": "vpc",
                  "InstanceId": "i-1234567890abcdef0",
                  "NetworkInterfaceId": "eni-12345678",
                  "AssociationId": "eipassoc-12345678",
                  "NetworkInterfaceOwnerId": "123456789012",
                  "PublicIp": "203.0.113.0",
                  "AllocationId": "eipalloc-12345678",
                  "PrivateIpAddress": "10.0.1.241"
                }
              ]
            }
          }
```

### `DescribeAddressesAttribute`

- Describes the attributes of the specified Elastic IP addresses. For requirements, see [Using reverse DNS for email applications](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/elastic-ip-addresses-eip.html#Using_Elastic_Addressing_Reverse_DNS).
- HTTP: `POST /` with `Action=DescribeAddressesAttribute`
- CLI: `aws ec2 describe-addresses-attribute`
- boto3: `describe_addresses_attribute` (client `ec2`)
- IAM actions: `ec2:DescribeAddressesAttribute`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Addresses`, pageSize `MaxResults`

Request (`DescribeAddressesAttributeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AllocationIds` | list<string> | no |  | [EC2-VPC] The allocation IDs. |
| `Attribute` | [AddressAttributeName](shapes-1.md#addressattributename) | no |  | The attribute of the IP address. |
| `NextToken` | string | no |  | The token for the next page of results. |
| `MaxResults` | integer | no | range 1..1000 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DescribeAddressesAttributeResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Addresses` | list<[AddressAttribute](shapes-8.md#addressattribute)> |  | Information about the IP addresses. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `DescribeAggregateIdFormat`

- Describes the longer ID format settings for all resource types in a specific Region. This request is useful for performing a quick audit to determine whether a specific Region is fully opted in for longer IDs (17-character IDs).<br>This request only returns information about resource types that support longer IDs.<br>The following resource types support longer IDs: `bundle` | `conversion-task` | `customer-gateway` | `dhcp-options` | `elastic-ip-allocation` | `elastic-ip-association` | `export-task` | `flow-log` | `image` | `import-task` | `instance` | `internet-gateway` | `network-acl` | `network-acl-association` | `network-interface` | `network-interface-attachment` | `prefix-list` | `reservation` | `route-table` | `route-table-association` | `security-group` | `snapshot` | `subnet` | `subnet-cidr-block-association` | `volume` | `vpc` | `vpc-cidr-block-association` | `vpc-endpoint` | `vpc-peering-connection` | `vpn-connection` | `vpn-gateway`.
- HTTP: `POST /` with `Action=DescribeAggregateIdFormat`
- CLI: `aws ec2 describe-aggregate-id-format`
- boto3: `describe_aggregate_id_format` (client `ec2`)
- IAM actions: `ec2:DescribeAggregateIdFormat`

Request (`DescribeAggregateIdFormatRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DescribeAggregateIdFormatResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `UseLongIdsAggregated` | boolean |  | Indicates whether all resource types in the Region are configured to use longer IDs. This value is only `true` if all users are configured to use longer IDs for all resources types in the Region. |
| `Statuses` | list<[IdFormat](shapes-4.md#idformat)> |  | Information about each resource's ID format. |

### `DescribeApplicationStatus`

- Describes the aggregated application health status for the specified instances. The following rules apply:<br>- The instance-level status is derived from all application status checks with the aggregation setting set to `included`.<br>- Use `DescribeApplicationStatusChecks` to view the configuration of individual checks.<br>- Use `EnableApplicationStatusCheckSuppression` to temporarily suppress health check results from affecting the instance-level status.
- HTTP: `POST /` with `Action=DescribeApplicationStatus`
- CLI: `aws ec2 describe-application-status`
- boto3: `describe_application_status` (client `ec2`)
- IAM actions: `ec2:DescribeApplicationStatus`

Request (`DescribeApplicationStatusRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceIds` | list<string> | no |  | The IDs of the instances for which to describe application status. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | The filters.<br>- `availability-zone-id` – The ID of the Availability Zone.<br>- `status` – The instance-level application status. For valid values and their meanings, see `ApplicationStatus`. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination). |
| `NextToken` | string | no |  | The token returned from a previous paginated request. Pagination continues from the end of the items returned by the previous request. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the operation, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DescribeApplicationStatusResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ApplicationStatuses` | [ApplicationStatusesResponseType](shapes-11.md#applicationstatusesresponsetype) |  | The application statuses for the specified instances. |
| `NextToken` | string |  | The token to include in another request to get the next page of items. This value is `null` when there are no more items to return. |

Example from the model (`smithy.api#examples` of `DescribeApplicationStatus`, lines 40799-40831 of the model file, verbatim): To describe application status for instances

```json
          {
            "title": "To describe application status for instances",
            "documentation": "This example describes the application status for the specified instance.",
            "input": {
              "InstanceIds": [
                "i-0123456789abcdef0"
              ]
            },
            "output": {
              "ApplicationStatuses": {
                "Instances": [
                  {
                    "InstanceId": "i-0123456789abcdef0",
                    "ApplicationStatus": {
                      "Status": "ok",
                      "Details": [
                        {
                          "ApplicationStatusCheckId": "asc-0123456789abcdef0",
                          "Aggregation": "included",
                          "Status": "passed",
                          "Reason": {
                            "Code": "ResponseCodeMatched",
                            "StatusCode": 200,
                            "Protocol": "HTTP"
                          }
                        }
                      ]
                    }
                  }
                ]
              }
            }
          },
```

Example from the model (`smithy.api#examples` of `DescribeApplicationStatus`, lines 40832-40874 of the model file, verbatim): To describe application status using filters

```json
          {
            "title": "To describe application status using filters",
            "documentation": "This example uses a filter to describe impaired application status in a specific Availability Zone.",
            "input": {
              "Filters": [
                {
                  "Name": "availability-zone-id",
                  "Values": [
                    "use1-az1"
                  ]
                },
                {
                  "Name": "status",
                  "Values": [
                    "impaired"
                  ]
                }
              ],
              "MaxResults": 10
            },
            "output": {
              "ApplicationStatuses": {
                "Instances": [
                  {
                    "InstanceId": "i-0123456789abcdef0",
                    "ApplicationStatus": {
                      "Status": "impaired",
                      "Details": [
                        {
                          "ApplicationStatusCheckId": "asc-0123456789abcdef0",
                          "Aggregation": "included",
                          "Status": "failed",
                          "Reason": {
                            "Code": "ConnectionTimeout"
                          }
                        }
                      ]
                    }
                  }
                ]
              }
            }
          }
```

### `DescribeApplicationStatusCheckAssociations`

- Describes the associations for one or more application status checks. For more information, see [Application status checks](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/monitoring-application-status-checks.html). To avoid timeouts and retrieve complete results, use the pagination parameters.<br>Note:<br>The order of the elements in the response, including those within nested structures, might vary.
- HTTP: `POST /` with `Action=DescribeApplicationStatusCheckAssociations`
- CLI: `aws ec2 describe-application-status-check-associations`
- boto3: `describe_application_status_check_associations` (client `ec2`)
- IAM actions: `ec2:DescribeApplicationStatusCheckAssociations`

Request (`DescribeApplicationStatusCheckAssociationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationStatusCheckIds` | list<string> | no |  | The IDs of the application status checks for which to describe associations. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | The filters to use to limit the results.<br>- `association-type` – The type of association. Valid values: `tag` and `instance-id`. |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination). |
| `NextToken` | string | no |  | The token returned from a previous paginated request. Pagination continues from the end of the items returned by the previous request. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the operation, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DescribeApplicationStatusCheckAssociationsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Associations` | list<[ApplicationStatusCheckAssociationObject](shapes-1.md#applicationstatuscheckassociationobject)> |  | The associations for the specified application status checks. |
| `NextToken` | string |  | The token to include in another request to get the next page of items. This value is `null` when there are no more items to return. |
| `Tags` | list<[Tag](shapes-10.md#tag)> |  | The tags associated with the application status checks. |

Example from the model (`smithy.api#examples` of `DescribeApplicationStatusCheckAssociations`, lines 40889-40914 of the model file, verbatim): To describe application status check associations

```json
          {
            "title": "To describe application status check associations",
            "documentation": "This example describes instance ID associations for the specified application status check.",
            "input": {
              "ApplicationStatusCheckIds": [
                "asc-0123456789abcdef0"
              ],
              "Filters": [
                {
                  "Name": "association-type",
                  "Values": [
                    "instance-id"
                  ]
                }
              ]
            },
            "output": {
              "Associations": [
                {
                  "ApplicationStatusCheckId": "asc-0123456789abcdef0",
                  "AssociationType": "instance-id",
                  "Value": "i-0123456789abcdef0"
                }
              ]
            }
          }
```

### `DescribeApplicationStatusChecks`

- Describes application status checks, including configuration details such as protocol, port, path, thresholds, and associations. Results are paginated. Use the `NextToken` parameter to retrieve additional results. The following rules apply:<br>- If you do not specify any application status check IDs, all checks in your account are returned.<br>- Use `DescribeApplicationStatus` to see the actual health status of instances.
- HTTP: `POST /` with `Action=DescribeApplicationStatusChecks`
- CLI: `aws ec2 describe-application-status-checks`
- boto3: `describe_application_status_checks` (client `ec2`)
- IAM actions: `ec2:DescribeApplicationStatusChecks`

Request (`DescribeApplicationStatusChecksRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationStatusCheckIds` | list<string> | no |  | The IDs of the application status checks to describe. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | The filters.<br>- `aggregation` – The aggregation setting. Valid values: `included` and `excluded`. |
| `MaxResults` | integer | no | range 5..100 | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination). |
| `NextToken` | string | no |  | The token returned from a previous paginated request. Pagination continues from the end of the items returned by the previous request. |
| `IncludeAll` | boolean | no |  | Specifies whether to include recently deleted application status checks that remain available during the deletion grace period. If you omit this parameter or set it to `false`, the response includes only active checks. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the operation, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DescribeApplicationStatusChecksResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ApplicationStatusChecks` | list<[ApplicationStatusCheckResponseObject](shapes-11.md#applicationstatuscheckresponseobject)> |  | Information about the application status checks. |
| `NextToken` | string |  | The token to include in another request to get the next page of items. This value is `null` when there are no more items to return. |

Example from the model (`smithy.api#examples` of `DescribeApplicationStatusChecks`, lines 41010-41033 of the model file, verbatim): To describe application status checks

```json
          {
            "title": "To describe application status checks",
            "documentation": "This example describes the specified application status checks.",
            "input": {
              "ApplicationStatusCheckIds": [
                "asc-0123456789abcdef0"
              ]
            },
            "output": {
              "ApplicationStatusChecks": [
                {
                  "ApplicationStatusCheckId": "asc-0123456789abcdef0",
                  "Protocol": "http",
                  "Port": 80,
                  "Path": "/health",
                  "Aggregation": "included",
                  "Interval": 60,
                  "Timeout": 6,
                  "FailureThreshold": 2,
                  "SuccessThreshold": 2
                }
              ]
            }
          },
```

Example from the model (`smithy.api#examples` of `DescribeApplicationStatusChecks`, lines 41034-41063 of the model file, verbatim): To describe application status checks using filters

```json
          {
            "title": "To describe application status checks using filters",
            "documentation": "This example uses a filter to describe application status checks included in aggregation.",
            "input": {
              "Filters": [
                {
                  "Name": "aggregation",
                  "Values": [
                    "included"
                  ]
                }
              ],
              "MaxResults": 10
            },
            "output": {
              "ApplicationStatusChecks": [
                {
                  "ApplicationStatusCheckId": "asc-0123456789abcdef0",
                  "Protocol": "http",
                  "Port": 80,
                  "Path": "/health",
                  "Aggregation": "included",
                  "Interval": 60,
                  "Timeout": 6,
                  "FailureThreshold": 2,
                  "SuccessThreshold": 2
                }
              ]
            }
          }
```

### `DescribeAvailabilityZones`

- Describes the Availability Zones, Local Zones, and Wavelength Zones that are available to you.<br>For more information about Availability Zones, Local Zones, and Wavelength Zones, see [Regions and zones](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/using-regions-availability-zones.html) in the Amazon EC2 User Guide.<br>Note:<br>The order of the elements in the response, including those within nested structures, might vary. Applications should not assume the elements appear in a particular order.
- HTTP: `POST /` with `Action=DescribeAvailabilityZones`
- CLI: `aws ec2 describe-availability-zones`
- boto3: `describe_availability_zones` (client `ec2`)
- IAM actions: `ec2:DescribeAvailabilityZones`

Request (`DescribeAvailabilityZonesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ZoneNames` | list<string> | no |  | The names of the Availability Zones, Local Zones, and Wavelength Zones. |
| `ZoneIds` | list<string> | no |  | The IDs of the Availability Zones, Local Zones, and Wavelength Zones. |
| `AllAvailabilityZones` | boolean | no |  | Include all Availability Zones, Local Zones, and Wavelength Zones regardless of your opt-in status.<br>If you do not use this parameter, the results include only the zones for the Regions where you have chosen the option to opt in. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | The filters.<br>- `group-long-name` - The long name of the zone group for the Availability Zone (for example, `US West (Oregon) 1`), the Local Zone (for example, for Zone group `us-west-2-lax-1`, it is `US West (Los Angeles)`, or the Wavelength Zone (for example, for Zone group `us-east-1-wl1`, it is `US East (Verizon)`.<br>- `group-name` - The name of the zone group for the Availability Zone (for example, `us-east-1-zg-1`), the Local Zone (for example, `us-west-2-lax-1`), or the Wavelength Zone (for example, `us-east-1-wl1`).<br>- `message` - The Zone message.<br>- `opt-in-status` - The opt-in status (`opted-in` \| `not-opted-in` \| `opt-in-not-required`).<br>- `parent-zone-id` - The ID of the zone that handles some of the Local Zone and Wavelength Zone control plane operations, such as API calls.<br>- `parent-zone-name` - The ID of the zone that handles some of the Local Zone and Wavelength Zone control plane operations, such as API calls.<br>- `region-name` - The name of the Region for the Zone (for example, `us-east-1`).<br>- `state` - The state of the Availability Zone, the Local Zone, or the Wavelength Zone (`available` \| `unavailable` \| `constrained`).<br>- `zone-id` - The ID of the Availability Zone (for example, `use1-az1`), the Local Zone (for example, `usw2-lax1-az1`), or the Wavelength Zone (for example, `us-east-1-wl1-bos-wlz-1`).<br>- `zone-name` - The name of the Availability Zone (for example, `us-east-1a`), the Local Zone (for example, `us-west-2-lax-1a`), or the Wavelength Zone (for example, `us-east-1-wl1-bos-wlz-1`).<br>- `zone-type` - The type of zone (`availability-zone` \| `local-zone` \| `wavelength-zone`). |

Response (`DescribeAvailabilityZonesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AvailabilityZones` | list<[AvailabilityZone](shapes-1.md#availabilityzone)> |  | Information about the Availability Zones, Local Zones, and Wavelength Zones. |

Example from the model (`smithy.api#examples` of `DescribeAvailabilityZones`, lines 41230-41261 of the model file, verbatim): To describe your Availability Zones

```json
          {
            "title": "To describe your Availability Zones",
            "documentation": "This example describes the Availability Zones that are available to you. The response includes Availability Zones only for the current region.",
            "output": {
              "AvailabilityZones": [
                {
                  "State": "available",
                  "RegionName": "us-east-1",
                  "Messages": [],
                  "ZoneName": "us-east-1b"
                },
                {
                  "State": "available",
                  "RegionName": "us-east-1",
                  "Messages": [],
                  "ZoneName": "us-east-1c"
                },
                {
                  "State": "available",
                  "RegionName": "us-east-1",
                  "Messages": [],
                  "ZoneName": "us-east-1d"
                },
                {
                  "State": "available",
                  "RegionName": "us-east-1",
                  "Messages": [],
                  "ZoneName": "us-east-1e"
                }
              ]
            }
          }
```

### `DescribeAwsNetworkPerformanceMetricSubscriptions`

- Describes the current Infrastructure Performance metric subscriptions.
- HTTP: `POST /` with `Action=DescribeAwsNetworkPerformanceMetricSubscriptions`
- CLI: `aws ec2 describe-aws-network-performance-metric-subscriptions`
- boto3: `describe_aws_network_performance_metric_subscriptions` (client `ec2`)
- IAM actions: `ec2:DescribeAwsNetworkPerformanceMetricSubscriptions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Subscriptions`, pageSize `MaxResults`

Request (`DescribeAwsNetworkPerformanceMetricSubscriptionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 0..100 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `NextToken` | string | no |  | The token for the next page of results. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DescribeAwsNetworkPerformanceMetricSubscriptionsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |
| `Subscriptions` | list<[Subscription](shapes-10.md#subscription)> |  | Describes the current Infrastructure Performance subscriptions. |

### `DescribeBundleTasks`

- Describes the specified bundle tasks or all of your bundle tasks.<br>Note:<br>Completed bundle tasks are listed for only a limited time. If your bundle task is no longer in the list, you can still register an AMI from it. Just use `RegisterImage` with the Amazon S3 bucket name and image manifest name you provided to the bundle task.<br>Note:<br>The order of the elements in the response, including those within nested structures, might vary. Applications should not assume the elements appear in a particular order.
- HTTP: `POST /` with `Action=DescribeBundleTasks`
- CLI: `aws ec2 describe-bundle-tasks`
- boto3: `describe_bundle_tasks` (client `ec2`)
- IAM actions: `ec2:DescribeBundleTasks`

Request (`DescribeBundleTasksRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BundleIds` | list<string> | no |  | The bundle task IDs.<br>Default: Describes all your bundle tasks. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | The filters.<br>- `bundle-id` - The ID of the bundle task.<br>- `error-code` - If the task failed, the error code returned.<br>- `error-message` - If the task failed, the error message returned.<br>- `instance-id` - The ID of the instance.<br>- `progress` - The level of task completion, as a percentage (for example, 20%).<br>- `s3-bucket` - The Amazon S3 bucket to store the AMI.<br>- `s3-prefix` - The beginning of the AMI name.<br>- `start-time` - The time the task started (for example, 2013-09-15T17:15:20.000Z).<br>- `state` - The state of the task (`pending` \| `waiting-for-shutdown` \| `bundling` \| `storing` \| `cancelling` \| `complete` \| `failed`).<br>- `update-time` - The time of the most recent update for the task. |

Response (`DescribeBundleTasksResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `BundleTasks` | list<[BundleTask](shapes-10.md#bundletask)> |  | Information about the bundle tasks. |

### `DescribeByoipCidrs`

- Describes the IP address ranges that were provisioned for use with Amazon Web Services resources through through bring your own IP addresses (BYOIP).
- HTTP: `POST /` with `Action=DescribeByoipCidrs`
- CLI: `aws ec2 describe-byoip-cidrs`
- boto3: `describe_byoip_cidrs` (client `ec2`)
- IAM actions: `ec2:DescribeByoipCidrs`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ByoipCidrs`, pageSize `MaxResults`

Request (`DescribeByoipCidrsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `MaxResults` | integer | yes | range 1..100 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `NextToken` | string | no |  | The token for the next page of results. |

Response (`DescribeByoipCidrsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ByoipCidrs` | list<[ByoipCidr](shapes-1.md#byoipcidr)> |  | Information about your address ranges. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `DescribeCapacityBlockExtensionHistory`

- Describes the events for the specified Capacity Block extension during the specified time.
- HTTP: `POST /` with `Action=DescribeCapacityBlockExtensionHistory`
- CLI: `aws ec2 describe-capacity-block-extension-history`
- boto3: `describe_capacity_block_extension_history` (client `ec2`)
- IAM actions: `ec2:DescribeCapacityBlockExtensionHistory`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `CapacityBlockExtensions`, pageSize `MaxResults`

Request (`DescribeCapacityBlockExtensionHistoryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CapacityReservationIds` | list<string> | no |  | The IDs of Capacity Block reservations that you want to display the history for. |
| `NextToken` | string | no |  | The token to use to retrieve the next page of results. |
| `MaxResults` | integer | no | range 1..1000 | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination). |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters<br>- `availability-zone` - The Availability Zone of the extension.<br>- `availability-zone-id` - The Availability Zone ID of the extension.<br>- `capacity-block-extension-offering-id` - The ID of the extension offering.<br>- `capacity-block-extension-status` - The status of the extension (`payment-pending` \| `payment-failed` \| `payment-succeeded`).<br>- `capacity-reservation-id` - The reservation ID of the extension.<br>- `instance-type` - The instance type of the extension. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DescribeCapacityBlockExtensionHistoryResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CapacityBlockExtensions` | list<[CapacityBlockExtension](shapes-1.md#capacityblockextension)> |  | Describes one or more of your Capacity Block extensions. The results describe only the Capacity Block extensions in the Amazon Web Services Region that you're currently using. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `DescribeCapacityBlockExtensionOfferings`

- Describes Capacity Block extension offerings available for purchase in the Amazon Web Services Region that you're currently using.
- HTTP: `POST /` with `Action=DescribeCapacityBlockExtensionOfferings`
- CLI: `aws ec2 describe-capacity-block-extension-offerings`
- boto3: `describe_capacity_block_extension_offerings` (client `ec2`)
- IAM actions: `ec2:DescribeCapacityBlockExtensionOfferings`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `CapacityBlockExtensionOfferings`, pageSize `MaxResults`

Request (`DescribeCapacityBlockExtensionOfferingsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `CapacityBlockExtensionDurationHours` | integer | yes |  | The duration of the Capacity Block extension offering in hours. |
| `CapacityReservationId` | string | yes |  | The ID of the Capacity reservation to be extended. |
| `NextToken` | string | no |  | The token to use to retrieve the next page of results. |
| `MaxResults` | integer | no | range 1..1000 | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination). |

Response (`DescribeCapacityBlockExtensionOfferingsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CapacityBlockExtensionOfferings` | list<[CapacityBlockExtensionOffering](shapes-2.md#capacityblockextensionoffering)> |  | The recommended Capacity Block extension offerings for the dates specified. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `DescribeCapacityBlockOfferings`

- Describes Capacity Block offerings available for purchase in the Amazon Web Services Region that you're currently using. With Capacity Blocks, you can purchase a specific GPU instance type or EC2 UltraServer for a period of time.<br>To search for an available Capacity Block offering, you specify a reservation duration and instance count.
- HTTP: `POST /` with `Action=DescribeCapacityBlockOfferings`
- CLI: `aws ec2 describe-capacity-block-offerings`
- boto3: `describe_capacity_block_offerings` (client `ec2`)
- IAM actions: `ec2:DescribeCapacityBlockOfferings`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `CapacityBlockOfferings`, pageSize `MaxResults`

Request (`DescribeCapacityBlockOfferingsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `InstanceType` | string | no |  | The type of instance for which the Capacity Block offering reserves capacity. |
| `InstanceCount` | integer | no |  | The number of instances for which to reserve capacity. Each Capacity Block can have up to 64 instances, and you can have up to 256 instances across Capacity Blocks. |
| `StartDateRange` | timestamp | no |  | The earliest start date for the Capacity Block offering. |
| `EndDateRange` | timestamp | no |  | The latest end date for the Capacity Block offering. |
| `CapacityDurationHours` | integer | yes |  | The reservation duration for the Capacity Block, in hours. You must specify the duration in 1-day increments up 14 days, and in 7-day increments up to 182 days. |
| `NextToken` | string | no |  | The token to use to retrieve the next page of results. |
| `MaxResults` | integer | no | range 1..1000 | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination). |
| `UltraserverType` | string | no |  | The EC2 UltraServer type of the Capacity Block offerings. |
| `UltraserverCount` | integer | no |  | The number of EC2 UltraServers in the offerings. |
| `AllAvailabilityZones` | boolean | no |  | Include all Availability Zones and Local Zones, regardless of your opt-in status. If you do not use this parameter, the results include available offerings from all Availability Zones in the Amazon Web Services Region and Local Zones you are opted into. |
| `InstanceTypePreferences` | list<[CapacityBlockInstanceTypePreference](shapes-1.md#capacityblockinstancetypepreference)> | no | length 0..10 | List of instance type preferences for the Capacity Block offering search. Accepts one or more instance type names. Either this or the legacy `InstanceType` parameter is required. |

Response (`DescribeCapacityBlockOfferingsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CapacityBlockOfferings` | list<[CapacityBlockOffering](shapes-2.md#capacityblockoffering)> |  | The recommended Capacity Block offering for the dates specified. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `DescribeCapacityBlockStatus`

- Describes the availability of capacity for the specified Capacity blocks, or all of your Capacity Blocks.
- HTTP: `POST /` with `Action=DescribeCapacityBlockStatus`
- CLI: `aws ec2 describe-capacity-block-status`
- boto3: `describe_capacity_block_status` (client `ec2`)
- IAM actions: `ec2:DescribeCapacityBlockStatus`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `CapacityBlockStatuses`, pageSize `MaxResults`

Request (`DescribeCapacityBlockStatusRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CapacityBlockIds` | list<string> | no |  | The ID of the Capacity Block. |
| `NextToken` | string | no |  | The token to use to retrieve the next page of results. |
| `MaxResults` | integer | no | range 1..1000 | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination). |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters.<br>- `interconnect-status` - The status of the interconnect for the Capacity Block (`ok` \| `impaired` \| `insufficient-data`). |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DescribeCapacityBlockStatusResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CapacityBlockStatuses` | list<[CapacityBlockStatus](shapes-2.md#capacityblockstatus)> |  | The availability of capacity for a Capacity Block. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `DescribeCapacityBlocks`

- Describes details about Capacity Blocks in the Amazon Web Services Region that you're currently using.
- HTTP: `POST /` with `Action=DescribeCapacityBlocks`
- CLI: `aws ec2 describe-capacity-blocks`
- boto3: `describe_capacity_blocks` (client `ec2`)
- IAM actions: `ec2:DescribeCapacityBlocks`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `CapacityBlocks`, pageSize `MaxResults`

Request (`DescribeCapacityBlocksRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CapacityBlockIds` | list<string> | no |  | The IDs of the Capacity Blocks. |
| `NextToken` | string | no |  | The token to use to retrieve the next page of results. |
| `MaxResults` | integer | no | range 1..1000 | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination). |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters.<br>- `capacity-block-id` - The ID of the Capacity Block.<br>- `ultraserver-type` - The Capacity Block type. The type can be `instances` or `ultraservers`.<br>- `availability-zone` - The Availability Zone of the Capacity Block.<br>- `start-date` - The date and time at which the Capacity Block was started.<br>- `end-date` - The date and time at which the Capacity Block expires. When a Capacity Block expires, all instances in the Capacity Block are terminated.<br>- `create-date` - The date and time at which the Capacity Block was created.<br>- `state` - The state of the Capacity Block (`active` \| `expired` \| `unavailable` \| `cancelled` \| `failed` \| `scheduled` \| `payment-pending` \| `payment-failed`).<br>- `tags` - The tags assigned to the Capacity Block. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DescribeCapacityBlocksResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CapacityBlocks` | list<[CapacityBlock](shapes-11.md#capacityblock)> |  | The Capacity Blocks. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `DescribeCapacityManagerDataExports`

- Describes one or more Capacity Manager data export configurations. Returns information about export settings, delivery status, and recent export activity.
- HTTP: `POST /` with `Action=DescribeCapacityManagerDataExports`
- CLI: `aws ec2 describe-capacity-manager-data-exports`
- boto3: `describe_capacity_manager_data_exports` (client `ec2`)
- IAM actions: `ec2:DescribeCapacityManagerDataExports`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `CapacityManagerDataExports`, pageSize `MaxResults`

Request (`DescribeCapacityManagerDataExportsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CapacityManagerDataExportIds` | list<string> | no |  | The IDs of the data export configurations to describe. If not specified, all export configurations are returned. |
| `MaxResults` | integer | no | range 1..1000 | The maximum number of results to return in a single call. If not specified, up to 1000 results are returned. |
| `NextToken` | string | no |  | The token for the next page of results. Use this value in a subsequent call to retrieve additional results. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters to narrow the results. Supported filters include export status, creation date, and S3 bucket name. |

Response (`DescribeCapacityManagerDataExportsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CapacityManagerDataExports` | list<[CapacityManagerDataExportResponse](shapes-11.md#capacitymanagerdataexportresponse)> |  | Information about the data export configurations, including export settings, delivery status, and recent activity. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is null when there are no more results to return. |

### `DescribeCapacityReservationBillingRequests`

- Describes a request to assign the billing of the unused capacity of a Capacity Reservation. For more information, see [Billing assignment for shared Amazon EC2 Capacity Reservations](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/transfer-billing.html).
- HTTP: `POST /` with `Action=DescribeCapacityReservationBillingRequests`
- CLI: `aws ec2 describe-capacity-reservation-billing-requests`
- boto3: `describe_capacity_reservation_billing_requests` (client `ec2`)
- IAM actions: `ec2:DescribeCapacityReservationBillingRequests`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `CapacityReservationBillingRequests`, pageSize `MaxResults`

Request (`DescribeCapacityReservationBillingRequestsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CapacityReservationIds` | list<string> | no |  | The ID of the Capacity Reservation. |
| `Role` | [CallerRole](shapes-1.md#callerrole) | yes |  | Specify one of the following:<br>- `odcr-owner` - If you are the Capacity Reservation owner, specify this value to view requests that you have initiated. Not supported with the `requested-by` filter.<br>- `unused-reservation-billing-owner` - If you are the consumer account, specify this value to view requests that have been sent to you. Not supported with the `unused-reservation-billing-owner` filter. |
| `NextToken` | string | no |  | The token to use to retrieve the next page of results. |
| `MaxResults` | integer | no | range 1..1000 | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination). |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters.<br>- `status` - The state of the request (`pending` \| `accepted` \| `rejected` \| `cancelled` \| `revoked` \| `expired`).<br>- `requested-by` - The account ID of the Capacity Reservation owner that initiated the request. Not supported if you specify `requested-by` for Role.<br>- `unused-reservation-billing-owner` - The ID of the consumer account to which the request was sent. Not supported if you specify `unused-reservation-billing-owner` for Role. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DescribeCapacityReservationBillingRequestsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |
| `CapacityReservationBillingRequests` | list<[CapacityReservationBillingRequest](shapes-2.md#capacityreservationbillingrequest)> |  | Information about the request. |

### `DescribeCapacityReservationCancellationQuotes`

- Describes one or more Capacity Reservation cancellation quotes. The results describe only the quotes that you have previously generated by using the `CreateCapacityReservationCancellationQuote` action.
- HTTP: `POST /` with `Action=DescribeCapacityReservationCancellationQuotes`
- CLI: `aws ec2 describe-capacity-reservation-cancellation-quotes`
- boto3: `describe_capacity_reservation_cancellation_quotes` (client `ec2`)
- IAM actions: `ec2:DescribeCapacityReservationCancellationQuotes`

Request (`DescribeCapacityReservationCancellationQuotesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CapacityReservationCancellationQuoteIds` | list<string> | no |  | The IDs of the cancellation quotes to describe. |
| `MaxResults` | integer | no | range 1..1000 | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination). |
| `NextToken` | string | no |  | The token to use to retrieve the next page of results. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters. Filter names and values are case-sensitive. |

Response (`DescribeCapacityReservationCancellationQuotesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CapacityReservationCancellationQuotes` | list<[CapacityReservationCancellationQuote](shapes-11.md#capacityreservationcancellationquote)> |  | Information about the Capacity Reservation cancellation quotes. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `DescribeCapacityReservationDateChangeQuotes`

- Describes one or more Capacity Reservation date change quotes that you generated by using the `CreateCapacityReservationDateChangeQuote` operation.
- HTTP: `POST /` with `Action=DescribeCapacityReservationDateChangeQuotes`
- CLI: `aws ec2 describe-capacity-reservation-date-change-quotes`
- boto3: `describe_capacity_reservation_date_change_quotes` (client `ec2`)
- IAM actions: `ec2:DescribeCapacityReservationDateChangeQuotes`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `CapacityReservationModificationQuotes`, pageSize `MaxResults`

Request (`DescribeCapacityReservationDateChangeQuotesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CapacityReservationModificationQuoteIds` | list<string> | no | length 0..1000 | The IDs of the date change quotes to describe. |
| `MaxResults` | integer | no | range 1..1000 | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination). |
| `NextToken` | string | no |  | The token to use to retrieve the next page of results. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters. Filter names and values are case-sensitive. |

Response (`DescribeCapacityReservationDateChangeQuotesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CapacityReservationModificationQuotes` | list<[CapacityReservationModificationQuote](shapes-11.md#capacityreservationmodificationquote)> |  | Information about the Capacity Reservation date change quotes. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `DescribeCapacityReservationFleets`

- Describes one or more Capacity Reservation Fleets.
- HTTP: `POST /` with `Action=DescribeCapacityReservationFleets`
- CLI: `aws ec2 describe-capacity-reservation-fleets`
- boto3: `describe_capacity_reservation_fleets` (client `ec2`)
- IAM actions: `ec2:DescribeCapacityReservationFleets`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `CapacityReservationFleets`, pageSize `MaxResults`

Request (`DescribeCapacityReservationFleetsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CapacityReservationFleetIds` | list<string> | no |  | The IDs of the Capacity Reservation Fleets to describe. |
| `NextToken` | string | no |  | The token to use to retrieve the next page of results. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination). |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters.<br>- `state` - The state of the Fleet (`submitted` \| `modifying` \| `active` \| `partially_fulfilled` \| `expiring` \| `expired` \| `cancelling` \| `cancelled` \| `failed`).<br>- `instance-match-criteria` - The instance matching criteria for the Fleet. Only `open` is supported.<br>- `tenancy` - The tenancy of the Fleet (`default` \| `dedicated`).<br>- `allocation-strategy` - The allocation strategy used by the Fleet. Only `prioritized` is supported. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DescribeCapacityReservationFleetsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CapacityReservationFleets` | list<[CapacityReservationFleet](shapes-13.md#capacityreservationfleet)> |  | Information about the Capacity Reservation Fleets. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `DescribeCapacityReservationTopology`

- Describes a tree-based hierarchy that represents the physical host placement of your pending or active Capacity Reservations within an Availability Zone or Local Zone. You can use this information to determine the relative proximity of your capacity within the Amazon Web Services network before it is launched and use this information to allocate capacity together to support your tightly coupled workloads.<br>Capacity Reservation topology is supported for specific instance types only. For more information, see [Prerequisites for Amazon EC2 instance topology](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-instance-topology-prerequisites.html) in the Amazon EC2 User Guide.<br>Note:<br>The Amazon EC2 API follows an eventual consistency model due to the distributed nature of the system supporting it. As a result, when you call the DescribeCapacityReservationTopology API command immediately after launching instances, the response might return a `null` value for `capacityBlockId` because the data might not have fully propagated across all subsystems. For more information, see [Eventual consistency in the Amazon EC2 API](https://docs.aws.amazon.com/ec2/latest/devguide/eventual-consistency.html) in the Amazon EC2 Developer Guide.<br>For more information, see [Amazon EC2 topology](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-instance-topology.html) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=DescribeCapacityReservationTopology`
- CLI: `aws ec2 describe-capacity-reservation-topology`
- boto3: `describe_capacity_reservation_topology` (client `ec2`)
- IAM actions: `ec2:DescribeCapacityReservationTopology`

Request (`DescribeCapacityReservationTopologyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the operation, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `NextToken` | string | no |  | The token returned from a previous paginated request. Pagination continues from the end of the items returned by the previous request. |
| `MaxResults` | integer | no | range 1..10 | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination).<br>You can't specify this parameter and the Capacity Reservation IDs parameter in the same request.<br>Default: `10` |
| `CapacityReservationIds` | list<string> | no |  | The Capacity Reservation IDs.<br>Default: Describes all your Capacity Reservations.<br>Constraints: Maximum 10 explicitly specified Capacity Reservation IDs. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | The filters.<br>- `availability-zone` - The name of the Availability Zone (for example, `us-west-2a`) or Local Zone (for example, `us-west-2-lax-1b`) that the Capacity Reservation is in.<br>- `instance-type` - The instance type (for example, `p4d.24xlarge`) or instance family (for example, `p4d*`). You can use the `*` wildcard to match zero or more characters, or the `?` wildcard to match zero or one character. |

Response (`DescribeCapacityReservationTopologyResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | The token to include in another request to get the next page of items. This value is `null` when there are no more items to return. |
| `CapacityReservations` | list<[CapacityReservationTopology](shapes-2.md#capacityreservationtopology)> |  | Information about the topology of each Capacity Reservation. |

### `DescribeCapacityReservations`

- Describes one or more of your Capacity Reservations. The results describe only the Capacity Reservations in the Amazon Web Services Region that you're currently using.
- HTTP: `POST /` with `Action=DescribeCapacityReservations`
- CLI: `aws ec2 describe-capacity-reservations`
- boto3: `describe_capacity_reservations` (client `ec2`)
- IAM actions: `ec2:DescribeCapacityReservations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `CapacityReservations`, pageSize `MaxResults`

Request (`DescribeCapacityReservationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CapacityReservationIds` | list<string> | no |  | The ID of the Capacity Reservation. |
| `NextToken` | string | no |  | The token to use to retrieve the next page of results. |
| `MaxResults` | integer | no | range 1..1000 | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination). |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters.<br>- `instance-type` - The type of instance for which the Capacity Reservation reserves capacity.<br>- `owner-id` - The ID of the Amazon Web Services account that owns the Capacity Reservation.<br>- `instance-platform` - The type of operating system for which the Capacity Reservation reserves capacity.<br>- `availability-zone` - The Availability Zone of the Capacity Reservation.<br>- `tenancy` - Indicates the tenancy of the Capacity Reservation. A Capacity Reservation can have one of the following tenancy settings:<br>- `default` - The Capacity Reservation is created on hardware that is shared with other Amazon Web Services accounts.<br>- `dedicated` - The Capacity Reservation is created on single-tenant hardware that is dedicated to a single Amazon Web Services account.<br>- `outpost-arn` - The Amazon Resource Name (ARN) of the Outpost on which the Capacity Reservation was created.<br>- `state` - The current state of the Capacity Reservation. A Capacity Reservation can be in one of the following states:<br>- `active`- The Capacity Reservation is active and the capacity is available for your use.<br>- `expired` - The Capacity Reservation expired automatically at the date and time specified in your request. The reserved capacity is no longer available for your use.<br>- `cancelled` - The Capacity Reservation was cancelled. The reserved capacity is no longer available for your use.<br>- `pending` - The Capacity Reservation request was successful but the capacity provisioning is still pending.<br>- `failed` - The Capacity Reservation request has failed. A request might fail due to invalid request parameters, capacity constraints, or instance limit constraints. Failed requests are retained for 60 minutes.<br>- `start-date` - The date and time at which the Capacity Reservation was started.<br>- `end-date` - The date and time at which the Capacity Reservation expires. When a Capacity Reservation expires, the reserved capacity is released and you can no longer launch instances into it. The Capacity Reservation's state changes to expired when it reaches its end date and time.<br>- `end-date-type` - Indicates the way in which the Capacity Reservation ends. A Capacity Reservation can have one of the following end types:<br>- `unlimited` - The Capacity Reservation remains active until you explicitly cancel it.<br>- `limited` - The Capacity Reservation expires automatically at a specified date and time.<br>- `instance-match-criteria` - Indicates the type of instance launches that the Capacity Reservation accepts. The options include:<br>- `open` - The Capacity Reservation accepts all instances that have matching attributes (instance type, platform, and Availability Zone). Instances that have matching attributes launch into the Capacity Reservation automatically without specifying any additional parameters.<br>- `targeted` - The Capacity Reservation only accepts instances that have matching attributes (instance type, platform, and Availability Zone), and explicitly target the Capacity Reservation. This ensures that only permitted instances can use the reserved capacity.<br>- `placement-group-arn` - The ARN of the cluster placement group in which the Capacity Reservation was created. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DescribeCapacityReservationsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |
| `CapacityReservations` | list<[CapacityReservation](shapes-15.md#capacityreservation)> |  | Information about the Capacity Reservations. |

### `DescribeCarrierGateways`

- Describes one or more of your carrier gateways.
- HTTP: `POST /` with `Action=DescribeCarrierGateways`
- CLI: `aws ec2 describe-carrier-gateways`
- boto3: `describe_carrier_gateways` (client `ec2`)
- IAM actions: `ec2:DescribeCarrierGateways`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `CarrierGateways`, pageSize `MaxResults`

Request (`DescribeCarrierGatewaysRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CarrierGatewayIds` | list<string> | no |  | One or more carrier gateway IDs. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters.<br>- `carrier-gateway-id` - The ID of the carrier gateway.<br>- `state` - The state of the carrier gateway (`pending` \| `failed` \| `available` \| `deleting` \| `deleted`).<br>- `owner-id` - The Amazon Web Services account ID of the owner of the carrier gateway.<br>- `tag`:\<key> - The key/value combination of a tag assigned to the resource. Use the tag key in the filter name and the tag value as the filter value. For example, to find all resources that have a tag with the key `Owner` and the value `TeamA`, specify `tag:Owner` for the filter name and `TeamA` for the filter value.<br>- `tag-key` - The key of a tag assigned to the resource. Use this filter to find all resources assigned a tag with a specific key, regardless of the tag value.<br>- `vpc-id` - The ID of the VPC associated with the carrier gateway. |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `NextToken` | string | no |  | The token for the next page of results. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DescribeCarrierGatewaysResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CarrierGateways` | list<[CarrierGateway](shapes-11.md#carriergateway)> |  | Information about the carrier gateway. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `DescribeClassicLinkInstances`

- Note:<br>This action is deprecated.<br>Describes your linked EC2-Classic instances. This request only returns information about EC2-Classic instances linked to a VPC through ClassicLink. You cannot use this request to return information about other instances.
- HTTP: `POST /` with `Action=DescribeClassicLinkInstances`
- CLI: `aws ec2 describe-classic-link-instances`
- boto3: `describe_classic_link_instances` (client `ec2`)
- IAM actions: `ec2:DescribeClassicLinkInstances`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Instances`, pageSize `MaxResults`

Request (`DescribeClassicLinkInstancesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `InstanceIds` | list<string> | no |  | The instance IDs. Must be instances linked to a VPC through ClassicLink. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | The filters.<br>- `group-id` - The ID of a VPC security group that's associated with the instance.<br>- `instance-id` - The ID of the instance.<br>- `tag` - The key/value combination of a tag assigned to the resource. Use the tag key in the filter name and the tag value as the filter value. For example, to find all resources that have a tag with the key `Owner` and the value `TeamA`, specify `tag:Owner` for the filter name and `TeamA` for the filter value.<br>- `tag-key` - The key of a tag assigned to the resource. Use this filter to find all resources assigned a tag with a specific key, regardless of the tag value.<br>- `vpc-id` - The ID of the VPC to which the instance is linked. |
| `NextToken` | string | no |  | The token returned from a previous paginated request. Pagination continues from the end of the items returned by the previous request. |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination).<br>Constraint: If the value is greater than 1000, we return only 1000 items. |

Response (`DescribeClassicLinkInstancesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Instances` | list<[ClassicLinkInstance](shapes-11.md#classiclinkinstance)> |  | Information about one or more linked EC2-Classic instances. |
| `NextToken` | string |  | The token to include in another request to get the next page of items. This value is `null` when there are no more items to return. |

### `DescribeClientVpnAuthorizationRules`

- Describes the authorization rules for a specified Client VPN endpoint.
- HTTP: `POST /` with `Action=DescribeClientVpnAuthorizationRules`
- CLI: `aws ec2 describe-client-vpn-authorization-rules`
- boto3: `describe_client_vpn_authorization_rules` (client `ec2`)
- IAM actions: `ec2:DescribeClientVpnAuthorizationRules`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `AuthorizationRules`, pageSize `MaxResults`

Request (`DescribeClientVpnAuthorizationRulesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientVpnEndpointId` | string | yes |  | The ID of the Client VPN endpoint. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `NextToken` | string | no |  | The token to retrieve the next page of results. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters. Filter names and values are case-sensitive.<br>- `description` - The description of the authorization rule.<br>- `destination-cidr` - The CIDR of the network to which the authorization rule applies.<br>- `group-id` - The ID of the Active Directory group to which the authorization rule grants access. |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of results to return for the request in a single page. The remaining results can be seen by sending another request with the nextToken value. |

Response (`DescribeClientVpnAuthorizationRulesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AuthorizationRules` | list<[AuthorizationRule](shapes-2.md#authorizationrule)> |  | Information about the authorization rules. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `DescribeClientVpnConnections`

- Describes active client connections and connections that have been terminated within the last 60 minutes for the specified Client VPN endpoint.
- HTTP: `POST /` with `Action=DescribeClientVpnConnections`
- CLI: `aws ec2 describe-client-vpn-connections`
- boto3: `describe_client_vpn_connections` (client `ec2`)
- IAM actions: `ec2:DescribeClientVpnConnections`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Connections`, pageSize `MaxResults`

Request (`DescribeClientVpnConnectionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientVpnEndpointId` | string | yes |  | The ID of the Client VPN endpoint. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters. Filter names and values are case-sensitive.<br>- `connection-id` - The ID of the connection.<br>- `username` - For Active Directory client authentication, the user name of the client who established the client connection. |
| `NextToken` | string | no |  | The token to retrieve the next page of results. |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of results to return for the request in a single page. The remaining results can be seen by sending another request with the nextToken value. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DescribeClientVpnConnectionsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Connections` | list<[ClientVpnConnection](shapes-2.md#clientvpnconnection)> |  | Information about the active and terminated client connections. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `DescribeClientVpnEndpoints`

- Describes one or more Client VPN endpoints in the account.
- HTTP: `POST /` with `Action=DescribeClientVpnEndpoints`
- CLI: `aws ec2 describe-client-vpn-endpoints`
- boto3: `describe_client_vpn_endpoints` (client `ec2`)
- IAM actions: `ec2:DescribeClientVpnEndpoints`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ClientVpnEndpoints`, pageSize `MaxResults`

Request (`DescribeClientVpnEndpointsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientVpnEndpointIds` | list<string> | no |  | The ID of the Client VPN endpoint. |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of results to return for the request in a single page. The remaining results can be seen by sending another request with the nextToken value. |
| `NextToken` | string | no |  | The token to retrieve the next page of results. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters. Filter names and values are case-sensitive.<br>- `endpoint-id` - The ID of the Client VPN endpoint.<br>- `transport-protocol` - The transport protocol (`tcp` \| `udp`). |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DescribeClientVpnEndpointsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ClientVpnEndpoints` | list<[ClientVpnEndpoint](shapes-15.md#clientvpnendpoint)> |  | Information about the Client VPN endpoints. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `DescribeClientVpnRoutes`

- Describes the routes for the specified Client VPN endpoint.
- HTTP: `POST /` with `Action=DescribeClientVpnRoutes`
- CLI: `aws ec2 describe-client-vpn-routes`
- boto3: `describe_client_vpn_routes` (client `ec2`)
- IAM actions: `ec2:DescribeClientVpnRoutes`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Routes`, pageSize `MaxResults`

Request (`DescribeClientVpnRoutesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientVpnEndpointId` | string | yes |  | The ID of the Client VPN endpoint. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters. Filter names and values are case-sensitive.<br>- `destination-cidr` - The CIDR of the route destination.<br>- `origin` - How the route was associated with the Client VPN endpoint (`associate` \| `add-route`).<br>- `target-subnet` - The ID of the subnet through which traffic is routed. |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of results to return for the request in a single page. The remaining results can be seen by sending another request with the nextToken value. |
| `NextToken` | string | no |  | The token to retrieve the next page of results. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DescribeClientVpnRoutesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Routes` | list<[ClientVpnRoute](shapes-2.md#clientvpnroute)> |  | Information about the Client VPN endpoint routes. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `DescribeClientVpnTargetNetworks`

- Describes the target networks associated with the specified Client VPN endpoint.
- HTTP: `POST /` with `Action=DescribeClientVpnTargetNetworks`
- CLI: `aws ec2 describe-client-vpn-target-networks`
- boto3: `describe_client_vpn_target_networks` (client `ec2`)
- IAM actions: `ec2:DescribeClientVpnTargetNetworks`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ClientVpnTargetNetworks`, pageSize `MaxResults`

Request (`DescribeClientVpnTargetNetworksRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientVpnEndpointId` | string | yes |  | The ID of the Client VPN endpoint. |
| `AssociationIds` | list<string> | no |  | The IDs of the target network associations. |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of results to return for the request in a single page. The remaining results can be seen by sending another request with the nextToken value. |
| `NextToken` | string | no |  | The token to retrieve the next page of results. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters. Filter names and values are case-sensitive.<br>- `association-id` - The ID of the association.<br>- `target-network-id` - The ID of the subnet specified as the target network.<br>- `vpc-id` - The ID of the VPC in which the target network is located. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DescribeClientVpnTargetNetworksResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ClientVpnTargetNetworks` | list<[TargetNetwork](shapes-12.md#targetnetwork)> |  | Information about the associated target networks. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `DescribeCoipPools`

- Describes the specified customer-owned address pools or all of your customer-owned address pools.
- HTTP: `POST /` with `Action=DescribeCoipPools`
- CLI: `aws ec2 describe-coip-pools`
- boto3: `describe_coip_pools` (client `ec2`)
- IAM actions: `ec2:DescribeCoipPools`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `CoipPools`, pageSize `MaxResults`

Request (`DescribeCoipPoolsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PoolIds` | list<string> | no |  | The IDs of the address pools. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters.<br>- `coip-pool.local-gateway-route-table-id` - The ID of the local gateway route table.<br>- `coip-pool.pool-id` - The ID of the address pool. |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `NextToken` | string | no |  | The token for the next page of results. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DescribeCoipPoolsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CoipPools` | list<[CoipPool](shapes-11.md#coippool)> |  | Information about the address pools. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `DescribeConversionTasks`

- Describes the specified conversion tasks or all your conversion tasks. For more information, see the [VM Import/Export User Guide](https://docs.aws.amazon.com/vm-import/latest/userguide/).<br>For information about the import manifest referenced by this API action, see [VM Import Manifest](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/manifest.html).
- HTTP: `POST /` with `Action=DescribeConversionTasks`
- CLI: `aws ec2 describe-conversion-tasks`
- boto3: `describe_conversion_tasks` (client `ec2`)
- IAM actions: `ec2:DescribeConversionTasks`

Request (`DescribeConversionTasksRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `ConversionTaskIds` | list<string> | no |  | The conversion task IDs. |

Response (`DescribeConversionTasksResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ConversionTasks` | list<[ConversionTask](shapes-11.md#conversiontask)> |  | Information about the conversion tasks. |

### `DescribeCustomerGateways`

- Describes one or more of your VPN customer gateways.<br>For more information, see [Amazon Web Services Site-to-Site VPN](https://docs.aws.amazon.com/vpn/latest/s2svpn/VPC_VPN.html) in the Amazon Web Services Site-to-Site VPN User Guide.
- HTTP: `POST /` with `Action=DescribeCustomerGateways`
- CLI: `aws ec2 describe-customer-gateways`
- boto3: `describe_customer_gateways` (client `ec2`)
- IAM actions: `ec2:DescribeCustomerGateways`

Request (`DescribeCustomerGatewaysRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CustomerGatewayIds` | list<string> | no |  | One or more customer gateway IDs.<br>Default: Describes all your customer gateways. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters.<br>- `bgp-asn` - The customer gateway's Border Gateway Protocol (BGP) Autonomous System Number (ASN).<br>- `customer-gateway-id` - The ID of the customer gateway.<br>- `ip-address` - The IP address of the customer gateway device's external interface.<br>- `state` - The state of the customer gateway (`pending` \| `available` \| `deleting` \| `deleted`).<br>- `type` - The type of customer gateway. Currently, the only supported type is `ipsec.1`.<br>- `tag`:\<key> - The key/value combination of a tag assigned to the resource. Use the tag key in the filter name and the tag value as the filter value. For example, to find all resources that have a tag with the key `Owner` and the value `TeamA`, specify `tag:Owner` for the filter name and `TeamA` for the filter value.<br>- `tag-key` - The key of a tag assigned to the resource. Use this filter to find all resources assigned a tag with a specific key, regardless of the tag value. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DescribeCustomerGatewaysResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CustomerGateways` | list<[CustomerGateway](shapes-11.md#customergateway)> |  | Information about one or more customer gateways. |

Example from the model (`smithy.api#examples` of `DescribeCustomerGateways`, lines 43552-43571 of the model file, verbatim): To describe a customer gateway

```json
          {
            "title": "To describe a customer gateway",
            "documentation": "This example describes the specified customer gateway.",
            "input": {
              "CustomerGatewayIds": [
                "cgw-0e11f167"
              ]
            },
            "output": {
              "CustomerGateways": [
                {
                  "CustomerGatewayId": "cgw-0e11f167",
                  "IpAddress": "12.1.2.3",
                  "State": "available",
                  "Type": "ipsec.1",
                  "BgpAsn": "65534"
                }
              ]
            }
          }
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ec2/service/2016-11-15/ec2-2016-11-15.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Mentions deprecation: the model description of the operation `DescribeAccountAttributes` says "supported-platforms: This attribute is deprecated." (no `smithy.api#deprecated` trait; the text may refer to another item or to a status value, so read it for what is deprecated).
- Deprecated: the model description of the operation `DescribeClassicLinkInstances` says "This action is deprecated.".
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ec2.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/ec2/2016-11-15/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published (counts for the whole service): the Service Authorization Reference JSON maps 5 operation(s) of this service to IAM actions that the documentation does not map (shown as "not listed"). The JSON states no license, so it is used only for a local cross-check and nothing from it is shown.
- Source: https://docs.aws.amazon.com/cli/latest/reference/ec2/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
