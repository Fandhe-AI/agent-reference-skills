---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/dax/service/2017-04-19/dax-2017-04-19.json
---

# Amazon DynamoDB Accelerator (DAX) data types (dax)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `dax`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/dax/service/2017-04-19/dax-2017-04-19.json#L3284-L3296 (shape `ServiceQuotaExceededException`, lines 3284-3296 of the model file, verbatim):

```json
    "com.amazonaws.dax#ServiceQuotaExceededException": {
      "type": "structure",
      "members": {},
      "traits": {
        "aws.protocols#awsQueryError": {
          "code": "ServiceQuotaExceeded",
          "httpResponseCode": 402
        },
        "smithy.api#documentation": "<p>You have reached the maximum number of x509 certificates that can be created for\n            encrypted clusters in a 30 day period. Contact Amazon Web Services customer support to\n            discuss options for continuing to create encrypted clusters.</p>",
        "smithy.api#error": "client",
        "smithy.api#httpError": 402
      }
    },
```

## Options / Props

### ChangeType

- Kind: enum

| Value | Description |
|---|---|
| `IMMEDIATE` |  |
| `REQUIRES_REBOOT` |  |

### Cluster

- Kind: structure
- Contains all of the attributes of a specific DAX cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterName` | string | no |  | The name of the DAX cluster. |
| `Description` | string | no |  | The description of the cluster. |
| `ClusterArn` | string | no |  | The Amazon Resource Name (ARN) that uniquely identifies the cluster. |
| `TotalNodes` | integer | no |  | The total number of nodes in the cluster. |
| `ActiveNodes` | integer | no |  | The number of nodes in the cluster that are active (i.e., capable of serving requests). |
| `NodeType` | string | no |  | The node type for the nodes in the cluster. (All nodes in a DAX cluster are of the same type.) |
| `Status` | string | no |  | The current status of the cluster. |
| `ClusterDiscoveryEndpoint` | [Endpoint](shapes-1.md#endpoint) | no |  | The endpoint for this DAX cluster, consisting of a DNS name, a port number, and a URL. Applications should use the URL to configure the DAX client to find their cluster. |
| `NodeIdsToRemove` | list<string> | no |  | A list of nodes to be removed from the cluster. |
| `Nodes` | list<[Node](shapes-1.md#node)> | no |  | A list of nodes that are currently in the cluster. |
| `PreferredMaintenanceWindow` | string | no |  | A range of time when maintenance of DAX cluster software will be performed. For example: `sun:01:00-sun:09:00`. Cluster maintenance normally takes less than 30 minutes, and is performed automatically within the maintenance window. |
| `NotificationConfiguration` | [NotificationConfiguration](shapes-1.md#notificationconfiguration) | no |  | Describes a notification topic and its status. Notification topics are used for publishing DAX events to subscribers using Amazon Simple Notification Service (SNS). |
| `SubnetGroup` | string | no |  | The subnet group where the DAX cluster is running. |
| `SecurityGroups` | list<[SecurityGroupMembership](shapes-1.md#securitygroupmembership)> | no |  | A list of security groups, and the status of each, for the nodes in the cluster. |
| `IamRoleArn` | string | no |  | A valid Amazon Resource Name (ARN) that identifies an IAM role. At runtime, DAX will assume this role and use the role's permissions to access DynamoDB on your behalf. |
| `ParameterGroup` | [ParameterGroupStatus](shapes-1.md#parametergroupstatus) | no |  | The parameter group being used by nodes in the cluster. |
| `SSEDescription` | [SSEDescription](shapes-1.md#ssedescription) | no |  | The description of the server-side encryption status on the specified DAX cluster. |
| `ClusterEndpointEncryptionType` | [ClusterEndpointEncryptionType](shapes-1.md#clusterendpointencryptiontype) | no |  | The type of encryption supported by the cluster's endpoint. Values are:<br>- `NONE` for no encryption<br>`TLS` for Transport Layer Security |
| `NetworkType` | [NetworkType](shapes-1.md#networktype) | no |  | The IP address type of the cluster. Values are:<br>- `ipv4` - IPv4 addresses only<br>- `ipv6` - IPv6 addresses only<br>- `dual_stack` - Both IPv4 and IPv6 addresses |

### ClusterAlreadyExistsFault

- Kind: structure (error, client, HTTP 400)
- You already have a DAX cluster with the given identifier.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ClusterEndpointEncryptionType

- Kind: enum

| Value | Description |
|---|---|
| `NONE` |  |
| `TLS` |  |

### ClusterNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The requested cluster ID does not refer to an existing DAX cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ClusterQuotaForCustomerExceededFault

- Kind: structure (error, client, HTTP 400)
- You have attempted to exceed the maximum number of DAX clusters for your Amazon Web Services account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### Endpoint

- Kind: structure
- Represents the information required for client programs to connect to the endpoint for a DAX cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Address` | string | no |  | The DNS hostname of the endpoint. |
| `Port` | integer | no | model default `0` | The port number that applications should use to connect to the endpoint. |
| `URL` | string | no |  | The URL that applications should use to connect to the endpoint. The default ports are 8111 for the "dax" protocol and 9111 for the "daxs" protocol. |

