---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/ecs/service/2014-11-13/ecs-2014-11-13.json
---

# Amazon EC2 Container Service data types (ecs) (part 2/4)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `ecs`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/ecs/service/2014-11-13/ecs-2014-11-13.json#L18447-L18457 (shape `ManagedAgentName`, lines 18447-18457 of the model file, verbatim):

```json
    "com.amazonaws.ecs#ManagedAgentName": {
      "type": "enum",
      "members": {
        "ExecuteCommandAgent": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "ExecuteCommandAgent"
          }
        }
      }
    },
```

## Options / Props

### Attachment

- Kind: structure
- An object representing a container instance or task attachment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no |  | The unique identifier for the attachment. |
| `type` | string | no |  | The type of the attachment, such as `ElasticNetworkInterface`, `Service Connect`, and `AmazonElasticBlockStorage`. |
| `status` | string | no |  | The status of the attachment. Valid values are `PRECREATED`, `CREATED`, `ATTACHING`, `ATTACHED`, `DETACHING`, `DETACHED`, `DELETED`, and `FAILED`. |
| `details` | list<[KeyValuePair](shapes-2.md#keyvaluepair)> | no |  | Details of the attachment.<br>For elastic network interfaces, this includes the network interface ID, the MAC address, the subnet ID, and the private IPv4 address.<br>For Service Connect services, this includes `portName`, `clientAliases`, `discoveryName`, and `ingressPortOverride`.<br>For Elastic Block Storage, this includes `roleArn`, `deleteOnTermination`, `volumeName`, `volumeId`, and `statusReason` (only when the attachment fails to create or attach). |

### AutoScalingGroupProvider

- Kind: structure
- The details of the Auto Scaling group for the capacity provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `autoScalingGroupArn` | string | yes |  | The Amazon Resource Name (ARN) that identifies the Auto Scaling group, or the Auto Scaling group name. |
| `managedScaling` | [ManagedScaling](shapes-2.md#managedscaling) | no |  | The managed scaling settings for the Auto Scaling group capacity provider. |
| `managedTerminationProtection` | [ManagedTerminationProtection](shapes-2.md#managedterminationprotection) | no |  | The managed termination protection setting to use for the Auto Scaling group capacity provider. This determines whether the Auto Scaling group has managed termination protection. The default is off.<br>Important:<br>When using managed termination protection, managed scaling must also be used otherwise managed termination protection doesn't work.<br>When managed termination protection is on, Amazon ECS prevents the Amazon EC2 instances in an Auto Scaling group that contain tasks from being terminated during a scale-in action. The Auto Scaling group and each instance in the Auto Scaling group must have instance protection from scale-in actions on as well. For more information, see [Instance Protection](https://docs.aws.amazon.com/autoscaling/ec2/userguide/as-instance-termination.html#instance-protection) in the Auto Scaling User Guide.<br>When managed termination protection is off, your Amazon EC2 instances aren't protected from termination when the Auto Scaling group scales in. |
| `managedDraining` | [ManagedDraining](shapes-2.md#manageddraining) | no |  | The managed draining option for the Auto Scaling group capacity provider. When you enable this, Amazon ECS manages and gracefully drains the EC2 container instances that are in the Auto Scaling group capacity provider. |

### AutoScalingGroupProviderUpdate

- Kind: structure
- The details of the Auto Scaling group capacity provider to update.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `managedScaling` | [ManagedScaling](shapes-2.md#managedscaling) | no |  | The managed scaling settings for the Auto Scaling group capacity provider. |
| `managedTerminationProtection` | [ManagedTerminationProtection](shapes-2.md#managedterminationprotection) | no |  | The managed termination protection setting to use for the Auto Scaling group capacity provider. This determines whether the Auto Scaling group has managed termination protection.<br>Important:<br>When using managed termination protection, managed scaling must also be used otherwise managed termination protection doesn't work.<br>When managed termination protection is on, Amazon ECS prevents the Amazon EC2 instances in an Auto Scaling group that contain tasks from being terminated during a scale-in action. The Auto Scaling group and each instance in the Auto Scaling group must have instance protection from scale-in actions on. For more information, see [Instance Protection](https://docs.aws.amazon.com/autoscaling/ec2/userguide/as-instance-termination.html#instance-protection) in the Auto Scaling User Guide.<br>When managed termination protection is off, your Amazon EC2 instances aren't protected from termination when the Auto Scaling group scales in. |
| `managedDraining` | [ManagedDraining](shapes-2.md#manageddraining) | no |  | The managed draining option for the Auto Scaling group capacity provider. When you enable this, Amazon ECS manages and gracefully drains the EC2 container instances that are in the Auto Scaling group capacity provider. |

### ClusterConfiguration

- Kind: structure
- The execute command and managed storage configuration for the cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `executeCommandConfiguration` | [ExecuteCommandConfiguration](shapes-1.md#executecommandconfiguration) | no |  | The details of the execute command configuration. |
| `managedStorageConfiguration` | [ManagedStorageConfiguration](shapes-2.md#managedstorageconfiguration) | no |  | The details of the managed storage configuration. |

### ContainerInstanceHealthStatus

- Kind: structure
- An object representing the health status of the container instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `overallStatus` | [InstanceHealthCheckState](shapes-2.md#instancehealthcheckstate) | no |  | The overall health status of the container instance. This is an aggregate status of all container instance health checks. |
| `details` | list<[InstanceHealthCheckResult](shapes-2.md#instancehealthcheckresult)> | no |  | An array of objects representing the details of the container instance health status. |

### DaemonVolume

- Kind: structure
- A data volume definition for a daemon task.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no |  | The name of the volume. Up to 255 letters (uppercase and lowercase), numbers, underscores, and hyphens are allowed. |
| `host` | [HostVolumeProperties](shapes-2.md#hostvolumeproperties) | no |  | The contents of the `host` parameter determine whether your bind mount host volume persists on the host container instance and where it's stored. |
| `logDriverVolumeConfiguration` | [LogDriverVolumeConfiguration](shapes-2.md#logdrivervolumeconfiguration) | no |  | The log driver volume configuration. With a log driver volume, the containers in a daemon task can read the log files that a log driver writes for the other tasks on the container instance. To read the log files, mount the volume into a container in the daemon task with `mountPoints`.<br>Use `host` to bind mount a path on the container instance. Use `logDriverVolumeConfiguration` to read the log output of other tasks. You can't specify both for the same volume. |

### DescribeGatewayAlbConfiguration

- Kind: structure
- The configuration for a gateway that uses shared Application Load Balancers, as returned by `DescribeGateway`. This includes the current number of load balancers in addition to the configured settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `networkConfiguration` | [GatewayElbNetworkConfiguration](shapes-2.md#gatewayelbnetworkconfiguration) | no |  | The network configuration for the load balancers that the gateway manages. |
| `scheme` | [GatewayElbScheme](shapes-2.md#gatewayelbscheme) | no |  | Specifies whether the load balancers the gateway manages are `internet-facing` or `internal`. |
| `accessLogs` | [GatewayElbAccessLogConfiguration](shapes-2.md#gatewayelbaccesslogconfiguration) | no |  | The access log configuration for the load balancers that the gateway manages. |
| `webACLArn` | string | no |  | The Amazon Resource Name (ARN) of the WAF web ACL associated with the load balancers that the gateway manages. |
| `port` | integer | no |  | The port that the load balancer listener uses is 443. The gateway supports only HTTPS at port 443. |
| `protocol` | [GatewayAlbProtocol](shapes-1.md#gatewayalbprotocol) | no |  | The protocol for the load balancer listener is `HTTPS`. No other protocol is supported. |
| `maxAlbCount` | integer | no |  | The maximum number of Application Load Balancers that the gateway manages. |
| `currentAlbCount` | integer | no |  | The current number of Application Load Balancers that the gateway has allocated. |
| `httpDesync` | [GatewayAlbDesyncMitigationMode](shapes-1.md#gatewayalbdesyncmitigationmode) | no |  | The desync mitigation mode for the load balancers that the gateway manages. |
| `testTrafficRules` | [GatewayAlbTestTrafficRules](shapes-2.md#gatewayalbtesttrafficrules) | no |  | The rules that route test traffic for progressive deployments. |

### DescribeGatewayConfiguration

- Kind: union
- The type-specific configuration for a gateway that is returned by `DescribeGateway`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `hostSharedAlb` | [DescribeGatewayAlbConfiguration](shapes-2.md#describegatewayalbconfiguration) | no |  | The configuration for a host-based, shared Application Load Balancer gateway. |

### DockerVolumeConfiguration

- Kind: structure
- This parameter is specified when you're using Docker volumes. Docker volumes are only supported when you're using the EC2 launch type. Windows containers only support the use of the `local` driver. To use bind mounts, specify a `host` instead.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `scope` | [Scope](shapes-2.md#scope) | no |  | The scope for the Docker volume that determines its lifecycle. Docker volumes that are scoped to a `task` are automatically provisioned when the task starts and destroyed when the task stops. Docker volumes that are scoped as `shared` persist after the task stops. |
| `autoprovision` | boolean | no |  | If this value is `true`, the Docker volume is created if it doesn't already exist.<br>Note:<br>This field is only used if the `scope` is `shared`. |
| `driver` | string | no |  | The Docker volume driver to use. The driver value must match the driver name provided by Docker because it is used for task placement. If the driver was installed using the Docker plugin CLI, use `docker plugin ls` to retrieve the driver name from your container instance. If the driver was installed using another method, use Docker plugin discovery to retrieve the driver name. This parameter maps to `Driver` in the docker container create command and the `--driver` option to docker volume create. |
| `driverOpts` | map<string, string> | no |  | A map of Docker driver-specific options passed through. This parameter maps to `DriverOpts` in the docker create-volume command and the `--opt` option to docker volume create. |
| `labels` | map<string, string> | no |  | Custom metadata to add to your Docker volume. This parameter maps to `Labels` in the docker container create command and the `--label` option to docker volume create. |

### ECSManagedResources

- Kind: structure
- Represents the Amazon Web Services resources managed by Amazon ECS for an Express service, including ingress paths, auto-scaling policies, metric alarms, and security groups.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ingressPaths` | list<[ManagedIngressPath](shapes-2.md#managedingresspath)> | no |  | The ingress paths and endpoints for the Express service. |
| `autoScaling` | [ManagedAutoScaling](shapes-2.md#managedautoscaling) | no |  | The auto-scaling configuration and policies for the Express service. |
| `metricAlarms` | list<[ManagedMetricAlarm](shapes-2.md#managedmetricalarm)> | no |  | The CloudWatch metric alarms associated with the Express service. |
| `serviceSecurityGroups` | list<[ManagedSecurityGroup](shapes-2.md#managedsecuritygroup)> | no |  | The security groups managed by the Express service. |
| `logGroups` | list<[ManagedLogGroup](shapes-2.md#managedloggroup)> | no |  | The log groups managed by the Express service. |
| `gatewayConnections` | list<[GatewayConnection](shapes-2.md#gatewayconnection)> | no | length ..5 | The gateway-managed connections for the service revision, including the gateway routes and infrastructure that a gateway created for the service's connector. |

### GatewayAlbTestTrafficRules

- Kind: structure
- The rules that route test traffic to services behind a gateway during progressive deployments.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `header` | [GatewayTestTrafficHeader](shapes-2.md#gatewaytesttrafficheader) | no |  | The header-based rule that identifies test traffic. |

### GatewayConfiguration

- Kind: union
- The type-specific configuration for a gateway that you provide when you create it. Exactly one variant is set, and it determines the gateway type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `hostSharedAlb` | [HostSharedAlbConfiguration](shapes-2.md#hostsharedalbconfiguration) | no |  | The configuration for a host-based, shared Application Load Balancer gateway. Each service that uses the gateway is assigned a unique DNS host name. |

### GatewayConnection

- Kind: structure
- A gateway-managed connection for a service revision. A connection represents the association between the service's gateway connector and a specific gateway, along with the infrastructure that the gateway created for it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `gatewayArn` | string | no |  | The Amazon Resource Name (ARN) of the gateway. |
| `gatewayRouteArn` | string | no |  | The Amazon Resource Name (ARN) of the gateway route for the connection. |
| `portName` | string | no |  | The name of the service port that receives gateway-managed ingress traffic. |
| `serviceUrl` | string | no |  | The URL that the gateway uses to route ingress traffic to the service. |
| `accessType` | [AccessType](shapes-1.md#accesstype) | no |  | The access type of the gateway ingress path.<br>Valid values:<br>- `PUBLIC` - The ingress path is publicly accessible.<br>- `PRIVATE` - The ingress path is only accessible privately. |
| `status` | [GatewayRouteStatus](shapes-2.md#gatewayroutestatus) | no |  | The status of the gateway route for the connection. |
| `resources` | [GatewayConnectionResources](shapes-1.md#gatewayconnectionresources) | no |  | The gateway-managed infrastructure resources for the connection. |

### GatewayConnector

- Kind: structure
- A gateway connector that attaches an Amazon ECS service to a gateway ingress path. The connector specifies the service port that receives gateway-managed ingress traffic, along with the health check and traffic filters that the gateway applies. A service can have at most one gateway connector.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `portName` | string | yes |  | The name of the service port that the gateway routes ingress traffic to. |
| `healthCheck` | [GatewayConnectorHealthCheck](shapes-1.md#gatewayconnectorhealthcheck) | no |  | The health check that the gateway uses to determine whether the targets for this connector are healthy. |
| `filters` | [GatewayConnectorFilters](shapes-1.md#gatewayconnectorfilters) | no |  | The filters that control which gateway ingress paths the connector applies to. |
| `deregistrationDelay` | [GatewayConnectorDeregistrationDelay](shapes-1.md#gatewayconnectorderegistrationdelay) | no |  | The deregistration delay settings for the targets of this connector. |

### GatewayElbAccessLogConfiguration

- Kind: structure
- The access log configuration for the load balancers that a gateway manages.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `destination` | [GatewayElbAccessLogDestination](shapes-2.md#gatewayelbaccesslogdestination) | no |  | The destination where access logs are delivered. |

### GatewayElbAccessLogDestination

- Kind: union
- The destination where the access logs for a gateway's load balancers are delivered.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3` | [GatewayElbAccessLogS3Destination](shapes-2.md#gatewayelbaccesslogs3destination) | no |  | The Amazon S3 destination for access logs. |

### GatewayElbAccessLogS3Destination

- Kind: structure
- The Amazon S3 destination for the access logs of a gateway's load balancers.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bucket` | string | yes |  | The name of the Amazon S3 bucket where access logs are delivered. |
| `prefix` | string | no |  | The object key prefix for the access logs in the Amazon S3 bucket. |

### GatewayElbIpAddressType

- Kind: enum
- The IP address type for the load balancers that a gateway manages.

| Value | Description |
|---|---|
| `ipv4` | The load balancers use IPv4 addresses only. |
| `dualstack` | The load balancers use both IPv4 and IPv6 addresses. |
| `dualstack-without-public-ipv4` | The load balancers use IPv6 addresses and private IPv4 addresses, without public IPv4 addresses. |

### GatewayElbNetworkConfiguration

- Kind: structure
- The network configuration for the load balancers that a gateway manages.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `inboundSecurityGroup` | string | no |  | The ID of a security group that you provide to control inbound traffic to the load balancers that the gateway manages. When you specify a security group, the gateway doesn't create inbound rules on the security group it manages. |
| `subnets` | list<string> | no |  | The subnets for the load balancers that the gateway manages. The default is the subnets in the default VPC. |
| `ipAddressType` | [GatewayElbIpAddressType](shapes-2.md#gatewayelbipaddresstype) | no |  | The IP address type for the load balancers that the gateway manages. The default is `dualstack`. |

### GatewayElbScheme

- Kind: enum
- Specifies whether the load balancers that a gateway manages are internet-facing or internal.

| Value | Description |
|---|---|
| `internet-facing` | The load balancers are internet-facing. |
| `internal` | The load balancers are internal. |

### GatewayInfrastructureResources

- Kind: union
- The gateway-managed infrastructure in a `DescribeGatewayResources` response, as a union keyed by gateway type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `hostSharedAlb` | list<[ElbGatewayResources](shapes-1.md#elbgatewayresources)> | no | length ..20 | The Application Load Balancer resource groups for a host-based, shared ALB gateway. |

### GatewayNotFoundException

- Kind: structure (error, client)
- The specified gateway wasn't found. Check that the gateway name or ARN is correct and that the gateway exists in your account and Region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Message that describes the cause of the exception. |

### GatewayOperationError

- Kind: structure
- A single failed operation against a resource that a gateway manages.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `operation` | string | no |  | The IAM-style action identifier of the operation that failed, such as `elasticloadbalancing:ModifyLoadBalancerAttributes`. |
| `code` | string | no |  | The error code returned by the failed operation, passed through from the downstream service, such as `AccessDenied`. |
| `message` | string | no |  | The detailed error message. |

### GatewayResourceFailure

- Kind: structure
- The failures for a single resource that was touched by an asynchronous gateway process.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no |  | The Amazon Resource Name (ARN) of the resource that failed to update, such as a load balancer ARN. |
| `errors` | list<[GatewayOperationError](shapes-2.md#gatewayoperationerror)> | no | length ..5 | The errors that were encountered while operating on the resource. |

### GatewayResources

- Kind: structure
- `DescribeGatewayResources` returns the gateway-managed infrastructure, grouped by gateway type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `gatewayArn` | string | no |  | The Amazon Resource Name (ARN) of the gateway. |
| `resources` | [GatewayInfrastructureResources](shapes-2.md#gatewayinfrastructureresources) | no |  | The infrastructure resources that the gateway manages. |

### GatewayRoute

- Kind: structure
- A gateway route, which represents the association between a service and a gateway and the service-specific infrastructure that the gateway manages for the service's revisions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `gatewayRouteArn` | string | no |  | The Amazon Resource Name (ARN) of the gateway route. |
| `serviceArn` | string | no |  | The Amazon Resource Name (ARN) of the service associated with the route. |
| `serviceContainerPortName` | string | no |  | The task definition container port name that the route targets on the service. |
| `status` | [GatewayRouteStatus](shapes-2.md#gatewayroutestatus) | no |  | The status of the gateway route. |
| `serviceUrl` | string | no |  | The URL for accessing the service, including the `https://` scheme. |
| `resources` | [GatewayRouteResources](shapes-2.md#gatewayrouteresources) | no |  | The service-specific infrastructure that the gateway manages for the route, keyed by gateway type. |

### GatewayRouteAlbResources

- Kind: structure
- The Application Load Balancer resources that a gateway manages for a route.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `acmCertificateArn` | string | no |  | The Amazon Resource Name (ARN) of the Amazon Web Services Certificate Manager certificate. |
| `loadBalancerArn` | string | no |  | The Amazon Resource Name (ARN) of the load balancer. |
| `listenerArn` | string | no |  | The Amazon Resource Name (ARN) of the listener. |
| `listenerRuleArn` | string | no |  | The Amazon Resource Name (ARN) of the listener rule for production traffic. |
| `testListenerRuleArns` | list<string> | no |  | The Amazon Resource Names (ARNs) of the listener rules for test traffic. There is one rule except when a test header configuration is being changed to another. |
| `loadBalancerSecurityGroups` | list<[GatewayRouteLoadBalancerSecurityGroup](shapes-2.md#gatewayrouteloadbalancersecuritygroup)> | no |  | The security groups attached to the load balancer. |
| `serviceSecurityGroupArn` | string | no |  | The Amazon Resource Name (ARN) of the service security group in which the gateway manages the ingress rule for this route. |

### GatewayRouteLoadBalancerSecurityGroup

- Kind: structure
- A security group attached to the load balancer for a gateway route.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no |  | The Amazon Resource Name (ARN) of the security group. |
| `ruleArns` | list<string> | no |  | The Amazon Resource Names (ARNs) of the security group rules. |

### GatewayRouteResources

- Kind: union
- The service-specific infrastructure that a gateway manages for a route, keyed by gateway type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `hostSharedAlb` | list<[GatewayRouteAlbResources](shapes-2.md#gatewayroutealbresources)> | no |  | The Application Load Balancer resources for a host-based, shared ALB gateway. |

### GatewayRouteStatus

- Kind: enum
- The status of a gateway route.

| Value | Description |
|---|---|
| `ACTIVE` | The gateway route is active and routing traffic. |
| `CREATE_IN_PROGRESS` | The gateway route is being created. |
| `CREATE_FAILED` | The gateway route couldn't be created. |
| `UPDATE_IN_PROGRESS` | The gateway route is being updated. |
| `UPDATE_FAILED` | The gateway route couldn't be updated. |
| `DELETE_IN_PROGRESS` | The gateway route is being deleted. |
| `DELETE_FAILED` | The gateway route couldn't be deleted. |

### GatewayRouteSummary

- Kind: structure
- A summary of a gateway route that is returned by the `ListGatewayRoutes` operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `gatewayRouteArn` | string | no |  | The Amazon Resource Name (ARN) of the gateway route. |
| `gatewayArn` | string | no |  | The Amazon Resource Name (ARN) of the gateway. |
| `clusterArn` | string | no |  | The Amazon Resource Name (ARN) of the cluster. |
| `serviceArn` | string | no |  | The Amazon Resource Name (ARN) of the service. |
| `serviceContainerPortName` | string | no |  | The task definition container port name that the route targets on the service. |
| `status` | [GatewayRouteStatus](shapes-2.md#gatewayroutestatus) | no |  | The status of the gateway route. |

### GatewayStatus

- Kind: enum
- The status of a gateway.

| Value | Description |
|---|---|
| `ACTIVE` | The gateway is active and available for use. |
| `UPDATE_IN_PROGRESS` | An update to the gateway is in progress. |
| `UPDATE_COMPLETE` | The update to the gateway completed successfully. |
| `UPDATE_FAILED` | The update to the gateway failed. See `statusReason` for details. |
| `DELETED` | The gateway is deleted. |

### GatewaySummary

- Kind: structure
- A summary of a gateway that is returned by the `ListGateways` operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `gatewayArn` | string | no |  | The Amazon Resource Name (ARN) of the gateway. |
| `name` | string | no |  | The name of the gateway. |
| `status` | [GatewayStatus](shapes-2.md#gatewaystatus) | no |  | The status of the gateway. |
| `createdAt` | timestamp | no |  | The Unix timestamp for the time when the gateway was created. |

### GatewayTestTrafficHeader

- Kind: structure
- A header-based rule that identifies test traffic for progressive deployments.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | The name of the header to match for test traffic routing. |
| `values` | list<string> | yes |  | The header values to match for test traffic routing. |

### GpuDevice

- Kind: structure
- The state of a GPU on a container instance, including its sharing mode and the memory that's available for new containers.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `gpuId` | string | no |  | The ID of the GPU. This ID matches the GPU IDs in the `gpuIds` of the containers that Amazon ECS assigned to the GPU. |
| `sharingMode` | [GpuSharingMode](shapes-2.md#gpusharingmode) | no |  | How the GPU is shared between containers.<br>Valid values:<br>- `IDLE` - No containers are assigned to the GPU, and all of its memory is available.<br>- `NVIDIA_MPS` - One or more containers share the GPU by using NVIDIA Multi-Process Service (MPS).<br>- `DEDICATED` - One container has exclusive use of the GPU. |
| `totalMemoryInMiB` | integer | no |  | The total amount of GPU memory, in MiB, that the Amazon ECS container agent reported for the GPU. This is the memory that's available to containers, and it can be less than the nominal memory of the GPU. |
| `remainingMemoryInMiB` | integer | no |  | The amount of GPU memory, in MiB, that's available to allocate to new containers that use the `nvidiaMps` sharing strategy. Amazon ECS calculates this value from the memory that it allocated to containers on the GPU, not from the memory that the containers use. |
| `containerCount` | integer | no |  | The number of containers that Amazon ECS assigned to the GPU. This value is `0` when the sharing mode is `IDLE` and `1` when the sharing mode is `DEDICATED`. Amazon ECS counts the containers that it assigned to the GPU, not the processes that are running on it. |

### GpuSharingMode

- Kind: enum
- Describes how a GPU on a container instance is shared between containers.

| Value | Description |
|---|---|
| `IDLE` | No containers are assigned to the GPU, and all of its memory is available. |
| `NVIDIA_MPS` | One or more containers share the GPU by using NVIDIA Multi-Process Service (MPS). While the GPU is in this mode, Amazon ECS assigns it only to containers that use the `nvidiaMps` sharing strategy. |
| `DEDICATED` | One container has exclusive use of the GPU. Amazon ECS assigns GPUs this way to containers that specify `value` instead of `sharingStrategy` for the `GPU` resource type. |

### HealthCheck

- Kind: structure
- An object representing a container health check. Health check parameters that are specified in a container definition override any Docker health checks that exist in the container image (such as those specified in a parent image or from the image's Dockerfile). This configuration maps to the `HEALTHCHECK` parameter of docker run.<br>Note:<br>The Amazon ECS container agent only monitors and reports on the health checks specified in the task definition. Amazon ECS does not monitor Docker health checks that are embedded in a container image and not specified in the container definition. Health check parameters that are specified in a container definition override any Docker health checks that exist in the container image.<br>You can view the health status of both individual containers and a task with the DescribeTasks API operation or when viewing the task details in the console.<br>The health check is designed to make sure that your containers survive agent restarts, upgrades, or temporary unavailability.<br>Amazon ECS performs health checks on containers with the default that launched the container instance or the task.<br>The following describes the possible `healthStatus` values for a container:<br>- `HEALTHY`-The container health check has passed successfully.<br>- `UNHEALTHY`-The container health check has failed.<br>- `UNKNOWN`-The container health check is being evaluated, there's no container health check defined, or Amazon ECS doesn't have the health status of the container.<br>The following describes the possible `healthStatus` values based on the container health checker status of essential containers in the task with the following priority order (high to low):<br>- `UNHEALTHY`-One or more essential containers have failed their health check.<br>- `UNKNOWN`-Any essential container running within the task is in an `UNKNOWN` state and no other essential containers have an `UNHEALTHY` state.<br>- `HEALTHY`-All essential containers within the task have passed their health checks.<br>Consider the following task health example with 2 containers.<br>- If Container1 is `UNHEALTHY` and Container2 is `UNKNOWN`, the task health is `UNHEALTHY`.<br>- If Container1 is `UNHEALTHY` and Container2 is `HEALTHY`, the task health is `UNHEALTHY`.<br>- If Container1 is `HEALTHY` and Container2 is `UNKNOWN`, the task health is `UNKNOWN`.<br>- If Container1 is `HEALTHY` and Container2 is `HEALTHY`, the task health is `HEALTHY`.<br>Consider the following task health example with 3 containers.<br>- If Container1 is `UNHEALTHY` and Container2 is `UNKNOWN`, and Container3 is `UNKNOWN`, the task health is `UNHEALTHY`.<br>- If Container1 is `UNHEALTHY` and Container2 is `UNKNOWN`, and Container3 is `HEALTHY`, the task health is `UNHEALTHY`.<br>- If Container1 is `UNHEALTHY` and Container2 is `HEALTHY`, and Container3 is `HEALTHY`, the task health is `UNHEALTHY`.<br>- If Container1 is `HEALTHY` and Container2 is `UNKNOWN`, and Container3 is `HEALTHY`, the task health is `UNKNOWN`.<br>- If Container1 is `HEALTHY` and Container2 is `UNKNOWN`, and Container3 is `UNKNOWN`, the task health is `UNKNOWN`.<br>- If Container1 is `HEALTHY` and Container2 is `HEALTHY`, and Container3 is `HEALTHY`, the task health is `HEALTHY`.<br>If a task is run manually, and not as part of a service, the task will continue its lifecycle regardless of its health status. For tasks that are part of a service, if the task reports as unhealthy then the task will be stopped and the service scheduler will replace it.<br>When a container health check fails for a task that is part of a service, the following process occurs:<br>- The task is marked as `UNHEALTHY`.<br>- The unhealthy task will be stopped, and during the stopping process, it will go through the following states:<br>- `DEACTIVATING` - In this state, Amazon ECS performs additional steps before stopping the task. For example, for tasks that are part of services configured to use Elastic Load Balancing target groups, target groups will be deregistered in this state.<br>- `STOPPING` - The task is in the process of being stopped.<br>- `DEPROVISIONING` - Resources associated with the task are being cleaned up.<br>- `STOPPED` - The task has been completely stopped.<br>- After the old task stops, a new task will be launched to ensure service operation, and the new task will go through the following lifecycle:<br>- `PROVISIONING` - Resources required for the task are being provisioned.<br>- `PENDING` - The task is waiting to be placed on a container instance.<br>- `ACTIVATING` - In this state, Amazon ECS pulls container images, creates containers, configures task networking, registers load balancer target groups, and configures service discovery status.<br>- `RUNNING` - The task is running and performing its work.<br>For more detailed information about task lifecycle states, see [Task lifecycle](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/task-lifecycle-explanation.html) in the Amazon Elastic Container Service Developer Guide.<br>The following are notes about container health check support:<br>- If the Amazon ECS container agent becomes disconnected from the Amazon ECS service, this won't cause a container to transition to an `UNHEALTHY` status. This is by design, to ensure that containers remain running during agent restarts or temporary unavailability. The health check status is the "last heard from" response from the Amazon ECS agent, so if the container was considered `HEALTHY` prior to the disconnect, that status will remain until the agent reconnects and another health check occurs. There are no assumptions made about the status of the container health checks.<br>- Container health checks require version `1.17.0` or greater of the Amazon ECS container agent. For more information, see [Updating the Amazon ECS container agent](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ecs-agent-update.html).<br>- Container health checks are supported for Fargate tasks if you're using platform version `1.1.0` or greater. For more information, see [Fargate platform versions](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/platform_versions.html).<br>- Container health checks aren't supported for tasks that are part of a service that's configured to use a Classic Load Balancer.<br>For an example of how to specify a task definition with multiple containers where container dependency is specified, see [Container dependency](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/example_task_definitions.html#example_task_definition-containerdependency) in the Amazon Elastic Container Service Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `command` | list<string> | yes |  | A string array representing the command that the container runs to determine if it is healthy. The string array must start with `CMD` to run the command arguments directly, or `CMD-SHELL` to run the command with the container's default shell.<br>When you use the Amazon Web Services Management Console JSON panel, the Command Line Interface, or the APIs, enclose the list of commands in double quotes and brackets.<br>`[ "CMD-SHELL", "curl -f http://localhost/ \|\| exit 1" ]`<br>You don't include the double quotes and brackets when you use the Amazon Web Services Management Console.<br>`CMD-SHELL, curl -f http://localhost/ \|\| exit 1`<br>An exit code of 0 indicates success, and non-zero exit code indicates failure. For more information, see `HealthCheck` in the docker container create command. |
| `interval` | integer | no |  | The time period in seconds between each health check execution. You may specify between 5 and 300 seconds. The default value is 30 seconds. This value applies only when you specify a `command`. |
| `timeout` | integer | no |  | The time period in seconds to wait for a health check to succeed before it is considered a failure. You may specify between 2 and 60 seconds. The default value is 5. This value applies only when you specify a `command`. |
| `retries` | integer | no |  | The number of times to retry a failed health check before the container is considered unhealthy. You may specify between 1 and 10 retries. The default value is 3. This value applies only when you specify a `command`. |
| `startPeriod` | integer | no |  | The optional grace period to provide containers time to bootstrap before failed health checks count towards the maximum number of retries. You can specify between 0 and 300 seconds. By default, the `startPeriod` is off. This value applies only when you specify a `command`.<br>Note:<br>If a health check succeeds within the `startPeriod`, then the container is considered healthy and any subsequent failures count toward the maximum number of retries. |

### HealthStatus

- Kind: enum

| Value | Description |
|---|---|
| `HEALTHY` |  |
| `UNHEALTHY` |  |
| `UNKNOWN` |  |

### HostEntry

- Kind: structure
- Hostnames and IP address entries that are added to the `/etc/hosts` file of a container via the `extraHosts` parameter of its [ContainerDefinition](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_ContainerDefinition.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `hostname` | string | yes |  | The hostname to use in the `/etc/hosts` entry. |
| `ipAddress` | string | yes |  | The IP address to use in the `/etc/hosts` entry. |

### HostSharedAlbConfiguration

- Kind: structure
- The configuration for a gateway that uses shared Application Load Balancers with host-based routing. Where they apply, the field names and values are kept consistent with the Elastic Load Balancing API.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `networkConfiguration` | [GatewayElbNetworkConfiguration](shapes-2.md#gatewayelbnetworkconfiguration) | no |  | The network configuration for the load balancers that the gateway manages. |
| `scheme` | [GatewayElbScheme](shapes-2.md#gatewayelbscheme) | no |  | Specifies whether the load balancers the gateway manages are `internet-facing` or `internal`. The default is `internet-facing`. |
| `webACLArn` | string | no |  | The Amazon Resource Name (ARN) of the WAF web ACL to associate with the load balancers that the gateway manages. |
| `accessLogs` | [GatewayElbAccessLogConfiguration](shapes-2.md#gatewayelbaccesslogconfiguration) | no |  | The access log configuration for the load balancers that the gateway manages. |
| `port` | integer | no |  | The port that the load balancer listener uses is 443. The gateway supports only HTTPS at port 443. |
| `protocol` | [GatewayAlbProtocol](shapes-1.md#gatewayalbprotocol) | no |  | The protocol for the load balancer listener is `HTTPS`. No other protocol is supported. |
| `maxAlbCount` | integer | no |  | The maximum number of Application Load Balancers that the gateway manages. The default is 10. |
| `httpDesync` | [GatewayAlbDesyncMitigationMode](shapes-1.md#gatewayalbdesyncmitigationmode) | no |  | The desync mitigation mode for the load balancers that the gateway manages, which determines how the load balancers handle requests that might pose a security risk. The default is `defensive`. |
| `testTrafficRules` | [GatewayAlbTestTrafficRules](shapes-2.md#gatewayalbtesttrafficrules) | no |  | The rules that route test traffic for progressive deployments. During a progressive deployment, requests whose headers match these rules are routed to the new service revision so that it can be validated before production traffic shifts to it. |

### HostVolumeProperties

- Kind: structure
- Details on a container instance bind mount host volume.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sourcePath` | string | no |  | When the `host` parameter is used, specify a `sourcePath` to declare the path on the host container instance that's presented to the container. If this parameter is empty, then the Docker daemon has assigned a host path for you. If the `host` parameter contains a `sourcePath` file location, then the data volume persists at the specified location on the host container instance until you delete it manually. If the `sourcePath` value doesn't exist on the host container instance, the Docker daemon creates it. If the location does exist, the contents of the source path folder are exported.<br>If you're using the Fargate launch type, the `sourcePath` parameter is not supported. |

### InferenceAccelerator

- Kind: structure
- Deprecated: This feature is no longer available.
- Details on an Elastic Inference accelerator. For more information, see [Working with Amazon Elastic Inference on Amazon ECS](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ecs-inference.html) in the Amazon Elastic Container Service Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `deviceName` | string | yes |  | The Elastic Inference accelerator device name. The `deviceName` must also be referenced in a container definition as a [ResourceRequirement](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_ResourceRequirement.html). |
| `deviceType` | string | yes |  | The Elastic Inference accelerator type to use. |

### InferenceAcceleratorOverride

- Kind: structure
- Deprecated: This feature is no longer available.
- Details on an Elastic Inference accelerator task override. This parameter is used to override the Elastic Inference accelerator specified in the task definition. For more information, see [Working with Amazon Elastic Inference on Amazon ECS](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ecs-inference.html) in the Amazon Elastic Container Service Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `deviceName` | string | no |  | The Elastic Inference accelerator device name to override for the task. This parameter must match a `deviceName` specified in the task definition. |
| `deviceType` | string | no |  | The Elastic Inference accelerator type to use. |

### InfrastructureOptimization

- Kind: structure
- The configuration that controls how Amazon ECS optimizes your infrastructure.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `scaleInAfter` | integer | no |  | This parameter defines the number of seconds Amazon ECS Managed Instances waits before optimizing EC2 instances that have become idle or underutilized. A longer delay increases the likelihood of placing new tasks on idle or underutilized instances instances, reducing startup time. A shorter delay helps reduce infrastructure costs by optimizing idle or underutilized instances,instances more quickly.<br>Valid values are:<br>- `null` - Uses the default optimization behavior.<br>- `-1` - Disables automatic infrastructure optimization.<br>- A value between `0` and `3600` (inclusive) - Specifies the number of seconds to wait before optimizing instances. |

### IngressPathSummary

- Kind: structure
- The entry point into an Express service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accessType` | [AccessType](shapes-1.md#accesstype) | yes |  | The type of access to the endpoint for the Express service. |
| `endpoint` | string | yes |  | The endpoint for access to the service. |

### InstanceGeneration

- Kind: enum

| Value | Description |
|---|---|
| `current` |  |
| `previous` |  |

### InstanceHealthCheckResult

- Kind: structure
- An object representing the result of a container instance health status check.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [InstanceHealthCheckType](shapes-2.md#instancehealthchecktype) | no |  | The type of container instance health status that was verified. |
| `status` | [InstanceHealthCheckState](shapes-2.md#instancehealthcheckstate) | no |  | The container instance health status. |
| `statusReason` | string | no |  | The reason for the container instance health status. |
| `lastUpdated` | timestamp | no |  | The Unix timestamp for when the container instance health status was last updated. |
| `lastStatusChange` | timestamp | no |  | The Unix timestamp for when the container instance health status last changed. |

### InstanceHealthCheckState

- Kind: enum

| Value | Description |
|---|---|
| `OK` |  |
| `IMPAIRED` |  |
| `INSUFFICIENT_DATA` |  |
| `INITIALIZING` |  |

### InstanceHealthCheckType

- Kind: enum

| Value | Description |
|---|---|
| `CONTAINER_RUNTIME` |  |
| `ACCELERATED_COMPUTE` |  |
| `DAEMON` |  |
| `AGENT_CONNECTIVITY` |  |

### InvalidParameterException

- Kind: structure (error, client)
- The specified parameter isn't valid. Review the available parameters for the API request.<br>For more information about service event errors, see [Amazon ECS service event messages](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/service-event-messages-list.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Message that describes the cause of the exception. |

### IpcMode

- Kind: enum

| Value | Description |
|---|---|
| `host` |  |
| `task` |  |
| `none` |  |

### IsolationMode

- Kind: enum
- The isolation mode determines how a task is isolated from other tasks on the same Amazon EC2 instance.

| Value | Description |
|---|---|
| `SHARED` | The task shares the underlying Amazon EC2 instance with other tasks. This is the default isolation mode. |
| `ISOLATED_SANDBOX` | The task runs in its own [Nitro Sandbox](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/amazon-ec2-nitro-sandboxes.html), which is a lightweight virtual machine that is isolated by the Amazon Web Services Nitro System. Each task's sandbox is isolated from every other task's sandbox on the same Amazon EC2 instance. For more information, see [Isolated and confidential tasks](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/isolated-confidential-tasks.html) in Amazon Elastic Container Service Developer Guide. |
| `CONFIDENTIAL_SANDBOX` | The task runs in its own [Nitro Sandbox](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/amazon-ec2-nitro-sandboxes.html), which is a lightweight virtual machine that is isolated by the Amazon Web Services Nitro System, with cryptographic attestation. The host can't access the sandbox's memory or storage. For more information, see [Isolated and confidential tasks](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/isolated-confidential-tasks.html) in Amazon Elastic Container Service Developer Guide. |

### KernelCapabilities

- Kind: structure
- The Linux capabilities to add or remove from the default Docker configuration for a container defined in the task definition. For more detailed information about these Linux capabilities, see the [capabilities(7)](http://man7.org/linux/man-pages/man7/capabilities.7.html) Linux manual page.<br>The following describes how Docker processes the Linux capabilities specified in the `add` and `drop` request parameters. For information about the latest behavior, see [Docker Compose: order of cap_drop and cap_add](https://forums.docker.com/t/docker-compose-order-of-cap-drop-and-cap-add/97136/1) in the Docker Community Forum.<br>- When the container is a privleged container, the container capabilities are all of the default Docker capabilities. The capabilities specified in the `add` request parameter, and the `drop` request parameter are ignored.<br>- When the `add` request parameter is set to ALL, the container capabilities are all of the default Docker capabilities, excluding those specified in the `drop` request parameter.<br>- When the `drop` request parameter is set to ALL, the container capabilities are the capabilities specified in the `add` request parameter.<br>- When the `add` request parameter and the `drop` request parameter are both empty, the capabilities the container capabilities are all of the default Docker capabilities.<br>- The default is to first drop the capabilities specified in the `drop` request parameter, and then add the capabilities specified in the `add` request parameter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `add` | list<string> | no |  | The Linux capabilities for the container that have been added to the default configuration provided by Docker. This parameter maps to `CapAdd` in the docker container create command and the `--cap-add` option to docker run.<br>Note:<br>Tasks launched on Fargate only support adding the `SYS_PTRACE` kernel capability.<br>Valid values: `"ALL" \| "AUDIT_CONTROL" \| "AUDIT_WRITE" \| "BLOCK_SUSPEND" \| "CHOWN" \| "DAC_OVERRIDE" \| "DAC_READ_SEARCH" \| "FOWNER" \| "FSETID" \| "IPC_LOCK" \| "IPC_OWNER" \| "KILL" \| "LEASE" \| "LINUX_IMMUTABLE" \| "MAC_ADMIN" \| "MAC_OVERRIDE" \| "MKNOD" \| "NET_ADMIN" \| "NET_BIND_SERVICE" \| "NET_BROADCAST" \| "NET_RAW" \| "SETFCAP" \| "SETGID" \| "SETPCAP" \| "SETUID" \| "SYS_ADMIN" \| "SYS_BOOT" \| "SYS_CHROOT" \| "SYS_MODULE" \| "SYS_NICE" \| "SYS_PACCT" \| "SYS_PTRACE" \| "SYS_RAWIO" \| "SYS_RESOURCE" \| "SYS_TIME" \| "SYS_TTY_CONFIG" \| "SYSLOG" \| "WAKE_ALARM"` |
| `drop` | list<string> | no |  | The Linux capabilities for the container that have been removed from the default configuration provided by Docker. This parameter maps to `CapDrop` in the docker container create command and the `--cap-drop` option to docker run.<br>Valid values: `"ALL" \| "AUDIT_CONTROL" \| "AUDIT_WRITE" \| "BLOCK_SUSPEND" \| "CHOWN" \| "DAC_OVERRIDE" \| "DAC_READ_SEARCH" \| "FOWNER" \| "FSETID" \| "IPC_LOCK" \| "IPC_OWNER" \| "KILL" \| "LEASE" \| "LINUX_IMMUTABLE" \| "MAC_ADMIN" \| "MAC_OVERRIDE" \| "MKNOD" \| "NET_ADMIN" \| "NET_BIND_SERVICE" \| "NET_BROADCAST" \| "NET_RAW" \| "SETFCAP" \| "SETGID" \| "SETPCAP" \| "SETUID" \| "SYS_ADMIN" \| "SYS_BOOT" \| "SYS_CHROOT" \| "SYS_MODULE" \| "SYS_NICE" \| "SYS_PACCT" \| "SYS_PTRACE" \| "SYS_RAWIO" \| "SYS_RESOURCE" \| "SYS_TIME" \| "SYS_TTY_CONFIG" \| "SYSLOG" \| "WAKE_ALARM"` |

### KeyValuePair

- Kind: structure
- A key-value pair object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no |  | The name of the key-value pair. For environment variables, this is the name of the environment variable. |
| `value` | string | no |  | The value of the key-value pair. For environment variables, this is the value of the environment variable. |

### LaunchType

- Kind: enum

| Value | Description |
|---|---|
| `EC2` |  |
| `FARGATE` |  |
| `EXTERNAL` |  |
| `MANAGED_INSTANCES` |  |

### LimitExceededException

- Kind: structure (error, client)
- The limit for the resource was exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Message that describes the cause of the exception. |

### LinearConfiguration

- Kind: structure
- Configuration for linear deployment strategy that shifts production traffic in equal percentage increments with configurable wait times between each step until 100% of traffic is shifted to the new service revision. This is only valid when you run `CreateService` or `UpdateService` with `deploymentController` set to `ECS` and a `deploymentConfiguration` with a strategy set to `LINEAR`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `stepPercent` | double | no |  | The percentage of production traffic to shift in each step during a linear deployment. Valid values are multiples of 0.1 from 3.0 to 100.0. The default value is 10.0. |
| `stepBakeTimeInMinutes` | integer | no |  | The amount of time in minutes to wait between each traffic shifting step during a linear deployment. Valid values are 0 to 1440 minutes (24 hours). The default value is 6. This bake time is not applied after reaching 100 percent traffic. |

### LoadBalancer

- Kind: structure
- The load balancer configuration to use with a service or task set.<br>When you add, update, or remove a load balancer configuration, Amazon ECS starts a new deployment with the updated Elastic Load Balancing configuration. This causes tasks to register to and deregister from load balancers.<br>We recommend that you verify this on a test environment before you update the Elastic Load Balancing configuration.<br>A service-linked role is required for services that use multiple target groups. For more information, see [Using service-linked roles](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/using-service-linked-roles.html) in the Amazon Elastic Container Service Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `targetGroupArn` | string | no |  | The full Amazon Resource Name (ARN) of the Elastic Load Balancing target group or groups associated with a service or task set.<br>A target group ARN is only specified when using an Application Load Balancer or Network Load Balancer.<br>For services using the `ECS` deployment controller, you can specify one or multiple target groups. For more information, see [Registering multiple target groups with a service](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/register-multiple-targetgroups.html) in the Amazon Elastic Container Service Developer Guide.<br>For services using the `CODE_DEPLOY` deployment controller, you're required to define two target groups for the load balancer. For more information, see [Blue/green deployment with CodeDeploy](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/deployment-type-bluegreen.html) in the Amazon Elastic Container Service Developer Guide.<br>Important:<br>If your service's task definition uses the `awsvpc` network mode, you must choose `ip` as the target type, not `instance`. Do this when creating your target groups because tasks that use the `awsvpc` network mode are associated with an elastic network interface, not an Amazon EC2 instance. This network mode is required for the Fargate launch type. |
| `loadBalancerName` | string | no |  | The name of the load balancer to associate with the Amazon ECS service or task set.<br>If you are using an Application Load Balancer or a Network Load Balancer the load balancer name parameter should be omitted. |
| `containerName` | string | no |  | The name of the container (as it appears in a container definition) to associate with the load balancer.<br>You need to specify the container name when configuring the target group for an Amazon ECS load balancer. |
| `containerPort` | integer | no |  | The port on the container to associate with the load balancer. This port must correspond to a `containerPort` in the task definition the tasks in the service are using. For tasks that use the EC2 launch type, the container instance they're launched on must allow ingress traffic on the `hostPort` of the port mapping. |
| `advancedConfiguration` | [AdvancedConfiguration](shapes-1.md#advancedconfiguration) | no |  | The advanced settings for the load balancer used in blue/green deployments. Specify the alternate target group, listener rules, and IAM role required for traffic shifting during blue/green deployments. |

### LocalStorage

- Kind: enum

| Value | Description |
|---|---|
| `included` |  |
| `required` |  |
| `excluded` |  |

### LocalStorageType

- Kind: enum

| Value | Description |
|---|---|
| `hdd` |  |
| `ssd` |  |

### LogDriver

- Kind: enum

| Value | Description |
|---|---|
| `json-file` |  |
| `syslog` |  |
| `journald` |  |
| `gelf` |  |
| `fluentd` |  |
| `awslogs` |  |
| `splunk` |  |
| `awsfirelens` |  |

### LogDriverVolumeConfiguration

- Kind: structure
- The configuration for a log driver volume in a daemon task definition. The volume contains the log files for each container on the container instance that uses the specified log driver in its `logConfiguration`. Containers that use a different log driver don't write log files to the volume.<br>For the `json-file` log driver, the volume has one directory for each container, named with the container ID. Each directory contains the container's log file, `<container-id>-json.log`, and any rotated log files. After a container stops and Amazon ECS removes it, Amazon ECS deletes the container's directory. Read the log files before the container is removed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `driver` | [LogDriver](shapes-2.md#logdriver) | yes |  | The log driver whose log files the volume contains. The only supported value is `json-file`. |

### ManagedAgent

- Kind: structure
- Details about the managed agent status for the container.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `lastStartedAt` | timestamp | no |  | The Unix timestamp for the time when the managed agent was last started. |
| `name` | [ManagedAgentName](shapes-2.md#managedagentname) | no |  | The name of the managed agent. When the execute command feature is turned on, the managed agent name is `ExecuteCommandAgent`. |
| `reason` | string | no |  | The reason for why the managed agent is in the state it is in. |
| `lastStatus` | string | no |  | The last known status of the managed agent. |

### ManagedAgentName

- Kind: enum

| Value | Description |
|---|---|
| `ExecuteCommandAgent` |  |

### ManagedAgentStateChange

- Kind: structure
- An object representing a change in state for a managed agent.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `containerName` | string | yes |  | The name of the container that's associated with the managed agent. |
| `managedAgentName` | [ManagedAgentName](shapes-2.md#managedagentname) | yes |  | The name of the managed agent. |
| `status` | string | yes |  | The status of the managed agent. |
| `reason` | string | no |  | The reason for the status of the managed agent. |

### ManagedApplicationAutoScalingPolicy

- Kind: structure
- The Application Auto Scaling policy created by Amazon ECS when you create an Express service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no |  | The Amazon Resource Name (ARN) of the Application Auto Scaling policy associated with the Express service. |
| `status` | [ManagedResourceStatus](shapes-2.md#managedresourcestatus) | yes |  | The status of Application Auto Scaling policy creation. |
| `statusReason` | string | no |  | Information about why the Application Auto Scaling policy is in the current status. |
| `updatedAt` | timestamp | yes |  | The Unix timestamp for when the Application Auto Scaling policy was last updated. |
| `policyType` | string | yes |  | The type of Application Auto Scaling policy associated with the Express service. Valid values are `TargetTrackingScaling`, `StepScaling`, and `PredictiveScaling`. |
| `targetValue` | double | yes | model default `0` | The target value for the auto scaling metric. |
| `metric` | string | yes |  | The metric used for auto scaling decisions. The available metrics are `ECSServiceAverageCPUUtilization`, `ECSServiceAverageMemoryUtilization`, and `ALBRequestCountPerTarget`. |

### ManagedAutoScaling

- Kind: structure
- The auto scaling configuration created by Amazon ECS for an Express service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `scalableTarget` | [ManagedScalableTarget](shapes-2.md#managedscalabletarget) | no |  | Represents a scalable target. |
| `applicationAutoScalingPolicies` | list<[ManagedApplicationAutoScalingPolicy](shapes-2.md#managedapplicationautoscalingpolicy)> | no |  | The policy used for auto scaling. |

### ManagedCertificate

- Kind: structure
- The ACM certificate associated with the HTTPS domain created for the Express service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no |  | The Amazon Resource Name (ARN) of the ACM certificate. |
| `status` | [ManagedResourceStatus](shapes-2.md#managedresourcestatus) | yes |  | The status of the ACM; certificate. |
| `statusReason` | string | no |  | Information about why the ACM certificate is in the current status. |
| `updatedAt` | timestamp | yes |  | The Unix timestamp for when the ACM certificate was last updated |
| `domainName` | string | yes |  | The fully qualified domain name (FQDN) that is secured with this ACM certificate. |

### ManagedDraining

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### ManagedIngressPath

- Kind: structure
- The entry point into the Express service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accessType` | [AccessType](shapes-1.md#accesstype) | yes |  | The type of access to the endpoint for the Express service. |
| `endpoint` | string | yes |  | The endpoint for access to the Express service. |
| `loadBalancer` | [ManagedLoadBalancer](shapes-2.md#managedloadbalancer) | no |  | The Application Load Balancer associated with the Express service. |
| `loadBalancerSecurityGroups` | list<[ManagedSecurityGroup](shapes-2.md#managedsecuritygroup)> | no |  | The security groups associated with the Application Load Balancer. |
| `certificate` | [ManagedCertificate](shapes-2.md#managedcertificate) | no |  | The ACM certificate for the Express service's domain. |
| `listener` | [ManagedListener](shapes-2.md#managedlistener) | no |  | The listeners associated with the Application Load Balancer. |
| `rule` | [ManagedListenerRule](shapes-2.md#managedlistenerrule) | no |  | The listener rules for the Application Load Balancer. |
| `targetGroups` | list<[ManagedTargetGroup](shapes-2.md#managedtargetgroup)> | no |  | The target groups associated with the Application Load Balancer. |

### ManagedInstancesLocalStorageConfiguration

- Kind: structure
- The local storage configuration for Amazon ECS Managed Instances. This defines how ECS uses and configures instance store volumes available on container instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `useLocalStorage` | boolean | no | model default `false` | Use instance store volumes for data storage when available. EBS volumes are not provisioned for data storage. If the container instance has multiple instance store volumes, a single data volume is created. Consider defining instance store requirements using the `localStorage`, `localStorageTypes` and `totalLocalStorageGB` properties. |

### ManagedInstancesMonitoringOptions

- Kind: enum

| Value | Description |
|---|---|
| `BASIC` |  |
| `DETAILED` |  |

### ManagedInstancesNetworkConfiguration

- Kind: structure
- The network configuration for Amazon ECS Managed Instances. This specifies the VPC subnets and security groups that instances use for network connectivity. Amazon ECS Managed Instances support multiple network modes including `awsvpc` (instances receive ENIs for task isolation), `host` (instances share network namespace with tasks), and `none` (no external network connectivity), ensuring backward compatibility for migrating workloads from Fargate or Amazon EC2.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `subnets` | list<string> | no |  | The list of subnet IDs where Amazon ECS can launch Amazon ECS Managed Instances. Instances are distributed across the specified subnets for high availability. All subnets must be in the same VPC. |
| `securityGroups` | list<string> | no |  | The list of security group IDs to apply to Amazon ECS Managed Instances. These security groups control the network traffic allowed to and from the instances. |

### ManagedInstancesStorageConfiguration

- Kind: structure
- The storage configuration for Amazon ECS Managed Instances. This defines the data volume configuration for the instances.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `storageSizeGiB` | integer | no | range 10.. | The size of the data volume, in GiB. If you don't specify a size, Amazon ECS uses 80 GiB. |
| `volumeType` | string | no |  | The EBS volume type of the data volume. This parameter maps 1:1 with the `VolumeType` parameter of the CreateVolume API. For more information, see [CreateVolume](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_CreateVolume.html) in the Amazon EC2 API Reference and [Amazon EBS volume types](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ebs-volume-types.html) in the Amazon EC2 User Guide.<br>If you don't specify a volume type, Amazon ECS uses `gp3`. |
| `iops` | integer | no | range 1.. | The number of I/O operations per second (IOPS) to provision for the data volume. This parameter maps 1:1 with the `Iops` parameter of the CreateVolume API. The supported range depends on the volume type and size. For more information, see [CreateVolume](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_CreateVolume.html) in the Amazon EC2 API Reference.<br>If you don't specify IOPS, Amazon EC2 uses the default for the volume type. |
| `throughputMiBps` | integer | no | range 1.. | The throughput to provision for the data volume, in MiB/s. This parameter maps 1:1 with the `Throughput` parameter of the CreateVolume API. The supported range depends on the volume type. For more information, see [CreateVolume](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_CreateVolume.html) in the Amazon EC2 API Reference.<br>If you don't specify throughput, Amazon EC2 uses the default for the volume type. |

### ManagedListener

- Kind: structure
- The listeners associated with the Express service's Application Load Balancer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no |  | The Amazon Resource Name (ARN) of the load balancer listener. |
| `status` | [ManagedResourceStatus](shapes-2.md#managedresourcestatus) | yes |  | The status of the load balancer listener. |
| `statusReason` | string | no |  | Informaion about why the load balancer listener is in the current status. |
| `updatedAt` | timestamp | yes |  | The Unix timestamp for when this listener was most recently updated. |

### ManagedListenerRule

- Kind: structure
- The listener rule associated with the Express service's Application Load Balancer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no |  | The Amazon Resource Name (ARN) of the load balancer listener rule. |
| `status` | [ManagedResourceStatus](shapes-2.md#managedresourcestatus) | yes |  | The status of the load balancer listener rule. |
| `statusReason` | string | no |  | Information about why the load balancer listener rule is in the current status. |
| `updatedAt` | timestamp | yes |  | The Unix timestamp for when this listener rule was most recently updated. |

### ManagedLoadBalancer

- Kind: structure
- The Application Load Balancer associated with the Express service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no |  | The Amazon Resource Name (ARN) of the load balancer. |
| `status` | [ManagedResourceStatus](shapes-2.md#managedresourcestatus) | yes |  | The status of the load balancer. |
| `statusReason` | string | no |  | Information about why the load balancer is in the current status. |
| `updatedAt` | timestamp | yes |  | The Unix timestamp for when this load balancer was most recently updated. |
| `scheme` | string | yes |  | The scheme of the load balancer. By default, the scheme of the load balancer is `internet-facing`. |
| `subnetIds` | list<string> | no |  | The IDs of the subnets associated with the load balancer. |
| `securityGroupIds` | list<string> | no |  | The IDs of the security groups associated with the load balancer. |

### ManagedLogGroup

- Kind: structure
- The Cloudwatch Log Group created by Amazon ECS for an Express service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no |  | The Amazon Resource Name (ARN) of the Cloudwatch Log Group associated with the Express service. |
| `status` | [ManagedResourceStatus](shapes-2.md#managedresourcestatus) | yes |  | The status of the Cloudwatch LogGroup. |
| `statusReason` | string | no |  | Information about why the Cloudwatch LogGroup is in the current status. |
| `updatedAt` | timestamp | yes |  | The Unix timestamp for when the Cloudwatch LogGroup was last updated |
| `logGroupName` | string | yes |  | The name of the Cloudwatch Log Group associated with the Express service. |

### ManagedMetricAlarm

- Kind: structure
- The CloudWatch metric alarm associated with the Express service's scaling policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no |  | The Amazon Resource Name (ARN) of the CloudWatch metric alarm. |
| `status` | [ManagedResourceStatus](shapes-2.md#managedresourcestatus) | yes |  | The status of the CloudWatch metric alarm. |
| `statusReason` | string | no |  | Information about why the CloudWatch metric alarm is in the current status. |
| `updatedAt` | timestamp | yes |  | The Unix timestamp for when the CloudWatch metric alarm was last updated. |

### ManagedResourceStatus

- Kind: enum

| Value | Description |
|---|---|
| `PROVISIONING` |  |
| `ACTIVE` |  |
| `DEPROVISIONING` |  |
| `DELETED` |  |
| `FAILED` |  |

### ManagedScalableTarget

- Kind: structure
- Represents a scalable target.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no |  | The ARN of the scalable target. |
| `status` | [ManagedResourceStatus](shapes-2.md#managedresourcestatus) | yes |  | The status of the scalable target. |
| `statusReason` | string | no |  | Information about why the scalable target is in the current status. |
| `updatedAt` | timestamp | yes |  | The Unix timestamp for when the target was most recently updated. |
| `minCapacity` | integer | yes | model default `0` | The minimum value to scale to in response to a scale-in activity. |
| `maxCapacity` | integer | yes | model default `0` | The maximum value to scale to in response to a scale-out activity. |

### ManagedScaling

- Kind: structure
- The managed scaling settings for the Auto Scaling group capacity provider.<br>When managed scaling is turned on, Amazon ECS manages the scale-in and scale-out actions of the Auto Scaling group. Amazon ECS manages a target tracking scaling policy using an Amazon ECS managed CloudWatch metric with the specified `targetCapacity` value as the target value for the metric. For more information, see [Using managed scaling](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/asg-capacity-providers.html#asg-capacity-providers-managed-scaling) in the Amazon Elastic Container Service Developer Guide.<br>If managed scaling is off, the user must manage the scaling of the Auto Scaling group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | [ManagedScalingStatus](shapes-2.md#managedscalingstatus) | no |  | Determines whether to use managed scaling for the capacity provider. |
| `targetCapacity` | integer | no | range 1..100 | The target capacity utilization as a percentage for the capacity provider. The specified value must be greater than `0` and less than or equal to `100`. For example, if you want the capacity provider to maintain 10% spare capacity, then that means the utilization is 90%, so use a `targetCapacity` of `90`. The default value of `100` percent results in the Amazon EC2 instances in your Auto Scaling group being completely used. |
| `minimumScalingStepSize` | integer | no | range 1..10000 | The minimum number of Amazon EC2 instances that Amazon ECS will scale out at one time. The scale in process is not affected by this parameter If this parameter is omitted, the default value of `1` is used.<br>When additional capacity is required, Amazon ECS will scale up the minimum scaling step size even if the actual demand is less than the minimum scaling step size. |
| `maximumScalingStepSize` | integer | no | range 1..10000 | The maximum number of Amazon EC2 instances that Amazon ECS will scale out at one time. If this parameter is omitted, the default value of `10000` is used. |
| `instanceWarmupPeriod` | integer | no | range 0..10000 | The period of time, in seconds, after a newly launched Amazon EC2 instance can contribute to CloudWatch metrics for Auto Scaling group. If this parameter is omitted, the default value of `300` seconds is used. |

### ManagedScalingStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### ManagedSecurityGroup

- Kind: structure
- A security group associated with the Express service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no |  | The ARN of the security group. |
| `status` | [ManagedResourceStatus](shapes-2.md#managedresourcestatus) | yes |  | The status of the security group. |
| `statusReason` | string | no |  | Information about why the security group is in the current status. |
| `updatedAt` | timestamp | yes |  | The Unix timestamp for when the security group was last updated. |

### ManagedStorageConfiguration

- Kind: structure
- The managed storage configuration for the cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `kmsKeyId` | string | no |  | Specify a Key Management Service key ID to encrypt Amazon ECS managed storage.<br>When you specify a `kmsKeyId`, Amazon ECS uses the key to encrypt data volumes managed by Amazon ECS that are attached to tasks in the cluster. The following data volumes are managed by Amazon ECS: Amazon EBS. For more information about encryption of Amazon EBS volumes attached to Amazon ECS tasks, see [Encrypt data stored in Amazon EBS volumes for Amazon ECS](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ebs-kms-encryption.html) in the Amazon Elastic Container Service Developer Guide.<br>The key must be a single Region key. |
| `fargateEphemeralStorageKmsKeyId` | string | no |  | Specify the Key Management Service key ID for Fargate ephemeral storage.<br>When you specify a `fargateEphemeralStorageKmsKeyId`, Amazon Web Services Fargate uses the key to encrypt data at rest in ephemeral storage. For more information about Fargate ephemeral storage encryption, see [Customer managed keys for Amazon Web Services Fargate ephemeral storage for Amazon ECS](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/fargate-storage-encryption.html) in the Amazon Elastic Container Service Developer Guide.<br>The key must be a single Region key. |

### ManagedTargetGroup

- Kind: structure
- The target group associated with the Express service's Application Load Balancer. For more information about load balancer target groups, see [CreateTargetGroup](https://docs.aws.amazon.com/elasticloadbalancing/latest/APIReference/API_CreateTargetGroup.html) in the Elastic Load Balancing API Reference

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no |  | The Amazon Resource Name (ARN) of the target group. |
| `status` | [ManagedResourceStatus](shapes-2.md#managedresourcestatus) | yes |  | The status of the target group. |
| `statusReason` | string | no |  | Information about why the target group is in the current status. |
| `updatedAt` | timestamp | yes |  | The Unix timestamp for when the target group was last updated. |
| `healthCheckPath` | string | yes |  | The destination for health checks on the targets. |
| `healthCheckPort` | integer | yes | model default `0` | The port the load balancer uses when performing health checks on targets. |
| `port` | integer | yes | model default `0` | The port on which the targets receive traffic. |

### ManagedTerminationProtection

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### MemoryGiBPerVCpuRequest

- Kind: structure
- The minimum and maximum amount of memory per vCPU in gibibytes (GiB). This helps ensure that instance types have the appropriate memory-to-CPU ratio for your workloads.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `min` | double | no |  | The minimum amount of memory per vCPU in GiB. Instance types with a lower memory-to-vCPU ratio are excluded from selection. |
| `max` | double | no |  | The maximum amount of memory per vCPU in GiB. Instance types with a higher memory-to-vCPU ratio are excluded from selection. |

### MemoryMiBRequest

- Kind: structure
- The minimum and maximum amount of memory in mebibytes (MiB) for instance type selection. This ensures that selected instance types have adequate memory for your workloads.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `min` | integer | yes |  | The minimum amount of memory in MiB. Instance types with less memory than this value are excluded from selection. |
| `max` | integer | no |  | The maximum amount of memory in MiB. Instance types with more memory than this value are excluded from selection. |

### MetricConfiguration

- Kind: structure
- The configuration for a specific set of metrics to collect for a service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `metricNames` | list<string> | yes | length 1..5 | The list of metric names to configure. The supported metric names are `CPUUtilization` and `MemoryUtilization`. |
| `resolutionSeconds` | integer | yes | range 20..60 | The resolution, in seconds, at which to collect the metrics. The valid values are `20` and `60`. |

### MissingVersionException

- Kind: structure (error, client)
- Amazon ECS can't determine the current version of the Amazon ECS container agent on the container instance and doesn't have enough information to proceed with an update. This could be because the agent running on the container instance is a previous or custom version that doesn't use our version information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Message that describes the cause of the exception. |

### MonitoringConfiguration

- Kind: structure
- The optional monitoring configuration for a service, which defines the resolution for the service-level `CPUUtilization` and `MemoryUtilization` Amazon CloudWatch metrics. When not specified, Amazon ECS uses the default resolution of `60` seconds.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `metricConfigurations` | list<[MetricConfiguration](shapes-2.md#metricconfiguration)> | no | length 0..5 | The list of metric configurations for the service monitoring. |

### MountPoint

- Kind: structure
- The details for a volume mount point that's used in a container definition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sourceVolume` | string | no |  | The name of the volume to mount. Must be a volume name referenced in the `name` parameter of task definition `volume`. |
| `containerPath` | string | no |  | The path on the container to mount the host volume at. |
| `readOnly` | boolean | no |  | If this value is `true`, the container has read-only access to the volume. If this value is `false`, then the container can write to the volume. The default value is `false`. |

### NamespaceNotFoundException

- Kind: structure (error, client)
- The specified namespace wasn't found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Message that describes the cause of the exception. |

### NetworkBandwidthGbpsRequest

- Kind: structure
- The minimum and maximum network bandwidth in gigabits per second (Gbps) for instance type selection. This is important for network-intensive workloads.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `min` | double | no |  | The minimum network bandwidth in Gbps. Instance types with lower network bandwidth are excluded from selection. |
| `max` | double | no |  | The maximum network bandwidth in Gbps. Instance types with higher network bandwidth are excluded from selection. |

### NetworkConfiguration

- Kind: structure
- The network configuration for a task or service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `awsvpcConfiguration` | [AwsVpcConfiguration](shapes-1.md#awsvpcconfiguration) | no |  | The VPC subnets and security groups that are associated with a task.<br>Note:<br>All specified subnets and security groups must be from the same VPC. |

### NetworkInterface

- Kind: structure
- An object representing the elastic network interface for tasks that use the `awsvpc` network mode.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `attachmentId` | string | no |  | The attachment ID for the network interface. |
| `privateIpv4Address` | string | no |  | The private IPv4 address for the network interface. |
| `ipv6Address` | string | no |  | The private IPv6 address for the network interface. |

### NetworkInterfaceCountRequest

- Kind: structure
- The minimum and maximum number of network interfaces for instance type selection. This is useful for workloads that require multiple network interfaces.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `min` | integer | no |  | The minimum number of network interfaces. Instance types that support fewer network interfaces are excluded from selection. |
| `max` | integer | no |  | The maximum number of network interfaces. Instance types that support more network interfaces are excluded from selection. |

### NetworkMode

- Kind: enum

| Value | Description |
|---|---|
| `bridge` |  |
| `host` |  |
| `awsvpc` |  |
| `none` |  |

### NoUpdateAvailableException

- Kind: structure (error, client)
- There's no update available for this Amazon ECS container agent. This might be because the agent is already running the latest version or because it's so old that there's no update path to the current version.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Message that describes the cause of the exception. |

### NvidiaMpsAllocation

- Kind: structure
- The GPU memory and compute limits for a container that shares a GPU by using NVIDIA Multi-Process Service (MPS). Amazon ECS assigns the container a single GPU that has enough memory available. Other containers that use MPS can share the same GPU.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `memory` | integer | yes | range 1.. | The amount of GPU memory, in MiB, to allocate to the container. Amazon ECS assigns the container a GPU that has at least the specified amount of memory available, and sets the `CUDA_MPS_PINNED_DEVICE_MEM_LIMIT` environment variable in the container to limit its memory to this amount. The memory must be available on a single GPU. If more than one container in a task uses `nvidiaMps`, Amazon ECS assigns them the same GPU, which must have enough memory available for all of them. |
| `maxComputePercent` | integer | no | range 1..100 | The maximum percentage of the GPU's compute capacity that the container can use. Amazon ECS sets the `CUDA_MPS_ACTIVE_THREAD_PERCENTAGE` environment variable in the container to this value. This value is a limit, not a reservation.<br>If you don't specify this parameter, Amazon ECS doesn't set `CUDA_MPS_ACTIVE_THREAD_PERCENTAGE`, and the active thread percentage of the MPS server on the container instance applies. By default, this is 100 percent. |

### OSFamily

- Kind: enum

| Value | Description |
|---|---|
| `WINDOWS_SERVER_2019_FULL` |  |
| `WINDOWS_SERVER_2019_CORE` |  |
| `WINDOWS_SERVER_2016_FULL` |  |
| `WINDOWS_SERVER_2004_CORE` |  |
| `WINDOWS_SERVER_2022_CORE` |  |
| `WINDOWS_SERVER_2022_FULL` |  |
| `WINDOWS_SERVER_2025_CORE` |  |
| `WINDOWS_SERVER_2025_FULL` |  |
| `WINDOWS_SERVER_20H2_CORE` |  |
| `LINUX` |  |

### PidMode

- Kind: enum

| Value | Description |
|---|---|
| `host` |  |
| `task` |  |

### PlacementConstraint

- Kind: structure
- An object representing a constraint on task placement. For more information, see [Task placement constraints](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/task-placement-constraints.html) in the Amazon Elastic Container Service Developer Guide.<br>Note:<br>If you're using the Fargate launch type, task placement constraints aren't supported.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [PlacementConstraintType](shapes-2.md#placementconstrainttype) | no |  | The type of constraint. Use `distinctInstance` to ensure that each task in a particular group is running on a different container instance. Use `memberOf` to restrict the selection to a group of valid candidates. |
| `expression` | string | no |  | A cluster query language expression to apply to the constraint. The expression can have a maximum length of 2000 characters. You can't specify an expression if the constraint type is `distinctInstance`. For more information, see [Cluster query language](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/cluster-query-language.html) in the Amazon Elastic Container Service Developer Guide. |

### PlacementConstraintType

- Kind: enum

| Value | Description |
|---|---|
| `distinctInstance` |  |
| `memberOf` |  |

### PlacementStrategy

- Kind: structure
- The task placement strategy for a task or service. For more information, see [Task placement strategies](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/task-placement-strategies.html) in the Amazon Elastic Container Service Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [PlacementStrategyType](shapes-2.md#placementstrategytype) | no |  | The type of placement strategy. The `random` placement strategy randomly places tasks on available candidates. The `spread` placement strategy spreads placement across available candidates evenly based on the `field` parameter. The `binpack` strategy places tasks on available candidates that have the least available amount of the resource that's specified with the `field` parameter. For example, if you binpack on memory, a task is placed on the instance with the least amount of remaining memory but still enough to run the task. |
| `field` | string | no |  | The field to apply the placement strategy against. For the `spread` placement strategy, valid values are `instanceId` (or `host`, which has the same effect), or any platform or custom attribute that's applied to a container instance, such as `attribute:ecs.availability-zone`. For the `binpack` placement strategy, valid values are `cpu` and `memory`. For the `random` placement strategy, this field is not used. |

### PlacementStrategyType

- Kind: enum

| Value | Description |
|---|---|
| `random` |  |
| `spread` |  |
| `binpack` |  |

### PlatformDevice

- Kind: structure
- The devices that are available on the container instance. The supported device types are GPUs and Neuron devices.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes |  | The ID for the GPU or Neuron device on the container instance. For GPUs, the available GPU IDs can also be obtained on the container instance in the `/var/lib/ecs/gpu/nvidia_gpu_info.json` file. For Neuron devices, the ID corresponds to the device index (for example, `0` for `/dev/neuron0`). |
| `type` | [PlatformDeviceType](shapes-2.md#platformdevicetype) | yes |  | The type of device that's available on the container instance. The supported values are `GPU` and `NEURON_DEVICE`. |

### PlatformDeviceType

- Kind: enum

| Value | Description |
|---|---|
| `GPU` |  |
| `NEURON_DEVICE` |  |

### PlatformTaskDefinitionIncompatibilityException

- Kind: structure (error, client)
- The specified platform version doesn't satisfy the required capabilities of the task definition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Message that describes the cause of the exception. |

### PlatformUnknownException

- Kind: structure (error, client)
- The specified platform version doesn't exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Message that describes the cause of the exception. |

### PropagateGatewayTags

- Kind: enum
- Specifies whether the tags on a gateway are propagated to the infrastructure that the gateway manages.

| Value | Description |
|---|---|
| `NONE` | Tags aren't propagated to managed infrastructure. |
| `GATEWAY` | Tags on the gateway are propagated to the infrastructure that the gateway manages. |

### PropagateMITags

- Kind: enum

| Value | Description |
|---|---|
| `CAPACITY_PROVIDER` |  |
| `NONE` |  |

### PropagateTags

- Kind: enum

| Value | Description |
|---|---|
| `TASK_DEFINITION` |  |
| `SERVICE` |  |
| `NONE` |  |

### ProtectedTask

- Kind: structure
- An object representing the protection status details for a task. You can set the protection status with the [UpdateTaskProtection](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_UpdateTaskProtection.html) API and get the status of tasks with the [GetTaskProtection](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_GetTaskProtection.html) API.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `taskArn` | string | no |  | The task ARN. |
| `protectionEnabled` | boolean | no | model default `false` | The protection status of the task. If scale-in protection is on for a task, the value is `true`. Otherwise, it is `false`. |
| `expirationDate` | timestamp | no |  | The epoch time when protection for the task will expire. |

### ProxyConfiguration

- Kind: structure
- The configuration details for the App Mesh proxy.<br>For tasks that use the EC2 launch type, the container instances require at least version 1.26.0 of the container agent and at least version 1.26.0-1 of the `ecs-init` package to use a proxy configuration. If your container instances are launched from the Amazon ECS optimized AMI version `20190301` or later, then they contain the required versions of the container agent and `ecs-init`. For more information, see [Amazon ECS-optimized Linux AMI](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ecs-optimized_AMI.html)

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [ProxyConfigurationType](shapes-2.md#proxyconfigurationtype) | no |  | The proxy type. The only supported value is `APPMESH`. |
| `containerName` | string | yes |  | The name of the container that will serve as the App Mesh proxy. |
| `properties` | list<[KeyValuePair](shapes-2.md#keyvaluepair)> | no |  | The set of network configuration parameters to provide the Container Network Interface (CNI) plugin, specified as key-value pairs.<br>- `IgnoredUID` - (Required) The user ID (UID) of the proxy container as defined by the `user` parameter in a container definition. This is used to ensure the proxy ignores its own traffic. If `IgnoredGID` is specified, this field can be empty.<br>- `IgnoredGID` - (Required) The group ID (GID) of the proxy container as defined by the `user` parameter in a container definition. This is used to ensure the proxy ignores its own traffic. If `IgnoredUID` is specified, this field can be empty.<br>- `AppPorts` - (Required) The list of ports that the application uses. Network traffic to these ports is forwarded to the `ProxyIngressPort` and `ProxyEgressPort`.<br>- `ProxyIngressPort` - (Required) Specifies the port that incoming traffic to the `AppPorts` is directed to.<br>- `ProxyEgressPort` - (Required) Specifies the port that outgoing traffic from the `AppPorts` is directed to.<br>- `EgressIgnoredPorts` - (Required) The egress traffic going to the specified ports is ignored and not redirected to the `ProxyEgressPort`. It can be an empty list.<br>- `EgressIgnoredIPs` - (Required) The egress traffic going to the specified IP addresses is ignored and not redirected to the `ProxyEgressPort`. It can be an empty list. |

### ProxyConfigurationType

- Kind: enum

| Value | Description |
|---|---|
| `APPMESH` |  |

### RepositoryCredentials

- Kind: structure
- The repository credentials for private registry authentication.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `credentialsParameter` | string | yes |  | The Amazon Resource Name (ARN) of the secret containing the private repository credentials.<br>Note:<br>When you use the Amazon ECS API, CLI, or Amazon Web Services SDK, if the secret exists in the same Region as the task that you're launching then you can use either the full ARN or the name of the secret. When you use the Amazon Web Services Management Console, you must specify the full ARN of the secret. |

### Resource

- Kind: structure
- Describes the resources available for a container instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no |  | The name of the resource, such as `CPU`, `MEMORY`, `PORTS`, `PORTS_UDP`, or a user-defined resource. |
| `type` | string | no |  | The type of the resource. Valid values: `INTEGER`, `DOUBLE`, `LONG`, or `STRINGSET`. |
| `doubleValue` | double | no | model default `0` | When the `doubleValue` type is set, the value of the resource must be a double precision floating-point type. |
| `longValue` | long | no | model default `0` | When the `longValue` type is set, the value of the resource must be an extended precision floating-point type. |
| `integerValue` | integer | no | model default `0` | When the `integerValue` type is set, the value of the resource must be an integer. |
| `stringSetValue` | list<string> | no |  | When the `stringSetValue` type is set, the value of the resource must be a string type. |

### ResourceInUseException

- Kind: structure (error, client)
- The specified resource is in-use and can't be removed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Message that describes the cause of the exception. |

### ResourceManagementType

- Kind: enum

| Value | Description |
|---|---|
| `CUSTOMER` |  |
| `ECS` |  |

### ResourceNotFoundException

- Kind: structure (error, client)
- The specified resource wasn't found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Message that describes the cause of the exception. |

### ResourceType

- Kind: enum

| Value | Description |
|---|---|
| `GPU` |  |
| `InferenceAccelerator` |  |
| `NeuronDevice` |  |

### Rollback

- Kind: structure
- Information about the service deployment rollback.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `reason` | string | no |  | The reason the rollback happened. For example, the circuit breaker initiated the rollback operation. |
| `startedAt` | timestamp | no |  | Time time that the rollback started. The format is yyyy-MM-dd HH:mm:ss.SSSSSS. |
| `serviceRevisionArn` | string | no |  | The ARN of the service revision deployed as part of the rollback. |

### RuntimePlatform

- Kind: structure
- Information about the platform for the Amazon ECS service or task.<br>For more information about `RuntimePlatform`, see [RuntimePlatform](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/task_definition_parameters.html#runtime-platform) in the Amazon Elastic Container Service Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cpuArchitecture` | [CPUArchitecture](shapes-1.md#cpuarchitecture) | no |  | The CPU architecture.<br>You can run your Linux tasks on an ARM-based platform by setting the value to `ARM64`. This option is available for tasks that run on Linux Amazon EC2 instance, Amazon ECS Managed Instances, or Linux containers on Fargate. |
| `operatingSystemFamily` | [OSFamily](shapes-2.md#osfamily) | no |  | The operating system. |

### RuntimePlatformOverride

- Kind: structure
- The runtime platform that Amazon ECS applies to a service revision. This value overrides the runtime platform specified in the task definition. You can't set this value.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cpuArchitecture` | string | no |  | The CPU architecture that tasks in this service revision run on. This value might differ from the architecture declared in the task definition—for example, when Amazon ECS detects an architecture mismatch during an Amazon ECS Express deployment and runs tasks on a different architecture. You can't set this value.<br>Valid values:<br>- `X86_64` - The x86 64-bit architecture.<br>- `ARM64` - The 64-bit ARM architecture. |

### S3FilesVolumeConfiguration

- Kind: structure
- This parameter is specified when you're using an Amazon S3 Files file system for task storage. For more information, see [Amazon S3 Files volumes](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/s3files-volumes.html) in the Amazon Elastic Container Service Developer Guide.<br>Important:<br>Your task definition must include a Task IAM Role. See [IAM role for attaching your file system to Amazon Web Services compute resources](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-prereq-policies.html#s3-files-prereq-iam-compute-role) for required permissions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `fileSystemArn` | string | yes |  | The full ARN of the S3 Files file system to mount. |
| `rootDirectory` | string | no |  | The directory within the Amazon S3 Files file system to mount as the root directory. If this parameter is omitted, the root of the Amazon S3 Files file system will be used. Specifying `/` will have the same effect as omitting this parameter.<br>Important:<br>If a S3 Files access point is specified in the `accessPointArn`, the root directory parameter must either be omitted or set to `/` which will enforce the path set on the S3 Files access point. |
| `transitEncryptionPort` | integer | no |  | The port to use for sending encrypted data between the ECS host and the S3 Files file system. If you do not specify a transit encryption port, it will use the port selection strategy that the Amazon S3 Files mount helper uses. For more information, see [S3 Files mount helper](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-mounting.html). |
| `accessPointArn` | string | no |  | The full ARN of the S3 Files access point to use. If an access point is specified, the root directory value specified in the `S3FilesVolumeConfiguration` must either be omitted or set to `/` which will enforce the path set on the S3 Files access point. For more information, see [Creating S3 Files access points](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-access-points-creating.html). |

### Scale

- Kind: structure
- A floating-point percentage of the desired number of tasks to place and keep running in the task set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `value` | double | no | model default `0` | The value, specified as a percent total of a service's `desiredCount`, to scale the task set. Accepted values are numbers between 0 and 100. |
| `unit` | [ScaleUnit](shapes-2.md#scaleunit) | no |  | The unit of measure for the scale value. |

### ScaleUnit

- Kind: enum

| Value | Description |
|---|---|
| `PERCENT` |  |

### SchedulingStrategy

- Kind: enum

| Value | Description |
|---|---|
| `REPLICA` |  |
| `DAEMON` |  |

### Scope

- Kind: enum

| Value | Description |
|---|---|
| `task` |  |
| `shared` |  |

### Secret

- Kind: structure
- An object representing the secret to expose to your container. Secrets can be exposed to a container in the following ways:<br>- To inject sensitive data into your containers as environment variables, use the `secrets` container definition parameter.<br>- To reference sensitive information in the log configuration of a container, use the `secretOptions` container definition parameter.<br>For more information, see [Specifying sensitive data](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/specifying-sensitive-data.html) in the Amazon Elastic Container Service Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | The name of the secret. |
| `valueFrom` | string | yes |  | The secret to expose to the container. The supported values are either the full ARN of the Secrets Manager secret or the full ARN of the parameter in the SSM Parameter Store.<br>For information about the require Identity and Access Management permissions, see [Required IAM permissions for Amazon ECS secrets](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/specifying-sensitive-data-secrets.html#secrets-iam) (for Secrets Manager) or [Required IAM permissions for Amazon ECS secrets](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/specifying-sensitive-data-parameters.html) (for Systems Manager Parameter store) in the Amazon Elastic Container Service Developer Guide.<br>Note:<br>If the SSM Parameter Store parameter exists in the same Region as the task you're launching, then you can use either the full ARN or name of the parameter. If the parameter exists in a different Region, then the full ARN must be specified. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/ecs/service/2014-11-13/ecs-2014-11-13.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).
- Deprecated: the data type `InferenceAccelerator` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This feature is no longer available.", since "2023-04-15").
- Deprecated: the data type `InferenceAcceleratorOverride` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This feature is no longer available.", since "2023-04-15").
- Corrected from the official docs: the model documentation of `DockerVolumeConfiguration.driver` says "... the `xxdriver` option to docker volume create."; `docker volume create` has no option `xxdriver`; the option is `--driver`; the Amazon ECS API Reference page of `DockerVolumeConfiguration` (https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_DockerVolumeConfiguration.html, retrieved 2026-12-14) repeats the model text. The Docker documentation (docker volume create, Options) (https://docs.docker.com/reference/cli/docker/volume/create/, retrieved 2026-12-14) states "| `-d`, `--driver` | `local` |  Specify volume driver name |". The table shows the corrected text "The Docker volume driver to use. The driver value must match the driver name provided by Docker because it is used for task placement. If the driver was installed using the Docker plugin CLI, use `docker plugin ls` to retrieve the driver name from your container instance. If the driver was installed using another method, use Docker plugin discovery to retrieve the driver name. This parameter maps to `Driver` in the docker container create command and the `--driver` option to docker volume create." instead of the model text.
- Corrected from the official docs: the model documentation of `DockerVolumeConfiguration.driverOpts` says "... the `xxopt` option to docker volume create."; `docker volume create` has no option `xxopt`; the option is `--opt`; the Amazon ECS API Reference page of `DockerVolumeConfiguration` (https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_DockerVolumeConfiguration.html, retrieved 2026-12-14) repeats the model text. The Docker documentation (docker volume create, Options) (https://docs.docker.com/reference/cli/docker/volume/create/, retrieved 2026-12-14) states "| `-o`, `--opt` |  |  Set driver specific options |". The table shows the corrected text "A map of Docker driver-specific options passed through. This parameter maps to `DriverOpts` in the docker create-volume command and the `--opt` option to docker volume create." instead of the model text.
- Corrected from the official docs: the model documentation of `DockerVolumeConfiguration.labels` says "... the `xxlabel` option to docker volume create."; `docker volume create` has no option `xxlabel`; the option is `--label`; the Amazon ECS API Reference page of `DockerVolumeConfiguration` (https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_DockerVolumeConfiguration.html, retrieved 2026-12-14) repeats the model text. The Docker documentation (docker volume create, Options) (https://docs.docker.com/reference/cli/docker/volume/create/, retrieved 2026-12-14) states "| `--label` |  |  Set metadata for a volume |". The table shows the corrected text "Custom metadata to add to your Docker volume. This parameter maps to `Labels` in the docker container create command and the `--label` option to docker volume create." instead of the model text.
- Corrected from the official docs: the model documentation of `ManagedApplicationAutoScalingPolicy.metric` says `ALBRequestCOuntPerTarget`; the Application Auto Scaling predefined metric type is `ALBRequestCountPerTarget` (lowercase `o` in `Count`), the value of the enum `MetricType` in the pinned application-auto-scaling model; the Amazon ECS API Reference page of `ManagedApplicationAutoScalingPolicy` (https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_ManagedApplicationAutoScalingPolicy.html, retrieved 2026-12-14) repeats the model text. The Application Auto Scaling API Reference (PredefinedMetricSpecification, `PredefinedMetricType`) (https://docs.aws.amazon.com/autoscaling/application/APIReference/API_PredefinedMetricSpecification.html, retrieved 2026-12-14) states "`ALBRequestCountPerTarget` - This metric type applies only to Spot Fleets and ECS services.". The table shows the corrected text "The metric used for auto scaling decisions. The available metrics are `ECSServiceAverageCPUUtilization`, `ECSServiceAverageMemoryUtilization`, and `ALBRequestCountPerTarget`." instead of the model text.

## Related

- [README](README.md)
