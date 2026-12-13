---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/networkflowmonitor/service/2023-04-19/networkflowmonitor-2023-04-19.json
---

# Network Flow Monitor data types (networkflowmonitor)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `networkflowmonitor`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/networkflowmonitor/service/2023-04-19/networkflowmonitor-2023-04-19.json#L3649-L3659 (shape `PerformanceMonitorQueryType`, lines 3649-3659 of the model file, verbatim):

```json
    "com.amazonaws.networkflowmonitor#PerformanceMonitorQueryType": {
      "type": "enum",
      "members": {
        "TOP_PATHS": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "TOP_PATHS"
          }
        }
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You don't have sufficient permission to perform this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### AccountToAdd

- Kind: structure
- An account that you can add to the monitoring scope for a monitor, so that Network Flow Monitor can resolve the network paths for traffic to and from resources in the account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | yes | length 1..12; pattern `^[0-9]{12}$` | The ID of the account that you can add to the monitoring scope. |
| `region` | string | yes |  | The Amazon Web Services Region of the traffic that Network Flow Monitor identified for the account. |
| `membership` | [OrgMembershipStatus](shapes-1.md#orgmembershipstatus) | yes |  | Whether the account is a member of the same organization as the account that owns the monitor. The membership status can be one of the following<br>- `IN_ORG`: The account is a member of the same organization.<br>- `NOT_IN_ORG`: The account isn't a member of the same organization.<br>- `UNKNOWN`: Network Flow Monitor can't determine the organization membership of the account. |

### AdditionalFlowInfo

- Kind: structure
- Additional information about a network flow, such as the network that the remote address belongs to and the location of the client.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `network` | [Network](shapes-1.md#network) | no |  | The network that the remote address of the network flow belongs to. |
| `clientLocation` | [ClientLocation](shapes-1.md#clientlocation) | no |  | The location of the client for the network flow. |

### ClientLocation

- Kind: structure
- The geographic location of the client for a network flow.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `city` | string | no |  | The city where the client is located. |
| `subdivision` | string | no |  | The subdivision, such as a state or province, where the client is located. |
| `country` | string | no |  | The country where the client is located. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- The requested resource is in use.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DestinationCategory

- Kind: enum

| Value | Description |
|---|---|
| `INTRA_AZ` |  |
| `INTER_AZ` |  |
| `INTER_VPC` |  |
| `UNCLASSIFIED` |  |
| `AMAZON_S3` |  |
| `AMAZON_DYNAMODB` |  |
| `INTER_REGION` |  |
| `INTERNET` |  |
| `AWS_SERVICE` |  |
| `LOCAL_ZONE` |  |
| `TRANSIT_GATEWAY` |  |

### FilterOperator

- Kind: enum

| Value | Description |
|---|---|
| `EQUALS` |  |
| `NOT_EQUALS` |  |
| `IN` |  |
| `CONTAINS` |  |

### FilterParameter

- Kind: structure
- A filter for a query, to return a subset of the results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `field` | string | yes |  | The name of the field that you want to filter on. The fields that you can specify depend on the type of query. |
| `operator` | [FilterOperator](shapes-1.md#filteroperator) | yes |  | The operator to use to compare the field with the values that you specify. The operator can be one of the following<br>- `EQUALS`: The field matches a single value.<br>- `NOT_EQUALS`: The field doesn't match a single value.<br>- `IN`: The field matches any one of several values.<br>- `CONTAINS`: The field contains a value. |
| `values` | list<string> | yes | length 1..10 | The values to compare the field with. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- An internal error occurred.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### KubernetesMetadata

- Kind: structure
- Meta data about Kubernetes resources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `localServiceName` | string | no |  | The service name for a local resource. |
| `localPodName` | string | no |  | The name of the pod for a local resource. |
| `localPodNamespace` | string | no |  | The namespace of the pod for a local resource. |
| `remoteServiceName` | string | no |  | The service name for a remote resource. |
| `remotePodName` | string | no |  | The name of the pod for a remote resource. |
| `remotePodNamespace` | string | no |  | The namespace of the pod for a remote resource. |

### MetricUnit

- Kind: enum

| Value | Description |
|---|---|
| `Seconds` |  |
| `Microseconds` |  |
| `Milliseconds` |  |
| `Bytes` |  |
| `Kilobytes` |  |
| `Megabytes` |  |
| `Gigabytes` |  |
| `Terabytes` |  |
| `Bits` |  |
| `Kilobits` |  |
| `Megabits` |  |
| `Gigabits` |  |
| `Terabits` |  |
| `Percent` |  |
| `Count` |  |
| `Bytes/Second` |  |
| `Kilobytes/Second` |  |
| `Megabytes/Second` |  |
| `Gigabytes/Second` |  |
| `Terabytes/Second` |  |
| `Bits/Second` |  |
| `Kilobits/Second` |  |
| `Megabits/Second` |  |
| `Gigabits/Second` |  |
| `Terabits/Second` |  |
| `Count/Second` |  |
| `None` |  |

### MonitorLocalResource

- Kind: structure
- A local resource is the host where the agent is installed. Local resources can be a a subnet, a VPC, an Availability Zone, an EKS cluster or an Amazon Web Services Region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [MonitorLocalResourceType](shapes-1.md#monitorlocalresourcetype) | yes |  | The type of the local resource. Valid values are `AWS::EC2::VPC` `AWS::AvailabilityZone`, `AWS::EC2::Subnet`, `AWS::EKS::Cluster`, or `AWS::Region`. |
| `identifier` | string | yes |  | The identifier of the local resource. The values you can specify are the following:<br>- For a VPC, subnet or EKS cluster, this identifier is the VPC Amazon Resource Name (ARN), subnet ARN or cluster ARN.<br>- For an Availability Zone, this identifier is the AZ name, for example, us-west-2b.<br>- For a Region, this identifier is the Region name, for example, us-west-2. |

### MonitorLocalResourceType

- Kind: enum

| Value | Description |
|---|---|
| `AWS::EC2::VPC` |  |
| `AWS::AvailabilityZone` |  |
| `AWS::EC2::Subnet` |  |
| `AWS::Region` |  |
| `AWS::EKS::Cluster` |  |

### MonitorMetric

- Kind: enum

| Value | Description |
|---|---|
| `ROUND_TRIP_TIME` |  |
| `TIMEOUTS` |  |
| `RETRANSMISSIONS` |  |
| `DATA_TRANSFERRED` |  |

### MonitorRemoteResource

- Kind: structure
- A remote resource is the other endpoint in a network flow. That is, one endpoint is the local resource and the other is the remote resource. The values you can specify are the following:<br>- For a VPC or subnet, this identifier is the VPC Amazon Resource Name (ARN) or subnet ARN.<br>- For a service, this identifier is one of the following strings: `S3` or `DynamoDB`.<br>- For an Availability Zone, this identifier is the AZ name, for example, us-west-2b.<br>- For a Region, this identifier is the Region name, for example, us-west-2.<br>When a remote resource is an Amazon Web Services Region, Network Flow Monitor provides network performance measurements up to the edge of the Region that you specify.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [MonitorRemoteResourceType](shapes-1.md#monitorremoteresourcetype) | yes |  | The type of the remote resource. Valid values are `AWS::EC2::VPC` `AWS::AvailabilityZone`, `AWS::EC2::Subnet`, `AWS::AWSService`, or `AWS::Region`. |
| `identifier` | string | yes |  | The identifier of the remote resource. For a VPC or subnet, this identifier is the VPC Amazon Resource Name (ARN) or subnet ARN. For an Availability Zone, this identifier is the AZ name, for example, us-west-2b. For an Amazon Web Services Region , this identifier is the Region name, for example, us-west-2. |

### MonitorRemoteResourceType

- Kind: enum

| Value | Description |
|---|---|
| `AWS::EC2::VPC` |  |
| `AWS::AvailabilityZone` |  |
| `AWS::EC2::Subnet` |  |
| `AWS::AWSService` |  |
| `AWS::Region` |  |

### MonitorStatus

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `ACTIVE` |  |
| `INACTIVE` |  |
| `ERROR` |  |
| `DELETING` |  |

### MonitorSummary

- Kind: structure
- A summary of information about a monitor, including the ARN, the name, and the status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `monitorArn` | string | yes | length 20..512; pattern `^arn:.*$` | The Amazon Resource Name (ARN) of the monitor. |
| `monitorName` | string | yes | length 1..255; pattern `^[a-zA-Z0-9_.-]+$` | The name of the monitor. |
| `monitorStatus` | [MonitorStatus](shapes-1.md#monitorstatus) | yes |  | The status of a monitor. The status can be one of the following<br>- `PENDING`: The monitor is in the process of being created.<br>- `ACTIVE`: The monitor is active.<br>- `INACTIVE`: The monitor is inactive.<br>- `ERROR`: Monitor creation failed due to an error.<br>- `DELETING`: The monitor is in the process of being deleted. |

### MonitorTopContributorsRow

- Kind: structure
- A set of information for a top contributor network flow in a monitor. In a monitor, Network Flow Monitor returns information about the network flows for top contributors for each metric. Top contributors are network flows with the top values for each metric type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `localIp` | string | no |  | The IP address of the local resource for a top contributor network flow. |
| `snatIp` | string | no |  | The secure network address translation (SNAT) IP address for a top contributor network flow. |
| `localInstanceId` | string | no | pattern `^i-[a-zA-Z0-9]{8,32}$` | The instance identifier for the local resource for a top contributor network flow. |
| `localVpcId` | string | no | pattern `^vpc-[a-zA-Z0-9]{8,32}$` | The VPC ID for a top contributor network flow for the local resource. |
| `localRegion` | string | no |  | The Amazon Web Services Region for the local resource for a top contributor network flow. |
| `localAz` | string | no |  | The Availability Zone for the local resource for a top contributor network flow. |
| `localSubnetId` | string | no | pattern `^subnet-[a-zA-Z0-9]{8,32}$` | The subnet ID for the local resource for a top contributor network flow. |
| `targetPort` | integer | no |  | The target port. |
| `destinationCategory` | [DestinationCategory](shapes-1.md#destinationcategory) | no |  | The destination category for a top contributors row. Destination categories can be one of the following:<br>- `INTRA_AZ`: Top contributor network flows within a single Availability Zone<br>- `INTER_AZ`: Top contributor network flows between Availability Zones<br>- `INTER_REGION`: Top contributor network flows between Regions (to the edge of another Region)<br>- `INTER_VPC`: Top contributor network flows between VPCs<br>- `AWS_SERVICES`: Top contributor network flows to or from Amazon Web Services services<br>- `UNCLASSIFIED`: Top contributor network flows that do not have a bucket classification |
| `remoteVpcId` | string | no | pattern `^vpc-[a-zA-Z0-9]{8,32}$` | The VPC ID for a top contributor network flow for the remote resource. |
| `remoteRegion` | string | no |  | The Amazon Web Services Region for the remote resource for a top contributor network flow. |
| `remoteAz` | string | no |  | The Availability Zone for the remote resource for a top contributor network flow. |
| `remoteSubnetId` | string | no | pattern `^subnet-[a-zA-Z0-9]{8,32}$` | The subnet ID for the remote resource for a top contributor network flow. |
| `remoteInstanceId` | string | no | pattern `^i-[a-zA-Z0-9]{8,32}$` | The instance identifier for the remote resource for a top contributor network flow. |
| `remoteIp` | string | no |  | The IP address of the remote resource for a top contributor network flow. |
| `dnatIp` | string | no |  | The destination network address translation (DNAT) IP address for a top contributor network flow. |
| `value` | long | no |  | The value of the metric for a top contributor network flow. |
| `traversedConstructs` | list<[TraversedComponent](shapes-1.md#traversedcomponent)> | no |  | The constructs traversed by a network flow. |
| `kubernetesMetadata` | [KubernetesMetadata](shapes-1.md#kubernetesmetadata) | no |  | Meta data about Kubernetes resources. |
| `localInstanceArn` | string | no |  | The Amazon Resource Name (ARN) of a local resource. |
| `localSubnetArn` | string | no |  | The Amazon Resource Name (ARN) of a local subnet. |
| `localVpcArn` | string | no |  | The Amazon Resource Name (ARN) of a local VPC. |
| `remoteInstanceArn` | string | no |  | The Amazon Resource Name (ARN) of a remote resource. |
| `remoteSubnetArn` | string | no |  | The Amazon Resource Name (ARN) of a remote subnet. |
| `remoteVpcArn` | string | no |  | The Amazon Resource Name (ARN) of a remote VPC. |
| `additionalFlowInfo` | [AdditionalFlowInfo](shapes-1.md#additionalflowinfo) | no |  | Additional information about the network flow, such as the network that the remote address belongs to and the location of the client. |

### Network

- Kind: structure
- The network that an address in a network flow belongs to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `asName` | string | no |  | The name of the autonomous system that the network belongs to. |
| `asNumber` | long | no |  | The autonomous system number (ASN) of the autonomous system that the network belongs to. |

### OrgMembershipStatus

- Kind: enum

| Value | Description |
|---|---|
| `IN_ORG` |  |
| `NOT_IN_ORG` |  |
| `UNKNOWN` |  |

### PerformanceMonitorQueryType

- Kind: enum

| Value | Description |
|---|---|
| `TOP_PATHS` |  |

### PerformanceMonitorSummary

- Kind: structure
- A summary of information about a performance monitor, including the ARN, the name, the status, and the resources that it tracks network performance for.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `monitorArn` | string | yes | length 20..512; pattern `^arn:.*$` | The Amazon Resource Name (ARN) of the performance monitor. |
| `monitorName` | string | yes | length 1..255; pattern `^[a-zA-Z0-9_.-]+$` | The name of the performance monitor. |
| `monitorStatus` | [MonitorStatus](shapes-1.md#monitorstatus) | yes |  | The status of a performance monitor. The status can be one of the following<br>- `PENDING`: The performance monitor is in the process of being created.<br>- `ACTIVE`: The performance monitor is active.<br>- `INACTIVE`: The performance monitor is inactive.<br>- `ERROR`: The performance monitor can't be created or updated.<br>- `DELETING`: The performance monitor is in the process of being deleted. |
| `monitorType` | [PerformanceMonitorType](shapes-1.md#performancemonitortype) | yes |  | The type of resource that you monitor determines the type of the performance monitor. |
| `targets` | list<[PerformanceMonitorTarget](shapes-1.md#performancemonitortarget)> | no |  | The resources that the performance monitor tracks network performance for. |

### PerformanceMonitorTarget

- Kind: structure
- A resource that a performance monitor tracks network performance for.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [PerformanceMonitorTargetType](shapes-1.md#performancemonitortargettype) | yes |  | The type of the resource that you want Network Flow Monitor to track network performance for. Specify `AWS::EC2::VPC`. |
| `identifier` | string | yes | length 20..128; pattern `^arn:.*$` | The Amazon Resource Name (ARN) of the resource that you want Network Flow Monitor to track network performance for. |

### PerformanceMonitorTargetType

- Kind: enum

| Value | Description |
|---|---|
| `AWS::EC2::VPC` |  |

### PerformanceMonitorType

- Kind: enum

| Value | Description |
|---|---|
| `VPC` |  |

### QueryField

- Kind: structure
- A column that a query returns, with its name and data type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | The name of the column. |
| `type` | string | yes |  | The data type of the values in the column. |

### QueryStatus

- Kind: enum

| Value | Description |
|---|---|
| `QUEUED` |  |
| `RUNNING` |  |
| `SUCCEEDED` |  |
| `FAILED` |  |
| `CANCELED` |  |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The request specifies a resource that doesn't exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ScopeCoverageStatus

- Kind: enum

| Value | Description |
|---|---|
| `COMPLETE` |  |
| `INCOMPLETE` |  |
| `PENDING` |  |
| `STALE` |  |

### ScopeStatus

- Kind: enum

| Value | Description |
|---|---|
| `SUCCEEDED` |  |
| `IN_PROGRESS` |  |
| `FAILED` |  |
| `DEACTIVATING` |  |
| `DEACTIVATED` |  |

### ScopeSummary

- Kind: structure
- A summary of information about a scope, including the ARN, target ID, and Amazon Web Services Region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `scopeId` | string | yes |  | The identifier for the scope that includes the resources that you want to get data results for. A scope ID is an internally-generated identifier that includes all the resources for the accounts in a scope. |
| `status` | [ScopeStatus](shapes-1.md#scopestatus) | yes |  | The status for a scope. The status can be one of the following: `SUCCEEDED`, `IN_PROGRESS`, `FAILED`, `DEACTIVATING`, or `DEACTIVATED`.<br>A status of `DEACTIVATING` means that you've requested a scope to be deactivated and Network Flow Monitor is in the process of deactivating the scope. A status of `DEACTIVATED` means that the deactivating process is complete. |
| `scopeArn` | string | yes | length 20..2048; pattern `^arn:.*$` | The Amazon Resource Name (ARN) of the scope. |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- The request exceeded a service quota.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### TargetId

- Kind: union
- A target ID is an internally-generated identifier for a target. A target allows you to identify all the resources in a Network Flow Monitor scope. Currently, a target is always an Amazon Web Services account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | no | length 1..12; pattern `^[0-9]{12}$` | The identifier for the account for a target. |

### TargetIdentifier

- Kind: structure
- A target identifier is a pair of identifying information for a scope that is included in a target. A target identifier is made up of a target ID and a target type. Currently the target ID is always an account ID and the target type is always ACCOUNT.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `targetId` | [TargetId](shapes-1.md#targetid) | yes |  | The identifier for a target, which is currently always an account ID . |
| `targetType` | [TargetType](shapes-1.md#targettype) | yes |  | The type of a target. A target type is currently always `ACCOUNT`. |

### TargetResource

- Kind: structure
- A target resource in a scope. The resource is identified by a Region and an account, defined by a target identifier. A target identifier is made up of a target ID (currently always an account ID) and a target type (currently always `ACCOUNT`).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `targetIdentifier` | [TargetIdentifier](shapes-1.md#targetidentifier) | yes |  | A target identifier is a pair of identifying information for a scope. A target identifier is made up of a targetID (currently always an account ID) and a targetType (currently always an account). |
| `region` | string | yes |  | The Amazon Web Services Region for the scope. |

### TargetType

- Kind: enum

| Value | Description |
|---|---|
| `ACCOUNT` |  |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was denied due to request throttling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### TraversedComponent

- Kind: structure
- A section of the network that a network flow has traveled through.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `componentId` | string | no |  | The identifier for the traversed component. |
| `componentType` | string | no |  | The type of component that was traversed. |
| `componentArn` | string | no | length 20..2048; pattern `^arn:.*$` | The Amazon Resource Name (ARN) of a traversed component. |
| `serviceName` | string | no |  | The service name for the traversed component. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- Invalid request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### WorkloadInsightsMetric

- Kind: enum

| Value | Description |
|---|---|
| `TIMEOUTS` |  |
| `RETRANSMISSIONS` |  |
| `DATA_TRANSFERRED` |  |

### WorkloadInsightsTopContributorsDataPoint

- Kind: structure
- A data point for a top contributor network flow in a scope. Network Flow Monitor returns information about the network flows with the top values for each metric type, which are called top contributors.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `timestamps` | list<timestamp> | yes |  | An array of the timestamps for the data point. |
| `values` | list<double> | yes |  | The values for the data point. |
| `label` | string | yes |  | The label identifying the data point. |

### WorkloadInsightsTopContributorsRow

- Kind: structure
- A row for a top contributor for a scope.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | no | length 1..12; pattern `^[0-9]{12}$` | The account ID for a specific row of data. |
| `localSubnetId` | string | no | pattern `^subnet-[a-zA-Z0-9]{8,32}$` | The subnet identifier for the local resource. |
| `localAz` | string | no |  | The identifier for the Availability Zone where the local resource is located. |
| `localVpcId` | string | no | pattern `^vpc-[a-zA-Z0-9]{8,32}$` | The identifier for the VPC for the local resource. |
| `localRegion` | string | no |  | The Amazon Web Services Region where the local resource is located. |
| `remoteIdentifier` | string | no |  | The identifier of a remote resource. For a VPC or subnet, this identifier is the VPC Amazon Resource Name (ARN) or subnet ARN. For an Availability Zone, this identifier is the AZ name, for example, us-west-2b. For an Amazon Web Services Region , this identifier is the Region name, for example, us-west-2. |
| `value` | long | no |  | The value for a metric. |
| `localSubnetArn` | string | no |  | The Amazon Resource Name (ARN) of a local subnet. |
| `localVpcArn` | string | no |  | The Amazon Resource Name (ARN) of a local VPC. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/networkflowmonitor/service/2023-04-19/networkflowmonitor-2023-04-19.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
