---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/networkmonitor/service/2023-08-01/networkmonitor-2023-08-01.json
---

# Amazon CloudWatch Network Monitor operations (networkmonitor)

## Signature / Usage

Operations of `networkmonitor` (sdkId `NetworkMonitor`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CreateMonitor`, built from the `smithy.api#http` trait; no values or body.

```http
POST /monitors HTTP/1.1
```

## Options / Props

### `CreateMonitor`

- Creates a monitor between a source subnet and destination IP address. Within a monitor you'll create one or more probes that monitor network traffic between your source Amazon Web Services VPC subnets and your destination IP addresses. Each probe then aggregates and sends metrics to Amazon CloudWatch.<br>You can also create a monitor with probes using this command. For each probe, you define the following:<br>- `source`—The subnet IDs where the probes will be created.<br>- `destination`— The target destination IP address for the probe.<br>- `destinationPort`—Required only if the protocol is `TCP`.<br>- `protocol`—The communication protocol between the source and destination. This will be either `TCP` or `ICMP`.<br>- `packetSize`—The size of the packets. This must be a number between `56` and `8500`.<br>- (Optional) `tags` —Key-value pairs created and assigned to the probe.
- HTTP: `POST /monitors`
- CLI: `aws networkmonitor create-monitor`
- boto3: `create_monitor` (client `networkmonitor`)
- IAM actions: `networkmonitor:CreateMonitor`, `networkmonitor:TagResource`
- Idempotent

Request (`CreateMonitorInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `monitorName` | string | body | yes | length 1..200; pattern `^[a-zA-Z0-9_-]+$` | The name identifying the monitor. It can contain only letters, underscores (\_), or dashes (-), and can be up to 200 characters. |
| `probes` | list<[CreateMonitorProbeInput](shapes-1.md#createmonitorprobeinput)> | body | no |  | Displays a list of all of the probes created for a monitor. |
| `aggregationPeriod` | long | body | no | range 30.. | The time, in seconds, that metrics are aggregated and sent to Amazon CloudWatch. Valid values are either `30` or `60`. `60` is the default if no period is chosen. |
| `clientToken` | string | body | no |  | Unique, case-sensitive identifier to ensure the idempotency of the request. Only returned if a client token was provided in the request. |
| `tags` | map<string, string> | body | no | length 0..200 | The list of key-value pairs created and assigned to the monitor. |

Response (`CreateMonitorOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `monitorArn` | string | body | length 20..512; pattern `^arn:.*$` | The ARN of the monitor. |
| `monitorName` | string | body | length 1..200; pattern `^[a-zA-Z0-9_-]+$` | The name of the monitor. |
| `state` | [MonitorState](shapes-1.md#monitorstate) | body |  | The state of the monitor. |
| `aggregationPeriod` | long | body | range 30.. | The number of seconds that metrics are aggregated by and sent to Amazon CloudWatch. This will be either `30` or `60`. |
| `tags` | map<string, string> | body | length 0..200 | The list of key-value pairs assigned to the monitor. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateProbe`

- Create a probe within a monitor. Once you create a probe, and it begins monitoring your network traffic, you'll incur billing charges for that probe. This action requires the `monitorName` parameter. Run `ListMonitors` to get a list of monitor names. Note the name of the `monitorName` you want to create the probe for.
- HTTP: `POST /monitors/{monitorName}/probes`
- CLI: `aws networkmonitor create-probe`
- boto3: `create_probe` (client `networkmonitor`)
- IAM actions: `networkmonitor:CreateProbe`, `networkmonitor:TagResource`
- Idempotent

Request (`CreateProbeInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `monitorName` | string | uri | yes | length 1..200; pattern `^[a-zA-Z0-9_-]+$` | The name of the monitor to associated with the probe. |
| `probe` | [ProbeInput](shapes-1.md#probeinput) | body | yes |  | Describes the details of an individual probe for a monitor. |
| `clientToken` | string | body | no |  | Unique, case-sensitive identifier to ensure the idempotency of the request. Only returned if a client token was provided in the request. |
| `tags` | map<string, string> | body | no | length 0..200 | The list of key-value pairs created and assigned to the probe. |

Response (`CreateProbeOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `probeId` | string | body | pattern `^probe-[a-z0-9A-Z-]{21,64}$` | The ID of the probe for which details are returned. |
| `probeArn` | string | body | length 20..2048; pattern `^arn:.*$` | The ARN of the probe. |
| `sourceArn` | string | body | length 20..2048; pattern `^arn:.*$` | The ARN of the probe. |
| `destination` | string | body | length 1..255 | The destination IP address for the monitor. This must be either an IPv4 or IPv6 address. |
| `destinationPort` | integer | body | range 0..65536 | The port associated with the `destination`. This is required only if the `protocol` is `TCP` and must be a number between `1` and `65536`. |
| `protocol` | [Protocol](shapes-1.md#protocol) | body |  | The protocol used for the network traffic between the `source` and `destination`. This must be either `TCP` or `ICMP`. |
| `packetSize` | integer | body | range 56..8500 | The size of the packets sent between the source and destination. This must be a number between `56` and `8500`. |
| `addressFamily` | [AddressFamily](shapes-1.md#addressfamily) | body |  | Indicates whether the IP address is `IPV4` or `IPV6`. |
| `vpcId` | string | body | pattern `^vpc-[a-zA-Z0-9]{8,32}$` | The ID of the source VPC or subnet. |
| `state` | [ProbeState](shapes-1.md#probestate) | body |  | The state of the probe. |
| `createdAt` | timestamp | body |  | The time and date that the probe was created. |
| `modifiedAt` | timestamp | body |  | The time and date when the probe was last modified. |
| `tags` | map<string, string> | body | length 0..200 | The list of key-value pairs assigned to the probe. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteMonitor`

- Deletes a specified monitor.<br>This action requires the `monitorName` parameter. Run `ListMonitors` to get a list of monitor names.
- HTTP: `DELETE /monitors/{monitorName}`
- CLI: `aws networkmonitor delete-monitor`
- boto3: `delete_monitor` (client `networkmonitor`)
- IAM actions: `networkmonitor:DeleteMonitor`
- Idempotent

Request (`DeleteMonitorInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `monitorName` | string | uri | yes | length 1..200; pattern `^[a-zA-Z0-9_-]+$` | The name of the monitor to delete. |

Response (`DeleteMonitorOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteProbe`

- Deletes the specified probe. Once a probe is deleted you'll no longer incur any billing fees for that probe.<br>This action requires both the `monitorName` and `probeId` parameters. Run `ListMonitors` to get a list of monitor names. Run `GetMonitor` to get a list of probes and probe IDs. You can only delete a single probe at a time using this action.
- HTTP: `DELETE /monitors/{monitorName}/probes/{probeId}`
- CLI: `aws networkmonitor delete-probe`
- boto3: `delete_probe` (client `networkmonitor`)
- IAM actions: `networkmonitor:DeleteProbe`
- Idempotent

Request (`DeleteProbeInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `monitorName` | string | uri | yes | length 1..200; pattern `^[a-zA-Z0-9_-]+$` | The name of the monitor to delete. |
| `probeId` | string | uri | yes | pattern `^probe-[a-z0-9A-Z-]{21,64}$` | The ID of the probe to delete. |

Response (`DeleteProbeOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetMonitor`

- Returns details about a specific monitor.<br>This action requires the `monitorName` parameter. Run `ListMonitors` to get a list of monitor names.
- HTTP: `GET /monitors/{monitorName}`
- CLI: `aws networkmonitor get-monitor`
- boto3: `get_monitor` (client `networkmonitor`)
- IAM actions: `networkmonitor:GetMonitor`
- Read-only

Request (`GetMonitorInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `monitorName` | string | uri | yes | length 1..200; pattern `^[a-zA-Z0-9_-]+$` | The name of the monitor that details are returned for. |

Response (`GetMonitorOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `monitorArn` | string | body | length 20..512; pattern `^arn:.*$` | The ARN of the selected monitor. |
| `monitorName` | string | body | length 1..200; pattern `^[a-zA-Z0-9_-]+$` | The name of the monitor. |
| `state` | [MonitorState](shapes-1.md#monitorstate) | body |  | Lists the status of the `state` of each monitor. |
| `aggregationPeriod` | long | body | range 30.. | The aggregation period for the specified monitor. |
| `tags` | map<string, string> | body | length 0..200 | The list of key-value pairs assigned to the monitor. |
| `probes` | list<[Probe](shapes-1.md#probe)> | body |  | The details about each probe associated with that monitor. |
| `createdAt` | timestamp | body |  | The time and date when the monitor was created. |
| `modifiedAt` | timestamp | body |  | The time and date when the monitor was last modified. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetProbe`

- Returns the details about a probe. This action requires both the `monitorName` and `probeId` parameters. Run `ListMonitors` to get a list of monitor names. Run `GetMonitor` to get a list of probes and probe IDs.
- HTTP: `GET /monitors/{monitorName}/probes/{probeId}`
- CLI: `aws networkmonitor get-probe`
- boto3: `get_probe` (client `networkmonitor`)
- IAM actions: `networkmonitor:GetProbe`
- Read-only

Request (`GetProbeInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `monitorName` | string | uri | yes | length 1..200; pattern `^[a-zA-Z0-9_-]+$` | The name of the monitor associated with the probe. Run `ListMonitors` to get a list of monitor names. |
| `probeId` | string | uri | yes | pattern `^probe-[a-z0-9A-Z-]{21,64}$` | The ID of the probe to get information about. Run `GetMonitor` action to get a list of probes and probe IDs for the monitor. |

Response (`GetProbeOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `probeId` | string | body | pattern `^probe-[a-z0-9A-Z-]{21,64}$` | The ID of the probe for which details are returned. |
| `probeArn` | string | body | length 20..2048; pattern `^arn:.*$` | The ARN of the probe. |
| `sourceArn` | string | body | length 20..2048; pattern `^arn:.*$` | The ARN of the probe. |
| `destination` | string | body | length 1..255 | The destination IP address for the monitor. This must be either an IPv4 or IPv6 address. |
| `destinationPort` | integer | body | range 0..65536 | The port associated with the `destination`. This is required only if the `protocol` is `TCP` and must be a number between `1` and `65536`. |
| `protocol` | [Protocol](shapes-1.md#protocol) | body |  | The protocol used for the network traffic between the `source` and `destination`. This must be either `TCP` or `ICMP`. |
| `packetSize` | integer | body | range 56..8500 | The size of the packets sent between the source and destination. This must be a number between `56` and `8500`. |
| `addressFamily` | [AddressFamily](shapes-1.md#addressfamily) | body |  | Indicates whether the IP address is `IPV4` or `IPV6`. |
| `vpcId` | string | body | pattern `^vpc-[a-zA-Z0-9]{8,32}$` | The ID of the source VPC or subnet. |
| `state` | [ProbeState](shapes-1.md#probestate) | body |  | The state of the probe. |
| `createdAt` | timestamp | body |  | The time and date that the probe was created. |
| `modifiedAt` | timestamp | body |  | The time and date that the probe was last modified. |
| `tags` | map<string, string> | body | length 0..200 | The list of key-value pairs assigned to the probe. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListMonitors`

- Returns a list of all of your monitors.
- HTTP: `GET /monitors`
- CLI: `aws networkmonitor list-monitors`
- boto3: `list_monitors` (client `networkmonitor`)
- IAM actions: `networkmonitor:ListMonitors`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `monitors`
- Read-only

Request (`ListMonitorsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no | length 0..4096 | The token for the next page of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..25 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value.<br>If `MaxResults` is given a value larger than 100, only 100 results are returned. |
| `state` | string | query `state` | no |  | The list of all monitors and their states. |

Response (`ListMonitorsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `monitors` | list<[MonitorSummary](shapes-1.md#monitorsummary)> | body |  | Lists individual details about each of your monitors. |
| `nextToken` | string | body |  | The token for the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTagsForResource`

- Lists the tags assigned to this resource.
- HTTP: `GET /tags/{resourceArn}`
- CLI: `aws networkmonitor list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `networkmonitor`)
- IAM actions: `networkmonitor:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 20..2048; pattern `^arn:.*$` | The |

Response (`ListTagsForResourceOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tags` | map<string, string> | body | length 0..200 | Lists the tags assigned to the resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `TagResource`

- Adds key-value pairs to a monitor or probe.
- HTTP: `POST /tags/{resourceArn}`
- CLI: `aws networkmonitor tag-resource`
- boto3: `tag_resource` (client `networkmonitor`)
- IAM actions: `networkmonitor:TagResource`
- Idempotent

Request (`TagResourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 20..2048; pattern `^arn:.*$` | The ARN of the monitor or probe to tag. |
| `tags` | map<string, string> | body | yes | length 0..200 | The list of key-value pairs assigned to the monitor or probe. |

Response (`TagResourceOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UntagResource`

- Removes a key-value pair from a monitor or probe.
- HTTP: `DELETE /tags/{resourceArn}`
- CLI: `aws networkmonitor untag-resource`
- boto3: `untag_resource` (client `networkmonitor`)
- IAM actions: `networkmonitor:UntagResource`
- Idempotent

Request (`UntagResourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 20..2048; pattern `^arn:.*$` | The ARN of the monitor or probe that the tag should be removed from. |
| `tagKeys` | list<string> | query `tagKeys` | yes | length 0..200 | The key-value pa |

Response (`UntagResourceOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateMonitor`

- Updates the `aggregationPeriod` for a monitor. Monitors support an `aggregationPeriod` of either `30` or `60` seconds. This action requires the `monitorName` and `probeId` parameter. Run `ListMonitors` to get a list of monitor names.
- HTTP: `PATCH /monitors/{monitorName}`
- CLI: `aws networkmonitor update-monitor`
- boto3: `update_monitor` (client `networkmonitor`)
- IAM actions: `networkmonitor:UpdateMonitor`
- Idempotent

Request (`UpdateMonitorInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `monitorName` | string | uri | yes | length 1..200; pattern `^[a-zA-Z0-9_-]+$` | The name of the monitor to update. |
| `aggregationPeriod` | long | body | yes | range 30.. | The aggregation time, in seconds, to change to. This must be either `30` or `60`. |

Response (`UpdateMonitorOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `monitorArn` | string | body | length 20..512; pattern `^arn:.*$` | The ARN of the monitor that was updated. |
| `monitorName` | string | body | length 1..200; pattern `^[a-zA-Z0-9_-]+$` | The name of the monitor that was updated. |
| `state` | [MonitorState](shapes-1.md#monitorstate) | body |  | The state of the updated monitor. |
| `aggregationPeriod` | long | body | range 30.. | The changed aggregation period. |
| `tags` | map<string, string> | body | length 0..200 | The list of key-value pairs associated with the monitor. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateProbe`

- Updates a monitor probe. This action requires both the `monitorName` and `probeId` parameters. Run `ListMonitors` to get a list of monitor names. Run `GetMonitor` to get a list of probes and probe IDs.<br>You can update the following para create a monitor with probes using this command. For each probe, you define the following:<br>- `state`—The state of the probe.<br>- `destination`— The target destination IP address for the probe.<br>- `destinationPort`—Required only if the protocol is `TCP`.<br>- `protocol`—The communication protocol between the source and destination. This will be either `TCP` or `ICMP`.<br>- `packetSize`—The size of the packets. This must be a number between `56` and `8500`.<br>- (Optional) `tags` —Key-value pairs created and assigned to the probe.
- HTTP: `PATCH /monitors/{monitorName}/probes/{probeId}`
- CLI: `aws networkmonitor update-probe`
- boto3: `update_probe` (client `networkmonitor`)
- IAM actions: `networkmonitor:UpdateProbe`
- Idempotent

Request (`UpdateProbeInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `monitorName` | string | uri | yes | length 1..200; pattern `^[a-zA-Z0-9_-]+$` | The name of the monitor that the probe was updated for. |
| `probeId` | string | uri | yes | pattern `^probe-[a-z0-9A-Z-]{21,64}$` | The ID of the probe to update. |
| `state` | [ProbeState](shapes-1.md#probestate) | body | no |  | The state of the probe update. |
| `destination` | string | body | no | length 1..255 | The updated IP address for the probe destination. This must be either an IPv4 or IPv6 address. |
| `destinationPort` | integer | body | no | range 0..65536 | The updated port for the probe destination. This is required only if the `protocol` is `TCP` and must be a number between `1` and `65536`. |
| `protocol` | [Protocol](shapes-1.md#protocol) | body | no |  | The updated network protocol for the destination. This can be either `TCP` or `ICMP`. If the protocol is `TCP`, then `port` is also required. |
| `packetSize` | integer | body | no | range 56..8500 | he updated packets size for network traffic between the source and destination. This must be a number between `56` and `8500`. |

Response (`UpdateProbeOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `probeId` | string | body | pattern `^probe-[a-z0-9A-Z-]{21,64}$` | The updated ID of the probe. |
| `probeArn` | string | body | length 20..2048; pattern `^arn:.*$` | The updated ARN of the probe. |
| `sourceArn` | string | body | length 20..2048; pattern `^arn:.*$` | The updated ARN of the source subnet. |
| `destination` | string | body | length 1..255 | The updated destination IP address for the probe. |
| `destinationPort` | integer | body | range 0..65536 | The updated destination port. This must be a number between `1` and `65536`. |
| `protocol` | [Protocol](shapes-1.md#protocol) | body |  | The updated protocol for the probe. |
| `packetSize` | integer | body | range 56..8500 | The updated packet size for the probe. |
| `addressFamily` | [AddressFamily](shapes-1.md#addressfamily) | body |  | The updated IP address family. This must be either `IPV4` or `IPV6`. |
| `vpcId` | string | body | pattern `^vpc-[a-zA-Z0-9]{8,32}$` | The updated ID of the source VPC subnet ID. |
| `state` | [ProbeState](shapes-1.md#probestate) | body |  | The state of the updated probe. |
| `createdAt` | timestamp | body |  | The time and date that the probe was created. |
| `modifiedAt` | timestamp | body |  | The time and date that the probe was last updated. |
| `tags` | map<string, string> | body | length 0..200 | Update tags for a probe. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/networkmonitor/service/2023-08-01/networkmonitor-2023-08-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_networkmonitor.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/networkmonitor/2023-08-01/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/networkmonitor/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