### Event

- Kind: structure
- Represents a single occurrence of something interesting within the system. Some examples of events are creating a DAX cluster, adding or removing a node, or rebooting a node.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceName` | string | no |  | The source of the event. For example, if the event occurred at the node level, the source would be the node ID. |
| `SourceType` | [SourceType](shapes-1.md#sourcetype) | no |  | Specifies the origin of this event - a cluster, a parameter group, a node ID, etc. |
| `Message` | string | no |  | A user-defined message associated with the event. |
| `Date` | timestamp | no |  | The date and time when the event occurred. |

### InsufficientClusterCapacityFault

- Kind: structure (error, client, HTTP 400)
- There are not enough system resources to create the cluster you requested (or to resize an already-existing cluster).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidARNFault

- Kind: structure (error, client, HTTP 400)
- The Amazon Resource Name (ARN) supplied in the request is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidClusterStateFault

- Kind: structure (error, client, HTTP 400)
- The requested DAX cluster is not in the available state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidParameterCombinationException

- Kind: structure (error, client, HTTP 400)
- Two or more incompatible parameters were specified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidParameterGroupStateFault

- Kind: structure (error, client, HTTP 400)
- One or more parameters in a parameter group are in an invalid state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidParameterValueException

- Kind: structure (error, client, HTTP 400)
- The value for a parameter is invalid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidSubnet

- Kind: structure (error, client, HTTP 400)
- An invalid subnet identifier was specified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidVPCNetworkStateFault

- Kind: structure (error, client, HTTP 400)
- The VPC network is in an invalid state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### IsModifiable

- Kind: enum

| Value | Description |
|---|---|
| `TRUE` |  |
| `FALSE` |  |
| `CONDITIONAL` |  |

### NetworkType

- Kind: enum

| Value | Description |
|---|---|
| `ipv4` |  |
| `ipv6` |  |
| `dual_stack` |  |

### Node

- Kind: structure
- Represents an individual node within a DAX cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NodeId` | string | no |  | A system-generated identifier for the node. |
| `Endpoint` | [Endpoint](shapes-1.md#endpoint) | no |  | The endpoint for the node, consisting of a DNS name and a port number. Client applications can connect directly to a node endpoint, if desired (as an alternative to allowing DAX client software to intelligently route requests and responses to nodes in the DAX cluster. |
| `NodeCreateTime` | timestamp | no |  | The date and time (in UNIX epoch format) when the node was launched. |
| `AvailabilityZone` | string | no |  | The Availability Zone (AZ) in which the node has been deployed. |
| `NodeStatus` | string | no |  | The current status of the node. For example: `available`. |
| `ParameterGroupStatus` | string | no |  | The status of the parameter group associated with this node. For example, `in-sync`. |

### NodeNotFoundFault

- Kind: structure (error, client, HTTP 404)
- None of the nodes in the cluster have the given node ID.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### NodeQuotaForClusterExceededFault

- Kind: structure (error, client, HTTP 400)
- You have attempted to exceed the maximum number of nodes for a DAX cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### NodeQuotaForCustomerExceededFault

- Kind: structure (error, client, HTTP 400)
- You have attempted to exceed the maximum number of nodes for your Amazon Web Services account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### NodeTypeSpecificValue

- Kind: structure
- Represents a parameter value that is applicable to a particular node type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NodeType` | string | no |  | A node type to which the parameter value applies. |
| `Value` | string | no |  | The parameter value for this node type. |

### NotificationConfiguration

- Kind: structure
- Describes a notification topic and its status. Notification topics are used for publishing DAX events to subscribers using Amazon Simple Notification Service (SNS).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TopicArn` | string | no |  | The Amazon Resource Name (ARN) that identifies the topic. |
| `TopicStatus` | string | no |  | The current state of the topic. A value of “active” means that notifications will be sent to the topic. A value of “inactive” means that notifications will not be sent to the topic. |

### Parameter

- Kind: structure
- Describes an individual setting that controls some aspect of DAX behavior.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ParameterName` | string | no |  | The name of the parameter. |
| `ParameterType` | [ParameterType](shapes-1.md#parametertype) | no |  | Determines whether the parameter can be applied to any nodes, or only nodes of a particular type. |
| `ParameterValue` | string | no |  | The value for the parameter. |
| `NodeTypeSpecificValues` | list<[NodeTypeSpecificValue](shapes-1.md#nodetypespecificvalue)> | no |  | A list of node types, and specific parameter values for each node. |
| `Description` | string | no |  | A description of the parameter |
| `Source` | string | no |  | How the parameter is defined. For example, `system` denotes a system-defined parameter. |
| `DataType` | string | no |  | The data type of the parameter. For example, `integer`: |
| `AllowedValues` | string | no |  | A range of values within which the parameter can be set. |
| `IsModifiable` | [IsModifiable](shapes-1.md#ismodifiable) | no |  | Whether the customer is allowed to modify the parameter. |
| `ChangeType` | [ChangeType](shapes-1.md#changetype) | no |  | The conditions under which changes to this parameter can be applied. For example, `requires-reboot` indicates that a new value for this parameter will only take effect if a node is rebooted. |

### ParameterGroup

- Kind: structure
- A named set of parameters that are applied to all of the nodes in a DAX cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ParameterGroupName` | string | no |  | The name of the parameter group. |
| `Description` | string | no |  | A description of the parameter group. |

### ParameterGroupAlreadyExistsFault

- Kind: structure (error, client, HTTP 400)
- The specified parameter group already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ParameterGroupNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The specified parameter group does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ParameterGroupQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- You have attempted to exceed the maximum number of parameter groups.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ParameterGroupStatus

- Kind: structure
- The status of a parameter group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ParameterGroupName` | string | no |  | The name of the parameter group. |
| `ParameterApplyStatus` | string | no |  | The status of parameter updates. |
| `NodeIdsToReboot` | list<string> | no |  | The node IDs of one or more nodes to be rebooted. |

### ParameterNameValue

- Kind: structure
- An individual DAX parameter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ParameterName` | string | no |  | The name of the parameter. |
| `ParameterValue` | string | no |  | The value of the parameter. |

### ParameterType

- Kind: enum

| Value | Description |
|---|---|
| `DEFAULT` |  |
| `NODE_TYPE_SPECIFIC` |  |

### SSEDescription

- Kind: structure
- The description of the server-side encryption status on the specified DAX cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [SSEStatus](shapes-1.md#ssestatus) | no |  | The current state of server-side encryption:<br>- `ENABLING` - Server-side encryption is being enabled.<br>- `ENABLED` - Server-side encryption is enabled.<br>- `DISABLING` - Server-side encryption is being disabled.<br>- `DISABLED` - Server-side encryption is disabled. |

### SSESpecification

- Kind: structure
- Represents the settings used to enable server-side encryption.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | yes |  | Indicates whether server-side encryption is enabled (true) or disabled (false) on the cluster. |

### SSEStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLING` |  |
| `ENABLED` |  |
| `DISABLING` |  |
| `DISABLED` |  |

### SecurityGroupMembership

- Kind: structure
- An individual VPC security group and its status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SecurityGroupIdentifier` | string | no |  | The unique ID for this security group. |
| `Status` | string | no |  | The status of this security group. |

### ServiceLinkedRoleNotFoundFault

- Kind: structure (error, client, HTTP 400)
- The specified service linked role (SLR) was not found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- You have reached the maximum number of x509 certificates that can be created for encrypted clusters in a 30 day period. Contact Amazon Web Services customer support to discuss options for continuing to create encrypted clusters.

(no members)

### SourceType

- Kind: enum

| Value | Description |
|---|---|
| `CLUSTER` |  |
| `PARAMETER_GROUP` |  |
| `SUBNET_GROUP` |  |

### Subnet

- Kind: structure
- Represents the subnet associated with a DAX cluster. This parameter refers to subnets defined in Amazon Virtual Private Cloud (Amazon VPC) and used with DAX.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubnetIdentifier` | string | no |  | The system-assigned identifier for the subnet. |
| `SubnetAvailabilityZone` | string | no |  | The Availability Zone (AZ) for the subnet. |
| `SupportedNetworkTypes` | list<[NetworkType](shapes-1.md#networktype)> | no |  | The network types supported by this subnet. Returns an array of strings that can include `ipv4`, `ipv6`, or both, indicating whether the subnet supports IPv4 only, IPv6 only, or dual-stack deployments. |

### SubnetGroup

- Kind: structure
- Represents the output of one of the following actions:<br>- CreateSubnetGroup<br>- ModifySubnetGroup

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubnetGroupName` | string | no |  | The name of the subnet group. |
| `Description` | string | no |  | The description of the subnet group. |
| `VpcId` | string | no |  | The Amazon Virtual Private Cloud identifier (VPC ID) of the subnet group. |
| `Subnets` | list<[Subnet](shapes-1.md#subnet)> | no |  | A list of subnets associated with the subnet group. |
| `SupportedNetworkTypes` | list<[NetworkType](shapes-1.md#networktype)> | no |  | The network types supported by this subnet. Returns an array of strings that can include `ipv4`, `ipv6`, or both, indicating whether the subnet group supports IPv4 only, IPv6 only, or dual-stack deployments. |

### SubnetGroupAlreadyExistsFault

- Kind: structure (error, client, HTTP 400)
- The specified subnet group already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### SubnetGroupInUseFault

- Kind: structure (error, client, HTTP 400)
- The specified subnet group is currently in use.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### SubnetGroupNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The requested subnet group name does not refer to an existing subnet group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### SubnetGroupQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- The request cannot be processed because it would exceed the allowed number of subnets in a subnet group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### SubnetInUse

- Kind: structure (error, client, HTTP 400)
- The requested subnet is being used by another subnet group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### SubnetNotAllowedFault

- Kind: structure (error, client, HTTP 400)
- The specified subnet can't be used for the requested network type. This error occurs when either there aren't enough subnets of the required network type to create the cluster, or when you try to use a subnet that doesn't support the requested network type (for example, trying to create a dual-stack cluster with a subnet that doesn't have IPv6 CIDR).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### SubnetQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- The request cannot be processed because it would exceed the allowed number of subnets in a subnet group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### Tag

- Kind: structure
- A description of a tag. Every tag is a key-value pair. You can add up to 50 tags to a single DAX cluster.<br>Amazon Web Services-assigned tag names and values are automatically assigned the `aws:` prefix, which the user cannot assign. Amazon Web Services-assigned tag names do not count towards the tag limit of 50. User-assigned tag names have the prefix `user:`.<br>You cannot backdate the application of a tag.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no |  | The key for the tag. Tag keys are case sensitive. Every DAX cluster can only have one tag with the same key. If you try to add an existing tag (same key), the existing tag value will be updated to the new value. |
| `Value` | string | no |  | The value of the tag. Tag values are case-sensitive and can be null. |

### TagNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The tag does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### TagQuotaPerResourceExceeded

- Kind: structure (error, client, HTTP 400)
- You have exceeded the maximum number of tags for this DAX cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/dax/service/2017-04-19/dax-2017-04-19.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
