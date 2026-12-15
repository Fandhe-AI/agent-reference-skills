---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ec2/service/2016-11-15/ec2-2016-11-15.json
---

# Amazon Elastic Compute Cloud operations (ec2) (part 6/19)

## Signature / Usage

Operations of `ec2` (sdkId `EC2`, protocol `ec2Query`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `DeletePlacementGroup`

- Deletes the specified placement group. You must terminate all instances in the placement group before you can delete the placement group. You cannot delete a placement group that is a parent of a cluster placement group. Delete the cluster placement groups first. For more information, see [Placement groups](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/placement-groups.html) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=DeletePlacementGroup`
- CLI: `aws ec2 delete-placement-group`
- boto3: `delete_placement_group` (client `ec2`)
- IAM actions: `ec2:DeletePlacementGroup`

Request (`DeletePlacementGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the operation, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `GroupName` | string | yes |  | The name of the placement group. |

Response: none

Example from the model (`smithy.api#examples` of `DeletePlacementGroup`, lines 36068-36075 of the model file, verbatim): To delete a placement group

```json
          {
            "title": "To delete a placement group",
            "documentation": "This example deletes the specified placement group.\n",
            "input": {
              "GroupName": "my-cluster"
            },
            "output": {}
          }
```

### `DeletePublicIpv4Pool`

- Delete a public IPv4 pool. A public IPv4 pool is an EC2 IP address pool required for the public IPv4 CIDRs that you own and bring to Amazon Web Services to manage with IPAM. IPv6 addresses you bring to Amazon Web Services, however, use IPAM pools only.
- HTTP: `POST /` with `Action=DeletePublicIpv4Pool`
- CLI: `aws ec2 delete-public-ipv4-pool`
- boto3: `delete_public_ipv4_pool` (client `ec2`)
- IAM actions: `ec2:DeletePublicIpv4Pool`

Request (`DeletePublicIpv4PoolRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `PoolId` | string | yes |  | The ID of the public IPv4 pool you want to delete. |
| `NetworkBorderGroup` | string | no |  | The Availability Zone (AZ) or Local Zone (LZ) network border group that the resource that the IP address is assigned to is in. Defaults to an AZ network border group. For more information on available Local Zones, see [Local Zone availability](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-byoip.html#byoip-zone-avail) in the Amazon EC2 User Guide. |

Response (`DeletePublicIpv4PoolResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ReturnValue` | boolean |  | Information about the result of deleting the public IPv4 pool. |

### `DeleteQueuedReservedInstances`

- Deletes the queued purchases for the specified Reserved Instances.
- HTTP: `POST /` with `Action=DeleteQueuedReservedInstances`
- CLI: `aws ec2 delete-queued-reserved-instances`
- boto3: `delete_queued_reserved_instances` (client `ec2`)
- IAM actions: `ec2:DeleteQueuedReservedInstances`

Request (`DeleteQueuedReservedInstancesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `ReservedInstancesIds` | list<string> | yes | length 1..100 | The IDs of the Reserved Instances. |

Response (`DeleteQueuedReservedInstancesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SuccessfulQueuedPurchaseDeletions` | list<[SuccessfulQueuedPurchaseDeletion](shapes-10.md#successfulqueuedpurchasedeletion)> |  | Information about the queued purchases that were successfully deleted. |
| `FailedQueuedPurchaseDeletions` | list<[FailedQueuedPurchaseDeletion](shapes-3.md#failedqueuedpurchasedeletion)> |  | Information about the queued purchases that could not be deleted. |

### `DeleteRoute`

- Deletes the specified route from the specified route table.
- HTTP: `POST /` with `Action=DeleteRoute`
- CLI: `aws ec2 delete-route`
- boto3: `delete_route` (client `ec2`)
- IAM actions: `ec2:DeleteRoute`

Request (`DeleteRouteRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DestinationPrefixListId` | string | no |  | The ID of the prefix list for the route. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `RouteTableId` | string | yes |  | The ID of the route table. |
| `DestinationCidrBlock` | string | no |  | The IPv4 CIDR range for the route. The value you specify must match the CIDR for the route exactly. |
| `DestinationIpv6CidrBlock` | string | no |  | The IPv6 CIDR range for the route. The value you specify must match the CIDR for the route exactly. |

Response: none

Example from the model (`smithy.api#examples` of `DeleteRoute`, lines 36293-36300 of the model file, verbatim): To delete a route

```json
          {
            "title": "To delete a route",
            "documentation": "This example deletes the specified route from the specified route table.",
            "input": {
              "RouteTableId": "rtb-22574640",
              "DestinationCidrBlock": "0.0.0.0/0"
            }
          }
```

### `DeleteRouteServer`

- Deletes the specified route server.<br>Amazon VPC Route Server simplifies routing for traffic between workloads that are deployed within a VPC and its internet gateways. With this feature, VPC Route Server dynamically updates VPC and internet gateway route tables with your preferred IPv4 or IPv6 routes to achieve routing fault tolerance for those workloads. This enables you to automatically reroute traffic within a VPC, which increases the manageability of VPC routing and interoperability with third-party workloads.<br>Route server supports the follow route table types:<br>- VPC route tables not associated with subnets<br>- Subnet route tables<br>- Internet gateway route tables<br>Route server does not support route tables associated with virtual private gateways. To propagate routes into a transit gateway route table, use [Transit Gateway Connect](https://docs.aws.amazon.com/vpc/latest/tgw/tgw-connect.html).<br>For more information see [Dynamic routing in your VPC with VPC Route Server](https://docs.aws.amazon.com/vpc/latest/userguide/dynamic-routing-route-server.html) in the Amazon VPC User Guide.
- HTTP: `POST /` with `Action=DeleteRouteServer`
- CLI: `aws ec2 delete-route-server`
- boto3: `delete_route_server` (client `ec2`)
- IAM actions: `ec2:DeleteRouteServer`

Request (`DeleteRouteServerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RouteServerId` | string | yes |  | The ID of the route server to delete. |
| `DryRun` | boolean | no |  | A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DeleteRouteServerResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RouteServer` | [RouteServer](shapes-11.md#routeserver) |  | Information about the deleted route server. |

### `DeleteRouteServerEndpoint`

- Deletes the specified route server endpoint.<br>A route server endpoint is an Amazon Web Services-managed component inside a subnet that facilitates [BGP (Border Gateway Protocol)](https://en.wikipedia.org/wiki/Border_Gateway_Protocol) connections between your route server and your BGP peers.
- HTTP: `POST /` with `Action=DeleteRouteServerEndpoint`
- CLI: `aws ec2 delete-route-server-endpoint`
- boto3: `delete_route_server_endpoint` (client `ec2`)
- IAM actions: `ec2:DeleteRouteServerEndpoint`

Request (`DeleteRouteServerEndpointRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RouteServerEndpointId` | string | yes |  | The ID of the route server endpoint to delete. |
| `DryRun` | boolean | no |  | A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DeleteRouteServerEndpointResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RouteServerEndpoint` | [RouteServerEndpoint](shapes-11.md#routeserverendpoint) |  | Information about the deleted route server endpoint. |

### `DeleteRouteServerPeer`

- Deletes the specified BGP peer from a route server.<br>A route server peer is a session between a route server endpoint and the device deployed in Amazon Web Services (such as a firewall appliance or other network security function running on an EC2 instance). The device must meet these requirements:<br>- Have an elastic network interface in the VPC<br>- Support BGP (Border Gateway Protocol)<br>- Can initiate BGP sessions
- HTTP: `POST /` with `Action=DeleteRouteServerPeer`
- CLI: `aws ec2 delete-route-server-peer`
- boto3: `delete_route_server_peer` (client `ec2`)
- IAM actions: `ec2:DeleteRouteServerPeer`

Request (`DeleteRouteServerPeerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RouteServerPeerId` | string | yes |  | The ID of the route server peer to delete. |
| `DryRun` | boolean | no |  | A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DeleteRouteServerPeerResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RouteServerPeer` | [RouteServerPeer](shapes-11.md#routeserverpeer) |  | Information about the deleted route server peer. |

### `DeleteRouteTable`

- Deletes the specified route table. You must disassociate the route table from any subnets before you can delete it. You can't delete the main route table.
- HTTP: `POST /` with `Action=DeleteRouteTable`
- CLI: `aws ec2 delete-route-table`
- boto3: `delete_route_table` (client `ec2`)
- IAM actions: `ec2:DeleteRouteTable`

Request (`DeleteRouteTableRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `RouteTableId` | string | yes |  | The ID of the route table. |

Response: none

Example from the model (`smithy.api#examples` of `DeleteRouteTable`, lines 36513-36519 of the model file, verbatim): To delete a route table

```json
          {
            "title": "To delete a route table",
            "documentation": "This example deletes the specified route table.",
            "input": {
              "RouteTableId": "rtb-22574640"
            }
          }
```

### `DeleteSecondaryNetwork`

- Deletes a secondary network. You must delete all secondary subnets, virtual edge network gateways, and secondary network ACLs in the secondary network before you can delete the secondary network.
- HTTP: `POST /` with `Action=DeleteSecondaryNetwork`
- CLI: `aws ec2 delete-secondary-network`
- boto3: `delete_secondary_network` (client `ec2`)
- IAM actions: `ec2:DeleteSecondaryNetwork`

Request (`DeleteSecondaryNetworkRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientToken` | string | no |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [Ensure Idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html). |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `SecondaryNetworkId` | string | yes |  | The ID of the secondary network. |

Response (`DeleteSecondaryNetworkResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SecondaryNetwork` | [SecondaryNetwork](shapes-11.md#secondarynetwork) |  | Information about the secondary network. |
| `ClientToken` | string |  | Unique, case-sensitive identifier to ensure the idempotency of the request. Only returned if a client token was provided in the request. |

### `DeleteSecondaryNetworkAcl`

- Deletes a secondary network ACL. You must delete all associations for the secondary network ACL before you can delete it. You don't need to delete its entries first.
- HTTP: `POST /` with `Action=DeleteSecondaryNetworkAcl`
- CLI: `aws ec2 delete-secondary-network-acl`
- boto3: `delete_secondary_network_acl` (client `ec2`)
- IAM actions: not listed in the Service Authorization Reference

Request (`DeleteSecondaryNetworkAclRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientToken` | string | no |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [Ensure Idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html). |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `SecondaryNetworkAclId` | string | yes |  | The ID of the secondary network ACL. |

Response (`DeleteSecondaryNetworkAclResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SecondaryNetworkAcl` | [SecondaryNetworkAcl](shapes-11.md#secondarynetworkacl) |  | Information about the secondary network ACL. |
| `ClientToken` | string |  | Unique, case-sensitive identifier to ensure the idempotency of the request. Only returned if a client token was provided in the request. |

### `DeleteSecondaryNetworkAclAssociation`

- Deletes an association between a secondary network ACL and a secondary subnet.<br>A secondary subnet that isn't associated with a secondary network ACL denies all inbound and outbound traffic.
- HTTP: `POST /` with `Action=DeleteSecondaryNetworkAclAssociation`
- CLI: `aws ec2 delete-secondary-network-acl-association`
- boto3: `delete_secondary_network_acl_association` (client `ec2`)
- IAM actions: not listed in the Service Authorization Reference

Request (`DeleteSecondaryNetworkAclAssociationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientToken` | string | no |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [Ensure Idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html). |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `SecondaryNetworkAclAssociationId` | string | yes |  | The ID of the secondary network ACL association. |

Response (`DeleteSecondaryNetworkAclAssociationResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SecondaryNetworkAclAssociation` | [SecondaryNetworkAclAssociation](shapes-11.md#secondarynetworkaclassociation) |  | Information about the secondary network ACL association. |
| `ClientToken` | string |  | Unique, case-sensitive identifier to ensure the idempotency of the request. Only returned if a client token was provided in the request. |

### `DeleteSecondaryNetworkAclEntries`

- Deletes one or more entries from a secondary network ACL.<br>You identify each entry by its direction and rule number.
- HTTP: `POST /` with `Action=DeleteSecondaryNetworkAclEntries`
- CLI: `aws ec2 delete-secondary-network-acl-entries`
- boto3: `delete_secondary_network_acl_entries` (client `ec2`)
- IAM actions: not listed in the Service Authorization Reference

Request (`DeleteSecondaryNetworkAclEntriesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Entries` | list<[SecondaryNetworkAclEntryKeyRequest](shapes-10.md#secondarynetworkaclentrykeyrequest)> | no |  | The entries to delete. Each entry must exist in the secondary network ACL. |
| `SecondaryNetworkAclId` | string | yes |  | The ID of the secondary network ACL. |

Response (`DeleteSecondaryNetworkAclEntriesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SecondaryNetworkAclEntries` | list<[SecondaryNetworkAclEntry](shapes-10.md#secondarynetworkaclentry)> |  | Information about the entries that were deleted. |

Example from the model (`smithy.api#examples` of `DeleteSecondaryNetworkAclEntries`, lines 36748-36777 of the model file, verbatim): To delete an entry from a secondary network ACL

```json
          {
            "title": "To delete an entry from a secondary network ACL",
            "documentation": "This example deletes an inbound entry from a secondary network ACL.",
            "input": {
              "SecondaryNetworkAclId": "snacl-1234567890abcdef0",
              "Entries": [
                {
                  "Direction": "ingress",
                  "RuleNumber": 100
                }
              ]
            },
            "output": {
              "SecondaryNetworkAclEntries": [
                {
                  "SecondaryNetworkAclId": "snacl-1234567890abcdef0",
                  "RuleNumber": 100,
                  "Protocol": 6,
                  "PortRange": {
                    "From": 443,
                    "To": 443
                  },
                  "Ipv4CidrBlock": "0.0.0.0/0",
                  "Direction": "ingress",
                  "Action": "allow",
                  "OwnerId": "111122223333"
                }
              ]
            }
          }
```

### `DeleteSecondarySubnet`

- Deletes a secondary subnet. A secondary subnet must not contain any secondary interfaces prior to deletion.<br>A `virtual-edge` secondary subnet also must not have a route table association, route server peers, or a secondary network ACL association prior to deletion.
- HTTP: `POST /` with `Action=DeleteSecondarySubnet`
- CLI: `aws ec2 delete-secondary-subnet`
- boto3: `delete_secondary_subnet` (client `ec2`)
- IAM actions: `ec2:DeleteSecondarySubnet`

Request (`DeleteSecondarySubnetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientToken` | string | no |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [Ensure Idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html). |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `SecondarySubnetId` | string | yes |  | The ID of the secondary subnet to delete. |

Response (`DeleteSecondarySubnetResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SecondarySubnet` | [SecondarySubnet](shapes-11.md#secondarysubnet) |  | Information about the secondary subnet being deleted. |
| `ClientToken` | string |  | Unique, case-sensitive identifier to ensure the idempotency of the request. Only returned if a client token was provided in the request. |

### `DeleteSecurityGroup`

- Deletes a security group.<br>If you attempt to delete a security group that is associated with an instance or network interface, is referenced by another security group in the same VPC, or has a VPC association, the operation fails with `DependencyViolation`.
- HTTP: `POST /` with `Action=DeleteSecurityGroup`
- CLI: `aws ec2 delete-security-group`
- boto3: `delete_security_group` (client `ec2`)
- IAM actions: `ec2:DeleteSecurityGroup`

Request (`DeleteSecurityGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GroupId` | string | no |  | The ID of the security group. |
| `GroupName` | string | no |  | [Default VPC] The name of the security group. You can specify either the security group name or the security group ID. For security groups in a nondefault VPC, you must specify the security group ID. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DeleteSecurityGroupResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Return` | boolean |  | Returns `true` if the request succeeds; otherwise, returns an error. |
| `GroupId` | string |  | The ID of the deleted security group. |

Example from the model (`smithy.api#examples` of `DeleteSecurityGroup`, lines 37044-37051 of the model file, verbatim): To delete a security group

```json
          {
            "title": "To delete a security group",
            "documentation": "This example deletes the specified security group.",
            "input": {
              "GroupId": "sg-903004f8"
            },
            "output": {}
          }
```

### `DeleteSnapshot`

- Deletes the specified snapshot.<br>When you make periodic snapshots of a volume, the snapshots are incremental, and only the blocks on the device that have changed since your last snapshot are saved in the new snapshot. When you delete a snapshot, only the data not needed for any other snapshot is removed. So regardless of which prior snapshots have been deleted, all active snapshots will have access to all the information needed to restore the volume.<br>You cannot delete a snapshot of the root device of an EBS volume used by a registered AMI. You must first deregister the AMI before you can delete the snapshot.<br>For more information, see [Delete an Amazon EBS snapshot](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-deleting-snapshot.html) in the Amazon EBS User Guide.
- HTTP: `POST /` with `Action=DeleteSnapshot`
- CLI: `aws ec2 delete-snapshot`
- boto3: `delete_snapshot` (client `ec2`)
- IAM actions: `ec2:DeleteSnapshot`

Request (`DeleteSnapshotRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SnapshotId` | string | yes |  | The ID of the EBS snapshot. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response: none

Example from the model (`smithy.api#examples` of `DeleteSnapshot`, lines 37118-37125 of the model file, verbatim): To delete a snapshot

```json
          {
            "title": "To delete a snapshot",
            "documentation": "This example deletes a snapshot with the snapshot ID of ``snap-1234567890abcdef0``. If the command succeeds, no output is returned.",
            "input": {
              "SnapshotId": "snap-1234567890abcdef0"
            },
            "output": {}
          }
```

### `DeleteSpotDatafeedSubscription`

- Deletes the data feed for Spot Instances.
- HTTP: `POST /` with `Action=DeleteSpotDatafeedSubscription`
- CLI: `aws ec2 delete-spot-datafeed-subscription`
- boto3: `delete_spot_datafeed_subscription` (client `ec2`)
- IAM actions: `ec2:DeleteSpotDatafeedSubscription`

Request (`DeleteSpotDatafeedSubscriptionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response: none

Example from the model (`smithy.api#examples` of `DeleteSpotDatafeedSubscription`, lines 37197-37200 of the model file, verbatim): To cancel a Spot Instance data feed subscription

```json
          {
            "title": "To cancel a Spot Instance data feed subscription",
            "documentation": "This example deletes a Spot data feed subscription for the account."
          }
```

### `DeleteSubnet`

- Deletes the specified subnet. You must terminate all running instances in the subnet before you can delete the subnet.
- HTTP: `POST /` with `Action=DeleteSubnet`
- CLI: `aws ec2 delete-subnet`
- boto3: `delete_subnet` (client `ec2`)
- IAM actions: `ec2:DeleteSubnet`

Request (`DeleteSubnetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubnetId` | string | yes |  | The ID of the subnet. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response: none

Example from the model (`smithy.api#examples` of `DeleteSubnet`, lines 37232-37238 of the model file, verbatim): To delete a subnet

```json
          {
            "title": "To delete a subnet",
            "documentation": "This example deletes the specified subnet.",
            "input": {
              "SubnetId": "subnet-9d4a7b6c"
            }
          }
```

### `DeleteSubnetCidrReservation`

- Deletes a subnet CIDR reservation.
- HTTP: `POST /` with `Action=DeleteSubnetCidrReservation`
- CLI: `aws ec2 delete-subnet-cidr-reservation`
- boto3: `delete_subnet_cidr_reservation` (client `ec2`)
- IAM actions: `ec2:DeleteSubnetCidrReservation`

Request (`DeleteSubnetCidrReservationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubnetCidrReservationId` | string | yes |  | The ID of the subnet CIDR reservation. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DeleteSubnetCidrReservationResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DeletedSubnetCidrReservation` | [SubnetCidrReservation](shapes-12.md#subnetcidrreservation) |  | Information about the deleted subnet CIDR reservation. |

### `DeleteTags`

- Deletes the specified set of tags from the specified set of resources.<br>To list the current tags, use DescribeTags. For more information about tags, see [Tag your Amazon EC2 resources](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/Using_Tags.html) in the Amazon Elastic Compute Cloud User Guide.
- HTTP: `POST /` with `Action=DeleteTags`
- CLI: `aws ec2 delete-tags`
- boto3: `delete_tags` (client `ec2`)
- IAM actions: `ec2:DeleteTags`

Request (`DeleteTagsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Resources` | list<string> | yes |  | The IDs of the resources, separated by spaces.<br>Constraints: Up to 1000 resource IDs. We recommend breaking up this request into smaller batches. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The tags to delete. Specify a tag key and an optional tag value to delete specific tags. If you specify a tag key without a tag value, we delete any tag with this key regardless of its value. If you specify a tag key with an empty string as the tag value, we delete the tag only if its value is an empty string.<br>If you omit this parameter, we delete all user-defined tags for the specified resources. We do not delete Amazon Web Services-generated tags (tags that have the `aws:` prefix).<br>Constraints: Up to 1000 tags. |

Response: none

Example from the model (`smithy.api#examples` of `DeleteTags`, lines 37327-37341 of the model file, verbatim): To delete a tag from a resource

```json
          {
            "title": "To delete a tag from a resource",
            "documentation": "This example deletes the tag Stack=test from the specified image.",
            "input": {
              "Resources": [
                "ami-78a54011"
              ],
              "Tags": [
                {
                  "Key": "Stack",
                  "Value": "test"
                }
              ]
            }
          }
```

### `DeleteTrafficMirrorFilter`

- Deletes the specified Traffic Mirror filter.<br>You cannot delete a Traffic Mirror filter that is in use by a Traffic Mirror session.
- HTTP: `POST /` with `Action=DeleteTrafficMirrorFilter`
- CLI: `aws ec2 delete-traffic-mirror-filter`
- boto3: `delete_traffic_mirror_filter` (client `ec2`)
- IAM actions: `ec2:DeleteTrafficMirrorFilter`

Request (`DeleteTrafficMirrorFilterRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrafficMirrorFilterId` | string | yes |  | The ID of the Traffic Mirror filter. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DeleteTrafficMirrorFilterResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TrafficMirrorFilterId` | string |  | The ID of the Traffic Mirror filter. |

### `DeleteTrafficMirrorFilterRule`

- Deletes the specified Traffic Mirror rule.
- HTTP: `POST /` with `Action=DeleteTrafficMirrorFilterRule`
- CLI: `aws ec2 delete-traffic-mirror-filter-rule`
- boto3: `delete_traffic_mirror_filter_rule` (client `ec2`)
- IAM actions: `ec2:DeleteTrafficMirrorFilterRule`

Request (`DeleteTrafficMirrorFilterRuleRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrafficMirrorFilterRuleId` | string | yes |  | The ID of the Traffic Mirror rule. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DeleteTrafficMirrorFilterRuleResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TrafficMirrorFilterRuleId` | string |  | The ID of the deleted Traffic Mirror rule. |

### `DeleteTrafficMirrorSession`

- Deletes the specified Traffic Mirror session.
- HTTP: `POST /` with `Action=DeleteTrafficMirrorSession`
- CLI: `aws ec2 delete-traffic-mirror-session`
- boto3: `delete_traffic_mirror_session` (client `ec2`)
- IAM actions: `ec2:DeleteTrafficMirrorSession`

Request (`DeleteTrafficMirrorSessionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrafficMirrorSessionId` | string | yes |  | The ID of the Traffic Mirror session. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DeleteTrafficMirrorSessionResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TrafficMirrorSessionId` | string |  | The ID of the deleted Traffic Mirror session. |

### `DeleteTrafficMirrorTarget`

- Deletes the specified Traffic Mirror target.<br>You cannot delete a Traffic Mirror target that is in use by a Traffic Mirror session.
- HTTP: `POST /` with `Action=DeleteTrafficMirrorTarget`
- CLI: `aws ec2 delete-traffic-mirror-target`
- boto3: `delete_traffic_mirror_target` (client `ec2`)
- IAM actions: `ec2:DeleteTrafficMirrorTarget`

Request (`DeleteTrafficMirrorTargetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrafficMirrorTargetId` | string | yes |  | The ID of the Traffic Mirror target. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DeleteTrafficMirrorTargetResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TrafficMirrorTargetId` | string |  | The ID of the deleted Traffic Mirror target. |

### `DeleteTransitGateway`

- Deletes the specified transit gateway.
- HTTP: `POST /` with `Action=DeleteTransitGateway`
- CLI: `aws ec2 delete-transit-gateway`
- boto3: `delete_transit_gateway` (client `ec2`)
- IAM actions: `ec2:DeleteTransitGateway`

Request (`DeleteTransitGatewayRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayId` | string | yes |  | The ID of the transit gateway. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DeleteTransitGatewayResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TransitGateway` | [TransitGateway](shapes-15.md#transitgateway) |  | Information about the deleted transit gateway. |

### `DeleteTransitGatewayClientVpnAttachment`

- Deletes a Transit Gateway attachment for a Client VPN endpoint. The Transit Gateway owner can delete the attachment to remove the association between the Client VPN endpoint and the Transit Gateway.
- HTTP: `POST /` with `Action=DeleteTransitGatewayClientVpnAttachment`
- CLI: `aws ec2 delete-transit-gateway-client-vpn-attachment`
- boto3: `delete_transit_gateway_client_vpn_attachment` (client `ec2`)
- IAM actions: `ec2:DeleteTransitGatewayClientVpnAttachment`

Request (`DeleteTransitGatewayClientVpnAttachmentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayAttachmentId` | string | yes |  | The ID of the Transit Gateway attachment. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DeleteTransitGatewayClientVpnAttachmentResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TransitGatewayClientVpnAttachment` | [TransitGatewayClientVpnAttachment](shapes-12.md#transitgatewayclientvpnattachment) |  | Information about the Transit Gateway Client VPN attachment. |

### `DeleteTransitGatewayConnect`

- Deletes the specified Connect attachment. You must first delete any Connect peers for the attachment.
- HTTP: `POST /` with `Action=DeleteTransitGatewayConnect`
- CLI: `aws ec2 delete-transit-gateway-connect`
- boto3: `delete_transit_gateway_connect` (client `ec2`)
- IAM actions: `ec2:DeleteTransitGatewayConnect`

Request (`DeleteTransitGatewayConnectRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayAttachmentId` | string | yes |  | The ID of the Connect attachment. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DeleteTransitGatewayConnectResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TransitGatewayConnect` | [TransitGatewayConnect](shapes-12.md#transitgatewayconnect) |  | Information about the deleted Connect attachment. |

### `DeleteTransitGatewayConnectPeer`

- Deletes the specified Connect peer.
- HTTP: `POST /` with `Action=DeleteTransitGatewayConnectPeer`
- CLI: `aws ec2 delete-transit-gateway-connect-peer`
- boto3: `delete_transit_gateway_connect_peer` (client `ec2`)
- IAM actions: `ec2:DeleteTransitGatewayConnectPeer`

Request (`DeleteTransitGatewayConnectPeerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayConnectPeerId` | string | yes |  | The ID of the Connect peer. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DeleteTransitGatewayConnectPeerResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TransitGatewayConnectPeer` | [TransitGatewayConnectPeer](shapes-12.md#transitgatewayconnectpeer) |  | Information about the deleted Connect peer. |

### `DeleteTransitGatewayMeteringPolicy`

- Deletes a transit gateway metering policy.
- HTTP: `POST /` with `Action=DeleteTransitGatewayMeteringPolicy`
- CLI: `aws ec2 delete-transit-gateway-metering-policy`
- boto3: `delete_transit_gateway_metering_policy` (client `ec2`)
- IAM actions: `ec2:DeleteTransitGatewayMeteringPolicy`

Request (`DeleteTransitGatewayMeteringPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayMeteringPolicyId` | string | yes |  | The ID of the transit gateway metering policy to delete. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DeleteTransitGatewayMeteringPolicyResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TransitGatewayMeteringPolicy` | [TransitGatewayMeteringPolicy](shapes-12.md#transitgatewaymeteringpolicy) |  | Information about the deleted transit gateway metering policy. |

### `DeleteTransitGatewayMeteringPolicyEntry`

- Deletes an entry from a transit gateway metering policy.
- HTTP: `POST /` with `Action=DeleteTransitGatewayMeteringPolicyEntry`
- CLI: `aws ec2 delete-transit-gateway-metering-policy-entry`
- boto3: `delete_transit_gateway_metering_policy_entry` (client `ec2`)
- IAM actions: `ec2:DeleteTransitGatewayMeteringPolicyEntry`

Request (`DeleteTransitGatewayMeteringPolicyEntryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayMeteringPolicyId` | string | yes |  | The ID of the transit gateway metering policy containing the entry to delete. |
| `PolicyRuleNumber` | integer | yes |  | The rule number of the metering policy entry to delete. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DeleteTransitGatewayMeteringPolicyEntryResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TransitGatewayMeteringPolicyEntry` | [TransitGatewayMeteringPolicyEntry](shapes-12.md#transitgatewaymeteringpolicyentry) |  | Information about the deleted transit gateway metering policy entry. |

### `DeleteTransitGatewayMulticastDomain`

- Deletes the specified transit gateway multicast domain.
- HTTP: `POST /` with `Action=DeleteTransitGatewayMulticastDomain`
- CLI: `aws ec2 delete-transit-gateway-multicast-domain`
- boto3: `delete_transit_gateway_multicast_domain` (client `ec2`)
- IAM actions: `ec2:DeleteTransitGatewayMulticastDomain`

Request (`DeleteTransitGatewayMulticastDomainRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayMulticastDomainId` | string | yes |  | The ID of the transit gateway multicast domain. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DeleteTransitGatewayMulticastDomainResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TransitGatewayMulticastDomain` | [TransitGatewayMulticastDomain](shapes-12.md#transitgatewaymulticastdomain) |  | Information about the deleted transit gateway multicast domain. |

### `DeleteTransitGatewayNetworkFunctionAttachment`

- Deletes the specified network function attachment. The attachment must be in the `available` or `pendingAcceptance` state.
- HTTP: `POST /` with `Action=DeleteTransitGatewayNetworkFunctionAttachment`
- CLI: `aws ec2 delete-transit-gateway-network-function-attachment`
- boto3: `delete_transit_gateway_network_function_attachment` (client `ec2`)
- IAM actions: not listed in the Service Authorization Reference

Request (`DeleteTransitGatewayNetworkFunctionAttachmentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayAttachmentId` | string | yes |  | The ID of the network function attachment. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DeleteTransitGatewayNetworkFunctionAttachmentResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TransitGatewayNetworkFunctionAttachment` | [TransitGatewayNetworkFunctionAttachment](shapes-12.md#transitgatewaynetworkfunctionattachment) |  | Information about the deleted network function attachment. |

### `DeleteTransitGatewayPeeringAttachment`

- Deletes a transit gateway peering attachment.
- HTTP: `POST /` with `Action=DeleteTransitGatewayPeeringAttachment`
- CLI: `aws ec2 delete-transit-gateway-peering-attachment`
- boto3: `delete_transit_gateway_peering_attachment` (client `ec2`)
- IAM actions: `ec2:DeleteTransitGatewayPeeringAttachment`

Request (`DeleteTransitGatewayPeeringAttachmentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayAttachmentId` | string | yes |  | The ID of the transit gateway peering attachment. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DeleteTransitGatewayPeeringAttachmentResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TransitGatewayPeeringAttachment` | [TransitGatewayPeeringAttachment](shapes-12.md#transitgatewaypeeringattachment) |  | The transit gateway peering attachment. |

### `DeleteTransitGatewayPolicyTable`

- Deletes the specified transit gateway policy table.
- HTTP: `POST /` with `Action=DeleteTransitGatewayPolicyTable`
- CLI: `aws ec2 delete-transit-gateway-policy-table`
- boto3: `delete_transit_gateway_policy_table` (client `ec2`)
- IAM actions: `ec2:DeleteTransitGatewayPolicyTable`

Request (`DeleteTransitGatewayPolicyTableRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayPolicyTableId` | string | yes |  | The transit gateway policy table to delete. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DeleteTransitGatewayPolicyTableResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TransitGatewayPolicyTable` | [TransitGatewayPolicyTable](shapes-12.md#transitgatewaypolicytable) |  | Provides details about the deleted transit gateway policy table. |

### `DeleteTransitGatewayPolicyTableEntry`

- Deletes the specified transit gateway policy table entry.
- HTTP: `POST /` with `Action=DeleteTransitGatewayPolicyTableEntry`
- CLI: `aws ec2 delete-transit-gateway-policy-table-entry`
- boto3: `delete_transit_gateway_policy_table_entry` (client `ec2`)
- IAM actions: `ec2:DeleteTransitGatewayPolicyTableEntry`

Request (`DeleteTransitGatewayPolicyTableEntryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayPolicyTableId` | string | yes |  | The ID of the transit gateway policy table. |
| `PolicyRuleNumber` | string | yes |  | The rule number of the policy table entry to delete. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DeleteTransitGatewayPolicyTableEntryResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TransitGatewayPolicyTableEntry` | [TransitGatewayPolicyTableEntry](shapes-12.md#transitgatewaypolicytableentry) |  | Describes a transit gateway policy table entry |

### `DeleteTransitGatewayPrefixListReference`

- Deletes a reference (route) to a prefix list in a specified transit gateway route table.
- HTTP: `POST /` with `Action=DeleteTransitGatewayPrefixListReference`
- CLI: `aws ec2 delete-transit-gateway-prefix-list-reference`
- boto3: `delete_transit_gateway_prefix_list_reference` (client `ec2`)
- IAM actions: `ec2:DeleteTransitGatewayPrefixListReference`

Request (`DeleteTransitGatewayPrefixListReferenceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayRouteTableId` | string | yes |  | The ID of the route table. |
| `PrefixListId` | string | yes |  | The ID of the prefix list. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DeleteTransitGatewayPrefixListReferenceResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TransitGatewayPrefixListReference` | [TransitGatewayPrefixListReference](shapes-12.md#transitgatewayprefixlistreference) |  | Information about the deleted prefix list reference. |

### `DeleteTransitGatewayRoute`

- Deletes the specified route from the specified transit gateway route table.
- HTTP: `POST /` with `Action=DeleteTransitGatewayRoute`
- CLI: `aws ec2 delete-transit-gateway-route`
- boto3: `delete_transit_gateway_route` (client `ec2`)
- IAM actions: `ec2:DeleteTransitGatewayRoute`

Request (`DeleteTransitGatewayRouteRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayRouteTableId` | string | yes |  | The ID of the transit gateway route table. |
| `DestinationCidrBlock` | string | yes |  | The CIDR range for the route. This must match the CIDR for the route exactly. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DeleteTransitGatewayRouteResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Route` | [TransitGatewayRoute](shapes-13.md#transitgatewayroute) |  | Information about the route. |

### `DeleteTransitGatewayRouteTable`

- Deletes the specified transit gateway route table. Before you can delete a transit gateway route table, you must disassociate all attachments from it by using DisassociateTransitGatewayRouteTable and wait for the disassociations to complete. You can't delete a transit gateway route table that is the default association route table or default propagation route table for the transit gateway. To change the default route tables, use ModifyTransitGateway.
- HTTP: `POST /` with `Action=DeleteTransitGatewayRouteTable`
- CLI: `aws ec2 delete-transit-gateway-route-table`
- boto3: `delete_transit_gateway_route_table` (client `ec2`)
- IAM actions: `ec2:DeleteTransitGatewayRouteTable`

Request (`DeleteTransitGatewayRouteTableRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayRouteTableId` | string | yes |  | The ID of the transit gateway route table. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DeleteTransitGatewayRouteTableResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TransitGatewayRouteTable` | [TransitGatewayRouteTable](shapes-13.md#transitgatewayroutetable) |  | Information about the deleted transit gateway route table. |

### `DeleteTransitGatewayRouteTableAnnouncement`

- Advertises to the transit gateway that a transit gateway route table is deleted.
- HTTP: `POST /` with `Action=DeleteTransitGatewayRouteTableAnnouncement`
- CLI: `aws ec2 delete-transit-gateway-route-table-announcement`
- boto3: `delete_transit_gateway_route_table_announcement` (client `ec2`)
- IAM actions: `ec2:DeleteTransitGatewayRouteTableAnnouncement`

Request (`DeleteTransitGatewayRouteTableAnnouncementRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayRouteTableAnnouncementId` | string | yes |  | The transit gateway route table ID that's being deleted. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DeleteTransitGatewayRouteTableAnnouncementResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TransitGatewayRouteTableAnnouncement` | [TransitGatewayRouteTableAnnouncement](shapes-13.md#transitgatewayroutetableannouncement) |  | Provides details about a deleted transit gateway route table. |

### `DeleteTransitGatewayVpcAttachment`

- Deletes the specified VPC attachment.
- HTTP: `POST /` with `Action=DeleteTransitGatewayVpcAttachment`
- CLI: `aws ec2 delete-transit-gateway-vpc-attachment`
- boto3: `delete_transit_gateway_vpc_attachment` (client `ec2`)
- IAM actions: `ec2:DeleteTransitGatewayVpcAttachment`

Request (`DeleteTransitGatewayVpcAttachmentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayAttachmentId` | string | yes |  | The ID of the attachment. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DeleteTransitGatewayVpcAttachmentResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TransitGatewayVpcAttachment` | [TransitGatewayVpcAttachment](shapes-13.md#transitgatewayvpcattachment) |  | Information about the deleted VPC attachment. |

### `DeleteVerifiedAccessEndpoint`

- Delete an Amazon Web Services Verified Access endpoint.
- HTTP: `POST /` with `Action=DeleteVerifiedAccessEndpoint`
- CLI: `aws ec2 delete-verified-access-endpoint`
- boto3: `delete_verified_access_endpoint` (client `ec2`)
- IAM actions: `ec2:DeleteVerifiedAccessEndpoint`

Request (`DeleteVerifiedAccessEndpointRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VerifiedAccessEndpointId` | string | yes |  | The ID of the Verified Access endpoint. |
| `ClientToken` | string | no |  | A unique, case-sensitive token that you provide to ensure idempotency of your modification request. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html). |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DeleteVerifiedAccessEndpointResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VerifiedAccessEndpoint` | [VerifiedAccessEndpoint](shapes-13.md#verifiedaccessendpoint) |  | Details about the Verified Access endpoint. |

### `DeleteVerifiedAccessGroup`

- Delete an Amazon Web Services Verified Access group.
- HTTP: `POST /` with `Action=DeleteVerifiedAccessGroup`
- CLI: `aws ec2 delete-verified-access-group`
- boto3: `delete_verified_access_group` (client `ec2`)
- IAM actions: `ec2:DeleteVerifiedAccessGroup`

Request (`DeleteVerifiedAccessGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VerifiedAccessGroupId` | string | yes |  | The ID of the Verified Access group. |
| `ClientToken` | string | no |  | A unique, case-sensitive token that you provide to ensure idempotency of your modification request. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html). |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DeleteVerifiedAccessGroupResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VerifiedAccessGroup` | [VerifiedAccessGroup](shapes-13.md#verifiedaccessgroup) |  | Details about the Verified Access group. |

### `DeleteVerifiedAccessInstance`

- Delete an Amazon Web Services Verified Access instance.
- HTTP: `POST /` with `Action=DeleteVerifiedAccessInstance`
- CLI: `aws ec2 delete-verified-access-instance`
- boto3: `delete_verified_access_instance` (client `ec2`)
- IAM actions: `ec2:DeleteVerifiedAccessInstance`

Request (`DeleteVerifiedAccessInstanceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VerifiedAccessInstanceId` | string | yes |  | The ID of the Verified Access instance. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `ClientToken` | string | no |  | A unique, case-sensitive token that you provide to ensure idempotency of your modification request. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html). |

Response (`DeleteVerifiedAccessInstanceResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VerifiedAccessInstance` | [VerifiedAccessInstance](shapes-13.md#verifiedaccessinstance) |  | Details about the Verified Access instance. |

### `DeleteVerifiedAccessTrustProvider`

- Delete an Amazon Web Services Verified Access trust provider.
- HTTP: `POST /` with `Action=DeleteVerifiedAccessTrustProvider`
- CLI: `aws ec2 delete-verified-access-trust-provider`
- boto3: `delete_verified_access_trust_provider` (client `ec2`)
- IAM actions: `ec2:DeleteVerifiedAccessTrustProvider`

Request (`DeleteVerifiedAccessTrustProviderRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VerifiedAccessTrustProviderId` | string | yes |  | The ID of the Verified Access trust provider. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `ClientToken` | string | no |  | A unique, case-sensitive token that you provide to ensure idempotency of your modification request. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html). |

Response (`DeleteVerifiedAccessTrustProviderResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VerifiedAccessTrustProvider` | [VerifiedAccessTrustProvider](shapes-13.md#verifiedaccesstrustprovider) |  | Details about the Verified Access trust provider. |

### `DeleteVirtualEdgeNetworkGateway`

- Deletes a virtual edge network gateway. A virtual edge network gateway must not have any route tables or allowed advertisements prior to deletion.
- HTTP: `POST /` with `Action=DeleteVirtualEdgeNetworkGateway`
- CLI: `aws ec2 delete-virtual-edge-network-gateway`
- boto3: `delete_virtual_edge_network_gateway` (client `ec2`)
- IAM actions: not listed in the Service Authorization Reference

Request (`DeleteVirtualEdgeNetworkGatewayRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientToken` | string | no |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [Ensure Idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html). |
| `VirtualEdgeNetworkGatewayId` | string | yes |  | The ID of the virtual edge network gateway. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DeleteVirtualEdgeNetworkGatewayResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VirtualEdgeNetworkGateway` | [VirtualEdgeNetworkGateway](shapes-14.md#virtualedgenetworkgateway) |  | Information about the virtual edge network gateway. |
| `ClientToken` | string |  | Unique, case-sensitive identifier to ensure the idempotency of the request. Only returned if a client token was provided in the request. |

### `DeleteVirtualEdgeNetworkGatewayAllowedAdvertisement`

- Deletes an allowed advertisement from a virtual edge network gateway.<br>An allowed advertisement is identified by the ID of the virtual edge network gateway and its CIDR block.<br>An allowed advertisement must not be used by a secondary subnet, and must not cover an advertised route, prior to deletion.
- HTTP: `POST /` with `Action=DeleteVirtualEdgeNetworkGatewayAllowedAdvertisement`
- CLI: `aws ec2 delete-virtual-edge-network-gateway-allowed-advertisement`
- boto3: `delete_virtual_edge_network_gateway_allowed_advertisement` (client `ec2`)
- IAM actions: not listed in the Service Authorization Reference

Request (`DeleteVirtualEdgeNetworkGatewayAllowedAdvertisementRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VirtualEdgeNetworkGatewayId` | string | yes |  | The ID of the virtual edge network gateway. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Ipv4CidrBlock` | string | no |  | The IPv4 CIDR block of the allowed advertisement. You must specify either `Ipv4CidrBlock` or `Ipv6CidrBlock`, but not both. |
| `Ipv6CidrBlock` | string | no |  | The IPv6 CIDR block of the allowed advertisement. You must specify either `Ipv4CidrBlock` or `Ipv6CidrBlock`, but not both. |

Response (`DeleteVirtualEdgeNetworkGatewayAllowedAdvertisementResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VirtualEdgeNetworkGatewayAllowedAdvertisement` | [VirtualEdgeNetworkGatewayAllowedAdvertisement](shapes-14.md#virtualedgenetworkgatewayallowedadvertisement) |  | Information about the allowed advertisement. |

Example from the model (`smithy.api#examples` of `DeleteVirtualEdgeNetworkGatewayAllowedAdvertisement`, lines 38694-38713 of the model file, verbatim): To delete an allowed advertisement

```json
          {
            "title": "To delete an allowed advertisement",
            "documentation": "This example deletes the allowed advertisement for a CIDR block from a virtual edge network gateway.",
            "input": {
              "VirtualEdgeNetworkGatewayId": "vengw-1234567890abcdef0",
              "Ipv4CidrBlock": "203.0.113.0/24"
            },
            "output": {
              "VirtualEdgeNetworkGatewayAllowedAdvertisement": {
                "VirtualEdgeNetworkGatewayId": "vengw-1234567890abcdef0",
                "IpamPoolId": "ipam-pool-1234567890abcdef0",
                "Ipv4CidrBlock": "203.0.113.0/24",
                "OwnerId": "111122223333",
                "State": "delete-in-progress",
                "Types": [
                  "internet"
                ]
              }
            }
          }
```

### `DeleteVirtualEdgeNetworkGatewayRouteTable`

- Deletes a virtual edge network gateway route table. A route table must not have any route table associations prior to deletion. You don't need to delete the routes in the route table first.
- HTTP: `POST /` with `Action=DeleteVirtualEdgeNetworkGatewayRouteTable`
- CLI: `aws ec2 delete-virtual-edge-network-gateway-route-table`
- boto3: `delete_virtual_edge_network_gateway_route_table` (client `ec2`)
- IAM actions: not listed in the Service Authorization Reference

Request (`DeleteVirtualEdgeNetworkGatewayRouteTableRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientToken` | string | no |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [Ensure Idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html). |
| `VirtualEdgeNetworkGatewayRouteTableId` | string | yes |  | The ID of the virtual edge network gateway route table. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DeleteVirtualEdgeNetworkGatewayRouteTableResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VirtualEdgeNetworkGatewayRouteTable` | [VirtualEdgeNetworkGatewayRouteTable](shapes-14.md#virtualedgenetworkgatewayroutetable) |  | Information about the virtual edge network gateway route table. |
| `ClientToken` | string |  | Unique, case-sensitive identifier to ensure the idempotency of the request. Only returned if a client token was provided in the request. |

### `DeleteVirtualEdgeNetworkGatewayRouteTableAssociation`

- Deletes an association between a virtual edge network gateway route table and a secondary subnet.
- HTTP: `POST /` with `Action=DeleteVirtualEdgeNetworkGatewayRouteTableAssociation`
- CLI: `aws ec2 delete-virtual-edge-network-gateway-route-table-association`
- boto3: `delete_virtual_edge_network_gateway_route_table_association` (client `ec2`)
- IAM actions: not listed in the Service Authorization Reference

Request (`DeleteVirtualEdgeNetworkGatewayRouteTableAssociationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientToken` | string | no |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [Ensure Idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html). |
| `VirtualEdgeNetworkGatewayRouteTableAssociationId` | string | yes |  | The ID of the virtual edge network gateway route table association. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DeleteVirtualEdgeNetworkGatewayRouteTableAssociationResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VirtualEdgeNetworkGatewayRouteTableAssociation` | [VirtualEdgeNetworkGatewayRouteTableAssociation](shapes-14.md#virtualedgenetworkgatewayroutetableassociation) |  | Information about the virtual edge network gateway route table association. |
| `ClientToken` | string |  | Unique, case-sensitive identifier to ensure the idempotency of the request. Only returned if a client token was provided in the request. |

### `DeleteVirtualEdgeNetworkGatewayRoutes`

- Deletes one or more static routes from a virtual edge network gateway route table.<br>You identify each route by its destination CIDR block. Route deletions are atomic: either all of the specified routes are deleted or none of them are.
- HTTP: `POST /` with `Action=DeleteVirtualEdgeNetworkGatewayRoutes`
- CLI: `aws ec2 delete-virtual-edge-network-gateway-routes`
- boto3: `delete_virtual_edge_network_gateway_routes` (client `ec2`)
- IAM actions: not listed in the Service Authorization Reference

Request (`DeleteVirtualEdgeNetworkGatewayRoutesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VirtualEdgeNetworkGatewayRouteTableId` | string | yes |  | The ID of the virtual edge network gateway route table. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Ipv4DestinationCidrBlocks` | list<string> | no |  | The IPv4 destination CIDR blocks of the routes to delete. You must specify either `Ipv4DestinationCidrBlocks` or `Ipv6DestinationCidrBlocks`, but not both. |
| `Ipv6DestinationCidrBlocks` | list<string> | no |  | The IPv6 destination CIDR blocks of the routes to delete. You must specify either `Ipv4DestinationCidrBlocks` or `Ipv6DestinationCidrBlocks`, but not both. |

Response (`DeleteVirtualEdgeNetworkGatewayRoutesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VirtualEdgeNetworkGatewayRoutes` | list<[VirtualEdgeNetworkGatewayRoute](shapes-14.md#virtualedgenetworkgatewayroute)> |  | Information about the routes that were deleted. |

Example from the model (`smithy.api#examples` of `DeleteVirtualEdgeNetworkGatewayRoutes`, lines 39033-39054 of the model file, verbatim): To delete a route from a route table

```json
          {
            "title": "To delete a route from a route table",
            "documentation": "This example deletes the default route from a route table.",
            "input": {
              "VirtualEdgeNetworkGatewayRouteTableId": "vengw-rtb-1234567890abcdef0",
              "Ipv4DestinationCidrBlocks": [
                "0.0.0.0/0"
              ]
            },
            "output": {
              "VirtualEdgeNetworkGatewayRoutes": [
                {
                  "VirtualEdgeNetworkGatewayRouteTableId": "vengw-rtb-1234567890abcdef0",
                  "Ipv4DestinationCidrBlock": "0.0.0.0/0",
                  "TargetType": "internet",
                  "RoutePreference": 1,
                  "Mtu": 1500,
                  "OwnerId": "111122223333"
                }
              ]
            }
          }
```

### `DeleteVirtualEdgeNetworkRouteServerPeer`

- Deletes a virtual edge network route server peer.
- HTTP: `POST /` with `Action=DeleteVirtualEdgeNetworkRouteServerPeer`
- CLI: `aws ec2 delete-virtual-edge-network-route-server-peer`
- boto3: `delete_virtual_edge_network_route_server_peer` (client `ec2`)
- IAM actions: not listed in the Service Authorization Reference

Request (`DeleteVirtualEdgeNetworkRouteServerPeerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientToken` | string | no |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [Ensure Idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html). |
| `VirtualEdgeNetworkRouteServerPeerId` | string | yes |  | The ID of the route server peer. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DeleteVirtualEdgeNetworkRouteServerPeerResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VirtualEdgeNetworkRouteServerPeer` | [VirtualEdgeNetworkRouteServerPeer](shapes-14.md#virtualedgenetworkrouteserverpeer) |  | Information about the route server peer. |
| `ClientToken` | string |  | Unique, case-sensitive identifier to ensure the idempotency of the request. Only returned if a client token was provided in the request. |

### `DeleteVolume`

- Deletes the specified EBS volume. The volume must be in the `available` state (not attached to an instance).<br>The volume can remain in the `deleting` state for several minutes.<br>For more information, see [Delete an Amazon EBS volume](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-deleting-volume.html) in the Amazon EBS User Guide.
- HTTP: `POST /` with `Action=DeleteVolume`
- CLI: `aws ec2 delete-volume`
- boto3: `delete_volume` (client `ec2`)
- IAM actions: `ec2:DeleteVolume`

Request (`DeleteVolumeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VolumeId` | string | yes |  | The ID of the volume. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response: none

Example from the model (`smithy.api#examples` of `DeleteVolume`, lines 39229-39236 of the model file, verbatim): To delete a volume

```json
          {
            "title": "To delete a volume",
            "documentation": "This example deletes an available volume with the volume ID of ``vol-049df61146c4d7901``. If the command succeeds, no output is returned.",
            "input": {
              "VolumeId": "vol-049df61146c4d7901"
            },
            "output": {}
          }
```

### `DeleteVpc`

- Deletes the specified VPC. You must detach or delete all gateways and resources that are associated with the VPC before you can delete it. For example, you must terminate all instances running in the VPC, delete all security groups associated with the VPC (except the default one), delete all route tables associated with the VPC (except the default one), and so on. When you delete the VPC, it deletes the default security group, network ACL, and route table for the VPC.<br>If you created a flow log for the VPC that you are deleting, note that flow logs for deleted VPCs are eventually automatically removed.
- HTTP: `POST /` with `Action=DeleteVpc`
- CLI: `aws ec2 delete-vpc`
- boto3: `delete_vpc` (client `ec2`)
- IAM actions: `ec2:DeleteVpc`

Request (`DeleteVpcRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpcId` | string | yes |  | The ID of the VPC. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response: none

Example from the model (`smithy.api#examples` of `DeleteVpc`, lines 39275-39281 of the model file, verbatim): To delete a VPC

```json
          {
            "title": "To delete a VPC",
            "documentation": "This example deletes the specified VPC.",
            "input": {
              "VpcId": "vpc-a01106c2"
            }
          }
```

### `DeleteVpcBlockPublicAccessExclusion`

- Delete a VPC Block Public Access (BPA) exclusion. A VPC BPA exclusion is a mode that can be applied to a single VPC or subnet that exempts it from the account’s BPA mode and will allow bidirectional or egress-only access. You can create BPA exclusions for VPCs and subnets even when BPA is not enabled on the account to ensure that there is no traffic disruption to the exclusions when VPC BPA is turned on. To learn more about VPC BPA, see [Block public access to VPCs and subnets](https://docs.aws.amazon.com/vpc/latest/userguide/security-vpc-bpa.html) in the Amazon VPC User Guide.
- HTTP: `POST /` with `Action=DeleteVpcBlockPublicAccessExclusion`
- CLI: `aws ec2 delete-vpc-block-public-access-exclusion`
- boto3: `delete_vpc_block_public_access_exclusion` (client `ec2`)
- IAM actions: `ec2:DeleteVpcBlockPublicAccessExclusion`

Request (`DeleteVpcBlockPublicAccessExclusionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `ExclusionId` | string | yes |  | The ID of the exclusion. |

Response (`DeleteVpcBlockPublicAccessExclusionResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VpcBlockPublicAccessExclusion` | [VpcBlockPublicAccessExclusion](shapes-15.md#vpcblockpublicaccessexclusion) |  | Details about an exclusion. |

### `DeleteVpcEncryptionControl`

- Deletes a VPC Encryption Control configuration. This removes the encryption policy enforcement from the specified VPC.<br>For more information, see [Enforce VPC encryption in transit](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-encryption-controls.html) in the Amazon VPC User Guide.
- HTTP: `POST /` with `Action=DeleteVpcEncryptionControl`
- CLI: `aws ec2 delete-vpc-encryption-control`
- boto3: `delete_vpc_encryption_control` (client `ec2`)
- IAM actions: `ec2:DeleteVpcEncryptionControl`

Request (`DeleteVpcEncryptionControlRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `VpcEncryptionControlId` | string | yes |  | The ID of the VPC Encryption Control resource to delete. |

Response (`DeleteVpcEncryptionControlResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VpcEncryptionControl` | [VpcEncryptionControl](shapes-15.md#vpcencryptioncontrol) |  | Information about the deleted VPC Encryption Control configuration. |

### `DeleteVpcEndpointConnectionNotifications`

- Deletes the specified VPC endpoint connection notifications.
- HTTP: `POST /` with `Action=DeleteVpcEndpointConnectionNotifications`
- CLI: `aws ec2 delete-vpc-endpoint-connection-notifications`
- boto3: `delete_vpc_endpoint_connection_notifications` (client `ec2`)
- IAM actions: `ec2:DeleteVpcEndpointConnectionNotifications`

Request (`DeleteVpcEndpointConnectionNotificationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `ConnectionNotificationIds` | list<string> | yes |  | The IDs of the notifications. |

Response (`DeleteVpcEndpointConnectionNotificationsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Unsuccessful` | list<[UnsuccessfulItem](shapes-13.md#unsuccessfulitem)> |  | Information about the notifications that could not be deleted successfully. |

### `DeleteVpcEndpointServiceConfigurations`

- Deletes the specified VPC endpoint service configurations. Before you can delete an endpoint service configuration, you must reject any `Available` or `PendingAcceptance` interface endpoint connections that are attached to the service.
- HTTP: `POST /` with `Action=DeleteVpcEndpointServiceConfigurations`
- CLI: `aws ec2 delete-vpc-endpoint-service-configurations`
- boto3: `delete_vpc_endpoint_service_configurations` (client `ec2`)
- IAM actions: `ec2:DeleteVpcEndpointServiceConfigurations`

Request (`DeleteVpcEndpointServiceConfigurationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `ServiceIds` | list<string> | yes |  | The IDs of the services. |

Response (`DeleteVpcEndpointServiceConfigurationsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Unsuccessful` | list<[UnsuccessfulItem](shapes-13.md#unsuccessfulitem)> |  | Information about the service configurations that were not deleted, if applicable. |

### `DeleteVpcEndpoints`

- Deletes the specified VPC endpoints.<br>When you delete a gateway endpoint, we delete the endpoint routes in the route tables for the endpoint.<br>When you delete a Gateway Load Balancer endpoint, we delete its endpoint network interfaces. You can only delete Gateway Load Balancer endpoints when the routes that are associated with the endpoint are deleted.<br>When you delete an interface endpoint, we delete its endpoint network interfaces.
- HTTP: `POST /` with `Action=DeleteVpcEndpoints`
- CLI: `aws ec2 delete-vpc-endpoints`
- boto3: `delete_vpc_endpoints` (client `ec2`)
- IAM actions: `ec2:DeleteVpcEndpoints`

Request (`DeleteVpcEndpointsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `VpcEndpointIds` | list<string> | yes |  | The IDs of the VPC endpoints. |

Response (`DeleteVpcEndpointsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Unsuccessful` | list<[UnsuccessfulItem](shapes-13.md#unsuccessfulitem)> |  | Information about the VPC endpoints that were not successfully deleted. |

### `DeleteVpcPeeringConnection`

- Deletes a VPC peering connection. Either the owner of the requester VPC or the owner of the accepter VPC can delete the VPC peering connection if it's in the `active` state. The owner of the requester VPC can delete a VPC peering connection in the `pending-acceptance` state. You cannot delete a VPC peering connection that's in the `failed` or `rejected` state.
- HTTP: `POST /` with `Action=DeleteVpcPeeringConnection`
- CLI: `aws ec2 delete-vpc-peering-connection`
- boto3: `delete_vpc_peering_connection` (client `ec2`)
- IAM actions: `ec2:DeleteVpcPeeringConnection`

Request (`DeleteVpcPeeringConnectionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `VpcPeeringConnectionId` | string | yes |  | The ID of the VPC peering connection. |

Response (`DeleteVpcPeeringConnectionResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Return` | boolean |  | Returns `true` if the request succeeds; otherwise, it returns an error. |

### `DeleteVpnConcentrator`

- Deletes the specified VPN concentrator.
- HTTP: `POST /` with `Action=DeleteVpnConcentrator`
- CLI: `aws ec2 delete-vpn-concentrator`
- boto3: `delete_vpn_concentrator` (client `ec2`)
- IAM actions: `ec2:DeleteVpnConcentrator`

Request (`DeleteVpnConcentratorRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpnConcentratorId` | string | yes |  | The ID of the VPN concentrator to delete. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DeleteVpnConcentratorResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Return` | boolean |  | Returns `true` if the request succeeds; otherwise, it returns an error. |

### `DeleteVpnConnection`

- Deletes the specified VPN connection.<br>If you're deleting the VPC and its associated components, we recommend that you detach the virtual private gateway from the VPC and delete the VPC before deleting the VPN connection. If you believe that the tunnel credentials for your VPN connection have been compromised, you can delete the VPN connection and create a new one that has new keys, without needing to delete the VPC or virtual private gateway. If you create a new VPN connection, you must reconfigure the customer gateway device using the new configuration information returned with the new VPN connection ID.<br>For certificate-based authentication, delete all Certificate Manager (ACM) private certificates used for the Amazon Web Services-side tunnel endpoints for the VPN connection before deleting the VPN connection.
- HTTP: `POST /` with `Action=DeleteVpnConnection`
- CLI: `aws ec2 delete-vpn-connection`
- boto3: `delete_vpn_connection` (client `ec2`)
- IAM actions: `ec2:DeleteVpnConnection`

Request (`DeleteVpnConnectionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpnConnectionId` | string | yes |  | The ID of the VPN connection. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response: none

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ec2/service/2016-11-15/ec2-2016-11-15.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ec2.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/ec2/2016-11-15/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published (counts for the whole service): the Service Authorization Reference JSON maps 5 operation(s) of this service to IAM actions that the documentation does not map (shown as "not listed"). The JSON states no license, so it is used only for a local cross-check and nothing from it is shown.
- 8 official example(s) of the operations on this page are not shown: the secret-pattern gate matched a value that is neither one of the documented AWS example credentials on its allowlist nor a value containing the uppercase placeholder marker `EXAMPLE`.
- Source: https://docs.aws.amazon.com/cli/latest/reference/ec2/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
