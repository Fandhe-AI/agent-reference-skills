---
source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/ec2/service/2016-11-15/ec2-2016-11-15.json
---

# Amazon Elastic Compute Cloud operations (ec2) (part 18/19)

## Signature / Usage

Operations of `ec2` (sdkId `EC2`, protocol `ec2Query`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `ReplaceNetworkAclEntry`

- Replaces an entry (rule) in a network ACL. For more information, see [Network ACLs](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-network-acls.html) in the Amazon VPC User Guide.
- HTTP: `POST /` with `Action=ReplaceNetworkAclEntry`
- CLI: `aws ec2 replace-network-acl-entry`
- boto3: `replace_network_acl_entry` (client `ec2`)
- IAM actions: `ec2:ReplaceNetworkAclEntry`

Request (`ReplaceNetworkAclEntryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `NetworkAclId` | string | yes |  | The ID of the ACL. |
| `RuleNumber` | integer | yes |  | The rule number of the entry to replace. |
| `Protocol` | string | yes |  | The protocol number. A value of "-1" means all protocols. If you specify "-1" or a protocol number other than "6" (TCP), "17" (UDP), or "1" (ICMP), traffic on all ports is allowed, regardless of any ports or ICMP types or codes that you specify. If you specify protocol "58" (ICMPv6) and specify an IPv4 CIDR block, traffic for all ICMP types and codes allowed, regardless of any that you specify. If you specify protocol "58" (ICMPv6) and specify an IPv6 CIDR block, you must specify an ICMP type and code. |
| `RuleAction` | [RuleAction](shapes-9.md#ruleaction) | yes |  | Indicates whether to allow or deny the traffic that matches the rule. |
| `Egress` | boolean | yes |  | Indicates whether to replace the egress rule.<br>Default: If no value is specified, we replace the ingress rule. |
| `CidrBlock` | string | no |  | The IPv4 network range to allow or deny, in CIDR notation (for example `172.16.0.0/24`). |
| `Ipv6CidrBlock` | string | no |  | The IPv6 network range to allow or deny, in CIDR notation (for example `2001:bd8:1234:1a00::/64`). |
| `IcmpTypeCode` | [IcmpTypeCode](shapes-4.md#icmptypecode) | no |  | ICMP protocol: The ICMP or ICMPv6 type and code. Required if specifying protocol 1 (ICMP) or protocol 58 (ICMPv6) with an IPv6 CIDR block. |
| `PortRange` | [PortRange](shapes-8.md#portrange) | no |  | TCP or UDP protocols: The range of ports the rule applies to. Required if specifying protocol 6 (TCP) or 17 (UDP). |

Response: none

Example from the model (`smithy.api#examples` of `ReplaceNetworkAclEntry`, lines 129567-129582 of the model file, verbatim): To replace a network ACL entry

```json
          {
            "title": "To replace a network ACL entry",
            "documentation": "This example replaces an entry for the specified network ACL. The new rule 100 allows ingress traffic from 203.0.113.12/24 on UDP port 53 (DNS) into any associated subnet.",
            "input": {
              "NetworkAclId": "acl-5fb85d36",
              "RuleNumber": 100,
              "Protocol": "17",
              "RuleAction": "allow",
              "Egress": false,
              "CidrBlock": "203.0.113.12/24",
              "PortRange": {
                "From": 53,
                "To": 53
              }
            }
          }
```

### `ReplaceRoute`

- Replaces an existing route within a route table in a VPC.<br>You must specify either a destination CIDR block or a prefix list ID. You must also specify exactly one of the resources from the parameter list, or reset the local route to its default target.<br>For more information, see [Route tables](https://docs.aws.amazon.com/vpc/latest/userguide/VPC_Route_Tables.html) in the Amazon VPC User Guide.
- HTTP: `POST /` with `Action=ReplaceRoute`
- CLI: `aws ec2 replace-route`
- boto3: `replace_route` (client `ec2`)
- IAM actions: `ec2:ReplaceRoute`

Request (`ReplaceRouteRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DestinationPrefixListId` | string | no |  | The ID of the prefix list for the route. |
| `VpcEndpointId` | string | no |  | The ID of a VPC endpoint. Supported for Gateway Load Balancer endpoints only. |
| `LocalTarget` | boolean | no |  | Specifies whether to reset the local route to its default target (`local`). |
| `TransitGatewayId` | string | no |  | The ID of a transit gateway. |
| `LocalGatewayId` | string | no |  | The ID of the local gateway. |
| `CarrierGatewayId` | string | no |  | [IPv4 traffic only] The ID of a carrier gateway. |
| `CoreNetworkArn` | string | no |  | The Amazon Resource Name (ARN) of the core network. |
| `OdbNetworkArn` | string | no |  | The Amazon Resource Name (ARN) of the ODB network. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `RouteTableId` | string | yes |  | The ID of the route table. |
| `DestinationCidrBlock` | string | no |  | The IPv4 CIDR address block used for the destination match. The value that you provide must match the CIDR of an existing route in the table. |
| `GatewayId` | string | no |  | The ID of an internet gateway or virtual private gateway. |
| `DestinationIpv6CidrBlock` | string | no |  | The IPv6 CIDR address block used for the destination match. The value that you provide must match the CIDR of an existing route in the table. |
| `EgressOnlyInternetGatewayId` | string | no |  | [IPv6 traffic only] The ID of an egress-only internet gateway. |
| `InstanceId` | string | no |  | The ID of a NAT instance in your VPC. |
| `NetworkInterfaceId` | string | no |  | The ID of a network interface. |
| `VpcPeeringConnectionId` | string | no |  | The ID of a VPC peering connection. |
| `NatGatewayId` | string | no |  | [IPv4 traffic only] The ID of a NAT gateway. |

Response: none

Example from the model (`smithy.api#examples` of `ReplaceRoute`, lines 129836-129844 of the model file, verbatim): To replace a route

```json
          {
            "title": "To replace a route",
            "documentation": "This example replaces the specified route in the specified table table. The new route matches the specified CIDR and sends the traffic to the specified virtual private gateway.",
            "input": {
              "RouteTableId": "rtb-22574640",
              "DestinationCidrBlock": "10.0.0.0/16",
              "GatewayId": "vgw-9a4cacf3"
            }
          }
```

### `ReplaceRouteTableAssociation`

- Changes the route table associated with a given subnet, internet gateway, or virtual private gateway in a VPC. After the operation completes, the subnet or gateway uses the routes in the new route table. For more information about route tables, see [Route tables](https://docs.aws.amazon.com/vpc/latest/userguide/VPC_Route_Tables.html) in the Amazon VPC User Guide.<br>You can also use this operation to change which table is the main route table in the VPC. Specify the main route table's association ID and the route table ID of the new main route table.
- HTTP: `POST /` with `Action=ReplaceRouteTableAssociation`
- CLI: `aws ec2 replace-route-table-association`
- boto3: `replace_route_table_association` (client `ec2`)
- IAM actions: `ec2:ReplaceRouteTableAssociation`

Request (`ReplaceRouteTableAssociationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `AssociationId` | string | yes |  | The association ID. |
| `RouteTableId` | string | yes |  | The ID of the new route table to associate with the subnet. |

Response (`ReplaceRouteTableAssociationResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NewAssociationId` | string |  | The ID of the new association. |
| `AssociationState` | [RouteTableAssociationState](shapes-9.md#routetableassociationstate) |  | The state of the association. |

Example from the model (`smithy.api#examples` of `ReplaceRouteTableAssociation`, lines 129997-130007 of the model file, verbatim): To replace the route table associated with a subnet

```json
          {
            "title": "To replace the route table associated with a subnet",
            "documentation": "This example associates the specified route table with the subnet for the specified route table association.",
            "input": {
              "AssociationId": "rtbassoc-781d0d1a",
              "RouteTableId": "rtb-22574640"
            },
            "output": {
              "NewAssociationId": "rtbassoc-3a1f0f58"
            }
          }
```

### `ReplaceTransitGatewayRoute`

- Replaces the specified route in the specified transit gateway route table.
- HTTP: `POST /` with `Action=ReplaceTransitGatewayRoute`
- CLI: `aws ec2 replace-transit-gateway-route`
- boto3: `replace_transit_gateway_route` (client `ec2`)
- IAM actions: `ec2:ReplaceTransitGatewayRoute`

Request (`ReplaceTransitGatewayRouteRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DestinationCidrBlock` | string | yes |  | The CIDR range used for the destination match. Routing decisions are based on the most specific match. |
| `TransitGatewayRouteTableId` | string | yes |  | The ID of the route table. |
| `TransitGatewayAttachmentId` | string | no |  | The ID of the attachment. |
| `Blackhole` | boolean | no |  | Indicates whether traffic matching this route is to be dropped. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`ReplaceTransitGatewayRouteResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Route` | [TransitGatewayRoute](shapes-13.md#transitgatewayroute) |  | Information about the modified route. |

### `ReplaceVpnTunnel`

- Trigger replacement of specified VPN tunnel.
- HTTP: `POST /` with `Action=ReplaceVpnTunnel`
- CLI: `aws ec2 replace-vpn-tunnel`
- boto3: `replace_vpn_tunnel` (client `ec2`)
- IAM actions: `ec2:ReplaceVpnTunnel`

Request (`ReplaceVpnTunnelRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpnConnectionId` | string | yes |  | The ID of the Site-to-Site VPN connection. |
| `VpnTunnelOutsideIpAddress` | string | yes |  | The external IP address of the VPN tunnel. |
| `ApplyPendingMaintenance` | boolean | no |  | Trigger pending tunnel endpoint maintenance. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`ReplaceVpnTunnelResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Return` | boolean |  | Confirmation of replace tunnel operation. |

### `ReportInstanceStatus`

- Submits feedback about the status of an instance. The instance must be in the `running` state. If your experience with the instance differs from the instance status returned by DescribeInstanceStatus, use ReportInstanceStatus to report your experience with the instance. Amazon EC2 collects this information to improve the accuracy of status checks.<br>Use of this action does not change the value returned by DescribeInstanceStatus.
- HTTP: `POST /` with `Action=ReportInstanceStatus`
- CLI: `aws ec2 report-instance-status`
- boto3: `report_instance_status` (client `ec2`)
- IAM actions: `ec2:ReportInstanceStatus`

Request (`ReportInstanceStatusRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the operation, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Instances` | list<string> | yes |  | The instances. |
| `Status` | [ReportStatusType](shapes-9.md#reportstatustype) | yes |  | The status of all instances listed. |
| `StartTime` | timestamp | no |  | The time at which the reported instance health state began. |
| `EndTime` | timestamp | no |  | The time at which the reported instance health state ended. |
| `ReasonCodes` | list<[ReportInstanceReasonCodes](shapes-9.md#reportinstancereasoncodes)> | yes |  | The reason codes that describe the health state of your instance.<br>- `instance-stuck-in-state`: My instance is stuck in a state.<br>- `unresponsive`: My instance is unresponsive.<br>- `not-accepting-credentials`: My instance is not accepting my credentials.<br>- `password-not-available`: A password is not available for my instance.<br>- `performance-network`: My instance is experiencing performance problems that I believe are network related.<br>- `performance-instance-store`: My instance is experiencing performance problems that I believe are related to the instance stores.<br>- `performance-ebs-volume`: My instance is experiencing performance problems that I believe are related to an EBS volume.<br>- `performance-other`: My instance is experiencing performance problems.<br>- `other`: [explain using the description parameter] |
| `Description` | string | no | deprecated: This member has been deprecated; sensitive | Descriptive text about the health state of your instance. |

Response: none

### `RequestSpotFleet`

- Creates a Spot Fleet request.<br>The Spot Fleet request specifies the total target capacity and the On-Demand target capacity. Amazon EC2 calculates the difference between the total capacity and On-Demand capacity, and launches the difference as Spot capacity.<br>You can submit a single request that includes multiple launch specifications that vary by instance type, AMI, Availability Zone, or subnet.<br>By default, the Spot Fleet requests Spot Instances in the Spot Instance pool where the price per unit is the lowest. Each launch specification can include its own instance weighting that reflects the value of the instance type to your application workload.<br>Alternatively, you can specify that the Spot Fleet distribute the target capacity across the Spot pools included in its launch specifications. By ensuring that the Spot Instances in your Spot Fleet are in different Spot pools, you can improve the availability of your fleet.<br>You can specify tags for the Spot Fleet request and instances launched by the fleet. You cannot tag other resource types in a Spot Fleet request because only the `spot-fleet-request` and `instance` resource types are supported.<br>For more information, see [Spot Fleet requests](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/spot-fleet-requests.html) in the Amazon EC2 User Guide.<br>Important:<br>We strongly discourage using the RequestSpotFleet API because it is a legacy API with no planned investment. For options for requesting Spot Instances, see [Which is the best Spot request method to use?](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/spot-best-practices.html#which-spot-request-method-to-use) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=RequestSpotFleet`
- CLI: `aws ec2 request-spot-fleet`
- boto3: `request_spot_fleet` (client `ec2`)
- IAM actions: `ec2:CreateTags`, `ec2:RequestSpotFleet`, `iam:PassRole`

Request (`RequestSpotFleetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `SpotFleetRequestConfig` | [SpotFleetRequestConfigData](shapes-14.md#spotfleetrequestconfigdata) | yes |  | The configuration for the Spot Fleet request. |

Response (`RequestSpotFleetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SpotFleetRequestId` | string |  | The ID of the Spot Fleet request. |

Example from the model (`smithy.api#examples` of `RequestSpotFleet`, lines 130766-130795 of the model file, verbatim): To request a Spot fleet in the subnet with the lowest price

```json
          {
            "title": "To request a Spot fleet in the subnet with the lowest price",
            "documentation": "This example creates a Spot fleet request with two launch specifications that differ only by subnet. The Spot fleet launches the instances in the specified subnet with the lowest price. If the instances are launched in a default VPC, they receive a public IP address by default. If the instances are launched in a nondefault VPC, they do not receive a public IP address by default. Note that you can't specify different subnets from the same Availability Zone in a Spot fleet request.",
            "input": {
              "SpotFleetRequestConfig": {
                "SpotPrice": "0.04",
                "TargetCapacity": 2,
                "IamFleetRole": "arn:aws:iam::123456789012:role/my-spot-fleet-role",
                "LaunchSpecifications": [
                  {
                    "ImageId": "ami-1a2b3c4d",
                    "KeyName": "my-key-pair",
                    "SecurityGroups": [
                      {
                        "GroupId": "sg-1a2b3c4d"
                      }
                    ],
                    "InstanceType": "m3.medium",
                    "SubnetId": "subnet-1a2b3c4d, subnet-3c4d5e6f",
                    "IamInstanceProfile": {
                      "Arn": "arn:aws:iam::123456789012:instance-profile/my-iam-role"
                    }
                  }
                ]
              }
            },
            "output": {
              "SpotFleetRequestId": "sfr-73fbd2ce-aa30-494c-8788-1cee4EXAMPLE"
            }
          },
```

Example from the model (`smithy.api#examples` of `RequestSpotFleet`, lines 130796-130827 of the model file, verbatim): To request a Spot fleet in the Availability Zone with the lowest price

```json
          {
            "title": "To request a Spot fleet in the Availability Zone with the lowest price",
            "documentation": "This example creates a Spot fleet request with two launch specifications that differ only by Availability Zone. The Spot fleet launches the instances in the specified Availability Zone with the lowest price. If your account supports EC2-VPC only, Amazon EC2 launches the Spot instances in the default subnet of the Availability Zone.",
            "input": {
              "SpotFleetRequestConfig": {
                "SpotPrice": "0.04",
                "TargetCapacity": 2,
                "IamFleetRole": "arn:aws:iam::123456789012:role/my-spot-fleet-role",
                "LaunchSpecifications": [
                  {
                    "ImageId": "ami-1a2b3c4d",
                    "KeyName": "my-key-pair",
                    "SecurityGroups": [
                      {
                        "GroupId": "sg-1a2b3c4d"
                      }
                    ],
                    "InstanceType": "m3.medium",
                    "Placement": {
                      "AvailabilityZone": "us-west-2a, us-west-2b"
                    },
                    "IamInstanceProfile": {
                      "Arn": "arn:aws:iam::123456789012:instance-profile/my-iam-role"
                    }
                  }
                ]
              }
            },
            "output": {
              "SpotFleetRequestId": "sfr-73fbd2ce-aa30-494c-8788-1cee4EXAMPLE"
            }
          },
```

Example from the model (`smithy.api#examples` of `RequestSpotFleet`, lines 130828-130861 of the model file, verbatim): To launch Spot instances in a subnet and assign them public IP addresses

```json
          {
            "title": "To launch Spot instances in a subnet and assign them public IP addresses",
            "documentation": "This example assigns public addresses to instances launched in a nondefault VPC. Note that when you specify a network interface, you must include the subnet ID and security group ID using the network interface.",
            "input": {
              "SpotFleetRequestConfig": {
                "SpotPrice": "0.04",
                "TargetCapacity": 2,
                "IamFleetRole": "arn:aws:iam::123456789012:role/my-spot-fleet-role",
                "LaunchSpecifications": [
                  {
                    "ImageId": "ami-1a2b3c4d",
                    "KeyName": "my-key-pair",
                    "InstanceType": "m3.medium",
                    "NetworkInterfaces": [
                      {
                        "DeviceIndex": 0,
                        "SubnetId": "subnet-1a2b3c4d",
                        "Groups": [
                          "sg-1a2b3c4d"
                        ],
                        "AssociatePublicIpAddress": true
                      }
                    ],
                    "IamInstanceProfile": {
                      "Arn": "arn:aws:iam::880185128111:instance-profile/my-iam-role"
                    }
                  }
                ]
              }
            },
            "output": {
              "SpotFleetRequestId": "sfr-73fbd2ce-aa30-494c-8788-1cee4EXAMPLE"
            }
          },
```

Example from the model (`smithy.api#examples` of `RequestSpotFleet`, lines 130862-130893 of the model file, verbatim): To request a Spot fleet using the diversified allocation strategy

```json
          {
            "title": "To request a Spot fleet using the diversified allocation strategy",
            "documentation": "This example creates a Spot fleet request that launches 30 instances using the diversified allocation strategy. The launch specifications differ by instance type. The Spot fleet distributes the instances across the launch specifications such that there are 10 instances of each type.",
            "input": {
              "SpotFleetRequestConfig": {
                "SpotPrice": "0.70",
                "TargetCapacity": 30,
                "AllocationStrategy": "diversified",
                "IamFleetRole": "arn:aws:iam::123456789012:role/my-spot-fleet-role",
                "LaunchSpecifications": [
                  {
                    "ImageId": "ami-1a2b3c4d",
                    "InstanceType": "c4.2xlarge",
                    "SubnetId": "subnet-1a2b3c4d"
                  },
                  {
                    "ImageId": "ami-1a2b3c4d",
                    "InstanceType": "m3.2xlarge",
                    "SubnetId": "subnet-1a2b3c4d"
                  },
                  {
                    "ImageId": "ami-1a2b3c4d",
                    "InstanceType": "r3.2xlarge",
                    "SubnetId": "subnet-1a2b3c4d"
                  }
                ]
              }
            },
            "output": {
              "SpotFleetRequestId": "sfr-73fbd2ce-aa30-494c-8788-1cee4EXAMPLE"
            }
          }
```

### `RequestSpotInstances`

- Creates a Spot Instance request.<br>For more information, see [Work with Spot Instance](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/spot-requests.html) in the Amazon EC2 User Guide.<br>Important:<br>We strongly discourage using the RequestSpotInstances API because it is a legacy API with no planned investment. For options for requesting Spot Instances, see [Which is the best Spot request method to use?](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/spot-best-practices.html#which-spot-request-method-to-use) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=RequestSpotInstances`
- CLI: `aws ec2 request-spot-instances`
- boto3: `request_spot_instances` (client `ec2`)
- IAM actions: `ec2:CreateTags`, `ec2:RequestSpotInstances`, `iam:PassRole`

Request (`RequestSpotInstancesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LaunchSpecification` | [RequestSpotLaunchSpecification](shapes-14.md#requestspotlaunchspecification) | no |  | The launch specification. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The key-value pair for tagging the Spot Instance request on creation. The value for `ResourceType` must be `spot-instances-request`, otherwise the Spot Instance request fails. To tag the Spot Instance request after it has been created, see [CreateTags](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_CreateTags.html). |
| `InstanceInterruptionBehavior` | [InstanceInterruptionBehavior](shapes-4.md#instanceinterruptionbehavior) | no |  | The behavior when a Spot Instance is interrupted. The default is `terminate`. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `SpotPrice` | string | no |  | The maximum price per unit hour that you are willing to pay for a Spot Instance. We do not recommend using this parameter because it can lead to increased interruptions. If you do not specify this parameter, you will pay the current Spot price.<br>Important:<br>If you specify a maximum price, your instances will be interrupted more frequently than if you do not specify this parameter. |
| `ClientToken` | string | no |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [Ensuring idempotency in Amazon EC2 API requests](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/Run_Instance_Idempotency.html) in the Amazon EC2 User Guide. |
| `InstanceCount` | integer | no |  | The maximum number of Spot Instances to launch.<br>Default: 1 |
| `Type` | [SpotInstanceType](shapes-10.md#spotinstancetype) | no |  | The Spot Instance request type.<br>Default: `one-time` |
| `ValidFrom` | timestamp | no |  | The start date of the request. If this is a one-time request, the request becomes active at this date and time and remains active until all instances launch, the request expires, or the request is canceled. If the request is persistent, the request becomes active at this date and time and remains active until it expires or is canceled.<br>The specified start date and time cannot be equal to the current date and time. You must specify a start date and time that occurs after the current date and time. |
| `ValidUntil` | timestamp | no |  | The end date of the request, in UTC format (YYYY-MM-DDTHH:MM:SSZ).<br>- For a persistent request, the request remains active until the `ValidUntil` date and time is reached. Otherwise, the request remains active until you cancel it.<br>- For a one-time request, the request remains active until all instances launch, the request is canceled, or the `ValidUntil` date and time is reached. By default, the request is valid for 7 days from the date the request was created. |
| `LaunchGroup` | string | no |  | The instance launch group. Launch groups are Spot Instances that launch together and terminate together.<br>Default: Instances are launched and terminated individually |
| `AvailabilityZoneGroup` | string | no |  | The user-specified name for a logical grouping of requests.<br>When you specify an Availability Zone group in a Spot Instance request, all Spot Instances in the request are launched in the same Availability Zone. Instance proximity is maintained with this parameter, but the choice of Availability Zone is not. The group applies only to requests for Spot Instances of the same instance type. Any additional Spot Instance requests that are specified with the same Availability Zone group name are launched in that same Availability Zone, as long as at least one instance from the group is still active.<br>If there is no active instance running in the Availability Zone group that you specify for a new Spot Instance request (all instances are terminated, the request is expired, or the maximum price you specified falls below current Spot price), then Amazon EC2 launches the instance in any Availability Zone where the constraint can be met. Consequently, the subsequent set of Spot Instances could be placed in a different zone from the original request, even if you specified the same Availability Zone group.<br>Default: Instances are launched in any available Availability Zone. |
| `BlockDurationMinutes` | integer | no |  | Deprecated. |

Response (`RequestSpotInstancesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SpotInstanceRequests` | list<[SpotInstanceRequest](shapes-14.md#spotinstancerequest)> |  | The Spot Instance requests. |

Example from the model (`smithy.api#examples` of `RequestSpotInstances`, lines 130952-130974 of the model file, verbatim): To create a one-time Spot Instance request

```json
          {
            "title": "To create a one-time Spot Instance request",
            "documentation": "This example creates a one-time Spot Instance request for five instances in the specified Availability Zone. If your account supports EC2-VPC only, Amazon EC2 launches the instances in the default subnet of the specified Availability Zone.",
            "input": {
              "SpotPrice": "0.03",
              "InstanceCount": 5,
              "Type": "one-time",
              "LaunchSpecification": {
                "ImageId": "ami-1a2b3c4d",
                "KeyName": "my-key-pair",
                "SecurityGroupIds": [
                  "sg-1a2b3c4d"
                ],
                "InstanceType": "m3.medium",
                "Placement": {
                  "AvailabilityZone": "us-west-2a"
                },
                "IamInstanceProfile": {
                  "Arn": "arn:aws:iam::123456789012:instance-profile/my-iam-role"
                }
              }
            }
          },
```

Example from the model (`smithy.api#examples` of `RequestSpotInstances`, lines 130975-130994 of the model file, verbatim): To create a one-time Spot Instance request

```json
          {
            "title": "To create a one-time Spot Instance request",
            "documentation": "This example command creates a one-time Spot Instance request for five instances in the specified subnet. Amazon EC2 launches the instances in the specified subnet. If the VPC is a nondefault VPC, the instances do not receive a public IP address by default.",
            "input": {
              "SpotPrice": "0.050",
              "InstanceCount": 5,
              "Type": "one-time",
              "LaunchSpecification": {
                "ImageId": "ami-1a2b3c4d",
                "SecurityGroupIds": [
                  "sg-1a2b3c4d"
                ],
                "InstanceType": "m3.medium",
                "SubnetId": "subnet-1a2b3c4d",
                "IamInstanceProfile": {
                  "Arn": "arn:aws:iam::123456789012:instance-profile/my-iam-role"
                }
              }
            }
          }
```

### `ResetAddressAttribute`

- Resets the attribute of the specified IP address. For requirements, see [Using reverse DNS for email applications](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/elastic-ip-addresses-eip.html#Using_Elastic_Addressing_Reverse_DNS).
- HTTP: `POST /` with `Action=ResetAddressAttribute`
- CLI: `aws ec2 reset-address-attribute`
- boto3: `reset_address_attribute` (client `ec2`)
- IAM actions: `ec2:ResetAddressAttribute`

Request (`ResetAddressAttributeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AllocationId` | string | yes |  | [EC2-VPC] The allocation ID. |
| `Attribute` | [AddressAttributeName](shapes-1.md#addressattributename) | yes |  | The attribute of the IP address. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`ResetAddressAttributeResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Address` | [AddressAttribute](shapes-8.md#addressattribute) |  | Information about the IP address. |

### `ResetEbsDefaultKmsKeyId`

- Resets the default KMS key for EBS encryption for your account in this Region to the Amazon Web Services managed KMS key for EBS.<br>After resetting the default KMS key to the Amazon Web Services managed KMS key, you can continue to encrypt by a customer managed KMS key by specifying it when you create the volume. For more information, see [Amazon EBS encryption](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-encryption.html) in the Amazon EBS User Guide.
- HTTP: `POST /` with `Action=ResetEbsDefaultKmsKeyId`
- CLI: `aws ec2 reset-ebs-default-kms-key-id`
- boto3: `reset_ebs_default_kms_key_id` (client `ec2`)
- IAM actions: `ec2:ResetEbsDefaultKmsKeyId`

Request (`ResetEbsDefaultKmsKeyIdRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`ResetEbsDefaultKmsKeyIdResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `KmsKeyId` | string |  | The Amazon Resource Name (ARN) of the default KMS key for EBS encryption by default. |

### `ResetFpgaImageAttribute`

- Resets the specified attribute of the specified Amazon FPGA Image (AFI) to its default value. You can only reset the load permission attribute.
- HTTP: `POST /` with `Action=ResetFpgaImageAttribute`
- CLI: `aws ec2 reset-fpga-image-attribute`
- boto3: `reset_fpga_image_attribute` (client `ec2`)
- IAM actions: `ec2:ResetFpgaImageAttribute`

Request (`ResetFpgaImageAttributeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `FpgaImageId` | string | yes |  | The ID of the AFI. |
| `Attribute` | [ResetFpgaImageAttributeName](shapes-9.md#resetfpgaimageattributename) | no |  | The attribute. |

Response (`ResetFpgaImageAttributeResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Return` | boolean |  | Is `true` if the request succeeds, and an error otherwise. |

### `ResetImageAttribute`

- Resets an attribute of an AMI to its default value.
- HTTP: `POST /` with `Action=ResetImageAttribute`
- CLI: `aws ec2 reset-image-attribute`
- boto3: `reset_image_attribute` (client `ec2`)
- IAM actions: `ec2:ResetImageAttribute`

Request (`ResetImageAttributeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Attribute` | [ResetImageAttributeName](shapes-9.md#resetimageattributename) | yes |  | The attribute to reset (currently you can only reset the launch permission attribute). |
| `ImageId` | string | yes |  | The ID of the AMI. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response: none

Example from the model (`smithy.api#examples` of `ResetImageAttribute`, lines 132613-132621 of the model file, verbatim): To reset the launchPermission attribute

```json
          {
            "title": "To reset the launchPermission attribute",
            "documentation": "This example resets the launchPermission attribute for the specified AMI. By default, AMIs are private.",
            "input": {
              "Attribute": "launchPermission",
              "ImageId": "ami-5731123e"
            },
            "output": {}
          }
```

### `ResetInstanceAttribute`

- Resets an attribute of an instance to its default value. To reset the `kernel` or `ramdisk`, the instance must be in a stopped state. To reset the `sourceDestCheck`, the instance can be either running or stopped.<br>The `sourceDestCheck` attribute controls whether source/destination checking is enabled. The default value is `true`, which means checking is enabled. This value must be `false` for a NAT instance to perform NAT. For more information, see [NAT instances](https://docs.aws.amazon.com/AmazonVPC/latest/UserGuide/VPC_NAT_Instance.html) in the Amazon VPC User Guide.
- HTTP: `POST /` with `Action=ResetInstanceAttribute`
- CLI: `aws ec2 reset-instance-attribute`
- boto3: `reset_instance_attribute` (client `ec2`)
- IAM actions: `ec2:ResetInstanceAttribute`

Request (`ResetInstanceAttributeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the operation, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `InstanceId` | string | yes |  | The ID of the instance. |
| `Attribute` | [InstanceAttributeName](shapes-4.md#instanceattributename) | yes |  | The attribute to reset.<br>Important:<br>You can only reset the following attributes: `kernel` \| `ramdisk` \| `sourceDestCheck`. |

Response: none

Example from the model (`smithy.api#examples` of `ResetInstanceAttribute`, lines 132680-132688 of the model file, verbatim): To reset the sourceDestCheck attribute

```json
          {
            "title": "To reset the sourceDestCheck attribute",
            "documentation": "This example resets the sourceDestCheck attribute for the specified instance.",
            "input": {
              "Attribute": "sourceDestCheck",
              "InstanceId": "i-1234567890abcdef0"
            },
            "output": {}
          }
```

### `ResetNetworkInterfaceAttribute`

- Resets a network interface attribute. You can specify only one attribute at a time.
- HTTP: `POST /` with `Action=ResetNetworkInterfaceAttribute`
- CLI: `aws ec2 reset-network-interface-attribute`
- boto3: `reset_network_interface_attribute` (client `ec2`)
- IAM actions: `ec2:ResetNetworkInterfaceAttribute`

Request (`ResetNetworkInterfaceAttributeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `NetworkInterfaceId` | string | yes |  | The ID of the network interface. |
| `SourceDestCheck` | string | no |  | The source/destination checking attribute. Resets the value to `true`. |

Response: none

### `ResetSnapshotAttribute`

- Resets permission settings for the specified snapshot.<br>For more information about modifying snapshot permissions, see [Share a snapshot](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-modifying-snapshot-permissions.html) in the Amazon EBS User Guide.
- HTTP: `POST /` with `Action=ResetSnapshotAttribute`
- CLI: `aws ec2 reset-snapshot-attribute`
- boto3: `reset_snapshot_attribute` (client `ec2`)
- IAM actions: `ec2:ResetSnapshotAttribute`

Request (`ResetSnapshotAttributeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Attribute` | [SnapshotAttributeName](shapes-10.md#snapshotattributename) | yes |  | The attribute to reset. Currently, only the attribute for permission to create volumes can be reset. |
| `SnapshotId` | string | yes |  | The ID of the snapshot. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response: none

Example from the model (`smithy.api#examples` of `ResetSnapshotAttribute`, lines 132852-132860 of the model file, verbatim): To reset a snapshot attribute

```json
          {
            "title": "To reset a snapshot attribute",
            "documentation": "This example resets the create volume permissions for snapshot ``snap-1234567890abcdef0``. If the command succeeds, no output is returned.",
            "input": {
              "SnapshotId": "snap-1234567890abcdef0",
              "Attribute": "createVolumePermission"
            },
            "output": {}
          }
```

### `RestoreAddressToClassic`

- Note:<br>This action is deprecated.<br>Restores an Elastic IP address that was previously moved to the EC2-VPC platform back to the EC2-Classic platform. You cannot move an Elastic IP address that was originally allocated for use in EC2-VPC. The Elastic IP address must not be associated with an instance or network interface.
- HTTP: `POST /` with `Action=RestoreAddressToClassic`
- CLI: `aws ec2 restore-address-to-classic`
- boto3: `restore_address_to_classic` (client `ec2`)
- IAM actions: `ec2:RestoreAddressToClassic`

Request (`RestoreAddressToClassicRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `PublicIp` | string | yes |  | The Elastic IP address. |

Response (`RestoreAddressToClassicResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PublicIp` | string |  | The Elastic IP address. |
| `Status` | [Status](shapes-10.md#status) |  | The move status for the IP address. |

### `RestoreImageFromRecycleBin`

- Restores an AMI from the Recycle Bin. For more information, see [Recover deleted Amazon EBS snapshots and EBS-back AMIs with Recycle Bin](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/recycle-bin.html) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=RestoreImageFromRecycleBin`
- CLI: `aws ec2 restore-image-from-recycle-bin`
- boto3: `restore_image_from_recycle_bin` (client `ec2`)
- IAM actions: `ec2:RestoreImageFromRecycleBin`

Request (`RestoreImageFromRecycleBinRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ImageId` | string | yes |  | The ID of the AMI to restore. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`RestoreImageFromRecycleBinResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Return` | boolean |  | Returns `true` if the request succeeds; otherwise, it returns an error. |

### `RestoreManagedPrefixListVersion`

- Restores the entries from a previous version of a managed prefix list to a new version of the prefix list.
- HTTP: `POST /` with `Action=RestoreManagedPrefixListVersion`
- CLI: `aws ec2 restore-managed-prefix-list-version`
- boto3: `restore_managed_prefix_list_version` (client `ec2`)
- IAM actions: `ec2:RestoreManagedPrefixListVersion`

Request (`RestoreManagedPrefixListVersionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `PrefixListId` | string | yes |  | The ID of the prefix list. |
| `PreviousVersion` | long | yes |  | The version to restore. |
| `CurrentVersion` | long | yes |  | The current version number for the prefix list. |

Response (`RestoreManagedPrefixListVersionResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PrefixList` | [ManagedPrefixList](shapes-11.md#managedprefixlist) |  | Information about the prefix list. |

### `RestoreSnapshotFromRecycleBin`

- Restores a snapshot from the Recycle Bin. For more information, see [Restore snapshots from the Recycle Bin](https://docs.aws.amazon.com/ebs/latest/userguide/recycle-bin-working-with-snaps.html#recycle-bin-restore-snaps) in the Amazon EBS User Guide.
- HTTP: `POST /` with `Action=RestoreSnapshotFromRecycleBin`
- CLI: `aws ec2 restore-snapshot-from-recycle-bin`
- boto3: `restore_snapshot_from_recycle_bin` (client `ec2`)
- IAM actions: `ec2:RestoreSnapshotFromRecycleBin`

Request (`RestoreSnapshotFromRecycleBinRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SnapshotId` | string | yes |  | The ID of the snapshot to restore. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`RestoreSnapshotFromRecycleBinResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SnapshotId` | string |  | The ID of the snapshot. |
| `OutpostArn` | string |  | The ARN of the Outpost on which the snapshot is stored. For more information, see [Amazon EBS local snapshots on Outposts](https://docs.aws.amazon.com/ebs/latest/userguide/snapshots-outposts.html) in the Amazon EBS User Guide. |
| `Description` | string |  | The description for the snapshot. |
| `Encrypted` | boolean |  | Indicates whether the snapshot is encrypted. |
| `OwnerId` | string |  | The ID of the Amazon Web Services account that owns the EBS snapshot. |
| `Progress` | string |  | The progress of the snapshot, as a percentage. |
| `StartTime` | timestamp |  | The time stamp when the snapshot was initiated. |
| `State` | [SnapshotState](shapes-10.md#snapshotstate) |  | The state of the snapshot. |
| `VolumeId` | string |  | The ID of the volume that was used to create the snapshot. |
| `VolumeSize` | integer |  | The size of the volume, in GiB. |
| `SseType` | [SSEType](shapes-9.md#ssetype) |  | Reserved for future use. |

### `RestoreSnapshotTier`

- Restores an archived Amazon EBS snapshot for use temporarily or permanently, or modifies the restore period or restore type for a snapshot that was previously temporarily restored.<br>For more information see [Restore an archived snapshot](https://docs.aws.amazon.com/ebs/latest/userguide/working-with-snapshot-archiving.html#restore-archived-snapshot) and [modify the restore period or restore type for a temporarily restored snapshot](https://docs.aws.amazon.com/ebs/latest/userguide/working-with-snapshot-archiving.html#modify-temp-restore-period) in the Amazon EBS User Guide.
- HTTP: `POST /` with `Action=RestoreSnapshotTier`
- CLI: `aws ec2 restore-snapshot-tier`
- boto3: `restore_snapshot_tier` (client `ec2`)
- IAM actions: `ec2:RestoreSnapshotTier`

Request (`RestoreSnapshotTierRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SnapshotId` | string | yes |  | The ID of the snapshot to restore. |
| `TemporaryRestoreDays` | integer | no |  | Specifies the number of days for which to temporarily restore an archived snapshot. Required for temporary restores only. The snapshot will be automatically re-archived after this period.<br>To temporarily restore an archived snapshot, specify the number of days and omit the PermanentRestore parameter or set it to `false`. |
| `PermanentRestore` | boolean | no |  | Indicates whether to permanently restore an archived snapshot. To permanently restore an archived snapshot, specify `true` and omit the RestoreSnapshotTierRequest$TemporaryRestoreDays parameter. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`RestoreSnapshotTierResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SnapshotId` | string |  | The ID of the snapshot. |
| `RestoreStartTime` | timestamp |  | The date and time when the snapshot restore process started. |
| `RestoreDuration` | integer |  | For temporary restores only. The number of days for which the archived snapshot is temporarily restored. |
| `IsPermanentRestore` | boolean |  | Indicates whether the snapshot is permanently restored. `true` indicates a permanent restore. `false` indicates a temporary restore. |

### `RestoreVolumeFromRecycleBin`

- Restores a volume from the Recycle Bin. For more information, see [Restore volumes from the Recycle Bin](https://docs.aws.amazon.com/ebs/latest/userguide/recycle-bin-working-with-volumes.html#recycle-bin-restore-volumes) in the Amazon EBS User Guide.
- HTTP: `POST /` with `Action=RestoreVolumeFromRecycleBin`
- CLI: `aws ec2 restore-volume-from-recycle-bin`
- boto3: `restore_volume_from_recycle_bin` (client `ec2`)
- IAM actions: `ec2:RestoreVolumeFromRecycleBin`

Request (`RestoreVolumeFromRecycleBinRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VolumeId` | string | yes |  | The ID of the volume to restore. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`RestoreVolumeFromRecycleBinResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Return` | boolean |  | Returns `true` if the request succeeds; otherwise, it returns an error. |

### `RevokeClientVpnIngress`

- Removes an ingress authorization rule from a Client VPN endpoint.
- HTTP: `POST /` with `Action=RevokeClientVpnIngress`
- CLI: `aws ec2 revoke-client-vpn-ingress`
- boto3: `revoke_client_vpn_ingress` (client `ec2`)
- IAM actions: `ec2:RevokeClientVpnIngress`

Request (`RevokeClientVpnIngressRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientVpnEndpointId` | string | yes |  | The ID of the Client VPN endpoint with which the authorization rule is associated. |
| `TargetNetworkCidr` | string | yes |  | The IPv4 address range, in CIDR notation, of the network for which access is being removed. |
| `AccessGroupId` | string | no |  | The ID of the Active Directory group for which to revoke access. |
| `RevokeAllGroups` | boolean | no |  | Indicates whether access should be revoked for all groups for a single `TargetNetworkCidr` that earlier authorized ingress for all groups using `AuthorizeAllGroups`. This does not impact other authorization rules that allowed ingress to the same `TargetNetworkCidr` with a specific `AccessGroupId`. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`RevokeClientVpnIngressResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Status` | [ClientVpnAuthorizationRuleStatus](shapes-2.md#clientvpnauthorizationrulestatus) |  | The current state of the authorization rule. |

### `RevokeSecurityGroupEgress`

- Removes the specified outbound (egress) rules from the specified security group.<br>You can specify rules using either rule IDs or security group rule properties. If you use rule properties, the values that you specify (for example, ports) must match the existing rule's values exactly. Each rule has a protocol, from and to ports, and destination (CIDR range, security group, or prefix list). For the TCP and UDP protocols, you must also specify the destination port or range of ports. For the ICMP protocol, you must also specify the ICMP type and code. If the security group rule has a description, you do not need to specify the description to revoke the rule.<br>For a default VPC, if the values you specify do not match the existing rule's values, no error is returned, and the output describes the security group rules that were not revoked.<br>Amazon Web Services recommends that you describe the security group to verify that the rules were removed.<br>Rule changes are propagated to instances within the security group as quickly as possible. However, a small delay might occur.
- HTTP: `POST /` with `Action=RevokeSecurityGroupEgress`
- CLI: `aws ec2 revoke-security-group-egress`
- boto3: `revoke_security_group_egress` (client `ec2`)
- IAM actions: `ec2:RevokeSecurityGroupEgress`

Request (`RevokeSecurityGroupEgressRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SecurityGroupRuleIds` | list<string> | no |  | The IDs of the security group rules. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `GroupId` | string | yes |  | The ID of the security group. |
| `SourceSecurityGroupName` | string | no |  | Not supported. Use a set of IP permissions to specify a destination security group. |
| `SourceSecurityGroupOwnerId` | string | no |  | Not supported. Use a set of IP permissions to specify a destination security group. |
| `IpProtocol` | string | no |  | Not supported. Use a set of IP permissions to specify the protocol name or number. |
| `FromPort` | integer | no |  | Not supported. Use a set of IP permissions to specify the port. |
| `ToPort` | integer | no |  | Not supported. Use a set of IP permissions to specify the port. |
| `CidrIp` | string | no |  | Not supported. Use a set of IP permissions to specify the CIDR. |
| `IpPermissions` | list<[IpPermission](shapes-13.md#ippermission)> | no |  | The sets of IP permissions. You can't specify a destination security group and a CIDR IP address range in the same set of permissions. |

Response (`RevokeSecurityGroupEgressResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Return` | boolean |  | Returns `true` if the request succeeds; otherwise, returns an error. |
| `UnknownIpPermissions` | list<[IpPermission](shapes-13.md#ippermission)> |  | The outbound rules that were unknown to the service. In some cases, `unknownIpPermissionSet` might be in a different format from the request parameter. |
| `RevokedSecurityGroupRules` | list<[RevokedSecurityGroupRule](shapes-9.md#revokedsecuritygrouprule)> |  | Details about the revoked security group rules. |

### `RevokeSecurityGroupIngress`

- Removes the specified inbound (ingress) rules from a security group.<br>You can specify rules using either rule IDs or security group rule properties. If you use rule properties, the values that you specify (for example, ports) must match the existing rule's values exactly. Each rule has a protocol, from and to ports, and source (CIDR range, security group, or prefix list). For the TCP and UDP protocols, you must also specify the destination port or range of ports. For the ICMP protocol, you must also specify the ICMP type and code. If the security group rule has a description, you do not need to specify the description to revoke the rule.<br>For a default VPC, if the values you specify do not match the existing rule's values, no error is returned, and the output describes the security group rules that were not revoked.<br>For a non-default VPC, if the values you specify do not match the existing rule's values, an `InvalidPermission.NotFound` client error is returned, and no rules are revoked.<br>Amazon Web Services recommends that you describe the security group to verify that the rules were removed.<br>Rule changes are propagated to instances within the security group as quickly as possible. However, a small delay might occur.
- HTTP: `POST /` with `Action=RevokeSecurityGroupIngress`
- CLI: `aws ec2 revoke-security-group-ingress`
- boto3: `revoke_security_group_ingress` (client `ec2`)
- IAM actions: `ec2:RevokeSecurityGroupIngress`

Request (`RevokeSecurityGroupIngressRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CidrIp` | string | no |  | The CIDR IP address range. You can't specify this parameter when specifying a source security group. |
| `FromPort` | integer | no |  | If the protocol is TCP or UDP, this is the start of the port range. If the protocol is ICMP, this is the ICMP type or -1 (all ICMP types). |
| `GroupId` | string | no |  | The ID of the security group. |
| `GroupName` | string | no |  | [Default VPC] The name of the security group. You must specify either the security group ID or the security group name in the request. For security groups in a nondefault VPC, you must specify the security group ID. |
| `IpPermissions` | list<[IpPermission](shapes-13.md#ippermission)> | no |  | The sets of IP permissions. You can't specify a source security group and a CIDR IP address range in the same set of permissions. |
| `IpProtocol` | string | no |  | The IP protocol name (`tcp`, `udp`, `icmp`) or number (see [Protocol Numbers](http://www.iana.org/assignments/protocol-numbers/protocol-numbers.xhtml)). Use `-1` to specify all. |
| `SourceSecurityGroupName` | string | no |  | [Default VPC] The name of the source security group. You can't specify this parameter in combination with the following parameters: the CIDR IP address range, the start of the port range, the IP protocol, and the end of the port range. The source security group must be in the same VPC. To revoke a specific rule for an IP protocol and port range, use a set of IP permissions instead. |
| `SourceSecurityGroupOwnerId` | string | no |  | Not supported. |
| `ToPort` | integer | no |  | If the protocol is TCP or UDP, this is the end of the port range. If the protocol is ICMP, this is the ICMP code or -1 (all ICMP codes). |
| `SecurityGroupRuleIds` | list<string> | no |  | The IDs of the security group rules. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`RevokeSecurityGroupIngressResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Return` | boolean |  | Returns `true` if the request succeeds; otherwise, returns an error. |
| `UnknownIpPermissions` | list<[IpPermission](shapes-13.md#ippermission)> |  | The inbound rules that were unknown to the service. In some cases, `unknownIpPermissionSet` might be in a different format from the request parameter. |
| `RevokedSecurityGroupRules` | list<[RevokedSecurityGroupRule](shapes-9.md#revokedsecuritygrouprule)> |  | Details about the revoked security group rules. |

### `RunInstances`

- Launches the specified number of instances using an AMI for which you have permissions.<br>You can specify a number of options, or leave the default options. The following rules apply:<br>- If you don't specify a subnet ID, we choose a default subnet from your default VPC for you. If you don't have a default VPC, you must specify a subnet ID in the request.<br>- All instances have a network interface with a primary private IPv4 address. If you don't specify this address, we choose one from the IPv4 range of your subnet.<br>- Not all instance types support IPv6 addresses. For more information, see [Instance types](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/instance-types.html).<br>- If you don't specify a security group ID, we use the default security group for the VPC. For more information, see [Security groups](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/using-network-security.html).<br>- If any of the AMIs have a product code attached for which the user has not subscribed, the request fails.<br>- You can no longer launch an instance from an Amazon S3-backed AMI. The request fails with the `UnsupportedOperation` error and the following message: `Amazon S3-backed AMI ami-id can no longer be used to launch instances. Use an Amazon EBS-backed AMI instead.` Amazon EC2 returns the same error when you specify `DryRun`. This restriction applies whether you specify the AMI directly on the request or through a launch template.<br>You can create a [launch template](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-launch-templates.html), which is a resource that contains the parameters to launch an instance. When you launch an instance using RunInstances, you can specify the launch template instead of specifying the launch parameters.<br>To ensure faster instance launches, break up large requests into smaller batches. For example, create five separate launch requests for 100 instances each instead of one launch request for 500 instances.<br>`RunInstances` is subject to both request rate limiting and resource rate limiting. For more information, see [Request throttling](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-throttling.html).<br>An instance is ready for you to use when it's in the `running` state. You can check the state of your instance using DescribeInstances. You can tag instances and EBS volumes during launch, after launch, or both. For more information, see CreateTags and [Tagging your Amazon EC2 resources](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/Using_Tags.html).<br>Linux instances have access to the public key of the key pair at boot. You can use this key to provide secure access to the instance. Amazon EC2 public images use this feature to provide secure access without passwords. For more information, see [Key pairs](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-key-pairs.html).<br>For troubleshooting, see [What to do if an instance immediately terminates](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/Using_InstanceStraightToTerminated.html), and [Troubleshooting connecting to your instance](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/TroubleshootingInstancesConnecting.html).
- HTTP: `POST /` with `Action=RunInstances`
- CLI: `aws ec2 run-instances`
- boto3: `run_instances` (client `ec2`)
- IAM actions: `ec2:CreateTags`, `ec2:RunInstances`, `iam:PassRole`

Request (`RunInstancesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BlockDeviceMappings` | list<[BlockDeviceMapping](shapes-14.md#blockdevicemapping)> | no |  | The block device mapping, which defines the EBS volumes and instance store volumes to attach to the instance at launch. For more information, see [Block device mappings](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/block-device-mapping-concepts.html) in the Amazon EC2 User Guide. |
| `ImageId` | string | no |  | The ID of the AMI. An AMI ID is required to launch an instance and must be specified here or in a launch template.<br>You can no longer use an Amazon S3-backed AMI to launch an instance, whether specified directly here or through a launch template. Use an Amazon EBS-backed AMI instead. |
| `InstanceType` | [InstanceType](shapes-5.md#instancetype) | no |  | The instance type. For more information, see [Amazon EC2 Instance Types Guide](https://docs.aws.amazon.com/ec2/latest/instancetypes/instance-types.html). |
| `Ipv6AddressCount` | integer | no |  | The number of IPv6 addresses to associate with the primary network interface. Amazon EC2 chooses the IPv6 addresses from the range of your subnet. You cannot specify this option and the option to assign specific IPv6 addresses in the same request. You can specify this option if you've specified a minimum number of instances to launch.<br>You cannot specify this option and the network interfaces option in the same request. |
| `Ipv6Addresses` | list<[InstanceIpv6Address](shapes-4.md#instanceipv6address)> | no |  | The IPv6 addresses from the range of the subnet to associate with the primary network interface. You cannot specify this option and the option to assign a number of IPv6 addresses in the same request. You cannot specify this option if you've specified a minimum number of instances to launch.<br>You cannot specify this option and the network interfaces option in the same request. |
| `KernelId` | string | no |  | The ID of the kernel.<br>Important:<br>We recommend that you use PV-GRUB instead of kernels and RAM disks. For more information, see [PV-GRUB](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/UserProvidedkernels.html) in the Amazon EC2 User Guide. |
| `KeyName` | string | no |  | The name of the key pair. For more information, see [Create a key pair for your EC2 instance](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/create-key-pairs.html).<br>Important:<br>If you do not specify a key pair, you can't connect to the instance unless you choose an AMI that is configured to allow users another way to log in. |
| `MaxCount` | integer | yes |  | The maximum number of instances to launch. If you specify a value that is more capacity than Amazon EC2 can launch in the target Availability Zone, Amazon EC2 launches the largest possible number of instances above the specified minimum count.<br>Constraints: Between 1 and the quota for the specified instance type for your account for this Region. For more information, see [Amazon EC2 instance type quotas](https://docs.aws.amazon.com/ec2/latest/instancetypes/ec2-instance-quotas.html). |
| `MinCount` | integer | yes |  | The minimum number of instances to launch. If you specify a value that is more capacity than Amazon EC2 can provide in the target Availability Zone, Amazon EC2 does not launch any instances.<br>Constraints: Between 1 and the quota for the specified instance type for your account for this Region. For more information, see [Amazon EC2 instance type quotas](https://docs.aws.amazon.com/ec2/latest/instancetypes/ec2-instance-quotas.html). |
| `Monitoring` | [RunInstancesMonitoringEnabled](shapes-9.md#runinstancesmonitoringenabled) | no |  | Specifies whether detailed monitoring is enabled for the instance. |
| `Placement` | [Placement](shapes-12.md#placement) | no |  | The placement for the instance. |
| `RamdiskId` | string | no |  | The ID of the RAM disk to select. Some kernels require additional drivers at launch. Check the kernel requirements for information about whether you need to specify a RAM disk. To find kernel requirements, go to the Amazon Web Services Resource Center and search for the kernel ID.<br>Important:<br>We recommend that you use PV-GRUB instead of kernels and RAM disks. For more information, see [PV-GRUB](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/UserProvidedkernels.html) in the Amazon EC2 User Guide. |
| `SecurityGroupIds` | list<string> | no |  | The IDs of the security groups.<br>If you specify a network interface, you must specify any security groups as part of the network interface instead of using this parameter. |
| `SecurityGroups` | list<string> | no |  | [Default VPC] The names of the security groups.<br>If you specify a network interface, you must specify any security groups as part of the network interface instead of using this parameter.<br>Default: Amazon EC2 uses the default security group. |
| `SubnetId` | string | no |  | The ID of the subnet to launch the instance into.<br>If you specify a network interface, you must specify any subnets as part of the network interface instead of using this parameter. |
| `UserData` | string | no | sensitive | The user data to make available to the instance. User data must be base64-encoded. Depending on the tool or SDK that you're using, the base64-encoding might be performed for you. For more information, see [Run commands at launch using instance user data](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/user-data.html). |
| `ElasticGpuSpecification` | list<[ElasticGpuSpecification](shapes-3.md#elasticgpuspecification)> | no | deprecated: Specifying Elastic Graphics accelerators is no longer supported on the RunInstances API. | An elastic GPU to associate with the instance.<br>Note:<br>Amazon Elastic Graphics reached end of life on January 8, 2024. |
| `ElasticInferenceAccelerators` | list<[ElasticInferenceAccelerator](shapes-3.md#elasticinferenceaccelerator)> | no | deprecated: Specifying Elastic Inference accelerators is no longer supported on the RunInstances API. | An elastic inference accelerator to associate with the instance.<br>Note:<br>Amazon Elastic Inference is no longer available. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to apply to the resources that are created during instance launch.<br>You can specify tags for the following resources only:<br>- Instances<br>- Volumes<br>- Spot Instance requests<br>- Network interfaces<br>- Secondary interfaces<br>To tag a resource after it has been created, see [CreateTags](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_CreateTags.html). |
| `LaunchTemplate` | [LaunchTemplateSpecification](shapes-7.md#launchtemplatespecification) | no |  | The launch template. Any additional parameters that you specify for the new instance overwrite the corresponding parameters included in the launch template. |
| `InstanceMarketOptions` | [InstanceMarketOptionsRequest](shapes-10.md#instancemarketoptionsrequest) | no |  | The market (purchasing) option for the instances.<br>For RunInstances, persistent Spot Instance requests are only supported when InstanceInterruptionBehavior is set to either `hibernate` or `stop`. |
| `CreditSpecification` | [CreditSpecificationRequest](shapes-2.md#creditspecificationrequest) | no |  | The credit option for CPU usage of the burstable performance instance. Valid values are `standard` and `unlimited`. To change this attribute after launch, use [ModifyInstanceCreditSpecification](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_ModifyInstanceCreditSpecification.html). For more information, see [Burstable performance instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/burstable-performance-instances.html) in the Amazon EC2 User Guide.<br>Default: `standard` (T2 instances) or `unlimited` (T3/T3a/T4g instances)<br>For T3 instances with `host` tenancy, only `standard` is supported. |
| `CpuOptions` | [CpuOptionsRequest](shapes-7.md#cpuoptionsrequest) | no |  | The CPU options for the instance. For more information, see [Optimize CPU options](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/instance-optimize-cpu.html) in the Amazon EC2 User Guide. |
| `CapacityReservationSpecification` | [CapacityReservationSpecification](shapes-2.md#capacityreservationspecification) | no |  | Information about the Capacity Reservation targeting option. If you do not specify this parameter, the instance's Capacity Reservation preference defaults to `open`, which enables it to run in any open Capacity Reservation that has matching attributes (instance type, platform, Availability Zone, and tenancy). |
| `HibernationOptions` | [HibernationOptionsRequest](shapes-3.md#hibernationoptionsrequest) | no |  | Indicates whether an instance is enabled for hibernation. This parameter is valid only if the instance meets the [hibernation prerequisites](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/hibernating-prerequisites.html). For more information, see [Hibernate your Amazon EC2 instance](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/Hibernate.html) in the Amazon EC2 User Guide.<br>You can't enable hibernation and Amazon Web Services Nitro Enclaves on the same instance. |
| `LicenseSpecifications` | list<[LicenseConfigurationRequest](shapes-7.md#licenseconfigurationrequest)> | no |  | The license configurations. |
| `MetadataOptions` | [InstanceMetadataOptionsRequest](shapes-4.md#instancemetadataoptionsrequest) | no |  | The metadata options for the instance. For more information, see [Configure the Instance Metadata Service options](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/configuring-instance-metadata-options.html). |
| `EnclaveOptions` | [EnclaveOptionsRequest](shapes-3.md#enclaveoptionsrequest) | no |  | Indicates whether the instance is enabled for Amazon Web Services Nitro Enclaves. For more information, see [Amazon Web Services Nitro Enclaves User Guide](https://docs.aws.amazon.com/enclaves/latest/user/).<br>You can't enable Amazon Web Services Nitro Enclaves and hibernation on the same instance. |
| `PrivateDnsNameOptions` | [PrivateDnsNameOptionsRequest](shapes-8.md#privatednsnameoptionsrequest) | no |  | The options for the instance hostname. The default values are inherited from the subnet. Applies only if creating a network interface, not attaching an existing one. |
| `MaintenanceOptions` | [InstanceMaintenanceOptionsRequest](shapes-4.md#instancemaintenanceoptionsrequest) | no |  | The maintenance and recovery options for the instance. |
| `DisableApiStop` | boolean | no |  | Indicates whether an instance is enabled for stop protection. For more information, see [Enable stop protection for your EC2 instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-stop-protection.html). |
| `EnablePrimaryIpv6` | boolean | no |  | If you’re launching an instance into a dual-stack or IPv6-only subnet, you can enable assigning a primary IPv6 address. A primary IPv6 address is an IPv6 GUA address associated with an ENI that you have enabled to use a primary IPv6 address. Use this option if an instance relies on its IPv6 address not changing. When you launch the instance, Amazon Web Services will automatically assign an IPv6 address associated with the ENI attached to your instance to be the primary IPv6 address. Once you enable an IPv6 GUA address to be a primary IPv6, you cannot disable it. When you enable an IPv6 GUA address to be a primary IPv6, the first IPv6 GUA will be made the primary IPv6 address until the instance is terminated or the network interface is detached. If you have multiple IPv6 addresses associated with an ENI attached to your instance and you enable a primary IPv6 address, the first IPv6 GUA address associated with the ENI becomes the primary IPv6 address. |
| `NetworkPerformanceOptions` | [InstanceNetworkPerformanceOptionsRequest](shapes-4.md#instancenetworkperformanceoptionsrequest) | no |  | Contains settings for the network performance options for the instance. |
| `Operator` | [OperatorRequest](shapes-8.md#operatorrequest) | no |  | Reserved for internal use. |
| `SecondaryInterfaces` | list<[InstanceSecondaryInterfaceSpecificationRequest](shapes-9.md#instancesecondaryinterfacespecificationrequest)> | no |  | The secondary interfaces to associate with the instance. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the operation, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `DisableApiTermination` | boolean | no |  | Indicates whether termination protection is enabled for the instance. The default is `false`, which means that you can terminate the instance using the Amazon EC2 console, command line tools, or API. You can enable termination protection when you launch an instance, while the instance is running, or while the instance is stopped. |
| `InstanceInitiatedShutdownBehavior` | [ShutdownBehavior](shapes-10.md#shutdownbehavior) | no |  | Indicates whether an instance stops or terminates when you initiate shutdown from the instance (using the operating system command for system shutdown).<br>Default: `stop` |
| `PrivateIpAddress` | string | no |  | The primary IPv4 address. You must specify a value from the IPv4 address range of the subnet.<br>Only one private IP address can be designated as primary. You can't specify this option if you've specified the option to designate a private IP address as the primary IP address in a network interface specification. You cannot specify this option if you're launching more than one instance in the request.<br>You cannot specify this option and the network interfaces option in the same request. |
| `ClientToken` | string | no |  | Unique, case-sensitive identifier you provide to ensure the idempotency of the request. If you do not specify a client token, a randomly generated token is used for the request to ensure idempotency.<br>For more information, see [Ensuring idempotency in Amazon EC2 API requests](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html).<br>Constraints: Maximum 64 ASCII characters |
| `AdditionalInfo` | string | no |  | Reserved. |
| `NetworkInterfaces` | list<[InstanceNetworkInterfaceSpecification](shapes-8.md#instancenetworkinterfacespecification)> | no |  | The network interfaces to associate with the instance. |
| `IamInstanceProfile` | [IamInstanceProfileSpecification](shapes-4.md#iaminstanceprofilespecification) | no |  | The name or Amazon Resource Name (ARN) of an IAM instance profile. |
| `EbsOptimized` | boolean | no |  | Indicates whether the instance is optimized for Amazon EBS I/O. This optimization provides dedicated throughput to Amazon EBS and an optimized configuration stack to provide optimal Amazon EBS I/O performance. This optimization isn't available with all instance types. Additional usage charges apply when using an EBS-optimized instance.<br>Default: `false` |

Response (`Reservation`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ReservationId` | string |  | The ID of the reservation. |
| `OwnerId` | string |  | The ID of the Amazon Web Services account that owns the reservation. |
| `RequesterId` | string |  | The ID of the requester that launched the instances on your behalf (for example, Amazon Web Services Management Console or Auto Scaling). |
| `Groups` | list<[GroupIdentifier](shapes-3.md#groupidentifier)> |  | Not supported. |
| `Instances` | list<[Instance](shapes-14.md#instance)> |  | The instances. |

Example from the model (`smithy.api#examples` of `RunInstances`, lines 136558-136592 of the model file, verbatim): To launch an instance

```json
          {
            "title": "To launch an instance",
            "documentation": "This example launches an instance using the specified AMI, instance type, security group, subnet, block device mapping, and tags.",
            "input": {
              "BlockDeviceMappings": [
                {
                  "DeviceName": "/dev/sdh",
                  "Ebs": {
                    "VolumeSize": 100
                  }
                }
              ],
              "ImageId": "ami-abc12345",
              "InstanceType": "t2.micro",
              "KeyName": "my-key-pair",
              "MaxCount": 1,
              "MinCount": 1,
              "SecurityGroupIds": [
                "sg-1a2b3c4d"
              ],
              "SubnetId": "subnet-6e7f829e",
              "TagSpecifications": [
                {
                  "ResourceType": "instance",
                  "Tags": [
                    {
                      "Key": "Purpose",
                      "Value": "test"
                    }
                  ]
                }
              ]
            },
            "output": {}
          }
```

### `RunScheduledInstances`

- Launches the specified Scheduled Instances.<br>Before you can launch a Scheduled Instance, you must purchase it and obtain an identifier using PurchaseScheduledInstances.<br>You must launch a Scheduled Instance during its scheduled time period. You can't stop or reboot a Scheduled Instance, but you can terminate it as needed. If you terminate a Scheduled Instance before the current scheduled time period ends, you can launch it again after a few minutes.
- HTTP: `POST /` with `Action=RunScheduledInstances`
- CLI: `aws ec2 run-scheduled-instances`
- boto3: `run_scheduled_instances` (client `ec2`)
- IAM actions: `ec2:RunScheduledInstances`

Request (`RunScheduledInstancesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientToken` | string | no |  | Unique, case-sensitive identifier that ensures the idempotency of the request. For more information, see [Ensuring Idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html). |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `InstanceCount` | integer | no |  | The number of instances.<br>Default: 1 |
| `LaunchSpecification` | [ScheduledInstancesLaunchSpecification](shapes-9.md#scheduledinstanceslaunchspecification) | yes | sensitive | The launch specification. You must match the instance type, Availability Zone, network, and platform of the schedule that you purchased. |
| `ScheduledInstanceId` | string | yes |  | The Scheduled Instance ID. |

Response (`RunScheduledInstancesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InstanceIdSet` | list<string> |  | The IDs of the newly launched instances. |

### `SearchLocalGatewayRoutes`

- Searches for routes in the specified local gateway route table.
- HTTP: `POST /` with `Action=SearchLocalGatewayRoutes`
- CLI: `aws ec2 search-local-gateway-routes`
- boto3: `search_local_gateway_routes` (client `ec2`)
- IAM actions: `ec2:SearchLocalGatewayRoutes`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Routes`, pageSize `MaxResults`

Request (`SearchLocalGatewayRoutesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LocalGatewayRouteTableId` | string | yes |  | The ID of the local gateway route table. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters.<br>- `prefix-list-id` - The ID of the prefix list.<br>- `route-search.exact-match` - The exact match of the specified filter.<br>- `route-search.longest-prefix-match` - The longest prefix that matches the route.<br>- `route-search.subnet-of-match` - The routes with a subnet that match the specified CIDR filter.<br>- `route-search.supernet-of-match` - The routes with a CIDR that encompass the CIDR filter. For example, if you have 10.0.1.0/29 and 10.0.1.0/31 routes in your route table and you specify `supernet-of-match` as 10.0.1.0/30, then the result returns 10.0.1.0/29.<br>- `state` - The state of the route.<br>- `type` - The route type. |
| `MaxResults` | integer | no |  | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `NextToken` | string | no |  | The token for the next page of results. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`SearchLocalGatewayRoutesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Routes` | list<[LocalGatewayRoute](shapes-7.md#localgatewayroute)> |  | Information about the routes. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `SearchTransitGatewayMulticastGroups`

- Searches one or more transit gateway multicast groups and returns the group membership information.
- HTTP: `POST /` with `Action=SearchTransitGatewayMulticastGroups`
- CLI: `aws ec2 search-transit-gateway-multicast-groups`
- boto3: `search_transit_gateway_multicast_groups` (client `ec2`)
- IAM actions: `ec2:SearchTransitGatewayMulticastGroups`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `MulticastGroups`, pageSize `MaxResults`

Request (`SearchTransitGatewayMulticastGroupsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayMulticastDomainId` | string | yes |  | The ID of the transit gateway multicast domain. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters. The possible values are:<br>- `group-ip-address` - The IP address of the transit gateway multicast group.<br>- `is-group-member` - The resource is a group member. Valid values are `true` \| `false`.<br>- `is-group-source` - The resource is a group source. Valid values are `true` \| `false`.<br>- `member-type` - The member type. Valid values are `igmp` \| `static`.<br>- `resource-id` - The ID of the resource.<br>- `resource-type` - The type of resource. Valid values are `vpc` \| `vpn` \| `direct-connect-gateway` \| `tgw-peering`.<br>- `source-type` - The source type. Valid values are `igmp` \| `static`.<br>- `subnet-id` - The ID of the subnet.<br>- `transit-gateway-attachment-id` - The id of the transit gateway attachment. |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `NextToken` | string | no |  | The token for the next page of results. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`SearchTransitGatewayMulticastGroupsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `MulticastGroups` | list<[TransitGatewayMulticastGroup](shapes-12.md#transitgatewaymulticastgroup)> |  | Information about the transit gateway multicast group. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `SearchTransitGatewayRoutes`

- Searches for routes in the specified transit gateway route table.
- HTTP: `POST /` with `Action=SearchTransitGatewayRoutes`
- CLI: `aws ec2 search-transit-gateway-routes`
- boto3: `search_transit_gateway_routes` (client `ec2`)
- IAM actions: `ec2:SearchTransitGatewayRoutes`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Routes`, pageSize `MaxResults`

Request (`SearchTransitGatewayRoutesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayRouteTableId` | string | yes |  | The ID of the transit gateway route table. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | yes |  | One or more filters. The possible values are:<br>- `attachment.transit-gateway-attachment-id`- The id of the transit gateway attachment.<br>- `attachment.resource-id` - The resource id of the transit gateway attachment.<br>- `attachment.resource-type` - The attachment resource type. Valid values are `vpc` \| `vpn` \| `direct-connect-gateway` \| `peering` \| `connect`.<br>- `prefix-list-id` - The ID of the prefix list.<br>- `route-search.exact-match` - The exact match of the specified filter.<br>- `route-search.longest-prefix-match` - The longest prefix that matches the route.<br>- `route-search.subnet-of-match` - The routes with a subnet that match the specified CIDR filter.<br>- `route-search.supernet-of-match` - The routes with a CIDR that encompass the CIDR filter. For example, if you have 10.0.1.0/29 and 10.0.1.0/31 routes in your route table and you specify supernet-of-match as 10.0.1.0/30, then the result returns 10.0.1.0/29.<br>- `state` - The state of the route (`active` \| `blackhole`).<br>- `type` - The type of route (`propagated` \| `static`). |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of routes to return. If a value is not provided, the default is 1000. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `NextToken` | string | no |  | The token for the next page of results. |

Response (`SearchTransitGatewayRoutesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Routes` | list<[TransitGatewayRoute](shapes-13.md#transitgatewayroute)> |  | Information about the routes. |
| `AdditionalRoutesAvailable` | boolean |  | Indicates whether there are additional routes available. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `SendDiagnosticInterrupt`

- Sends a diagnostic interrupt to the specified Amazon EC2 instance to trigger a kernel panic (on Linux instances), or a blue screen/stop error (on Windows instances). For instances based on Intel and AMD processors, the interrupt is received as a non-maskable interrupt (NMI).<br>In general, the operating system crashes and reboots when a kernel panic or stop error is triggered. The operating system can also be configured to perform diagnostic tasks, such as generating a memory dump file, loading a secondary kernel, or obtaining a call trace.<br>Before sending a diagnostic interrupt to your instance, ensure that its operating system is configured to perform the required diagnostic tasks.<br>For more information about configuring your operating system to generate a crash dump when a kernel panic or stop error occurs, see [Send a diagnostic interrupt (for advanced users)](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/diagnostic-interrupt.html) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=SendDiagnosticInterrupt`
- CLI: `aws ec2 send-diagnostic-interrupt`
- boto3: `send_diagnostic_interrupt` (client `ec2`)
- IAM actions: `ec2:SendDiagnosticInterrupt`

Request (`SendDiagnosticInterruptRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceId` | string | yes |  | The ID of the instance. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the operation, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response: none

### `StartDeclarativePoliciesReport`

- Generates an account status report. The report is generated asynchronously, and can take several hours to complete.<br>The report provides the current status of all attributes supported by declarative policies for the accounts within the specified scope. The scope is determined by the specified `TargetId`, which can represent an individual account, or all the accounts that fall under the specified organizational unit (OU) or root (the entire Amazon Web Services Organization).<br>The report is saved to your specified S3 bucket, using the following path structure (with the capitalized placeholders representing your specific values):<br>`s3://AMZN-S3-DEMO-BUCKET/YOUR-OPTIONAL-S3-PREFIX/ec2_TARGETID_REPORTID_YYYYMMDDTHHMMZ.csv`<br>Prerequisites for generating a report<br>- The `StartDeclarativePoliciesReport` API can only be called by the management account or delegated administrators for the organization.<br>- An S3 bucket must be available before generating the report (you can create a new one or use an existing one), it must be in the same Region where the report generation request is made, and it must have an appropriate bucket policy. For a sample S3 policy, see Sample Amazon S3 policy under [Examples](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_StartDeclarativePoliciesReport.html#API_StartDeclarativePoliciesReport_Examples).<br>- Trusted access must be enabled for the service for which the declarative policy will enforce a baseline configuration. If you use the Amazon Web Services Organizations console, this is done automatically when you enable declarative policies. The API uses the following service principal to identify the EC2 service: `ec2.amazonaws.com`. For more information on how to enable trusted access with the Amazon Web Services CLI and Amazon Web Services SDKs, see [Using Organizations with other Amazon Web Services services](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_integrate_services.html) in the Amazon Web Services Organizations User Guide.<br>- Only one report per organization can be generated at a time. Attempting to generate a report while another is in progress will result in an error.<br>For more information, including the required IAM permissions to run this API, see [Generating the account status report for declarative policies](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_declarative_status-report.html) in the Amazon Web Services Organizations User Guide.
- HTTP: `POST /` with `Action=StartDeclarativePoliciesReport`
- CLI: `aws ec2 start-declarative-policies-report`
- boto3: `start_declarative_policies_report` (client `ec2`)
- IAM actions: `ec2:CreateTags`, `ec2:StartDeclarativePoliciesReport`

Request (`StartDeclarativePoliciesReportRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `S3Bucket` | string | yes |  | The name of the S3 bucket where the report will be saved. The bucket must be in the same Region where the report generation request is made. |
| `S3Prefix` | string | no |  | The prefix for your S3 object. |
| `TargetId` | string | yes |  | The root ID, organizational unit ID, or account ID.<br>Format:<br>- For root: `r-ab12`<br>- For OU: `ou-ab12-cdef1234`<br>- For account: `123456789012` |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to apply. |

Response (`StartDeclarativePoliciesReportResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ReportId` | string |  | The ID of the report. |

### `StartInstances`

- Starts an Amazon EBS-backed instance that you've previously stopped.<br>Instances that use Amazon EBS volumes as their root devices can be quickly stopped and started. When an instance is stopped, the compute resources are released and you are not billed for instance usage. However, your root partition Amazon EBS volume remains and continues to persist your data, and you are charged for Amazon EBS volume usage. You can restart your instance at any time. Every time you start your instance, Amazon EC2 charges a one-minute minimum for instance usage, and thereafter charges per second for instance usage.<br>Before stopping an instance, make sure it is in a state from which it can be restarted. Stopping an instance does not preserve data stored in RAM.<br>Performing this operation on an instance that uses an instance store as its root device returns an error.<br>If you attempt to start a T3 instance with `host` tenancy and the `unlimited` CPU credit option, the request fails. The `unlimited` CPU credit option is not supported on Dedicated Hosts. Before you start the instance, either change its CPU credit option to `standard`, or change its tenancy to `default` or `dedicated`.<br>For more information, see [Stop and start Amazon EC2 instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/Stop_Start.html) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=StartInstances`
- CLI: `aws ec2 start-instances`
- boto3: `start_instances` (client `ec2`)
- IAM actions: `ec2:StartInstances`

Request (`StartInstancesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceIds` | list<string> | yes |  | The IDs of the instances. |
| `AdditionalInfo` | string | no |  | Reserved. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the operation, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`StartInstancesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `StartingInstances` | list<[InstanceStateChange](shapes-4.md#instancestatechange)> |  | Information about the started instances. |

Example from the model (`smithy.api#examples` of `StartInstances`, lines 143925-143948 of the model file, verbatim): To start a stopped EC2 instance

```json
          {
            "title": "To start a stopped EC2 instance",
            "documentation": "This example starts the specified EC2 instance.",
            "input": {
              "InstanceIds": [
                "i-1234567890abcdef0"
              ]
            },
            "output": {
              "StartingInstances": [
                {
                  "InstanceId": "i-1234567890abcdef0",
                  "CurrentState": {
                    "Code": 0,
                    "Name": "pending"
                  },
                  "PreviousState": {
                    "Code": 80,
                    "Name": "stopped"
                  }
                }
              ]
            }
          }
```

### `StartNetworkInsightsAccessScopeAnalysis`

- Starts analyzing the specified Network Access Scope.
- HTTP: `POST /` with `Action=StartNetworkInsightsAccessScopeAnalysis`
- CLI: `aws ec2 start-network-insights-access-scope-analysis`
- boto3: `start_network_insights_access_scope_analysis` (client `ec2`)
- IAM actions: `ec2:CreateTags`, `ec2:StartNetworkInsightsAccessScopeAnalysis`

Request (`StartNetworkInsightsAccessScopeAnalysisRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NetworkInsightsAccessScopeId` | string | yes |  | The ID of the Network Access Scope. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to apply. |
| `ClientToken` | string | yes |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [How to ensure idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html). |

Response (`StartNetworkInsightsAccessScopeAnalysisResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NetworkInsightsAccessScopeAnalysis` | [NetworkInsightsAccessScopeAnalysis](shapes-11.md#networkinsightsaccessscopeanalysis) |  | The Network Access Scope analysis. |

### `StartNetworkInsightsAnalysis`

- Starts analyzing the specified path. If the path is reachable, the operation returns the shortest feasible path.
- HTTP: `POST /` with `Action=StartNetworkInsightsAnalysis`
- CLI: `aws ec2 start-network-insights-analysis`
- boto3: `start_network_insights_analysis` (client `ec2`)
- IAM actions: `ec2:CreateTags`, `ec2:StartNetworkInsightsAnalysis`

Request (`StartNetworkInsightsAnalysisRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NetworkInsightsPathId` | string | yes |  | The ID of the path. |
| `AdditionalAccounts` | list<string> | no |  | The member accounts that contain resources that the path can traverse. |
| `FilterInArns` | list<string> | no |  | The Amazon Resource Names (ARN) of the resources that the path must traverse. |
| `FilterOutArns` | list<string> | no |  | The Amazon Resource Names (ARN) of the resources that the path will ignore. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to apply. |
| `ClientToken` | string | yes |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [How to ensure idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html). |

Response (`StartNetworkInsightsAnalysisResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NetworkInsightsAnalysis` | [NetworkInsightsAnalysis](shapes-13.md#networkinsightsanalysis) |  | Information about the network insights analysis. |

### `StartVpcEndpointServicePrivateDnsVerification`

- Initiates the verification process to prove that the service provider owns the private DNS name domain for the endpoint service.<br>The service provider must successfully perform the verification before the consumer can use the name to access the service.<br>Before the service provider runs this command, they must add a record to the DNS server.
- HTTP: `POST /` with `Action=StartVpcEndpointServicePrivateDnsVerification`
- CLI: `aws ec2 start-vpc-endpoint-service-private-dns-verification`
- boto3: `start_vpc_endpoint_service_private_dns_verification` (client `ec2`)
- IAM actions: `ec2:StartVpcEndpointServicePrivateDnsVerification`

Request (`StartVpcEndpointServicePrivateDnsVerificationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `ServiceId` | string | yes |  | The ID of the endpoint service. |

Response (`StartVpcEndpointServicePrivateDnsVerificationResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ReturnValue` | boolean |  | Returns `true` if the request succeeds; otherwise, it returns an error. |

### `StopInstances`

- Stops an Amazon EBS-backed instance. You can restart your instance at any time using the [StartInstances](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_StartInstances.html) API. For more information, see [Stop and start Amazon EC2 instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/Stop_Start.html) in the Amazon EC2 User Guide.<br>When you stop or hibernate an instance, we shut it down. By default, this includes a graceful operating system (OS) shutdown. To bypass the graceful shutdown, use the `skipOsShutdown` parameter; however, this might risk data integrity.<br>You can use the StopInstances operation together with the `Hibernate` parameter to hibernate an instance if the instance is [enabled for hibernation](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/enabling-hibernation.html) and meets the [hibernation prerequisites](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/hibernating-prerequisites.html). Stopping an instance doesn't preserve data stored in RAM, while hibernation does. If hibernation fails, a normal shutdown occurs. For more information, see [Hibernate your Amazon EC2 instance](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/Hibernate.html) in the Amazon EC2 User Guide.<br>If your instance appears stuck in the `stopping` state, there might be an issue with the underlying host computer. You can use the StopInstances operation together with the Force parameter to force stop your instance. For more information, see [Troubleshoot Amazon EC2 instance stop issues](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/TroubleshootingInstancesStopping.html) in the Amazon EC2 User Guide.<br>Stopping and hibernating an instance differs from rebooting or terminating it. For example, a stopped or hibernated instance retains its root volume and any data volumes, unlike terminated instances where these volumes are automatically deleted. For more information about the differences between stopping, hibernating, rebooting, and terminating instances, see [Amazon EC2 instance state changes](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-instance-lifecycle.html) in the Amazon EC2 User Guide.<br>We don't charge for instance usage or data transfer fees when an instance is stopped. However, the root volume and any data volumes remain and continue to persist your data, and you're charged for volume usage. Every time you start your instance, Amazon EC2 charges a one-minute minimum for instance usage, followed by per-second billing.<br>You can't stop or hibernate instance store-backed instances.
- HTTP: `POST /` with `Action=StopInstances`
- CLI: `aws ec2 stop-instances`
- boto3: `stop_instances` (client `ec2`)
- IAM actions: `ec2:StopInstances`

Request (`StopInstancesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceIds` | list<string> | yes |  | The IDs of the instances. |
| `Hibernate` | boolean | no |  | Hibernates the instance if the instance was enabled for hibernation at launch. If the instance cannot hibernate successfully, a normal shutdown occurs. For more information, see [Hibernate your Amazon EC2 instance](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/Hibernate.html) in the Amazon EC2 User Guide.<br>Default: `false` |
| `SkipOsShutdown` | boolean | no |  | Specifies whether to bypass the graceful OS shutdown process when the instance is stopped.<br>Important:<br>Bypassing the graceful OS shutdown might result in data loss or corruption (for example, memory contents not flushed to disk or loss of in-flight IOs) or skipped shutdown scripts.<br>Default: `false` |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the operation, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Force` | boolean | no |  | Forces the instance to stop. The instance will first attempt a graceful shutdown, which includes flushing file system caches and metadata. If the graceful shutdown fails to complete within the timeout period, the instance shuts down forcibly without flushing the file system caches and metadata.<br>After using this option, you must perform file system check and repair procedures. This option is not recommended for Windows instances. For more information, see [Troubleshoot Amazon EC2 instance stop issues](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/TroubleshootingInstancesStopping.html) in the Amazon EC2 User Guide.<br>Default: `false` |

Response (`StopInstancesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `StoppingInstances` | list<[InstanceStateChange](shapes-4.md#instancestatechange)> |  | Information about the stopped instances. |

Example from the model (`smithy.api#examples` of `StopInstances`, lines 144389-144412 of the model file, verbatim): To stop a running EC2 instance

```json
          {
            "title": "To stop a running EC2 instance",
            "documentation": "This example stops the specified EC2 instance.",
            "input": {
              "InstanceIds": [
                "i-1234567890abcdef0"
              ]
            },
            "output": {
              "StoppingInstances": [
                {
                  "InstanceId": "i-1234567890abcdef0",
                  "CurrentState": {
                    "Code": 64,
                    "Name": "stopping"
                  },
                  "PreviousState": {
                    "Code": 16,
                    "Name": "running"
                  }
                }
              ]
            }
          }
```

### `TerminateClientVpnConnections`

- Terminates active Client VPN endpoint connections. This action can be used to terminate a specific client connection, or up to five connections established by a specific user.
- HTTP: `POST /` with `Action=TerminateClientVpnConnections`
- CLI: `aws ec2 terminate-client-vpn-connections`
- boto3: `terminate_client_vpn_connections` (client `ec2`)
- IAM actions: `ec2:TerminateClientVpnConnections`

Request (`TerminateClientVpnConnectionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientVpnEndpointId` | string | yes |  | The ID of the Client VPN endpoint to which the client is connected. |
| `ConnectionId` | string | no |  | The ID of the client connection to be terminated. |
| `Username` | string | no |  | The name of the user who initiated the connection. Use this option to terminate all active connections for the specified user. This option can only be used if the user has established up to five connections. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`TerminateClientVpnConnectionsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ClientVpnEndpointId` | string |  | The ID of the Client VPN endpoint. |
| `Username` | string |  | The user who established the terminated client connections. |
| `ConnectionStatuses` | list<[TerminateConnectionStatus](shapes-12.md#terminateconnectionstatus)> |  | The current state of the client connections. |

### `TerminateInstances`

- Terminates (deletes) the specified instances. This operation is [idempotent](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html); if you terminate an instance more than once, each call succeeds.<br>Important:<br>Terminating an instance is permanent and irreversible.<br>After you terminate an instance, you can no longer connect to it, and it can't be recovered. All attached Amazon EBS volumes that are configured to be deleted on termination are also permanently deleted and can't be recovered. All data stored on instance store volumes is permanently lost. For more information, see [How instance termination works](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/how-ec2-instance-termination-works.html).<br>Before you terminate an instance, ensure that you have backed up all data that you need to retain after the termination to persistent storage.<br>If you specify multiple instances and the request fails (for example, because of a single incorrect instance ID), none of the instances are terminated.<br>If you terminate multiple instances across multiple Availability Zones, and one or more of the specified instances are enabled for termination protection, the request fails with the following results:<br>- The specified instances that are in the same Availability Zone as the protected instance are not terminated.<br>- The specified instances that are in different Availability Zones, where no other specified instances are protected, are successfully terminated.<br>For example, say you have the following instances:<br>- Instance A: `us-east-1a`; Not protected<br>- Instance B: `us-east-1a`; Not protected<br>- Instance C: `us-east-1b`; Protected<br>- Instance D: `us-east-1b`; not protected<br>If you attempt to terminate all of these instances in the same request, the request reports failure with the following results:<br>- Instance A and Instance B are successfully terminated because none of the specified instances in `us-east-1a` are enabled for termination protection.<br>- Instance C and Instance D fail to terminate because at least one of the specified instances in `us-east-1b` (Instance C) is enabled for termination protection.<br>Terminated instances remain visible after termination (for approximately one hour).<br>By default, Amazon EC2 deletes all EBS volumes that were attached when the instance launched. Volumes attached after instance launch continue running.<br>By default, the TerminateInstances operation includes a graceful operating system (OS) shutdown. To bypass the graceful shutdown, use the `skipOsShutdown` parameter; however, this might risk data integrity.<br>You can stop, start, and terminate EBS-backed instances. You can only terminate instance store-backed instances. What happens to an instance differs if you stop or terminate it. For example, when you stop an instance, the root device and any other devices attached to the instance persist. When you terminate an instance, any attached EBS volumes with the `DeleteOnTermination` block device mapping parameter set to `true` are automatically deleted. For more information about the differences between stopping and terminating instances, see [Amazon EC2 instance state changes](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-instance-lifecycle.html) in the Amazon EC2 User Guide.<br>When you terminate an instance, we attempt to terminate it forcibly after a short while. If your instance appears stuck in the shutting-down state after a period of time, there might be an issue with the underlying host computer. For more information about terminating and troubleshooting terminating your instances, see [Terminate Amazon EC2 instances](https://docs.aws.amazon.com/) and [Troubleshooting terminating your instance](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/TroubleshootingInstancesShuttingDown.html) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=TerminateInstances`
- CLI: `aws ec2 terminate-instances`
- boto3: `terminate_instances` (client `ec2`)
- IAM actions: `ec2:TerminateInstances`

Request (`TerminateInstancesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceIds` | list<string> | yes |  | The IDs of the instances.<br>Constraints: Up to 1000 instance IDs. We recommend breaking up this request into smaller batches. |
| `Force` | boolean | no |  | Forces the instances to terminate. The instance will first attempt a graceful shutdown, which includes flushing file system caches and metadata. If the graceful shutdown fails to complete within the timeout period, the instance shuts down forcibly without flushing the file system caches and metadata. |
| `SkipOsShutdown` | boolean | no |  | Specifies whether to bypass the graceful OS shutdown process when the instance is terminated.<br>Default: `false` |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the operation, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`TerminateInstancesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TerminatingInstances` | list<[InstanceStateChange](shapes-4.md#instancestatechange)> |  | Information about the terminated instances. |

Example from the model (`smithy.api#examples` of `TerminateInstances`, lines 146337-146360 of the model file, verbatim): To terminate an EC2 instance

```json
          {
            "title": "To terminate an EC2 instance",
            "documentation": "This example terminates the specified EC2 instance.",
            "input": {
              "InstanceIds": [
                "i-1234567890abcdef0"
              ]
            },
            "output": {
              "TerminatingInstances": [
                {
                  "InstanceId": "i-1234567890abcdef0",
                  "CurrentState": {
                    "Code": 32,
                    "Name": "shutting-down"
                  },
                  "PreviousState": {
                    "Code": 16,
                    "Name": "running"
                  }
                }
              ]
            }
          }
```

### `UnassignIpv6Addresses`

- Unassigns the specified IPv6 addresses or Prefix Delegation prefixes from a network interface.
- HTTP: `POST /` with `Action=UnassignIpv6Addresses`
- CLI: `aws ec2 unassign-ipv6-addresses`
- boto3: `unassign_ipv6_addresses` (client `ec2`)
- IAM actions: `ec2:UnassignIpv6Addresses`

Request (`UnassignIpv6AddressesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Ipv6Prefixes` | list<string> | no |  | The IPv6 prefixes to unassign from the network interface. |
| `NetworkInterfaceId` | string | yes |  | The ID of the network interface. |
| `Ipv6Addresses` | list<string> | no |  | The IPv6 addresses to unassign from the network interface. |

Response (`UnassignIpv6AddressesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NetworkInterfaceId` | string |  | The ID of the network interface. |
| `UnassignedIpv6Addresses` | list<string> |  | The IPv6 addresses that have been unassigned from the network interface. |
| `UnassignedIpv6Prefixes` | list<string> |  | The IPv6 prefixes that have been unassigned from the network interface. |

### `UnassignPrivateIpAddresses`

- Unassigns the specified secondary private IP addresses or IPv4 Prefix Delegation prefixes from a network interface.
- HTTP: `POST /` with `Action=UnassignPrivateIpAddresses`
- CLI: `aws ec2 unassign-private-ip-addresses`
- boto3: `unassign_private_ip_addresses` (client `ec2`)
- IAM actions: `ec2:UnassignPrivateIpAddresses`

Request (`UnassignPrivateIpAddressesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Ipv4Prefixes` | list<string> | no |  | The IPv4 prefixes to unassign from the network interface. |
| `NetworkInterfaceId` | string | yes |  | The ID of the network interface. |
| `PrivateIpAddresses` | list<string> | no |  | The secondary private IP addresses to unassign from the network interface. You can specify this option multiple times to unassign more than one IP address. |

Response: none

Example from the model (`smithy.api#examples` of `UnassignPrivateIpAddresses`, lines 151619-151628 of the model file, verbatim): To unassign a secondary private IP address from a network interface

```json
          {
            "title": "To unassign a secondary private IP address from a network interface",
            "documentation": "This example unassigns the specified private IP address from the specified network interface.",
            "input": {
              "NetworkInterfaceId": "eni-e5aa89a3",
              "PrivateIpAddresses": [
                "10.0.0.82"
              ]
            }
          }
```

### `UnassignPrivateNatGatewayAddress`

- Unassigns secondary private IPv4 addresses from a private NAT gateway. You cannot unassign your primary private IP. For more information, see [Edit secondary IP address associations](https://docs.aws.amazon.com/vpc/latest/userguide/nat-gateway-working-with.html#nat-gateway-edit-secondary) in the Amazon VPC User Guide.<br>While unassigning is in progress, you cannot assign/unassign additional IP addresses while the connections are being drained. You are, however, allowed to delete the NAT gateway.<br>A private IP address will only be released at the end of MaxDrainDurationSeconds. The private IP addresses stay associated and support the existing connections, but do not support any new connections (new connections are distributed across the remaining assigned private IP address). After the existing connections drain out, the private IP addresses are released.
- HTTP: `POST /` with `Action=UnassignPrivateNatGatewayAddress`
- CLI: `aws ec2 unassign-private-nat-gateway-address`
- boto3: `unassign_private_nat_gateway_address` (client `ec2`)
- IAM actions: `ec2:UnassignPrivateNatGatewayAddress`

Request (`UnassignPrivateNatGatewayAddressRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NatGatewayId` | string | yes |  | The ID of the NAT gateway. |
| `PrivateIpAddresses` | list<string> | yes |  | The private IPv4 addresses you want to unassign. |
| `MaxDrainDurationSeconds` | integer | no | range 1..4000 | The maximum amount of time to wait (in seconds) before forcibly releasing the IP addresses if connections are still in progress. Default value is 350 seconds. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`UnassignPrivateNatGatewayAddressResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NatGatewayId` | string |  | The ID of the NAT gateway. |
| `NatGatewayAddresses` | list<[NatGatewayAddress](shapes-7.md#natgatewayaddress)> |  | Information about the NAT gateway IP addresses. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/ec2/service/2016-11-15/ec2-2016-11-15.json (api-models-aws commit `2db75858fb106a3570a7f936172e785c7b2f12c1`, 2026-12-23). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: input members of the operation `ReportInstanceStatus`: `Description` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This member has been deprecated").
- Deprecated: input members of the operation `RequestSpotInstances`: the model description of `BlockDurationMinutes` says "Deprecated.".
- Deprecated: the model description of the operation `RestoreAddressToClassic` says "This action is deprecated.".
- Deprecated: input members of the operation `RunInstances`: `ElasticGpuSpecification` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Specifying Elastic Graphics accelerators is no longer supported on the RunInstances API.", since "2024-01-08"); `ElasticInferenceAccelerators` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Specifying Elastic Inference accelerators is no longer supported on the RunInstances API.", since "2024-01-08").
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ec2.html (Service Authorization Reference, retrieved 2026-12-26 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Added from the actions table of the Service Authorization Reference: the "API operations defined by" entry does not list these actions, but their own entries in the actions table link to the operation's API Reference page. `RestoreAddressToClassic`: `ec2:RestoreAddressToClassic` (linked to https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_RestoreAddressToClassic.html).
- Source: https://github.com/boto/botocore/blob/93adfcc4416bbc214dd719b54710844bd8b16394/botocore/data/ec2/2016-11-15/service-2.json (botocore 1.45.8: tag object `8b3527426eb0010989a84c5932a38b68700aa79c`, commit `93adfcc4416bbc214dd719b54710844bd8b16394`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/ec2/index.html (AWS CLI v2 command reference 2.44.8, retrieved 2026-12-26). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
