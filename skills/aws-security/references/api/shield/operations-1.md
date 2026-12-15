---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/shield/service/2016-06-02/shield-2016-06-02.json
---

# AWS Shield operations (shield)

## Signature / Usage

Operations of `shield` (sdkId `Shield`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AssociateDRTLogBucket`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: AWSShield_20160616.AssociateDRTLogBucket
```

## Options / Props

### `AssociateDRTLogBucket`

- Authorizes the Shield Response Team (SRT) to access the specified Amazon S3 bucket containing log data such as Application Load Balancer access logs, CloudFront logs, or logs from third party sources. You can associate up to 10 Amazon S3 buckets with your subscription.<br>To use the services of the SRT and make an `AssociateDRTLogBucket` request, you must be subscribed to the [Business Support plan](http://aws.amazon.com/premiumsupport/business-support/) or the [Enterprise Support plan](http://aws.amazon.com/premiumsupport/enterprise-support/).
- HTTP: `POST /` with `X-Amz-Target: AWSShield_20160616.AssociateDRTLogBucket`
- CLI: `aws shield associate-drt-log-bucket`
- boto3: `associate_drt_log_bucket` (client `shield`)
- IAM actions: `shield:AssociateDRTLogBucket`

Request (`AssociateDRTLogBucketRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LogBucket` | string | yes | length 3..63; pattern `^([a-z]\|(\d(?!\d{0,2}\.\d{1,3}\.\d{1,3}\.\d{1,3})))([a-z\d]\|(\.(?!(\.\|-)))\|(-(?!\.))){1,61}[a-z\d]$` | The Amazon S3 bucket that contains the logs that you want to share. |

Response (`AssociateDRTLogBucketResponse`):

(no members)

Errors: [`AccessDeniedForDependencyException`](shapes-1.md#accessdeniedfordependencyexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitsExceededException`](shapes-1.md#limitsexceededexception), [`NoAssociatedRoleException`](shapes-1.md#noassociatedroleexception), [`OptimisticLockException`](shapes-1.md#optimisticlockexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `AssociateDRTRole`

- Authorizes the Shield Response Team (SRT) using the specified role, to access your Amazon Web Services account to assist with DDoS attack mitigation during potential attacks. This enables the SRT to inspect your WAF configuration and create or update WAF rules and web ACLs.<br>You can associate only one `RoleArn` with your subscription. If you submit an `AssociateDRTRole` request for an account that already has an associated role, the new `RoleArn` will replace the existing `RoleArn`.<br>Prior to making the `AssociateDRTRole` request, you must attach the `AWSShieldDRTAccessPolicy` managed policy to the role that you'll specify in the request. You can access this policy in the IAM console at [AWSShieldDRTAccessPolicy](https://console.aws.amazon.com/iam/home?#/policies/arn:aws:iam::aws:policy/service-role/AWSShieldDRTAccessPolicy). For more information see [Adding and removing IAM identity permissions](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_manage-attach-detach.html). The role must also trust the service principal `drt.shield.amazonaws.com`. For more information, see [IAM JSON policy elements: Principal](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_principal.html).<br>The SRT will have access only to your WAF and Shield resources. By submitting this request, you authorize the SRT to inspect your WAF and Shield configuration and create and update WAF rules and web ACLs on your behalf. The SRT takes these actions only if explicitly authorized by you.<br>You must have the `iam:PassRole` permission to make an `AssociateDRTRole` request. For more information, see [Granting a user permissions to pass a role to an Amazon Web Services service](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_passrole.html).<br>To use the services of the SRT and make an `AssociateDRTRole` request, you must be subscribed to the [Business Support plan](http://aws.amazon.com/premiumsupport/business-support/) or the [Enterprise Support plan](http://aws.amazon.com/premiumsupport/enterprise-support/).
- HTTP: `POST /` with `X-Amz-Target: AWSShield_20160616.AssociateDRTRole`
- CLI: `aws shield associate-drt-role`
- boto3: `associate_drt_role` (client `shield`)
- IAM actions: `shield:AssociateDRTRole`, `iam:PassRole`

Request (`AssociateDRTRoleRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RoleArn` | string | yes | length 1..2048; pattern `^arn:aws:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the role the SRT will use to access your Amazon Web Services account.<br>Prior to making the `AssociateDRTRole` request, you must attach the [AWSShieldDRTAccessPolicy](https://console.aws.amazon.com/iam/home?#/policies/arn:aws:iam::aws:policy/service-role/AWSShieldDRTAccessPolicy) managed policy to this role. For more information see Attaching and Detaching IAM Policies. |

Response (`AssociateDRTRoleResponse`):

(no members)

Errors: [`AccessDeniedForDependencyException`](shapes-1.md#accessdeniedfordependencyexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`OptimisticLockException`](shapes-1.md#optimisticlockexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `AssociateHealthCheck`

- Adds health-based detection to the Shield Advanced protection for a resource. Shield Advanced health-based detection uses the health of your Amazon Web Services resource to improve responsiveness and accuracy in attack detection and response.<br>You define the health check in Route 53 and then associate it with your Shield Advanced protection. For more information, see [Shield Advanced Health-Based Detection](https://docs.aws.amazon.com/waf/latest/developerguide/ddos-overview.html#ddos-advanced-health-check-option) in the WAF Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: AWSShield_20160616.AssociateHealthCheck`
- CLI: `aws shield associate-health-check`
- boto3: `associate_health_check` (client `shield`)
- IAM actions: `shield:AssociateHealthCheck`

Request (`AssociateHealthCheckRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProtectionId` | string | yes | length 36..36; pattern `^[a-zA-Z0-9\\-]*$` | The unique identifier (ID) for the Protection object to add the health check association to. |
| `HealthCheckArn` | string | yes | length 1..2048; pattern `^arn:aws:route53:::healthcheck/\S{36}$` | The Amazon Resource Name (ARN) of the health check to associate with the protection. |

Response (`AssociateHealthCheckResponse`):

(no members)

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidResourceException`](shapes-1.md#invalidresourceexception), [`LimitsExceededException`](shapes-1.md#limitsexceededexception), [`OptimisticLockException`](shapes-1.md#optimisticlockexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `AssociateProactiveEngagementDetails`

- Initializes proactive engagement and sets the list of contacts for the Shield Response Team (SRT) to use. You must provide at least one phone number in the emergency contact list.<br>After you have initialized proactive engagement using this call, to disable or enable proactive engagement, use the calls `DisableProactiveEngagement` and `EnableProactiveEngagement`.<br>Note:<br>This call defines the list of email addresses and phone numbers that the SRT can use to contact you for escalations to the SRT and to initiate proactive customer support.<br>The contacts that you provide in the request replace any contacts that were already defined. If you already have contacts defined and want to use them, retrieve the list using `DescribeEmergencyContactSettings` and then provide it to this call.
- HTTP: `POST /` with `X-Amz-Target: AWSShield_20160616.AssociateProactiveEngagementDetails`
- CLI: `aws shield associate-proactive-engagement-details`
- boto3: `associate_proactive_engagement_details` (client `shield`)
- IAM actions: `shield:AssociateProactiveEngagementDetails`

Request (`AssociateProactiveEngagementDetailsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EmergencyContactList` | list<[EmergencyContact](shapes-1.md#emergencycontact)> | yes | length 0..10 | A list of email addresses and phone numbers that the Shield Response Team (SRT) can use to contact you for escalations to the SRT and to initiate proactive customer support.<br>To enable proactive engagement, the contact list must include at least one phone number.<br>Note:<br>The contacts that you provide here replace any contacts that were already defined. If you already have contacts defined and want to use them, retrieve the list using `DescribeEmergencyContactSettings` and then provide it here. |

Response (`AssociateProactiveEngagementDetailsResponse`):

(no members)

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`OptimisticLockException`](shapes-1.md#optimisticlockexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `CreateProtection`

- Enables Shield Advanced for a specific Amazon Web Services resource. The resource can be an Amazon CloudFront distribution, Amazon Route 53 hosted zone, Global Accelerator standard accelerator, Elastic IP Address, Application Load Balancer, or a Classic Load Balancer. You can protect Amazon EC2 instances and Network Load Balancers by association with protected Amazon EC2 Elastic IP addresses.<br>You can add protection to only a single resource with each `CreateProtection` request. You can add protection to multiple resources at once through the Shield Advanced console at [https://console.aws.amazon.com/wafv2/shieldv2#/](https://console.aws.amazon.com/wafv2/shieldv2#/). For more information see [Getting Started with Shield Advanced](https://docs.aws.amazon.com/waf/latest/developerguide/getting-started-ddos.html) and [Adding Shield Advanced protection to Amazon Web Services resources](https://docs.aws.amazon.com/waf/latest/developerguide/configure-new-protection.html).
- HTTP: `POST /` with `X-Amz-Target: AWSShield_20160616.CreateProtection`
- CLI: `aws shield create-protection`
- boto3: `create_protection` (client `shield`)
- IAM actions: `shield:CreateProtection`, `shield:TagResource`

Request (`CreateProtectionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..128; pattern `^[ a-zA-Z0-9_\\.\\-]*$` | Friendly name for the `Protection` you are creating. |
| `ResourceArn` | string | yes | length 1..2048; pattern `^arn:aws` | The ARN (Amazon Resource Name) of the resource to be protected.<br>The ARN should be in one of the following formats:<br>- For an Application Load Balancer: `arn:aws:elasticloadbalancing:region:account-id:loadbalancer/app/load-balancer-name/load-balancer-id`<br>- For an Elastic Load Balancer (Classic Load Balancer): `arn:aws:elasticloadbalancing:region:account-id:loadbalancer/load-balancer-name`<br>- For an Amazon CloudFront distribution: `arn:aws:cloudfront::account-id:distribution/distribution-id`<br>- For an Global Accelerator standard accelerator: `arn:aws:globalaccelerator::account-id:accelerator/accelerator-id`<br>- For Amazon Route 53: `arn:aws:route53:::hostedzone/hosted-zone-id`<br>- For an Elastic IP address: `arn:aws:ec2:region:account-id:eip-allocation/allocation-id` |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | One or more tag key-value pairs for the Protection object that is created. |

Response (`CreateProtectionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ProtectionId` | string | length 36..36; pattern `^[a-zA-Z0-9\\-]*$` | The unique identifier (ID) for the Protection object that is created. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidResourceException`](shapes-1.md#invalidresourceexception), [`LimitsExceededException`](shapes-1.md#limitsexceededexception), [`OptimisticLockException`](shapes-1.md#optimisticlockexception), [`ResourceAlreadyExistsException`](shapes-1.md#resourcealreadyexistsexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `CreateProtectionGroup`

- Creates a grouping of protected resources so they can be handled as a collective. This resource grouping improves the accuracy of detection and reduces false positives.
- HTTP: `POST /` with `X-Amz-Target: AWSShield_20160616.CreateProtectionGroup`
- CLI: `aws shield create-protection-group`
- boto3: `create_protection_group` (client `shield`)
- IAM actions: `shield:CreateProtectionGroup`, `shield:TagResource`

Request (`CreateProtectionGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProtectionGroupId` | string | yes | length 1..36; pattern `^[a-zA-Z0-9\\-]*$` | The name of the protection group. You use this to identify the protection group in lists and to manage the protection group, for example to update, delete, or describe it. |
| `Aggregation` | [ProtectionGroupAggregation](shapes-1.md#protectiongroupaggregation) | yes |  | Defines how Shield combines resource data for the group in order to detect, mitigate, and report events.<br>- Sum - Use the total traffic across the group. This is a good choice for most cases. Examples include Elastic IP addresses for EC2 instances that scale manually or automatically.<br>- Mean - Use the average of the traffic across the group. This is a good choice for resources that share traffic uniformly. Examples include accelerators and load balancers.<br>- Max - Use the highest traffic from each resource. This is useful for resources that don't share traffic and for resources that share that traffic in a non-uniform way. Examples include Amazon CloudFront and origin resources for CloudFront distributions. |
| `Pattern` | [ProtectionGroupPattern](shapes-1.md#protectiongrouppattern) | yes |  | The criteria to use to choose the protected resources for inclusion in the group. You can include all resources that have protections, provide a list of resource Amazon Resource Names (ARNs), or include all resources of a specified resource type. |
| `ResourceType` | [ProtectedResourceType](shapes-1.md#protectedresourcetype) | no |  | The resource type to include in the protection group. All protected resources of this type are included in the protection group. Newly protected resources of this type are automatically added to the group. You must set this when you set `Pattern` to `BY_RESOURCE_TYPE` and you must not set it for any other `Pattern` setting. |
| `Members` | list<string> | no | length 0..10000 | The Amazon Resource Names (ARNs) of the resources to include in the protection group. You must set this when you set `Pattern` to `ARBITRARY` and you must not set it for any other `Pattern` setting. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | One or more tag key-value pairs for the protection group. |

Response (`CreateProtectionGroupResponse`):

(no members)

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitsExceededException`](shapes-1.md#limitsexceededexception), [`OptimisticLockException`](shapes-1.md#optimisticlockexception), [`ResourceAlreadyExistsException`](shapes-1.md#resourcealreadyexistsexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `CreateSubscription`

- Activates Shield Advanced for an account.<br>Note:<br>For accounts that are members of an Organizations organization, Shield Advanced subscriptions are billed against the organization's payer account, regardless of whether the payer account itself is subscribed.<br>When you initially create a subscription, your subscription is set to be automatically renewed at the end of the existing subscription period. You can change this by submitting an `UpdateSubscription` request.
- HTTP: `POST /` with `X-Amz-Target: AWSShield_20160616.CreateSubscription`
- CLI: `aws shield create-subscription`
- boto3: `create_subscription` (client `shield`)
- IAM actions: `shield:CreateSubscription`

Request (`CreateSubscriptionRequest`):

(no members)

Response (`CreateSubscriptionResponse`):

(no members)

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`ResourceAlreadyExistsException`](shapes-1.md#resourcealreadyexistsexception)

### `DeleteProtection`

- Deletes an Shield Advanced Protection.
- HTTP: `POST /` with `X-Amz-Target: AWSShield_20160616.DeleteProtection`
- CLI: `aws shield delete-protection`
- boto3: `delete_protection` (client `shield`)
- IAM actions: `shield:DeleteProtection`

Request (`DeleteProtectionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProtectionId` | string | yes | length 36..36; pattern `^[a-zA-Z0-9\\-]*$` | The unique identifier (ID) for the Protection object to be deleted. |

Response (`DeleteProtectionResponse`):

(no members)

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`OptimisticLockException`](shapes-1.md#optimisticlockexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteProtectionGroup`

- Removes the specified protection group.
- HTTP: `POST /` with `X-Amz-Target: AWSShield_20160616.DeleteProtectionGroup`
- CLI: `aws shield delete-protection-group`
- boto3: `delete_protection_group` (client `shield`)
- IAM actions: `shield:DeleteProtectionGroup`

Request (`DeleteProtectionGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProtectionGroupId` | string | yes | length 1..36; pattern `^[a-zA-Z0-9\\-]*$` | The name of the protection group. You use this to identify the protection group in lists and to manage the protection group, for example to update, delete, or describe it. |

Response (`DeleteProtectionGroupResponse`):

(no members)

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`OptimisticLockException`](shapes-1.md#optimisticlockexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteSubscription`

- Deprecated
- Removes Shield Advanced from an account. Shield Advanced requires a 1-year subscription commitment. You cannot delete a subscription prior to the completion of that commitment.
- HTTP: `POST /` with `X-Amz-Target: AWSShield_20160616.DeleteSubscription`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `delete_subscription` (client `shield`)
- IAM actions: `shield:DeleteSubscription`

Request (`DeleteSubscriptionRequest`):

(no members)

Response (`DeleteSubscriptionResponse`):

(no members)

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`LockedSubscriptionException`](shapes-1.md#lockedsubscriptionexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeAttack`

- Describes the details of a DDoS attack.
- HTTP: `POST /` with `X-Amz-Target: AWSShield_20160616.DescribeAttack`
- CLI: `aws shield describe-attack`
- boto3: `describe_attack` (client `shield`)
- IAM actions: `shield:DescribeAttack`, `shield:DescribeProtectionGroup`

Request (`DescribeAttackRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AttackId` | string | yes | length 1..128; pattern `^[a-zA-Z0-9\\-]*$` | The unique identifier (ID) for the attack. |

Response (`DescribeAttackResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Attack` | [AttackDetail](shapes-1.md#attackdetail) |  | The attack that you requested. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalErrorException`](shapes-1.md#internalerrorexception)

### `DescribeAttackStatistics`

- Provides information about the number and type of attacks Shield has detected in the last year for all resources that belong to your account, regardless of whether you've defined Shield protections for them. This operation is available to Shield customers as well as to Shield Advanced customers.<br>The operation returns data for the time range of midnight UTC, one year ago, to midnight UTC, today. For example, if the current time is `2020-10-26 15:39:32 PDT`, equal to `2020-10-26 22:39:32 UTC`, then the time range for the attack data returned is from `2019-10-26 00:00:00 UTC` to `2020-10-26 00:00:00 UTC`.<br>The time range indicates the period covered by the attack statistics data items.
- HTTP: `POST /` with `X-Amz-Target: AWSShield_20160616.DescribeAttackStatistics`
- CLI: `aws shield describe-attack-statistics`
- boto3: `describe_attack_statistics` (client `shield`)
- IAM actions: `shield:DescribeAttackStatistics`

Request (`DescribeAttackStatisticsRequest`):

(no members)

Response (`DescribeAttackStatisticsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TimeRange` | [TimeRange](shapes-1.md#timerange) |  | The time range of the attack. |
| `DataItems` | list<[AttackStatisticsDataItem](shapes-1.md#attackstatisticsdataitem)> |  | The data that describes the attacks detected during the time period. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception)

### `DescribeDRTAccess`

- Returns the current role and list of Amazon S3 log buckets used by the Shield Response Team (SRT) to access your Amazon Web Services account while assisting with attack mitigation.
- HTTP: `POST /` with `X-Amz-Target: AWSShield_20160616.DescribeDRTAccess`
- CLI: `aws shield describe-drt-access`
- boto3: `describe_drt_access` (client `shield`)
- IAM actions: `shield:DescribeDRTAccess`

Request (`DescribeDRTAccessRequest`):

(no members)

Response (`DescribeDRTAccessResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RoleArn` | string | length 1..2048; pattern `^arn:aws:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the role the SRT used to access your Amazon Web Services account. |
| `LogBucketList` | list<string> | length 0..10 | The list of Amazon S3 buckets accessed by the SRT. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeEmergencyContactSettings`

- A list of email addresses and phone numbers that the Shield Response Team (SRT) can use to contact you if you have proactive engagement enabled, for escalations to the SRT and to initiate proactive customer support.
- HTTP: `POST /` with `X-Amz-Target: AWSShield_20160616.DescribeEmergencyContactSettings`
- CLI: `aws shield describe-emergency-contact-settings`
- boto3: `describe_emergency_contact_settings` (client `shield`)
- IAM actions: `shield:DescribeEmergencyContactSettings`

Request (`DescribeEmergencyContactSettingsRequest`):

(no members)

Response (`DescribeEmergencyContactSettingsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EmergencyContactList` | list<[EmergencyContact](shapes-1.md#emergencycontact)> | length 0..10 | A list of email addresses and phone numbers that the Shield Response Team (SRT) can use to contact you if you have proactive engagement enabled, for escalations to the SRT and to initiate proactive customer support. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeProtection`

- Lists the details of a Protection object.
- HTTP: `POST /` with `X-Amz-Target: AWSShield_20160616.DescribeProtection`
- CLI: `aws shield describe-protection`
- boto3: `describe_protection` (client `shield`)
- IAM actions: `shield:DescribeProtection`

Request (`DescribeProtectionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProtectionId` | string | no | length 36..36; pattern `^[a-zA-Z0-9\\-]*$` | The unique identifier (ID) for the Protection object to describe. You must provide either the `ResourceArn` of the protected resource or the `ProtectionID` of the protection, but not both. |
| `ResourceArn` | string | no | length 1..2048; pattern `^arn:aws` | The ARN (Amazon Resource Name) of the protected Amazon Web Services resource. You must provide either the `ResourceArn` of the protected resource or the `ProtectionID` of the protection, but not both. |

Response (`DescribeProtectionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Protection` | [Protection](shapes-1.md#protection) |  | The Protection that you requested. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeProtectionGroup`

- Returns the specification for the specified protection group.
- HTTP: `POST /` with `X-Amz-Target: AWSShield_20160616.DescribeProtectionGroup`
- CLI: `aws shield describe-protection-group`
- boto3: `describe_protection_group` (client `shield`)
- IAM actions: `shield:DescribeProtectionGroup`

Request (`DescribeProtectionGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProtectionGroupId` | string | yes | length 1..36; pattern `^[a-zA-Z0-9\\-]*$` | The name of the protection group. You use this to identify the protection group in lists and to manage the protection group, for example to update, delete, or describe it. |

Response (`DescribeProtectionGroupResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ProtectionGroup` | [ProtectionGroup](shapes-1.md#protectiongroup) |  | A grouping of protected resources that you and Shield Advanced can monitor as a collective. This resource grouping improves the accuracy of detection and reduces false positives. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeSubscription`

- Provides details about the Shield Advanced subscription for an account.
- HTTP: `POST /` with `X-Amz-Target: AWSShield_20160616.DescribeSubscription`
- CLI: `aws shield describe-subscription`
- boto3: `describe_subscription` (client `shield`)
- IAM actions: `shield:DescribeSubscription`

Request (`DescribeSubscriptionRequest`):

(no members)

Response (`DescribeSubscriptionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Subscription` | [Subscription](shapes-1.md#subscription) |  | The Shield Advanced subscription details for an account. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DisableApplicationLayerAutomaticResponse`

- Disable the Shield Advanced automatic application layer DDoS mitigation feature for the protected resource. This stops Shield Advanced from creating, verifying, and applying WAF rules for attacks that it detects for the resource.
- HTTP: `POST /` with `X-Amz-Target: AWSShield_20160616.DisableApplicationLayerAutomaticResponse`
- CLI: `aws shield disable-application-layer-automatic-response`
- boto3: `disable_application_layer_automatic_response` (client `shield`)
- IAM actions: `shield:DisableApplicationLayerAutomaticResponse`

Request (`DisableApplicationLayerAutomaticResponseRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 1..2048; pattern `^arn:aws` | The ARN (Amazon Resource Name) of the protected resource. |

Response (`DisableApplicationLayerAutomaticResponseResponse`):

(no members)

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`OptimisticLockException`](shapes-1.md#optimisticlockexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DisableProactiveEngagement`

- Removes authorization from the Shield Response Team (SRT) to notify contacts about escalations to the SRT and to initiate proactive customer support.
- HTTP: `POST /` with `X-Amz-Target: AWSShield_20160616.DisableProactiveEngagement`
- CLI: `aws shield disable-proactive-engagement`
- boto3: `disable_proactive_engagement` (client `shield`)
- IAM actions: `shield:DisableProactiveEngagement`

Request (`DisableProactiveEngagementRequest`):

(no members)

Response (`DisableProactiveEngagementResponse`):

(no members)

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`OptimisticLockException`](shapes-1.md#optimisticlockexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DisassociateDRTLogBucket`

- Removes the Shield Response Team's (SRT) access to the specified Amazon S3 bucket containing the logs that you shared previously.
- HTTP: `POST /` with `X-Amz-Target: AWSShield_20160616.DisassociateDRTLogBucket`
- CLI: `aws shield disassociate-drt-log-bucket`
- boto3: `disassociate_drt_log_bucket` (client `shield`)
- IAM actions: `shield:DisassociateDRTLogBucket`

Request (`DisassociateDRTLogBucketRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LogBucket` | string | yes | length 3..63; pattern `^([a-z]\|(\d(?!\d{0,2}\.\d{1,3}\.\d{1,3}\.\d{1,3})))([a-z\d]\|(\.(?!(\.\|-)))\|(-(?!\.))){1,61}[a-z\d]$` | The Amazon S3 bucket that contains the logs that you want to share. |

Response (`DisassociateDRTLogBucketResponse`):

(no members)

Errors: [`AccessDeniedForDependencyException`](shapes-1.md#accessdeniedfordependencyexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`NoAssociatedRoleException`](shapes-1.md#noassociatedroleexception), [`OptimisticLockException`](shapes-1.md#optimisticlockexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DisassociateDRTRole`

- Removes the Shield Response Team's (SRT) access to your Amazon Web Services account.
- HTTP: `POST /` with `X-Amz-Target: AWSShield_20160616.DisassociateDRTRole`
- CLI: `aws shield disassociate-drt-role`
- boto3: `disassociate_drt_role` (client `shield`)
- IAM actions: `shield:DisassociateDRTRole`

Request (`DisassociateDRTRoleRequest`):

(no members)

Response (`DisassociateDRTRoleResponse`):

(no members)

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`OptimisticLockException`](shapes-1.md#optimisticlockexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DisassociateHealthCheck`

- Removes health-based detection from the Shield Advanced protection for a resource. Shield Advanced health-based detection uses the health of your Amazon Web Services resource to improve responsiveness and accuracy in attack detection and response.<br>You define the health check in Route 53 and then associate or disassociate it with your Shield Advanced protection. For more information, see [Shield Advanced Health-Based Detection](https://docs.aws.amazon.com/waf/latest/developerguide/ddos-overview.html#ddos-advanced-health-check-option) in the WAF Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: AWSShield_20160616.DisassociateHealthCheck`
- CLI: `aws shield disassociate-health-check`
- boto3: `disassociate_health_check` (client `shield`)
- IAM actions: `shield:DisassociateHealthCheck`

Request (`DisassociateHealthCheckRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProtectionId` | string | yes | length 36..36; pattern `^[a-zA-Z0-9\\-]*$` | The unique identifier (ID) for the Protection object to remove the health check association from. |
| `HealthCheckArn` | string | yes | length 1..2048; pattern `^arn:aws:route53:::healthcheck/\S{36}$` | The Amazon Resource Name (ARN) of the health check that is associated with the protection. |

Response (`DisassociateHealthCheckResponse`):

(no members)

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidResourceException`](shapes-1.md#invalidresourceexception), [`OptimisticLockException`](shapes-1.md#optimisticlockexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `EnableApplicationLayerAutomaticResponse`

- Enable the Shield Advanced automatic application layer DDoS mitigation for the protected resource.<br>Note:<br>This feature is available for Amazon CloudFront distributions and Application Load Balancers only.<br>This causes Shield Advanced to create, verify, and apply WAF rules for DDoS attacks that it detects for the resource. Shield Advanced applies the rules in a Shield rule group inside the web ACL that you've associated with the resource. For information about how automatic mitigation works and the requirements for using it, see [Shield Advanced automatic application layer DDoS mitigation](https://docs.aws.amazon.com/waf/latest/developerguide/ddos-advanced-automatic-app-layer-response.html).<br>Note:<br>Don't use this action to make changes to automatic mitigation settings when it's already enabled for a resource. Instead, use UpdateApplicationLayerAutomaticResponse.<br>To use this feature, you must associate a web ACL with the protected resource. The web ACL must be created using the latest version of WAF (v2). You can associate the web ACL through the Shield Advanced console at [https://console.aws.amazon.com/wafv2/shieldv2#/](https://console.aws.amazon.com/wafv2/shieldv2#/). For more information, see [Getting Started with Shield Advanced](https://docs.aws.amazon.com/waf/latest/developerguide/getting-started-ddos.html). You can also associate the web ACL to the resource through the WAF console or the WAF API, but you must manage Shield Advanced automatic mitigation through Shield Advanced. For information about WAF, see [WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/).
- HTTP: `POST /` with `X-Amz-Target: AWSShield_20160616.EnableApplicationLayerAutomaticResponse`
- CLI: `aws shield enable-application-layer-automatic-response`
- boto3: `enable_application_layer_automatic_response` (client `shield`)
- IAM actions: `shield:EnableApplicationLayerAutomaticResponse`

Request (`EnableApplicationLayerAutomaticResponseRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 1..2048; pattern `^arn:aws` | The ARN (Amazon Resource Name) of the protected resource. |
| `Action` | [ResponseAction](shapes-1.md#responseaction) | yes |  | Specifies the action setting that Shield Advanced should use in the WAF rules that it creates on behalf of the protected resource in response to DDoS attacks. You specify this as part of the configuration for the automatic application layer DDoS mitigation feature, when you enable or update automatic mitigation. Shield Advanced creates the WAF rules in a Shield Advanced-managed rule group, inside the web ACL that you have associated with the resource. |

Response (`EnableApplicationLayerAutomaticResponseResponse`):

(no members)

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitsExceededException`](shapes-1.md#limitsexceededexception), [`OptimisticLockException`](shapes-1.md#optimisticlockexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `EnableProactiveEngagement`

- Authorizes the Shield Response Team (SRT) to use email and phone to notify contacts about escalations to the SRT and to initiate proactive customer support.
- HTTP: `POST /` with `X-Amz-Target: AWSShield_20160616.EnableProactiveEngagement`
- CLI: `aws shield enable-proactive-engagement`
- boto3: `enable_proactive_engagement` (client `shield`)
- IAM actions: `shield:EnableProactiveEngagement`

Request (`EnableProactiveEngagementRequest`):

(no members)

Response (`EnableProactiveEngagementResponse`):

(no members)

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`OptimisticLockException`](shapes-1.md#optimisticlockexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetSubscriptionState`

- Returns the `SubscriptionState`, either `Active` or `Inactive`.
- HTTP: `POST /` with `X-Amz-Target: AWSShield_20160616.GetSubscriptionState`
- CLI: `aws shield get-subscription-state`
- boto3: `get_subscription_state` (client `shield`)
- IAM actions: `shield:GetSubscriptionState`

Request (`GetSubscriptionStateRequest`):

(no members)

Response (`GetSubscriptionStateResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SubscriptionState` | [SubscriptionState](shapes-1.md#subscriptionstate) |  | The status of the subscription. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception)

### `ListAttacks`

- Returns all ongoing DDoS attacks or all DDoS attacks during a specified time period.
- HTTP: `POST /` with `X-Amz-Target: AWSShield_20160616.ListAttacks`
- CLI: `aws shield list-attacks`
- boto3: `list_attacks` (client `shield`)
- IAM actions: `shield:ListAttacks`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `AttackSummaries`, pageSize `MaxResults`

Request (`ListAttacksRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArns` | list<string> | no |  | The ARNs (Amazon Resource Names) of the resources that were attacked. If you leave this blank, all applicable resources for this account will be included. |
| `StartTime` | [TimeRange](shapes-1.md#timerange) | no |  | The start of the time period for the attacks. This is a `timestamp` type. The request syntax listing for this call indicates a `number` type, but you can provide the time in any valid [timestamp format](https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-parameters-types.html#parameter-type-timestamp) setting. |
| `EndTime` | [TimeRange](shapes-1.md#timerange) | no |  | The end of the time period for the attacks. This is a `timestamp` type. The request syntax listing for this call indicates a `number` type, but you can provide the time in any valid [timestamp format](https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-parameters-types.html#parameter-type-timestamp) setting. |
| `NextToken` | string | no | length 1..4096; pattern `^.*$` | When you request a list of objects from Shield Advanced, if the response does not include all of the remaining available objects, Shield Advanced includes a `NextToken` value in the response. You can retrieve the next batch of objects by requesting the list again and providing the token that was returned by the prior call in your request.<br>You can indicate the maximum number of objects that you want Shield Advanced to return for a single call with the `MaxResults` setting. Shield Advanced will not return more than `MaxResults` objects, but may return fewer, even if more objects are still available.<br>Whenever more objects remain that Shield Advanced has not yet returned to you, the response will include a `NextToken` value.<br>On your first call to a list operation, leave this setting empty. |
| `MaxResults` | integer | no | range 0..10000 | The greatest number of objects that you want Shield Advanced to return to the list request. Shield Advanced might return fewer objects than you indicate in this setting, even if more objects are available. If there are more objects remaining, Shield Advanced will always also return a `NextToken` value in the response.<br>The default setting is 20. |

Response (`ListAttacksResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AttackSummaries` | list<[AttackSummary](shapes-1.md#attacksummary)> |  | The attack information for the specified time range. |
| `NextToken` | string | length 1..4096; pattern `^.*$` | When you request a list of objects from Shield Advanced, if the response does not include all of the remaining available objects, Shield Advanced includes a `NextToken` value in the response. You can retrieve the next batch of objects by requesting the list again and providing the token that was returned by the prior call in your request.<br>You can indicate the maximum number of objects that you want Shield Advanced to return for a single call with the `MaxResults` setting. Shield Advanced will not return more than `MaxResults` objects, but may return fewer, even if more objects are still available.<br>Whenever more objects remain that Shield Advanced has not yet returned to you, the response will include a `NextToken` value. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception)

### `ListProtectionGroups`

- Retrieves ProtectionGroup objects for the account. You can retrieve all protection groups or you can provide filtering criteria and retrieve just the subset of protection groups that match the criteria.
- HTTP: `POST /` with `X-Amz-Target: AWSShield_20160616.ListProtectionGroups`
- CLI: `aws shield list-protection-groups`
- boto3: `list_protection_groups` (client `shield`)
- IAM actions: `shield:ListProtectionGroups`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListProtectionGroupsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 1..4096; pattern `^.*$` | When you request a list of objects from Shield Advanced, if the response does not include all of the remaining available objects, Shield Advanced includes a `NextToken` value in the response. You can retrieve the next batch of objects by requesting the list again and providing the token that was returned by the prior call in your request.<br>You can indicate the maximum number of objects that you want Shield Advanced to return for a single call with the `MaxResults` setting. Shield Advanced will not return more than `MaxResults` objects, but may return fewer, even if more objects are still available.<br>Whenever more objects remain that Shield Advanced has not yet returned to you, the response will include a `NextToken` value.<br>On your first call to a list operation, leave this setting empty. |
| `MaxResults` | integer | no | range 0..10000 | The greatest number of objects that you want Shield Advanced to return to the list request. Shield Advanced might return fewer objects than you indicate in this setting, even if more objects are available. If there are more objects remaining, Shield Advanced will always also return a `NextToken` value in the response.<br>The default setting is 20. |
| `InclusionFilters` | [InclusionProtectionGroupFilters](shapes-1.md#inclusionprotectiongroupfilters) | no |  | Narrows the set of protection groups that the call retrieves. You can retrieve a single protection group by its name and you can retrieve all protection groups that are configured with specific pattern or aggregation settings. You can provide up to one criteria per filter type. Shield Advanced returns the protection groups that exactly match all of the search criteria that you provide. |

Response (`ListProtectionGroupsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ProtectionGroups` | list<[ProtectionGroup](shapes-1.md#protectiongroup)> |  |  |
| `NextToken` | string | length 1..4096; pattern `^.*$` | When you request a list of objects from Shield Advanced, if the response does not include all of the remaining available objects, Shield Advanced includes a `NextToken` value in the response. You can retrieve the next batch of objects by requesting the list again and providing the token that was returned by the prior call in your request.<br>You can indicate the maximum number of objects that you want Shield Advanced to return for a single call with the `MaxResults` setting. Shield Advanced will not return more than `MaxResults` objects, but may return fewer, even if more objects are still available.<br>Whenever more objects remain that Shield Advanced has not yet returned to you, the response will include a `NextToken` value. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidPaginationTokenException`](shapes-1.md#invalidpaginationtokenexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListProtections`

- Retrieves Protection objects for the account. You can retrieve all protections or you can provide filtering criteria and retrieve just the subset of protections that match the criteria.
- HTTP: `POST /` with `X-Amz-Target: AWSShield_20160616.ListProtections`
- CLI: `aws shield list-protections`
- boto3: `list_protections` (client `shield`)
- IAM actions: `shield:ListProtections`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Protections`, pageSize `MaxResults`

Request (`ListProtectionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 1..4096; pattern `^.*$` | When you request a list of objects from Shield Advanced, if the response does not include all of the remaining available objects, Shield Advanced includes a `NextToken` value in the response. You can retrieve the next batch of objects by requesting the list again and providing the token that was returned by the prior call in your request.<br>You can indicate the maximum number of objects that you want Shield Advanced to return for a single call with the `MaxResults` setting. Shield Advanced will not return more than `MaxResults` objects, but may return fewer, even if more objects are still available.<br>Whenever more objects remain that Shield Advanced has not yet returned to you, the response will include a `NextToken` value.<br>On your first call to a list operation, leave this setting empty. |
| `MaxResults` | integer | no | range 0..10000 | The greatest number of objects that you want Shield Advanced to return to the list request. Shield Advanced might return fewer objects than you indicate in this setting, even if more objects are available. If there are more objects remaining, Shield Advanced will always also return a `NextToken` value in the response.<br>The default setting is 20. |
| `InclusionFilters` | [InclusionProtectionFilters](shapes-1.md#inclusionprotectionfilters) | no |  | Narrows the set of protections that the call retrieves. You can retrieve a single protection by providing its name or the ARN (Amazon Resource Name) of its protected resource. You can also retrieve all protections for a specific resource type. You can provide up to one criteria per filter type. Shield Advanced returns protections that exactly match all of the filter criteria that you provide. |

Response (`ListProtectionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Protections` | list<[Protection](shapes-1.md#protection)> |  | The array of enabled Protection objects. |
| `NextToken` | string | length 1..4096; pattern `^.*$` | When you request a list of objects from Shield Advanced, if the response does not include all of the remaining available objects, Shield Advanced includes a `NextToken` value in the response. You can retrieve the next batch of objects by requesting the list again and providing the token that was returned by the prior call in your request.<br>You can indicate the maximum number of objects that you want Shield Advanced to return for a single call with the `MaxResults` setting. Shield Advanced will not return more than `MaxResults` objects, but may return fewer, even if more objects are still available.<br>Whenever more objects remain that Shield Advanced has not yet returned to you, the response will include a `NextToken` value. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidPaginationTokenException`](shapes-1.md#invalidpaginationtokenexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListResourcesInProtectionGroup`

- Retrieves the resources that are included in the protection group.
- HTTP: `POST /` with `X-Amz-Target: AWSShield_20160616.ListResourcesInProtectionGroup`
- CLI: `aws shield list-resources-in-protection-group`
- boto3: `list_resources_in_protection_group` (client `shield`)
- IAM actions: `shield:ListResourcesInProtectionGroup`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListResourcesInProtectionGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProtectionGroupId` | string | yes | length 1..36; pattern `^[a-zA-Z0-9\\-]*$` | The name of the protection group. You use this to identify the protection group in lists and to manage the protection group, for example to update, delete, or describe it. |
| `NextToken` | string | no | length 1..4096; pattern `^.*$` | When you request a list of objects from Shield Advanced, if the response does not include all of the remaining available objects, Shield Advanced includes a `NextToken` value in the response. You can retrieve the next batch of objects by requesting the list again and providing the token that was returned by the prior call in your request.<br>You can indicate the maximum number of objects that you want Shield Advanced to return for a single call with the `MaxResults` setting. Shield Advanced will not return more than `MaxResults` objects, but may return fewer, even if more objects are still available.<br>Whenever more objects remain that Shield Advanced has not yet returned to you, the response will include a `NextToken` value.<br>On your first call to a list operation, leave this setting empty. |
| `MaxResults` | integer | no | range 0..10000 | The greatest number of objects that you want Shield Advanced to return to the list request. Shield Advanced might return fewer objects than you indicate in this setting, even if more objects are available. If there are more objects remaining, Shield Advanced will always also return a `NextToken` value in the response.<br>The default setting is 20. |

Response (`ListResourcesInProtectionGroupResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResourceArns` | list<string> |  | The Amazon Resource Names (ARNs) of the resources that are included in the protection group. |
| `NextToken` | string | length 1..4096; pattern `^.*$` | When you request a list of objects from Shield Advanced, if the response does not include all of the remaining available objects, Shield Advanced includes a `NextToken` value in the response. You can retrieve the next batch of objects by requesting the list again and providing the token that was returned by the prior call in your request.<br>You can indicate the maximum number of objects that you want Shield Advanced to return for a single call with the `MaxResults` setting. Shield Advanced will not return more than `MaxResults` objects, but may return fewer, even if more objects are still available.<br>Whenever more objects remain that Shield Advanced has not yet returned to you, the response will include a `NextToken` value. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidPaginationTokenException`](shapes-1.md#invalidpaginationtokenexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListTagsForResource`

- Gets information about Amazon Web Services tags for a specified Amazon Resource Name (ARN) in Shield.
- HTTP: `POST /` with `X-Amz-Target: AWSShield_20160616.ListTagsForResource`
- CLI: `aws shield list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `shield`)
- IAM actions: `shield:ListTagsForResource`

Request (`ListTagsForResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 1..2048; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the resource to get tags for. |

Response (`ListTagsForResourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Tags` | list<[Tag](shapes-1.md#tag)> | length 0..200 | A list of tag key and value pairs associated with the specified resource. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidResourceException`](shapes-1.md#invalidresourceexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `TagResource`

- Adds or updates tags for a resource in Shield.
- HTTP: `POST /` with `X-Amz-Target: AWSShield_20160616.TagResource`
- CLI: `aws shield tag-resource`
- boto3: `tag_resource` (client `shield`)
- IAM actions: `shield:TagResource`

Request (`TagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 1..2048; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the resource that you want to add or update tags for. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | yes | length 0..200 | The tags that you want to modify or add to the resource. |

Response (`TagResourceResponse`):

(no members)

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidResourceException`](shapes-1.md#invalidresourceexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `UntagResource`

- Removes tags from a resource in Shield.
- HTTP: `POST /` with `X-Amz-Target: AWSShield_20160616.UntagResource`
- CLI: `aws shield untag-resource`
- boto3: `untag_resource` (client `shield`)
- IAM actions: `shield:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 1..2048; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the resource that you want to remove tags from. |
| `TagKeys` | list<string> | yes | length 0..200 | The tag key for each tag that you want to remove from the resource. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidResourceException`](shapes-1.md#invalidresourceexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `UpdateApplicationLayerAutomaticResponse`

- Updates an existing Shield Advanced automatic application layer DDoS mitigation configuration for the specified resource.
- HTTP: `POST /` with `X-Amz-Target: AWSShield_20160616.UpdateApplicationLayerAutomaticResponse`
- CLI: `aws shield update-application-layer-automatic-response`
- boto3: `update_application_layer_automatic_response` (client `shield`)
- IAM actions: `shield:UpdateApplicationLayerAutomaticResponse`

Request (`UpdateApplicationLayerAutomaticResponseRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 1..2048; pattern `^arn:aws` | The ARN (Amazon Resource Name) of the resource. |
| `Action` | [ResponseAction](shapes-1.md#responseaction) | yes |  | Specifies the action setting that Shield Advanced should use in the WAF rules that it creates on behalf of the protected resource in response to DDoS attacks. You specify this as part of the configuration for the automatic application layer DDoS mitigation feature, when you enable or update automatic mitigation. Shield Advanced creates the WAF rules in a Shield Advanced-managed rule group, inside the web ACL that you have associated with the resource. |

Response (`UpdateApplicationLayerAutomaticResponseResponse`):

(no members)

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`OptimisticLockException`](shapes-1.md#optimisticlockexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `UpdateEmergencyContactSettings`

- Updates the details of the list of email addresses and phone numbers that the Shield Response Team (SRT) can use to contact you if you have proactive engagement enabled, for escalations to the SRT and to initiate proactive customer support.
- HTTP: `POST /` with `X-Amz-Target: AWSShield_20160616.UpdateEmergencyContactSettings`
- CLI: `aws shield update-emergency-contact-settings`
- boto3: `update_emergency_contact_settings` (client `shield`)
- IAM actions: `shield:UpdateEmergencyContactSettings`

Request (`UpdateEmergencyContactSettingsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EmergencyContactList` | list<[EmergencyContact](shapes-1.md#emergencycontact)> | no | length 0..10 | A list of email addresses and phone numbers that the Shield Response Team (SRT) can use to contact you if you have proactive engagement enabled, for escalations to the SRT and to initiate proactive customer support.<br>If you have proactive engagement enabled, the contact list must include at least one phone number. |

Response (`UpdateEmergencyContactSettingsResponse`):

(no members)

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`OptimisticLockException`](shapes-1.md#optimisticlockexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `UpdateProtectionGroup`

- Updates an existing protection group. A protection group is a grouping of protected resources so they can be handled as a collective. This resource grouping improves the accuracy of detection and reduces false positives.
- HTTP: `POST /` with `X-Amz-Target: AWSShield_20160616.UpdateProtectionGroup`
- CLI: `aws shield update-protection-group`
- boto3: `update_protection_group` (client `shield`)
- IAM actions: `shield:UpdateProtectionGroup`

Request (`UpdateProtectionGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProtectionGroupId` | string | yes | length 1..36; pattern `^[a-zA-Z0-9\\-]*$` | The name of the protection group. You use this to identify the protection group in lists and to manage the protection group, for example to update, delete, or describe it. |
| `Aggregation` | [ProtectionGroupAggregation](shapes-1.md#protectiongroupaggregation) | yes |  | Defines how Shield combines resource data for the group in order to detect, mitigate, and report events.<br>- Sum - Use the total traffic across the group. This is a good choice for most cases. Examples include Elastic IP addresses for EC2 instances that scale manually or automatically.<br>- Mean - Use the average of the traffic across the group. This is a good choice for resources that share traffic uniformly. Examples include accelerators and load balancers.<br>- Max - Use the highest traffic from each resource. This is useful for resources that don't share traffic and for resources that share that traffic in a non-uniform way. Examples include Amazon CloudFront distributions and origin resources for CloudFront distributions. |
| `Pattern` | [ProtectionGroupPattern](shapes-1.md#protectiongrouppattern) | yes |  | The criteria to use to choose the protected resources for inclusion in the group. You can include all resources that have protections, provide a list of resource Amazon Resource Names (ARNs), or include all resources of a specified resource type. |
| `ResourceType` | [ProtectedResourceType](shapes-1.md#protectedresourcetype) | no |  | The resource type to include in the protection group. All protected resources of this type are included in the protection group. You must set this when you set `Pattern` to `BY_RESOURCE_TYPE` and you must not set it for any other `Pattern` setting. |
| `Members` | list<string> | no | length 0..10000 | The Amazon Resource Names (ARNs) of the resources to include in the protection group. You must set this when you set `Pattern` to `ARBITRARY` and you must not set it for any other `Pattern` setting. |

Response (`UpdateProtectionGroupResponse`):

(no members)

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`OptimisticLockException`](shapes-1.md#optimisticlockexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `UpdateSubscription`

- Updates the details of an existing subscription. Only enter values for parameters you want to change. Empty parameters are not updated.<br>Note:<br>For accounts that are members of an Organizations organization, Shield Advanced subscriptions are billed against the organization's payer account, regardless of whether the payer account itself is subscribed.
- HTTP: `POST /` with `X-Amz-Target: AWSShield_20160616.UpdateSubscription`
- CLI: `aws shield update-subscription`
- boto3: `update_subscription` (client `shield`)
- IAM actions: `shield:UpdateSubscription`

Request (`UpdateSubscriptionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoRenew` | [AutoRenew](shapes-1.md#autorenew) | no |  | When you initally create a subscription, `AutoRenew` is set to `ENABLED`. If `ENABLED`, the subscription will be automatically renewed at the end of the existing subscription period. You can change this by submitting an `UpdateSubscription` request. If the `UpdateSubscription` request does not included a value for `AutoRenew`, the existing value for `AutoRenew` remains unchanged. |

Response (`UpdateSubscriptionResponse`):

(no members)

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LockedSubscriptionException`](shapes-1.md#lockedsubscriptionexception), [`OptimisticLockException`](shapes-1.md#optimisticlockexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/shield/service/2016-06-02/shield-2016-06-02.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: the operation `DeleteSubscription` is marked deprecated in the Smithy model (`smithy.api#deprecated`, no message).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_shield.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/shield/2016-06-02/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/shield/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
