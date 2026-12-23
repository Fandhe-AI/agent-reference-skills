---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/network-firewall/service/2020-11-12/network-firewall-2020-11-12.json
---

# AWS Network Firewall operations (network-firewall) (part 2/2)

## Signature / Usage

Operations of `network-firewall` (sdkId `Network Firewall`, protocol `awsJson1_0`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `StartAnalysisReport`, built from the `awsJson1_0` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: NetworkFirewall_20201112.StartAnalysisReport
```

## Options / Props

### `StartAnalysisReport`

- Generates a traffic analysis report for the timeframe and traffic type you specify.<br>For information on the contents of a traffic analysis report, see AnalysisReport.
- HTTP: `POST /` with `X-Amz-Target: NetworkFirewall_20201112.StartAnalysisReport`
- CLI: `aws network-firewall start-analysis-report`
- boto3: `start_analysis_report` (client `network-firewall`)
- IAM actions: `network-firewall:StartAnalysisReport`

Request (`StartAnalysisReportRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FirewallName` | string | no | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The descriptive name of the firewall. You can't change the name of a firewall after you create it.<br>You must specify the ARN or the name, and you can specify both. |
| `FirewallArn` | string | no | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the firewall.<br>You must specify the ARN or the name, and you can specify both. |
| `AnalysisType` | [EnabledAnalysisType](shapes-1.md#enabledanalysistype) | yes |  | The type of traffic that will be used to generate a report. |

Response (`StartAnalysisReportResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AnalysisReportId` | string | length 1..128; pattern `^\S+$` | The unique ID of the query that ran when you requested an analysis report. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `StartFlowCapture`

- Begins capturing the flows in a firewall, according to the filters you define. Captures are similar, but not identical to snapshots. Capture operations provide visibility into flows that are not closed and are tracked by a firewall's flow table. Unlike snapshots, captures are a time-boxed view.<br>A flow is network traffic that is monitored by a firewall, either by stateful or stateless rules. For traffic to be considered part of a flow, it must share Destination, DestinationPort, Direction, Protocol, Source, and SourcePort.<br>Note:<br>To avoid encountering operation limits, you should avoid starting captures with broad filters, like wide IP ranges. Instead, we recommend you define more specific criteria with `FlowFilters`, like narrow IP ranges, ports, or protocols.
- HTTP: `POST /` with `X-Amz-Target: NetworkFirewall_20201112.StartFlowCapture`
- CLI: `aws network-firewall start-flow-capture`
- boto3: `start_flow_capture` (client `network-firewall`)
- IAM actions: `network-firewall:StartFlowCapture`

Request (`StartFlowCaptureRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FirewallArn` | string | yes | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the firewall. |
| `AvailabilityZone` | string | no |  | The name of the Availability Zone where the firewall is located. For example, `us-east-2a`.<br>Defines the scope a flow operation. You can use up to 20 filters to configure a single flow operation. |
| `AvailabilityZoneId` | string | no |  | The ID of the Availability Zone where the firewall is located. For example, `use2-az1`. Availability Zone IDs are the same in every Amazon Web Services account, so use this parameter when you coordinate resources across accounts. Specify either `AvailabilityZone` or `AvailabilityZoneId`, not both. If you specify both, the request fails. |
| `VpcEndpointAssociationArn` | string | no | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of a VPC endpoint association. |
| `VpcEndpointId` | string | no | length 5..256; pattern `^vpce-[a-zA-Z0-9]*$` | A unique identifier for the primary endpoint associated with a firewall. |
| `MinimumFlowAgeInSeconds` | integer | no |  | The reqested `FlowOperation` ignores flows with an age (in seconds) lower than `MinimumFlowAgeInSeconds`. You provide this for start commands.<br>Note:<br>We recommend setting this value to at least 1 minute (60 seconds) to reduce chance of capturing flows that are not yet established. |
| `FlowFilters` | list<[FlowFilter](shapes-1.md#flowfilter)> | yes |  | Defines the scope a flow operation. You can use up to 20 filters to configure a single flow operation. |

Response (`StartFlowCaptureResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FirewallArn` | string | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the firewall. |
| `FlowOperationId` | string | length 36..36; pattern `^([0-9a-f]{8})-([0-9a-f]{4}-){3}([0-9a-f]{12})$` | A unique identifier for the flow operation. This ID is returned in the responses to start and list commands. You provide to describe commands. |
| `FlowOperationStatus` | [FlowOperationStatus](shapes-1.md#flowoperationstatus) |  | Returns the status of the flow operation. This string is returned in the responses to start, list, and describe commands.<br>If the status is `COMPLETED_WITH_ERRORS`, results may be returned with any number of `Flows` missing from the response. If the status is `FAILED`, `Flows` returned will be empty. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `StartFlowFlush`

- Begins the flushing of traffic from the firewall, according to the filters you define. When the operation starts, impacted flows are temporarily marked as timed out before the Suricata engine prunes, or flushes, the flows from the firewall table.<br>Important:<br>While the flush completes, impacted flows are processed as midstream traffic. This may result in a temporary increase in midstream traffic metrics. We recommend that you double check your stream exception policy before you perform a flush operation.
- HTTP: `POST /` with `X-Amz-Target: NetworkFirewall_20201112.StartFlowFlush`
- CLI: `aws network-firewall start-flow-flush`
- boto3: `start_flow_flush` (client `network-firewall`)
- IAM actions: `network-firewall:StartFlowFlush`

Request (`StartFlowFlushRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FirewallArn` | string | yes | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the firewall. |
| `AvailabilityZone` | string | no |  | The name of the Availability Zone where the firewall is located. For example, `us-east-2a`.<br>Defines the scope a flow operation. You can use up to 20 filters to configure a single flow operation. |
| `AvailabilityZoneId` | string | no |  | The ID of the Availability Zone where the firewall is located. For example, `use2-az1`. Availability Zone IDs are the same in every Amazon Web Services account, so use this parameter when you coordinate resources across accounts. Specify either `AvailabilityZone` or `AvailabilityZoneId`, not both. If you specify both, the request fails. |
| `VpcEndpointAssociationArn` | string | no | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of a VPC endpoint association. |
| `VpcEndpointId` | string | no | length 5..256; pattern `^vpce-[a-zA-Z0-9]*$` | A unique identifier for the primary endpoint associated with a firewall. |
| `MinimumFlowAgeInSeconds` | integer | no |  | The reqested `FlowOperation` ignores flows with an age (in seconds) lower than `MinimumFlowAgeInSeconds`. You provide this for start commands. |
| `FlowFilters` | list<[FlowFilter](shapes-1.md#flowfilter)> | yes |  | Defines the scope a flow operation. You can use up to 20 filters to configure a single flow operation. |

Response (`StartFlowFlushResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FirewallArn` | string | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the firewall. |
| `FlowOperationId` | string | length 36..36; pattern `^([0-9a-f]{8})-([0-9a-f]{4}-){3}([0-9a-f]{12})$` | A unique identifier for the flow operation. This ID is returned in the responses to start and list commands. You provide to describe commands. |
| `FlowOperationStatus` | [FlowOperationStatus](shapes-1.md#flowoperationstatus) |  | Returns the status of the flow operation. This string is returned in the responses to start, list, and describe commands.<br>If the status is `COMPLETED_WITH_ERRORS`, results may be returned with any number of `Flows` missing from the response. If the status is `FAILED`, `Flows` returned will be empty. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `TagResource`

- Adds the specified tags to the specified resource. Tags are key:value pairs that you can use to categorize and manage your resources, for purposes like billing. For example, you might set the tag key to "customer" and the value to the customer name or ID. You can specify one or more tags to add to each Amazon Web Services resource, up to 50 tags for a resource.<br>You can tag the Amazon Web Services resources that you manage through Network Firewall: firewalls, firewall policies, and rule groups.
- HTTP: `POST /` with `X-Amz-Target: NetworkFirewall_20201112.TagResource`
- CLI: `aws network-firewall tag-resource`
- boto3: `tag_resource` (client `network-firewall`)
- IAM actions: `network-firewall:TagResource`

Request (`TagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the resource. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | yes | length 1..200 |  |

Response (`TagResourceResponse`):

(no members)

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `UntagResource`

- Removes the tags with the specified keys from the specified resource. Tags are key:value pairs that you can use to categorize and manage your resources, for purposes like billing. For example, you might set the tag key to "customer" and the value to the customer name or ID. You can specify one or more tags to add to each Amazon Web Services resource, up to 50 tags for a resource.<br>You can manage tags for the Amazon Web Services resources that you manage through Network Firewall: firewalls, firewall policies, and rule groups.
- HTTP: `POST /` with `X-Amz-Target: NetworkFirewall_20201112.UntagResource`
- CLI: `aws network-firewall untag-resource`
- boto3: `untag_resource` (client `network-firewall`)
- IAM actions: `network-firewall:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the resource. |
| `TagKeys` | list<string> | yes | length 1..200 |  |

Response (`UntagResourceResponse`):

(no members)

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `UpdateAvailabilityZoneChangeProtection`

- Modifies the `AvailabilityZoneChangeProtection` setting for a transit gateway-attached firewall. When enabled, this setting prevents accidental changes to the firewall's Availability Zone configuration. This helps protect against disrupting traffic flow in production environments.<br>When enabled, you must disable this protection before using AssociateAvailabilityZones or DisassociateAvailabilityZones to modify the firewall's Availability Zone configuration.
- HTTP: `POST /` with `X-Amz-Target: NetworkFirewall_20201112.UpdateAvailabilityZoneChangeProtection`
- CLI: `aws network-firewall update-availability-zone-change-protection`
- boto3: `update_availability_zone_change_protection` (client `network-firewall`)
- IAM actions: `network-firewall:UpdateAvailabilityZoneChangeProtection`

Request (`UpdateAvailabilityZoneChangeProtectionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UpdateToken` | string | no | length 1..1024; pattern `^([0-9a-f]{8})-([0-9a-f]{4}-){3}([0-9a-f]{12})$` | An optional token that you can use for optimistic locking. Network Firewall returns a token to your requests that access the firewall. The token marks the state of the firewall resource at the time of the request.<br>To make an unconditional change to the firewall, omit the token in your update request. Without the token, Network Firewall performs your updates regardless of whether the firewall has changed since you last retrieved it.<br>To make a conditional change to the firewall, provide the token in your update request. Network Firewall uses the token to ensure that the firewall hasn't changed since you last retrieved it. If it has changed, the operation fails with an `InvalidTokenException`. If this happens, retrieve the firewall again to get a current copy of it with a new token. Reapply your changes as needed, then try the operation again using the new token. |
| `FirewallArn` | string | no | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the firewall.<br>You must specify the ARN or the name, and you can specify both. |
| `FirewallName` | string | no | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The descriptive name of the firewall. You can't change the name of a firewall after you create it.<br>You must specify the ARN or the name, and you can specify both. |
| `AvailabilityZoneChangeProtection` | boolean | yes | model default `false` | A setting indicating whether the firewall is protected against changes to the subnet associations. Use this setting to protect against accidentally modifying the subnet associations for a firewall that is in use. When you create a firewall, the operation initializes this setting to `TRUE`. |

Response (`UpdateAvailabilityZoneChangeProtectionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `UpdateToken` | string | length 1..1024; pattern `^([0-9a-f]{8})-([0-9a-f]{4}-){3}([0-9a-f]{12})$` | An optional token that you can use for optimistic locking. Network Firewall returns a token to your requests that access the firewall. The token marks the state of the firewall resource at the time of the request.<br>To make an unconditional change to the firewall, omit the token in your update request. Without the token, Network Firewall performs your updates regardless of whether the firewall has changed since you last retrieved it.<br>To make a conditional change to the firewall, provide the token in your update request. Network Firewall uses the token to ensure that the firewall hasn't changed since you last retrieved it. If it has changed, the operation fails with an `InvalidTokenException`. If this happens, retrieve the firewall again to get a current copy of it with a new token. Reapply your changes as needed, then try the operation again using the new token. |
| `FirewallArn` | string | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the firewall. |
| `FirewallName` | string | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The descriptive name of the firewall. You can't change the name of a firewall after you create it. |
| `AvailabilityZoneChangeProtection` | boolean | model default `false` | A setting indicating whether the firewall is protected against changes to the subnet associations. Use this setting to protect against accidentally modifying the subnet associations for a firewall that is in use. When you create a firewall, the operation initializes this setting to `TRUE`. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`InvalidTokenException`](shapes-1.md#invalidtokenexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ResourceOwnerCheckException`](shapes-1.md#resourceownercheckexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `UpdateContainerAssociation`

- Updates the monitoring configurations and description of a container association. You can't change the container type after creation. Provide an update token to enable optimistic concurrency control.
- HTTP: `POST /` with `X-Amz-Target: NetworkFirewall_20201112.UpdateContainerAssociation`
- CLI: `aws network-firewall update-container-association`
- boto3: `update_container_association` (client `network-firewall`)
- IAM actions: `network-firewall:UpdateContainerAssociation`

Request (`UpdateContainerAssociationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ContainerAssociationName` | string | no | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The descriptive name of the container association.<br>You must specify the ARN or the name, and you can specify both. |
| `ContainerAssociationArn` | string | no | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the container association.<br>You must specify the ARN or the name, and you can specify both. |
| `Description` | string | no | length 0..512; pattern `^.*$` | A description of the container association. When omitted, the existing description remains unchanged. To clear the description, pass an empty string. |
| `Type` | [ContainerMonitoringType](shapes-1.md#containermonitoringtype) | yes |  | The container type. This value must match the existing type and can't be changed. Valid values:<br>- `ECS` - Amazon Elastic Container Service<br>- `EKS` - Amazon Elastic Kubernetes Service |
| `ContainerMonitoringConfigurations` | list<[ContainerMonitoringConfiguration](shapes-1.md#containermonitoringconfiguration)> | yes |  | The updated monitoring configurations for the container association. Each configuration specifies an Amazon ECS or Amazon EKS cluster to monitor and optional attribute filters. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no | length 1..200 | The key:value pairs to associate with the resource. |
| `UpdateToken` | string | yes | length 1..1024; pattern `^([0-9a-f]{8})-([0-9a-f]{4}-){3}([0-9a-f]{12})$` | A token used for optimistic locking. Network Firewall returns a token to your requests that access the container association. The token marks the state of the container association resource at the time of the request.<br>To make changes to the container association, you provide the token in your request. Network Firewall uses the token to ensure that the container association hasn't changed since you last retrieved it. If it has changed, the operation fails with an `InvalidTokenException`. If this happens, retrieve the container association again to get a current copy of it with a current token. Reapply your changes as needed, then try the operation again using the new token. |

Response (`UpdateContainerAssociationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ContainerAssociationName` | string | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The descriptive name of the container association. |
| `ContainerAssociationArn` | string | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the container association. |
| `Description` | string | length 0..512; pattern `^.*$` | A description of the container association. |
| `Type` | [ContainerMonitoringType](shapes-1.md#containermonitoringtype) |  | The container type. Valid values:<br>- `ECS` - Amazon Elastic Container Service<br>- `EKS` - Amazon Elastic Kubernetes Service |
| `ContainerMonitoringConfigurations` | list<[ContainerMonitoringConfiguration](shapes-1.md#containermonitoringconfiguration)> |  | The monitoring configurations for the container association. |
| `Status` | [ContainerAssociationStatus](shapes-1.md#containerassociationstatus) |  | The current status of the container association. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | length 1..200 | The key:value pairs to associate with the resource. |
| `UpdateToken` | string | length 1..1024; pattern `^([0-9a-f]{8})-([0-9a-f]{4}-){3}([0-9a-f]{12})$` | A token used for optimistic locking. Network Firewall returns a token to your requests that access the container association. The token marks the state of the container association resource at the time of the request.<br>To make changes to the container association, you provide the token in your request. Network Firewall uses the token to ensure that the container association hasn't changed since you last retrieved it. If it has changed, the operation fails with an `InvalidTokenException`. If this happens, retrieve the container association again to get a current copy of it with a current token. Reapply your changes as needed, then try the operation again using the new token. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`InvalidTokenException`](shapes-1.md#invalidtokenexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `UpdateFirewallAnalysisSettings`

- Enables specific types of firewall analysis on a specific firewall you define.
- HTTP: `POST /` with `X-Amz-Target: NetworkFirewall_20201112.UpdateFirewallAnalysisSettings`
- CLI: `aws network-firewall update-firewall-analysis-settings`
- boto3: `update_firewall_analysis_settings` (client `network-firewall`)
- IAM actions: `network-firewall:UpdateFirewallAnalysisSettings`

Request (`UpdateFirewallAnalysisSettingsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EnabledAnalysisTypes` | list<[EnabledAnalysisType](shapes-1.md#enabledanalysistype)> | no |  | An optional setting indicating the specific traffic analysis types to enable on the firewall. |
| `FirewallArn` | string | no | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the firewall.<br>You must specify the ARN or the name, and you can specify both. |
| `FirewallName` | string | no | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The descriptive name of the firewall. You can't change the name of a firewall after you create it.<br>You must specify the ARN or the name, and you can specify both. |
| `UpdateToken` | string | no | length 1..1024; pattern `^([0-9a-f]{8})-([0-9a-f]{4}-){3}([0-9a-f]{12})$` | An optional token that you can use for optimistic locking. Network Firewall returns a token to your requests that access the firewall. The token marks the state of the firewall resource at the time of the request.<br>To make an unconditional change to the firewall, omit the token in your update request. Without the token, Network Firewall performs your updates regardless of whether the firewall has changed since you last retrieved it.<br>To make a conditional change to the firewall, provide the token in your update request. Network Firewall uses the token to ensure that the firewall hasn't changed since you last retrieved it. If it has changed, the operation fails with an `InvalidTokenException`. If this happens, retrieve the firewall again to get a current copy of it with a new token. Reapply your changes as needed, then try the operation again using the new token. |
| `FirewallType` | [FirewallType](shapes-1.md#firewalltype) | no |  | The type of firewall that the request targets. Network Firewall supports the following firewall types:<br>- `IGW_FIREWALL` - An internet gateway firewall, which Amazon Web Services Network Security Manager creates and manages for a VPC.<br>- `FIREWALL` - A standard Network Firewall firewall.<br>If you specify the firewall ARN, the type must match the resource type in the ARN. If you specify only the firewall name, Network Firewall uses this value to identify the firewall. If you don't specify a type, the default is `FIREWALL`. |

Response (`UpdateFirewallAnalysisSettingsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EnabledAnalysisTypes` | list<[EnabledAnalysisType](shapes-1.md#enabledanalysistype)> |  | An optional setting indicating the specific traffic analysis types to enable on the firewall. |
| `FirewallArn` | string | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the firewall.<br>You must specify the ARN or the name, and you can specify both. |
| `FirewallName` | string | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The descriptive name of the firewall. You can't change the name of a firewall after you create it.<br>You must specify the ARN or the name, and you can specify both. |
| `UpdateToken` | string | length 1..1024; pattern `^([0-9a-f]{8})-([0-9a-f]{4}-){3}([0-9a-f]{12})$` | An optional token that you can use for optimistic locking. Network Firewall returns a token to your requests that access the firewall. The token marks the state of the firewall resource at the time of the request.<br>To make an unconditional change to the firewall, omit the token in your update request. Without the token, Network Firewall performs your updates regardless of whether the firewall has changed since you last retrieved it.<br>To make a conditional change to the firewall, provide the token in your update request. Network Firewall uses the token to ensure that the firewall hasn't changed since you last retrieved it. If it has changed, the operation fails with an `InvalidTokenException`. If this happens, retrieve the firewall again to get a current copy of it with a new token. Reapply your changes as needed, then try the operation again using the new token. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`InvalidTokenException`](shapes-1.md#invalidtokenexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `UpdateFirewallDeleteProtection`

- Modifies the flag, `DeleteProtection`, which indicates whether it is possible to delete the firewall. If the flag is set to `TRUE`, the firewall is protected against deletion. This setting helps protect against accidentally deleting a firewall that's in use.
- HTTP: `POST /` with `X-Amz-Target: NetworkFirewall_20201112.UpdateFirewallDeleteProtection`
- CLI: `aws network-firewall update-firewall-delete-protection`
- boto3: `update_firewall_delete_protection` (client `network-firewall`)
- IAM actions: `network-firewall:UpdateFirewallDeleteProtection`

Request (`UpdateFirewallDeleteProtectionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UpdateToken` | string | no | length 1..1024; pattern `^([0-9a-f]{8})-([0-9a-f]{4}-){3}([0-9a-f]{12})$` | An optional token that you can use for optimistic locking. Network Firewall returns a token to your requests that access the firewall. The token marks the state of the firewall resource at the time of the request.<br>To make an unconditional change to the firewall, omit the token in your update request. Without the token, Network Firewall performs your updates regardless of whether the firewall has changed since you last retrieved it.<br>To make a conditional change to the firewall, provide the token in your update request. Network Firewall uses the token to ensure that the firewall hasn't changed since you last retrieved it. If it has changed, the operation fails with an `InvalidTokenException`. If this happens, retrieve the firewall again to get a current copy of it with a new token. Reapply your changes as needed, then try the operation again using the new token. |
| `FirewallArn` | string | no | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the firewall.<br>You must specify the ARN or the name, and you can specify both. |
| `FirewallName` | string | no | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The descriptive name of the firewall. You can't change the name of a firewall after you create it.<br>You must specify the ARN or the name, and you can specify both. |
| `DeleteProtection` | boolean | yes | model default `false` | A flag indicating whether it is possible to delete the firewall. A setting of `TRUE` indicates that the firewall is protected against deletion. Use this setting to protect against accidentally deleting a firewall that is in use. When you create a firewall, the operation initializes this flag to `TRUE`. |
| `FirewallType` | [FirewallType](shapes-1.md#firewalltype) | no |  | The type of firewall that the request targets. Network Firewall supports the following firewall types:<br>- `IGW_FIREWALL` - An internet gateway firewall, which Amazon Web Services Network Security Manager creates and manages for a VPC.<br>- `FIREWALL` - A standard Network Firewall firewall.<br>If you specify the firewall ARN, the type must match the resource type in the ARN. If you specify only the firewall name, Network Firewall uses this value to identify the firewall. If you don't specify a type, the default is `FIREWALL`. |

Response (`UpdateFirewallDeleteProtectionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FirewallArn` | string | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the firewall. |
| `FirewallName` | string | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The descriptive name of the firewall. You can't change the name of a firewall after you create it. |
| `DeleteProtection` | boolean | model default `false` | A flag indicating whether it is possible to delete the firewall. A setting of `TRUE` indicates that the firewall is protected against deletion. Use this setting to protect against accidentally deleting a firewall that is in use. When you create a firewall, the operation initializes this flag to `TRUE`. |
| `UpdateToken` | string | length 1..1024; pattern `^([0-9a-f]{8})-([0-9a-f]{4}-){3}([0-9a-f]{12})$` | An optional token that you can use for optimistic locking. Network Firewall returns a token to your requests that access the firewall. The token marks the state of the firewall resource at the time of the request.<br>To make an unconditional change to the firewall, omit the token in your update request. Without the token, Network Firewall performs your updates regardless of whether the firewall has changed since you last retrieved it.<br>To make a conditional change to the firewall, provide the token in your update request. Network Firewall uses the token to ensure that the firewall hasn't changed since you last retrieved it. If it has changed, the operation fails with an `InvalidTokenException`. If this happens, retrieve the firewall again to get a current copy of it with a new token. Reapply your changes as needed, then try the operation again using the new token. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`InvalidTokenException`](shapes-1.md#invalidtokenexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ResourceOwnerCheckException`](shapes-1.md#resourceownercheckexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `UpdateFirewallDescription`

- Modifies the description for the specified firewall. Use the description to help you identify the firewall when you're working with it.
- HTTP: `POST /` with `X-Amz-Target: NetworkFirewall_20201112.UpdateFirewallDescription`
- CLI: `aws network-firewall update-firewall-description`
- boto3: `update_firewall_description` (client `network-firewall`)
- IAM actions: `network-firewall:UpdateFirewallDescription`

Request (`UpdateFirewallDescriptionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UpdateToken` | string | no | length 1..1024; pattern `^([0-9a-f]{8})-([0-9a-f]{4}-){3}([0-9a-f]{12})$` | An optional token that you can use for optimistic locking. Network Firewall returns a token to your requests that access the firewall. The token marks the state of the firewall resource at the time of the request.<br>To make an unconditional change to the firewall, omit the token in your update request. Without the token, Network Firewall performs your updates regardless of whether the firewall has changed since you last retrieved it.<br>To make a conditional change to the firewall, provide the token in your update request. Network Firewall uses the token to ensure that the firewall hasn't changed since you last retrieved it. If it has changed, the operation fails with an `InvalidTokenException`. If this happens, retrieve the firewall again to get a current copy of it with a new token. Reapply your changes as needed, then try the operation again using the new token. |
| `FirewallArn` | string | no | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the firewall.<br>You must specify the ARN or the name, and you can specify both. |
| `FirewallName` | string | no | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The descriptive name of the firewall. You can't change the name of a firewall after you create it.<br>You must specify the ARN or the name, and you can specify both. |
| `Description` | string | no | length 0..512; pattern `^.*$` | The new description for the firewall. If you omit this setting, Network Firewall removes the description for the firewall. |
| `FirewallType` | [FirewallType](shapes-1.md#firewalltype) | no |  | The type of firewall that the request targets. Network Firewall supports the following firewall types:<br>- `IGW_FIREWALL` - An internet gateway firewall, which Amazon Web Services Network Security Manager creates and manages for a VPC.<br>- `FIREWALL` - A standard Network Firewall firewall.<br>If you specify the firewall ARN, the type must match the resource type in the ARN. If you specify only the firewall name, Network Firewall uses this value to identify the firewall. If you don't specify a type, the default is `FIREWALL`. |

Response (`UpdateFirewallDescriptionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FirewallArn` | string | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the firewall. |
| `FirewallName` | string | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The descriptive name of the firewall. You can't change the name of a firewall after you create it. |
| `Description` | string | length 0..512; pattern `^.*$` | A description of the firewall. |
| `UpdateToken` | string | length 1..1024; pattern `^([0-9a-f]{8})-([0-9a-f]{4}-){3}([0-9a-f]{12})$` | An optional token that you can use for optimistic locking. Network Firewall returns a token to your requests that access the firewall. The token marks the state of the firewall resource at the time of the request.<br>To make an unconditional change to the firewall, omit the token in your update request. Without the token, Network Firewall performs your updates regardless of whether the firewall has changed since you last retrieved it.<br>To make a conditional change to the firewall, provide the token in your update request. Network Firewall uses the token to ensure that the firewall hasn't changed since you last retrieved it. If it has changed, the operation fails with an `InvalidTokenException`. If this happens, retrieve the firewall again to get a current copy of it with a new token. Reapply your changes as needed, then try the operation again using the new token. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`InvalidTokenException`](shapes-1.md#invalidtokenexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `UpdateFirewallEncryptionConfiguration`

- A complex type that contains settings for encryption of your firewall resources.
- HTTP: `POST /` with `X-Amz-Target: NetworkFirewall_20201112.UpdateFirewallEncryptionConfiguration`
- CLI: `aws network-firewall update-firewall-encryption-configuration`
- boto3: `update_firewall_encryption_configuration` (client `network-firewall`)
- IAM actions: `network-firewall:UpdateFirewallEncryptionConfiguration`

Request (`UpdateFirewallEncryptionConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UpdateToken` | string | no | length 1..1024; pattern `^([0-9a-f]{8})-([0-9a-f]{4}-){3}([0-9a-f]{12})$` | An optional token that you can use for optimistic locking. Network Firewall returns a token to your requests that access the firewall. The token marks the state of the firewall resource at the time of the request.<br>To make an unconditional change to the firewall, omit the token in your update request. Without the token, Network Firewall performs your updates regardless of whether the firewall has changed since you last retrieved it.<br>To make a conditional change to the firewall, provide the token in your update request. Network Firewall uses the token to ensure that the firewall hasn't changed since you last retrieved it. If it has changed, the operation fails with an `InvalidTokenException`. If this happens, retrieve the firewall again to get a current copy of it with a new token. Reapply your changes as needed, then try the operation again using the new token. |
| `FirewallArn` | string | no | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the firewall. |
| `FirewallName` | string | no | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The descriptive name of the firewall. You can't change the name of a firewall after you create it. |
| `EncryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | no |  |  |
| `FirewallType` | [FirewallType](shapes-1.md#firewalltype) | no |  | The type of firewall that the request targets. Network Firewall supports the following firewall types:<br>- `IGW_FIREWALL` - An internet gateway firewall, which Amazon Web Services Network Security Manager creates and manages for a VPC.<br>- `FIREWALL` - A standard Network Firewall firewall.<br>If you specify the firewall ARN, the type must match the resource type in the ARN. If you specify only the firewall name, Network Firewall uses this value to identify the firewall. If you don't specify a type, the default is `FIREWALL`. |

Response (`UpdateFirewallEncryptionConfigurationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FirewallArn` | string | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the firewall. |
| `FirewallName` | string | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The descriptive name of the firewall. You can't change the name of a firewall after you create it. |
| `UpdateToken` | string | length 1..1024; pattern `^([0-9a-f]{8})-([0-9a-f]{4}-){3}([0-9a-f]{12})$` | An optional token that you can use for optimistic locking. Network Firewall returns a token to your requests that access the firewall. The token marks the state of the firewall resource at the time of the request.<br>To make an unconditional change to the firewall, omit the token in your update request. Without the token, Network Firewall performs your updates regardless of whether the firewall has changed since you last retrieved it.<br>To make a conditional change to the firewall, provide the token in your update request. Network Firewall uses the token to ensure that the firewall hasn't changed since you last retrieved it. If it has changed, the operation fails with an `InvalidTokenException`. If this happens, retrieve the firewall again to get a current copy of it with a new token. Reapply your changes as needed, then try the operation again using the new token. |
| `EncryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) |  |  |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`InvalidTokenException`](shapes-1.md#invalidtokenexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ResourceOwnerCheckException`](shapes-1.md#resourceownercheckexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `UpdateFirewallPolicy`

- Updates the properties of the specified firewall policy.
- HTTP: `POST /` with `X-Amz-Target: NetworkFirewall_20201112.UpdateFirewallPolicy`
- CLI: `aws network-firewall update-firewall-policy`
- boto3: `update_firewall_policy` (client `network-firewall`)
- IAM actions: `network-firewall:ListRuleGroups`, `network-firewall:ListTLSInspectionConfigurations`, `network-firewall:UpdateFirewallPolicy`

Request (`UpdateFirewallPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UpdateToken` | string | yes | length 1..1024; pattern `^([0-9a-f]{8})-([0-9a-f]{4}-){3}([0-9a-f]{12})$` | A token used for optimistic locking. Network Firewall returns a token to your requests that access the firewall policy. The token marks the state of the policy resource at the time of the request.<br>To make changes to the policy, you provide the token in your request. Network Firewall uses the token to ensure that the policy hasn't changed since you last retrieved it. If it has changed, the operation fails with an `InvalidTokenException`. If this happens, retrieve the firewall policy again to get a current copy of it with current token. Reapply your changes as needed, then try the operation again using the new token. |
| `FirewallPolicyArn` | string | no | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the firewall policy.<br>You must specify the ARN or the name, and you can specify both. |
| `FirewallPolicyName` | string | no | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The descriptive name of the firewall policy. You can't change the name of a firewall policy after you create it.<br>You must specify the ARN or the name, and you can specify both. |
| `FirewallPolicy` | [FirewallPolicy](shapes-2.md#firewallpolicy) | yes |  | The updated firewall policy to use for the firewall. You can't add or remove a TLSInspectionConfiguration after you create a firewall policy. However, you can replace an existing TLS inspection configuration with another `TLSInspectionConfiguration`. |
| `Description` | string | no | length 0..512; pattern `^.*$` | A description of the firewall policy. |
| `DryRun` | boolean | no | model default `false` | Indicates whether you want Network Firewall to just check the validity of the request, rather than run the request.<br>If set to `TRUE`, Network Firewall checks whether the request can run successfully, but doesn't actually make the requested changes. The call returns the value that the request would return if you ran it with dry run set to `FALSE`, but doesn't make additions or changes to your resources. This option allows you to make sure that you have the required permissions to run the request and that your request parameters are valid.<br>If set to `FALSE`, Network Firewall makes the requested changes to your resources. |
| `EncryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | no |  | A complex type that contains settings for encryption of your firewall policy resources. |

Response (`UpdateFirewallPolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `UpdateToken` | string | length 1..1024; pattern `^([0-9a-f]{8})-([0-9a-f]{4}-){3}([0-9a-f]{12})$` | A token used for optimistic locking. Network Firewall returns a token to your requests that access the firewall policy. The token marks the state of the policy resource at the time of the request.<br>To make changes to the policy, you provide the token in your request. Network Firewall uses the token to ensure that the policy hasn't changed since you last retrieved it. If it has changed, the operation fails with an `InvalidTokenException`. If this happens, retrieve the firewall policy again to get a current copy of it with current token. Reapply your changes as needed, then try the operation again using the new token. |
| `FirewallPolicyResponse` | [FirewallPolicyResponse](shapes-2.md#firewallpolicyresponse) |  | The high-level properties of a firewall policy. This, along with the FirewallPolicy, define the policy. You can retrieve all objects for a firewall policy by calling DescribeFirewallPolicy. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`InvalidTokenException`](shapes-1.md#invalidtokenexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `UpdateFirewallPolicyChangeProtection`

- Modifies the flag, `ChangeProtection`, which indicates whether it is possible to change the firewall. If the flag is set to `TRUE`, the firewall is protected from changes. This setting helps protect against accidentally changing a firewall that's in use.
- HTTP: `POST /` with `X-Amz-Target: NetworkFirewall_20201112.UpdateFirewallPolicyChangeProtection`
- CLI: `aws network-firewall update-firewall-policy-change-protection`
- boto3: `update_firewall_policy_change_protection` (client `network-firewall`)
- IAM actions: `network-firewall:UpdateFirewallPolicyChangeProtection`

Request (`UpdateFirewallPolicyChangeProtectionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UpdateToken` | string | no | length 1..1024; pattern `^([0-9a-f]{8})-([0-9a-f]{4}-){3}([0-9a-f]{12})$` | An optional token that you can use for optimistic locking. Network Firewall returns a token to your requests that access the firewall. The token marks the state of the firewall resource at the time of the request.<br>To make an unconditional change to the firewall, omit the token in your update request. Without the token, Network Firewall performs your updates regardless of whether the firewall has changed since you last retrieved it.<br>To make a conditional change to the firewall, provide the token in your update request. Network Firewall uses the token to ensure that the firewall hasn't changed since you last retrieved it. If it has changed, the operation fails with an `InvalidTokenException`. If this happens, retrieve the firewall again to get a current copy of it with a new token. Reapply your changes as needed, then try the operation again using the new token. |
| `FirewallArn` | string | no | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the firewall.<br>You must specify the ARN or the name, and you can specify both. |
| `FirewallName` | string | no | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The descriptive name of the firewall. You can't change the name of a firewall after you create it.<br>You must specify the ARN or the name, and you can specify both. |
| `FirewallPolicyChangeProtection` | boolean | yes | model default `false` | A setting indicating whether the firewall is protected against a change to the firewall policy association. Use this setting to protect against accidentally modifying the firewall policy for a firewall that is in use. When you create a firewall, the operation initializes this setting to `TRUE`. |
| `FirewallType` | [FirewallType](shapes-1.md#firewalltype) | no |  | The type of firewall that the request targets. Network Firewall supports the following firewall types:<br>- `IGW_FIREWALL` - An internet gateway firewall, which Amazon Web Services Network Security Manager creates and manages for a VPC.<br>- `FIREWALL` - A standard Network Firewall firewall.<br>If you specify the firewall ARN, the type must match the resource type in the ARN. If you specify only the firewall name, Network Firewall uses this value to identify the firewall. If you don't specify a type, the default is `FIREWALL`. |

Response (`UpdateFirewallPolicyChangeProtectionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `UpdateToken` | string | length 1..1024; pattern `^([0-9a-f]{8})-([0-9a-f]{4}-){3}([0-9a-f]{12})$` | An optional token that you can use for optimistic locking. Network Firewall returns a token to your requests that access the firewall. The token marks the state of the firewall resource at the time of the request.<br>To make an unconditional change to the firewall, omit the token in your update request. Without the token, Network Firewall performs your updates regardless of whether the firewall has changed since you last retrieved it.<br>To make a conditional change to the firewall, provide the token in your update request. Network Firewall uses the token to ensure that the firewall hasn't changed since you last retrieved it. If it has changed, the operation fails with an `InvalidTokenException`. If this happens, retrieve the firewall again to get a current copy of it with a new token. Reapply your changes as needed, then try the operation again using the new token. |
| `FirewallArn` | string | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the firewall. |
| `FirewallName` | string | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The descriptive name of the firewall. You can't change the name of a firewall after you create it. |
| `FirewallPolicyChangeProtection` | boolean | model default `false` | A setting indicating whether the firewall is protected against a change to the firewall policy association. Use this setting to protect against accidentally modifying the firewall policy for a firewall that is in use. When you create a firewall, the operation initializes this setting to `TRUE`. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`InvalidTokenException`](shapes-1.md#invalidtokenexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ResourceOwnerCheckException`](shapes-1.md#resourceownercheckexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `UpdateFirewallPolicyV2`

- Updates the properties of the specified Next Generation policy.
- HTTP: `POST /` with `X-Amz-Target: NetworkFirewall_20201112.UpdateFirewallPolicyV2`
- CLI: `aws network-firewall update-firewall-policy-v2`
- boto3: `update_firewall_policy_v2` (client `network-firewall`)
- IAM actions: `network-firewall:ListRuleGroups`, `network-firewall:ListTLSInspectionConfigurations`, `network-firewall:UpdateFirewallPolicyV2`

Request (`UpdateFirewallPolicyV2Request`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UpdateToken` | string | yes | length 1..1024; pattern `^([0-9a-f]{8})-([0-9a-f]{4}-){3}([0-9a-f]{12})$` | A token used for optimistic locking. Network Firewall returns a token to your requests that access the firewall policy. The token marks the state of the policy resource at the time of the request.<br>To make changes to the policy, you provide the token in your request. Network Firewall uses the token to ensure that the policy hasn't changed since you last retrieved it. If it has changed, the operation fails with an `InvalidTokenException`. If this happens, retrieve the firewall policy again to get a current copy of it with current token. Reapply your changes as needed, then try the operation again using the new token. |
| `FirewallPolicyV2Arn` | string | no | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the Next Generation policy.<br>You must specify the ARN or the name, and you can specify both. |
| `FirewallPolicyV2Name` | string | no | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The descriptive name of the Next Generation policy. You can't change the name of a firewall policy after you create it.<br>You must specify the ARN or the name, and you can specify both. |
| `FirewallPolicyV2` | [FirewallPolicyV2](shapes-2.md#firewallpolicyv2) | yes |  | The updated rule groups and other settings that define the Next Generation policy. |
| `Description` | string | no | length 0..512; pattern `^.*$` | A description of the firewall policy. |
| `DryRun` | boolean | no | model default `false` | Indicates whether you want Network Firewall to just check the validity of the request, rather than run the request.<br>If set to `TRUE`, Network Firewall checks whether the request can run successfully, but doesn't actually make the requested changes. The call returns the value that the request would return if you ran it with dry run set to `FALSE`, but doesn't make additions or changes to your resources. This option allows you to make sure that you have the required permissions to run the request and that your request parameters are valid.<br>If set to `FALSE`, Network Firewall makes the requested changes to your resources. |
| `EncryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | no |  | A complex type that contains settings for encryption of your firewall policy resources. |

Response (`UpdateFirewallPolicyV2Response`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `UpdateToken` | string | length 1..1024; pattern `^([0-9a-f]{8})-([0-9a-f]{4}-){3}([0-9a-f]{12})$` | A token used for optimistic locking. Network Firewall returns a token to your requests that access the firewall policy. The token marks the state of the policy resource at the time of the request.<br>To make changes to the policy, you provide the token in your request. Network Firewall uses the token to ensure that the policy hasn't changed since you last retrieved it. If it has changed, the operation fails with an `InvalidTokenException`. If this happens, retrieve the firewall policy again to get a current copy of it with current token. Reapply your changes as needed, then try the operation again using the new token. |
| `FirewallPolicyV2Response` | [FirewallPolicyV2Response](shapes-2.md#firewallpolicyv2response) |  | The high-level properties of the Next Generation policy. This, along with the FirewallPolicyV2, define the policy. You can retrieve all objects for a Next Generation policy by calling DescribeFirewallPolicyV2. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`InvalidTokenException`](shapes-1.md#invalidtokenexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `UpdateLoggingConfiguration`

- Sets the logging configuration for the specified firewall.<br>To change the logging configuration, retrieve the LoggingConfiguration by calling DescribeLoggingConfiguration, then change it and provide the modified object to this update call. You must change the logging configuration one LogDestinationConfig at a time inside the retrieved LoggingConfiguration object.<br>You can perform only one of the following actions in any call to `UpdateLoggingConfiguration`:<br>- Create a new log destination object by adding a single `LogDestinationConfig` array element to `LogDestinationConfigs`.<br>- Delete a log destination object by removing a single `LogDestinationConfig` array element from `LogDestinationConfigs`.<br>- Change the `LogDestination` setting in a single `LogDestinationConfig` array element.<br>You can't change the `LogDestinationType` or `LogType` in a `LogDestinationConfig`. To change these settings, delete the existing `LogDestinationConfig` object and create a new one, using two separate calls to this update operation.
- HTTP: `POST /` with `X-Amz-Target: NetworkFirewall_20201112.UpdateLoggingConfiguration`
- CLI: `aws network-firewall update-logging-configuration`
- boto3: `update_logging_configuration` (client `network-firewall`)
- IAM actions: `network-firewall:UpdateLoggingConfiguration`

Request (`UpdateLoggingConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FirewallArn` | string | no | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the firewall.<br>You must specify the ARN or the name, and you can specify both. |
| `FirewallName` | string | no | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The descriptive name of the firewall. You can't change the name of a firewall after you create it.<br>You must specify the ARN or the name, and you can specify both. |
| `FirewallType` | [FirewallType](shapes-1.md#firewalltype) | no |  | The type of firewall that the request targets. Network Firewall supports the following firewall types:<br>- `IGW_FIREWALL` - An internet gateway firewall, which Amazon Web Services Network Security Manager creates and manages for a VPC.<br>- `FIREWALL` - A standard Network Firewall firewall.<br>If you specify the firewall ARN, the type must match the resource type in the ARN. If you specify only the firewall name, Network Firewall uses this value to identify the firewall. If you don't specify a type, the default is `FIREWALL`. |
| `LoggingConfiguration` | [LoggingConfiguration](shapes-1.md#loggingconfiguration) | no |  | Defines how Network Firewall performs logging for a firewall. If you omit this setting, Network Firewall disables logging for the firewall. |
| `EnableMonitoringDashboard` | boolean | no |  | A boolean that lets you enable or disable the detailed firewall monitoring dashboard on the firewall.<br>The monitoring dashboard provides comprehensive visibility into your firewall's flow logs and alert logs. After you enable detailed monitoring, you can access these dashboards directly from the Monitoring page of the Network Firewall console.<br>Specify `TRUE` to enable the the detailed monitoring dashboard on the firewall. Specify `FALSE` to disable the the detailed monitoring dashboard on the firewall. |

Response (`UpdateLoggingConfigurationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FirewallArn` | string | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the firewall. |
| `FirewallName` | string | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The descriptive name of the firewall. You can't change the name of a firewall after you create it. |
| `LoggingConfiguration` | [LoggingConfiguration](shapes-1.md#loggingconfiguration) |  |  |
| `EnableMonitoringDashboard` | boolean |  | A boolean that reflects whether or not the firewall monitoring dashboard is enabled on a firewall.<br>Returns `TRUE` when the firewall monitoring dashboard is enabled on the firewall. Returns `FALSE` when the firewall monitoring dashboard is not enabled on the firewall. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`InvalidTokenException`](shapes-1.md#invalidtokenexception), [`LogDestinationPermissionException`](shapes-1.md#logdestinationpermissionexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `UpdateProxySettings`

- Modifies the proxy settings of a proxy mode firewall. Use this operation to change the ports and protocols on which the firewall's proxy listens for traffic. The new listeners take effect without recreating the firewall.<br>The `ProxySettings` that you provide replace the firewall's current proxy settings. If you created the firewall with your own `CertificateArn` and `DomainName`, you must specify the same values in every request. You can't change or remove them.
- HTTP: `POST /` with `X-Amz-Target: NetworkFirewall_20201112.UpdateProxySettings`
- CLI: `aws network-firewall update-proxy-settings`
- boto3: `update_proxy_settings` (client `network-firewall`)
- IAM actions: not listed in the Service Authorization Reference

Request (`UpdateProxySettingsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FirewallArn` | string | no | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the firewall.<br>You must specify the ARN or the name, and you can specify both. |
| `FirewallName` | string | no | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The descriptive name of the firewall. You can't change the name of a firewall after you create it.<br>You must specify the ARN or the name, and you can specify both. |
| `UpdateToken` | string | no | length 1..1024; pattern `^([0-9a-f]{8})-([0-9a-f]{4}-){3}([0-9a-f]{12})$` | An optional token that you can use for optimistic locking. Network Firewall returns a token to your requests that access the firewall. The token marks the state of the firewall resource at the time of the request.<br>To make an unconditional change to the firewall, omit the token in your update request. Without the token, Network Firewall performs your updates regardless of whether the firewall has changed since you last retrieved it.<br>To make a conditional change to the firewall, provide the token in your update request. Network Firewall uses the token to ensure that the firewall hasn't changed since you last retrieved it. If it has changed, the operation fails with an `InvalidTokenException`. If this happens, retrieve the firewall again to get a current copy of it with a new token. Reapply your changes as needed, then try the operation again using the new token. |
| `ProxySettings` | [ProxySettings](shapes-1.md#proxysettings) | no |  | The proxy settings to set on the firewall. These replace the current proxy settings. Specify at least one listener, and at most one HTTP listener and one HTTPS listener, on different ports. If the firewall uses your own `CertificateArn` and `DomainName`, specify the same values that you used to create the firewall. |

Response (`UpdateProxySettingsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FirewallArn` | string | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the firewall. |
| `FirewallName` | string | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The descriptive name of the firewall. You can't change the name of a firewall after you create it. |
| `UpdateToken` | string | length 1..1024; pattern `^([0-9a-f]{8})-([0-9a-f]{4}-){3}([0-9a-f]{12})$` | An optional token that you can use for optimistic locking. Network Firewall returns a token to your requests that access the firewall. The token marks the state of the firewall resource at the time of the request.<br>To make an unconditional change to the firewall, omit the token in your update request. Without the token, Network Firewall performs your updates regardless of whether the firewall has changed since you last retrieved it.<br>To make a conditional change to the firewall, provide the token in your update request. Network Firewall uses the token to ensure that the firewall hasn't changed since you last retrieved it. If it has changed, the operation fails with an `InvalidTokenException`. If this happens, retrieve the firewall again to get a current copy of it with a new token. Reapply your changes as needed, then try the operation again using the new token. |
| `ProxySettings` | [ProxySettings](shapes-1.md#proxysettings) |  | The updated proxy settings for the firewall. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`InvalidTokenException`](shapes-1.md#invalidtokenexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ResourceOwnerCheckException`](shapes-1.md#resourceownercheckexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `UpdateRuleGroup`

- Updates the rule settings for the specified rule group. You use a rule group by reference in one or more firewall policies. When you modify a rule group, you modify all firewall policies that use the rule group.<br>To update a rule group, first call DescribeRuleGroup to retrieve the current RuleGroup object, update the object as needed, and then provide the updated object to this call.
- HTTP: `POST /` with `X-Amz-Target: NetworkFirewall_20201112.UpdateRuleGroup`
- CLI: `aws network-firewall update-rule-group`
- boto3: `update_rule_group` (client `network-firewall`)
- IAM actions: `network-firewall:ListContainerAssociations`, `network-firewall:UpdateRuleGroup`

Request (`UpdateRuleGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UpdateToken` | string | yes | length 1..1024; pattern `^([0-9a-f]{8})-([0-9a-f]{4}-){3}([0-9a-f]{12})$` | A token used for optimistic locking. Network Firewall returns a token to your requests that access the rule group. The token marks the state of the rule group resource at the time of the request.<br>To make changes to the rule group, you provide the token in your request. Network Firewall uses the token to ensure that the rule group hasn't changed since you last retrieved it. If it has changed, the operation fails with an `InvalidTokenException`. If this happens, retrieve the rule group again to get a current copy of it with a current token. Reapply your changes as needed, then try the operation again using the new token. |
| `RuleGroupArn` | string | no | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the rule group.<br>You must specify the ARN or the name, and you can specify both. |
| `RuleGroupName` | string | no | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The descriptive name of the rule group. You can't change the name of a rule group after you create it.<br>You must specify the ARN or the name, and you can specify both. |
| `RuleGroup` | [RuleGroup](shapes-2.md#rulegroup) | no |  | An object that defines the rule group rules.<br>Note:<br>You must provide either this rule group setting or a `Rules` setting, but not both. |
| `FirewallRuleGroup` | [FirewallRuleGroup](shapes-2.md#firewallrulegroup) | no |  | An object that defines the rules in a firewall engine rule group, for use in a Next Generation policy. |
| `IpsRuleGroup` | [IpsRuleGroup](shapes-1.md#ipsrulegroup) | no |  | An object that defines the rules in an IPS engine rule group, for use in a Next Generation policy. |
| `Rules` | string | no | length 0..2000000 | A string containing stateful rule group rules specifications in Suricata flat format, with one rule per line. Use this to import your existing Suricata compatible rule groups.<br>Note:<br>You must provide either this rules setting or a populated `RuleGroup` setting, but not both.<br>You can provide your rule group specification in Suricata flat format through this setting when you create or update your rule group. The call response returns a RuleGroup object that Network Firewall has populated from your string. |
| `Type` | [RuleGroupType](shapes-1.md#rulegrouptype) | no |  | Indicates the type of the rule group. Valid values are:<br>- `STATELESS` - Stateless rules, for use in a Classic Network Firewall policy.<br>- `STATEFUL` - Stateful rules, for use in a Classic Network Firewall policy.<br>- `FIREWALL` - Firewall engine rules, for use in a Next Generation policy.<br>- `IPS` - IPS engine rules, for use in a Next Generation policy.<br>Note:<br>This setting is required for requests that do not include the `RuleGroupARN`. |
| `Description` | string | no | length 0..512; pattern `^.*$` | A description of the rule group. |
| `DryRun` | boolean | no | model default `false` | Indicates whether you want Network Firewall to just check the validity of the request, rather than run the request.<br>If set to `TRUE`, Network Firewall checks whether the request can run successfully, but doesn't actually make the requested changes. The call returns the value that the request would return if you ran it with dry run set to `FALSE`, but doesn't make additions or changes to your resources. This option allows you to make sure that you have the required permissions to run the request and that your request parameters are valid.<br>If set to `FALSE`, Network Firewall makes the requested changes to your resources. |
| `EncryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | no |  | A complex type that contains settings for encryption of your rule group resources. |
| `SourceMetadata` | [SourceMetadata](shapes-1.md#sourcemetadata) | no |  | A complex type that contains metadata about the rule group that your own rule group is copied from. You can use the metadata to keep track of updates made to the originating rule group. |
| `AnalyzeRuleGroup` | boolean | no | model default `false` | Indicates whether you want Network Firewall to analyze the stateless rules in the rule group for rule behavior such as asymmetric routing. If set to `TRUE`, Network Firewall runs the analysis and then updates the rule group for you. To run the stateless rule group analyzer without updating the rule group, set `DryRun` to `TRUE`. |
| `SummaryConfiguration` | [SummaryConfiguration](shapes-2.md#summaryconfiguration) | no |  | Updates the selected summary configuration for a rule group.<br>Changes affect subsequent responses from DescribeRuleGroupSummary. |

Response (`UpdateRuleGroupResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `UpdateToken` | string | length 1..1024; pattern `^([0-9a-f]{8})-([0-9a-f]{4}-){3}([0-9a-f]{12})$` | A token used for optimistic locking. Network Firewall returns a token to your requests that access the rule group. The token marks the state of the rule group resource at the time of the request.<br>To make changes to the rule group, you provide the token in your request. Network Firewall uses the token to ensure that the rule group hasn't changed since you last retrieved it. If it has changed, the operation fails with an `InvalidTokenException`. If this happens, retrieve the rule group again to get a current copy of it with a current token. Reapply your changes as needed, then try the operation again using the new token. |
| `RuleGroupResponse` | [RuleGroupResponse](shapes-2.md#rulegroupresponse) |  | The high-level properties of a rule group. This, along with the RuleGroup, define the rule group. You can retrieve all objects for a rule group by calling DescribeRuleGroup. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`InvalidTokenException`](shapes-1.md#invalidtokenexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `UpdateSubnetChangeProtection`

- (no description in the model)
- HTTP: `POST /` with `X-Amz-Target: NetworkFirewall_20201112.UpdateSubnetChangeProtection`
- CLI: `aws network-firewall update-subnet-change-protection`
- boto3: `update_subnet_change_protection` (client `network-firewall`)
- IAM actions: `network-firewall:UpdateSubnetChangeProtection`

Request (`UpdateSubnetChangeProtectionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UpdateToken` | string | no | length 1..1024; pattern `^([0-9a-f]{8})-([0-9a-f]{4}-){3}([0-9a-f]{12})$` | An optional token that you can use for optimistic locking. Network Firewall returns a token to your requests that access the firewall. The token marks the state of the firewall resource at the time of the request.<br>To make an unconditional change to the firewall, omit the token in your update request. Without the token, Network Firewall performs your updates regardless of whether the firewall has changed since you last retrieved it.<br>To make a conditional change to the firewall, provide the token in your update request. Network Firewall uses the token to ensure that the firewall hasn't changed since you last retrieved it. If it has changed, the operation fails with an `InvalidTokenException`. If this happens, retrieve the firewall again to get a current copy of it with a new token. Reapply your changes as needed, then try the operation again using the new token. |
| `FirewallArn` | string | no | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the firewall.<br>You must specify the ARN or the name, and you can specify both. |
| `FirewallName` | string | no | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The descriptive name of the firewall. You can't change the name of a firewall after you create it.<br>You must specify the ARN or the name, and you can specify both. |
| `SubnetChangeProtection` | boolean | yes | model default `false` | A setting indicating whether the firewall is protected against changes to the subnet associations. Use this setting to protect against accidentally modifying the subnet associations for a firewall that is in use. When you create a firewall, the operation initializes this setting to `TRUE`. |

Response (`UpdateSubnetChangeProtectionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `UpdateToken` | string | length 1..1024; pattern `^([0-9a-f]{8})-([0-9a-f]{4}-){3}([0-9a-f]{12})$` | An optional token that you can use for optimistic locking. Network Firewall returns a token to your requests that access the firewall. The token marks the state of the firewall resource at the time of the request.<br>To make an unconditional change to the firewall, omit the token in your update request. Without the token, Network Firewall performs your updates regardless of whether the firewall has changed since you last retrieved it.<br>To make a conditional change to the firewall, provide the token in your update request. Network Firewall uses the token to ensure that the firewall hasn't changed since you last retrieved it. If it has changed, the operation fails with an `InvalidTokenException`. If this happens, retrieve the firewall again to get a current copy of it with a new token. Reapply your changes as needed, then try the operation again using the new token. |
| `FirewallArn` | string | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the firewall. |
| `FirewallName` | string | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The descriptive name of the firewall. You can't change the name of a firewall after you create it. |
| `SubnetChangeProtection` | boolean | model default `false` | A setting indicating whether the firewall is protected against changes to the subnet associations. Use this setting to protect against accidentally modifying the subnet associations for a firewall that is in use. When you create a firewall, the operation initializes this setting to `TRUE`. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`InvalidTokenException`](shapes-1.md#invalidtokenexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ResourceOwnerCheckException`](shapes-1.md#resourceownercheckexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `UpdateTLSInspectionConfiguration`

- Updates the TLS inspection configuration settings for the specified TLS inspection configuration. You use a TLS inspection configuration by referencing it in one or more firewall policies. When you modify a TLS inspection configuration, you modify all firewall policies that use the TLS inspection configuration.<br>To update a TLS inspection configuration, first call DescribeTLSInspectionConfiguration to retrieve the current TLSInspectionConfiguration object, update the object as needed, and then provide the updated object to this call.
- HTTP: `POST /` with `X-Amz-Target: NetworkFirewall_20201112.UpdateTLSInspectionConfiguration`
- CLI: `aws network-firewall update-tls-inspection-configuration`
- boto3: `update_tls_inspection_configuration` (client `network-firewall`)
- IAM actions: `network-firewall:UpdateTLSInspectionConfiguration`

Request (`UpdateTLSInspectionConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TLSInspectionConfigurationArn` | string | no | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the TLS inspection configuration. |
| `TLSInspectionConfigurationName` | string | no | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The descriptive name of the TLS inspection configuration. You can't change the name of a TLS inspection configuration after you create it. |
| `TLSInspectionConfiguration` | [TLSInspectionConfiguration](shapes-2.md#tlsinspectionconfiguration) | yes |  | The object that defines a TLS inspection configuration. This, along with TLSInspectionConfigurationResponse, define the TLS inspection configuration. You can retrieve all objects for a TLS inspection configuration by calling DescribeTLSInspectionConfiguration.<br>Network Firewall uses a TLS inspection configuration to decrypt traffic. Network Firewall re-encrypts the traffic before sending it to its destination.<br>To use a TLS inspection configuration, you add it to a new Network Firewall firewall policy, then you apply the firewall policy to a firewall. Network Firewall acts as a proxy service to decrypt and inspect the traffic traveling through your firewalls. You can reference a TLS inspection configuration from more than one firewall policy, and you can use a firewall policy in more than one firewall. For more information about using TLS inspection configurations, see [Inspecting SSL/TLS traffic with TLS inspection configurations](https://docs.aws.amazon.com/network-firewall/latest/developerguide/tls-inspection.html) in the Network Firewall Developer Guide. |
| `Description` | string | no | length 0..512; pattern `^.*$` | A description of the TLS inspection configuration. |
| `EncryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | no |  | A complex type that contains the Amazon Web Services KMS encryption configuration settings for your TLS inspection configuration. |
| `UpdateToken` | string | yes | length 1..1024; pattern `^([0-9a-f]{8})-([0-9a-f]{4}-){3}([0-9a-f]{12})$` | A token used for optimistic locking. Network Firewall returns a token to your requests that access the TLS inspection configuration. The token marks the state of the TLS inspection configuration resource at the time of the request.<br>To make changes to the TLS inspection configuration, you provide the token in your request. Network Firewall uses the token to ensure that the TLS inspection configuration hasn't changed since you last retrieved it. If it has changed, the operation fails with an `InvalidTokenException`. If this happens, retrieve the TLS inspection configuration again to get a current copy of it with a current token. Reapply your changes as needed, then try the operation again using the new token. |

Response (`UpdateTLSInspectionConfigurationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `UpdateToken` | string | length 1..1024; pattern `^([0-9a-f]{8})-([0-9a-f]{4}-){3}([0-9a-f]{12})$` | A token used for optimistic locking. Network Firewall returns a token to your requests that access the TLS inspection configuration. The token marks the state of the TLS inspection configuration resource at the time of the request.<br>To make changes to the TLS inspection configuration, you provide the token in your request. Network Firewall uses the token to ensure that the TLS inspection configuration hasn't changed since you last retrieved it. If it has changed, the operation fails with an `InvalidTokenException`. If this happens, retrieve the TLS inspection configuration again to get a current copy of it with a current token. Reapply your changes as needed, then try the operation again using the new token. |
| `TLSInspectionConfigurationResponse` | [TLSInspectionConfigurationResponse](shapes-2.md#tlsinspectionconfigurationresponse) |  | The high-level properties of a TLS inspection configuration. This, along with the TLSInspectionConfiguration, define the TLS inspection configuration. You can retrieve all objects for a TLS inspection configuration by calling DescribeTLSInspectionConfiguration. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`InvalidTokenException`](shapes-1.md#invalidtokenexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/network-firewall/service/2020-11-12/network-firewall-2020-11-12.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_network-firewall.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/network-firewall/2020-11-12/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/network-firewall/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
