---
source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/ec2/service/2016-11-15/ec2-2016-11-15.json
---

# Amazon Elastic Compute Cloud operations (ec2) (part 8/19)

## Signature / Usage

Operations of `ec2` (sdkId `EC2`, protocol `ec2Query`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `DescribeDeclarativePoliciesReports`

- Describes the metadata of an account status report, including the status of the report.<br>To view the full report, download it from the Amazon S3 bucket where it was saved. Reports are accessible only when they have the `complete` status. Reports with other statuses (`running`, `cancelled`, or `error`) are not available in the S3 bucket. For more information about downloading objects from an S3 bucket, see [Downloading objects](https://docs.aws.amazon.com/AmazonS3/latest/userguide/download-objects.html) in the Amazon Simple Storage Service User Guide.<br>For more information, see [Generating the account status report for declarative policies](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_declarative_status-report.html) in the Amazon Web Services Organizations User Guide.
- HTTP: `POST /` with `Action=DescribeDeclarativePoliciesReports`
- CLI: `aws ec2 describe-declarative-policies-reports`
- boto3: `describe_declarative_policies_reports` (client `ec2`)
- IAM actions: `ec2:DescribeDeclarativePoliciesReports`

Request (`DescribeDeclarativePoliciesReportsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `NextToken` | string | no |  | The token returned from a previous paginated request. Pagination continues from the end of the items returned by the previous request. |
| `MaxResults` | integer | no | range 1..1000 | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination). |
| `ReportIds` | list<string> | no |  | One or more report IDs. |

Response (`DescribeDeclarativePoliciesReportsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | The token to include in another request to get the next page of items. This value is `null` when there are no more items to return. |
| `Reports` | list<[DeclarativePoliciesReport](shapes-11.md#declarativepoliciesreport)> |  | The report metadata. |

### `DescribeDhcpOptions`

- Describes your DHCP option sets. The default is to describe all your DHCP option sets. Alternatively, you can specify specific DHCP option set IDs or filter the results to include only the DHCP option sets that match specific criteria.<br>For more information, see [DHCP option sets](https://docs.aws.amazon.com/vpc/latest/userguide/VPC_DHCP_Options.html) in the Amazon VPC User Guide.
- HTTP: `POST /` with `Action=DescribeDhcpOptions`
- CLI: `aws ec2 describe-dhcp-options`
- boto3: `describe_dhcp_options` (client `ec2`)
- IAM actions: `ec2:DescribeDhcpOptions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `DhcpOptions`, pageSize `MaxResults`

Request (`DescribeDhcpOptionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DhcpOptionsIds` | list<string> | no |  | The IDs of DHCP option sets. |
| `NextToken` | string | no |  | The token returned from a previous paginated request. Pagination continues from the end of the items returned by the previous request. |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination). |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | The filters.<br>- `dhcp-options-id` - The ID of a DHCP options set.<br>- `key` - The key for one of the options (for example, `domain-name`).<br>- `value` - The value for one of the options.<br>- `owner-id` - The ID of the Amazon Web Services account that owns the DHCP options set.<br>- `tag` - The key/value combination of a tag assigned to the resource. Use the tag key in the filter name and the tag value as the filter value. For example, to find all resources that have a tag with the key `Owner` and the value `TeamA`, specify `tag:Owner` for the filter name and `TeamA` for the filter value.<br>- `tag-key` - The key of a tag assigned to the resource. Use this filter to find all resources assigned a tag with a specific key, regardless of the tag value. |

Response (`DescribeDhcpOptionsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | The token to include in another request to get the next page of items. This value is `null` when there are no more items to return. |
| `DhcpOptions` | list<[DhcpOptions](shapes-11.md#dhcpoptions)> |  | Information about the DHCP options sets. |

Example from the model (`smithy.api#examples` of `DescribeDhcpOptions`, lines 43905-43933 of the model file, verbatim): To describe a DHCP options set

```json
          {
            "title": "To describe a DHCP options set",
            "documentation": "This example describes the specified DHCP options set.",
            "input": {
              "DhcpOptionsIds": [
                "dopt-d9070ebb"
              ]
            },
            "output": {
              "DhcpOptions": [
                {
                  "DhcpConfigurations": [
                    {
                      "Values": [
                        {
                          "Value": "10.2.5.2"
                        },
                        {
                          "Value": "10.2.5.1"
                        }
                      ],
                      "Key": "domain-name-servers"
                    }
                  ],
                  "DhcpOptionsId": "dopt-d9070ebb"
                }
              ]
            }
          }
```

### `DescribeEgressOnlyInternetGateways`

- Describes your egress-only internet gateways. The default is to describe all your egress-only internet gateways. Alternatively, you can specify specific egress-only internet gateway IDs or filter the results to include only the egress-only internet gateways that match specific criteria.
- HTTP: `POST /` with `Action=DescribeEgressOnlyInternetGateways`
- CLI: `aws ec2 describe-egress-only-internet-gateways`
- boto3: `describe_egress_only_internet_gateways` (client `ec2`)
- IAM actions: `ec2:DescribeEgressOnlyInternetGateways`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `EgressOnlyInternetGateways`, pageSize `MaxResults`

Request (`DescribeEgressOnlyInternetGatewaysRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `EgressOnlyInternetGatewayIds` | list<string> | no |  | The IDs of the egress-only internet gateways. |
| `MaxResults` | integer | no | range 5..255 | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination). |
| `NextToken` | string | no |  | The token returned from a previous paginated request. Pagination continues from the end of the items returned by the previous request. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | The filters.<br>- `tag` - The key/value combination of a tag assigned to the resource. Use the tag key in the filter name and the tag value as the filter value. For example, to find all resources that have a tag with the key `Owner` and the value `TeamA`, specify `tag:Owner` for the filter name and `TeamA` for the filter value.<br>- `tag-key` - The key of a tag assigned to the resource. Use this filter to find all resources assigned a tag with a specific key, regardless of the tag value. |

Response (`DescribeEgressOnlyInternetGatewaysResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EgressOnlyInternetGateways` | list<[EgressOnlyInternetGateway](shapes-11.md#egressonlyinternetgateway)> |  | Information about the egress-only internet gateways. |
| `NextToken` | string |  | The token to include in another request to get the next page of items. This value is `null` when there are no more items to return. |

### `DescribeElasticGpus`

- Note:<br>Amazon Elastic Graphics reached end of life on January 8, 2024.<br>Describes the Elastic Graphics accelerator associated with your instances.
- HTTP: `POST /` with `Action=DescribeElasticGpus`
- CLI: `aws ec2 describe-elastic-gpus`
- boto3: `describe_elastic_gpus` (client `ec2`)
- IAM actions: `ec2:DescribeElasticGpus`

Request (`DescribeElasticGpusRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ElasticGpuIds` | list<string> | no |  | The Elastic Graphics accelerator IDs. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | The filters.<br>- `availability-zone` - The Availability Zone in which the Elastic Graphics accelerator resides.<br>- `elastic-gpu-health` - The status of the Elastic Graphics accelerator (`OK` \| `IMPAIRED`).<br>- `elastic-gpu-state` - The state of the Elastic Graphics accelerator (`ATTACHED`).<br>- `elastic-gpu-type` - The type of Elastic Graphics accelerator; for example, `eg1.medium`.<br>- `instance-id` - The ID of the instance to which the Elastic Graphics accelerator is associated. |
| `MaxResults` | integer | no | range 10..1000 | The maximum number of results to return in a single call. To retrieve the remaining results, make another call with the returned `NextToken` value. This value can be between 5 and 1000. |
| `NextToken` | string | no |  | The token to request the next page of results. |

Response (`DescribeElasticGpusResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ElasticGpuSet` | list<[ElasticGpus](shapes-11.md#elasticgpus)> |  | Information about the Elastic Graphics accelerators. |
| `MaxResults` | integer |  | The total number of items to return. If the total number of items available is more than the value specified in max-items then a Next-Token will be provided in the output that you can use to resume pagination. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `DescribeExportImageTasks`

- Describes the specified export image tasks or all of your export image tasks.
- HTTP: `POST /` with `Action=DescribeExportImageTasks`
- CLI: `aws ec2 describe-export-image-tasks`
- boto3: `describe_export_image_tasks` (client `ec2`)
- IAM actions: `ec2:DescribeExportImageTasks`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ExportImageTasks`, pageSize `MaxResults`

Request (`DescribeExportImageTasksRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | Filter tasks using the `task-state` filter and one of the following values: `active`, `completed`, `deleting`, or `deleted`. |
| `ExportImageTaskIds` | list<string> | no |  | The IDs of the export image tasks. |
| `MaxResults` | integer | no | range 1..500 | The maximum number of results to return in a single call. |
| `NextToken` | string | no |  | A token that indicates the next page of results. |

Response (`DescribeExportImageTasksResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ExportImageTasks` | list<[ExportImageTask](shapes-11.md#exportimagetask)> |  | Information about the export image tasks. |
| `NextToken` | string |  | The token to use to get the next page of results. This value is `null` when there are no more results to return. |

### `DescribeExportTasks`

- Describes the specified export instance tasks or all of your export instance tasks.
- HTTP: `POST /` with `Action=DescribeExportTasks`
- CLI: `aws ec2 describe-export-tasks`
- boto3: `describe_export_tasks` (client `ec2`)
- IAM actions: `ec2:DescribeExportTasks`

Request (`DescribeExportTasksRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | the filters for the export tasks. |
| `ExportTaskIds` | list<string> | no |  | The export task IDs. |

Response (`DescribeExportTasksResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ExportTasks` | list<[ExportTask](shapes-11.md#exporttask)> |  | Information about the export tasks. |

### `DescribeFastLaunchImages`

- Describe details for Windows AMIs that are configured for Windows fast launch.
- HTTP: `POST /` with `Action=DescribeFastLaunchImages`
- CLI: `aws ec2 describe-fast-launch-images`
- boto3: `describe_fast_launch_images` (client `ec2`)
- IAM actions: `ec2:DescribeFastLaunchImages`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `FastLaunchImages`, pageSize `MaxResults`

Request (`DescribeFastLaunchImagesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ImageIds` | list<string> | no |  | Specify one or more Windows AMI image IDs for the request. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | Use the following filters to streamline results.<br>- `resource-type` - The resource type for pre-provisioning.<br>- `owner-id` - The owner ID for the pre-provisioning resource.<br>- `state` - The current state of fast launching for the Windows AMI. |
| `MaxResults` | integer | no | range 0..200 | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination). |
| `NextToken` | string | no |  | The token returned from a previous paginated request. Pagination continues from the end of the items returned by the previous request. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DescribeFastLaunchImagesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FastLaunchImages` | list<[DescribeFastLaunchImagesSuccessItem](shapes-3.md#describefastlaunchimagessuccessitem)> |  | A collection of details about the fast-launch enabled Windows images that meet the requested criteria. |
| `NextToken` | string |  | The token to include in another request to get the next page of items. This value is `null` when there are no more items to return. |

### `DescribeFastSnapshotRestores`

- Describes the state of fast snapshot restores for your snapshots.
- HTTP: `POST /` with `Action=DescribeFastSnapshotRestores`
- CLI: `aws ec2 describe-fast-snapshot-restores`
- boto3: `describe_fast_snapshot_restores` (client `ec2`)
- IAM actions: `ec2:DescribeFastSnapshotRestores`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `FastSnapshotRestores`, pageSize `MaxResults`

Request (`DescribeFastSnapshotRestoresRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | The filters. The possible values are:<br>- `availability-zone`: The Availability Zone of the snapshot. For example, `us-east-2a`.<br>- `availability-zone-id`: The ID of the Availability Zone of the snapshot. For example, `use2-az1`.<br>- `owner-id`: The ID of the Amazon Web Services account that enabled fast snapshot restore on the snapshot.<br>- `snapshot-id`: The ID of the snapshot.<br>- `state`: The state of fast snapshot restores for the snapshot (`enabling` \| `optimizing` \| `enabled` \| `disabling` \| `disabled`). |
| `MaxResults` | integer | no | range 0..200 | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination). |
| `NextToken` | string | no |  | The token returned from a previous paginated request. Pagination continues from the end of the items returned by the previous request. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DescribeFastSnapshotRestoresResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FastSnapshotRestores` | list<[DescribeFastSnapshotRestoreSuccessItem](shapes-3.md#describefastsnapshotrestoresuccessitem)> |  | Information about the state of fast snapshot restores. |
| `NextToken` | string |  | The token to include in another request to get the next page of items. This value is `null` when there are no more items to return. |

### `DescribeFleetHistory`

- Describes the events for the specified EC2 Fleet during the specified time.<br>EC2 Fleet events are delayed by up to 30 seconds before they can be described. This ensures that you can query by the last evaluated time and not miss a recorded event. EC2 Fleet events are available for 48 hours.<br>For more information, see [Monitor fleet events using Amazon EventBridge](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/fleet-monitor.html) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=DescribeFleetHistory`
- CLI: `aws ec2 describe-fleet-history`
- boto3: `describe_fleet_history` (client `ec2`)
- IAM actions: `ec2:DescribeFleetHistory`

Request (`DescribeFleetHistoryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `EventType` | [FleetEventType](shapes-3.md#fleeteventtype) | no |  | The type of events to describe. By default, all events are described. |
| `MaxResults` | integer | no |  | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination). |
| `NextToken` | string | no |  | The token returned from a previous paginated request. Pagination continues from the end of the items returned by the previous request. |
| `FleetId` | string | yes |  | The ID of the EC2 Fleet. |
| `StartTime` | timestamp | yes |  | The start date and time for the events, in UTC format (for example, YYYY-MM-DDTHH:MM:SSZ). |

Response (`DescribeFleetHistoryResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `HistoryRecords` | list<[HistoryRecordEntry](shapes-3.md#historyrecordentry)> |  | Information about the events in the history of the EC2 Fleet. |
| `LastEvaluatedTime` | timestamp |  | The last date and time for the events, in UTC format (for example, YYYY-MM-DDTHH:MM:SSZ). All records up to this time were retrieved.<br>If `nextToken` indicates that there are more items, this value is not present. |
| `NextToken` | string |  | The token to include in another request to get the next page of items. This value is `null` when there are no more items to return. |
| `FleetId` | string |  | The ID of the EC Fleet. |
| `StartTime` | timestamp |  | The start date and time for the events, in UTC format (for example, YYYY-MM-DDTHH:MM:SSZ). |

### `DescribeFleetInstances`

- Describes the running instances for the specified EC2 Fleet.<br>Note:<br>Currently, `DescribeFleetInstances` does not support fleets of type `instant`. Instead, use `DescribeFleets`, specifying the `instant` fleet ID in the request.<br>For more information, see [Describe your EC2 Fleet](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/manage-ec2-fleet.html#monitor-ec2-fleet) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=DescribeFleetInstances`
- CLI: `aws ec2 describe-fleet-instances`
- boto3: `describe_fleet_instances` (client `ec2`)
- IAM actions: `ec2:DescribeFleetInstances`

Request (`DescribeFleetInstancesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `MaxResults` | integer | no |  | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination). |
| `NextToken` | string | no |  | The token returned from a previous paginated request. Pagination continues from the end of the items returned by the previous request. |
| `FleetId` | string | yes |  | The ID of the EC2 Fleet. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | The filters.<br>- `instance-type` - The instance type. |

Response (`DescribeFleetInstancesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ActiveInstances` | list<[ActiveInstance](shapes-4.md#activeinstance)> |  | The running instances. This list is refreshed periodically and might be out of date. |
| `NextToken` | string |  | The token to include in another request to get the next page of items. This value is `null` when there are no more items to return. |
| `FleetId` | string |  | The ID of the EC2 Fleet. |

### `DescribeFleets`

- Describes the specified EC2 Fleet or all of your EC2 Fleets.<br>Important:<br>If a fleet is of type `instant`, you must specify the fleet ID in the request, otherwise the fleet does not appear in the response.<br>For more information, see [Describe your EC2 Fleet](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/manage-ec2-fleet.html#monitor-ec2-fleet) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=DescribeFleets`
- CLI: `aws ec2 describe-fleets`
- boto3: `describe_fleets` (client `ec2`)
- IAM actions: `ec2:DescribeFleets`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Fleets`, pageSize `MaxResults`

Request (`DescribeFleetsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `MaxResults` | integer | no |  | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination). |
| `NextToken` | string | no |  | The token returned from a previous paginated request. Pagination continues from the end of the items returned by the previous request. |
| `FleetIds` | list<string> | no |  | The IDs of the EC2 Fleets.<br>Note:<br>If a fleet is of type `instant`, you must specify the fleet ID, otherwise it does not appear in the response. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | The filters.<br>- `activity-status` - The progress of the EC2 Fleet ( `error` \| `pending-fulfillment` \| `pending-termination` \| `fulfilled`).<br>- `excess-capacity-termination-policy` - Indicates whether to terminate running instances if the target capacity is decreased below the current EC2 Fleet size (`true` \| `false`).<br>- `fleet-state` - The state of the EC2 Fleet (`submitted` \| `active` \| `deleted` \| `failed` \| `deleted-running` \| `deleted-terminating` \| `modifying`).<br>- `replace-unhealthy-instances` - Indicates whether EC2 Fleet should replace unhealthy instances (`true` \| `false`).<br>- `type` - The type of request (`instant` \| `request` \| `maintain`). |

Response (`DescribeFleetsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | The token to include in another request to get the next page of items. This value is `null` when there are no more items to return. |
| `Fleets` | list<[FleetData](shapes-14.md#fleetdata)> |  | Information about the EC2 Fleets. |

### `DescribeFlowLogs`

- Describes one or more flow logs.<br>To view the published flow log records, you must view the log destination. For example, the CloudWatch Logs log group, the Amazon S3 bucket, or the Kinesis Data Firehose delivery stream.
- HTTP: `POST /` with `Action=DescribeFlowLogs`
- CLI: `aws ec2 describe-flow-logs`
- boto3: `describe_flow_logs` (client `ec2`)
- IAM actions: `ec2:DescribeFlowLogs`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `FlowLogs`, pageSize `MaxResults`

Request (`DescribeFlowLogsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Filter` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters.<br>- `deliver-log-status` - The status of the logs delivery (`SUCCESS` \| `FAILED`).<br>- `log-destination-type` - The type of destination for the flow log data (`cloud-watch-logs` \| `s3` \| `kinesis-data-firehose`).<br>- `flow-log-id` - The ID of the flow log.<br>- `log-group-name` - The name of the log group.<br>- `resource-id` - The ID of the VPC, subnet, or network interface.<br>- `traffic-type` - The type of traffic (`ACCEPT` \| `REJECT` \| `ALL`).<br>- `tag`:\<key> - The key/value combination of a tag assigned to the resource. Use the tag key in the filter name and the tag value as the filter value. For example, to find all resources that have a tag with the key `Owner` and the value `TeamA`, specify `tag:Owner` for the filter name and `TeamA` for the filter value.<br>- `tag-key` - The key of a tag assigned to the resource. Use this filter to find all resources assigned a tag with a specific key, regardless of the tag value. |
| `FlowLogIds` | list<string> | no |  | One or more flow log IDs.<br>Constraint: Maximum of 1000 flow log IDs. |
| `MaxResults` | integer | no |  | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination). |
| `NextToken` | string | no |  | The token to request the next page of items. Pagination continues from the end of the items returned by the previous request. |

Response (`DescribeFlowLogsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FlowLogs` | list<[FlowLog](shapes-12.md#flowlog)> |  | Information about the flow logs. |
| `NextToken` | string |  | The token to request the next page of items. This value is `null` when there are no more items to return. |

### `DescribeFpgaImageAttribute`

- Describes the specified attribute of the specified Amazon FPGA Image (AFI).
- HTTP: `POST /` with `Action=DescribeFpgaImageAttribute`
- CLI: `aws ec2 describe-fpga-image-attribute`
- boto3: `describe_fpga_image_attribute` (client `ec2`)
- IAM actions: `ec2:DescribeFpgaImageAttribute`

Request (`DescribeFpgaImageAttributeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `FpgaImageId` | string | yes |  | The ID of the AFI. |
| `Attribute` | [FpgaImageAttributeName](shapes-3.md#fpgaimageattributename) | yes |  | The AFI attribute. |

Response (`DescribeFpgaImageAttributeResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FpgaImageAttribute` | [FpgaImageAttribute](shapes-8.md#fpgaimageattribute) |  | Information about the attribute. |

### `DescribeFpgaImages`

- Describes the Amazon FPGA Images (AFIs) available to you. These include public AFIs, private AFIs that you own, and AFIs owned by other Amazon Web Services accounts for which you have load permissions.
- HTTP: `POST /` with `Action=DescribeFpgaImages`
- CLI: `aws ec2 describe-fpga-images`
- boto3: `describe_fpga_images` (client `ec2`)
- IAM actions: `ec2:DescribeFpgaImages`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `FpgaImages`, pageSize `MaxResults`

Request (`DescribeFpgaImagesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `FpgaImageIds` | list<string> | no |  | The AFI IDs. |
| `Owners` | list<string> | no |  | Filters the AFI by owner. Specify an Amazon Web Services account ID, `self` (owner is the sender of the request), or an Amazon Web Services owner alias (valid values are `amazon` \| `aws-marketplace`). |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | The filters.<br>- `create-time` - The creation time of the AFI.<br>- `fpga-image-id` - The FPGA image identifier (AFI ID).<br>- `fpga-image-global-id` - The global FPGA image identifier (AGFI ID).<br>- `name` - The name of the AFI.<br>- `owner-id` - The Amazon Web Services account ID of the AFI owner.<br>- `product-code` - The product code.<br>- `shell-version` - The version of the Amazon Web Services Shell that was used to create the bitstream.<br>- `state` - The state of the AFI (`pending` \| `failed` \| `available` \| `unavailable`).<br>- `tag`:\<key> - The key/value combination of a tag assigned to the resource. Use the tag key in the filter name and the tag value as the filter value. For example, to find all resources that have a tag with the key `Owner` and the value `TeamA`, specify `tag:Owner` for the filter name and `TeamA` for the filter value.<br>- `tag-key` - The key of a tag assigned to the resource. Use this filter to find all resources assigned a tag with a specific key, regardless of the tag value.<br>- `update-time` - The time of the most recent update. |
| `NextToken` | string | no |  | The token to retrieve the next page of results. |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of results to return in a single call. |

Response (`DescribeFpgaImagesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FpgaImages` | list<[FpgaImage](shapes-11.md#fpgaimage)> |  | Information about the FPGA images. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `DescribeHostReservationOfferings`

- Describes the Dedicated Host reservations that are available to purchase.<br>The results describe all of the Dedicated Host reservation offerings, including offerings that might not match the instance family and Region of your Dedicated Hosts. When purchasing an offering, ensure that the instance family and Region of the offering matches that of the Dedicated Hosts with which it is to be associated. For more information about supported instance types, see [Dedicated Hosts](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/dedicated-hosts-overview.html) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=DescribeHostReservationOfferings`
- CLI: `aws ec2 describe-host-reservation-offerings`
- boto3: `describe_host_reservation_offerings` (client `ec2`)
- IAM actions: `ec2:DescribeHostReservationOfferings`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `OfferingSet`, pageSize `MaxResults`

Request (`DescribeHostReservationOfferingsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filter` | list<[Filter](shapes-3.md#filter)> | no |  | The filters.<br>- `instance-family` - The instance family of the offering (for example, `m4`).<br>- `payment-option` - The payment option (`NoUpfront` \| `PartialUpfront` \| `AllUpfront`). |
| `MaxDuration` | integer | no |  | This is the maximum duration of the reservation to purchase, specified in seconds. Reservations are available in one-year and three-year terms. The number of seconds specified must be the number of seconds in a year (365x24x60x60) times one of the supported durations (1 or 3). For example, specify 94608000 for three years. |
| `MaxResults` | integer | no | range 5..500 | The maximum number of results to return for the request in a single page. The remaining results can be seen by sending another request with the returned `nextToken` value. This value can be between 5 and 500. If `maxResults` is given a larger value than 500, you receive an error. |
| `MinDuration` | integer | no |  | This is the minimum duration of the reservation you'd like to purchase, specified in seconds. Reservations are available in one-year and three-year terms. The number of seconds specified must be the number of seconds in a year (365x24x60x60) times one of the supported durations (1 or 3). For example, specify 31536000 for one year. |
| `NextToken` | string | no |  | The token to use to retrieve the next page of results. |
| `OfferingId` | string | no |  | The ID of the reservation offering. |

Response (`DescribeHostReservationOfferingsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |
| `OfferingSet` | list<[HostOffering](shapes-8.md#hostoffering)> |  | Information about the offerings. |

### `DescribeHostReservations`

- Describes reservations that are associated with Dedicated Hosts in your account.
- HTTP: `POST /` with `Action=DescribeHostReservations`
- CLI: `aws ec2 describe-host-reservations`
- boto3: `describe_host_reservations` (client `ec2`)
- IAM actions: `ec2:DescribeHostReservations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `HostReservationSet`, pageSize `MaxResults`

Request (`DescribeHostReservationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filter` | list<[Filter](shapes-3.md#filter)> | no |  | The filters.<br>- `instance-family` - The instance family (for example, `m4`).<br>- `payment-option` - The payment option (`NoUpfront` \| `PartialUpfront` \| `AllUpfront`).<br>- `state` - The state of the reservation (`payment-pending` \| `payment-failed` \| `active` \| `retired`).<br>- `tag:<key>` - The key/value combination of a tag assigned to the resource. Use the tag key in the filter name and the tag value as the filter value. For example, to find all resources that have a tag with the key `Owner` and the value `TeamA`, specify `tag:Owner` for the filter name and `TeamA` for the filter value.<br>- `tag-key` - The key of a tag assigned to the resource. Use this filter to find all resources assigned a tag with a specific key, regardless of the tag value. |
| `HostReservationIdSet` | list<string> | no |  | The host reservation IDs. |
| `MaxResults` | integer | no |  | The maximum number of results to return for the request in a single page. The remaining results can be seen by sending another request with the returned `nextToken` value. This value can be between 5 and 500. If `maxResults` is given a larger value than 500, you receive an error. |
| `NextToken` | string | no |  | The token to use to retrieve the next page of results. |

Response (`DescribeHostReservationsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `HostReservationSet` | list<[HostReservation](shapes-11.md#hostreservation)> |  | Details about the reservation's configuration. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `DescribeHosts`

- Describes the specified Dedicated Hosts or all your Dedicated Hosts.<br>The results describe only the Dedicated Hosts in the Region you're currently using. All listed instances consume capacity on your Dedicated Host. Dedicated Hosts that have recently been released are listed with the state `released`.
- HTTP: `POST /` with `Action=DescribeHosts`
- CLI: `aws ec2 describe-hosts`
- boto3: `describe_hosts` (client `ec2`)
- IAM actions: `ec2:DescribeHosts`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Hosts`, pageSize `MaxResults`

Request (`DescribeHostsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HostIds` | list<string> | no |  | The IDs of the Dedicated Hosts. The IDs are used for targeted instance launches. |
| `NextToken` | string | no |  | The token to use to retrieve the next page of results. |
| `MaxResults` | integer | no |  | The maximum number of results to return for the request in a single page. The remaining results can be seen by sending another request with the returned `nextToken` value. This value can be between 5 and 500. If `maxResults` is given a larger value than 500, you receive an error.<br>You cannot specify this parameter and the host IDs parameter in the same request. |
| `Filter` | list<[Filter](shapes-3.md#filter)> | no |  | The filters.<br>- `auto-placement` - Whether auto-placement is enabled or disabled (`on` \| `off`).<br>- `availability-zone` - The Availability Zone of the host.<br>- `client-token` - The idempotency token that you provided when you allocated the host.<br>- `host-reservation-id` - The ID of the reservation assigned to this host.<br>- `instance-type` - The instance type size that the Dedicated Host is configured to support.<br>- `state` - The allocation state of the Dedicated Host (`available` \| `under-assessment` \| `permanent-failure` \| `released` \| `released-permanent-failure`).<br>- `tag-key` - The key of a tag assigned to the resource. Use this filter to find all resources assigned a tag with a specific key, regardless of the tag value. |

Response (`DescribeHostsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Hosts` | list<[Host](shapes-11.md#host)> |  | Information about the Dedicated Hosts. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `DescribeIamInstanceProfileAssociations`

- Describes your IAM instance profile associations.
- HTTP: `POST /` with `Action=DescribeIamInstanceProfileAssociations`
- CLI: `aws ec2 describe-iam-instance-profile-associations`
- boto3: `describe_iam_instance_profile_associations` (client `ec2`)
- IAM actions: `ec2:DescribeIamInstanceProfileAssociations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `IamInstanceProfileAssociations`, pageSize `MaxResults`

Request (`DescribeIamInstanceProfileAssociationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssociationIds` | list<string> | no |  | The IAM instance profile associations. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | The filters.<br>- `instance-id` - The ID of the instance.<br>- `state` - The state of the association (`associating` \| `associated` \| `disassociating`). |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination). |
| `NextToken` | string | no |  | The token returned from a previous paginated request. Pagination continues from the end of the items returned by the previous request. |

Response (`DescribeIamInstanceProfileAssociationsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IamInstanceProfileAssociations` | list<[IamInstanceProfileAssociation](shapes-4.md#iaminstanceprofileassociation)> |  | Information about the IAM instance profile associations. |
| `NextToken` | string |  | The token to include in another request to get the next page of items. This value is `null` when there are no more items to return. |

Example from the model (`smithy.api#examples` of `DescribeIamInstanceProfileAssociations`, lines 45651-45672 of the model file, verbatim): To describe an IAM instance profile association

```json
          {
            "title": "To describe an IAM instance profile association",
            "documentation": "This example describes the specified IAM instance profile association.",
            "input": {
              "AssociationIds": [
                "iip-assoc-0db249b1f25fa24b8"
              ]
            },
            "output": {
              "IamInstanceProfileAssociations": [
                {
                  "InstanceId": "i-09eb09efa73ec1dee",
                  "State": "associated",
                  "AssociationId": "iip-assoc-0db249b1f25fa24b8",
                  "IamInstanceProfile": {
                    "Id": "AIPAJVQN4F5WVLGCJDRGM",
                    "Arn": "arn:aws:iam::123456789012:instance-profile/admin-role"
                  }
                }
              ]
            }
          }
```

### `DescribeIdFormat`

- Describes the ID format settings for your resources on a per-Region basis, for example, to view which resource types are enabled for longer IDs. This request only returns information about resource types whose ID formats can be modified; it does not return information about other resource types.<br>The following resource types support longer IDs: `bundle` | `conversion-task` | `customer-gateway` | `dhcp-options` | `elastic-ip-allocation` | `elastic-ip-association` | `export-task` | `flow-log` | `image` | `import-task` | `instance` | `internet-gateway` | `network-acl` | `network-acl-association` | `network-interface` | `network-interface-attachment` | `prefix-list` | `reservation` | `route-table` | `route-table-association` | `security-group` | `snapshot` | `subnet` | `subnet-cidr-block-association` | `volume` | `vpc` | `vpc-cidr-block-association` | `vpc-endpoint` | `vpc-peering-connection` | `vpn-connection` | `vpn-gateway`.<br>These settings apply to the IAM user who makes the request; they do not apply to the entire Amazon Web Services account. By default, an IAM user defaults to the same settings as the root user, unless they explicitly override the settings by running the ModifyIdFormat command. Resources created with longer IDs are visible to all IAM users, regardless of these settings and provided that they have permission to use the relevant `Describe` command for the resource type.
- HTTP: `POST /` with `Action=DescribeIdFormat`
- CLI: `aws ec2 describe-id-format`
- boto3: `describe_id_format` (client `ec2`)
- IAM actions: `ec2:DescribeIdFormat`

Request (`DescribeIdFormatRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Resource` | string | no |  | The type of resource: `bundle` \| `conversion-task` \| `customer-gateway` \| `dhcp-options` \| `elastic-ip-allocation` \| `elastic-ip-association` \| `export-task` \| `flow-log` \| `image` \| `import-task` \| `instance` \| `internet-gateway` \| `network-acl` \| `network-acl-association` \| `network-interface` \| `network-interface-attachment` \| `prefix-list` \| `reservation` \| `route-table` \| `route-table-association` \| `security-group` \| `snapshot` \| `subnet` \| `subnet-cidr-block-association` \| `volume` \| `vpc` \| `vpc-cidr-block-association` \| `vpc-endpoint` \| `vpc-peering-connection` \| `vpn-connection` \| `vpn-gateway` |

Response (`DescribeIdFormatResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Statuses` | list<[IdFormat](shapes-4.md#idformat)> |  | Information about the ID format for the resource. |

### `DescribeIdentityIdFormat`

- Describes the ID format settings for resources for the specified IAM user, IAM role, or root user. For example, you can view the resource types that are enabled for longer IDs. This request only returns information about resource types whose ID formats can be modified; it does not return information about other resource types. For more information, see [Resource IDs](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/resource-ids.html) in the Amazon Elastic Compute Cloud User Guide.<br>The following resource types support longer IDs: `bundle` | `conversion-task` | `customer-gateway` | `dhcp-options` | `elastic-ip-allocation` | `elastic-ip-association` | `export-task` | `flow-log` | `image` | `import-task` | `instance` | `internet-gateway` | `network-acl` | `network-acl-association` | `network-interface` | `network-interface-attachment` | `prefix-list` | `reservation` | `route-table` | `route-table-association` | `security-group` | `snapshot` | `subnet` | `subnet-cidr-block-association` | `volume` | `vpc` | `vpc-cidr-block-association` | `vpc-endpoint` | `vpc-peering-connection` | `vpn-connection` | `vpn-gateway`.<br>These settings apply to the principal specified in the request. They do not apply to the principal that makes the request.
- HTTP: `POST /` with `Action=DescribeIdentityIdFormat`
- CLI: `aws ec2 describe-identity-id-format`
- boto3: `describe_identity_id_format` (client `ec2`)
- IAM actions: `ec2:DescribeIdentityIdFormat`

Request (`DescribeIdentityIdFormatRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Resource` | string | no |  | The type of resource: `bundle` \| `conversion-task` \| `customer-gateway` \| `dhcp-options` \| `elastic-ip-allocation` \| `elastic-ip-association` \| `export-task` \| `flow-log` \| `image` \| `import-task` \| `instance` \| `internet-gateway` \| `network-acl` \| `network-acl-association` \| `network-interface` \| `network-interface-attachment` \| `prefix-list` \| `reservation` \| `route-table` \| `route-table-association` \| `security-group` \| `snapshot` \| `subnet` \| `subnet-cidr-block-association` \| `volume` \| `vpc` \| `vpc-cidr-block-association` \| `vpc-endpoint` \| `vpc-peering-connection` \| `vpn-connection` \| `vpn-gateway` |
| `PrincipalArn` | string | yes |  | The ARN of the principal, which can be an IAM role, IAM user, or the root user. |

Response (`DescribeIdentityIdFormatResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Statuses` | list<[IdFormat](shapes-4.md#idformat)> |  | Information about the ID format for the resources. |

### `DescribeImageAttribute`

- Describes the specified attribute of the specified AMI. You can specify only one attribute at a time.<br>Note:<br>The order of the elements in the response, including those within nested structures, might vary. Applications should not assume the elements appear in a particular order.
- HTTP: `POST /` with `Action=DescribeImageAttribute`
- CLI: `aws ec2 describe-image-attribute`
- boto3: `describe_image_attribute` (client `ec2`)
- IAM actions: `ec2:DescribeImageAttribute`

Request (`DescribeImageAttributeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Attribute` | [ImageAttributeName](shapes-4.md#imageattributename) | yes |  | The AMI attribute.<br>Note: The `blockDeviceMapping` attribute is deprecated. Using this attribute returns the `Client.AuthFailure` error. To get information about the block device mappings for an AMI, describe the image instead. |
| `ImageId` | string | yes |  | The ID of the AMI. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`ImageAttribute`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Description` | [AttributeValue](shapes-1.md#attributevalue) |  | A description for the AMI. |
| `KernelId` | [AttributeValue](shapes-1.md#attributevalue) |  | The kernel ID. |
| `RamdiskId` | [AttributeValue](shapes-1.md#attributevalue) |  | The RAM disk ID. |
| `SriovNetSupport` | [AttributeValue](shapes-1.md#attributevalue) |  | Indicates whether enhanced networking with the Intel 82599 Virtual Function interface is enabled. |
| `BootMode` | [AttributeValue](shapes-1.md#attributevalue) |  | The boot mode. |
| `TpmSupport` | [AttributeValue](shapes-1.md#attributevalue) |  | If the image is configured for NitroTPM support, the value is `v2.0`. |
| `UefiData` | [AttributeValue](shapes-1.md#attributevalue) |  | Base64 representation of the non-volatile UEFI variable store. To retrieve the UEFI data, use the [GetInstanceUefiData](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_GetInstanceUefiData) command. You can inspect and modify the UEFI data by using the [python-uefivars tool](https://github.com/awslabs/python-uefivars) on GitHub. For more information, see [UEFI Secure Boot for Amazon EC2 instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/uefi-secure-boot.html) in the Amazon EC2 User Guide. |
| `LastLaunchedTime` | [AttributeValue](shapes-1.md#attributevalue) |  | The date and time, in [ISO 8601 date-time format](http://www.iso.org/iso/iso8601), when the AMI was last used to launch an EC2 instance. When the AMI is used to launch an instance, there is a 24-hour delay before that usage is reported.<br>Note:<br>`lastLaunchedTime` data is available starting April 2017. |
| `ImdsSupport` | [AttributeValue](shapes-1.md#attributevalue) |  | If `v2.0`, it indicates that IMDSv2 is specified in the AMI. Instances launched from this AMI will have `HttpTokens` automatically set to `required` so that, by default, the instance requires that IMDSv2 is used when requesting instance metadata. In addition, `HttpPutResponseHopLimit` is set to `2`. For more information, see [Configure the AMI](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/configuring-IMDS-new-instances.html#configure-IMDS-new-instances-ami-configuration) in the Amazon EC2 User Guide. |
| `DeregistrationProtection` | [AttributeValue](shapes-1.md#attributevalue) |  | Indicates whether deregistration protection is enabled for the AMI. |
| `ImageId` | string |  | The ID of the AMI. |
| `LaunchPermissions` | list<[LaunchPermission](shapes-8.md#launchpermission)> |  | The launch permissions. |
| `ProductCodes` | list<[ProductCode](shapes-8.md#productcode)> |  | The product codes. |
| `BlockDeviceMappings` | list<[BlockDeviceMapping](shapes-14.md#blockdevicemapping)> |  | The block device mapping entries. |

Example from the model (`smithy.api#examples` of `DescribeImageAttribute`, lines 45856-45871 of the model file, verbatim): To describe the launch permissions for an AMI

```json
          {
            "title": "To describe the launch permissions for an AMI",
            "documentation": "This example describes the launch permissions for the specified AMI.",
            "input": {
              "Attribute": "launchPermission",
              "ImageId": "ami-5731123e"
            },
            "output": {
              "ImageId": "ami-5731123e",
              "LaunchPermissions": [
                {
                  "UserId": "123456789012"
                }
              ]
            }
          }
```

### `DescribeImageReferences`

- Describes your Amazon Web Services resources that are referencing the specified images.<br>For more information, see [Identify your resources referencing specified AMIs](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-ami-references.html) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=DescribeImageReferences`
- CLI: `aws ec2 describe-image-references`
- boto3: `describe_image_references` (client `ec2`)
- IAM actions: `ec2:DescribeImageReferences`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ImageReferences`, pageSize `MaxResults`

Request (`DescribeImageReferencesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ImageIds` | list<string> | yes | length 1..10 | The IDs of the images to check for resource references. |
| `IncludeAllResourceTypes` | boolean | no |  | Specifies whether to check all supported Amazon Web Services resource types for image references. When specified, default values are applied for `ResourceTypeOptions`. For the default values, see [How AMI reference checks work](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-ami-references.html#how-ami-references-works) in the Amazon EC2 User Guide. If you also specify `ResourceTypes` with `ResourceTypeOptions`, your specified values override the default values.<br>Supported resource types: `ec2:Instance` \| `ec2:LaunchTemplate` \| `ssm:Parameter` \| `imagebuilder:ImageRecipe` \| `imagebuilder:ContainerRecipe`<br>Either `IncludeAllResourceTypes` or `ResourceTypes` must be specified. |
| `ResourceTypes` | list<[ResourceTypeRequest](shapes-9.md#resourcetyperequest)> | no |  | The Amazon Web Services resource types to check for image references.<br>Either `IncludeAllResourceTypes` or `ResourceTypes` must be specified. |
| `NextToken` | string | no |  | The token returned from a previous paginated request. Pagination continues from the end of the items returned by the previous request. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `MaxResults` | integer | no | range 5.. | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination). |

Response (`DescribeImageReferencesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | The token to include in another request to get the next page of items. This value is `null` when there are no more items to return. |
| `ImageReferences` | list<[ImageReference](shapes-4.md#imagereference)> |  | The resources that are referencing the specified images. |

### `DescribeImageUsageReportEntries`

- Describes the entries in image usage reports, showing how your images are used across other Amazon Web Services accounts.<br>For more information, see [View your AMI usage](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/your-ec2-ami-usage.html) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=DescribeImageUsageReportEntries`
- CLI: `aws ec2 describe-image-usage-report-entries`
- boto3: `describe_image_usage_report_entries` (client `ec2`)
- IAM actions: `ec2:DescribeImageUsageReportEntries`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ImageUsageReportEntries`, pageSize `MaxResults`

Request (`DescribeImageUsageReportEntriesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ImageIds` | list<string> | no | length 0..200 | The IDs of the images for filtering the report entries. If specified, only report entries containing these images are returned. |
| `ReportIds` | list<string> | no | length 0..200 | The IDs of the usage reports. |
| `NextToken` | string | no |  | The token returned from a previous paginated request. Pagination continues from the end of the items returned by the previous request. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | The filters.<br>- `account-id` - A 12-digit Amazon Web Services account ID.<br>- `creation-time` - The time when the report was created, in the ISO 8601 format in the UTC time zone (YYYY-MM-DDThh:mm:ss.sssZ), for example, `2025-11-29T11:04:43.305Z`. You can use a wildcard (`*`), for example, `2025-11-29T*`, which matches an entire day.<br>- `resource-type` - The resource type (`ec2:Instance` \| `ec2:LaunchTemplate` \| `imagebuilder:ImageRecipe` \| `imagebuilder:ContainerRecipe`). |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `MaxResults` | integer | no | range 1.. | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination). |

Response (`DescribeImageUsageReportEntriesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | The token to include in another request to get the next page of items. This value is `null` when there are no more items to return. |
| `ImageUsageReportEntries` | list<[ImageUsageReportEntry](shapes-4.md#imageusagereportentry)> |  | The content of the usage reports. |

### `DescribeImageUsageReports`

- Describes the configuration and status of image usage reports, filtered by report IDs or image IDs.<br>For more information, see [View your AMI usage](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/your-ec2-ami-usage.html) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=DescribeImageUsageReports`
- CLI: `aws ec2 describe-image-usage-reports`
- boto3: `describe_image_usage_reports` (client `ec2`)
- IAM actions: `ec2:DescribeImageUsageReports`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ImageUsageReports`, pageSize `MaxResults`

Request (`DescribeImageUsageReportsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ImageIds` | list<string> | no | length 0..200 | The IDs of the images for filtering the reports. If specified, only reports containing these images are returned. |
| `ReportIds` | list<string> | no | length 0..200 | The IDs of the image usage reports. |
| `NextToken` | string | no |  | The token returned from a previous paginated request. Pagination continues from the end of the items returned by the previous request. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | The filters.<br>- `creation-time` - The time when the report was created, in the ISO 8601 format in the UTC time zone (YYYY-MM-DDThh:mm:ss.sssZ), for example, `2025-11-29T11:04:43.305Z`. You can use a wildcard (`*`), for example, `2025-11-29T*`, which matches an entire day.<br>- `state` - The state of the report (`available` \| `pending` \| `error`).<br>- `tag:<key>` - The key/value combination of a tag assigned to the resource. Use the tag key in the filter name and the tag value as the filter value. For example, to find all resources that have a tag with the key `Owner` and the value `TeamA`, specify `tag:Owner` for the filter name and `TeamA` for the filter value.<br>- `tag-key` - The key of a tag assigned to the resource. Use this filter to find all resources assigned a tag with a specific key, regardless of the tag value. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `MaxResults` | integer | no | range 1.. | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination). |

Response (`DescribeImageUsageReportsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | The token to include in another request to get the next page of items. This value is `null` when there are no more items to return. |
| `ImageUsageReports` | list<[ImageUsageReport](shapes-11.md#imageusagereport)> |  | The image usage reports. |

### `DescribeImages`

- Describes the specified images (AMIs, AKIs, and ARIs) available to you or all of the images available to you.<br>The images available to you include public images, private images that you own, and private images owned by other Amazon Web Services accounts for which you have explicit launch permissions.<br>Recently deregistered images appear in the returned results for a short interval and then return empty results. After all instances that reference a deregistered AMI are terminated, specifying the ID of the image will eventually return an error indicating that the AMI ID cannot be found.<br>When Allowed AMIs is set to `enabled`, only allowed images are returned in the results, with the `imageAllowed` field set to `true` for each image. In `audit-mode`, the `imageAllowed` field is set to `true` for images that meet the account's Allowed AMIs criteria, and `false` for images that don't meet the criteria. For more information, see [Allowed AMIs](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-allowed-amis.html).<br>The Amazon EC2 API follows an eventual consistency model. This means that the result of an API command you run that creates or modifies resources might not be immediately available to all subsequent commands you run. For guidance on how to manage eventual consistency, see [Eventual consistency in the Amazon EC2 API](https://docs.aws.amazon.com/ec2/latest/devguide/eventual-consistency.html) in the Amazon EC2 Developer Guide.<br>Important:<br>We strongly recommend using only paginated requests. Unpaginated requests are susceptible to throttling and timeouts.<br>Note:<br>The order of the elements in the response, including those within nested structures, might vary. Applications should not assume the elements appear in a particular order.
- HTTP: `POST /` with `Action=DescribeImages`
- CLI: `aws ec2 describe-images`
- boto3: `describe_images` (client `ec2`)
- IAM actions: `ec2:DescribeImages`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Images`, pageSize `MaxResults`

Request (`DescribeImagesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExecutableUsers` | list<string> | no |  | Scopes the images by users with explicit launch permissions. Specify an Amazon Web Services account ID, `self` (the sender of the request), or `all` (public AMIs).<br>- If you specify an Amazon Web Services account ID that is not your own, only AMIs shared with that specific Amazon Web Services account ID are returned. However, AMIs that are shared with the account’s organization or organizational unit (OU) are not returned.<br>- If you specify `self` or your own Amazon Web Services account ID, AMIs shared with your account are returned. In addition, AMIs that are shared with the organization or OU of which you are member are also returned.<br>- If you specify `all`, all public AMIs are returned. |
| `ImageIds` | list<string> | no |  | The image IDs.<br>Default: Describes all images available to you. |
| `Owners` | list<string> | no |  | Scopes the results to images with the specified owners. You can specify a combination of Amazon Web Services account IDs, `self`, `amazon`, `aws-backup-vault`, and `aws-marketplace`. If you omit this parameter, the results include all images for which you have launch permissions, regardless of ownership. |
| `IncludeDeprecated` | boolean | no |  | Specifies whether to include deprecated AMIs.<br>Default: No deprecated AMIs are included in the response.<br>Note:<br>If you are the AMI owner, all deprecated AMIs appear in the response regardless of what you specify for this parameter. |
| `IncludeDisabled` | boolean | no |  | Specifies whether to include disabled AMIs.<br>Default: No disabled AMIs are included in the response. |
| `MaxResults` | integer | no |  | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination). |
| `NextToken` | string | no |  | The token returned from a previous paginated request. Pagination continues from the end of the items returned by the previous request. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | The filters.<br>- `architecture` - The image architecture (`i386` \| `x86_64` \| `arm64` \| `x86_64_mac` \| `arm64_mac`).<br>- `block-device-mapping.delete-on-termination` - A Boolean value that indicates whether the Amazon EBS volume is deleted on instance termination.<br>- `block-device-mapping.device-name` - The device name specified in the block device mapping (for example, `/dev/sdh` or `xvdh`).<br>- `block-device-mapping.snapshot-id` - The ID of the snapshot used for the Amazon EBS volume.<br>- `block-device-mapping.volume-size` - The volume size of the Amazon EBS volume, in GiB.<br>- `block-device-mapping.volume-type` - The volume type of the Amazon EBS volume (`io1` \| `io2` \| `io2a` \| `gp2` \| `gp3` \| `gp3a` \| `sc1`\| `st1` \| `standard`).<br>- `block-device-mapping.encrypted` - A Boolean that indicates whether the Amazon EBS volume is encrypted.<br>- `boot-mode` – The boot mode of the image (`legacy-bios` \| `uefi` \| `uefi-preferred`).<br>- `creation-date` - The time when the image was created, in the ISO 8601 format in the UTC time zone (YYYY-MM-DDThh:mm:ss.sssZ), for example, `2021-09-29T11:04:43.305Z`. You can use a wildcard (`*`), for example, `2021-09-29T*`, which matches an entire day.<br>- `description` - The description of the image (provided during image creation).<br>- `ena-support` - A Boolean that indicates whether enhanced networking with ENA is enabled.<br>- `free-tier-eligible` - A Boolean that indicates whether this image can be used under the Amazon Web Services Free Tier (`true` \| `false`).<br>- `hypervisor` - The hypervisor type (`ovm` \| `xen`).<br>- `image-allowed` - A Boolean that indicates whether the image meets the criteria specified for Allowed AMIs.<br>- `image-id` - The ID of the image.<br>- `image-watermark.source-image-creation-time` - The creation date of the source AMI, in the ISO 8601 format in the UTC time zone (`YYYY-MM-DDTHH:MM:SS.ssssss+HH:MM`). You can use a wildcard (`*`), for example, `2021-09-29T*`, which matches an entire day.<br>- `image-watermark.source-image-id` - The ID of the AMI to which the watermark was originally attached.<br>- `image-watermark.source-image-region` - The Region where the watermark was originally attached.<br>- `image-watermark.watermark-creation-time` - The date and time the watermark was attached to the AMI, in the ISO 8601 format in the UTC time zone (`YYYY-MM-DDTHH:MM:SS.ssssss+HH:MM`). You can use a wildcard (`*`), for example, `2021-09-29T*`, which matches an entire day.<br>- `image-watermark.watermark-key` - The watermark identifier, in `accountId:watermarkName` format (for example, `123456789012:approvedAmi`).<br>- `image-type` - The image type (`machine` \| `kernel` \| `ramdisk`).<br>- `instance-type-specification.supported-instance-type` – The instance types that are compatible with the AMI, as specified by the AMI owner. Values can be individual instance types (for example, `t3.micro`) or wildcard patterns that match multiple instance types (for example, `t3.*`).<br>- `instance-type-specification.unsupported-instance-type` – The instance types that are not compatible with the AMI, as specified by the AMI owner. Values can be individual instance types (for example, `t3.micro`) or wildcard patterns that match multiple instance types (for example, `t3.*`).<br>- `is-public` - A Boolean that indicates whether the image is public.<br>- `kernel-id` - The kernel ID.<br>- `manifest-location` - The location of the image manifest.<br>- `name` - The name of the AMI (provided during image creation).<br>- `owner-alias` - The owner alias (`amazon` \| `aws-backup-vault` \| `aws-marketplace`). The valid aliases are defined in an Amazon-maintained list. This is not the Amazon Web Services account alias that can be set using the IAM console. We recommend that you use the Owner request parameter instead of this filter.<br>- `owner-id` - The Amazon Web Services account ID of the owner. We recommend that you use the Owner request parameter instead of this filter.<br>- `owner-organization-path` - The organization path of the owning account, in the format of the `aws:PrincipalOrgPaths` condition key (for example, `o-123/r-xxx/ou-def/ou-abc/`).<br>- `platform` - The platform. The only supported value is `windows`.<br>- `product-code` - The product code.<br>- `product-code.type` - The type of the product code (`marketplace`).<br>- `public-ssm-parameter-name` - The name of a public Systems Manager parameter associated with the AMI. The parameter must be in a trusted Amazon Web Services namespace under `aws/service/`. Returns all AMIs that have ever been associated with the parameter, including previous versions.<br>- `ramdisk-id` - The RAM disk ID.<br>- `root-device-name` - The device name of the root device volume (for example, `/dev/sda1`).<br>- `root-device-type` - The type of the root device volume (`ebs` \| `instance-store`).<br>- `scan-result.critical-fix-available-since` - The earliest date and time, in the ISO 8601 format in the UTC time zone (YYYY-MM-DDThh:mm:ss.sssZ), at which Amazon Inspector reported a fix as available for a `critical` severity finding on the AMI.<br>- `scan-result.finding-scan-date` - The date and time, in the ISO 8601 format in the UTC time zone (YYYY-MM-DDThh:mm:ss.sssZ), of the most recent Amazon Inspector scan of the AMI.<br>- `scan-result.high-fix-available-since` - The earliest date and time, in the ISO 8601 format in the UTC time zone (YYYY-MM-DDThh:mm:ss.sssZ), at which Amazon Inspector reported a fix as available for a `high` severity finding on the AMI.<br>- `scan-result.highest-finding-severity-label` - The highest severity among the AMI's Amazon Inspector findings, whether or not a fix is available. The valid values are the following Amazon Inspector severity levels:<br>- `informational` - CVSS score of 0.<br>- `low` - CVSS score of 0.1 to 3.9.<br>- `medium` - CVSS score of 4.0 to 6.9.<br>- `high` - CVSS score of 7.0 to 8.9.<br>- `critical` - CVSS score of 9.0 to 10.0.<br>- `scan-result.informational-fix-available-since` - The earliest date and time, in the ISO 8601 format in the UTC time zone (YYYY-MM-DDThh:mm:ss.sssZ), at which Amazon Inspector reported a fix as available for an `informational` severity finding on the AMI.<br>- `scan-result.low-fix-available-since` - The earliest date and time, in the ISO 8601 format in the UTC time zone (YYYY-MM-DDThh:mm:ss.sssZ), at which Amazon Inspector reported a fix as available for a `low` severity finding on the AMI.<br>- `scan-result.medium-fix-available-since` - The earliest date and time, in the ISO 8601 format in the UTC time zone (YYYY-MM-DDThh:mm:ss.sssZ), at which Amazon Inspector reported a fix as available for a `medium` severity finding on the AMI.<br>- `source-image-id` - The ID of the source AMI from which the AMI was created.<br>- `source-image-region` - The Region of the source AMI.<br>- `source-instance-id` - The ID of the instance that the AMI was created from if the AMI was created using CreateImage. This filter is applicable only if the AMI was created using [CreateImage](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_CreateImage.html).<br>- `state` - The state of the image (`available` \| `pending` \| `failed`).<br>- `state-reason-code` - The reason code for the state change.<br>- `state-reason-message` - The message for the state change.<br>- `sriov-net-support` - A value of `simple` indicates that enhanced networking with the Intel 82599 VF interface is enabled.<br>- `tag:<key>` - The key/value combination of a tag assigned to the resource. Use the tag key in the filter name and the tag value as the filter value. For example, to find all resources that have a tag with the key `Owner` and the value `TeamA`, specify `tag:Owner` for the filter name and `TeamA` for the filter value.<br>- `tag-key` - The key of a tag assigned to the resource. Use this filter to find all resources assigned a tag with a specific key, regardless of the tag value.<br>- `virtualization-type` - The virtualization type (`paravirtual` \| `hvm`). |

Response (`DescribeImagesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | The token to include in another request to get the next page of items. This value is `null` when there are no more items to return. |
| `Images` | list<[Image](shapes-14.md#image)> |  | Information about the images. |

Example from the model (`smithy.api#examples` of `DescribeImages`, lines 46262-46301 of the model file, verbatim): To describe an AMI

```json
          {
            "title": "To describe an AMI",
            "documentation": "This example describes the specified AMI.",
            "input": {
              "ImageIds": [
                "ami-5731123e"
              ]
            },
            "output": {
              "Images": [
                {
                  "VirtualizationType": "paravirtual",
                  "Name": "My server",
                  "Hypervisor": "xen",
                  "ImageId": "ami-5731123e",
                  "RootDeviceType": "ebs",
                  "State": "available",
                  "BlockDeviceMappings": [
                    {
                      "DeviceName": "/dev/sda1",
                      "Ebs": {
                        "DeleteOnTermination": true,
                        "SnapshotId": "snap-1234567890abcdef0",
                        "VolumeSize": 8,
                        "VolumeType": "standard"
                      }
                    }
                  ],
                  "Architecture": "x86_64",
                  "ImageLocation": "123456789012/My server",
                  "KernelId": "aki-88aa75e1",
                  "OwnerId": "123456789012",
                  "RootDeviceName": "/dev/sda1",
                  "Public": false,
                  "ImageType": "machine",
                  "Description": "An AMI for my server"
                }
              ]
            }
          }
```

### `DescribeImportImageTasks`

- Displays details about an import virtual machine or import snapshot tasks that are already created.
- HTTP: `POST /` with `Action=DescribeImportImageTasks`
- CLI: `aws ec2 describe-import-image-tasks`
- boto3: `describe_import_image_tasks` (client `ec2`)
- IAM actions: `ec2:DescribeImportImageTasks`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ImportImageTasks`, pageSize `MaxResults`

Request (`DescribeImportImageTasksRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | Filter tasks using the `task-state` filter and one of the following values: `active`, `completed`, `deleting`, or `deleted`. |
| `ImportTaskIds` | list<string> | no |  | The IDs of the import image tasks. |
| `MaxResults` | integer | no |  | The maximum number of results to return in a single call. |
| `NextToken` | string | no |  | A token that indicates the next page of results. |

Response (`DescribeImportImageTasksResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ImportImageTasks` | list<[ImportImageTask](shapes-13.md#importimagetask)> |  | A list of zero or more import image tasks that are currently active or were completed or canceled in the previous 7 days. |
| `NextToken` | string |  | The token to use to get the next page of results. This value is `null` when there are no more results to return. |

### `DescribeImportSnapshotTasks`

- Describes your import snapshot tasks.
- HTTP: `POST /` with `Action=DescribeImportSnapshotTasks`
- CLI: `aws ec2 describe-import-snapshot-tasks`
- boto3: `describe_import_snapshot_tasks` (client `ec2`)
- IAM actions: `ec2:DescribeImportSnapshotTasks`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ImportSnapshotTasks`, pageSize `MaxResults`

Request (`DescribeImportSnapshotTasksRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | The filters. |
| `ImportTaskIds` | list<string> | no |  | A list of import snapshot task IDs. |
| `MaxResults` | integer | no |  | The maximum number of results to return in a single call. To retrieve the remaining results, make another call with the returned `NextToken` value. |
| `NextToken` | string | no |  | A token that indicates the next page of results. |

Response (`DescribeImportSnapshotTasksResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ImportSnapshotTasks` | list<[ImportSnapshotTask](shapes-13.md#importsnapshottask)> |  | A list of zero or more import snapshot tasks that are currently active or were completed or canceled in the previous 7 days. |
| `NextToken` | string |  | The token to use to get the next page of results. This value is `null` when there are no more results to return. |

### `DescribeInstanceAttribute`

- Describes the specified attribute of the specified instance. You can specify only one attribute at a time. Available attributes include SQL license exemption configuration for instances registered with the SQL LE service.
- HTTP: `POST /` with `Action=DescribeInstanceAttribute`
- CLI: `aws ec2 describe-instance-attribute`
- boto3: `describe_instance_attribute` (client `ec2`)
- IAM actions: `ec2:DescribeInstanceAttribute`

Request (`DescribeInstanceAttributeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the operation, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `InstanceId` | string | yes |  | The ID of the instance. |
| `Attribute` | [InstanceAttributeName](shapes-4.md#instanceattributename) | yes |  | The instance attribute.<br>Note that the `enaSupport` attribute is not supported. |

Response (`InstanceAttribute`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `BlockDeviceMappings` | list<[InstanceBlockDeviceMapping](shapes-15.md#instanceblockdevicemapping)> |  | The block device mapping of the instance. |
| `DisableApiTermination` | [AttributeBooleanValue](shapes-1.md#attributebooleanvalue) |  | Indicates whether termination protection is enabled. If the value is `true`, you can't terminate the instance using the Amazon EC2 console, command line tools, or API. |
| `EnaSupport` | [AttributeBooleanValue](shapes-1.md#attributebooleanvalue) |  | Indicates whether enhanced networking with ENA is enabled. |
| `EnclaveOptions` | [EnclaveOptions](shapes-3.md#enclaveoptions) |  | Indicates whether the instance is enabled for Amazon Web Services Nitro Enclaves. |
| `EbsOptimized` | [AttributeBooleanValue](shapes-1.md#attributebooleanvalue) |  | Indicates whether the instance is optimized for Amazon EBS I/O. |
| `InstanceId` | string |  | The ID of the instance. |
| `InstanceInitiatedShutdownBehavior` | [AttributeValue](shapes-1.md#attributevalue) |  | Indicates whether an instance stops or terminates when you initiate shutdown from the instance (using the operating system command for system shutdown). |
| `InstanceType` | [AttributeValue](shapes-1.md#attributevalue) |  | The instance type. |
| `KernelId` | [AttributeValue](shapes-1.md#attributevalue) |  | The kernel ID. |
| `ProductCodes` | list<[ProductCode](shapes-8.md#productcode)> |  | The product codes. |
| `RamdiskId` | [AttributeValue](shapes-1.md#attributevalue) |  | The RAM disk ID. |
| `RootDeviceName` | [AttributeValue](shapes-1.md#attributevalue) |  | The device name of the root device volume (for example, `/dev/sda1`). |
| `SourceDestCheck` | [AttributeBooleanValue](shapes-1.md#attributebooleanvalue) |  | Indicates whether source/destination checks are enabled. |
| `SriovNetSupport` | [AttributeValue](shapes-1.md#attributevalue) |  | Indicates whether enhanced networking with the Intel 82599 Virtual Function interface is enabled. |
| `UserData` | [AttributeValue](shapes-1.md#attributevalue) |  | The user data. |
| `DisableApiStop` | [AttributeBooleanValue](shapes-1.md#attributebooleanvalue) |  | Indicates whether stop protection is enabled for the instance. |
| `Groups` | list<[GroupIdentifier](shapes-3.md#groupidentifier)> |  | The security groups associated with the instance. |

Example from the model (`smithy.api#examples` of `DescribeInstanceAttribute`, lines 46656-46686 of the model file, verbatim): To describe the block device mapping for an instance

```json
          {
            "title": "To describe the block device mapping for an instance",
            "documentation": "This example describes the ``blockDeviceMapping`` attribute of the specified instance.\n",
            "input": {
              "InstanceId": "i-1234567890abcdef0",
              "Attribute": "blockDeviceMapping"
            },
            "output": {
              "InstanceId": "i-1234567890abcdef0",
              "BlockDeviceMappings": [
                {
                  "DeviceName": "/dev/sda1",
                  "Ebs": {
                    "Status": "attached",
                    "DeleteOnTermination": true,
                    "VolumeId": "vol-049df61146c4d7901",
                    "AttachTime": "2013-05-17T22:42:34.000Z"
                  }
                },
                {
                  "DeviceName": "/dev/sdf",
                  "Ebs": {
                    "Status": "attached",
                    "DeleteOnTermination": false,
                    "VolumeId": "vol-049df61146c4d7901",
                    "AttachTime": "2013-09-10T23:07:00.000Z"
                  }
                }
              ]
            }
          },
```

Example from the model (`smithy.api#examples` of `DescribeInstanceAttribute`, lines 46687-46700 of the model file, verbatim): To describe the instance type

```json
          {
            "title": "To describe the instance type",
            "documentation": "This example describes the instance type of the specified instance.\n",
            "input": {
              "InstanceId": "i-1234567890abcdef0",
              "Attribute": "instanceType"
            },
            "output": {
              "InstanceId": "i-1234567890abcdef0",
              "InstanceType": {
                "Value": "t1.micro"
              }
            }
          }
```

### `DescribeInstanceConnectEndpoints`

- Describes the specified EC2 Instance Connect Endpoints or all EC2 Instance Connect Endpoints.
- HTTP: `POST /` with `Action=DescribeInstanceConnectEndpoints`
- CLI: `aws ec2 describe-instance-connect-endpoints`
- boto3: `describe_instance_connect_endpoints` (client `ec2`)
- IAM actions: `ec2:DescribeInstanceConnectEndpoints`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `InstanceConnectEndpoints`, pageSize `MaxResults`

Request (`DescribeInstanceConnectEndpointsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `MaxResults` | integer | no | range 1..50 | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination). |
| `NextToken` | string | no |  | The token returned from a previous paginated request. Pagination continues from the end of the items returned by the previous request. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters.<br>- `instance-connect-endpoint-id` - The ID of the EC2 Instance Connect Endpoint.<br>- `state` - The state of the EC2 Instance Connect Endpoint (`create-in-progress` \| `create-complete` \| `create-failed` \| `delete-in-progress` \| `delete-complete` \| `delete-failed`).<br>- `subnet-id` - The ID of the subnet in which the EC2 Instance Connect Endpoint was created.<br>- `tag`:\<key> - The key/value combination of a tag assigned to the resource. Use the tag key in the filter name and the tag value as the filter value. For example, to find all resources that have a tag with the key `Owner` and the value `TeamA`, specify `tag:Owner` for the filter name and `TeamA` for the filter value.<br>- `tag-key` - The key of a tag assigned to the resource. Use this filter to find all resources assigned a tag with a specific key, regardless of the tag value.<br>- `tag-value` - The value of a tag assigned to the resource. Use this filter to find all resources that have a tag with a specific value, regardless of tag key.<br>- `vpc-id` - The ID of the VPC in which the EC2 Instance Connect Endpoint was created. |
| `InstanceConnectEndpointIds` | list<string> | no |  | One or more EC2 Instance Connect Endpoint IDs. |

Response (`DescribeInstanceConnectEndpointsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InstanceConnectEndpoints` | list<[Ec2InstanceConnectEndpoint](shapes-11.md#ec2instanceconnectendpoint)> |  | Information about the EC2 Instance Connect Endpoints. |
| `NextToken` | string |  | The token to include in another request to get the next page of items. This value is `null` when there are no more items to return. |

### `DescribeInstanceCreditSpecifications`

- Describes the credit option for CPU usage of the specified burstable performance instances. The credit options are `standard` and `unlimited`.<br>If you do not specify an instance ID, Amazon EC2 returns burstable performance instances with the `unlimited` credit option, as well as instances that were previously configured as T2, T3, and T3a with the `unlimited` credit option. For example, if you resize a T2 instance, while it is configured as `unlimited`, to an M4 instance, Amazon EC2 returns the M4 instance.<br>If you specify one or more instance IDs, Amazon EC2 returns the credit option (`standard` or `unlimited`) of those instances. If you specify an instance ID that is not a burstable performance instance, Amazon EC2 returns the `standard` credit option.<br>Recently terminated instances might appear in the returned results. This interval is usually less than one hour.<br>If an Availability Zone is experiencing a service disruption and you specify instance IDs in the affected zone, or do not specify any instance IDs at all, the call fails. If you specify only instance IDs in an unaffected zone, the call works normally.<br>For more information, see [Burstable performance instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/burstable-performance-instances.html) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=DescribeInstanceCreditSpecifications`
- CLI: `aws ec2 describe-instance-credit-specifications`
- boto3: `describe_instance_credit_specifications` (client `ec2`)
- IAM actions: `ec2:DescribeInstanceCreditSpecifications`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `InstanceCreditSpecifications`, pageSize `MaxResults`

Request (`DescribeInstanceCreditSpecificationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the operation, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | The filters.<br>- `instance-id` - The ID of the instance. |
| `InstanceIds` | list<string> | no |  | The instance IDs.<br>Default: Describes all your instances.<br>Constraints: Maximum 1000 explicitly specified instance IDs. |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination).<br>You cannot specify this parameter and the instance IDs parameter in the same call. |
| `NextToken` | string | no |  | The token returned from a previous paginated request. Pagination continues from the end of the items returned by the previous request. |

Response (`DescribeInstanceCreditSpecificationsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InstanceCreditSpecifications` | list<[InstanceCreditSpecification](shapes-4.md#instancecreditspecification)> |  | Information about the credit option for CPU usage of an instance. |
| `NextToken` | string |  | The token to include in another request to get the next page of items. This value is `null` when there are no more items to return. |

### `DescribeInstanceEventNotificationAttributes`

- Describes the tag keys that are registered to appear in scheduled event notifications for resources in the current Region.
- HTTP: `POST /` with `Action=DescribeInstanceEventNotificationAttributes`
- CLI: `aws ec2 describe-instance-event-notification-attributes`
- boto3: `describe_instance_event_notification_attributes` (client `ec2`)
- IAM actions: `ec2:DescribeInstanceEventNotificationAttributes`

Request (`DescribeInstanceEventNotificationAttributesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DescribeInstanceEventNotificationAttributesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InstanceTagAttribute` | [InstanceTagNotificationAttribute](shapes-4.md#instancetagnotificationattribute) |  | Information about the registered tag keys. |

### `DescribeInstanceEventWindows`

- Describes the specified event windows or all event windows.<br>If you specify event window IDs, the output includes information for only the specified event windows. If you specify filters, the output includes information for only those event windows that meet the filter criteria. If you do not specify event windows IDs or filters, the output includes information for all event windows, which can affect performance. We recommend that you use pagination to ensure that the operation returns quickly and successfully.<br>For more information, see [Define event windows for scheduled events](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/event-windows.html) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=DescribeInstanceEventWindows`
- CLI: `aws ec2 describe-instance-event-windows`
- boto3: `describe_instance_event_windows` (client `ec2`)
- IAM actions: `ec2:DescribeInstanceEventWindows`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `InstanceEventWindows`, pageSize `MaxResults`

Request (`DescribeInstanceEventWindowsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `InstanceEventWindowIds` | list<string> | no |  | The IDs of the event windows. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters.<br>- `dedicated-host-id` - The event windows associated with the specified Dedicated Host ID.<br>- `event-window-name` - The event windows associated with the specified names.<br>- `instance-id` - The event windows associated with the specified instance ID.<br>- `instance-tag` - The event windows associated with the specified tag and value.<br>- `instance-tag-key` - The event windows associated with the specified tag key, regardless of the value.<br>- `instance-tag-value` - The event windows associated with the specified tag value, regardless of the key.<br>- `tag:<key>` - The key/value combination of a tag assigned to the event window. Use the tag key in the filter name and the tag value as the filter value. For example, to find all resources that have a tag with the key `Owner` and the value `CMX`, specify `tag:Owner` for the filter name and `CMX` for the filter value.<br>- `tag-key` - The key of a tag assigned to the event window. Use this filter to find all event windows that have a tag with a specific key, regardless of the tag value.<br>- `tag-value` - The value of a tag assigned to the event window. Use this filter to find all event windows that have a tag with a specific value, regardless of the tag key. |
| `MaxResults` | integer | no | range 20..500 | The maximum number of results to return in a single call. To retrieve the remaining results, make another call with the returned `NextToken` value. This value can be between 20 and 500. You cannot specify this parameter and the event window IDs parameter in the same call. |
| `NextToken` | string | no |  | The token to request the next page of results. |

Response (`DescribeInstanceEventWindowsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InstanceEventWindows` | list<[InstanceEventWindow](shapes-15.md#instanceeventwindow)> |  | Information about the event windows. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `DescribeInstanceImageMetadata`

- Describes the AMI that was used to launch an instance, even if the AMI is deprecated, deregistered, made private (no longer public or shared with your account), or not allowed.<br>If you specify instance IDs, the output includes information for only the specified instances. If you specify filters, the output includes information for only those instances that meet the filter criteria. If you do not specify instance IDs or filters, the output includes information for all instances, which can affect performance.<br>If you specify an instance ID that is not valid, an instance that doesn't exist, or an instance that you do not own, an error (`InvalidInstanceID.NotFound`) is returned.<br>Recently terminated instances might appear in the returned results. This interval is usually less than one hour.<br>In the rare case where an Availability Zone is experiencing a service disruption and you specify instance IDs that are in the affected Availability Zone, or do not specify any instance IDs at all, the call fails. If you specify only instance IDs that are in an unaffected Availability Zone, the call works normally.<br>Note:<br>The order of the elements in the response, including those within nested structures, might vary. Applications should not assume the elements appear in a particular order.
- HTTP: `POST /` with `Action=DescribeInstanceImageMetadata`
- CLI: `aws ec2 describe-instance-image-metadata`
- boto3: `describe_instance_image_metadata` (client `ec2`)
- IAM actions: `ec2:DescribeInstanceImageMetadata`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `InstanceImageMetadata`, pageSize `MaxResults`

Request (`DescribeInstanceImageMetadataRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | The filters.<br>- `availability-zone` - The name of the Availability Zone (for example, `us-west-2a`) or Local Zone (for example, `us-west-2-lax-1b`) of the instance.<br>- `instance-id` - The ID of the instance.<br>- `image-allowed` - A Boolean that indicates whether the image meets the criteria specified for Allowed AMIs.<br>- `instance-state-name` - The state of the instance (`pending` \| `running` \| `shutting-down` \| `terminated` \| `stopping` \| `stopped`).<br>- `instance-type` - The type of instance (for example, `t3.micro`).<br>- `launch-time` - The time when the instance was launched, in the ISO 8601 format in the UTC time zone (YYYY-MM-DDThh:mm:ss.sssZ), for example, `2023-09-29T11:04:43.305Z`. You can use a wildcard (`*`), for example, `2023-09-29T*`, which matches an entire day.<br>- `owner-alias` - The owner alias (`amazon` \| `aws-marketplace` \| `aws-backup-vault`). The valid aliases are defined in an Amazon-maintained list. This is not the Amazon Web Services account alias that can be set using the IAM console. We recommend that you use the `Owner` request parameter instead of this filter.<br>- `owner-id` - The Amazon Web Services account ID of the owner. We recommend that you use the `Owner` request parameter instead of this filter.<br>- `tag:<key>` - The key/value combination of a tag assigned to the resource. Use the tag key in the filter name and the tag value as the filter value. For example, to find all resources that have a tag with the key `Owner` and the value `TeamA`, specify `tag:Owner` for the filter name and `TeamA` for the filter value.<br>- `tag-key` - The key of a tag assigned to the resource. Use this filter to find all resources assigned a tag with a specific key, regardless of the tag value.<br>- `zone-id` - The ID of the Availability Zone (for example, `usw2-az2`) or Local Zone (for example, `usw2-lax1-az1`) of the instance. |
| `InstanceIds` | list<string> | no |  | The instance IDs.<br>If you don't specify an instance ID or filters, the output includes information for all instances. |
| `MaxResults` | integer | no | range 1..1000 | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination).<br>Default: 1000 |
| `NextToken` | string | no |  | The token returned from a previous paginated request. Pagination continues from the end of the items returned by the previous request. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DescribeInstanceImageMetadataResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InstanceImageMetadata` | list<[InstanceImageMetadata](shapes-11.md#instanceimagemetadata)> |  | Information about the instance and the AMI used to launch the instance. |
| `NextToken` | string |  | The token to include in another request to get the next page of items. This value is `null` when there are no more items to return. |

### `DescribeInstanceSqlHaHistoryStates`

- Describes the historical SQL Server High Availability states for Amazon EC2 instances that are enabled for Amazon EC2 High Availability for SQL Server monitoring.
- HTTP: `POST /` with `Action=DescribeInstanceSqlHaHistoryStates`
- CLI: `aws ec2 describe-instance-sql-ha-history-states`
- boto3: `describe_instance_sql_ha_history_states` (client `ec2`)
- IAM actions: `ec2:DescribeInstanceSqlHaHistoryStates`

Request (`DescribeInstanceSqlHaHistoryStatesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceIds` | list<string> | no |  | The IDs of the SQL Server High Availability instances to describe. If omitted, the API returns historical states for all SQL Server High Availability instances. |
| `StartTime` | timestamp | no |  | The start data and time of the period for which to get the historical SQL Server High Availability states. If omitted, the API returns all available historical states.<br>Timezone: UTC<br>Format: `YYYY-MM-DDThh:mm:ss.sssZ` |
| `EndTime` | timestamp | no |  | The end data and time of the period for which to get historical SQL Server High Availability states. If omitted, the API returns historical states up to the current date and time.<br>Timezone: UTC<br>Format: `YYYY-MM-DDThh:mm:ss.sssZ` |
| `NextToken` | string | no |  | The token to use to retrieve the next page of results. |
| `MaxResults` | integer | no | range 1..1000 | The maximum number of results to return for the request in a single page. The remaining results can be seen by sending another request with the returned `nextToken` value. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters to apply to the results. Supported filters include:<br>- `tag:<key>` - The tag key and value pair assigned to the instance. For example, to find all instances tagged with `Owner:TeamA`, specify `tag:Owner` for the filter name and `TeamA` for the filter value.<br>- `tag-key` - The tag key assigned to the instance.<br>- `haStatus` - The SQL Server High Availability status of the SQL Server High Availability instance (`processing` \| `active` \| `standby` \| `invalid`).<br>- `sqlServerLicenseUsage` - The license type for the SQL Server license (`full` \| `waived`). |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DescribeInstanceSqlHaHistoryStatesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Instances` | list<[RegisteredInstance](shapes-11.md#registeredinstance)> |  | Information about the historical SQL Server High Availability states of the SQL Server High Availability instances. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `DescribeInstanceSqlHaStates`

- Describes the SQL Server High Availability states for Amazon EC2 instances that are enabled for Amazon EC2 High Availability for SQL Server monitoring.
- HTTP: `POST /` with `Action=DescribeInstanceSqlHaStates`
- CLI: `aws ec2 describe-instance-sql-ha-states`
- boto3: `describe_instance_sql_ha_states` (client `ec2`)
- IAM actions: `ec2:DescribeInstanceSqlHaStates`

Request (`DescribeInstanceSqlHaStatesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceIds` | list<string> | no |  | The IDs of the SQL Server High Availability instances to describe. If omitted, the API returns SQL Server High Availability states for all SQL Server High Availability instances. |
| `NextToken` | string | no |  | The token to use to retrieve the next page of results. |
| `MaxResults` | integer | no | range 1..1000 | The maximum number of results to return for the request in a single page. The remaining results can be seen by sending another request with the returned `nextToken` value. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters to apply to the results. Supported filters include:<br>- `tag:<key>` - The tag key and value pair assigned to the instance. For example, to find all instances tagged with `Owner:TeamA`, specify `tag:Owner` for the filter name and `TeamA` for the filter value.<br>- `tag-key` - The tag key assigned to the instance.<br>- `haStatus` - The SQL Server High Availability status of the SQL Server High Availability instance (`processing` \| `active` \| `standby` \| `invalid`).<br>- `sqlServerLicenseUsage` - The license type for the SQL Server license (`full` \| `waived`). |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DescribeInstanceSqlHaStatesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Instances` | list<[RegisteredInstance](shapes-11.md#registeredinstance)> |  | Information about the SQL Server High Availability instances. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `DescribeInstanceStatus`

- Describes the status of the specified instances or all of your instances. By default, only running instances are described, unless you specifically indicate to return the status of all instances.<br>Instance status includes the following components:<br>- Status checks - Amazon EC2 performs status checks on running EC2 instances to identify hardware and software issues. For more information, see [Status checks for your instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/monitoring-system-instance-status-check.html) and [Troubleshoot instances with failed status checks](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/TroubleshootingInstances.html) in the Amazon EC2 User Guide.<br>- Application status checks - Amazon EC2 reports application-level health status for instances, indicating whether applications running on the instance are functioning properly.<br>- Performance status checks - Amazon EC2 monitors for hardware issues that affect the performance of accelerated computing instances without making the instance unreachable. Performance status checks run only on supported accelerated instance types. For more information, see [Status checks for your instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/monitoring-system-instance-status-check.html) in the Amazon EC2 User Guide.<br>- Scheduled events - Amazon EC2 can schedule events (such as reboot, stop, or terminate) for your instances related to hardware issues, software updates, or system maintenance. For more information, see [Scheduled events for your instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/monitoring-instances-status-check_sched.html) in the Amazon EC2 User Guide.<br>- Instance state - You can manage your instances from the moment you launch them through their termination. For more information, see [Instance lifecycle](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-instance-lifecycle.html) in the Amazon EC2 User Guide.<br>The Amazon EC2 API follows an eventual consistency model. This means that the result of an API command you run that creates or modifies resources might not be immediately available to all subsequent commands you run. For guidance on how to manage eventual consistency, see [Eventual consistency in the Amazon EC2 API](https://docs.aws.amazon.com/ec2/latest/devguide/eventual-consistency.html) in the Amazon EC2 Developer Guide.<br>Note:<br>The order of the elements in the response, including those within nested structures, might vary. Applications should not assume the elements appear in a particular order.
- HTTP: `POST /` with `Action=DescribeInstanceStatus`
- CLI: `aws ec2 describe-instance-status`
- boto3: `describe_instance_status` (client `ec2`)
- IAM actions: `ec2:DescribeInstanceStatus`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `InstanceStatuses`, pageSize `MaxResults`

Request (`DescribeInstanceStatusRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceIds` | list<string> | no |  | The instance IDs.<br>Default: Describes all your instances.<br>Constraints: Maximum 100 explicitly specified instance IDs. |
| `MaxResults` | integer | no |  | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination).<br>You cannot specify this parameter and the instance IDs parameter in the same request. |
| `NextToken` | string | no |  | The token returned from a previous paginated request. Pagination continues from the end of the items returned by the previous request. |
| `IncludeManagedResources` | boolean | no |  | Indicates whether to include managed resources in the output. If this parameter is set to `true`, the output includes resources that are managed by Amazon Web Services services, even if managed resource visibility is set to hidden. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the operation, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | The filters.<br>- `availability-zone` - The Availability Zone of the instance.<br>- `availability-zone-id` - The ID of the Availability Zone of the instance.<br>- `event.code` - The code for the scheduled event (`instance-reboot` \| `system-reboot` \| `system-maintenance` \| `instance-retirement` \| `instance-stop`).<br>- `event.description` - A description of the event.<br>- `event.instance-event-id` - The ID of the event whose date and time you are modifying.<br>- `event.not-after` - The latest end time for the scheduled event (for example, `2014-09-15T17:15:20.000Z`).<br>- `event.not-before` - The earliest start time for the scheduled event (for example, `2014-09-15T17:15:20.000Z`).<br>- `event.not-before-deadline` - The deadline for starting the event (for example, `2014-09-15T17:15:20.000Z`).<br>- `instance-state-code` - The code for the instance state, as a 16-bit unsigned integer. The high byte is used for internal purposes and should be ignored. The low byte is set based on the state represented. The valid values are 0 (pending), 16 (running), 32 (shutting-down), 48 (terminated), 64 (stopping), and 80 (stopped).<br>- `instance-state-name` - The state of the instance (`pending` \| `running` \| `shutting-down` \| `terminated` \| `stopping` \| `stopped`).<br>- `instance-status.reachability` - Filters on instance status where the name is `reachability` (`passed` \| `failed` \| `initializing` \| `insufficient-data`).<br>- `instance-status.status` - The status of the instance (`ok` \| `impaired` \| `initializing` \| `insufficient-data` \| `not-applicable`).<br>- `operator.managed` - A Boolean that indicates whether this is a managed instance.<br>- `operator.principal` - The principal that manages the instance. Only valid for managed instances, where `managed` is `true`.<br>- `system-status.reachability` - Filters on system status where the name is `reachability` (`passed` \| `failed` \| `initializing` \| `insufficient-data`).<br>- `system-status.status` - The system status of the instance (`ok` \| `impaired` \| `initializing` \| `insufficient-data` \| `not-applicable`).<br>- `attached-ebs-status.status` - The status of the attached EBS volume for the instance (`ok` \| `impaired` \| `initializing` \| `insufficient-data` \| `not-applicable`).<br>- `application-status.status` - The application status of the instance (`ok` \| `impaired` \| `initializing` \| `insufficient-data` \| `not-applicable`).<br>- `performance-status.status` - The performance status of the instance (`ok` \| `impaired` \| `initializing` \| `insufficient-data` \| `not-applicable`).<br>- `performance-status.impaired-since` - The date and time when the performance status became impaired (for example, `2014-09-15T17:15:20.000Z`).<br>- `performance-status.remediation` - The recommended action to remediate the impaired instance, if one is available (for example, `reboot`). |
| `IncludeAllInstances` | boolean | no |  | When `true`, includes the health status for all instances. When `false`, includes the health status for running instances only.<br>Default: `false` |

Response (`DescribeInstanceStatusResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InstanceStatuses` | list<[InstanceStatus](shapes-10.md#instancestatus)> |  | Information about the status of the instances. |
| `NextToken` | string |  | The token to include in another request to get the next page of items. This value is `null` when there are no more items to return. |

Example from the model (`smithy.api#examples` of `DescribeInstanceStatus`, lines 47313-47351 of the model file, verbatim): To describe the status of an instance

```json
          {
            "title": "To describe the status of an instance",
            "documentation": "This example describes the current status of the specified instance.",
            "input": {
              "InstanceIds": [
                "i-1234567890abcdef0"
              ]
            },
            "output": {
              "InstanceStatuses": [
                {
                  "InstanceId": "i-1234567890abcdef0",
                  "InstanceState": {
                    "Code": 16,
                    "Name": "running"
                  },
                  "AvailabilityZone": "us-east-1d",
                  "SystemStatus": {
                    "Status": "ok",
                    "Details": [
                      {
                        "Status": "passed",
                        "Name": "reachability"
                      }
                    ]
                  },
                  "InstanceStatus": {
                    "Status": "ok",
                    "Details": [
                      {
                        "Status": "passed",
                        "Name": "reachability"
                      }
                    ]
                  }
                }
              ]
            }
          }
```

### `DescribeInstanceTopology`

- Describes a tree-based hierarchy that represents the physical host placement of your EC2 instances within an Availability Zone or Local Zone. You can use this information to determine the relative proximity of your EC2 instances within the Amazon Web Services network to support your tightly coupled workloads.<br>Instance topology is supported for specific instance types only. For more information, see [Prerequisites for Amazon EC2 instance topology](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-instance-topology-prerequisites.html) in the Amazon EC2 User Guide.<br>Note:<br>The Amazon EC2 API follows an eventual consistency model due to the distributed nature of the system supporting it. As a result, when you call the DescribeInstanceTopology API command immediately after launching instances, the response might return a `null` value for `capacityBlockId` because the data might not have fully propagated across all subsystems. For more information, see [Eventual consistency in the Amazon EC2 API](https://docs.aws.amazon.com/ec2/latest/devguide/eventual-consistency.html) in the Amazon EC2 Developer Guide.<br>For more information, see [Amazon EC2 topology](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-instance-topology.html) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=DescribeInstanceTopology`
- CLI: `aws ec2 describe-instance-topology`
- boto3: `describe_instance_topology` (client `ec2`)
- IAM actions: `ec2:DescribeInstanceTopology`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Instances`, pageSize `MaxResults`

Request (`DescribeInstanceTopologyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the operation, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `NextToken` | string | no |  | The token returned from a previous paginated request. Pagination continues from the end of the items returned by the previous request. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination).<br>You can't specify this parameter and the instance IDs parameter in the same request.<br>Default: `20` |
| `InstanceIds` | list<string> | no |  | The instance IDs.<br>Default: Describes all your instances.<br>Constraints: Maximum 100 explicitly specified instance IDs. |
| `GroupNames` | list<string> | no |  | The name of the placement group that each instance is in.<br>Constraints: Maximum 100 explicitly specified placement group names. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | The filters.<br>- `availability-zone` - The name of the Availability Zone (for example, `us-west-2a`) or Local Zone (for example, `us-west-2-lax-1b`) that the instance is in.<br>- `instance-type` - The instance type (for example, `p4d.24xlarge`) or instance family (for example, `p4d*`). You can use the `*` wildcard to match zero or more characters, or the `?` wildcard to match zero or one character.<br>- `zone-id` - The ID of the Availability Zone (for example, `usw2-az2`) or Local Zone (for example, `usw2-lax1-az1`) that the instance is in. |

Response (`DescribeInstanceTopologyResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Instances` | list<[InstanceTopology](shapes-4.md#instancetopology)> |  | Information about the topology of each instance. |
| `NextToken` | string |  | The token to include in another request to get the next page of items. This value is `null` when there are no more items to return. |

### `DescribeInstanceTypeOfferings`

- Lists the instance types that are offered for the specified location. If no location is specified, the default is to list the instance types that are offered in the current Region.
- HTTP: `POST /` with `Action=DescribeInstanceTypeOfferings`
- CLI: `aws ec2 describe-instance-type-offerings`
- boto3: `describe_instance_type_offerings` (client `ec2`)
- IAM actions: `ec2:DescribeInstanceTypeOfferings`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `InstanceTypeOfferings`, pageSize `MaxResults`

Request (`DescribeInstanceTypeOfferingsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `LocationType` | [LocationType](shapes-7.md#locationtype) | no |  | The location type.<br>- `availability-zone` - The Availability Zone. When you specify a location filter, it must be an Availability Zone for the current Region.<br>- `availability-zone-id` - The AZ ID. When you specify a location filter, it must be an AZ ID for the current Region.<br>- `outpost` - The Outpost ARN. When you specify a location filter, it must be an Outpost ARN for the current Region.<br>- `region` - The current Region. If you specify a location filter, it must match the current Region. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters. Filter names and values are case-sensitive.<br>- `instance-type` - The instance type. For a list of possible values, see [Instance](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_Instance.html).<br>- `location` - The location. For a list of possible identifiers, see [Regions and Zones](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/using-regions-availability-zones.html). |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination). |
| `NextToken` | string | no |  | The token returned from a previous paginated request. Pagination continues from the end of the items returned by the previous request. |

Response (`DescribeInstanceTypeOfferingsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InstanceTypeOfferings` | list<[InstanceTypeOffering](shapes-7.md#instancetypeoffering)> |  | The instance types offered in the location. |
| `NextToken` | string |  | The token to include in another request to get the next page of items. This value is `null` when there are no more items to return. |

### `DescribeInstanceTypes`

- Describes the specified instance types. By default, all instance types for the current Region are described. Alternatively, you can filter the results. To include instance types that are not supported in the current Region, set `IncludeUnsupportedInRegion` to `true`.
- HTTP: `POST /` with `Action=DescribeInstanceTypes`
- CLI: `aws ec2 describe-instance-types`
- boto3: `describe_instance_types` (client `ec2`)
- IAM actions: `ec2:DescribeInstanceTypes`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `InstanceTypes`, pageSize `MaxResults`

Request (`DescribeInstanceTypesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `InstanceTypes` | list<[InstanceType](shapes-5.md#instancetype)> | no | length 0..100 | The instance types. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters. Filter names and values are case-sensitive.<br>- `auto-recovery-supported` - Indicates whether Amazon CloudWatch action based recovery is supported (`true` \| `false`).<br>- `bare-metal` - Indicates whether it is a bare metal instance type (`true` \| `false`).<br>- `burstable-performance-supported` - Indicates whether the instance type is a burstable performance T instance type (`true` \| `false`).<br>- `current-generation` - Indicates whether this instance type is the latest generation instance type of an instance family (`true` \| `false`).<br>- `dedicated-hosts-supported` - Indicates whether the instance type supports Dedicated Hosts. (`true` \| `false`)<br>- `ebs-info.attachment-limit-type` - The type of Amazon EBS volume attachment limit (`shared` \| `dedicated`).<br>- `ebs-info.maximum-ebs-attachments` - The maximum number of Amazon EBS volumes that can be attached to the instance type.<br>- `ebs-info.ebs-optimized-info.baseline-bandwidth-in-mbps` - The baseline bandwidth performance for an EBS-optimized instance type, in Mbps.<br>- `ebs-info.ebs-optimized-info.baseline-iops` - The baseline input/output storage operations per second for an EBS-optimized instance type.<br>- `ebs-info.ebs-optimized-info.baseline-throughput-in-mbps` - The baseline throughput performance for an EBS-optimized instance type, in MB/s.<br>- `ebs-info.ebs-optimized-info.maximum-bandwidth-in-mbps` - The maximum bandwidth performance for an EBS-optimized instance type, in Mbps.<br>- `ebs-info.ebs-optimized-info.maximum-iops` - The maximum input/output storage operations per second for an EBS-optimized instance type.<br>- `ebs-info.ebs-optimized-info.maximum-throughput-in-mbps` - The maximum throughput performance for an EBS-optimized instance type, in MB/s.<br>- `ebs-info.ebs-optimized-support` - Indicates whether the instance type is EBS-optimized (`supported` \| `unsupported` \| `default`).<br>- `ebs-info.encryption-support` - Indicates whether EBS encryption is supported (`supported` \| `unsupported`).<br>- `ebs-info.nvme-support` - Indicates whether non-volatile memory express (NVMe) is supported for EBS volumes (`required` \| `supported` \| `unsupported`).<br>- `free-tier-eligible` - A Boolean that indicates whether this instance type can be used under the Amazon Web Services Free Tier (`true` \| `false`).<br>- `hibernation-supported` - Indicates whether On-Demand hibernation is supported (`true` \| `false`).<br>- `hypervisor` - The hypervisor (`nitro` \| `xen`).<br>- `instance-storage-info.disk.count` - The number of local disks.<br>- `instance-storage-info.disk.size-in-gb` - The storage size of each instance storage disk, in GB.<br>- `instance-storage-info.disk.type` - The storage technology for the local instance storage disks (`hdd` \| `ssd`).<br>- `instance-storage-info.encryption-support` - Indicates whether data is encrypted at rest (`required` \| `supported` \| `unsupported`).<br>- `instance-storage-info.nvme-support` - Indicates whether non-volatile memory express (NVMe) is supported for instance store (`required` \| `supported` \| `unsupported`).<br>- `instance-storage-info.total-size-in-gb` - The total amount of storage available from all local instance storage, in GB.<br>- `instance-storage-supported` - Indicates whether the instance type has local instance storage (`true` \| `false`).<br>- `instance-type` - The instance type (for example `c5.2xlarge` or c5\*).<br>- `memory-info.size-in-mib` - The memory size.<br>- `network-info.bandwidth-weightings` - For instances that support bandwidth weighting to boost performance (`default`, `vpc-1`, `ebs-1`).<br>- `network-info.efa-info.maximum-efa-interfaces` - The maximum number of Elastic Fabric Adapters (EFAs) per instance.<br>- `network-info.efa-supported` - Indicates whether the instance type supports Elastic Fabric Adapter (EFA) (`true` \| `false`).<br>- `network-info.ena-support` - Indicates whether Elastic Network Adapter (ENA) is supported or required (`required` \| `supported` \| `unsupported`).<br>- `network-info.flexible-ena-queues-support` - Indicates whether an instance supports flexible ENA queues (`supported` \| `unsupported`).<br>- `network-info.encryption-in-transit-supported` - Indicates whether the instance type automatically encrypts in-transit traffic between instances (`true` \| `false`).<br>- `network-info.ipv4-addresses-per-interface` - The maximum number of private IPv4 addresses per network interface.<br>- `network-info.ipv6-addresses-per-interface` - The maximum number of private IPv6 addresses per network interface.<br>- `network-info.ipv6-supported` - Indicates whether the instance type supports IPv6 (`true` \| `false`).<br>- `network-info.maximum-network-cards` - The maximum number of network cards per instance.<br>- `network-info.maximum-network-interfaces` - The maximum number of network interfaces per instance.<br>- `network-info.network-performance` - The network performance (for example, "25 Gigabit").<br>- `nitro-enclaves-support` - Indicates whether Nitro Enclaves is supported (`supported` \| `unsupported`).<br>- `nitro-tpm-support` - Indicates whether NitroTPM is supported (`supported` \| `unsupported`).<br>- `nitro-tpm-info.supported-versions` - The supported NitroTPM version (`2.0`).<br>- `processor-info.supported-architecture` - The CPU architecture (`arm64` \| `i386` \| `x86_64`).<br>- `processor-info.sustained-clock-speed-in-ghz` - The CPU clock speed, in GHz.<br>- `processor-info.supported-features` - The supported CPU features (`amd-sev-snp`).<br>- `reboot-migration-support` - Indicates whether enabling reboot migration is supported (`supported` \| `unsupported`).<br>- `supported-boot-mode` - The boot mode (`legacy-bios` \| `uefi`).<br>- `supported-root-device-type` - The root device type (`ebs` \| `instance-store`).<br>- `supported-usage-class` - The usage class (`on-demand` \| `spot` \| `capacity-block`).<br>- `supported-virtualization-type` - The virtualization type (`hvm` \| `paravirtual`).<br>- `vcpu-info.default-cores` - The default number of cores for the instance type.<br>- `vcpu-info.default-threads-per-core` - The default number of threads per core for the instance type.<br>- `vcpu-info.default-vcpus` - The default number of vCPUs for the instance type.<br>- `vcpu-info.valid-cores` - The number of cores that can be configured for the instance type.<br>- `vcpu-info.valid-threads-per-core` - The number of threads per core that can be configured for the instance type. For example, "1" or "1,2". |
| `MaxResults` | integer | no | range 5..100 | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination). |
| `NextToken` | string | no |  | The token returned from a previous paginated request. Pagination continues from the end of the items returned by the previous request. |
| `IncludeUnsupportedInRegion` | boolean | no |  | If `true`, the response includes instance types that are not supported in the current Region, in addition to the supported types. Default: `false`. |

Response (`DescribeInstanceTypesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InstanceTypes` | list<[InstanceTypeInfo](shapes-14.md#instancetypeinfo)> |  | The instance type. |
| `NextToken` | string |  | The token to include in another request to get the next page of items. This value is `null` when there are no more items to return. |

### `DescribeInstances`

- Describes the specified instances or all instances.<br>If you specify instance IDs, the output includes information for only the specified instances. If you specify filters, the output includes information for only those instances that meet the filter criteria. If you do not specify instance IDs or filters, the output includes information for all instances, which can affect performance. We recommend that you use pagination to ensure that the operation returns quickly and successfully.<br>The response includes SQL license exemption status information for instances registered with the SQL LE service, providing visibility into license exemption configuration and status.<br>If you specify an instance ID that is not valid, an error is returned. If you specify an instance that you do not own, it is not included in the output.<br>Recently terminated instances might appear in the returned results. This interval is usually less than one hour.<br>If you describe instances in the rare case where an Availability Zone is experiencing a service disruption and you specify instance IDs that are in the affected zone, or do not specify any instance IDs at all, the call fails. If you describe instances and specify only instance IDs that are in an unaffected zone, the call works normally.<br>The Amazon EC2 API follows an eventual consistency model. This means that the result of an API command you run that creates or modifies resources might not be immediately available to all subsequent commands you run. For guidance on how to manage eventual consistency, see [Eventual consistency in the Amazon EC2 API](https://docs.aws.amazon.com/ec2/latest/devguide/eventual-consistency.html) in the Amazon EC2 Developer Guide.<br>Important:<br>We strongly recommend using only paginated requests. Unpaginated requests are susceptible to throttling and timeouts.<br>Note:<br>The order of the elements in the response, including those within nested structures, might vary. Applications should not assume the elements appear in a particular order.
- HTTP: `POST /` with `Action=DescribeInstances`
- CLI: `aws ec2 describe-instances`
- boto3: `describe_instances` (client `ec2`)
- IAM actions: `ec2:DescribeInstances`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Reservations`, pageSize `MaxResults`

Request (`DescribeInstancesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceIds` | list<string> | no |  | The instance IDs.<br>Default: Describes all your instances. |
| `IncludeManagedResources` | boolean | no |  | Indicates whether to include managed resources in the output. If this parameter is set to `true`, the output includes resources that are managed by Amazon Web Services services, even if managed resource visibility is set to hidden. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the operation, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | The filters.<br>- `affinity` - The affinity setting for an instance running on a Dedicated Host (`default` \| `host`).<br>- `architecture` - The instance architecture (`i386` \| `x86_64` \| `arm64`).<br>- `availability-zone` - The Availability Zone of the instance.<br>- `availability-zone-id` - The ID of the Availability Zone of the instance.<br>- `block-device-mapping.attach-time` - The attach time for an EBS volume mapped to the instance, for example, `2022-09-15T17:15:20.000Z`.<br>- `block-device-mapping.delete-on-termination` - A Boolean that indicates whether the EBS volume is deleted on instance termination.<br>- `block-device-mapping.device-name` - The device name specified in the block device mapping (for example, `/dev/sdh` or `xvdh`).<br>- `block-device-mapping.status` - The status for the EBS volume (`attaching` \| `attached` \| `detaching` \| `detached`).<br>- `block-device-mapping.volume-id` - The volume ID of the EBS volume.<br>- `boot-mode` - The boot mode that was specified by the AMI (`legacy-bios` \| `uefi` \| `uefi-preferred`).<br>- `capacity-reservation-id` - The ID of the Capacity Reservation into which the instance was launched.<br>- `capacity-reservation-specification.capacity-reservation-preference` - The instance's Capacity Reservation preference (`open` \| `none`).<br>- `capacity-reservation-specification.capacity-reservation-target.capacity-reservation-id` - The ID of the targeted Capacity Reservation.<br>- `capacity-reservation-specification.capacity-reservation-target.capacity-reservation-resource-group-arn` - The ARN of the targeted Capacity Reservation group.<br>- `client-token` - The idempotency token you provided when you launched the instance.<br>- `current-instance-boot-mode` - The boot mode that is used to launch the instance at launch or start (`legacy-bios` \| `uefi`).<br>- `dns-name` - The public DNS name of the instance.<br>- `ebs-optimized` - A Boolean that indicates whether the instance is optimized for Amazon EBS I/O.<br>- `ena-support` - A Boolean that indicates whether the instance is enabled for enhanced networking with ENA.<br>- `enclave-options.enabled` - A Boolean that indicates whether the instance is enabled for Amazon Web Services Nitro Enclaves.<br>- `hibernation-options.configured` - A Boolean that indicates whether the instance is enabled for hibernation. A value of `true` means that the instance is enabled for hibernation.<br>- `host-id` - The ID of the Dedicated Host on which the instance is running, if applicable.<br>- `hypervisor` - The hypervisor type of the instance (`ovm` \| `xen`). The value `xen` is used for both Xen and Nitro hypervisors.<br>- `iam-instance-profile.arn` - The instance profile associated with the instance. Specified as an ARN.<br>- `iam-instance-profile.id` - The instance profile associated with the instance. Specified as an ID.<br>- `image-id` - The ID of the image used to launch the instance.<br>- `instance-id` - The ID of the instance.<br>- `instance-lifecycle` - Indicates whether this is a Spot Instance, a Scheduled Instance, or a Capacity Block (`spot` \| `scheduled` \| `capacity-block`).<br>- `instance-state-code` - The state of the instance, as a 16-bit unsigned integer. The high byte is used for internal purposes and should be ignored. The low byte is set based on the state represented. The valid values are: 0 (pending), 16 (running), 32 (shutting-down), 48 (terminated), 64 (stopping), and 80 (stopped).<br>- `instance-state-name` - The state of the instance (`pending` \| `running` \| `shutting-down` \| `terminated` \| `stopping` \| `stopped`).<br>- `instance-type` - The type of instance (for example, `t2.micro`).<br>- `instance.group-id` - The ID of the security group for the instance.<br>- `instance.group-name` - The name of the security group for the instance.<br>- `ip-address` - The public IPv4 address of the instance.<br>- `ipv6-address` - The IPv6 address of the instance.<br>- `kernel-id` - The kernel ID.<br>- `key-name` - The name of the key pair used when the instance was launched.<br>- `launch-index` - When launching multiple instances, this is the index for the instance in the launch group (for example, 0, 1, 2, and so on).<br>- `launch-time` - The time when the instance was launched, in the ISO 8601 format in the UTC time zone (YYYY-MM-DDThh:mm:ss.sssZ), for example, `2021-09-29T11:04:43.305Z`. You can use a wildcard (`*`), for example, `2021-09-29T*`, which matches an entire day.<br>- `maintenance-options.auto-recovery` - The current automatic recovery behavior of the instance (`disabled` \| `default`).<br>- `metadata-options.http-endpoint` - The status of access to the HTTP metadata endpoint on your instance (`enabled` \| `disabled`)<br>- `metadata-options.http-protocol-ipv4` - Indicates whether the IPv4 endpoint is enabled (`disabled` \| `enabled`).<br>- `metadata-options.http-protocol-ipv6` - Indicates whether the IPv6 endpoint is enabled (`disabled` \| `enabled`).<br>- `metadata-options.http-put-response-hop-limit` - The HTTP metadata request put response hop limit (integer, possible values `1` to `64`)<br>- `metadata-options.http-tokens` - The metadata request authorization state (`optional` \| `required`)<br>- `metadata-options.instance-metadata-tags` - The status of access to instance tags from the instance metadata (`enabled` \| `disabled`)<br>- `metadata-options.state` - The state of the metadata option changes (`pending` \| `applied`).<br>- `monitoring-state` - Indicates whether detailed monitoring is enabled (`disabled` \| `enabled`).<br>- `network-interface.addresses.association.allocation-id` - The allocation ID.<br>- `network-interface.addresses.association.association-id` - The association ID.<br>- `network-interface.addresses.association.carrier-ip` - The carrier IP address.<br>- `network-interface.addresses.association.customer-owned-ip` - The customer-owned IP address.<br>- `network-interface.addresses.association.ip-owner-id` - The owner ID of the private IPv4 address associated with the network interface.<br>- `network-interface.addresses.association.public-dns-name` - The public DNS name.<br>- `network-interface.addresses.association.public-ip` - The ID of the association of an Elastic IP address (IPv4) with a network interface.<br>- `network-interface.addresses.primary` - Specifies whether the IPv4 address of the network interface is the primary private IPv4 address.<br>- `network-interface.addresses.private-dns-name` - The private DNS name.<br>- `network-interface.addresses.private-ip-address` - The private IPv4 address associated with the network interface.<br>- `network-interface.association.allocation-id` - The allocation ID returned when you allocated the Elastic IP address (IPv4) for your network interface.<br>- `network-interface.association.association-id` - The association ID returned when the network interface was associated with an IPv4 address.<br>- `network-interface.association.carrier-ip` - The customer-owned IP address.<br>- `network-interface.association.customer-owned-ip` - The customer-owned IP address.<br>- `network-interface.association.ip-owner-id` - The owner of the Elastic IP address (IPv4) associated with the network interface.<br>- `network-interface.association.public-dns-name` - The public DNS name.<br>- `network-interface.association.public-ip` - The address of the Elastic IP address (IPv4) bound to the network interface.<br>- `network-interface.attachment.attach-time` - The time that the network interface was attached to an instance.<br>- `network-interface.attachment.attachment-id` - The ID of the interface attachment.<br>- `network-interface.attachment.delete-on-termination` - Specifies whether the attachment is deleted when an instance is terminated.<br>- `network-interface.attachment.device-index` - The device index to which the network interface is attached.<br>- `network-interface.attachment.instance-id` - The ID of the instance to which the network interface is attached.<br>- `network-interface.attachment.instance-owner-id` - The owner ID of the instance to which the network interface is attached.<br>- `network-interface.attachment.network-card-index` - The index of the network card.<br>- `network-interface.attachment.status` - The status of the attachment (`attaching` \| `attached` \| `detaching` \| `detached`).<br>- `network-interface.availability-zone` - The Availability Zone for the network interface.<br>- `network-interface.deny-all-igw-traffic` - A Boolean that indicates whether a network interface with an IPv6 address is unreachable from the public internet.<br>- `network-interface.description` - The description of the network interface.<br>- `network-interface.group-id` - The ID of a security group associated with the network interface.<br>- `network-interface.group-name` - The name of a security group associated with the network interface.<br>- `network-interface.ipv4-prefixes.ipv4-prefix` - The IPv4 prefixes that are assigned to the network interface.<br>- `network-interface.ipv6-address` - The IPv6 address associated with the network interface.<br>- `network-interface.ipv6-addresses.ipv6-address` - The IPv6 address associated with the network interface.<br>- `network-interface.ipv6-addresses.is-primary-ipv6` - A Boolean that indicates whether this is the primary IPv6 address.<br>- `network-interface.ipv6-native` - A Boolean that indicates whether this is an IPv6 only network interface.<br>- `network-interface.ipv6-prefixes.ipv6-prefix` - The IPv6 prefix assigned to the network interface.<br>- `network-interface.mac-address` - The MAC address of the network interface.<br>- `network-interface.network-interface-id` - The ID of the network interface.<br>- `network-interface.operator.managed` - A Boolean that indicates whether the instance has a managed network interface.<br>- `network-interface.operator.principal` - The principal that manages the network interface. Only valid for instances with managed network interfaces, where `managed` is `true`.<br>- `network-interface.outpost-arn` - The ARN of the Outpost.<br>- `network-interface.owner-id` - The ID of the owner of the network interface.<br>- `network-interface.private-dns-name` - The private DNS name of the network interface.<br>- `network-interface.private-ip-address` - The private IPv4 address.<br>- `network-interface.public-dns-name` - The public DNS name.<br>- `network-interface.requester-id` - The requester ID for the network interface.<br>- `network-interface.requester-managed` - Indicates whether the network interface is being managed by Amazon Web Services.<br>- `network-interface.status` - The status of the network interface (`available`) \| `in-use`).<br>- `network-interface.source-dest-check` - Whether the network interface performs source/destination checking. A value of `true` means that checking is enabled, and `false` means that checking is disabled. The value must be `false` for the network interface to perform network address translation (NAT) in your VPC.<br>- `network-interface.subnet-id` - The ID of the subnet for the network interface.<br>- `network-interface.tag-key` - The key of a tag assigned to the network interface.<br>- `network-interface.tag-value` - The value of a tag assigned to the network interface.<br>- `network-interface.vpc-id` - The ID of the VPC for the network interface.<br>- `network-performance-options.bandwidth-weighting` - Where the performance boost is applied, if applicable. Valid values: `default`, `vpc-1`, `ebs-1`.<br>- `operator.managed` - A Boolean that indicates whether this is a managed instance.<br>- `operator.principal` - The principal that manages the instance. Only valid for managed instances, where `managed` is `true`.<br>- `outpost-arn` - The Amazon Resource Name (ARN) of the Outpost.<br>- `owner-id` - The Amazon Web Services account ID of the instance owner.<br>- `placement-group-name` - The name of the placement group for the instance.<br>- `placement-partition-number` - The partition in which the instance is located.<br>- `platform` - The platform. To list only Windows instances, use `windows`.<br>- `platform-details` - The platform (`Linux/UNIX` \| `Red Hat BYOL Linux` \| `Red Hat Enterprise Linux` \| `Red Hat Enterprise Linux with HA` \| `Red Hat Enterprise Linux with High Availability` \| `Red Hat Enterprise Linux with SQL Server Standard and HA` \| `Red Hat Enterprise Linux with SQL Server Enterprise and HA` \| `Red Hat Enterprise Linux with SQL Server Standard` \| `Red Hat Enterprise Linux with SQL Server Web` \| `Red Hat Enterprise Linux with SQL Server Enterprise` \| `SQL Server Enterprise` \| `SQL Server Standard` \| `SQL Server Web` \| `SUSE Linux` \| `Ubuntu Pro` \| `Windows` \| `Windows BYOL` \| `Windows with SQL Server Enterprise` \| `Windows with SQL Server Standard` \| `Windows with SQL Server Web`).<br>- `private-dns-name` - The private IPv4 DNS name of the instance.<br>- `private-dns-name-options.enable-resource-name-dns-a-record` - A Boolean that indicates whether to respond to DNS queries for instance hostnames with DNS A records.<br>- `private-dns-name-options.enable-resource-name-dns-aaaa-record` - A Boolean that indicates whether to respond to DNS queries for instance hostnames with DNS AAAA records.<br>- `private-dns-name-options.hostname-type` - The type of hostname (`ip-name` \| `resource-name`).<br>- `private-ip-address` - The private IPv4 address of the instance. This can only be used to filter by the primary IP address of the network interface attached to the instance. To filter by additional IP addresses assigned to the network interface, use the filter `network-interface.addresses.private-ip-address`.<br>- `product-code` - The product code associated with the AMI used to launch the instance.<br>- `product-code.type` - The type of product code (`devpay` \| `marketplace`).<br>- `ramdisk-id` - The RAM disk ID.<br>- `reason` - The reason for the current state of the instance (for example, shows "User Initiated [date]" when you stop or terminate the instance). Similar to the state-reason-code filter.<br>- `requester-id` - The ID of the entity that launched the instance on your behalf (for example, Amazon Web Services Management Console, Auto Scaling, and so on).<br>- `reservation-id` - The ID of the instance's reservation. A reservation ID is created any time you launch an instance. A reservation ID has a one-to-one relationship with an instance launch request, but can be associated with more than one instance if you launch multiple instances using the same launch request. For example, if you launch one instance, you get one reservation ID. If you launch ten instances using the same launch request, you also get one reservation ID.<br>- `root-device-name` - The device name of the root device volume (for example, `/dev/sda1`).<br>- `root-device-type` - The type of the root device volume (`ebs` \| `instance-store`).<br>- `source-dest-check` - Indicates whether the instance performs source/destination checking. A value of `true` means that checking is enabled, and `false` means that checking is disabled. The value must be `false` for the instance to perform network address translation (NAT) in your VPC.<br>- `spot-instance-request-id` - The ID of the Spot Instance request.<br>- `state-reason-code` - The reason code for the state change.<br>- `state-reason-message` - A message that describes the state change.<br>- `subnet-id` - The ID of the subnet for the instance.<br>- `tag:<key>` - The key/value combination of a tag assigned to the resource. Use the tag key in the filter name and the tag value as the filter value. For example, to find all resources that have a tag with the key `Owner` and the value `TeamA`, specify `tag:Owner` for the filter name and `TeamA` for the filter value.<br>- `tag-key` - The key of a tag assigned to the resource. Use this filter to find all resources that have a tag with a specific key, regardless of the tag value.<br>- `tenancy` - The tenancy of an instance (`dedicated` \| `default` \| `host`).<br>- `tpm-support` - Indicates if the instance is configured for NitroTPM support (`v2.0`).<br>- `usage-operation` - The usage operation value for the instance (`RunInstances` \| `RunInstances:00g0` \| `RunInstances:0010` \| `RunInstances:1010` \| `RunInstances:1014` \| `RunInstances:1110` \| `RunInstances:0014` \| `RunInstances:0210` \| `RunInstances:0110` \| `RunInstances:0100` \| `RunInstances:0004` \| `RunInstances:0200` \| `RunInstances:000g` \| `RunInstances:0g00` \| `RunInstances:0002` \| `RunInstances:0800` \| `RunInstances:0102` \| `RunInstances:0006` \| `RunInstances:0202`).<br>- `usage-operation-update-time` - The time that the usage operation was last updated, for example, `2022-09-15T17:15:20.000Z`.<br>- `virtualization-type` - The virtualization type of the instance (`paravirtual` \| `hvm`).<br>- `vpc-id` - The ID of the VPC that the instance is running in. |
| `NextToken` | string | no |  | The token returned from a previous paginated request. Pagination continues from the end of the items returned by the previous request. |
| `MaxResults` | integer | no |  | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination).<br>You cannot specify this parameter and the instance IDs parameter in the same request. |

Response (`DescribeInstancesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | The token to include in another request to get the next page of items. This value is `null` when there are no more items to return. |
| `Reservations` | list<[Reservation](shapes-14.md#reservation)> |  | Information about the reservations. |

Example from the model (`smithy.api#examples` of `DescribeInstances`, lines 47772-47781 of the model file, verbatim): To describe an Amazon EC2 instance

```json
          {
            "title": "To describe an Amazon EC2 instance",
            "documentation": "This example describes the specified instance.",
            "input": {
              "InstanceIds": [
                "i-1234567890abcdef0"
              ]
            },
            "output": {}
          },
```

Example from the model (`smithy.api#examples` of `DescribeInstances`, lines 47782-47796 of the model file, verbatim): To describe the instances with a specific tag

```json
          {
            "title": "To describe the instances with a specific tag",
            "documentation": "This example describes the instances with the Purpose=test tag.",
            "input": {
              "Filters": [
                {
                  "Name": "tag:Purpose",
                  "Values": [
                    "test"
                  ]
                }
              ]
            },
            "output": {}
          },
```

Example from the model (`smithy.api#examples` of `DescribeInstances`, lines 47797-47811 of the model file, verbatim): To describe the instances with a specific instance type

```json
          {
            "title": "To describe the instances with a specific instance type",
            "documentation": "This example describes the instances with the t2.micro instance type.",
            "input": {
              "Filters": [
                {
                  "Name": "instance-type",
                  "Values": [
                    "t2.micro"
                  ]
                }
              ]
            },
            "output": {}
          }
```

### `DescribeInternetGateways`

- Describes your internet gateways. The default is to describe all your internet gateways. Alternatively, you can specify specific internet gateway IDs or filter the results to include only the internet gateways that match specific criteria.
- HTTP: `POST /` with `Action=DescribeInternetGateways`
- CLI: `aws ec2 describe-internet-gateways`
- boto3: `describe_internet_gateways` (client `ec2`)
- IAM actions: `ec2:DescribeInternetGateways`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `InternetGateways`, pageSize `MaxResults`

Request (`DescribeInternetGatewaysRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no |  | The token returned from a previous paginated request. Pagination continues from the end of the items returned by the previous request. |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination). |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `InternetGatewayIds` | list<string> | no |  | The IDs of the internet gateways.<br>Default: Describes all your internet gateways. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | The filters.<br>- `attachment.state` - The current state of the attachment between the gateway and the VPC (`available`). Present only if a VPC is attached.<br>- `attachment.vpc-id` - The ID of an attached VPC.<br>- `internet-gateway-id` - The ID of the Internet gateway.<br>- `owner-id` - The ID of the Amazon Web Services account that owns the internet gateway.<br>- `tag` - The key/value combination of a tag assigned to the resource. Use the tag key in the filter name and the tag value as the filter value. For example, to find all resources that have a tag with the key `Owner` and the value `TeamA`, specify `tag:Owner` for the filter name and `TeamA` for the filter value.<br>- `tag-key` - The key of a tag assigned to the resource. Use this filter to find all resources assigned a tag with a specific key, regardless of the tag value. |

Response (`DescribeInternetGatewaysResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InternetGateways` | list<[InternetGateway](shapes-11.md#internetgateway)> |  | Information about the internet gateways. |
| `NextToken` | string |  | The token to include in another request to get the next page of items. This value is `null` when there are no more items to return. |

Example from the model (`smithy.api#examples` of `DescribeInternetGateways`, lines 48072-48099 of the model file, verbatim): To describe the Internet gateway for a VPC

```json
          {
            "title": "To describe the Internet gateway for a VPC",
            "documentation": "This example describes the Internet gateway for the specified VPC.",
            "input": {
              "Filters": [
                {
                  "Name": "attachment.vpc-id",
                  "Values": [
                    "vpc-a01106c2"
                  ]
                }
              ]
            },
            "output": {
              "InternetGateways": [
                {
                  "Tags": [],
                  "InternetGatewayId": "igw-c0a643a9",
                  "Attachments": [
                    {
                      "State": "attached",
                      "VpcId": "vpc-a01106c2"
                    }
                  ]
                }
              ]
            }
          }
```

### `DescribeIpamByoasn`

- Describes your Autonomous System Numbers (ASNs), their provisioning statuses, and the BYOIP CIDRs with which they are associated. For more information, see [Tutorial: Bring your ASN to IPAM](https://docs.aws.amazon.com/vpc/latest/ipam/tutorials-byoasn.html) in the Amazon VPC IPAM guide.
- HTTP: `POST /` with `Action=DescribeIpamByoasn`
- CLI: `aws ec2 describe-ipam-byoasn`
- boto3: `describe_ipam_byoasn` (client `ec2`)
- IAM actions: `ec2:DescribeIpamByoasn`

Request (`DescribeIpamByoasnRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `NextToken` | string | no |  | The token for the next page of results. |

Response (`DescribeIpamByoasnResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Byoasns` | list<[Byoasn](shapes-1.md#byoasn)> |  | ASN and BYOIP CIDR associations. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `DescribeIpamExternalResourceVerificationTokens`

- Describe verification tokens.<br>A verification token is an Amazon Web Services-generated random value that you can use to prove ownership of an external resource. For example, you can use a verification token to validate that you control a public IP address range when you bring an IP address range to Amazon Web Services (BYOIP).
- HTTP: `POST /` with `Action=DescribeIpamExternalResourceVerificationTokens`
- CLI: `aws ec2 describe-ipam-external-resource-verification-tokens`
- boto3: `describe_ipam_external_resource_verification_tokens` (client `ec2`)
- IAM actions: `ec2:DescribeIpamExternalResourceVerificationTokens`

Request (`DescribeIpamExternalResourceVerificationTokensRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters for the request. For more information about filtering, see [Filtering CLI output](https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-filter.html).<br>Available filters:<br>- `ipam-arn`<br>- `ipam-external-resource-verification-token-arn`<br>- `ipam-external-resource-verification-token-id`<br>- `ipam-id`<br>- `ipam-region`<br>- `state`<br>- `status`<br>- `token-name`<br>- `token-value` |
| `NextToken` | string | no |  | The token for the next page of results. |
| `MaxResults` | integer | no | range 1..1000 | The maximum number of tokens to return in one page of results. |
| `IpamExternalResourceVerificationTokenIds` | list<string> | no |  | Verification token IDs. |

Response (`DescribeIpamExternalResourceVerificationTokensResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |
| `IpamExternalResourceVerificationTokens` | list<[IpamExternalResourceVerificationToken](shapes-12.md#ipamexternalresourceverificationtoken)> |  | Verification tokens. |

### `DescribeIpamInternetRegistryAssociations`

- Describes one or more IPAM internet registry associations. We recommend using pagination to ensure that the operation returns quickly and successfully.
- HTTP: `POST /` with `Action=DescribeIpamInternetRegistryAssociations`
- CLI: `aws ec2 describe-ipam-internet-registry-associations`
- boto3: `describe_ipam_internet_registry_associations` (client `ec2`)
- IAM actions: `ec2:DescribeIpamInternetRegistryAssociations`

Request (`DescribeIpamInternetRegistryAssociationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the operation, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `IpamInternetRegistryAssociationIds` | list<string> | no |  | The IDs of the internet registry associations to describe. |
| `MaxResults` | integer | no | range 1..1000 | The maximum number of results to return in a single call. If not specified, all available results are returned. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `NextToken` | string | no |  | The token for the next page of results. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters to apply to the results. |

Response (`DescribeIpamInternetRegistryAssociationsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | The token to use to retrieve the next page of results. |
| `IpamInternetRegistryAssociations` | list<[IpamInternetRegistryAssociation](shapes-11.md#ipaminternetregistryassociation)> |  | The internet registry associations. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/ec2/service/2016-11-15/ec2-2016-11-15.json (api-models-aws commit `2db75858fb106a3570a7f936172e785c7b2f12c1`, 2026-12-23). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Mentions deprecation: input members of the operation `DescribeImageAttribute`: the model description of `Attribute` says "Note: The blockDeviceMapping attribute is deprecated. Using this attribute returns the Client.AuthFailure error. To get information about the block device mappings for an AMI, describe the image instead." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Mentions deprecation: the model description of the operation `DescribeInstanceImageMetadata` says "Describes the AMI that was used to launch an instance, even if the AMI is deprecated, deregistered, made private (no longer public or shared with your account), or not allowed." (no `smithy.api#deprecated` trait; the text may refer to another item or to a status value, so read it for what is deprecated).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ec2.html (Service Authorization Reference, retrieved 2026-12-26 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/93adfcc4416bbc214dd719b54710844bd8b16394/botocore/data/ec2/2016-11-15/service-2.json (botocore 1.45.8: tag object `8b3527426eb0010989a84c5932a38b68700aa79c`, commit `93adfcc4416bbc214dd719b54710844bd8b16394`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/ec2/index.html (AWS CLI v2 command reference 2.44.8, retrieved 2026-12-26). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
