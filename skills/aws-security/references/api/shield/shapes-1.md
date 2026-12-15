---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/shield/service/2016-06-02/shield-2016-06-02.json
---

# AWS Shield data types (shield)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `shield`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/shield/service/2016-06-02/shield-2016-06-02.json#L1775-L1781 (shape `BlockAction`, lines 1775-1781 of the model file, verbatim):

```json
    "com.amazonaws.shield#BlockAction": {
      "type": "structure",
      "members": {},
      "traits": {
        "smithy.api#documentation": "<p>Specifies that Shield Advanced should configure its WAF rules with the WAF <code>Block</code> action. </p>\n         <p>This is only used in the context of the <code>ResponseAction</code> setting. </p>\n         <p>JSON specification: <code>\"Block\": {}</code>\n         </p>"
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client)
- Exception that indicates the specified `AttackId` does not exist, or the requester does not have the appropriate permissions to access the `AttackId`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### AccessDeniedForDependencyException

- Kind: structure (error, client)
- In order to grant the necessary access to the Shield Response Team (SRT) the user submitting the request must have the `iam:PassRole` permission. This error indicates the user did not have the appropriate permissions. For more information, see [Granting a User Permissions to Pass a Role to an Amazon Web Services Service](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_passrole.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ApplicationLayerAutomaticResponseConfiguration

- Kind: structure
- The automatic application layer DDoS mitigation settings for a Protection. This configuration determines whether Shield Advanced automatically manages rules in the web ACL in order to respond to application layer events that Shield Advanced determines to be DDoS attacks.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [ApplicationLayerAutomaticResponseStatus](shapes-1.md#applicationlayerautomaticresponsestatus) | yes |  | Indicates whether automatic application layer DDoS mitigation is enabled for the protection. |
| `Action` | [ResponseAction](shapes-1.md#responseaction) | yes |  | Specifies the action setting that Shield Advanced should use in the WAF rules that it creates on behalf of the protected resource in response to DDoS attacks. You specify this as part of the configuration for the automatic application layer DDoS mitigation feature, when you enable or update automatic mitigation. Shield Advanced creates the WAF rules in a Shield Advanced-managed rule group, inside the web ACL that you have associated with the resource. |

### ApplicationLayerAutomaticResponseStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### AttackDetail

- Kind: structure
- The details of a DDoS attack.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AttackId` | string | no | length 1..128; pattern `^[a-zA-Z0-9\\-]*$` | The unique identifier (ID) of the attack. |
| `ResourceArn` | string | no | length 1..2048; pattern `^arn:aws` | The ARN (Amazon Resource Name) of the resource that was attacked. |
| `SubResources` | list<[SubResourceSummary](shapes-1.md#subresourcesummary)> | no |  | If applicable, additional detail about the resource being attacked, for example, IP address or URL. |
| `StartTime` | timestamp | no |  | The time the attack started, in Unix time in seconds. |
| `EndTime` | timestamp | no |  | The time the attack ended, in Unix time in seconds. |
| `AttackCounters` | list<[SummarizedCounter](shapes-1.md#summarizedcounter)> | no |  | List of counters that describe the attack for the specified time period. |
| `AttackProperties` | list<[AttackProperty](shapes-1.md#attackproperty)> | no |  | The array of objects that provide details of the Shield event.<br>For infrastructure layer events (L3 and L4 events), you can view metrics for top contributors in Amazon CloudWatch metrics. For more information, see [Shield metrics and alarms](https://docs.aws.amazon.com/waf/latest/developerguide/monitoring-cloudwatch.html#set-ddos-alarms) in the WAF Developer Guide. |
| `Mitigations` | list<[Mitigation](shapes-1.md#mitigation)> | no |  | List of mitigation actions taken for the attack. |

### AttackLayer

- Kind: enum

| Value | Description |
|---|---|
| `NETWORK` |  |
| `APPLICATION` |  |

### AttackProperty

- Kind: structure
- Details of a Shield event. This is provided as part of an AttackDetail.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AttackLayer` | [AttackLayer](shapes-1.md#attacklayer) | no |  | The type of Shield event that was observed. `NETWORK` indicates layer 3 and layer 4 events and `APPLICATION` indicates layer 7 events.<br>For infrastructure layer events (L3 and L4 events), you can view metrics for top contributors in Amazon CloudWatch metrics. For more information, see [Shield metrics and alarms](https://docs.aws.amazon.com/waf/latest/developerguide/monitoring-cloudwatch.html#set-ddos-alarms) in the WAF Developer Guide. |
| `AttackPropertyIdentifier` | [AttackPropertyIdentifier](shapes-1.md#attackpropertyidentifier) | no |  | Defines the Shield event property information that is provided. The `WORDPRESS_PINGBACK_REFLECTOR` and `WORDPRESS_PINGBACK_SOURCE` values are valid only for WordPress reflective pingback events. |
| `TopContributors` | list<[Contributor](shapes-1.md#contributor)> | no |  | Contributor objects for the top five contributors to a Shield event. A contributor is a source of traffic that Shield Advanced identifies as responsible for some or all of an event. |
| `Unit` | [Unit](shapes-1.md#unit) | no |  | The unit used for the `Contributor` `Value` property. |
| `Total` | long | no | model default `0` | The total contributions made to this Shield event by all contributors. |

### AttackPropertyIdentifier

- Kind: enum

| Value | Description |
|---|---|
| `DESTINATION_URL` |  |
| `REFERRER` |  |
| `SOURCE_ASN` |  |
| `SOURCE_COUNTRY` |  |
| `SOURCE_IP_ADDRESS` |  |
| `SOURCE_USER_AGENT` |  |
| `WORDPRESS_PINGBACK_REFLECTOR` |  |
| `WORDPRESS_PINGBACK_SOURCE` |  |

### AttackStatisticsDataItem

- Kind: structure
- A single attack statistics data record. This is returned by DescribeAttackStatistics along with a time range indicating the time period that the attack statistics apply to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AttackVolume` | [AttackVolume](shapes-1.md#attackvolume) | no |  | Information about the volume of attacks during the time period. If the accompanying `AttackCount` is zero, this setting might be empty. |
| `AttackCount` | long | yes | model default `0` | The number of attacks detected during the time period. This is always present, but might be zero. |

### AttackSummary

- Kind: structure
- Summarizes all DDoS attacks for a specified time period.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AttackId` | string | no |  | The unique identifier (ID) of the attack. |
| `ResourceArn` | string | no |  | The ARN (Amazon Resource Name) of the resource that was attacked. |
| `StartTime` | timestamp | no |  | The start time of the attack, in Unix time in seconds. |
| `EndTime` | timestamp | no |  | The end time of the attack, in Unix time in seconds. |
| `AttackVectors` | list<[AttackVectorDescription](shapes-1.md#attackvectordescription)> | no |  | The list of attacks for a specified time period. |

### AttackVectorDescription

- Kind: structure
- Describes the attack.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VectorType` | string | yes |  | The attack type. Valid values:<br>- UDP_TRAFFIC<br>- UDP_FRAGMENT<br>- GENERIC_UDP_REFLECTION<br>- DNS_REFLECTION<br>- NTP_REFLECTION<br>- CHARGEN_REFLECTION<br>- SSDP_REFLECTION<br>- PORT_MAPPER<br>- RIP_REFLECTION<br>- SNMP_REFLECTION<br>- MSSQL_REFLECTION<br>- NET_BIOS_REFLECTION<br>- SYN_FLOOD<br>- ACK_FLOOD<br>- REQUEST_FLOOD<br>- HTTP_REFLECTION<br>- UDS_REFLECTION<br>- MEMCACHED_REFLECTION |

### AttackVolume

- Kind: structure
- Information about the volume of attacks during the time period, included in an AttackStatisticsDataItem. If the accompanying `AttackCount` in the statistics object is zero, this setting might be empty.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BitsPerSecond` | [AttackVolumeStatistics](shapes-1.md#attackvolumestatistics) | no |  | A statistics object that uses bits per second as the unit. This is included for network level attacks. |
| `PacketsPerSecond` | [AttackVolumeStatistics](shapes-1.md#attackvolumestatistics) | no |  | A statistics object that uses packets per second as the unit. This is included for network level attacks. |
| `RequestsPerSecond` | [AttackVolumeStatistics](shapes-1.md#attackvolumestatistics) | no |  | A statistics object that uses requests per second as the unit. This is included for application level attacks, and is only available for accounts that are subscribed to Shield Advanced. |

### AttackVolumeStatistics

- Kind: structure
- Statistics objects for the various data types in AttackVolume.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Max` | double | yes | model default `0` | The maximum attack volume observed for the given unit. |

### AutoRenew

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### BlockAction

- Kind: structure
- Specifies that Shield Advanced should configure its WAF rules with the WAF `Block` action.<br>This is only used in the context of the `ResponseAction` setting.<br>JSON specification: `"Block": {}`

(no members)

### Contributor

- Kind: structure
- A contributor to the attack and their contribution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of the contributor. The type of name that you'll find here depends on the `AttackPropertyIdentifier` setting in the `AttackProperty` where this contributor is defined. For example, if the `AttackPropertyIdentifier` is `SOURCE_COUNTRY`, the `Name` could be `United States`. |
| `Value` | long | no | model default `0` | The contribution of this contributor expressed in Protection units. For example `10,000`. |

### CountAction

- Kind: structure
- Specifies that Shield Advanced should configure its WAF rules with the WAF `Count` action.<br>This is only used in the context of the `ResponseAction` setting.<br>JSON specification: `"Count": {}`

(no members)

### EmergencyContact

- Kind: structure
- Contact information that the SRT can use to contact you if you have proactive engagement enabled, for escalations to the SRT and to initiate proactive customer support.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EmailAddress` | string | yes | length 1..150; pattern `^\S+@\S+\.\S+$` | The email address for the contact. |
| `PhoneNumber` | string | no | length 1..16; pattern `^\+[1-9]\d{1,14}$` | The phone number for the contact. |
| `ContactNotes` | string | no | length 1..1024; pattern `^[\w\s\.\-,:/()+@]*$` | Additional notes regarding the contact. |

### InclusionProtectionFilters

- Kind: structure
- Narrows the set of protections that the call retrieves. You can retrieve a single protection by providing its name or the ARN (Amazon Resource Name) of its protected resource. You can also retrieve all protections for a specific resource type. You can provide up to one criteria per filter type. Shield Advanced returns protections that exactly match all of the filter criteria that you provide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArns` | list<string> | no | length 1..1 | The ARN (Amazon Resource Name) of the resource whose protection you want to retrieve. |
| `ProtectionNames` | list<string> | no | length 1..1 | The name of the protection that you want to retrieve. |
| `ResourceTypes` | list<[ProtectedResourceType](shapes-1.md#protectedresourcetype)> | no | length 1..1 | The type of protected resource whose protections you want to retrieve. |

### InclusionProtectionGroupFilters

- Kind: structure
- Narrows the set of protection groups that the call retrieves. You can retrieve a single protection group by its name and you can retrieve all protection groups that are configured with a specific pattern, aggregation, or resource type. You can provide up to one criteria per filter type. Shield Advanced returns the protection groups that exactly match all of the search criteria that you provide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProtectionGroupIds` | list<string> | no | length 1..1 | The ID of the protection group that you want to retrieve. |
| `Patterns` | list<[ProtectionGroupPattern](shapes-1.md#protectiongrouppattern)> | no | length 1..1 | The pattern specification of the protection groups that you want to retrieve. |
| `ResourceTypes` | list<[ProtectedResourceType](shapes-1.md#protectedresourcetype)> | no | length 1..1 | The resource type configuration of the protection groups that you want to retrieve. In the protection group configuration, you specify the resource type when you set the group's `Pattern` to `BY_RESOURCE_TYPE`. |
| `Aggregations` | list<[ProtectionGroupAggregation](shapes-1.md#protectiongroupaggregation)> | no | length 1..1 | The aggregation setting of the protection groups that you want to retrieve. |

### InternalErrorException

- Kind: structure (error, server)
- Exception that indicates that a problem occurred with the service infrastructure. You can retry the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidOperationException

- Kind: structure (error, client)
- Exception that indicates that the operation would not cause any change to occur.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidPaginationTokenException

- Kind: structure (error, client)
- Exception that indicates that the `NextToken` specified in the request is invalid. Submit the request using the `NextToken` value that was returned in the prior response.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidParameterException

- Kind: structure (error, client)
- Exception that indicates that the parameters passed to the API are invalid. If available, this exception includes details in additional properties.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |
| `reason` | [ValidationExceptionReason](shapes-1.md#validationexceptionreason) | no |  | Additional information about the exception. |
| `fields` | list<[ValidationExceptionField](shapes-1.md#validationexceptionfield)> | no |  | Fields that caused the exception. |

### InvalidResourceException

- Kind: structure (error, client)
- Exception that indicates that the resource is invalid. You might not have access to the resource, or the resource might not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### Limit

- Kind: structure
- Specifies how many protections of a given type you can create.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no |  | The type of protection. |
| `Max` | long | no | model default `0` | The maximum number of protections that can be created for the specified `Type`. |

### LimitsExceededException

- Kind: structure (error, client)
- Exception that indicates that the operation would exceed a limit.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |
| `Type` | string | no |  | The type of limit that would be exceeded. |
| `Limit` | long | no | model default `0` | The threshold that would be exceeded. |

### LockedSubscriptionException

- Kind: structure (error, client)
- You are trying to update a subscription that has not yet completed the 1-year commitment. You can change the `AutoRenew` parameter during the last 30 days of your subscription. This exception indicates that you are attempting to change `AutoRenew` prior to that period.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### Mitigation

- Kind: structure
- The mitigation applied to a DDoS attack.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MitigationName` | string | no |  | The name of the mitigation taken for this attack. |

### NoAssociatedRoleException

- Kind: structure (error, client)
- The ARN of the role that you specified does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### OptimisticLockException

- Kind: structure (error, client)
- Exception that indicates that the resource state has been modified by another client. Retrieve the resource and then retry your request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ProactiveEngagementStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |
| `PENDING` |  |

### ProtectedResourceType

- Kind: enum

| Value | Description |
|---|---|
| `CLOUDFRONT_DISTRIBUTION` |  |
| `ROUTE_53_HOSTED_ZONE` |  |
| `ELASTIC_IP_ALLOCATION` |  |
| `CLASSIC_LOAD_BALANCER` |  |
| `APPLICATION_LOAD_BALANCER` |  |
| `GLOBAL_ACCELERATOR` |  |

### Protection

- Kind: structure
- An object that represents a resource that is under DDoS protection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 36..36; pattern `^[a-zA-Z0-9\\-]*$` | The unique identifier (ID) of the protection. |
| `Name` | string | no | length 1..128; pattern `^[ a-zA-Z0-9_\\.\\-]*$` | The name of the protection. For example, `My CloudFront distributions`. |
| `ResourceArn` | string | no | length 1..2048; pattern `^arn:aws` | The ARN (Amazon Resource Name) of the Amazon Web Services resource that is protected. |
| `HealthCheckIds` | list<string> | no |  | The unique identifier (ID) for the Route 53 health check that's associated with the protection. |
| `ProtectionArn` | string | no | length 1..2048; pattern `^arn:aws` | The ARN (Amazon Resource Name) of the protection. |
| `ApplicationLayerAutomaticResponseConfiguration` | [ApplicationLayerAutomaticResponseConfiguration](shapes-1.md#applicationlayerautomaticresponseconfiguration) | no |  | The automatic application layer DDoS mitigation settings for the protection. This configuration determines whether Shield Advanced automatically manages rules in the web ACL in order to respond to application layer events that Shield Advanced determines to be DDoS attacks. |

### ProtectionGroup

- Kind: structure
- A grouping of protected resources that you and Shield Advanced can monitor as a collective. This resource grouping improves the accuracy of detection and reduces false positives.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProtectionGroupId` | string | yes | length 1..36; pattern `^[a-zA-Z0-9\\-]*$` | The name of the protection group. You use this to identify the protection group in lists and to manage the protection group, for example to update, delete, or describe it. |
| `Aggregation` | [ProtectionGroupAggregation](shapes-1.md#protectiongroupaggregation) | yes |  | Defines how Shield combines resource data for the group in order to detect, mitigate, and report events.<br>- Sum - Use the total traffic across the group. This is a good choice for most cases. Examples include Elastic IP addresses for EC2 instances that scale manually or automatically.<br>- Mean - Use the average of the traffic across the group. This is a good choice for resources that share traffic uniformly. Examples include accelerators and load balancers.<br>- Max - Use the highest traffic from each resource. This is useful for resources that don't share traffic and for resources that share that traffic in a non-uniform way. Examples include Amazon CloudFront distributions and origin resources for CloudFront distributions. |
| `Pattern` | [ProtectionGroupPattern](shapes-1.md#protectiongrouppattern) | yes |  | The criteria to use to choose the protected resources for inclusion in the group. You can include all resources that have protections, provide a list of resource ARNs (Amazon Resource Names), or include all resources of a specified resource type. |
| `ResourceType` | [ProtectedResourceType](shapes-1.md#protectedresourcetype) | no |  | The resource type to include in the protection group. All protected resources of this type are included in the protection group. You must set this when you set `Pattern` to `BY_RESOURCE_TYPE` and you must not set it for any other `Pattern` setting. |
| `Members` | list<string> | yes | length 0..10000 | The ARNs (Amazon Resource Names) of the resources to include in the protection group. You must set this when you set `Pattern` to `ARBITRARY` and you must not set it for any other `Pattern` setting. |
| `ProtectionGroupArn` | string | no | length 1..2048; pattern `^arn:aws` | The ARN (Amazon Resource Name) of the protection group. |

### ProtectionGroupAggregation

- Kind: enum

| Value | Description |
|---|---|
| `SUM` |  |
| `MEAN` |  |
| `MAX` |  |

### ProtectionGroupArbitraryPatternLimits

- Kind: structure
- Limits settings on protection groups with arbitrary pattern type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxMembers` | long | yes | model default `0` | The maximum number of resources you can specify for a single arbitrary pattern in a protection group. |

### ProtectionGroupLimits

- Kind: structure
- Limits settings on protection groups for your subscription.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxProtectionGroups` | long | yes | model default `0` | The maximum number of protection groups that you can have at one time. |
| `PatternTypeLimits` | [ProtectionGroupPatternTypeLimits](shapes-1.md#protectiongrouppatterntypelimits) | yes |  | Limits settings by pattern type in the protection groups for your subscription. |

### ProtectionGroupPattern

- Kind: enum

| Value | Description |
|---|---|
| `ALL` |  |
| `ARBITRARY` |  |
| `BY_RESOURCE_TYPE` |  |

### ProtectionGroupPatternTypeLimits

- Kind: structure
- Limits settings by pattern type in the protection groups for your subscription.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ArbitraryPatternLimits` | [ProtectionGroupArbitraryPatternLimits](shapes-1.md#protectiongrouparbitrarypatternlimits) | yes |  | Limits settings on protection groups with arbitrary pattern type. |

### ProtectionLimits

- Kind: structure
- Limits settings on protections for your subscription.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProtectedResourceTypeLimits` | list<[Limit](shapes-1.md#limit)> | yes |  | The maximum number of resource types that you can specify in a protection. |

### ResourceAlreadyExistsException

- Kind: structure (error, client)
- Exception indicating the specified resource already exists. If available, this exception includes details in additional properties.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |
| `resourceType` | string | no |  | The type of resource that already exists. |

### ResourceNotFoundException

- Kind: structure (error, client)
- Exception indicating the specified resource does not exist. If available, this exception includes details in additional properties.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |
| `resourceType` | string | no |  | Type of resource. |

### ResponseAction

- Kind: structure
- Specifies the action setting that Shield Advanced should use in the WAF rules that it creates on behalf of the protected resource in response to DDoS attacks. You specify this as part of the configuration for the automatic application layer DDoS mitigation feature, when you enable or update automatic mitigation. Shield Advanced creates the WAF rules in a Shield Advanced-managed rule group, inside the web ACL that you have associated with the resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Block` | [BlockAction](shapes-1.md#blockaction) | no |  | Specifies that Shield Advanced should configure its WAF rules with the WAF `Block` action.<br>You must specify exactly one action, either `Block` or `Count`. |
| `Count` | [CountAction](shapes-1.md#countaction) | no |  | Specifies that Shield Advanced should configure its WAF rules with the WAF `Count` action.<br>You must specify exactly one action, either `Block` or `Count`. |

### SubResourceSummary

- Kind: structure
- The attack information for the specified SubResource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [SubResourceType](shapes-1.md#subresourcetype) | no |  | The `SubResource` type. |
| `Id` | string | no |  | The unique identifier (ID) of the `SubResource`. |
| `AttackVectors` | list<[SummarizedAttackVector](shapes-1.md#summarizedattackvector)> | no |  | The list of attack types and associated counters. |
| `Counters` | list<[SummarizedCounter](shapes-1.md#summarizedcounter)> | no |  | The counters that describe the details of the attack. |

### SubResourceType

- Kind: enum

| Value | Description |
|---|---|
| `IP` |  |
| `URL` |  |

### Subscription

- Kind: structure
- Information about the Shield Advanced subscription for an account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StartTime` | timestamp | no |  | The start time of the subscription, in Unix time in seconds. |
| `EndTime` | timestamp | no |  | The date and time your subscription will end. |
| `TimeCommitmentInSeconds` | long | no | range 0..; model default `0` | The length, in seconds, of the Shield Advanced subscription for the account. |
| `AutoRenew` | [AutoRenew](shapes-1.md#autorenew) | no |  | If `ENABLED`, the subscription will be automatically renewed at the end of the existing subscription period.<br>When you initally create a subscription, `AutoRenew` is set to `ENABLED`. You can change this by submitting an `UpdateSubscription` request. If the `UpdateSubscription` request does not included a value for `AutoRenew`, the existing value for `AutoRenew` remains unchanged. |
| `Limits` | list<[Limit](shapes-1.md#limit)> | no |  | Specifies how many protections of a given type you can create. |
| `ProactiveEngagementStatus` | [ProactiveEngagementStatus](shapes-1.md#proactiveengagementstatus) | no |  | If `ENABLED`, the Shield Response Team (SRT) will use email and phone to notify contacts about escalations to the SRT and to initiate proactive customer support.<br>If `PENDING`, you have requested proactive engagement and the request is pending. The status changes to `ENABLED` when your request is fully processed.<br>If `DISABLED`, the SRT will not proactively notify contacts about escalations or to initiate proactive customer support. |
| `SubscriptionLimits` | [SubscriptionLimits](shapes-1.md#subscriptionlimits) | yes |  | Limits settings for your subscription. |
| `SubscriptionArn` | string | no | length 1..2048; pattern `^arn:aws` | The ARN (Amazon Resource Name) of the subscription. |

### SubscriptionLimits

- Kind: structure
- Limits settings for your subscription.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProtectionLimits` | [ProtectionLimits](shapes-1.md#protectionlimits) | yes |  | Limits settings on protections for your subscription. |
| `ProtectionGroupLimits` | [ProtectionGroupLimits](shapes-1.md#protectiongrouplimits) | yes |  | Limits settings on protection groups for your subscription. |

### SubscriptionState

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `INACTIVE` |  |

### SummarizedAttackVector

- Kind: structure
- A summary of information about the attack.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VectorType` | string | yes |  | The attack type, for example, SNMP reflection or SYN flood. |
| `VectorCounters` | list<[SummarizedCounter](shapes-1.md#summarizedcounter)> | no |  | The list of counters that describe the details of the attack. |

### SummarizedCounter

- Kind: structure
- The counter that describes a DDoS attack.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The counter name. |
| `Max` | double | no | model default `0` | The maximum value of the counter for a specified time period. |
| `Average` | double | no | model default `0` | The average value of the counter for a specified time period. |
| `Sum` | double | no | model default `0` | The total of counter values for a specified time period. |
| `N` | integer | no | model default `0` | The number of counters for a specified time period. |
| `Unit` | string | no |  | The unit of the counters. |

### Tag

- Kind: structure
- A tag associated with an Amazon Web Services resource. Tags are key:value pairs that you can use to categorize and manage your resources, for purposes like billing or other management. Typically, the tag key represents a category, such as "environment", and the tag value represents a specific value within that category, such as "test," "development," or "production". Or you might set the tag key to "customer" and the value to the customer name or ID. You can specify one or more tags to add to each Amazon Web Services resource, up to 50 tags for a resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no | length 1..128 | Part of the key:value pair that defines a tag. You can use a tag key to describe a category of information, such as "customer." Tag keys are case-sensitive. |
| `Value` | string | no | length 0..256 | Part of the key:value pair that defines a tag. You can use a tag value to describe a specific value within a category, such as "companyA" or "companyB." Tag values are case-sensitive. |

### TimeRange

- Kind: structure
- The time range.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FromInclusive` | timestamp | no |  | The start time, in Unix time in seconds. |
| `ToExclusive` | timestamp | no |  | The end time, in Unix time in seconds. |

### Unit

- Kind: enum

| Value | Description |
|---|---|
| `BITS` |  |
| `BYTES` |  |
| `PACKETS` |  |
| `REQUESTS` |  |

### ValidationExceptionField

- Kind: structure
- Provides information about a particular parameter passed inside a request that resulted in an exception.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | The name of the parameter that failed validation. |
| `message` | string | yes |  | The message describing why the parameter failed validation. |

### ValidationExceptionReason

- Kind: enum

| Value | Description |
|---|---|
| `FIELD_VALIDATION_FAILED` |  |
| `OTHER` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/shield/service/2016-06-02/shield-2016-06-02.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
