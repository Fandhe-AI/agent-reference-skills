---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/route-53/service/2013-04-01/route-53-2013-04-01.json
---

# Amazon Route 53 data types (route-53) (part 2/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `route-53`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/route-53/service/2013-04-01/route-53-2013-04-01.json#L14129-L14139 (shape `ReusableDelegationSetLimitType`, lines 14129-14139 of the model file, verbatim):

```json
    "com.amazonaws.route53#ReusableDelegationSetLimitType": {
      "type": "enum",
      "members": {
        "MAX_ZONES_BY_REUSABLE_DELEGATION_SET": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "MAX_ZONES_BY_REUSABLE_DELEGATION_SET"
          }
        }
      }
    },
```

## Options / Props

### CloudWatchAlarmConfiguration

- Kind: structure
- A complex type that contains information about the CloudWatch alarm that Amazon Route 53 is monitoring for this health check.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EvaluationPeriods` | integer | yes | range 1.. | For the metric that the CloudWatch alarm is associated with, the number of periods that the metric is compared to the threshold. |
| `Threshold` | double | yes |  | For the metric that the CloudWatch alarm is associated with, the value the metric is compared with. |
| `ComparisonOperator` | [ComparisonOperator](shapes-1.md#comparisonoperator) | yes |  | For the metric that the CloudWatch alarm is associated with, the arithmetic operation that is used for the comparison. |
| `Period` | integer | yes | range 60.. | For the metric that the CloudWatch alarm is associated with, the duration of one evaluation period in seconds. |
| `MetricName` | string | yes | length 1..255 | The name of the CloudWatch metric that the alarm is associated with. |
| `Namespace` | string | yes | length 1..255 | The namespace of the metric that the alarm is associated with. For more information, see [Amazon CloudWatch Namespaces, Dimensions, and Metrics Reference](https://docs.aws.amazon.com/AmazonCloudWatch/latest/DeveloperGuide/CW_Support_For_AWS.html) in the Amazon CloudWatch User Guide. |
| `Statistic` | [Statistic](shapes-2.md#statistic) | yes |  | For the metric that the CloudWatch alarm is associated with, the statistic that is applied to the metric. |
| `Dimensions` | list<[Dimension](shapes-1.md#dimension)> | no | length 0..10 | For the metric that the CloudWatch alarm is associated with, a complex type that contains information about the dimensions for the metric. For information, see [Amazon CloudWatch Namespaces, Dimensions, and Metrics Reference](https://docs.aws.amazon.com/AmazonCloudWatch/latest/DeveloperGuide/CW_Support_For_AWS.html) in the Amazon CloudWatch User Guide. |

### HealthCheck

- Kind: structure
- A complex type that contains information about one health check that is associated with the current Amazon Web Services account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 0..64 | The identifier that Amazon Route 53 assigned to the health check when you created it. When you add or update a resource record set, you use this value to specify which health check to use. The value can be up to 64 characters long. |
| `CallerReference` | string | yes | length 1..64 | A unique string that you specified when you created the health check. |
| `LinkedService` | [LinkedService](shapes-1.md#linkedservice) | no |  | If the health check was created by another service, the service that created the health check. When a health check is created by another service, you can't edit or delete it using Amazon Route 53. |
| `HealthCheckConfig` | [HealthCheckConfig](shapes-1.md#healthcheckconfig) | yes |  | A complex type that contains detailed information about one health check. |
| `HealthCheckVersion` | long | yes | range 1.. | The version of the health check. You can optionally pass this value in a call to `UpdateHealthCheck` to prevent overwriting another change to the health check. |
| `CloudWatchAlarmConfiguration` | [CloudWatchAlarmConfiguration](shapes-2.md#cloudwatchalarmconfiguration) | no |  | A complex type that contains information about the CloudWatch alarm that Amazon Route 53 is monitoring for this health check. |

### HealthCheckObservation

- Kind: structure
- A complex type that contains the last failure reason as reported by one Amazon Route 53 health checker.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Region` | [HealthCheckRegion](shapes-1.md#healthcheckregion) | no | length 1..64 | The region of the Amazon Route 53 health checker that provided the status in `StatusReport`. |
| `IPAddress` | string | no | length 0..45; pattern `^(^((([0-9]\|[1-9][0-9]\|1[0-9]{2}\|2[0-4][0-9]\|25[0-5])\.){3}([0-9]\|[1-9][0-9]\|1[0-9]{2}\|2[0-4][0-9]\|25[0-5]))$\|^(([0-9a-fA-F]{1,4}:){7,7}[0-9a-fA-F]{1,4}\|([0-9a-fA-F]{1,4}:){1,7}:\|([0-9a-fA-F]{1,4}:){1,6}:[0-9a-fA-F]{1,4}\|([0-9a-fA-F]{1,4}:){1,5}(:[0-9a-fA-F]{1,4}){1,2}\|([0-9a-fA-F]{1,4}:){1,4}(:[0-9a-fA-F]{1,4}){1,3}\|([0-9a-fA-F]{1,4}:){1,3}(:[0-9a-fA-F]{1,4}){1,4}\|([0-9a-fA-F]{1,4}:){1,2}(:[0-9a-fA-F]{1,4}){1,5}\|[0-9a-fA-F]{1,4}:((:[0-9a-fA-F]{1,4}){1,6})\|:((:[0-9a-fA-F]{1,4}){1,7}\|:)\|fe80:(:[0-9a-fA-F]{0,4}){0,4}%[0-9a-zA-Z]{1,}\|::(ffff(:0{1,4}){0,1}:){0,1}((25[0-5]\|(2[0-4]\|1{0,1}[0-9]){0,1}[0-9])\.){3,3}(25[0-5]\|(2[0-4]\|1{0,1}[0-9]){0,1}[0-9])\|([0-9a-fA-F]{1,4}:){1,4}:((25[0-5]\|(2[0-4]\|1{0,1}[0-9]){0,1}[0-9])\.){3,3}(25[0-5]\|(2[0-4]\|1{0,1}[0-9]){0,1}[0-9]))$)$` | The IP address of the Amazon Route 53 health checker that provided the failure reason in `StatusReport`. |
| `StatusReport` | [StatusReport](shapes-2.md#statusreport) | no |  | A complex type that contains the last failure reason as reported by one Amazon Route 53 health checker and the time of the failed health check. |

### HealthCheckSource

- Kind: structure
- A complex type that contains information about a health check source: its ID, its status, and the virtual private cloud (VPC), subnets, and security groups from which Route 53 sends health check requests to private endpoints.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HealthCheckSourceId` | string | yes | length 1..64 | The ID of the health check source. Route 53 assigns this ID when it creates the source. |
| `HealthCheckSourceStatus` | [HealthCheckSourceStatus](shapes-1.md#healthchecksourcestatus) | yes |  | The current status of the health check source. The health check source status can have one of the following values:<br>- `CREATE_PENDING` - Route 53 accepted the request to create the source and hasn't started creating it. You can't use the source in a health check until its status is `CREATE_COMPLETED`.<br>- `CREATE_IN_PROGRESS` - Route 53 is creating the source. You can't use the source in a health check until its status is `CREATE_COMPLETED`.<br>- `CREATE_COMPLETED` - The source is ready to use.<br>- `CREATE_FAILED` - Route 53 couldn't create the source. `StatusReasonCode` and `StatusReason` explain why.<br>- `DELETE_PENDING` - Route 53 accepted the request to delete the source and hasn't started deleting it.<br>- `DELETE_IN_PROGRESS` - Route 53 is deleting the source.<br>- `DELETE_COMPLETED` - Route 53 has deleted the source. You can't retrieve a health check source in this status: `GetHealthCheckSource` returns `NoSuchHealthCheckSource`.<br>- `DELETE_FAILED` - Route 53 couldn't delete the source. `StatusReasonCode` and `StatusReason` explain why.<br>If the status is `CREATE_FAILED`, fix the cause that `StatusReasonCode` indicates, and then either retry `CreateHealthCheckSource` with the same `CallerReference` and settings, or delete the source and create a new one. If the status is `DELETE_FAILED`, retry the `DeleteHealthCheckSource` request. |
| `HealthCheckSourceConfig` | [HealthCheckSourceConfig](shapes-2.md#healthchecksourceconfig) | yes |  | The virtual private cloud (VPC), subnets, and security groups for the health check source. |
| `StatusReasonCode` | [HealthCheckSourceStatusReasonCode](shapes-1.md#healthchecksourcestatusreasoncode) | no |  | A code that indicates why the health check source has a status of `CREATE_FAILED` or `DELETE_FAILED`. Route 53 returns this member only when the status is one of those values. The code can have one of the following values:<br>- `INSUFFICIENT_SUBNET_IPS` - One of the specified subnets doesn't have enough free private IP addresses. Check the available IP addresses in each subnet, and delete network interfaces that you don't need.<br>- `EC2_LIMIT_EXCEEDED` - Your account reached an Amazon virtual private cloud (VPC) quota for network interfaces or security groups. Delete network interfaces that you don't need, specify fewer security groups, or request a quota increase.<br>- `INVALID_SUBNET` - One of the specified subnets doesn't exist or isn't valid, or an `AvailabilityZoneId` doesn't match the Availability Zone of its subnet. Check that each subnet ID is correct, that the subnet exists, and that each `AvailabilityZoneId` matches its subnet.<br>- `INVALID_SECURITY_GROUP` - One of the specified security groups doesn't exist or isn't valid. Check that each security group ID is correct and that the security group exists.<br>- `INVALID_CONFIGURATION` - The combination of VPC, subnets, and security groups isn't valid. Check that `VpcId` is correct and exists, that each subnet is in that VPC, and that the security groups for each subnet are in the same VPC as that subnet.<br>- `SLR_MISSING_OR_NOT_ASSUMABLE` - Route 53 couldn't assume its service-linked role in your account. In IAM, check that the service-linked role for Route 53 private endpoint health checks exists and that no deletion task for it is in progress.<br>- `INTERNAL_ERROR` - Route 53 encountered an internal error. Contact Amazon Web Services Support and provide the health check source ID. |
| `StatusReason` | string | no |  | A description of why the health check source has a status of `CREATE_FAILED` or `DELETE_FAILED`, and what you can do about it. The text corresponds to the value of `StatusReasonCode`. Route 53 returns this member only when `StatusReasonCode` is present. |

### HealthCheckSourceConfig

- Kind: structure
- A complex type that contains the virtual private cloud (VPC), subnets, and security groups for a health check source. You can't change these values after you create the source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpcId` | string | yes | length 0..1024 | The ID of the virtual private cloud (VPC) that contains the subnets for the health check source. All subnets in `SubnetConfigurationList` must belong to this VPC. |
| `SubnetConfigurationList` | list<[SubnetConfiguration](shapes-2.md#subnetconfiguration)> | yes | length 2..3 | A complex type that contains two or three `SubnetConfiguration` elements, one in each Availability Zone that Route 53 uses for private endpoint health checks in the Amazon Web Services Region. The Availability Zones must be distinct. Route 53 creates network interfaces in each subnet and sends health check requests from all of them. |

### ResourceTagSet

- Kind: structure
- A complex type containing a resource and its associated tags.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceType` | [TagResourceType](shapes-2.md#tagresourcetype) | no |  | The type of the resource.<br>- The resource type for health checks is `healthcheck`.<br>- The resource type for health check sources is `healthchecksource`.<br>- The resource type for hosted zones is `hostedzone`. |
| `ResourceId` | string | no | length 0..64 | The ID for the specified resource. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no | length 1..10 | The tags associated with the specified resource. |

### ReusableDelegationSetLimit

- Kind: structure
- A complex type that contains the type of limit that you specified in the request and the current value for that limit.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [ReusableDelegationSetLimitType](shapes-2.md#reusabledelegationsetlimittype) | yes |  | The limit that you requested: `MAX_ZONES_BY_REUSABLE_DELEGATION_SET`, the maximum number of hosted zones that you can associate with the specified reusable delegation set. |
| `Value` | long | yes | range 1.. | The current value for the `MAX_ZONES_BY_REUSABLE_DELEGATION_SET` limit. |

### ReusableDelegationSetLimitType

- Kind: enum

| Value | Description |
|---|---|
| `MAX_ZONES_BY_REUSABLE_DELEGATION_SET` |  |

### Statistic

- Kind: enum

| Value | Description |
|---|---|
| `Average` |  |
| `Sum` |  |
| `SampleCount` |  |
| `Maximum` |  |
| `Minimum` |  |

### StatusReport

- Kind: structure
- A complex type that contains the status that one Amazon Route 53 health checker reports and the time of the health check.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | string | no |  | A description of the status of the health check endpoint as reported by one of the Amazon Route 53 health checkers. |
| `CheckedTime` | timestamp | no |  | The date and time that the health checker performed the health check in [ISO 8601 format](https://en.wikipedia.org/wiki/ISO_8601) and Coordinated Universal Time (UTC). For example, the value `2017-03-27T17:48:16.751Z` represents March 27, 2017 at 17:48:16.751 UTC. |

### SubnetConfiguration

- Kind: structure
- A complex type that identifies one subnet for a health check source and the security groups that Route 53 associates with the network interfaces that it creates in that subnet.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubnetId` | string | yes | length 1..64 | The ID of the subnet that Route 53 uses to send health check requests. |
| `AvailabilityZoneId` | string | yes | length 1..64 | The ID of the Availability Zone that contains the subnet, for example `use1-az1`. Specify the Availability Zone ID, not the Availability Zone name. |
| `SecurityGroupIdList` | list<string> | yes | length 1..10 | The IDs of the security groups in the same virtual private cloud (VPC) to associate with the network interfaces that Route 53 creates in this subnet. The security groups must allow outbound traffic to the endpoints that the health checks monitor. |

### Tag

- Kind: structure
- A complex type that contains information about a tag that you want to add or edit for the specified health check or hosted zone.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no | length 0..128 | The value of `Key` depends on the operation that you want to perform:<br>- Add a tag to a health check or hosted zone: `Key` is the name that you want to give the new tag.<br>- Edit a tag: `Key` is the name of the tag that you want to change the `Value` for.<br>- Delete a key: `Key` is the name of the tag you want to remove.<br>- Give a name to a health check: Edit the default `Name` tag. In the Amazon Route 53 console, the list of your health checks includes a Name column that lets you see the name that you've given to each health check. |
| `Value` | string | no | length 0..256 | The value of `Value` depends on the operation that you want to perform:<br>- Add a tag to a health check or hosted zone: `Value` is the value that you want to give the new tag.<br>- Edit a tag: `Value` is the new value that you want to assign the tag. |

### TagResourceType

- Kind: enum

| Value | Description |
|---|---|
| `healthcheck` |  |
| `hostedzone` |  |
| `healthchecksource` |  |

### ThrottlingException

- Kind: structure (error, client, HTTP 400)
- The limit on the number of requests per second was exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### TooManyHealthCheckSources

- Kind: structure (error, client)
- You can't create this health check source because the current account has reached its maximum number of health check sources. The maximum includes every health check source that hasn't reached `DELETE_COMPLETED` status, including a health check source with a status of `CREATE_FAILED`.<br>For information about default limits, see [Limits](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/DNSLimitations.html) in the Amazon Route 53 Developer Guide.<br>For information about how to get the current limit for an account, see [GetAccountLimit](https://docs.aws.amazon.com/Route53/latest/APIReference/API_GetAccountLimit.html). To request a higher limit, [create a case](http://aws.amazon.com/route53-request) with the Amazon Web Services Support Center.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### TooManyHealthChecks

- Kind: structure (error, client)
- This health check can't be created because the current account has reached the limit on the number of active health checks, or because the health check source for a private health check has reached its limit on active health checks. In the second case, specify a different health check source.<br>For information about default limits, see [Limits](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/DNSLimitations.html) in the Amazon Route 53 Developer Guide.<br>For information about how to get the current limit for an account, see [GetAccountLimit](https://docs.aws.amazon.com/Route53/latest/APIReference/API_GetAccountLimit.html). To request a higher limit, [create a case](http://aws.amazon.com/route53-request) with the Amazon Web Services Support Center.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### TooManyHostedZones

- Kind: structure (error, client, HTTP 400)
- This operation can't be completed either because the current account has reached the limit on the number of hosted zones or because you've reached the limit on the number of hosted zones that can be associated with a reusable delegation set.<br>For information about default limits, see [Limits](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/DNSLimitations.html) in the Amazon Route 53 Developer Guide.<br>To get the current limit on hosted zones that can be created by an account, see [GetAccountLimit](https://docs.aws.amazon.com/Route53/latest/APIReference/API_GetAccountLimit.html).<br>To get the current limit on hosted zones that can be associated with a reusable delegation set, see [GetReusableDelegationSetLimit](https://docs.aws.amazon.com/Route53/latest/APIReference/API_GetReusableDelegationSetLimit.html).<br>To request a higher limit, [create a case](http://aws.amazon.com/route53-request) with the Amazon Web Services Support Center.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### TooManyKeySigningKeys

- Kind: structure (error, client)
- You've reached the limit for the number of key-signing keys (KSKs). Remove at least one KSK, and then try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### TooManyTrafficPolicies

- Kind: structure (error, client, HTTP 400)
- This traffic policy can't be created because the current account has reached the limit on the number of traffic policies.<br>For information about default limits, see [Limits](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/DNSLimitations.html) in the Amazon Route 53 Developer Guide.<br>To get the current limit for an account, see [GetAccountLimit](https://docs.aws.amazon.com/Route53/latest/APIReference/API_GetAccountLimit.html).<br>To request a higher limit, [create a case](http://aws.amazon.com/route53-request) with the Amazon Web Services Support Center.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### TooManyTrafficPolicyInstances

- Kind: structure (error, client, HTTP 400)
- This traffic policy instance can't be created because the current account has reached the limit on the number of traffic policy instances.<br>For information about default limits, see [Limits](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/DNSLimitations.html) in the Amazon Route 53 Developer Guide.<br>For information about how to get the current limit for an account, see [GetAccountLimit](https://docs.aws.amazon.com/Route53/latest/APIReference/API_GetAccountLimit.html).<br>To request a higher limit, [create a case](http://aws.amazon.com/route53-request) with the Amazon Web Services Support Center.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### TooManyTrafficPolicyVersionsForCurrentPolicy

- Kind: structure (error, client, HTTP 400)
- This traffic policy version can't be created because you've reached the limit of 1000 on the number of versions that you can create for the current traffic policy.<br>To create more traffic policy versions, you can use [GetTrafficPolicy](https://docs.aws.amazon.com/Route53/latest/APIReference/API_GetTrafficPolicy.html) to get the traffic policy document for a specified traffic policy version, and then use [CreateTrafficPolicy](https://docs.aws.amazon.com/Route53/latest/APIReference/API_CreateTrafficPolicy.html) to create a new traffic policy using the traffic policy document.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### TooManyVPCAssociationAuthorizations

- Kind: structure (error, client, HTTP 400)
- You've created the maximum number of authorizations that can be created for the specified hosted zone. To authorize another VPC to be associated with the hosted zone, submit a `DeleteVPCAssociationAuthorization` request to remove an existing authorization. To get a list of existing authorizations, submit a `ListVPCAssociationAuthorizations` request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### TrafficPolicy

- Kind: structure
- A complex type that contains settings for a traffic policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 1..36 | The ID that Amazon Route 53 assigned to a traffic policy when you created it. |
| `Version` | integer | yes | range 1..1000 | The version number that Amazon Route 53 assigns to a traffic policy. For a new traffic policy, the value of `Version` is always 1. |
| `Name` | string | yes | length 0..512 | The name that you specified when you created the traffic policy. |
| `Type` | [RRType](shapes-1.md#rrtype) | yes |  | The DNS type of the resource record sets that Amazon Route 53 creates when you use a traffic policy to create a traffic policy instance. |
| `Document` | string | yes | length 0..102400 | The definition of a traffic policy in JSON format. You specify the JSON document to use for a new traffic policy in the `CreateTrafficPolicy` request. For more information about the JSON format, see [Traffic Policy Document Format](https://docs.aws.amazon.com/Route53/latest/APIReference/api-policies-traffic-policy-document-format.html). |
| `Comment` | string | no | length 0..1024 | The comment that you specify in the `CreateTrafficPolicy` request, if any. |

### TrafficPolicyAlreadyExists

- Kind: structure (error, client, HTTP 409)
- A traffic policy that has the same value for `Name` already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### TrafficPolicyInUse

- Kind: structure (error, client, HTTP 400)
- One or more traffic policy instances were created by using the specified traffic policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### TrafficPolicyInstance

- Kind: structure
- A complex type that contains settings for the new traffic policy instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 1..36 | The ID that Amazon Route 53 assigned to the new traffic policy instance. |
| `HostedZoneId` | string | yes | length 0..32 | The ID of the hosted zone that Amazon Route 53 created resource record sets in. |
| `Name` | string | yes | length 0..1024 | The DNS name, such as www.example.com, for which Amazon Route 53 responds to queries by using the resource record sets that are associated with this traffic policy instance. |
| `TTL` | long | yes | range 0..2147483647 | The TTL that Amazon Route 53 assigned to all of the resource record sets that it created in the specified hosted zone. |
| `State` | string | yes |  | The value of `State` is one of the following values:<br>Applied<br>Amazon Route 53 has finished creating resource record sets, and changes have propagated to all Route 53 edge locations.<br>Creating<br>Route 53 is creating the resource record sets. Use `GetTrafficPolicyInstance` to confirm that the `CreateTrafficPolicyInstance` request completed successfully.<br>Failed<br>Route 53 wasn't able to create or update the resource record sets. When the value of `State` is `Failed`, see `Message` for an explanation of what caused the request to fail. |
| `Message` | string | yes | length 0..1024 | If `State` is `Failed`, an explanation of the reason for the failure. If `State` is another value, `Message` is empty. |
| `TrafficPolicyId` | string | yes | length 1..36 | The ID of the traffic policy that Amazon Route 53 used to create resource record sets in the specified hosted zone. |
| `TrafficPolicyVersion` | integer | yes | range 1..1000 | The version of the traffic policy that Amazon Route 53 used to create resource record sets in the specified hosted zone. |
| `TrafficPolicyType` | [RRType](shapes-1.md#rrtype) | yes |  | The DNS type that Amazon Route 53 assigned to all of the resource record sets that it created for this traffic policy instance. |

### TrafficPolicyInstanceAlreadyExists

- Kind: structure (error, client, HTTP 409)
- There is already a traffic policy instance with the specified ID.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### TrafficPolicySummary

- Kind: structure
- A complex type that contains information about the latest version of one traffic policy that is associated with the current Amazon Web Services account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 1..36 | The ID that Amazon Route 53 assigned to the traffic policy when you created it. |
| `Name` | string | yes | length 0..512 | The name that you specified for the traffic policy when you created it. |
| `Type` | [RRType](shapes-1.md#rrtype) | yes |  | The DNS type of the resource record sets that Amazon Route 53 creates when you use a traffic policy to create a traffic policy instance. |
| `LatestVersion` | integer | yes | range 1..1000 | The version number of the latest version of the traffic policy. |
| `TrafficPolicyCount` | integer | yes | range 1..1000 | The number of traffic policies that are associated with the current Amazon Web Services account. |

### VPC

- Kind: structure
- (Private hosted zones only) A complex type that contains information about an Amazon VPC.<br>If you associate a private hosted zone with an Amazon VPC when you make a [CreateHostedZone](https://docs.aws.amazon.com/Route53/latest/APIReference/API_CreateHostedZone.html) request, the following parameters are also required.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VPCRegion` | [VPCRegion](shapes-2.md#vpcregion) | no | length 1..64 | (Private hosted zones only) The region that an Amazon VPC was created in. |
| `VPCId` | string | no | length 0..1024 |  |

### VPCAssociationAuthorizationNotFound

- Kind: structure (error, client, HTTP 404)
- The VPC that you specified is not authorized to be associated with the hosted zone.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### VPCAssociationNotFound

- Kind: structure (error, client, HTTP 404)
- The specified VPC and hosted zone are not currently associated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The specified VPC or hosted zone weren't found. |

### VPCRegion

- Kind: enum

| Value | Description |
|---|---|
| `us-east-1` |  |
| `us-east-2` |  |
| `us-west-1` |  |
| `us-west-2` |  |
| `eu-west-1` |  |
| `eu-west-2` |  |
| `eu-west-3` |  |
| `eu-central-1` |  |
| `eu-central-2` |  |
| `ap-east-1` |  |
| `me-south-1` |  |
| `us-gov-west-1` |  |
| `us-gov-east-1` |  |
| `us-iso-east-1` |  |
| `us-iso-west-1` |  |
| `us-isob-east-1` |  |
| `me-central-1` |  |
| `ap-southeast-1` |  |
| `ap-southeast-2` |  |
| `ap-southeast-3` |  |
| `ap-south-1` |  |
| `ap-south-2` |  |
| `ap-northeast-1` |  |
| `ap-northeast-2` |  |
| `ap-northeast-3` |  |
| `eu-north-1` |  |
| `sa-east-1` |  |
| `ca-central-1` |  |
| `cn-north-1` |  |
| `cn-northwest-1` |  |
| `af-south-1` |  |
| `eu-south-1` |  |
| `eu-south-2` |  |
| `ap-southeast-4` |  |
| `il-central-1` |  |
| `ca-west-1` |  |
| `ap-southeast-5` |  |
| `mx-central-1` |  |
| `us-isof-south-1` |  |
| `us-isof-east-1` |  |
| `ap-southeast-7` |  |
| `ap-east-2` |  |
| `eu-isoe-west-1` |  |
| `ap-southeast-6` |  |
| `us-isob-west-1` |  |
| `eusc-de-east-1` |  |
| `sa-west-1` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/route-53/service/2013-04-01/route-53-2013-04-01.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
