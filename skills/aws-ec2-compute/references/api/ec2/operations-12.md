---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ec2/service/2016-11-15/ec2-2016-11-15.json
---

# Amazon Elastic Compute Cloud operations (ec2) (part 12/19)

## Signature / Usage

Operations of `ec2` (sdkId `EC2`, protocol `ec2Query`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `DescribeVirtualEdgeNetworkGateways`

- Describes one or more virtual edge network gateways.
- HTTP: `POST /` with `Action=DescribeVirtualEdgeNetworkGateways`
- CLI: `aws ec2 describe-virtual-edge-network-gateways`
- boto3: `describe_virtual_edge_network_gateways` (client `ec2`)
- IAM actions: not listed in the Service Authorization Reference
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `VirtualEdgeNetworkGateways`, pageSize `MaxResults`

Request (`DescribeVirtualEdgeNetworkGatewaysRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VirtualEdgeNetworkGatewayIds` | list<string> | no |  | The IDs of the virtual edge network gateways. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | The filters. The following are the possible values:<br>- `owner-id` – The ID of the Amazon Web Services account that owns the virtual edge network gateway.<br>- `secondary-network-id` – The ID of the secondary network.<br>- `state` – The state of the virtual edge network gateway (`create-in-progress` \| `create-complete` \| `create-failed` \| `update-in-progress` \| `update-complete` \| `update-failed` \| `delete-in-progress` \| `delete-complete` \| `delete-failed`).<br>- `tag`:\<key> - The key/value combination of a tag assigned to the resource. Use the tag key in the filter name and the tag value as the filter value. For example, to find all resources that have a tag with the key `Owner` and the value `TeamA`, specify `tag:Owner` for the filter name and `TeamA` for the filter value.<br>- `tag-key` – The key of a tag assigned to the resource. Use this filter to find all resources assigned a tag with a specific key, regardless of the tag value.<br>- `virtual-edge-network-gateway-arn` – The ARN of the virtual edge network gateway.<br>- `virtual-edge-network-gateway-id` – The ID of the virtual edge network gateway. |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `NextToken` | string | no |  | The token for the next page of results. |

Response (`DescribeVirtualEdgeNetworkGatewaysResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VirtualEdgeNetworkGateways` | list<[VirtualEdgeNetworkGateway](shapes-14.md#virtualedgenetworkgateway)> |  | Information about the virtual edge network gateways. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

Example from the model (`smithy.api#examples` of `DescribeVirtualEdgeNetworkGateways`, lines 59654-59697 of the model file, verbatim): To describe specified virtual edge network gateways

```json
          {
            "title": "To describe specified virtual edge network gateways",
            "documentation": "This example describes the specified virtual edge network gateways.",
            "input": {
              "VirtualEdgeNetworkGatewayIds": [
                "vengw-1234567890abcdef0",
                "vengw-1234567890abcdef1"
              ]
            },
            "output": {
              "VirtualEdgeNetworkGateways": [
                {
                  "VirtualEdgeNetworkGatewayId": "vengw-1234567890abcdef0",
                  "VirtualEdgeNetworkGatewayArn": "arn:aws:ec2:us-east-1:111122223333:virtual-edge-network-gateway/vengw-1234567890abcdef0",
                  "OwnerId": "111122223333",
                  "SecondaryNetworkId": "sn-1234567890abcdef0",
                  "AvailabilityZoneId": "use1-az1",
                  "AvailabilityZone": "us-east-1a",
                  "State": "create-complete",
                  "Tags": [
                    {
                      "Key": "Name",
                      "Value": "Prod Virtual Edge Network Gateway"
                    }
                  ]
                },
                {
                  "VirtualEdgeNetworkGatewayId": "vengw-1234567890abcdef1",
                  "VirtualEdgeNetworkGatewayArn": "arn:aws:ec2:us-east-1:111122223333:virtual-edge-network-gateway/vengw-1234567890abcdef1",
                  "OwnerId": "111122223333",
                  "SecondaryNetworkId": "sn-1234567890abcdef1",
                  "AvailabilityZoneId": "use1-az1",
                  "AvailabilityZone": "us-east-1a",
                  "State": "create-complete",
                  "Tags": [
                    {
                      "Key": "Name",
                      "Value": "Dev Virtual Edge Network Gateway"
                    }
                  ]
                }
              ]
            }
          }
```

### `DescribeVirtualEdgeNetworkRouteServerPeers`

- Describes one or more virtual edge network route server peers.
- HTTP: `POST /` with `Action=DescribeVirtualEdgeNetworkRouteServerPeers`
- CLI: `aws ec2 describe-virtual-edge-network-route-server-peers`
- boto3: `describe_virtual_edge_network_route_server_peers` (client `ec2`)
- IAM actions: not listed in the Service Authorization Reference
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `VirtualEdgeNetworkRouteServerPeers`, pageSize `MaxResults`

Request (`DescribeVirtualEdgeNetworkRouteServerPeersRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VirtualEdgeNetworkRouteServerPeerIds` | list<string> | no |  | The IDs of the route server peers. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | The filters. The following are the possible values:<br>- `amazon-side-asn` – The ASN for the Amazon side of the BGP session.<br>- `bgp-options.bfd-configuration.duration` – The BFD duration, in milliseconds.<br>- `bgp-options.bfd-configuration.multiplier` – The BFD multiplier.<br>- `bgp-options.peer-asn` – The ASN of the peer.<br>- `bgp-options.peer-liveness-detection` – The liveness detection method for the peer (`bgp-keepalive` \| `bfd`).<br>- `owner-id` – The ID of the Amazon Web Services account that owns the route server peer.<br>- `secondary-subnet-id` – The ID of the secondary subnet.<br>- `state` – The state of the route server peer (`create-in-progress` \| `create-complete` \| `create-failed` \| `delete-in-progress` \| `delete-complete` \| `delete-failed`).<br>- `tag`:\<key> - The key/value combination of a tag assigned to the resource. Use the tag key in the filter name and the tag value as the filter value. For example, to find all resources that have a tag with the key `Owner` and the value `TeamA`, specify `tag:Owner` for the filter name and `TeamA` for the filter value.<br>- `tag-key` – The key of a tag assigned to the resource. Use this filter to find all resources assigned a tag with a specific key, regardless of the tag value.<br>- `virtual-edge-network-route-server-peer-arn` – The ARN of the route server peer.<br>- `virtual-edge-network-route-server-peer-id` – The ID of the route server peer. |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `NextToken` | string | no |  | The token for the next page of results. |

Response (`DescribeVirtualEdgeNetworkRouteServerPeersResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VirtualEdgeNetworkRouteServerPeers` | list<[VirtualEdgeNetworkRouteServerPeer](shapes-14.md#virtualedgenetworkrouteserverpeer)> |  | Information about the route server peers. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

Example from the model (`smithy.api#examples` of `DescribeVirtualEdgeNetworkRouteServerPeers`, lines 59852-59917 of the model file, verbatim): To describe specified route server peers

```json
          {
            "title": "To describe specified route server peers",
            "documentation": "This example describes the specified route server peers.",
            "input": {
              "VirtualEdgeNetworkRouteServerPeerIds": [
                "venrsp-1234567890abcdef0",
                "venrsp-1234567890abcdef1"
              ]
            },
            "output": {
              "VirtualEdgeNetworkRouteServerPeers": [
                {
                  "VirtualEdgeNetworkRouteServerPeerId": "venrsp-1234567890abcdef0",
                  "VirtualEdgeNetworkRouteServerPeerArn": "arn:aws:ec2:us-east-1:111122223333:virtual-edge-network-route-server-peer/venrsp-1234567890abcdef0",
                  "SecondarySubnetId": "ss-1234567890abcdef0",
                  "OwnerId": "111122223333",
                  "AvailabilityZoneId": "use1-az1",
                  "AvailabilityZone": "us-east-1a",
                  "AmazonSideAsn": 64512,
                  "Ipv4PeerAddressRange": "10.0.0.16/29",
                  "BgpOptions": {
                    "PeerAsn": 65001,
                    "PeerLivenessDetection": "bfd",
                    "BfdConfiguration": {
                      "Duration": 100,
                      "Multiplier": 3
                    }
                  },
                  "State": "create-complete",
                  "Tags": [
                    {
                      "Key": "Name",
                      "Value": "Prod Route Server Peer"
                    }
                  ],
                  "RouteServerEndpoint": "endpoint-1"
                },
                {
                  "VirtualEdgeNetworkRouteServerPeerId": "venrsp-1234567890abcdef1",
                  "VirtualEdgeNetworkRouteServerPeerArn": "arn:aws:ec2:us-east-1:111122223333:virtual-edge-network-route-server-peer/venrsp-1234567890abcdef1",
                  "SecondarySubnetId": "ss-1234567890abcdef0",
                  "OwnerId": "111122223333",
                  "AvailabilityZoneId": "use1-az1",
                  "AvailabilityZone": "us-east-1a",
                  "AmazonSideAsn": 64512,
                  "Ipv4PeerAddressRange": "10.0.0.16/29",
                  "BgpOptions": {
                    "PeerAsn": 65001,
                    "PeerLivenessDetection": "bfd",
                    "BfdConfiguration": {
                      "Duration": 100,
                      "Multiplier": 3
                    }
                  },
                  "State": "create-complete",
                  "Tags": [
                    {
                      "Key": "Name",
                      "Value": "Dev Route Server Peer"
                    }
                  ],
                  "RouteServerEndpoint": "endpoint-2"
                }
              ]
            }
          }
```

### `DescribeVolumeAttribute`

- Describes the specified attribute of the specified volume. You can specify only one attribute at a time.<br>For more information about EBS volumes, see [Amazon EBS volumes](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-volumes.html) in the Amazon EBS User Guide.
- HTTP: `POST /` with `Action=DescribeVolumeAttribute`
- CLI: `aws ec2 describe-volume-attribute`
- boto3: `describe_volume_attribute` (client `ec2`)
- IAM actions: `ec2:DescribeVolumeAttribute`

Request (`DescribeVolumeAttributeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Attribute` | [VolumeAttributeName](shapes-14.md#volumeattributename) | yes |  | The attribute of the volume. This parameter is required. |
| `VolumeId` | string | yes |  | The ID of the volume. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DescribeVolumeAttributeResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AutoEnableIO` | [AttributeBooleanValue](shapes-1.md#attributebooleanvalue) |  | The state of `autoEnableIO` attribute. |
| `ProductCodes` | list<[ProductCode](shapes-8.md#productcode)> |  | A list of product codes. |
| `VolumeId` | string |  | The ID of the volume. |

Example from the model (`smithy.api#examples` of `DescribeVolumeAttribute`, lines 60072-60085 of the model file, verbatim): To describe a volume attribute

```json
          {
            "title": "To describe a volume attribute",
            "documentation": "This example describes the ``autoEnableIo`` attribute of the volume with the ID ``vol-049df61146c4d7901``.",
            "input": {
              "VolumeId": "vol-049df61146c4d7901",
              "Attribute": "autoEnableIO"
            },
            "output": {
              "AutoEnableIO": {
                "Value": false
              },
              "VolumeId": "vol-049df61146c4d7901"
            }
          }
```

### `DescribeVolumeStatus`

- Describes the status of the specified volumes. Volume status provides the result of the checks performed on your volumes to determine events that can impair the performance of your volumes. The performance of a volume can be affected if an issue occurs on the volume's underlying host. If the volume's underlying host experiences a power outage or system issue, after the system is restored, there could be data inconsistencies on the volume. Volume events notify you if this occurs. Volume actions notify you if any action needs to be taken in response to the event.<br>The `DescribeVolumeStatus` operation provides the following information about the specified volumes:<br>Status: Reflects the current status of the volume. The possible values are `ok`, `impaired` , `warning`, or `insufficient-data`. If all checks pass, the overall status of the volume is `ok`. If the check fails, the overall status is `impaired`. If the status is `insufficient-data`, then the checks might still be taking place on your volume at the time. We recommend that you retry the request. For more information about volume status, see [Monitor the status of your volumes](https://docs.aws.amazon.com/ebs/latest/userguide/monitoring-volume-status.html) in the Amazon EBS User Guide.<br>Events: Reflect the cause of a volume status and might require you to take action. For example, if your volume returns an `impaired` status, then the volume event might be `potential-data-inconsistency`. This means that your volume has been affected by an issue with the underlying host, has all I/O operations disabled, and might have inconsistent data.<br>Actions: Reflect the actions you might have to take in response to an event. For example, if the status of the volume is `impaired` and the volume event shows `potential-data-inconsistency`, then the action shows `enable-volume-io`. This means that you may want to enable the I/O operations for the volume and then check the volume for data consistency. For more information, see [Work with an impaired EBS volume](https://docs.aws.amazon.com/ebs/latest/userguide/work_volumes_impaired.html).<br>Volume status is based on the volume status checks, and does not reflect the volume state. Therefore, volume status does not indicate volumes in the `error` state (for example, when a volume is incapable of accepting I/O.)<br>Note:<br>The order of the elements in the response, including those within nested structures, might vary. Applications should not assume the elements appear in a particular order.
- HTTP: `POST /` with `Action=DescribeVolumeStatus`
- CLI: `aws ec2 describe-volume-status`
- boto3: `describe_volume_status` (client `ec2`)
- IAM actions: `ec2:DescribeVolumeStatus`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `VolumeStatuses`, pageSize `MaxResults`

Request (`DescribeVolumeStatusRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no |  | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination). |
| `NextToken` | string | no |  | The token returned from a previous paginated request. Pagination continues from the end of the items returned by the previous request. |
| `VolumeIds` | list<string> | no |  | The IDs of the volumes.<br>Default: Describes all your volumes. |
| `IncludeManagedResources` | boolean | no |  | Indicates whether to include managed resources in the output. If this parameter is set to `true`, the output includes resources that are managed by Amazon Web Services services, even if managed resource visibility is set to hidden. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | The filters.<br>- `action.code` - The action code for the event (for example, `enable-volume-io`).<br>- `action.description` - A description of the action.<br>- `action.event-id` - The event ID associated with the action.<br>- `attachment-status.instance-id` - The ID of the instance that the volume is attached to.<br>- `attachment-status.io-performance` - The I/O performance status of the volume's attachment to the instance.<br>- `availability-zone` - The Availability Zone of the instance.<br>- `event.description` - A description of the event.<br>- `event.event-id` - The event ID.<br>- `event.event-type` - The event type (for `io-enabled`: `passed` \| `failed`; for `io-performance`: `io-performance:degraded` \| `io-performance:severely-degraded` \| `io-performance:stalled`).<br>- `event.not-after` - The latest end time for the event.<br>- `event.not-before` - The earliest start time for the event.<br>- `volume-status.details-name` - The cause for `volume-status.status` (`io-enabled` \| `io-performance`).<br>- `volume-status.details-status` - The status of `volume-status.details-name` (for `io-enabled`: `passed` \| `failed`; for `io-performance`: `normal` \| `degraded` \| `severely-degraded` \| `stalled`).<br>- `volume-status.status` - The status of the volume (`ok` \| `impaired` \| `warning` \| `insufficient-data`). |

Response (`DescribeVolumeStatusResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | The token to include in another request to get the next page of items. This value is `null` when there are no more items to return. |
| `VolumeStatuses` | list<[VolumeStatusItem](shapes-14.md#volumestatusitem)> |  | Information about the status of the volumes. |

Example from the model (`smithy.api#examples` of `DescribeVolumeStatus`, lines 60164-60195 of the model file, verbatim): To describe the status of a single volume

```json
          {
            "title": "To describe the status of a single volume",
            "documentation": "This example describes the status for the volume ``vol-1234567890abcdef0``.",
            "input": {
              "VolumeIds": [
                "vol-1234567890abcdef0"
              ]
            },
            "output": {
              "VolumeStatuses": [
                {
                  "VolumeStatus": {
                    "Status": "ok",
                    "Details": [
                      {
                        "Status": "passed",
                        "Name": "io-enabled"
                      },
                      {
                        "Status": "not-applicable",
                        "Name": "io-performance"
                      }
                    ]
                  },
                  "AvailabilityZone": "us-east-1a",
                  "VolumeId": "vol-1234567890abcdef0",
                  "Actions": [],
                  "Events": []
                }
              ]
            }
          },
```

Example from the model (`smithy.api#examples` of `DescribeVolumeStatus`, lines 60196-60212 of the model file, verbatim): To describe the status of impaired volumes

```json
          {
            "title": "To describe the status of impaired volumes",
            "documentation": "This example describes the status for all volumes that are impaired. In this example output, there are no impaired volumes.",
            "input": {
              "Filters": [
                {
                  "Values": [
                    "impaired"
                  ],
                  "Name": "volume-status.status"
                }
              ]
            },
            "output": {
              "VolumeStatuses": []
            }
          }
```

### `DescribeVolumes`

- Describes the specified EBS volumes or all of your EBS volumes.<br>If you are describing a long list of volumes, we recommend that you paginate the output to make the list more manageable. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination).<br>For more information about EBS volumes, see [Amazon EBS volumes](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-volumes.html) in the Amazon EBS User Guide.<br>Important:<br>We strongly recommend using only paginated requests. Unpaginated requests are susceptible to throttling and timeouts.<br>Note:<br>The order of the elements in the response, including those within nested structures, might vary. Applications should not assume the elements appear in a particular order.
- HTTP: `POST /` with `Action=DescribeVolumes`
- CLI: `aws ec2 describe-volumes`
- boto3: `describe_volumes` (client `ec2`)
- IAM actions: `ec2:DescribeVolumes`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Volumes`, pageSize `MaxResults`

Request (`DescribeVolumesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VolumeIds` | list<string> | no |  | The volume IDs. If not specified, then all volumes are included in the response. |
| `IncludeManagedResources` | boolean | no |  | Indicates whether to include managed resources in the output. If this parameter is set to `true`, the output includes resources that are managed by Amazon Web Services services, even if managed resource visibility is set to hidden. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | The filters.<br>- `attachment.attach-time` - The time stamp when the attachment initiated.<br>- `attachment.delete-on-termination` - Whether the volume is deleted on instance termination.<br>- `attachment.device` - The device name specified in the block device mapping (for example, `/dev/sda1`).<br>- `attachment.instance-id` - The ID of the instance the volume is attached to.<br>- `attachment.status` - The attachment state (`attaching` \| `attached` \| `detaching`).<br>- `availability-zone` - The Availability Zone in which the volume was created.<br>- `availability-zone-id` - The ID of the Availability Zone in which the volume was created.<br>- `create-time` - The time stamp when the volume was created.<br>- `encrypted` - Indicates whether the volume is encrypted (`true` \| `false`)<br>- `fast-restored` - Indicates whether the volume was created from a snapshot that is enabled for fast snapshot restore (`true` \| `false`).<br>- `multi-attach-enabled` - Indicates whether the volume is enabled for Multi-Attach (`true` \| `false`)<br>- `operator.managed` - A Boolean that indicates whether this is a managed volume.<br>- `operator.principal` - The principal that manages the volume. Only valid for managed volumes, where `managed` is `true`.<br>- `size` - The size of the volume, in GiB.<br>- `snapshot-id` - The snapshot from which the volume was created.<br>- `status` - The state of the volume (`creating` \| `available` \| `in-use` \| `deleting` \| `deleted` \| `error`).<br>- `tag`:\<key> - The key/value combination of a tag assigned to the resource. Use the tag key in the filter name and the tag value as the filter value. For example, to find all resources that have a tag with the key `Owner` and the value `TeamA`, specify `tag:Owner` for the filter name and `TeamA` for the filter value.<br>- `tag-key` - The key of a tag assigned to the resource. Use this filter to find all resources assigned a tag with a specific key, regardless of the tag value.<br>- `volume-id` - The volume ID.<br>- `volume-type` - The Amazon EBS volume type (`gp2` \| `gp3` \| `io1` \| `io2` \| `st1` \| `sc1`\| `standard`) |
| `NextToken` | string | no |  | The token returned from a previous paginated request. Pagination continues from the end of the items returned by the previous request. |
| `MaxResults` | integer | no |  | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination). |

Response (`DescribeVolumesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | The token to include in another request to get the next page of items. This value is `null` when there are no more items to return. |
| `Volumes` | list<[Volume](shapes-14.md#volume)> |  | Information about the volumes. |

Example from the model (`smithy.api#examples` of `DescribeVolumes`, lines 60305-60332 of the model file, verbatim): To describe all volumes

```json
          {
            "title": "To describe all volumes",
            "documentation": "This example describes all of your volumes in the default region.",
            "output": {
              "Volumes": [
                {
                  "AvailabilityZone": "us-east-1a",
                  "Attachments": [
                    {
                      "AttachTime": "2013-12-18T22:35:00.000Z",
                      "InstanceId": "i-1234567890abcdef0",
                      "VolumeId": "vol-049df61146c4d7901",
                      "State": "attached",
                      "DeleteOnTermination": true,
                      "Device": "/dev/sda1"
                    }
                  ],
                  "VolumeType": "standard",
                  "VolumeId": "vol-049df61146c4d7901",
                  "State": "in-use",
                  "SnapshotId": "snap-1234567890abcdef0",
                  "CreateTime": "2013-12-18T22:35:00.084Z",
                  "Size": 8
                }
              ],
              "NextToken": ""
            }
          },
```

Example from the model (`smithy.api#examples` of `DescribeVolumes`, lines 60333-60375 of the model file, verbatim): To describe volumes that are attached to a specific instance

```json
          {
            "title": "To describe volumes that are attached to a specific instance",
            "documentation": "This example describes all volumes that are both attached to the instance with the ID i-1234567890abcdef0 and set to delete when the instance terminates.",
            "input": {
              "Filters": [
                {
                  "Values": [
                    "i-1234567890abcdef0"
                  ],
                  "Name": "attachment.instance-id"
                },
                {
                  "Values": [
                    "true"
                  ],
                  "Name": "attachment.delete-on-termination"
                }
              ]
            },
            "output": {
              "Volumes": [
                {
                  "AvailabilityZone": "us-east-1a",
                  "Attachments": [
                    {
                      "AttachTime": "2013-12-18T22:35:00.000Z",
                      "InstanceId": "i-1234567890abcdef0",
                      "VolumeId": "vol-049df61146c4d7901",
                      "State": "attached",
                      "DeleteOnTermination": true,
                      "Device": "/dev/sda1"
                    }
                  ],
                  "VolumeType": "standard",
                  "VolumeId": "vol-049df61146c4d7901",
                  "State": "in-use",
                  "SnapshotId": "snap-1234567890abcdef0",
                  "CreateTime": "2013-12-18T22:35:00.084Z",
                  "Size": 8
                }
              ]
            }
          }
```

### `DescribeVolumesModifications`

- Describes the most recent volume modification request for the specified EBS volumes.<br>For more information, see [Monitor the progress of volume modifications](https://docs.aws.amazon.com/ebs/latest/userguide/monitoring-volume-modifications.html) in the Amazon EBS User Guide.
- HTTP: `POST /` with `Action=DescribeVolumesModifications`
- CLI: `aws ec2 describe-volumes-modifications`
- boto3: `describe_volumes_modifications` (client `ec2`)
- IAM actions: `ec2:DescribeVolumesModifications`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `VolumesModifications`, pageSize `MaxResults`

Request (`DescribeVolumesModificationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `VolumeIds` | list<string> | no |  | The IDs of the volumes. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | The filters.<br>- `modification-state` - The current modification state (modifying \| optimizing \| completed \| failed).<br>- `original-iops` - The original IOPS rate of the volume.<br>- `original-size` - The original size of the volume, in GiB.<br>- `original-volume-type` - The original volume type of the volume (standard \| io1 \| io2 \| gp2 \| sc1 \| st1).<br>- `originalMultiAttachEnabled` - Indicates whether Multi-Attach support was enabled (true \| false).<br>- `start-time` - The modification start time.<br>- `target-iops` - The target IOPS rate of the volume.<br>- `target-size` - The target size of the volume, in GiB.<br>- `target-volume-type` - The target volume type of the volume (standard \| io1 \| io2 \| gp2 \| sc1 \| st1).<br>- `targetMultiAttachEnabled` - Indicates whether Multi-Attach support is to be enabled (true \| false).<br>- `volume-id` - The ID of the volume. |
| `NextToken` | string | no |  | The token returned from a previous paginated request. Pagination continues from the end of the items returned by the previous request. |
| `MaxResults` | integer | no |  | The maximum number of results (up to a limit of 500) to be returned in a paginated request. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination). |
| `IncludeManagedResources` | boolean | no |  | Indicates whether to include managed resources in the output. If this parameter is set to `true`, the output includes resources that are managed by Amazon Web Services services, even if managed resource visibility is set to hidden. |

Response (`DescribeVolumesModificationsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | The token to include in another request to get the next page of items. This value is `null` when there are no more items to return. |
| `VolumesModifications` | list<[VolumeModification](shapes-15.md#volumemodification)> |  | Information about the volume modifications. |

### `DescribeVpcAttribute`

- Describes the specified attribute of the specified VPC. You can specify only one attribute at a time.
- HTTP: `POST /` with `Action=DescribeVpcAttribute`
- CLI: `aws ec2 describe-vpc-attribute`
- boto3: `describe_vpc_attribute` (client `ec2`)
- IAM actions: `ec2:DescribeVpcAttribute`

Request (`DescribeVpcAttributeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Attribute` | [VpcAttributeName](shapes-15.md#vpcattributename) | yes |  | The VPC attribute. |
| `VpcId` | string | yes |  | The ID of the VPC. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DescribeVpcAttributeResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EnableDnsHostnames` | [AttributeBooleanValue](shapes-1.md#attributebooleanvalue) |  | Indicates whether the instances launched in the VPC get DNS hostnames. If this attribute is `true`, instances in the VPC get DNS hostnames; otherwise, they do not. |
| `EnableDnsSupport` | [AttributeBooleanValue](shapes-1.md#attributebooleanvalue) |  | Indicates whether DNS resolution is enabled for the VPC. If this attribute is `true`, the Amazon DNS server resolves DNS hostnames for your instances to their corresponding IP addresses; otherwise, it does not. |
| `EnableNetworkAddressUsageMetrics` | [AttributeBooleanValue](shapes-1.md#attributebooleanvalue) |  | Indicates whether Network Address Usage metrics are enabled for your VPC. |
| `VpcId` | string |  | The ID of the VPC. |

Example from the model (`smithy.api#examples` of `DescribeVpcAttribute`, lines 60636-60649 of the model file, verbatim): To describe the enableDnsSupport attribute

```json
          {
            "title": "To describe the enableDnsSupport attribute",
            "documentation": "This example describes the enableDnsSupport attribute. This attribute indicates whether DNS resolution is enabled for the VPC. If this attribute is true, the Amazon DNS server resolves DNS hostnames for your instances to their corresponding IP addresses; otherwise, it does not.",
            "input": {
              "VpcId": "vpc-a01106c2",
              "Attribute": "enableDnsSupport"
            },
            "output": {
              "VpcId": "vpc-a01106c2",
              "EnableDnsSupport": {
                "Value": true
              }
            }
          },
```

Example from the model (`smithy.api#examples` of `DescribeVpcAttribute`, lines 60650-60663 of the model file, verbatim): To describe the enableDnsHostnames attribute

```json
          {
            "title": "To describe the enableDnsHostnames attribute",
            "documentation": "This example describes the enableDnsHostnames attribute. This attribute indicates whether the instances launched in the VPC get DNS hostnames. If this attribute is true, instances in the VPC get DNS hostnames; otherwise, they do not.",
            "input": {
              "VpcId": "vpc-a01106c2",
              "Attribute": "enableDnsHostnames"
            },
            "output": {
              "VpcId": "vpc-a01106c2",
              "EnableDnsHostnames": {
                "Value": true
              }
            }
          }
```

### `DescribeVpcBlockPublicAccessExclusions`

- Describe VPC Block Public Access (BPA) exclusions. A VPC BPA exclusion is a mode that can be applied to a single VPC or subnet that exempts it from the account’s BPA mode and will allow bidirectional or egress-only access. You can create BPA exclusions for VPCs and subnets even when BPA is not enabled on the account to ensure that there is no traffic disruption to the exclusions when VPC BPA is turned on. To learn more about VPC BPA, see [Block public access to VPCs and subnets](https://docs.aws.amazon.com/vpc/latest/userguide/security-vpc-bpa.html) in the Amazon VPC User Guide.
- HTTP: `POST /` with `Action=DescribeVpcBlockPublicAccessExclusions`
- CLI: `aws ec2 describe-vpc-block-public-access-exclusions`
- boto3: `describe_vpc_block_public_access_exclusions` (client `ec2`)
- IAM actions: `ec2:DescribeVpcBlockPublicAccessExclusions`

Request (`DescribeVpcBlockPublicAccessExclusionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | Filters for the request:<br>- `resource-arn` - The Amazon Resource Name (ARN) of a exclusion.<br>- `internet-gateway-exclusion-mode` - The mode of a VPC BPA exclusion. Possible values: `allow-bidirectional \| allow-egress`.<br>- `state` - The state of VPC BPA. Possible values: `create-in-progress \| create-complete \| update-in-progress \| update-complete \| delete-in-progress \| deleted-complete \| disable-in-progress \| disable-complete`<br>- `tag` - The key/value combination of a tag assigned to the resource. Use the tag key in the filter name and the tag value as the filter value. For example, to find all resources that have a tag with the key `Owner` and the value `TeamA`, specify `tag:Owner` for the filter name and `TeamA` for the filter value.<br>- `tag-key` - The key of a tag assigned to the resource. Use this filter to find all resources assigned a tag with a specific key, regardless of the tag value.<br>- `tag-value`: The value of a tag assigned to the resource. Use this filter to find all resources assigned a tag with a specific value, regardless of the tag key. |
| `ExclusionIds` | list<string> | no |  | IDs of exclusions. |
| `NextToken` | string | no |  | The token returned from a previous paginated request. Pagination continues from the end of the items returned by the previous request. |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination). |

Response (`DescribeVpcBlockPublicAccessExclusionsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VpcBlockPublicAccessExclusions` | list<[VpcBlockPublicAccessExclusion](shapes-15.md#vpcblockpublicaccessexclusion)> |  | Details related to the exclusions. |
| `NextToken` | string |  | The token to include in another request to get the next page of items. This value is `null` when there are no more items to return. |

### `DescribeVpcBlockPublicAccessOptions`

- Describe VPC Block Public Access (BPA) options. VPC Block Public Access (BPA) enables you to block resources in VPCs and subnets that you own in a Region from reaching or being reached from the internet through internet gateways and egress-only internet gateways. To learn more about VPC BPA, see [Block public access to VPCs and subnets](https://docs.aws.amazon.com/vpc/latest/userguide/security-vpc-bpa.html) in the Amazon VPC User Guide.
- HTTP: `POST /` with `Action=DescribeVpcBlockPublicAccessOptions`
- CLI: `aws ec2 describe-vpc-block-public-access-options`
- boto3: `describe_vpc_block_public_access_options` (client `ec2`)
- IAM actions: `ec2:DescribeVpcBlockPublicAccessOptions`

Request (`DescribeVpcBlockPublicAccessOptionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DescribeVpcBlockPublicAccessOptionsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VpcBlockPublicAccessOptions` | [VpcBlockPublicAccessOptions](shapes-15.md#vpcblockpublicaccessoptions) |  | Details related to the options. |

### `DescribeVpcClassicLink`

- Note:<br>This action is deprecated.<br>Describes the ClassicLink status of the specified VPCs.
- HTTP: `POST /` with `Action=DescribeVpcClassicLink`
- CLI: `aws ec2 describe-vpc-classic-link`
- boto3: `describe_vpc_classic_link` (client `ec2`)
- IAM actions: `ec2:DescribeVpcClassicLink`

Request (`DescribeVpcClassicLinkRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `VpcIds` | list<string> | no |  | The VPCs for which you want to describe the ClassicLink status. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | The filters.<br>- `is-classic-link-enabled` - Whether the VPC is enabled for ClassicLink (`true` \| `false`).<br>- `tag` - The key/value combination of a tag assigned to the resource. Use the tag key in the filter name and the tag value as the filter value. For example, to find all resources that have a tag with the key `Owner` and the value `TeamA`, specify `tag:Owner` for the filter name and `TeamA` for the filter value.<br>- `tag-key` - The key of a tag assigned to the resource. Use this filter to find all resources assigned a tag with a specific key, regardless of the tag value. |

Response (`DescribeVpcClassicLinkResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Vpcs` | list<[VpcClassicLink](shapes-15.md#vpcclassiclink)> |  | The ClassicLink status of the VPCs. |

### `DescribeVpcClassicLinkDnsSupport`

- Note:<br>This action is deprecated.<br>Describes the ClassicLink DNS support status of one or more VPCs. If enabled, the DNS hostname of a linked EC2-Classic instance resolves to its private IP address when addressed from an instance in the VPC to which it's linked. Similarly, the DNS hostname of an instance in a VPC resolves to its private IP address when addressed from a linked EC2-Classic instance.
- HTTP: `POST /` with `Action=DescribeVpcClassicLinkDnsSupport`
- CLI: `aws ec2 describe-vpc-classic-link-dns-support`
- boto3: `describe_vpc_classic_link_dns_support` (client `ec2`)
- IAM actions: `ec2:DescribeVpcClassicLinkDnsSupport`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Vpcs`, pageSize `MaxResults`

Request (`DescribeVpcClassicLinkDnsSupportRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpcIds` | list<string> | no |  | The IDs of the VPCs. |
| `MaxResults` | integer | no | range 5..255 | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination). |
| `NextToken` | string | no | length 1..1024 | The token returned from a previous paginated request. Pagination continues from the end of the items returned by the previous request. |

Response (`DescribeVpcClassicLinkDnsSupportResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string | length 1..1024 | The token to include in another request to get the next page of items. This value is `null` when there are no more items to return. |
| `Vpcs` | list<[ClassicLinkDnsSupport](shapes-2.md#classiclinkdnssupport)> |  | Information about the ClassicLink DNS support status of the VPCs. |

### `DescribeVpcEncryptionControls`

- Describes one or more VPC Encryption Control configurations. VPC Encryption Control enables you to enforce encryption for all data in transit within and between VPCs to meet compliance requirements You can filter the results to return information about specific encryption controls or VPCs.<br>For more information, see [Enforce VPC encryption in transit](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-encryption-controls.html) in the Amazon VPC User Guide.
- HTTP: `POST /` with `Action=DescribeVpcEncryptionControls`
- CLI: `aws ec2 describe-vpc-encryption-controls`
- boto3: `describe_vpc_encryption_controls` (client `ec2`)
- IAM actions: `ec2:DescribeVpcEncryptionControls`

Request (`DescribeVpcEncryptionControlsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | The filters to apply to the request. |
| `VpcEncryptionControlIds` | list<string> | no |  | The IDs of the VPC Encryption Control configurations to describe. |
| `VpcIds` | list<string> | no |  | The IDs of the VPCs to describe encryption control configurations for. |
| `NextToken` | string | no |  | The token returned from a previous paginated request. Pagination continues from the end of the items returned by the previous request. |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination). |

Response (`DescribeVpcEncryptionControlsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VpcEncryptionControls` | list<[VpcEncryptionControl](shapes-15.md#vpcencryptioncontrol)> |  | Information about the VPC Encryption Control configurations. |
| `NextToken` | string |  | The token to include in another request to get the next page of items. This value is `null` when there are no more items to return. |

### `DescribeVpcEndpointAssociations`

- Describes the VPC resources, VPC endpoint services, Amazon Lattice services, or service networks associated with the VPC endpoint.
- HTTP: `POST /` with `Action=DescribeVpcEndpointAssociations`
- CLI: `aws ec2 describe-vpc-endpoint-associations`
- boto3: `describe_vpc_endpoint_associations` (client `ec2`)
- IAM actions: `ec2:DescribeVpcEndpointAssociations`

Request (`DescribeVpcEndpointAssociationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `VpcEndpointIds` | list<string> | no |  | The IDs of the VPC endpoints. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | The filters.<br>- `vpc-endpoint-id` - The ID of the VPC endpoint.<br>- `associated-resource-accessibility` - The association state. When the state is `accessible`, it returns `AVAILABLE`. When the state is `inaccessible`, it returns `PENDING` or `FAILED`.<br>- `association-id` - The ID of the VPC endpoint association.<br>- `associated-resource-id` - The ID of the associated resource configuration.<br>- `service-network-arn` - The Amazon Resource Name (ARN) of the associated service network. Only VPC endpoints of type service network will be returned.<br>- `resource-configuration-group-arn` - The Amazon Resource Name (ARN) of the resource configuration of type GROUP. |
| `MaxResults` | integer | no | range 1..100 | The maximum page size. |
| `NextToken` | string | no |  | The pagination token. |

Response (`DescribeVpcEndpointAssociationsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VpcEndpointAssociations` | list<[VpcEndpointAssociation](shapes-15.md#vpcendpointassociation)> |  | Details of the endpoint associations. |
| `NextToken` | string |  | The pagination token. |

### `DescribeVpcEndpointConnectionNotifications`

- Describes the connection notifications for VPC endpoints and VPC endpoint services.
- HTTP: `POST /` with `Action=DescribeVpcEndpointConnectionNotifications`
- CLI: `aws ec2 describe-vpc-endpoint-connection-notifications`
- boto3: `describe_vpc_endpoint_connection_notifications` (client `ec2`)
- IAM actions: `ec2:DescribeVpcEndpointConnectionNotifications`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ConnectionNotificationSet`, pageSize `MaxResults`

Request (`DescribeVpcEndpointConnectionNotificationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `ConnectionNotificationId` | string | no |  | The ID of the notification. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | The filters.<br>- `connection-notification-arn` - The ARN of the SNS topic for the notification.<br>- `connection-notification-id` - The ID of the notification.<br>- `connection-notification-state` - The state of the notification (`Enabled` \| `Disabled`).<br>- `connection-notification-type` - The type of notification (`Topic`).<br>- `service-id` - The ID of the endpoint service.<br>- `vpc-endpoint-id` - The ID of the VPC endpoint. |
| `MaxResults` | integer | no |  | The maximum number of results to return in a single call. To retrieve the remaining results, make another request with the returned `NextToken` value. |
| `NextToken` | string | no |  | The token to request the next page of results. |

Response (`DescribeVpcEndpointConnectionNotificationsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ConnectionNotificationSet` | list<[ConnectionNotification](shapes-2.md#connectionnotification)> |  | The notifications. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `DescribeVpcEndpointConnections`

- Describes the VPC endpoint connections to your VPC endpoint services, including any endpoints that are pending your acceptance.
- HTTP: `POST /` with `Action=DescribeVpcEndpointConnections`
- CLI: `aws ec2 describe-vpc-endpoint-connections`
- boto3: `describe_vpc_endpoint_connections` (client `ec2`)
- IAM actions: `ec2:DescribeVpcEndpointConnections`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `VpcEndpointConnections`, pageSize `MaxResults`

Request (`DescribeVpcEndpointConnectionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | The filters.<br>- `ip-address-type` - The IP address type (`ipv4` \| `ipv6`).<br>- `service-id` - The ID of the service.<br>- `transit-gateway-attachment-id` - The ID of the transit gateway attachment.<br>- `vpc-endpoint-owner` - The ID of the Amazon Web Services account ID that owns the endpoint.<br>- `vpc-endpoint-region` - The Region of the endpoint or `cross-region` to find endpoints for other Regions.<br>- `vpc-endpoint-state` - The state of the endpoint (`pendingAcceptance` \| `pending` \| `available` \| `deleting` \| `deleted` \| `rejected` \| `failed`).<br>- `vpc-endpoint-id` - The ID of the endpoint. |
| `MaxResults` | integer | no |  | The maximum number of results to return for the request in a single page. The remaining results of the initial request can be seen by sending another request with the returned `NextToken` value. This value can be between 5 and 1,000; if `MaxResults` is given a value larger than 1,000, only 1,000 results are returned. |
| `NextToken` | string | no |  | The token to retrieve the next page of results. |

Response (`DescribeVpcEndpointConnectionsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VpcEndpointConnections` | list<[VpcEndpointConnection](shapes-15.md#vpcendpointconnection)> |  | Information about the VPC endpoint connections. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `DescribeVpcEndpointServiceConfigurations`

- Describes the VPC endpoint service configurations in your account (your services).
- HTTP: `POST /` with `Action=DescribeVpcEndpointServiceConfigurations`
- CLI: `aws ec2 describe-vpc-endpoint-service-configurations`
- boto3: `describe_vpc_endpoint_service_configurations` (client `ec2`)
- IAM actions: `ec2:DescribeVpcEndpointServiceConfigurations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ServiceConfigurations`, pageSize `MaxResults`

Request (`DescribeVpcEndpointServiceConfigurationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `ServiceIds` | list<string> | no |  | The IDs of the endpoint services. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | The filters.<br>- `service-name` - The name of the service.<br>- `service-id` - The ID of the service.<br>- `service-state` - The state of the service (`Pending` \| `Available` \| `Deleting` \| `Deleted` \| `Failed`).<br>- `supported-ip-address-types` - The IP address type (`ipv4` \| `ipv6`).<br>- `tag`:\<key> - The key/value combination of a tag assigned to the resource. Use the tag key in the filter name and the tag value as the filter value. For example, to find all resources that have a tag with the key `Owner` and the value `TeamA`, specify `tag:Owner` for the filter name and `TeamA` for the filter value.<br>- `tag-key` - The key of a tag assigned to the resource. Use this filter to find all resources assigned a tag with a specific key, regardless of the tag value. |
| `MaxResults` | integer | no |  | The maximum number of results to return for the request in a single page. The remaining results of the initial request can be seen by sending another request with the returned `NextToken` value. This value can be between 5 and 1,000; if `MaxResults` is given a value larger than 1,000, only 1,000 results are returned. |
| `NextToken` | string | no |  | The token to retrieve the next page of results. |

Response (`DescribeVpcEndpointServiceConfigurationsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ServiceConfigurations` | list<[ServiceConfiguration](shapes-11.md#serviceconfiguration)> |  | Information about the services. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `DescribeVpcEndpointServicePermissions`

- Describes the principals (service consumers) that are permitted to discover your VPC endpoint service. Principal ARNs with path components aren't supported.
- HTTP: `POST /` with `Action=DescribeVpcEndpointServicePermissions`
- CLI: `aws ec2 describe-vpc-endpoint-service-permissions`
- boto3: `describe_vpc_endpoint_service_permissions` (client `ec2`)
- IAM actions: `ec2:DescribeVpcEndpointServicePermissions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `AllowedPrincipals`, pageSize `MaxResults`

Request (`DescribeVpcEndpointServicePermissionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `ServiceId` | string | yes |  | The ID of the service. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | The filters.<br>- `permission-type` - The permission type (`vpc-endpoint` \| `transit-gateway-attachment`).<br>- `principal` - The ARN of the principal.<br>- `principal-type` - The principal type (`All` \| `Service` \| `OrganizationUnit` \| `Account` \| `User` \| `Role`). |
| `MaxResults` | integer | no |  | The maximum number of results to return for the request in a single page. The remaining results of the initial request can be seen by sending another request with the returned `NextToken` value. This value can be between 5 and 1,000; if `MaxResults` is given a value larger than 1,000, only 1,000 results are returned. |
| `NextToken` | string | no |  | The token to retrieve the next page of results. |

Response (`DescribeVpcEndpointServicePermissionsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AllowedPrincipals` | list<[AllowedPrincipal](shapes-10.md#allowedprincipal)> |  | Information about the allowed principals. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `DescribeVpcEndpointServices`

- Describes available services to which you can create a VPC endpoint.<br>When the service provider and the consumer have different accounts in multiple Availability Zones, and the consumer views the VPC endpoint service information, the response only includes the common Availability Zones. For example, when the service provider account uses `us-east-1a` and `us-east-1c` and the consumer uses `us-east-1a` and `us-east-1b`, the response includes the VPC endpoint services in the common Availability Zone, `us-east-1a`.
- HTTP: `POST /` with `Action=DescribeVpcEndpointServices`
- CLI: `aws ec2 describe-vpc-endpoint-services`
- boto3: `describe_vpc_endpoint_services` (client `ec2`)
- IAM actions: `ec2:DescribeVpcEndpointServices`

Request (`DescribeVpcEndpointServicesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `ServiceNames` | list<string> | no |  | The service names. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | The filters.<br>- `owner` - The ID or alias of the Amazon Web Services account that owns the service.<br>- `service-name` - The name of the service.<br>- `service-region` - The Region of the service.<br>- `service-type` - The type of service (`Interface` \| `Gateway` \| `GatewayLoadBalancer`).<br>- `supported-ip-address-types` - The IP address type (`ipv4` \| `ipv6`).<br>- `tag`:\<key> - The key/value combination of a tag assigned to the resource. Use the tag key in the filter name and the tag value as the filter value. For example, to find all resources that have a tag with the key `Owner` and the value `TeamA`, specify `tag:Owner` for the filter name and `TeamA` for the filter value.<br>- `tag-key` - The key of a tag assigned to the resource. Use this filter to find all resources assigned a tag with a specific key, regardless of the tag value. |
| `MaxResults` | integer | no |  | The maximum number of items to return for this request. The request returns a token that you can specify in a subsequent call to get the next set of results.<br>Constraint: If the value is greater than 1,000, we return only 1,000 items. |
| `NextToken` | string | no |  | The token for the next set of items to return. (You received this token from a prior call.) |
| `ServiceRegions` | list<string> | no |  | The service Regions. |

Response (`DescribeVpcEndpointServicesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ServiceNames` | list<string> |  | The supported services. |
| `ServiceDetails` | list<[ServiceDetail](shapes-11.md#servicedetail)> |  | Information about the service. |
| `NextToken` | string |  | The token to use when requesting the next set of items. If there are no additional items to return, the string is empty. |

### `DescribeVpcEndpoints`

- Describes your VPC endpoints. The default is to describe all your VPC endpoints. Alternatively, you can specify specific VPC endpoint IDs or filter the results to include only the VPC endpoints that match specific criteria.
- HTTP: `POST /` with `Action=DescribeVpcEndpoints`
- CLI: `aws ec2 describe-vpc-endpoints`
- boto3: `describe_vpc_endpoints` (client `ec2`)
- IAM actions: `ec2:DescribeVpcEndpoints`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `VpcEndpoints`, pageSize `MaxResults`

Request (`DescribeVpcEndpointsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `VpcEndpointIds` | list<string> | no |  | The IDs of the VPC endpoints. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | The filters.<br>- `ip-address-type` - The IP address type (`ipv4` \| `ipv6`).<br>- `service-name` - The name of the service.<br>- `service-region` - The Region of the service.<br>- `tag`:\<key> - The key/value combination of a tag assigned to the resource. Use the tag key in the filter name and the tag value as the filter value. For example, to find all resources that have a tag with the key `Owner` and the value `TeamA`, specify `tag:Owner` for the filter name and `TeamA` for the filter value.<br>- `tag-key` - The key of a tag assigned to the resource. Use this filter to find all resources assigned a tag with a specific key, regardless of the tag value.<br>- `vpc-id` - The ID of the VPC in which the endpoint resides.<br>- `vpc-endpoint-id` - The ID of the endpoint.<br>- `vpc-endpoint-state` - The state of the endpoint (`pendingAcceptance` \| `pending` \| `available` \| `deleting` \| `deleted` \| `rejected` \| `failed`).<br>- `vpc-endpoint-type` - The type of VPC endpoint (`Interface` \| `Gateway` \| `GatewayLoadBalancer` \| `Resource` \| `ServiceNetwork` \| `Tunnel`). |
| `MaxResults` | integer | no |  | The maximum number of items to return for this request. The request returns a token that you can specify in a subsequent call to get the next set of results.<br>Constraint: If the value is greater than 1,000, we return only 1,000 items. |
| `NextToken` | string | no |  | The token for the next set of items to return. (You received this token from a prior call.) |

Response (`DescribeVpcEndpointsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VpcEndpoints` | list<[VpcEndpoint](shapes-15.md#vpcendpoint)> |  | Information about the VPC endpoints. |
| `NextToken` | string |  | The token to use when requesting the next set of items. If there are no additional items to return, the string is empty. |

### `DescribeVpcPeeringConnections`

- Describes your VPC peering connections. The default is to describe all your VPC peering connections. Alternatively, you can specify specific VPC peering connection IDs or filter the results to include only the VPC peering connections that match specific criteria.
- HTTP: `POST /` with `Action=DescribeVpcPeeringConnections`
- CLI: `aws ec2 describe-vpc-peering-connections`
- boto3: `describe_vpc_peering_connections` (client `ec2`)
- IAM actions: `ec2:DescribeVpcPeeringConnections`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `VpcPeeringConnections`, pageSize `MaxResults`

Request (`DescribeVpcPeeringConnectionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no |  | The token returned from a previous paginated request. Pagination continues from the end of the items returned by the previous request. |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination). |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `VpcPeeringConnectionIds` | list<string> | no |  | The IDs of the VPC peering connections.<br>Default: Describes all your VPC peering connections. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | The filters.<br>- `accepter-vpc-info.cidr-block` - The IPv4 CIDR block of the accepter VPC.<br>- `accepter-vpc-info.owner-id` - The ID of the Amazon Web Services account that owns the accepter VPC.<br>- `accepter-vpc-info.vpc-id` - The ID of the accepter VPC.<br>- `expiration-time` - The expiration date and time for the VPC peering connection.<br>- `requester-vpc-info.cidr-block` - The IPv4 CIDR block of the requester's VPC.<br>- `requester-vpc-info.owner-id` - The ID of the Amazon Web Services account that owns the requester VPC.<br>- `requester-vpc-info.vpc-id` - The ID of the requester VPC.<br>- `status-code` - The status of the VPC peering connection (`pending-acceptance` \| `failed` \| `expired` \| `provisioning` \| `active` \| `deleting` \| `deleted` \| `rejected`).<br>- `status-message` - A message that provides more information about the status of the VPC peering connection, if applicable.<br>- `tag` - The key/value combination of a tag assigned to the resource. Use the tag key in the filter name and the tag value as the filter value. For example, to find all resources that have a tag with the key `Owner` and the value `TeamA`, specify `tag:Owner` for the filter name and `TeamA` for the filter value.<br>- `tag-key` - The key of a tag assigned to the resource. Use this filter to find all resources assigned a tag with a specific key, regardless of the tag value.<br>- `vpc-peering-connection-id` - The ID of the VPC peering connection. |

Response (`DescribeVpcPeeringConnectionsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VpcPeeringConnections` | list<[VpcPeeringConnection](shapes-15.md#vpcpeeringconnection)> |  | Information about the VPC peering connections. |
| `NextToken` | string |  | The token to include in another request to get the next page of items. This value is `null` when there are no more items to return. |

### `DescribeVpcs`

- Describes your VPCs. The default is to describe all your VPCs. Alternatively, you can specify specific VPC IDs or filter the results to include only the VPCs that match specific criteria.
- HTTP: `POST /` with `Action=DescribeVpcs`
- CLI: `aws ec2 describe-vpcs`
- boto3: `describe_vpcs` (client `ec2`)
- IAM actions: `ec2:DescribeVpcs`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Vpcs`, pageSize `MaxResults`

Request (`DescribeVpcsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | The filters.<br>- `cidr` - The primary IPv4 CIDR block of the VPC. The CIDR block you specify must exactly match the VPC's CIDR block for information to be returned for the VPC. Must contain the slash followed by one or two digits (for example, `/28`).<br>- `cidr-block-association.cidr-block` - An IPv4 CIDR block associated with the VPC.<br>- `cidr-block-association.association-id` - The association ID for an IPv4 CIDR block associated with the VPC.<br>- `cidr-block-association.state` - The state of an IPv4 CIDR block associated with the VPC.<br>- `dhcp-options-id` - The ID of a set of DHCP options.<br>- `ipv6-cidr-block-association.ipv6-cidr-block` - An IPv6 CIDR block associated with the VPC.<br>- `ipv6-cidr-block-association.ipv6-pool` - The ID of the IPv6 address pool from which the IPv6 CIDR block is allocated.<br>- `ipv6-cidr-block-association.association-id` - The association ID for an IPv6 CIDR block associated with the VPC.<br>- `ipv6-cidr-block-association.state` - The state of an IPv6 CIDR block associated with the VPC.<br>- `is-default` - Indicates whether the VPC is the default VPC.<br>- `owner-id` - The ID of the Amazon Web Services account that owns the VPC.<br>- `state` - The state of the VPC (`pending` \| `available`).<br>- `tag` - The key/value combination of a tag assigned to the resource. Use the tag key in the filter name and the tag value as the filter value. For example, to find all resources that have a tag with the key `Owner` and the value `TeamA`, specify `tag:Owner` for the filter name and `TeamA` for the filter value.<br>- `tag-key` - The key of a tag assigned to the resource. Use this filter to find all resources assigned a tag with a specific key, regardless of the tag value.<br>- `vpc-id` - The ID of the VPC. |
| `VpcIds` | list<string> | no |  | The IDs of the VPCs. |
| `NextToken` | string | no |  | The token returned from a previous paginated request. Pagination continues from the end of the items returned by the previous request. |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination). |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DescribeVpcsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | The token to include in another request to get the next page of items. This value is `null` when there are no more items to return. |
| `Vpcs` | list<[Vpc](shapes-15.md#vpc)> |  | Information about the VPCs. |

Example from the model (`smithy.api#examples` of `DescribeVpcs`, lines 61824-61850 of the model file, verbatim): To describe a VPC

```json
          {
            "title": "To describe a VPC",
            "documentation": "This example describes the specified VPC.",
            "input": {
              "VpcIds": [
                "vpc-a01106c2"
              ]
            },
            "output": {
              "Vpcs": [
                {
                  "VpcId": "vpc-a01106c2",
                  "InstanceTenancy": "default",
                  "Tags": [
                    {
                      "Value": "MyVPC",
                      "Key": "Name"
                    }
                  ],
                  "State": "available",
                  "DhcpOptionsId": "dopt-7a8b9c2d",
                  "CidrBlock": "10.0.0.0/16",
                  "IsDefault": false
                }
              ]
            }
          }
```

### `DescribeVpnConcentrators`

- Describes one or more of your VPN concentrators.
- HTTP: `POST /` with `Action=DescribeVpnConcentrators`
- CLI: `aws ec2 describe-vpn-concentrators`
- boto3: `describe_vpn_concentrators` (client `ec2`)
- IAM actions: `ec2:DescribeVpnConcentrators`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `VpnConcentrators`, pageSize `MaxResults`

Request (`DescribeVpnConcentratorsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpnConcentratorIds` | list<string> | no |  | One or more VPN concentrator IDs. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters to limit the results. |
| `MaxResults` | integer | no | range 200..1000 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `NextToken` | string | no |  | The token for the next page of results. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DescribeVpnConcentratorsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VpnConcentrators` | list<[VpnConcentrator](shapes-15.md#vpnconcentrator)> |  | Information about the VPN concentrators. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `DescribeVpnConnections`

- Describes one or more of your VPN connections.<br>For more information, see [Amazon Web Services Site-to-Site VPN](https://docs.aws.amazon.com/vpn/latest/s2svpn/VPC_VPN.html) in the Amazon Web Services Site-to-Site VPN User Guide.
- HTTP: `POST /` with `Action=DescribeVpnConnections`
- CLI: `aws ec2 describe-vpn-connections`
- boto3: `describe_vpn_connections` (client `ec2`)
- IAM actions: `ec2:DescribeVpnConnections`

Request (`DescribeVpnConnectionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters.<br>- `customer-gateway-configuration` - The configuration information for the customer gateway.<br>- `customer-gateway-id` - The ID of a customer gateway associated with the VPN connection.<br>- `state` - The state of the VPN connection (`pending` \| `available` \| `deleting` \| `deleted`).<br>- `option.static-routes-only` - Indicates whether the connection has static routes only. Used for devices that do not support Border Gateway Protocol (BGP).<br>- `route.destination-cidr-block` - The destination CIDR block. This corresponds to the subnet used in a customer data center.<br>- `bgp-asn` - The BGP Autonomous System Number (ASN) associated with a BGP device.<br>- `tag`:\<key> - The key/value combination of a tag assigned to the resource. Use the tag key in the filter name and the tag value as the filter value. For example, to find all resources that have a tag with the key `Owner` and the value `TeamA`, specify `tag:Owner` for the filter name and `TeamA` for the filter value.<br>- `tag-key` - The key of a tag assigned to the resource. Use this filter to find all resources assigned a tag with a specific key, regardless of the tag value.<br>- `type` - The type of VPN connection. Currently the only supported type is `ipsec.1`.<br>- `vpn-connection-id` - The ID of the VPN connection.<br>- `vpn-gateway-id` - The ID of a virtual private gateway associated with the VPN connection.<br>- `transit-gateway-id` - The ID of a transit gateway associated with the VPN connection. |
| `VpnConnectionIds` | list<string> | no |  | One or more VPN connection IDs.<br>Default: Describes your VPN connections. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DescribeVpnConnectionsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VpnConnections` | list<[VpnConnection](shapes-15.md#vpnconnection)> |  | Information about one or more VPN connections. |

### `DescribeVpnGateways`

- Describes one or more of your virtual private gateways.<br>For more information, see [Amazon Web Services Site-to-Site VPN](https://docs.aws.amazon.com/vpn/latest/s2svpn/VPC_VPN.html) in the Amazon Web Services Site-to-Site VPN User Guide.
- HTTP: `POST /` with `Action=DescribeVpnGateways`
- CLI: `aws ec2 describe-vpn-gateways`
- boto3: `describe_vpn_gateways` (client `ec2`)
- IAM actions: `ec2:DescribeVpnGateways`

Request (`DescribeVpnGatewaysRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters.<br>- `amazon-side-asn` - The Autonomous System Number (ASN) for the Amazon side of the gateway.<br>- `attachment.state` - The current state of the attachment between the gateway and the VPC (`attaching` \| `attached` \| `detaching` \| `detached`).<br>- `attachment.vpc-id` - The ID of an attached VPC.<br>- `availability-zone` - The Availability Zone for the virtual private gateway (if applicable).<br>- `state` - The state of the virtual private gateway (`pending` \| `available` \| `deleting` \| `deleted`).<br>- `tag`:\<key> - The key/value combination of a tag assigned to the resource. Use the tag key in the filter name and the tag value as the filter value. For example, to find all resources that have a tag with the key `Owner` and the value `TeamA`, specify `tag:Owner` for the filter name and `TeamA` for the filter value.<br>- `tag-key` - The key of a tag assigned to the resource. Use this filter to find all resources assigned a tag with a specific key, regardless of the tag value.<br>- `type` - The type of virtual private gateway. Currently the only supported type is `ipsec.1`.<br>- `vpn-gateway-id` - The ID of the virtual private gateway. |
| `VpnGatewayIds` | list<string> | no |  | One or more virtual private gateway IDs.<br>Default: Describes all your virtual private gateways. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DescribeVpnGatewaysResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VpnGateways` | list<[VpnGateway](shapes-15.md#vpngateway)> |  | Information about one or more virtual private gateways. |

### `DetachClassicLinkVpc`

- Note:<br>This action is deprecated.<br>Unlinks (detaches) a linked EC2-Classic instance from a VPC. After the instance has been unlinked, the VPC security groups are no longer associated with it. An instance is automatically unlinked from a VPC when it's stopped.
- HTTP: `POST /` with `Action=DetachClassicLinkVpc`
- CLI: `aws ec2 detach-classic-link-vpc`
- boto3: `detach_classic_link_vpc` (client `ec2`)
- IAM actions: `ec2:DetachClassicLinkVpc`

Request (`DetachClassicLinkVpcRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `InstanceId` | string | yes |  | The ID of the instance to unlink from the VPC. |
| `VpcId` | string | yes |  | The ID of the VPC to which the instance is linked. |

Response (`DetachClassicLinkVpcResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Return` | boolean |  | Returns `true` if the request succeeds; otherwise, it returns an error. |

### `DetachImageWatermark`

- Removes a watermark from the specified AMI. This is an idempotent operation. It succeeds even if the watermark does not exist on the image.<br>Removing a watermark from an image does not affect derivative images that already carry the watermark.<br>Only the AMI owner can detach watermarks.
- HTTP: `POST /` with `Action=DetachImageWatermark`
- CLI: `aws ec2 detach-image-watermark`
- boto3: `detach_image_watermark` (client `ec2`)
- IAM actions: `ec2:DetachImageWatermark`

Request (`DetachImageWatermarkRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ImageId` | string | yes |  | The ID of the AMI. |
| `WatermarkKey` | string | yes |  | The watermark key to remove, in `accountId:watermarkName` format (for example, `123456789012:approvedAmi`). |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DetachImageWatermarkResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Return` | boolean |  | Returns `true` if the request succeeds; otherwise, it returns an error. |

### `DetachInternetGateway`

- Detaches an internet gateway from a VPC, disabling connectivity between the internet and the VPC. The VPC must not contain any running instances with Elastic IP addresses or public IPv4 addresses.
- HTTP: `POST /` with `Action=DetachInternetGateway`
- CLI: `aws ec2 detach-internet-gateway`
- boto3: `detach_internet_gateway` (client `ec2`)
- IAM actions: `ec2:DetachInternetGateway`

Request (`DetachInternetGatewayRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `InternetGatewayId` | string | yes |  | The ID of the internet gateway. |
| `VpcId` | string | yes |  | The ID of the VPC. |

Response: none

Example from the model (`smithy.api#examples` of `DetachInternetGateway`, lines 62444-62451 of the model file, verbatim): To detach an Internet gateway from a VPC

```json
          {
            "title": "To detach an Internet gateway from a VPC",
            "documentation": "This example detaches the specified Internet gateway from the specified VPC.",
            "input": {
              "InternetGatewayId": "igw-c0a643a9",
              "VpcId": "vpc-a01106c2"
            }
          }
```

### `DetachNetworkInterface`

- Detaches a network interface from an instance.
- HTTP: `POST /` with `Action=DetachNetworkInterface`
- CLI: `aws ec2 detach-network-interface`
- boto3: `detach_network_interface` (client `ec2`)
- IAM actions: `ec2:DetachNetworkInterface`

Request (`DetachNetworkInterfaceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `AttachmentId` | string | yes |  | The ID of the attachment. |
| `Force` | boolean | no |  | Specifies whether to force a detachment.<br>Note:<br>- Use the `Force` parameter only as a last resort to detach a network interface from a failed instance.<br>- If you use the `Force` parameter to detach a network interface, you might not be able to attach a different network interface to the same index on the instance without first stopping and starting the instance.<br>- If you force the detachment of a network interface, the [instance metadata](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-instance-metadata.html) might not get updated. This means that the attributes associated with the detached network interface might still be visible. The instance metadata will get updated when you stop and start the instance. |

Response: none

Example from the model (`smithy.api#examples` of `DetachNetworkInterface`, lines 62502-62508 of the model file, verbatim): To detach a network interface from an instance

```json
          {
            "title": "To detach a network interface from an instance",
            "documentation": "This example detaches the specified network interface from its attached instance.",
            "input": {
              "AttachmentId": "eni-attach-66c4350a"
            }
          }
```

### `DetachVerifiedAccessTrustProvider`

- Detaches the specified Amazon Web Services Verified Access trust provider from the specified Amazon Web Services Verified Access instance.
- HTTP: `POST /` with `Action=DetachVerifiedAccessTrustProvider`
- CLI: `aws ec2 detach-verified-access-trust-provider`
- boto3: `detach_verified_access_trust_provider` (client `ec2`)
- IAM actions: `ec2:DetachVerifiedAccessTrustProvider`

Request (`DetachVerifiedAccessTrustProviderRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VerifiedAccessInstanceId` | string | yes |  | The ID of the Verified Access instance. |
| `VerifiedAccessTrustProviderId` | string | yes |  | The ID of the Verified Access trust provider. |
| `ClientToken` | string | no |  | A unique, case-sensitive token that you provide to ensure idempotency of your modification request. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html). |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DetachVerifiedAccessTrustProviderResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VerifiedAccessTrustProvider` | [VerifiedAccessTrustProvider](shapes-13.md#verifiedaccesstrustprovider) |  | Details about the Verified Access trust provider. |
| `VerifiedAccessInstance` | [VerifiedAccessInstance](shapes-13.md#verifiedaccessinstance) |  | Details about the Verified Access instance. |

### `DetachVolume`

- Detaches an EBS volume from an instance. Make sure to unmount any file systems on the device within your operating system before detaching the volume. Failure to do so can result in the volume becoming stuck in the `busy` state while detaching. If this happens, detachment can be delayed indefinitely until you unmount the volume, force detachment, reboot the instance, or all three. If an EBS volume is the root device of an instance, it can't be detached while the instance is running. To detach the root volume, stop the instance first.<br>When a volume with an Amazon Web Services Marketplace product code is detached from an instance, the product code is no longer associated with the instance.<br>You can't detach or force detach volumes that are attached to Amazon Web Services-managed resources. Attempting to do this results in the `UnsupportedOperationException` exception.<br>For more information, see [Detach an Amazon EBS volume](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-detaching-volume.html) in the Amazon EBS User Guide.
- HTTP: `POST /` with `Action=DetachVolume`
- CLI: `aws ec2 detach-volume`
- boto3: `detach_volume` (client `ec2`)
- IAM actions: `ec2:DetachVolume`

Request (`DetachVolumeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Device` | string | no |  | The device name. |
| `Force` | boolean | no |  | Forces detachment if the previous detachment attempt did not occur cleanly (for example, logging into an instance, unmounting the volume, and detaching normally). This option can lead to data loss or a corrupted file system. Use this option only as a last resort to detach a volume from a failed instance. The instance won't have an opportunity to flush file system caches or file system metadata. If you use this option, you must perform file system check and repair procedures. |
| `InstanceId` | string | no |  | The ID of the instance. If you are detaching a Multi-Attach enabled volume, you must specify an instance ID. |
| `VolumeId` | string | yes |  | The ID of the volume. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`VolumeAttachment`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DeleteOnTermination` | boolean |  | Indicates whether the EBS volume is deleted on instance termination. |
| `AssociatedResource` | string |  | The ARN of the Amazon Web Services-managed resource to which the volume is attached. |
| `InstanceOwningService` | string |  | The service principal of the Amazon Web Services service that owns the underlying resource to which the volume is attached.<br>This parameter is returned only for volumes that are attached to Amazon Web Services-managed resources. |
| `EbsCardIndex` | integer |  | The index of the EBS card. Some instance types support multiple EBS cards. The default EBS card index is 0. |
| `VolumeId` | string |  | The ID of the volume. |
| `InstanceId` | string |  | The ID of the instance.<br>If the volume is attached to an Amazon Web Services-managed resource, this parameter returns `null`. |
| `Device` | string |  | The device name.<br>If the volume is attached to an Amazon Web Services-managed resource, this parameter returns `null`. |
| `State` | [VolumeAttachmentState](shapes-14.md#volumeattachmentstate) |  | The attachment state of the volume. |
| `AttachTime` | timestamp |  | The time stamp when the attachment initiated. |

Example from the model (`smithy.api#examples` of `DetachVolume`, lines 62631-62644 of the model file, verbatim): To detach a volume from an instance

```json
          {
            "title": "To detach a volume from an instance",
            "documentation": "This example detaches the volume (``vol-049df61146c4d7901``) from the instance it is attached to.",
            "input": {
              "VolumeId": "vol-1234567890abcdef0"
            },
            "output": {
              "AttachTime": "2014-02-27T19:23:06.000Z",
              "InstanceId": "i-1234567890abcdef0",
              "VolumeId": "vol-049df61146c4d7901",
              "State": "detaching",
              "Device": "/dev/sdb"
            }
          }
```

### `DetachVpnGateway`

- Detaches a virtual private gateway from a VPC. You do this if you're planning to turn off the VPC and not use it anymore. You can confirm a virtual private gateway has been completely detached from a VPC by describing the virtual private gateway (any attachments to the virtual private gateway are also described).<br>You must wait for the attachment's state to switch to `detached` before you can delete the VPC or attach a different VPC to the virtual private gateway.
- HTTP: `POST /` with `Action=DetachVpnGateway`
- CLI: `aws ec2 detach-vpn-gateway`
- boto3: `detach_vpn_gateway` (client `ec2`)
- IAM actions: `ec2:DetachVpnGateway`

Request (`DetachVpnGatewayRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpcId` | string | yes |  | The ID of the VPC. |
| `VpnGatewayId` | string | yes |  | The ID of the virtual private gateway. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response: none

### `DisableAddressTransfer`

- Disables Elastic IP address transfer. For more information, see [Transfer Elastic IP addresses](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-eips.html#transfer-EIPs-intro) in the Amazon VPC User Guide.
- HTTP: `POST /` with `Action=DisableAddressTransfer`
- CLI: `aws ec2 disable-address-transfer`
- boto3: `disable_address_transfer` (client `ec2`)
- IAM actions: `ec2:DisableAddressTransfer`

Request (`DisableAddressTransferRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AllocationId` | string | yes |  | The allocation ID of an Elastic IP address. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DisableAddressTransferResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AddressTransfer` | [AddressTransfer](shapes-1.md#addresstransfer) |  | An Elastic IP address transfer. |

### `DisableAllowedImagesSettings`

- Disables Allowed AMIs for your account in the specified Amazon Web Services Region. When set to `disabled`, the image criteria in your Allowed AMIs settings do not apply, and no restrictions are placed on AMI discoverability or usage. Users in your account can launch instances using any public AMI or AMI shared with your account.<br>Note:<br>The Allowed AMIs feature does not restrict the AMIs owned by your account. Regardless of the criteria you set, the AMIs created by your account will always be discoverable and usable by users in your account.<br>For more information, see [Control the discovery and use of AMIs in Amazon EC2 with Allowed AMIs](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-allowed-amis.html) in Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=DisableAllowedImagesSettings`
- CLI: `aws ec2 disable-allowed-images-settings`
- boto3: `disable_allowed_images_settings` (client `ec2`)
- IAM actions: `ec2:DisableAllowedImagesSettings`

Request (`DisableAllowedImagesSettingsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DisableAllowedImagesSettingsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AllowedImagesSettingsState` | [AllowedImagesSettingsDisabledState](shapes-1.md#allowedimagessettingsdisabledstate) |  | Returns `disabled` if the request succeeds; otherwise, it returns an error. |

### `DisableApplicationStatusCheckSuppression`

- Disables suppression of application status checks for the specified instances. After suppression is disabled, health check results resume affecting the instance-level application status. You can specify a maximum of 100 instance IDs for each request.
- HTTP: `POST /` with `Action=DisableApplicationStatusCheckSuppression`
- CLI: `aws ec2 disable-application-status-check-suppression`
- boto3: `disable_application_status_check_suppression` (client `ec2`)
- IAM actions: `ec2:DisableApplicationStatusCheckSuppression`

Request (`DisableApplicationStatusCheckSuppressionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceIds` | list<string> | no |  | The IDs of the instances for which to disable application status check suppression. |
| `ClientToken` | string | no |  | A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one time. If you retry a request with the same token, the service ignores the request but does not return an error. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html). |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the operation, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DisableApplicationStatusCheckSuppressionResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SuccessfulResults` | list<[SuccessfulSuppressionResponseObject](shapes-10.md#successfulsuppressionresponseobject)> |  | The instances for which suppression was successfully disabled. |
| `UnsuccessfulResults` | list<[UnsuccessfulSuppressionResponseObject](shapes-13.md#unsuccessfulsuppressionresponseobject)> |  | The instances for which suppression failed to be disabled. |

Example from the model (`smithy.api#examples` of `DisableApplicationStatusCheckSuppression`, lines 63108-63124 of the model file, verbatim): To disable application status check suppression

```json
          {
            "title": "To disable application status check suppression",
            "documentation": "This example disables application status check suppression for the specified instance, resuming normal status reporting.",
            "input": {
              "InstanceIds": [
                "i-0123456789abcdef0"
              ]
            },
            "output": {
              "SuccessfulResults": [
                {
                  "InstanceId": "i-0123456789abcdef0"
                }
              ],
              "UnsuccessfulResults": []
            }
          }
```

### `DisableAwsNetworkPerformanceMetricSubscription`

- Disables Infrastructure Performance metric subscriptions.
- HTTP: `POST /` with `Action=DisableAwsNetworkPerformanceMetricSubscription`
- CLI: `aws ec2 disable-aws-network-performance-metric-subscription`
- boto3: `disable_aws_network_performance_metric_subscription` (client `ec2`)
- IAM actions: `ec2:DisableAwsNetworkPerformanceMetricSubscription`

Request (`DisableAwsNetworkPerformanceMetricSubscriptionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Source` | string | no |  | The source Region or Availability Zone that the metric subscription is disabled for. For example, `us-east-1`. |
| `Destination` | string | no |  | The target Region or Availability Zone that the metric subscription is disabled for. For example, `eu-north-1`. |
| `Metric` | [MetricType](shapes-7.md#metrictype) | no |  | The metric used for the disabled subscription. |
| `Statistic` | [StatisticType](shapes-10.md#statistictype) | no |  | The statistic used for the disabled subscription. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DisableAwsNetworkPerformanceMetricSubscriptionResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Output` | boolean |  | Indicates whether the unsubscribe action was successful. |

### `DisableCapacityManager`

- Disables EC2 Capacity Manager for your account. This stops data ingestion and removes access to capacity analytics and optimization recommendations. Previously collected data is retained but no new data will be processed.
- HTTP: `POST /` with `Action=DisableCapacityManager`
- CLI: `aws ec2 disable-capacity-manager`
- boto3: `disable_capacity_manager` (client `ec2`)
- IAM actions: `ec2:DisableCapacityManager`

Request (`DisableCapacityManagerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `ClientToken` | string | no |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |

Response (`DisableCapacityManagerResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CapacityManagerStatus` | [CapacityManagerStatus](shapes-1.md#capacitymanagerstatus) |  | The current status of Capacity Manager after the disable operation. |
| `OrganizationsAccess` | boolean |  | Indicates whether Organizations access is enabled. This will be `false` after disabling Capacity Manager. |

### `DisableEbsEncryptionByDefault`

- Disables EBS encryption by default for your account in the current Region.<br>After you disable encryption by default, you can still create encrypted volumes by enabling encryption when you create each volume.<br>Disabling encryption by default does not change the encryption status of your existing volumes.<br>For more information, see [Amazon EBS encryption](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-encryption.html) in the Amazon EBS User Guide.
- HTTP: `POST /` with `Action=DisableEbsEncryptionByDefault`
- CLI: `aws ec2 disable-ebs-encryption-by-default`
- boto3: `disable_ebs_encryption_by_default` (client `ec2`)
- IAM actions: `ec2:DisableEbsEncryptionByDefault`

Request (`DisableEbsEncryptionByDefaultRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DisableEbsEncryptionByDefaultResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EbsEncryptionByDefault` | boolean |  | The updated status of encryption by default. |

### `DisableFastLaunch`

- Discontinue Windows fast launch for a Windows AMI, and clean up existing pre-provisioned snapshots. After you disable Windows fast launch, the AMI uses the standard launch process for each new instance. Amazon EC2 must remove all pre-provisioned snapshots before you can enable Windows fast launch again.<br>Note:<br>You can only change these settings for Windows AMIs that you own or that have been shared with you.
- HTTP: `POST /` with `Action=DisableFastLaunch`
- CLI: `aws ec2 disable-fast-launch`
- boto3: `disable_fast_launch` (client `ec2`)
- IAM actions: `ec2:DisableFastLaunch`

Request (`DisableFastLaunchRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ImageId` | string | yes |  | Specify the ID of the image for which to disable Windows fast launch. |
| `Force` | boolean | no |  | Forces the image settings to turn off Windows fast launch for your Windows AMI. This parameter overrides any errors that are encountered while cleaning up resources in your account. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DisableFastLaunchResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ImageId` | string |  | The ID of the image for which Windows fast launch was disabled. |
| `ResourceType` | [FastLaunchResourceType](shapes-3.md#fastlaunchresourcetype) |  | The pre-provisioning resource type that must be cleaned after turning off Windows fast launch for the Windows AMI. Supported values include: `snapshot`. |
| `SnapshotConfiguration` | [FastLaunchSnapshotConfigurationResponse](shapes-3.md#fastlaunchsnapshotconfigurationresponse) |  | Parameters that were used for Windows fast launch for the Windows AMI before Windows fast launch was disabled. This informs the clean-up process. |
| `LaunchTemplate` | [FastLaunchLaunchTemplateSpecificationResponse](shapes-3.md#fastlaunchlaunchtemplatespecificationresponse) |  | The launch template that was used to launch Windows instances from pre-provisioned snapshots. |
| `MaxParallelLaunches` | integer |  | The maximum number of instances that Amazon EC2 can launch at the same time to create pre-provisioned snapshots for Windows fast launch. |
| `OwnerId` | string |  | The owner of the Windows AMI for which Windows fast launch was disabled. |
| `State` | [FastLaunchStateCode](shapes-3.md#fastlaunchstatecode) |  | The current state of Windows fast launch for the specified Windows AMI. |
| `StateTransitionReason` | string |  | The reason that the state changed for Windows fast launch for the Windows AMI. |
| `StateTransitionTime` | timestamp |  | The time that the state changed for Windows fast launch for the Windows AMI. |

### `DisableFastSnapshotRestores`

- Disables fast snapshot restores for the specified snapshots in the specified Availability Zones.
- HTTP: `POST /` with `Action=DisableFastSnapshotRestores`
- CLI: `aws ec2 disable-fast-snapshot-restores`
- boto3: `disable_fast_snapshot_restores` (client `ec2`)
- IAM actions: `ec2:DisableFastSnapshotRestores`

Request (`DisableFastSnapshotRestoresRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AvailabilityZones` | list<string> | no |  | One or more Availability Zones. For example, `us-east-2a`.<br>Either `AvailabilityZone` or `AvailabilityZoneId` must be specified in the request, but not both. |
| `AvailabilityZoneIds` | list<string> | no |  | One or more Availability Zone IDs. For example, `use2-az1`.<br>Either `AvailabilityZone` or `AvailabilityZoneId` must be specified in the request, but not both. |
| `SourceSnapshotIds` | list<string> | yes |  | The IDs of one or more snapshots. For example, `snap-1234567890abcdef0`. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DisableFastSnapshotRestoresResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Successful` | list<[DisableFastSnapshotRestoreSuccessItem](shapes-3.md#disablefastsnapshotrestoresuccessitem)> |  | Information about the snapshots for which fast snapshot restores were successfully disabled. |
| `Unsuccessful` | list<[DisableFastSnapshotRestoreErrorItem](shapes-2.md#disablefastsnapshotrestoreerroritem)> |  | Information about the snapshots for which fast snapshot restores could not be disabled. |

### `DisableImage`

- Sets the AMI state to `disabled` and removes all launch permissions from the AMI. A disabled AMI can't be used for instance launches.<br>A disabled AMI can't be shared. If an AMI was public or previously shared, it is made private. If an AMI was shared with an Amazon Web Services account, organization, or Organizational Unit, they lose access to the disabled AMI.<br>A disabled AMI does not appear in [DescribeImages](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_DescribeImages.html) API calls by default.<br>Only the AMI owner can disable an AMI.<br>You can re-enable a disabled AMI using [EnableImage](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_EnableImage.html).<br>For more information, see [Disable an AMI](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/disable-an-ami.html) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=DisableImage`
- CLI: `aws ec2 disable-image`
- boto3: `disable_image` (client `ec2`)
- IAM actions: `ec2:DisableImage`

Request (`DisableImageRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ImageId` | string | yes |  | The ID of the AMI. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DisableImageResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Return` | boolean |  | Returns `true` if the request succeeds; otherwise, it returns an error. |

### `DisableImageBlockPublicAccess`

- Disables block public access for AMIs at the account level in the specified Amazon Web Services Region. This removes the block public access restriction from your account. With the restriction removed, you can publicly share your AMIs in the specified Amazon Web Services Region.<br>For more information, see [Block public access to your AMIs](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/block-public-access-to-amis.html) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=DisableImageBlockPublicAccess`
- CLI: `aws ec2 disable-image-block-public-access`
- boto3: `disable_image_block_public_access` (client `ec2`)
- IAM actions: `ec2:DisableImageBlockPublicAccess`

Request (`DisableImageBlockPublicAccessRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DisableImageBlockPublicAccessResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ImageBlockPublicAccessState` | [ImageBlockPublicAccessDisabledState](shapes-5.md#imageblockpublicaccessdisabledstate) |  | Returns `unblocked` if the request succeeds; otherwise, it returns an error. |

### `DisableImageDeprecation`

- Cancels the deprecation of the specified AMI.<br>For more information, see [Deprecate an Amazon EC2 AMI](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ami-deprecate.html) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=DisableImageDeprecation`
- CLI: `aws ec2 disable-image-deprecation`
- boto3: `disable_image_deprecation` (client `ec2`)
- IAM actions: `ec2:DisableImageDeprecation`

Request (`DisableImageDeprecationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ImageId` | string | yes |  | The ID of the AMI. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DisableImageDeprecationResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Return` | boolean |  | Returns `true` if the request succeeds; otherwise, it returns an error. |

### `DisableImageDeregistrationProtection`

- Disables deregistration protection for an AMI. When deregistration protection is disabled, the AMI can be deregistered.<br>If you chose to include a 24-hour cooldown period when you enabled deregistration protection for the AMI, then, when you disable deregistration protection, you won’t immediately be able to deregister the AMI.<br>For more information, see [Protect an Amazon EC2 AMI from deregistration](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ami-deregistration-protection.html) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=DisableImageDeregistrationProtection`
- CLI: `aws ec2 disable-image-deregistration-protection`
- boto3: `disable_image_deregistration_protection` (client `ec2`)
- IAM actions: `ec2:DisableImageDeregistrationProtection`

Request (`DisableImageDeregistrationProtectionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ImageId` | string | yes |  | The ID of the AMI. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DisableImageDeregistrationProtectionResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Return` | string |  | Returns `true` if the request succeeds; otherwise, it returns an error. |

### `DisableInstanceSqlHaStandbyDetections`

- Disable Amazon EC2 instances running in an SQL Server High Availability cluster from SQL Server High Availability instance standby detection monitoring. Once disabled, Amazon Web Services no longer monitors the metadata for the instances to determine whether they are active or standby nodes in the SQL Server High Availability cluster.
- HTTP: `POST /` with `Action=DisableInstanceSqlHaStandbyDetections`
- CLI: `aws ec2 disable-instance-sql-ha-standby-detections`
- boto3: `disable_instance_sql_ha_standby_detections` (client `ec2`)
- IAM actions: `ec2:DisableInstanceSqlHaStandbyDetections`

Request (`DisableInstanceSqlHaStandbyDetectionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceIds` | list<string> | yes | length 1..30 | The IDs of the instances to disable from SQL Server High Availability standby detection monitoring. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DisableInstanceSqlHaStandbyDetectionsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Instances` | list<[RegisteredInstance](shapes-11.md#registeredinstance)> |  | Information about the instances that were disabled from SQL Server High Availability standby detection monitoring. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ec2/service/2016-11-15/ec2-2016-11-15.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: the model description of the operation `DescribeVpcClassicLink` says "This action is deprecated.".
- Deprecated: the model description of the operation `DescribeVpcClassicLinkDnsSupport` says "This action is deprecated.".
- Deprecated: the model description of the operation `DetachClassicLinkVpc` says "This action is deprecated.".
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ec2.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/ec2/2016-11-15/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published (counts for the whole service): the Service Authorization Reference JSON maps 5 operation(s) of this service to IAM actions that the documentation does not map (shown as "not listed"). The JSON states no license, so it is used only for a local cross-check and nothing from it is shown.
- Source: https://docs.aws.amazon.com/cli/latest/reference/ec2/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
