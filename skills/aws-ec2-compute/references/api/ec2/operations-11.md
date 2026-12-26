---
source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/ec2/service/2016-11-15/ec2-2016-11-15.json
---

# Amazon Elastic Compute Cloud operations (ec2) (part 11/19)

## Signature / Usage

Operations of `ec2` (sdkId `EC2`, protocol `ec2Query`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `DescribeSpotFleetRequests`

- Describes your Spot Fleet requests.<br>Spot Fleet requests are deleted 48 hours after they are canceled and their instances are terminated.
- HTTP: `POST /` with `Action=DescribeSpotFleetRequests`
- CLI: `aws ec2 describe-spot-fleet-requests`
- boto3: `describe_spot_fleet_requests` (client `ec2`)
- IAM actions: `ec2:DescribeSpotFleetRequests`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `SpotFleetRequestConfigs`, pageSize `MaxResults`

Request (`DescribeSpotFleetRequestsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `SpotFleetRequestIds` | list<string> | no |  | The IDs of the Spot Fleet requests. |
| `NextToken` | string | no |  | The token to include in another request to get the next page of items. This value is `null` when there are no more items to return. |
| `MaxResults` | integer | no |  | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination). |

Response (`DescribeSpotFleetRequestsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | The token to include in another request to get the next page of items. This value is `null` when there are no more items to return. |
| `SpotFleetRequestConfigs` | list<[SpotFleetRequestConfig](shapes-14.md#spotfleetrequestconfig)> |  | Information about the configuration of your Spot Fleet. |

Example from the model (`smithy.api#examples` of `DescribeSpotFleetRequests`, lines 56059-56110 of the model file, verbatim): To describe a Spot fleet request

```json
          {
            "title": "To describe a Spot fleet request",
            "documentation": "This example describes the specified Spot fleet request.",
            "input": {
              "SpotFleetRequestIds": [
                "sfr-73fbd2ce-aa30-494c-8788-1cee4EXAMPLE"
              ]
            },
            "output": {
              "SpotFleetRequestConfigs": [
                {
                  "SpotFleetRequestId": "sfr-73fbd2ce-aa30-494c-8788-1cee4EXAMPLE",
                  "SpotFleetRequestConfig": {
                    "TargetCapacity": 20,
                    "LaunchSpecifications": [
                      {
                        "EbsOptimized": false,
                        "NetworkInterfaces": [
                          {
                            "SubnetId": "subnet-a61dafcf",
                            "DeviceIndex": 0,
                            "DeleteOnTermination": false,
                            "AssociatePublicIpAddress": true,
                            "SecondaryPrivateIpAddressCount": 0
                          }
                        ],
                        "InstanceType": "cc2.8xlarge",
                        "ImageId": "ami-1a2b3c4d"
                      },
                      {
                        "EbsOptimized": false,
                        "NetworkInterfaces": [
                          {
                            "SubnetId": "subnet-a61dafcf",
                            "DeviceIndex": 0,
                            "DeleteOnTermination": false,
                            "AssociatePublicIpAddress": true,
                            "SecondaryPrivateIpAddressCount": 0
                          }
                        ],
                        "InstanceType": "r3.8xlarge",
                        "ImageId": "ami-1a2b3c4d"
                      }
                    ],
                    "SpotPrice": "0.05",
                    "IamFleetRole": "arn:aws:iam::123456789012:role/my-spot-fleet-role"
                  },
                  "SpotFleetRequestState": "active"
                }
              ]
            }
          }
```

### `DescribeSpotInstanceRequests`

- Describes the specified Spot Instance requests.<br>You can use `DescribeSpotInstanceRequests` to find a running Spot Instance by examining the response. If the status of the Spot Instance is `fulfilled`, the instance ID appears in the response and contains the identifier of the instance. Alternatively, you can use [DescribeInstances](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_DescribeInstances) with a filter to look for instances where the instance lifecycle is `spot`.<br>We recommend that you set `MaxResults` to a value between 5 and 1000 to limit the number of items returned. This paginates the output, which makes the list more manageable and returns the items faster. If the list of items exceeds your `MaxResults` value, then that number of items is returned along with a `NextToken` value that can be passed to a subsequent `DescribeSpotInstanceRequests` request to retrieve the remaining items.<br>Spot Instance requests are deleted four hours after they are canceled and their instances are terminated.
- HTTP: `POST /` with `Action=DescribeSpotInstanceRequests`
- CLI: `aws ec2 describe-spot-instance-requests`
- boto3: `describe_spot_instance_requests` (client `ec2`)
- IAM actions: `ec2:DescribeSpotInstanceRequests`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `SpotInstanceRequests`, pageSize `MaxResults`

Request (`DescribeSpotInstanceRequestsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no |  | The token returned from a previous paginated request. Pagination continues from the end of the items returned by the previous request. |
| `MaxResults` | integer | no |  | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination). |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `SpotInstanceRequestIds` | list<string> | no |  | The IDs of the Spot Instance requests. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | The filters.<br>- `availability-zone-group` - The Availability Zone group.<br>- `create-time` - The time stamp when the Spot Instance request was created.<br>- `fault-code` - The fault code related to the request.<br>- `fault-message` - The fault message related to the request.<br>- `instance-id` - The ID of the instance that fulfilled the request.<br>- `launch-group` - The Spot Instance launch group.<br>- `launch.block-device-mapping.delete-on-termination` - Indicates whether the EBS volume is deleted on instance termination.<br>- `launch.block-device-mapping.device-name` - The device name for the volume in the block device mapping (for example, `/dev/sdh` or `xvdh`).<br>- `launch.block-device-mapping.snapshot-id` - The ID of the snapshot for the EBS volume.<br>- `launch.block-device-mapping.volume-size` - The size of the EBS volume, in GiB.<br>- `launch.block-device-mapping.volume-type` - The type of EBS volume: `gp2` or `gp3` for General Purpose SSD, `gp3a` for General Purpose Adaptive SSD, `io1` or `io2` for Provisioned IOPS SSD, `io2a` for Provisioned IOPS Adaptive SSD, `st1` for Throughput Optimized HDD, `sc1` for Cold HDD, or `standard` for Magnetic.<br>- `launch.group-id` - The ID of the security group for the instance.<br>- `launch.group-name` - The name of the security group for the instance.<br>- `launch.image-id` - The ID of the AMI.<br>- `launch.instance-type` - The type of instance (for example, `m3.medium`).<br>- `launch.kernel-id` - The kernel ID.<br>- `launch.key-name` - The name of the key pair the instance launched with.<br>- `launch.monitoring-enabled` - Whether detailed monitoring is enabled for the Spot Instance.<br>- `launch.ramdisk-id` - The RAM disk ID.<br>- `launched-availability-zone` - The Availability Zone in which the request is launched.<br>- `launched-availability-zone-id` - The ID of the Availability Zone in which the request is launched.<br>- `network-interface.addresses.primary` - Indicates whether the IP address is the primary private IP address.<br>- `network-interface.delete-on-termination` - Indicates whether the network interface is deleted when the instance is terminated.<br>- `network-interface.description` - A description of the network interface.<br>- `network-interface.device-index` - The index of the device for the network interface attachment on the instance.<br>- `network-interface.group-id` - The ID of the security group associated with the network interface.<br>- `network-interface.network-interface-id` - The ID of the network interface.<br>- `network-interface.private-ip-address` - The primary private IP address of the network interface.<br>- `network-interface.subnet-id` - The ID of the subnet for the instance.<br>- `product-description` - The product description associated with the instance (`Linux/UNIX` \| `Windows`).<br>- `spot-instance-request-id` - The Spot Instance request ID.<br>- `spot-price` - The maximum hourly price for any Spot Instance launched to fulfill the request.<br>- `state` - The state of the Spot Instance request (`open` \| `active` \| `closed` \| `cancelled` \| `failed`). Spot request status information can help you track your Amazon EC2 Spot Instance requests. For more information, see [Spot request status](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/spot-request-status.html) in the Amazon EC2 User Guide.<br>- `status-code` - The short code describing the most recent evaluation of your Spot Instance request.<br>- `status-message` - The message explaining the status of the Spot Instance request.<br>- `tag:<key>` - The key/value combination of a tag assigned to the resource. Use the tag key in the filter name and the tag value as the filter value. For example, to find all resources that have a tag with the key `Owner` and the value `TeamA`, specify `tag:Owner` for the filter name and `TeamA` for the filter value.<br>- `tag-key` - The key of a tag assigned to the resource. Use this filter to find all resources assigned a tag with a specific key, regardless of the tag value.<br>- `type` - The type of Spot Instance request (`one-time` \| `persistent`).<br>- `valid-from` - The start date of the request.<br>- `valid-until` - The end date of the request. |

Response (`DescribeSpotInstanceRequestsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SpotInstanceRequests` | list<[SpotInstanceRequest](shapes-14.md#spotinstancerequest)> |  | The Spot Instance requests. |
| `NextToken` | string |  | The token to include in another request to get the next page of items. This value is `null` when there are no more items to return. |

Example from the model (`smithy.api#examples` of `DescribeSpotInstanceRequests`, lines 56197-56246 of the model file, verbatim): To describe a Spot Instance request

```json
          {
            "title": "To describe a Spot Instance request",
            "documentation": "This example describes the specified Spot Instance request.",
            "input": {
              "SpotInstanceRequestIds": [
                "sir-08b93456"
              ]
            },
            "output": {
              "SpotInstanceRequests": [
                {
                  "Status": {
                    "UpdateTime": "2014-04-30T18:16:21.000Z",
                    "Code": "fulfilled",
                    "Message": "Your Spot request is fulfilled."
                  },
                  "ProductDescription": "Linux/UNIX",
                  "InstanceId": "i-1234567890abcdef0",
                  "SpotInstanceRequestId": "sir-08b93456",
                  "State": "active",
                  "LaunchedAvailabilityZone": "us-west-1b",
                  "LaunchSpecification": {
                    "ImageId": "ami-7aba833f",
                    "KeyName": "my-key-pair",
                    "BlockDeviceMappings": [
                      {
                        "DeviceName": "/dev/sda1",
                        "Ebs": {
                          "DeleteOnTermination": true,
                          "VolumeType": "standard",
                          "VolumeSize": 8
                        }
                      }
                    ],
                    "EbsOptimized": false,
                    "SecurityGroups": [
                      {
                        "GroupName": "my-security-group",
                        "GroupId": "sg-e38f24a7"
                      }
                    ],
                    "InstanceType": "m1.small"
                  },
                  "Type": "one-time",
                  "CreateTime": "2014-04-30T18:14:55.000Z",
                  "SpotPrice": "0.010000"
                }
              ]
            }
          }
```

### `DescribeSpotPriceHistory`

- Describes the Spot price history. For more information, see [Spot Instance pricing history](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/using-spot-instances-history.html) in the Amazon EC2 User Guide.<br>When you specify a start and end time, the operation returns the prices of the instance types within that time range. It also returns the last price change before the start time, which is the effective price as of the start time.
- HTTP: `POST /` with `Action=DescribeSpotPriceHistory`
- CLI: `aws ec2 describe-spot-price-history`
- boto3: `describe_spot_price_history` (client `ec2`)
- IAM actions: `ec2:DescribeSpotPriceHistory`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `SpotPriceHistory`, pageSize `MaxResults`

Request (`DescribeSpotPriceHistoryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AvailabilityZoneId` | string | no |  | Filters the results by the specified ID of the Availability Zone.<br>Either `AvailabilityZone` or `AvailabilityZoneId` can be specified, but not both |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `StartTime` | timestamp | no |  | The date and time, up to the past 90 days, from which to start retrieving the price history data, in UTC format (for example, YYYY-MM-DDTHH:MM:SSZ). |
| `EndTime` | timestamp | no |  | The date and time, up to the current date, from which to stop retrieving the price history data, in UTC format (for example, YYYY-MM-DDTHH:MM:SSZ). |
| `InstanceTypes` | list<[InstanceType](shapes-5.md#instancetype)> | no |  | Filters the results by the specified instance types. |
| `ProductDescriptions` | list<string> | no |  | Filters the results by the specified basic product descriptions. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | The filters.<br>- `availability-zone` - The Availability Zone for which prices should be returned.<br>- `availability-zone-id` - The ID of the Availability Zone for which prices should be returned.<br>- `instance-type` - The type of instance (for example, `m3.medium`).<br>- `product-description` - The product description for the Spot price (`Linux/UNIX` \| `Red Hat Enterprise Linux` \| `SUSE Linux` \| `Windows` \| `Linux/UNIX (Amazon VPC)` \| `Red Hat Enterprise Linux (Amazon VPC)` \| `SUSE Linux (Amazon VPC)` \| `Windows (Amazon VPC)`).<br>- `spot-price` - The Spot price. The value must match exactly (or use wildcards; greater than or less than comparison is not supported).<br>- `timestamp` - The time stamp of the Spot price history, in UTC format (for example, ddd MMM dd HH:mm:ss UTC YYYY). You can use wildcards (`*` and `?`). Greater than or less than comparison is not supported. |
| `AvailabilityZone` | string | no |  | Filters the results by the specified Availability Zone.<br>Either `AvailabilityZone` or `AvailabilityZoneId` can be specified, but not both |
| `MaxResults` | integer | no |  | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination). |
| `NextToken` | string | no |  | The token returned from a previous paginated request. Pagination continues from the end of the items returned by the previous request. |

Response (`DescribeSpotPriceHistoryResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | The token to include in another request to get the next page of items. This value is an empty string (`""`) or `null` when there are no more items to return. |
| `SpotPriceHistory` | list<[SpotPrice](shapes-10.md#spotprice)> |  | The historical Spot prices. |

Example from the model (`smithy.api#examples` of `DescribeSpotPriceHistory`, lines 56411-56442 of the model file, verbatim): To describe Spot price history for Linux/UNIX (Amazon VPC)

```json
          {
            "title": "To describe Spot price history for Linux/UNIX (Amazon VPC)",
            "documentation": "This example returns the Spot Price history for m1.xlarge, Linux/UNIX (Amazon VPC) instances for a particular day in January.",
            "input": {
              "StartTime": "2014-01-06T07:08:09.05Z",
              "EndTime": "2014-01-06T08:09:10.05Z",
              "InstanceTypes": [
                "m1.xlarge"
              ],
              "ProductDescriptions": [
                "Linux/UNIX (Amazon VPC)"
              ]
            },
            "output": {
              "SpotPriceHistory": [
                {
                  "Timestamp": "2014-01-06T04:32:53.000Z",
                  "ProductDescription": "Linux/UNIX (Amazon VPC)",
                  "InstanceType": "m1.xlarge",
                  "SpotPrice": "0.080000",
                  "AvailabilityZone": "us-west-1a"
                },
                {
                  "Timestamp": "2014-01-05T11:28:26.000Z",
                  "ProductDescription": "Linux/UNIX (Amazon VPC)",
                  "InstanceType": "m1.xlarge",
                  "SpotPrice": "0.080000",
                  "AvailabilityZone": "us-west-1c"
                }
              ]
            }
          }
```

### `DescribeStaleSecurityGroups`

- Describes the stale security group rules for security groups referenced across a VPC peering connection, transit gateway connection, or with a security group VPC association. Rules are stale when they reference a deleted security group. Rules can also be stale if they reference a security group in a peer VPC for which the VPC peering connection has been deleted, across a transit gateway where the transit gateway has been deleted (or [the transit gateway security group referencing feature](https://docs.aws.amazon.com/vpc/latest/tgw/tgw-vpc-attachments.html#vpc-attachment-security) has been disabled), or if a security group VPC association has been disassociated.
- HTTP: `POST /` with `Action=DescribeStaleSecurityGroups`
- CLI: `aws ec2 describe-stale-security-groups`
- boto3: `describe_stale_security_groups` (client `ec2`)
- IAM actions: `ec2:DescribeStaleSecurityGroups`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `StaleSecurityGroupSet`, pageSize `MaxResults`

Request (`DescribeStaleSecurityGroupsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `MaxResults` | integer | no | range 5..255 | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination). |
| `NextToken` | string | no | length 1..1024 | The token returned from a previous paginated request. Pagination continues from the end of the items returned by the previous request. |
| `VpcId` | string | yes |  | The ID of the VPC. |

Response (`DescribeStaleSecurityGroupsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | The token to include in another request to get the next page of items. This value is `null` when there are no more items to return. |
| `StaleSecurityGroupSet` | list<[StaleSecurityGroup](shapes-13.md#stalesecuritygroup)> |  | Information about the stale security groups. |

### `DescribeStoreImageTasks`

- Describes the progress of the AMI store tasks. You can describe the store tasks for specified AMIs. If you don't specify the AMIs, you get a paginated list of store tasks from the last 31 days.<br>For each AMI task, the response indicates if the task is `InProgress`, `Completed`, or `Failed`. For tasks `InProgress`, the response shows the estimated progress as a percentage.<br>Tasks are listed in reverse chronological order. Currently, only tasks from the past 31 days can be viewed.<br>To use this API, you must have the required permissions. For more information, see [Permissions for storing and restoring AMIs using S3](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/work-with-ami-store-restore.html#ami-s3-permissions) in the Amazon EC2 User Guide.<br>For more information, see [Store and restore an AMI using S3](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ami-store-restore.html) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=DescribeStoreImageTasks`
- CLI: `aws ec2 describe-store-image-tasks`
- boto3: `describe_store_image_tasks` (client `ec2`)
- IAM actions: `ec2:DescribeStoreImageTasks`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `StoreImageTaskResults`, pageSize `MaxResults`

Request (`DescribeStoreImageTasksRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ImageIds` | list<string> | no |  | The AMI IDs for which to show progress. Up to 20 AMI IDs can be included in a request. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | The filters.<br>- `task-state` - Returns tasks in a certain state (`InProgress` \| `Completed` \| `Failed`)<br>- `bucket` - Returns task information for tasks that targeted a specific bucket. For the filter value, specify the bucket name.<br>Note:<br>When you specify the `ImageIds` parameter, any filters that you specify are ignored. To use the filters, you must remove the `ImageIds` parameter. |
| `NextToken` | string | no |  | The token returned from a previous paginated request. Pagination continues from the end of the items returned by the previous request. |
| `MaxResults` | integer | no | range 1..200 | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination).<br>You cannot specify this parameter and the `ImageIds` parameter in the same call. |

Response (`DescribeStoreImageTasksResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `StoreImageTaskResults` | list<[StoreImageTaskResult](shapes-10.md#storeimagetaskresult)> |  | The information about the AMI store tasks. |
| `NextToken` | string |  | The token to include in another request to get the next page of items. This value is `null` when there are no more items to return. |

### `DescribeSubnets`

- Describes your subnets. The default is to describe all your subnets. Alternatively, you can specify specific subnet IDs or filter the results to include only the subnets that match specific criteria.<br>For more information, see [Subnets](https://docs.aws.amazon.com/vpc/latest/userguide/configure-subnets.html) in the Amazon VPC User Guide.
- HTTP: `POST /` with `Action=DescribeSubnets`
- CLI: `aws ec2 describe-subnets`
- boto3: `describe_subnets` (client `ec2`)
- IAM actions: `ec2:DescribeSubnets`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Subnets`, pageSize `MaxResults`

Request (`DescribeSubnetsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | The filters.<br>- `availability-zone` - The Availability Zone for the subnet. You can also use `availabilityZone` as the filter name.<br>- `availability-zone-id` - The ID of the Availability Zone for the subnet. You can also use `availabilityZoneId` as the filter name.<br>- `available-ip-address-count` - The number of IPv4 addresses in the subnet that are available.<br>- `cidr-block` - The IPv4 CIDR block of the subnet. The CIDR block you specify must exactly match the subnet's CIDR block for information to be returned for the subnet. You can also use `cidr` or `cidrBlock` as the filter names.<br>- `customer-owned-ipv4-pool` - The customer-owned IPv4 address pool associated with the subnet.<br>- `default-for-az` - Indicates whether this is the default subnet for the Availability Zone (`true` \| `false`). You can also use `defaultForAz` as the filter name.<br>- `enable-dns64` - Indicates whether DNS queries made to the Amazon-provided DNS Resolver in this subnet should return synthetic IPv6 addresses for IPv4-only destinations.<br>- `enable-lni-at-device-index` - Indicates the device position for local network interfaces in this subnet. For example, `1` indicates local network interfaces in this subnet are the secondary network interface (eth1).<br>- `ipv6-cidr-block-association.ipv6-cidr-block` - An IPv6 CIDR block associated with the subnet.<br>- `ipv6-cidr-block-association.association-id` - An association ID for an IPv6 CIDR block associated with the subnet.<br>- `ipv6-cidr-block-association.state` - The state of an IPv6 CIDR block associated with the subnet.<br>- `ipv6-native` - Indicates whether this is an IPv6 only subnet (`true` \| `false`).<br>- `map-customer-owned-ip-on-launch` - Indicates whether a network interface created in this subnet (including a network interface created by RunInstances) receives a customer-owned IPv4 address.<br>- `map-public-ip-on-launch` - Indicates whether instances launched in this subnet receive a public IPv4 address.<br>- `outpost-arn` - The Amazon Resource Name (ARN) of the Outpost.<br>- `owner-id` - The ID of the Amazon Web Services account that owns the subnet.<br>- `private-dns-name-options-on-launch.hostname-type` - The type of hostname to assign to instances in the subnet at launch. For IPv4-only and dual-stack (IPv4 and IPv6) subnets, an instance DNS name can be based on the instance IPv4 address (ip-name) or the instance ID (resource-name). For IPv6 only subnets, an instance DNS name must be based on the instance ID (resource-name).<br>- `private-dns-name-options-on-launch.enable-resource-name-dns-a-record` - Indicates whether to respond to DNS queries for instance hostnames with DNS A records.<br>- `private-dns-name-options-on-launch.enable-resource-name-dns-aaaa-record` - Indicates whether to respond to DNS queries for instance hostnames with DNS AAAA records.<br>- `state` - The state of the subnet (`pending` \| `available`).<br>- `subnet-arn` - The Amazon Resource Name (ARN) of the subnet.<br>- `subnet-id` - The ID of the subnet.<br>- `tag` - The key/value combination of a tag assigned to the resource. Use the tag key in the filter name and the tag value as the filter value. For example, to find all resources that have a tag with the key `Owner` and the value `TeamA`, specify `tag:Owner` for the filter name and `TeamA` for the filter value.<br>- `tag-key` - The key of a tag assigned to the resource. Use this filter to find all resources assigned a tag with a specific key, regardless of the tag value.<br>- `vpc-id` - The ID of the VPC for the subnet. |
| `SubnetIds` | list<string> | no |  | The IDs of the subnets.<br>Default: Describes all your subnets. |
| `NextToken` | string | no |  | The token returned from a previous paginated request. Pagination continues from the end of the items returned by the previous request. |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination). |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DescribeSubnetsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | The token to include in another request to get the next page of items. This value is `null` when there are no more items to return. |
| `Subnets` | list<[Subnet](shapes-12.md#subnet)> |  | Information about the subnets. |

Example from the model (`smithy.api#examples` of `DescribeSubnets`, lines 56794-56821 of the model file, verbatim): To describe the subnets for a VPC

```json
          {
            "title": "To describe the subnets for a VPC",
            "documentation": "This example describes the subnets for the specified VPC.",
            "input": {
              "Filters": [
                {
                  "Name": "vpc-id",
                  "Values": [
                    "vpc-a01106c2"
                  ]
                }
              ]
            },
            "output": {
              "Subnets": [
                {
                  "VpcId": "vpc-a01106c2",
                  "CidrBlock": "10.0.1.0/24",
                  "MapPublicIpOnLaunch": false,
                  "DefaultForAz": false,
                  "State": "available",
                  "AvailabilityZone": "us-east-1c",
                  "SubnetId": "subnet-9d4a7b6c",
                  "AvailableIpAddressCount": 251
                }
              ]
            }
          }
```

### `DescribeTags`

- Describes the specified tags for your EC2 resources.<br>For more information about tags, see [Tag your Amazon EC2 resources](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/Using_Tags.html) in the Amazon Elastic Compute Cloud User Guide.<br>Important:<br>We strongly recommend using only paginated requests. Unpaginated requests are susceptible to throttling and timeouts.<br>Note:<br>The order of the elements in the response, including those within nested structures, might vary. Applications should not assume the elements appear in a particular order.
- HTTP: `POST /` with `Action=DescribeTags`
- CLI: `aws ec2 describe-tags`
- boto3: `describe_tags` (client `ec2`)
- IAM actions: `ec2:DescribeTags`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Tags`, pageSize `MaxResults`

Request (`DescribeTagsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | The filters.<br>- `key` - The tag key.<br>- `resource-id` - The ID of the resource.<br>- `resource-type` - The resource type. For a list of possible values, see [TagSpecification](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_TagSpecification.html).<br>- `tag`:\<key> - The key/value combination of the tag. For example, specify "tag:Owner" for the filter name and "TeamA" for the filter value to find resources with the tag "Owner=TeamA".<br>- `value` - The tag value. |
| `MaxResults` | integer | no |  | The maximum number of items to return for this request. This value can be between 5 and 1000. To get the next page of items, make another request with the token returned in the output. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination). |
| `NextToken` | string | no |  | The token returned from a previous paginated request. Pagination continues from the end of the items returned by the previous request. |

Response (`DescribeTagsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | The token to include in another request to get the next page of items. This value is `null` when there are no more items to return. |
| `Tags` | list<[TagDescription](shapes-12.md#tagdescription)> |  | The tags. |

Example from the model (`smithy.api#examples` of `DescribeTags`, lines 56934-56963 of the model file, verbatim): To describe the tags for a single resource

```json
          {
            "title": "To describe the tags for a single resource",
            "documentation": "This example describes the tags for the specified instance.",
            "input": {
              "Filters": [
                {
                  "Name": "resource-id",
                  "Values": [
                    "i-1234567890abcdef8"
                  ]
                }
              ]
            },
            "output": {
              "Tags": [
                {
                  "ResourceType": "instance",
                  "ResourceId": "i-1234567890abcdef8",
                  "Value": "test",
                  "Key": "Stack"
                },
                {
                  "ResourceType": "instance",
                  "ResourceId": "i-1234567890abcdef8",
                  "Value": "Beta Server",
                  "Key": "Name"
                }
              ]
            }
          }
```

### `DescribeTrafficMirrorFilterRules`

- Describe traffic mirror filters that determine the traffic that is mirrored.
- HTTP: `POST /` with `Action=DescribeTrafficMirrorFilterRules`
- CLI: `aws ec2 describe-traffic-mirror-filter-rules`
- boto3: `describe_traffic_mirror_filter_rules` (client `ec2`)
- IAM actions: `ec2:DescribeTrafficMirrorFilterRules`

Request (`DescribeTrafficMirrorFilterRulesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrafficMirrorFilterRuleIds` | list<string> | no |  | Traffic filter rule IDs. |
| `TrafficMirrorFilterId` | string | no |  | Traffic filter ID. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | Traffic mirror filters.<br>- `traffic-mirror-filter-rule-id`: The ID of the Traffic Mirror rule.<br>- `traffic-mirror-filter-id`: The ID of the filter that this rule is associated with.<br>- `rule-number`: The number of the Traffic Mirror rule.<br>- `rule-action`: The action taken on the filtered traffic. Possible actions are `accept` and `reject`.<br>- `traffic-direction`: The traffic direction. Possible directions are `ingress` and `egress`.<br>- `protocol`: The protocol, for example UDP, assigned to the Traffic Mirror rule.<br>- `source-cidr-block`: The source CIDR block assigned to the Traffic Mirror rule.<br>- `destination-cidr-block`: The destination CIDR block assigned to the Traffic Mirror rule.<br>- `description`: The description of the Traffic Mirror rule. |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `NextToken` | string | no |  | The token for the next page of results. |

Response (`DescribeTrafficMirrorFilterRulesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TrafficMirrorFilterRules` | list<[TrafficMirrorFilterRule](shapes-12.md#trafficmirrorfilterrule)> |  | Traffic mirror rules. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. The value is `null` when there are no more results to return. |

### `DescribeTrafficMirrorFilters`

- Describes one or more Traffic Mirror filters.
- HTTP: `POST /` with `Action=DescribeTrafficMirrorFilters`
- CLI: `aws ec2 describe-traffic-mirror-filters`
- boto3: `describe_traffic_mirror_filters` (client `ec2`)
- IAM actions: `ec2:DescribeTrafficMirrorFilters`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `TrafficMirrorFilters`, pageSize `MaxResults`

Request (`DescribeTrafficMirrorFiltersRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrafficMirrorFilterIds` | list<string> | no |  | The ID of the Traffic Mirror filter. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters. The possible values are:<br>- `description`: The Traffic Mirror filter description.<br>- `traffic-mirror-filter-id`: The ID of the Traffic Mirror filter. |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `NextToken` | string | no |  | The token for the next page of results. |

Response (`DescribeTrafficMirrorFiltersResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TrafficMirrorFilters` | list<[TrafficMirrorFilter](shapes-12.md#trafficmirrorfilter)> |  | Information about one or more Traffic Mirror filters. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. The value is `null` when there are no more results to return. |

### `DescribeTrafficMirrorSessions`

- Describes one or more Traffic Mirror sessions. By default, all Traffic Mirror sessions are described. Alternatively, you can filter the results.
- HTTP: `POST /` with `Action=DescribeTrafficMirrorSessions`
- CLI: `aws ec2 describe-traffic-mirror-sessions`
- boto3: `describe_traffic_mirror_sessions` (client `ec2`)
- IAM actions: `ec2:DescribeTrafficMirrorSessions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `TrafficMirrorSessions`, pageSize `MaxResults`

Request (`DescribeTrafficMirrorSessionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrafficMirrorSessionIds` | list<string> | no |  | The ID of the Traffic Mirror session. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters. The possible values are:<br>- `description`: The Traffic Mirror session description.<br>- `network-interface-id`: The ID of the Traffic Mirror session network interface.<br>- `owner-id`: The ID of the account that owns the Traffic Mirror session.<br>- `packet-length`: The assigned number of packets to mirror.<br>- `session-number`: The assigned session number.<br>- `traffic-mirror-filter-id`: The ID of the Traffic Mirror filter.<br>- `traffic-mirror-session-id`: The ID of the Traffic Mirror session.<br>- `traffic-mirror-target-id`: The ID of the Traffic Mirror target.<br>- `virtual-network-id`: The virtual network ID of the Traffic Mirror session. |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `NextToken` | string | no |  | The token for the next page of results. |

Response (`DescribeTrafficMirrorSessionsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TrafficMirrorSessions` | list<[TrafficMirrorSession](shapes-12.md#trafficmirrorsession)> |  | Describes one or more Traffic Mirror sessions. By default, all Traffic Mirror sessions are described. Alternatively, you can filter the results. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. The value is `null` when there are no more results to return. |

### `DescribeTrafficMirrorTargets`

- Information about one or more Traffic Mirror targets.
- HTTP: `POST /` with `Action=DescribeTrafficMirrorTargets`
- CLI: `aws ec2 describe-traffic-mirror-targets`
- boto3: `describe_traffic_mirror_targets` (client `ec2`)
- IAM actions: `ec2:DescribeTrafficMirrorTargets`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `TrafficMirrorTargets`, pageSize `MaxResults`

Request (`DescribeTrafficMirrorTargetsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrafficMirrorTargetIds` | list<string> | no |  | The ID of the Traffic Mirror targets. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters. The possible values are:<br>- `description`: The Traffic Mirror target description.<br>- `network-interface-id`: The ID of the Traffic Mirror session network interface.<br>- `network-load-balancer-arn`: The Amazon Resource Name (ARN) of the Network Load Balancer that is associated with the session.<br>- `owner-id`: The ID of the account that owns the Traffic Mirror session.<br>- `traffic-mirror-target-id`: The ID of the Traffic Mirror target. |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `NextToken` | string | no |  | The token for the next page of results. |

Response (`DescribeTrafficMirrorTargetsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TrafficMirrorTargets` | list<[TrafficMirrorTarget](shapes-12.md#trafficmirrortarget)> |  | Information about one or more Traffic Mirror targets. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. The value is `null` when there are no more results to return. |

### `DescribeTransitGatewayAttachments`

- Describes one or more attachments between resources and transit gateways. By default, all attachments are described. Alternatively, you can filter the results by attachment ID, attachment state, resource ID, or resource owner.
- HTTP: `POST /` with `Action=DescribeTransitGatewayAttachments`
- CLI: `aws ec2 describe-transit-gateway-attachments`
- boto3: `describe_transit_gateway_attachments` (client `ec2`)
- IAM actions: `ec2:DescribeTransitGatewayAttachments`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `TransitGatewayAttachments`, pageSize `MaxResults`

Request (`DescribeTransitGatewayAttachmentsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayAttachmentIds` | list<string> | no |  | The IDs of the attachments. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters. The possible values are:<br>- `association.state` - The state of the association (`associating` \| `associated` \| `disassociating`).<br>- `association.transit-gateway-route-table-id` - The ID of the route table for the transit gateway.<br>- `association.transit-gateway-policy-table-id` - The ID of the policy table for the transit gateway.<br>- `resource-id` - The ID of the resource.<br>- `resource-owner-id` - The ID of the Amazon Web Services account that owns the resource.<br>- `resource-type` - The resource type. Valid values are `vpc` \| `vpn` \| `direct-connect-gateway` \| `peering` \| `connect`.<br>- `state` - The state of the attachment. Valid values are `available` \| `deleted` \| `deleting` \| `failed` \| `failing` \| `initiatingRequest` \| `modifying` \| `pendingAcceptance` \| `pending` \| `rollingBack` \| `rejected` \| `rejecting`.<br>- `transit-gateway-attachment-id` - The ID of the attachment.<br>- `transit-gateway-id` - The ID of the transit gateway.<br>- `transit-gateway-owner-id` - The ID of the Amazon Web Services account that owns the transit gateway. |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `NextToken` | string | no |  | The token for the next page of results. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DescribeTransitGatewayAttachmentsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TransitGatewayAttachments` | list<[TransitGatewayAttachment](shapes-12.md#transitgatewayattachment)> |  | Information about the attachments. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `DescribeTransitGatewayConnectPeers`

- Describes one or more Connect peers.
- HTTP: `POST /` with `Action=DescribeTransitGatewayConnectPeers`
- CLI: `aws ec2 describe-transit-gateway-connect-peers`
- boto3: `describe_transit_gateway_connect_peers` (client `ec2`)
- IAM actions: `ec2:DescribeTransitGatewayConnectPeers`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `TransitGatewayConnectPeers`, pageSize `MaxResults`

Request (`DescribeTransitGatewayConnectPeersRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayConnectPeerIds` | list<string> | no |  | The IDs of the Connect peers. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters. The possible values are:<br>- `state` - The state of the Connect peer (`pending` \| `available` \| `deleting` \| `deleted`).<br>- `transit-gateway-attachment-id` - The ID of the attachment.<br>- `transit-gateway-connect-peer-id` - The ID of the Connect peer. |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `NextToken` | string | no |  | The token for the next page of results. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DescribeTransitGatewayConnectPeersResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TransitGatewayConnectPeers` | list<[TransitGatewayConnectPeer](shapes-12.md#transitgatewayconnectpeer)> |  | Information about the Connect peers. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `DescribeTransitGatewayConnects`

- Describes one or more Connect attachments.
- HTTP: `POST /` with `Action=DescribeTransitGatewayConnects`
- CLI: `aws ec2 describe-transit-gateway-connects`
- boto3: `describe_transit_gateway_connects` (client `ec2`)
- IAM actions: `ec2:DescribeTransitGatewayConnects`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `TransitGatewayConnects`, pageSize `MaxResults`

Request (`DescribeTransitGatewayConnectsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayAttachmentIds` | list<string> | no |  | The IDs of the attachments. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters. The possible values are:<br>- `options.protocol` - The tunnel protocol (`gre`).<br>- `state` - The state of the attachment (`initiating` \| `initiatingRequest` \| `pendingAcceptance` \| `rollingBack` \| `pending` \| `available` \| `modifying` \| `deleting` \| `deleted` \| `failed` \| `rejected` \| `rejecting` \| `failing`).<br>- `transit-gateway-attachment-id` - The ID of the Connect attachment.<br>- `transit-gateway-id` - The ID of the transit gateway.<br>- `transport-transit-gateway-attachment-id` - The ID of the transit gateway attachment from which the Connect attachment was created. |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `NextToken` | string | no |  | The token for the next page of results. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DescribeTransitGatewayConnectsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TransitGatewayConnects` | list<[TransitGatewayConnect](shapes-12.md#transitgatewayconnect)> |  | Information about the Connect attachments. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `DescribeTransitGatewayMeteringPolicies`

- Describes one or more transit gateway metering policies.
- HTTP: `POST /` with `Action=DescribeTransitGatewayMeteringPolicies`
- CLI: `aws ec2 describe-transit-gateway-metering-policies`
- boto3: `describe_transit_gateway_metering_policies` (client `ec2`)
- IAM actions: `ec2:DescribeTransitGatewayMeteringPolicies`

Request (`DescribeTransitGatewayMeteringPoliciesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayMeteringPolicyIds` | list<string> | no |  | The IDs of the transit gateway metering policies to describe. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters to apply when describing transit gateway metering policies. |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `NextToken` | string | no |  | The token for the next page of results. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DescribeTransitGatewayMeteringPoliciesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TransitGatewayMeteringPolicies` | list<[TransitGatewayMeteringPolicy](shapes-12.md#transitgatewaymeteringpolicy)> |  | Information about the transit gateway metering policies. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `DescribeTransitGatewayMulticastDomains`

- Describes one or more transit gateway multicast domains.
- HTTP: `POST /` with `Action=DescribeTransitGatewayMulticastDomains`
- CLI: `aws ec2 describe-transit-gateway-multicast-domains`
- boto3: `describe_transit_gateway_multicast_domains` (client `ec2`)
- IAM actions: `ec2:DescribeTransitGatewayMulticastDomains`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `TransitGatewayMulticastDomains`, pageSize `MaxResults`

Request (`DescribeTransitGatewayMulticastDomainsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayMulticastDomainIds` | list<string> | no |  | The ID of the transit gateway multicast domain. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters. The possible values are:<br>- `state` - The state of the transit gateway multicast domain. Valid values are `pending` \| `available` \| `deleting` \| `deleted`.<br>- `transit-gateway-id` - The ID of the transit gateway.<br>- `transit-gateway-multicast-domain-id` - The ID of the transit gateway multicast domain. |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `NextToken` | string | no |  | The token for the next page of results. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DescribeTransitGatewayMulticastDomainsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TransitGatewayMulticastDomains` | list<[TransitGatewayMulticastDomain](shapes-12.md#transitgatewaymulticastdomain)> |  | Information about the transit gateway multicast domains. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `DescribeTransitGatewayNetworkFunctionAttachments`

- Describes one or more network function attachments. You can describe attachments that you own or that are attached to a transit gateway that you own.
- HTTP: `POST /` with `Action=DescribeTransitGatewayNetworkFunctionAttachments`
- CLI: `aws ec2 describe-transit-gateway-network-function-attachments`
- boto3: `describe_transit_gateway_network_function_attachments` (client `ec2`)
- IAM actions: `ec2:DescribeTransitGatewayNetworkFunctionAttachments`

Request (`DescribeTransitGatewayNetworkFunctionAttachmentsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayAttachmentIds` | list<string> | no |  | The IDs of the network function attachments. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters. The possible values are:<br>- `service-name` - The name of the Gateway Load Balancer endpoint service.<br>- `state` - The state of the attachment. Valid values are `available` \| `deleted` \| `deleting` \| `failed` \| `failing` \| `modifying` \| `pendingAcceptance` \| `pending` \| `rollingBack` \| `rejected` \| `rejecting`.<br>- `transit-gateway-attachment-id` - The ID of the attachment.<br>- `transit-gateway-id` - The ID of the transit gateway. |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `NextToken` | string | no |  | The token for the next page of results. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DescribeTransitGatewayNetworkFunctionAttachmentsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TransitGatewayNetworkFunctionAttachments` | list<[TransitGatewayNetworkFunctionAttachment](shapes-12.md#transitgatewaynetworkfunctionattachment)> |  | Information about the network function attachments. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `DescribeTransitGatewayPeeringAttachments`

- Describes your transit gateway peering attachments.
- HTTP: `POST /` with `Action=DescribeTransitGatewayPeeringAttachments`
- CLI: `aws ec2 describe-transit-gateway-peering-attachments`
- boto3: `describe_transit_gateway_peering_attachments` (client `ec2`)
- IAM actions: `ec2:DescribeTransitGatewayPeeringAttachments`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `TransitGatewayPeeringAttachments`, pageSize `MaxResults`

Request (`DescribeTransitGatewayPeeringAttachmentsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayAttachmentIds` | list<string> | no |  | One or more IDs of the transit gateway peering attachments. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters. The possible values are:<br>- `transit-gateway-attachment-id` - The ID of the transit gateway attachment.<br>- `local-owner-id` - The ID of your Amazon Web Services account.<br>- `remote-owner-id` - The ID of the Amazon Web Services account in the remote Region that owns the transit gateway.<br>- `state` - The state of the peering attachment. Valid values are `available` \| `deleted` \| `deleting` \| `failed` \| `failing` \| `initiatingRequest` \| `modifying` \| `pendingAcceptance` \| `pending` \| `rollingBack` \| `rejected` \| `rejecting`).<br>- `tag`:\<key> - The key/value combination of a tag assigned to the resource. Use the tag key in the filter name and the tag value as the filter value. For example, to find all resources that have a tag with the key `Owner` and the value `TeamA`, specify `tag:Owner` for the filter name and `TeamA` for the filter value.<br>- `tag-key` - The key of a tag assigned to the resource. Use this filter to find all resources that have a tag with a specific key, regardless of the tag value.<br>- `transit-gateway-id` - The ID of the transit gateway. |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `NextToken` | string | no |  | The token for the next page of results. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DescribeTransitGatewayPeeringAttachmentsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TransitGatewayPeeringAttachments` | list<[TransitGatewayPeeringAttachment](shapes-12.md#transitgatewaypeeringattachment)> |  | The transit gateway peering attachments. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `DescribeTransitGatewayPolicyTables`

- Describes one or more transit gateway route policy tables.
- HTTP: `POST /` with `Action=DescribeTransitGatewayPolicyTables`
- CLI: `aws ec2 describe-transit-gateway-policy-tables`
- boto3: `describe_transit_gateway_policy_tables` (client `ec2`)
- IAM actions: `ec2:DescribeTransitGatewayPolicyTables`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `TransitGatewayPolicyTables`, pageSize `MaxResults`

Request (`DescribeTransitGatewayPolicyTablesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayPolicyTableIds` | list<string> | no |  | The IDs of the transit gateway policy tables. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | The filters associated with the transit gateway policy table. |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `NextToken` | string | no |  | The token for the next page of results. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DescribeTransitGatewayPolicyTablesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TransitGatewayPolicyTables` | list<[TransitGatewayPolicyTable](shapes-12.md#transitgatewaypolicytable)> |  | Describes the transit gateway policy tables. |
| `NextToken` | string |  | The token for the next page of results. |

### `DescribeTransitGatewayRouteTableAnnouncements`

- Describes one or more transit gateway route table advertisements.
- HTTP: `POST /` with `Action=DescribeTransitGatewayRouteTableAnnouncements`
- CLI: `aws ec2 describe-transit-gateway-route-table-announcements`
- boto3: `describe_transit_gateway_route_table_announcements` (client `ec2`)
- IAM actions: `ec2:DescribeTransitGatewayRouteTableAnnouncements`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `TransitGatewayRouteTableAnnouncements`, pageSize `MaxResults`

Request (`DescribeTransitGatewayRouteTableAnnouncementsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayRouteTableAnnouncementIds` | list<string> | no |  | The IDs of the transit gateway route tables that are being advertised. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | The filters associated with the transit gateway policy table. |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `NextToken` | string | no |  | The token for the next page of results. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DescribeTransitGatewayRouteTableAnnouncementsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TransitGatewayRouteTableAnnouncements` | list<[TransitGatewayRouteTableAnnouncement](shapes-13.md#transitgatewayroutetableannouncement)> |  | Describes the transit gateway route table announcement. |
| `NextToken` | string |  | The token for the next page of results. |

### `DescribeTransitGatewayRouteTables`

- Describes one or more transit gateway route tables. By default, all transit gateway route tables are described. Alternatively, you can filter the results.
- HTTP: `POST /` with `Action=DescribeTransitGatewayRouteTables`
- CLI: `aws ec2 describe-transit-gateway-route-tables`
- boto3: `describe_transit_gateway_route_tables` (client `ec2`)
- IAM actions: `ec2:DescribeTransitGatewayRouteTables`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `TransitGatewayRouteTables`, pageSize `MaxResults`

Request (`DescribeTransitGatewayRouteTablesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayRouteTableIds` | list<string> | no |  | The IDs of the transit gateway route tables. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters. The possible values are:<br>- `default-association-route-table` - Indicates whether this is the default association route table for the transit gateway (`true` \| `false`).<br>- `default-propagation-route-table` - Indicates whether this is the default propagation route table for the transit gateway (`true` \| `false`).<br>- `state` - The state of the route table (`available` \| `deleting` \| `deleted` \| `pending`).<br>- `transit-gateway-id` - The ID of the transit gateway.<br>- `transit-gateway-route-table-id` - The ID of the transit gateway route table. |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `NextToken` | string | no |  | The token for the next page of results. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DescribeTransitGatewayRouteTablesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TransitGatewayRouteTables` | list<[TransitGatewayRouteTable](shapes-13.md#transitgatewayroutetable)> |  | Information about the transit gateway route tables. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `DescribeTransitGatewayVpcAttachments`

- Describes one or more VPC attachments. By default, all VPC attachments are described. Alternatively, you can filter the results.
- HTTP: `POST /` with `Action=DescribeTransitGatewayVpcAttachments`
- CLI: `aws ec2 describe-transit-gateway-vpc-attachments`
- boto3: `describe_transit_gateway_vpc_attachments` (client `ec2`)
- IAM actions: `ec2:DescribeTransitGatewayVpcAttachments`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `TransitGatewayVpcAttachments`, pageSize `MaxResults`

Request (`DescribeTransitGatewayVpcAttachmentsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayAttachmentIds` | list<string> | no |  | The IDs of the attachments. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters. The possible values are:<br>- `state` - The state of the attachment. Valid values are `available` \| `deleted` \| `deleting` \| `failed` \| `failing` \| `initiatingRequest` \| `modifying` \| `pendingAcceptance` \| `pending` \| `rollingBack` \| `rejected` \| `rejecting`.<br>- `transit-gateway-attachment-id` - The ID of the attachment.<br>- `transit-gateway-id` - The ID of the transit gateway.<br>- `vpc-id` - The ID of the VPC. |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `NextToken` | string | no |  | The token for the next page of results. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DescribeTransitGatewayVpcAttachmentsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TransitGatewayVpcAttachments` | list<[TransitGatewayVpcAttachment](shapes-13.md#transitgatewayvpcattachment)> |  | Information about the VPC attachments. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `DescribeTransitGateways`

- Describes one or more transit gateways. By default, all transit gateways are described. Alternatively, you can filter the results.
- HTTP: `POST /` with `Action=DescribeTransitGateways`
- CLI: `aws ec2 describe-transit-gateways`
- boto3: `describe_transit_gateways` (client `ec2`)
- IAM actions: `ec2:DescribeTransitGateways`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `TransitGateways`, pageSize `MaxResults`

Request (`DescribeTransitGatewaysRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayIds` | list<string> | no |  | The IDs of the transit gateways. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters. The possible values are:<br>- `options.propagation-default-route-table-id` - The ID of the default propagation route table.<br>- `options.amazon-side-asn` - The private ASN for the Amazon side of a BGP session.<br>- `options.association-default-route-table-id` - The ID of the default association route table.<br>- `options.auto-accept-shared-attachments` - Indicates whether there is automatic acceptance of attachment requests (`enable` \| `disable`).<br>- `options.default-route-table-association` - Indicates whether resource attachments are automatically associated with the default association route table (`enable` \| `disable`).<br>- `options.default-route-table-propagation` - Indicates whether resource attachments automatically propagate routes to the default propagation route table (`enable` \| `disable`).<br>- `options.dns-support` - Indicates whether DNS support is enabled (`enable` \| `disable`).<br>- `options.vpn-ecmp-support` - Indicates whether Equal Cost Multipath Protocol support is enabled (`enable` \| `disable`).<br>- `owner-id` - The ID of the Amazon Web Services account that owns the transit gateway.<br>- `state` - The state of the transit gateway (`available` \| `deleted` \| `deleting` \| `modifying` \| `pending`).<br>- `transit-gateway-id` - The ID of the transit gateway.<br>- `tag-key`- The key/value combination of a tag assigned to the resource. Use the tag key in the filter name and the tag value as the filter value. For example, to find all resources that have a tag with the key `Owner` and the value `TeamA`, specify `tag:Owner` for the filter name and `TeamA` for the filter value. |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `NextToken` | string | no |  | The token for the next page of results. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DescribeTransitGatewaysResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TransitGateways` | list<[TransitGateway](shapes-15.md#transitgateway)> |  | Information about the transit gateways. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `DescribeTrunkInterfaceAssociations`

- Describes one or more network interface trunk associations.
- HTTP: `POST /` with `Action=DescribeTrunkInterfaceAssociations`
- CLI: `aws ec2 describe-trunk-interface-associations`
- boto3: `describe_trunk_interface_associations` (client `ec2`)
- IAM actions: `ec2:DescribeTrunkInterfaceAssociations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `InterfaceAssociations`, pageSize `MaxResults`

Request (`DescribeTrunkInterfaceAssociationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssociationIds` | list<string> | no |  | The IDs of the associations. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters.<br>- `gre-key` - The ID of a trunk interface association.<br>- `interface-protocol` - The interface protocol. Valid values are `VLAN` and `GRE`. |
| `NextToken` | string | no |  | The token for the next page of results. |
| `MaxResults` | integer | no | range 5..255 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |

Response (`DescribeTrunkInterfaceAssociationsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InterfaceAssociations` | list<[TrunkInterfaceAssociation](shapes-13.md#trunkinterfaceassociation)> |  | Information about the trunk associations. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `DescribeVerifiedAccessEndpoints`

- Describes the specified Amazon Web Services Verified Access endpoints.
- HTTP: `POST /` with `Action=DescribeVerifiedAccessEndpoints`
- CLI: `aws ec2 describe-verified-access-endpoints`
- boto3: `describe_verified_access_endpoints` (client `ec2`)
- IAM actions: `ec2:DescribeVerifiedAccessEndpoints`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `VerifiedAccessEndpoints`, pageSize `MaxResults`

Request (`DescribeVerifiedAccessEndpointsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VerifiedAccessEndpointIds` | list<string> | no |  | The ID of the Verified Access endpoint. |
| `VerifiedAccessInstanceId` | string | no |  | The ID of the Verified Access instance. |
| `VerifiedAccessGroupId` | string | no |  | The ID of the Verified Access group. |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `NextToken` | string | no |  | The token for the next page of results. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters. Filter names and values are case-sensitive. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DescribeVerifiedAccessEndpointsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VerifiedAccessEndpoints` | list<[VerifiedAccessEndpoint](shapes-13.md#verifiedaccessendpoint)> |  | Details about the Verified Access endpoints. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `DescribeVerifiedAccessGroups`

- Describes the specified Verified Access groups.
- HTTP: `POST /` with `Action=DescribeVerifiedAccessGroups`
- CLI: `aws ec2 describe-verified-access-groups`
- boto3: `describe_verified_access_groups` (client `ec2`)
- IAM actions: `ec2:DescribeVerifiedAccessGroups`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `VerifiedAccessGroups`, pageSize `MaxResults`

Request (`DescribeVerifiedAccessGroupsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VerifiedAccessGroupIds` | list<string> | no |  | The ID of the Verified Access groups. |
| `VerifiedAccessInstanceId` | string | no |  | The ID of the Verified Access instance. |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `NextToken` | string | no |  | The token for the next page of results. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters. Filter names and values are case-sensitive. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DescribeVerifiedAccessGroupsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VerifiedAccessGroups` | list<[VerifiedAccessGroup](shapes-13.md#verifiedaccessgroup)> |  | Details about the Verified Access groups. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `DescribeVerifiedAccessInstanceLoggingConfigurations`

- Describes the specified Amazon Web Services Verified Access instances.
- HTTP: `POST /` with `Action=DescribeVerifiedAccessInstanceLoggingConfigurations`
- CLI: `aws ec2 describe-verified-access-instance-logging-configurations`
- boto3: `describe_verified_access_instance_logging_configurations` (client `ec2`)
- IAM actions: `ec2:DescribeVerifiedAccessInstanceLoggingConfigurations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `LoggingConfigurations`, pageSize `MaxResults`

Request (`DescribeVerifiedAccessInstanceLoggingConfigurationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VerifiedAccessInstanceIds` | list<string> | no |  | The IDs of the Verified Access instances. |
| `MaxResults` | integer | no | range 1..10 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `NextToken` | string | no |  | The token for the next page of results. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters. Filter names and values are case-sensitive. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DescribeVerifiedAccessInstanceLoggingConfigurationsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LoggingConfigurations` | list<[VerifiedAccessInstanceLoggingConfiguration](shapes-13.md#verifiedaccessinstanceloggingconfiguration)> |  | The logging configuration for the Verified Access instances. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `DescribeVerifiedAccessInstances`

- Describes the specified Amazon Web Services Verified Access instances.
- HTTP: `POST /` with `Action=DescribeVerifiedAccessInstances`
- CLI: `aws ec2 describe-verified-access-instances`
- boto3: `describe_verified_access_instances` (client `ec2`)
- IAM actions: `ec2:DescribeVerifiedAccessInstances`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `VerifiedAccessInstances`, pageSize `MaxResults`

Request (`DescribeVerifiedAccessInstancesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VerifiedAccessInstanceIds` | list<string> | no |  | The IDs of the Verified Access instances. |
| `MaxResults` | integer | no | range 5..200 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `NextToken` | string | no |  | The token for the next page of results. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters. Filter names and values are case-sensitive. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DescribeVerifiedAccessInstancesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VerifiedAccessInstances` | list<[VerifiedAccessInstance](shapes-13.md#verifiedaccessinstance)> |  | Details about the Verified Access instances. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `DescribeVerifiedAccessTrustProviders`

- Describes the specified Amazon Web Services Verified Access trust providers.
- HTTP: `POST /` with `Action=DescribeVerifiedAccessTrustProviders`
- CLI: `aws ec2 describe-verified-access-trust-providers`
- boto3: `describe_verified_access_trust_providers` (client `ec2`)
- IAM actions: `ec2:DescribeVerifiedAccessTrustProviders`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `VerifiedAccessTrustProviders`, pageSize `MaxResults`

Request (`DescribeVerifiedAccessTrustProvidersRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VerifiedAccessTrustProviderIds` | list<string> | no |  | The IDs of the Verified Access trust providers. |
| `MaxResults` | integer | no | range 5..200 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `NextToken` | string | no |  | The token for the next page of results. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters. Filter names and values are case-sensitive. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DescribeVerifiedAccessTrustProvidersResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VerifiedAccessTrustProviders` | list<[VerifiedAccessTrustProvider](shapes-13.md#verifiedaccesstrustprovider)> |  | Details about the Verified Access trust providers. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `DescribeVirtualEdgeNetworkGatewayAllowedAdvertisements`

- Describes the allowed advertisements for your virtual edge network gateways.
- HTTP: `POST /` with `Action=DescribeVirtualEdgeNetworkGatewayAllowedAdvertisements`
- CLI: `aws ec2 describe-virtual-edge-network-gateway-allowed-advertisements`
- boto3: `describe_virtual_edge_network_gateway_allowed_advertisements` (client `ec2`)
- IAM actions: not listed in the Service Authorization Reference
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `VirtualEdgeNetworkGatewayAllowedAdvertisements`, pageSize `MaxResults`

Request (`DescribeVirtualEdgeNetworkGatewayAllowedAdvertisementsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | The filters. The following are the possible values:<br>- `ipam-pool-id` – The ID of the IPAM pool.<br>- `ipv4-cidr-block` – The IPv4 CIDR block of the allowed advertisement.<br>- `ipv6-cidr-block` – The IPv6 CIDR block of the allowed advertisement.<br>- `owner-id` – The ID of the Amazon Web Services account that owns the allowed advertisement.<br>- `state` – The state of the allowed advertisement (`create-in-progress` \| `create-complete` \| `create-failed` \| `delete-in-progress` \| `delete-complete` \| `delete-failed`).<br>- `types` – A location where the CIDR block can be advertised (`internet` \| `aws-global-network`).<br>- `virtual-edge-network-gateway-id` – The ID of the virtual edge network gateway. |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `NextToken` | string | no |  | The token for the next page of results. |

Response (`DescribeVirtualEdgeNetworkGatewayAllowedAdvertisementsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VirtualEdgeNetworkGatewayAllowedAdvertisements` | list<[VirtualEdgeNetworkGatewayAllowedAdvertisement](shapes-14.md#virtualedgenetworkgatewayallowedadvertisement)> |  | Information about the allowed advertisements. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

Example from the model (`smithy.api#examples` of `DescribeVirtualEdgeNetworkGatewayAllowedAdvertisements`, lines 58900-58936 of the model file, verbatim): To describe the allowed advertisements for a virtual edge network gateway

```json
          {
            "title": "To describe the allowed advertisements for a virtual edge network gateway",
            "documentation": "This example describes the allowed advertisements for the specified virtual edge network gateway.",
            "input": {
              "Filters": [
                {
                  "Name": "virtual-edge-network-gateway-id",
                  "Values": [
                    "vengw-1234567890abcdef0"
                  ]
                }
              ]
            },
            "output": {
              "VirtualEdgeNetworkGatewayAllowedAdvertisements": [
                {
                  "VirtualEdgeNetworkGatewayId": "vengw-1234567890abcdef0",
                  "IpamPoolId": "ipam-pool-1234567890abcdef0",
                  "Ipv4CidrBlock": "203.0.113.0/24",
                  "OwnerId": "111122223333",
                  "State": "create-complete",
                  "Types": [
                    "internet"
                  ]
                },
                {
                  "VirtualEdgeNetworkGatewayId": "vengw-1234567890abcdef0",
                  "Ipv4CidrBlock": "198.51.100.16/28",
                  "OwnerId": "111122223333",
                  "State": "create-complete",
                  "Types": [
                    "internet"
                  ]
                }
              ]
            }
          }
```

### `DescribeVirtualEdgeNetworkGatewayRouteTableAssociations`

- Describes one or more virtual edge network gateway route table associations.
- HTTP: `POST /` with `Action=DescribeVirtualEdgeNetworkGatewayRouteTableAssociations`
- CLI: `aws ec2 describe-virtual-edge-network-gateway-route-table-associations`
- boto3: `describe_virtual_edge_network_gateway_route_table_associations` (client `ec2`)
- IAM actions: not listed in the Service Authorization Reference
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `VirtualEdgeNetworkGatewayRouteTableAssociations`, pageSize `MaxResults`

Request (`DescribeVirtualEdgeNetworkGatewayRouteTableAssociationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VirtualEdgeNetworkGatewayRouteTableAssociationIds` | list<string> | no |  | The IDs of the virtual edge network gateway route table associations. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | The filters. The following are the possible values:<br>- `bgp-options.route-filter.max-prefix-length` – The maximum prefix length in the route filter of the association.<br>- `bgp-options.route-propagation-enabled` – Indicates whether route propagation is enabled for the association (`true` \| `false`).<br>- `owner-id` – The ID of the Amazon Web Services account that owns the association.<br>- `secondary-subnet-id` – The ID of the secondary subnet.<br>- `state` – The state of the association (`create-in-progress` \| `create-complete` \| `create-failed` \| `update-in-progress` \| `update-complete` \| `update-failed` \| `delete-in-progress` \| `delete-complete` \| `delete-failed`).<br>- `tag`:\<key> - The key/value combination of a tag assigned to the resource. Use the tag key in the filter name and the tag value as the filter value. For example, to find all resources that have a tag with the key `Owner` and the value `TeamA`, specify `tag:Owner` for the filter name and `TeamA` for the filter value.<br>- `tag-key` – The key of a tag assigned to the resource. Use this filter to find all resources assigned a tag with a specific key, regardless of the tag value.<br>- `virtual-edge-network-gateway-route-table-association-arn` – The ARN of the association.<br>- `virtual-edge-network-gateway-route-table-association-id` – The ID of the association.<br>- `virtual-edge-network-gateway-route-table-id` – The ID of the virtual edge network gateway route table. |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `NextToken` | string | no |  | The token for the next page of results. |

Response (`DescribeVirtualEdgeNetworkGatewayRouteTableAssociationsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VirtualEdgeNetworkGatewayRouteTableAssociations` | list<[VirtualEdgeNetworkGatewayRouteTableAssociation](shapes-14.md#virtualedgenetworkgatewayroutetableassociation)> |  | Information about the virtual edge network gateway route table associations. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

Example from the model (`smithy.api#examples` of `DescribeVirtualEdgeNetworkGatewayRouteTableAssociations`, lines 59023-59080 of the model file, verbatim): To describe specified route table associations

```json
          {
            "title": "To describe specified route table associations",
            "documentation": "This example describes the specified route table associations.",
            "input": {
              "VirtualEdgeNetworkGatewayRouteTableAssociationIds": [
                "vengw-rtb-assoc-1234567890abcdef0",
                "vengw-rtb-assoc-1234567890abcdef1"
              ]
            },
            "output": {
              "VirtualEdgeNetworkGatewayRouteTableAssociations": [
                {
                  "VirtualEdgeNetworkGatewayRouteTableAssociationId": "vengw-rtb-assoc-1234567890abcdef0",
                  "VirtualEdgeNetworkGatewayRouteTableAssociationArn": "arn:aws:ec2:us-east-1:111122223333:virtual-edge-network-gateway-route-table-association/vengw-rtb-assoc-1234567890abcdef0",
                  "VirtualEdgeNetworkGatewayRouteTableId": "vengw-rtb-1234567890abcdef0",
                  "SecondarySubnetId": "ss-1234567890abcdef0",
                  "OwnerId": "111122223333",
                  "AvailabilityZoneId": "use1-az1",
                  "AvailabilityZone": "us-east-1a",
                  "BgpOptions": {
                    "RoutePropagationEnabled": true,
                    "RouteFilter": {
                      "MaxPrefixLength": 28
                    }
                  },
                  "State": "create-complete",
                  "Tags": [
                    {
                      "Key": "Name",
                      "Value": "Prod Route Table Association"
                    }
                  ]
                },
                {
                  "VirtualEdgeNetworkGatewayRouteTableAssociationId": "vengw-rtb-assoc-1234567890abcdef1",
                  "VirtualEdgeNetworkGatewayRouteTableAssociationArn": "arn:aws:ec2:us-east-1:111122223333:virtual-edge-network-gateway-route-table-association/vengw-rtb-assoc-1234567890abcdef1",
                  "VirtualEdgeNetworkGatewayRouteTableId": "vengw-rtb-1234567890abcdef0",
                  "SecondarySubnetId": "ss-1234567890abcdef1",
                  "OwnerId": "111122223333",
                  "AvailabilityZoneId": "use1-az1",
                  "AvailabilityZone": "us-east-1a",
                  "BgpOptions": {
                    "RoutePropagationEnabled": true,
                    "RouteFilter": {
                      "MaxPrefixLength": 28
                    }
                  },
                  "State": "create-complete",
                  "Tags": [
                    {
                      "Key": "Name",
                      "Value": "Dev Route Table Association"
                    }
                  ]
                }
              ]
            }
          }
```

### `DescribeVirtualEdgeNetworkGatewayRouteTableFib`

- Describes the forwarding information base (FIB) of a virtual edge network gateway route table.<br>The FIB contains the routes that are applied to traffic. For more information about viewing all candidate routes, including routes that are filtered out of the FIB, see DescribeVirtualEdgeNetworkGatewayRouteTableRib.
- HTTP: `POST /` with `Action=DescribeVirtualEdgeNetworkGatewayRouteTableFib`
- CLI: `aws ec2 describe-virtual-edge-network-gateway-route-table-fib`
- boto3: `describe_virtual_edge_network_gateway_route_table_fib` (client `ec2`)
- IAM actions: not listed in the Service Authorization Reference
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `VirtualEdgeNetworkGatewayRoutes`, pageSize `MaxResults`

Request (`DescribeVirtualEdgeNetworkGatewayRouteTableFibRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VirtualEdgeNetworkGatewayRouteTableId` | string | yes |  | The ID of the virtual edge network gateway route table. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | The filters. The following are the possible values:<br>- `ipv4-destination-cidr-block` – The IPv4 destination CIDR block of the route.<br>- `ipv6-destination-cidr-block` – The IPv6 destination CIDR block of the route.<br>- `mtu` – The maximum transmission unit (MTU) of the route.<br>- `target-type` – The target type of the route (`blackhole` \| `internet` \| `subnet`).<br>- `target.ipv4-address` – The IPv4 address of a route target.<br>- `target.ipv6-address` – The IPv6 address of a route target.<br>- `target.secondary-interface-id` – The ID of the secondary interface of a route target.<br>- `target.secondary-subnet-id` – The ID of the secondary subnet of a route target. |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `NextToken` | string | no |  | The token for the next page of results. |

Response (`DescribeVirtualEdgeNetworkGatewayRouteTableFibResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VirtualEdgeNetworkGatewayRoutes` | list<[VirtualEdgeNetworkGatewayRouteFibEntry](shapes-14.md#virtualedgenetworkgatewayroutefibentry)> |  | Information about the routes in the FIB. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

Example from the model (`smithy.api#examples` of `DescribeVirtualEdgeNetworkGatewayRouteTableFib`, lines 59235-59261 of the model file, verbatim): To describe the FIB of a route table

```json
          {
            "title": "To describe the FIB of a route table",
            "documentation": "This example describes the FIB of the specified route table, with a route learned from a route server peer and a static default route.",
            "input": {
              "VirtualEdgeNetworkGatewayRouteTableId": "vengw-rtb-1234567890abcdef0"
            },
            "output": {
              "VirtualEdgeNetworkGatewayRoutes": [
                {
                  "Ipv4DestinationCidrBlock": "203.0.113.128/25",
                  "TargetType": "subnet",
                  "Targets": [
                    {
                      "Ipv4Address": "10.0.0.10",
                      "Weight": 1
                    }
                  ],
                  "Mtu": 8500
                },
                {
                  "Ipv4DestinationCidrBlock": "0.0.0.0/0",
                  "TargetType": "internet",
                  "Mtu": 1500
                }
              ]
            }
          }
```

### `DescribeVirtualEdgeNetworkGatewayRouteTableRib`

- Describes the routing information base (RIB) of a virtual edge network gateway route table.<br>The RIB contains all candidate routes for the route table, including static routes and routes learned from route server peers. For each route, `filtered` indicates whether the route is filtered out of the forwarding information base (FIB), and `filteredReason` indicates why. To view only the routes that are applied to traffic, use DescribeVirtualEdgeNetworkGatewayRouteTableFib.
- HTTP: `POST /` with `Action=DescribeVirtualEdgeNetworkGatewayRouteTableRib`
- CLI: `aws ec2 describe-virtual-edge-network-gateway-route-table-rib`
- boto3: `describe_virtual_edge_network_gateway_route_table_rib` (client `ec2`)
- IAM actions: not listed in the Service Authorization Reference
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `VirtualEdgeNetworkGatewayRoutes`, pageSize `MaxResults`

Request (`DescribeVirtualEdgeNetworkGatewayRouteTableRibRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VirtualEdgeNetworkGatewayRouteTableId` | string | yes |  | The ID of the virtual edge network gateway route table. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | The filters. The following are the possible values:<br>- `announcement-target` – The highest target to which the route is announced (`local` \| `aws-global-network` \| `internet`).<br>- `border-scope` – The border scope of the route (`region` \| `continental` \| `global`).<br>- `filtered` – Indicates whether the route is filtered out of the FIB (`true` \| `false`).<br>- `filtered-reason` – The reason that the route is filtered out of the FIB (`another-route-preferred` \| `bogon-or-martian` \| `dampened` \| `internal-error` \| `invalid-prepend-value` \| `invalid-scope-community-value` \| `prefix-length-exceeded` \| `prefix-limit-exceeded` \| `prefix-not-allowed` \| `private-prefix-requires-community` \| `route-propagation-disabled` \| `transit-violation`).<br>- `internet-scope` – The internet scope of the route (`city`).<br>- `ipv4-destination-cidr-block` – The IPv4 destination CIDR block of the route.<br>- `ipv6-destination-cidr-block` – The IPv6 destination CIDR block of the route.<br>- `mtu` – The maximum transmission unit (MTU) of the route.<br>- `origin` – The origin of the route (`create-virtual-edge-network-gateway-route` \| `route-server-peer-endpoint-1` \| `route-server-peer-endpoint-2`).<br>- `prepend-count` – The number of AS path prepends for the route.<br>- `route-preference` – The preference used to choose between routes to the same destination, where a lower value wins.<br>- `status` – The status of the route (`active` \| `mismatch`).<br>- `target-type` – The target type of the route (`blackhole` \| `internet` \| `subnet`).<br>- `target.ipv4-address` – The IPv4 address of a route target.<br>- `target.ipv6-address` – The IPv6 address of a route target.<br>- `target.secondary-interface-id` – The ID of the secondary interface of a route target.<br>- `target.secondary-subnet-id` – The ID of the secondary subnet of a route target. |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `NextToken` | string | no |  | The token for the next page of results. |

Response (`DescribeVirtualEdgeNetworkGatewayRouteTableRibResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VirtualEdgeNetworkGatewayRoutes` | list<[VirtualEdgeNetworkGatewayRouteRibEntry](shapes-14.md#virtualedgenetworkgatewayrouteribentry)> |  | Information about the routes in the RIB. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

Example from the model (`smithy.api#examples` of `DescribeVirtualEdgeNetworkGatewayRouteTableRib`, lines 59356-59395 of the model file, verbatim): To describe the RIB of a route table

```json
          {
            "title": "To describe the RIB of a route table",
            "documentation": "This example describes the RIB of the specified route table. It contains a route learned from a route server peer and announced to the global network, plus a static default route.",
            "input": {
              "VirtualEdgeNetworkGatewayRouteTableId": "vengw-rtb-1234567890abcdef0"
            },
            "output": {
              "VirtualEdgeNetworkGatewayRoutes": [
                {
                  "Ipv4DestinationCidrBlock": "203.0.113.128/25",
                  "TargetType": "subnet",
                  "Targets": [
                    {
                      "Ipv4Address": "10.0.0.10",
                      "Weight": 1
                    }
                  ],
                  "AnnouncementTarget": "aws-global-network",
                  "BorderScope": "region",
                  "PrependCount": 1,
                  "RoutePreference": 100,
                  "Origin": "route-server-peer-endpoint-1",
                  "Status": "active",
                  "AsPathLength": 1,
                  "Med": 0,
                  "LocalPref": 100,
                  "Mtu": 8500,
                  "Filtered": false
                },
                {
                  "Ipv4DestinationCidrBlock": "0.0.0.0/0",
                  "TargetType": "internet",
                  "RoutePreference": 1,
                  "Origin": "create-virtual-edge-network-gateway-route",
                  "Mtu": 1500,
                  "Filtered": false
                }
              ]
            }
          }
```

### `DescribeVirtualEdgeNetworkGatewayRouteTables`

- Describes one or more virtual edge network gateway route tables.<br>To view the routes in a route table, use DescribeVirtualEdgeNetworkGatewayRoutes, DescribeVirtualEdgeNetworkGatewayRouteTableRib, or DescribeVirtualEdgeNetworkGatewayRouteTableFib.
- HTTP: `POST /` with `Action=DescribeVirtualEdgeNetworkGatewayRouteTables`
- CLI: `aws ec2 describe-virtual-edge-network-gateway-route-tables`
- boto3: `describe_virtual_edge_network_gateway_route_tables` (client `ec2`)
- IAM actions: not listed in the Service Authorization Reference
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `VirtualEdgeNetworkGatewayRouteTables`, pageSize `MaxResults`

Request (`DescribeVirtualEdgeNetworkGatewayRouteTablesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VirtualEdgeNetworkGatewayRouteTableIds` | list<string> | no |  | The IDs of the virtual edge network gateway route tables. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | The filters. The following are the possible values:<br>- `owner-id` – The ID of the Amazon Web Services account that owns the route table.<br>- `state` – The state of the route table (`create-in-progress` \| `create-complete` \| `create-failed` \| `update-in-progress` \| `update-complete` \| `update-failed` \| `delete-in-progress` \| `delete-complete` \| `delete-failed`).<br>- `tag`:\<key> - The key/value combination of a tag assigned to the resource. Use the tag key in the filter name and the tag value as the filter value. For example, to find all resources that have a tag with the key `Owner` and the value `TeamA`, specify `tag:Owner` for the filter name and `TeamA` for the filter value.<br>- `tag-key` – The key of a tag assigned to the resource. Use this filter to find all resources assigned a tag with a specific key, regardless of the tag value.<br>- `virtual-edge-network-gateway-id` – The ID of the virtual edge network gateway.<br>- `virtual-edge-network-gateway-route-table-arn` – The ARN of the route table.<br>- `virtual-edge-network-gateway-route-table-id` – The ID of the route table. |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `NextToken` | string | no |  | The token for the next page of results. |

Response (`DescribeVirtualEdgeNetworkGatewayRouteTablesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VirtualEdgeNetworkGatewayRouteTables` | list<[VirtualEdgeNetworkGatewayRouteTable](shapes-14.md#virtualedgenetworkgatewayroutetable)> |  | Information about the virtual edge network gateway route tables. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

Example from the model (`smithy.api#examples` of `DescribeVirtualEdgeNetworkGatewayRouteTables`, lines 59490-59535 of the model file, verbatim): To describe specified virtual edge network gateway route tables

```json
          {
            "title": "To describe specified virtual edge network gateway route tables",
            "documentation": "This example describes the specified route tables.",
            "input": {
              "VirtualEdgeNetworkGatewayRouteTableIds": [
                "vengw-rtb-1234567890abcdef0",
                "vengw-rtb-1234567890abcdef1"
              ]
            },
            "output": {
              "VirtualEdgeNetworkGatewayRouteTables": [
                {
                  "VirtualEdgeNetworkGatewayRouteTableId": "vengw-rtb-1234567890abcdef0",
                  "VirtualEdgeNetworkGatewayRouteTableArn": "arn:aws:ec2:us-east-1:111122223333:virtual-edge-network-gateway-route-table/vengw-rtb-1234567890abcdef0",
                  "VirtualEdgeNetworkGatewayId": "vengw-1234567890abcdef0",
                  "OwnerId": "111122223333",
                  "AddressType": "ipv4",
                  "AvailabilityZoneId": "use1-az1",
                  "AvailabilityZone": "us-east-1a",
                  "State": "create-complete",
                  "Tags": [
                    {
                      "Key": "Name",
                      "Value": "Prod Route Table"
                    }
                  ]
                },
                {
                  "VirtualEdgeNetworkGatewayRouteTableId": "vengw-rtb-1234567890abcdef1",
                  "VirtualEdgeNetworkGatewayRouteTableArn": "arn:aws:ec2:us-east-1:111122223333:virtual-edge-network-gateway-route-table/vengw-rtb-1234567890abcdef1",
                  "VirtualEdgeNetworkGatewayId": "vengw-1234567890abcdef0",
                  "OwnerId": "111122223333",
                  "AddressType": "ipv4",
                  "AvailabilityZoneId": "use1-az1",
                  "AvailabilityZone": "us-east-1a",
                  "State": "create-complete",
                  "Tags": [
                    {
                      "Key": "Name",
                      "Value": "Dev Route Table"
                    }
                  ]
                }
              ]
            }
          }
```

### `DescribeVirtualEdgeNetworkGatewayRoutes`

- Describes the static routes in your virtual edge network gateway route tables.<br>This operation returns only static routes. For more information about viewing all routes in a route table, including routes learned from route server peers, see DescribeVirtualEdgeNetworkGatewayRouteTableRib.
- HTTP: `POST /` with `Action=DescribeVirtualEdgeNetworkGatewayRoutes`
- CLI: `aws ec2 describe-virtual-edge-network-gateway-routes`
- boto3: `describe_virtual_edge_network_gateway_routes` (client `ec2`)
- IAM actions: not listed in the Service Authorization Reference
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `VirtualEdgeNetworkGatewayRoutes`, pageSize `MaxResults`

Request (`DescribeVirtualEdgeNetworkGatewayRoutesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | The filters. The following are the possible values:<br>- `ipv4-destination-cidr-block` – The IPv4 destination CIDR block of the route.<br>- `ipv6-destination-cidr-block` – The IPv6 destination CIDR block of the route.<br>- `mtu` – The maximum transmission unit (MTU) of the route (`1500` \| `8500`).<br>- `owner-id` – The ID of the Amazon Web Services account that owns the route.<br>- `reachability-scope` – A reachability scope of the route (`internet` \| `aws-global-network`).<br>- `route-preference` – The preference used to choose between routes to the same destination, where a lower value wins.<br>- `target-type` – The target type of the route (`blackhole` \| `internet` \| `subnet`).<br>- `target.ipv4-address` – The IPv4 address of a route target.<br>- `target.ipv6-address` – The IPv6 address of a route target.<br>- `target.secondary-interface-id` – The ID of the secondary interface of a route target.<br>- `target.secondary-subnet-id` – The ID of the secondary subnet of a route target.<br>- `target.weight` – The weight of a route target.<br>- `virtual-edge-network-gateway-route-table-id` – The ID of the virtual edge network gateway route table. |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `NextToken` | string | no |  | The token for the next page of results. |

Response (`DescribeVirtualEdgeNetworkGatewayRoutesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VirtualEdgeNetworkGatewayRoutes` | list<[VirtualEdgeNetworkGatewayRoute](shapes-14.md#virtualedgenetworkgatewayroute)> |  | Information about the routes. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

Example from the model (`smithy.api#examples` of `DescribeVirtualEdgeNetworkGatewayRoutes`, lines 59690-59732 of the model file, verbatim): To describe the static routes in a route table

```json
          {
            "title": "To describe the static routes in a route table",
            "documentation": "This example describes the static routes in the specified route table.",
            "input": {
              "Filters": [
                {
                  "Name": "virtual-edge-network-gateway-route-table-id",
                  "Values": [
                    "vengw-rtb-1234567890abcdef0"
                  ]
                }
              ]
            },
            "output": {
              "VirtualEdgeNetworkGatewayRoutes": [
                {
                  "VirtualEdgeNetworkGatewayRouteTableId": "vengw-rtb-1234567890abcdef0",
                  "Ipv4DestinationCidrBlock": "203.0.113.0/24",
                  "TargetType": "subnet",
                  "Targets": [
                    {
                      "SecondaryInterfaceId": "si-1234567890abcdef0",
                      "Weight": 1
                    }
                  ],
                  "ReachabilityScopes": [
                    "internet"
                  ],
                  "RoutePreference": 1,
                  "Mtu": 8500,
                  "OwnerId": "111122223333"
                },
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

## Notes

- Source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/ec2/service/2016-11-15/ec2-2016-11-15.json (api-models-aws commit `2db75858fb106a3570a7f936172e785c7b2f12c1`, 2026-12-23). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ec2.html (Service Authorization Reference, retrieved 2026-12-26 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/93adfcc4416bbc214dd719b54710844bd8b16394/botocore/data/ec2/2016-11-15/service-2.json (botocore 1.45.8: tag object `8b3527426eb0010989a84c5932a38b68700aa79c`, commit `93adfcc4416bbc214dd719b54710844bd8b16394`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/ec2/index.html (AWS CLI v2 command reference 2.44.8, retrieved 2026-12-26). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
