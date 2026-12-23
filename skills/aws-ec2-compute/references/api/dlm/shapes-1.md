---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/dlm/service/2018-01-12/dlm-2018-01-12.json
---

# Amazon Data Lifecycle Manager data types (dlm)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `dlm`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/dlm/service/2018-01-12/dlm-2018-01-12.json#L848-L858 (shape `EventSourceValues`, lines 848-858 of the model file, verbatim):

```json
    "com.amazonaws.dlm#EventSourceValues": {
      "type": "enum",
      "members": {
        "MANAGED_CWE": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "MANAGED_CWE"
          }
        }
      }
    },
```

## Options / Props

### Action

- Kind: structure
- [Event-based policies only] Specifies an action for an event-based policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 0..120; pattern `^[0-9A-Za-z _-]+$` | A descriptive name for the action. |
| `CrossRegionCopy` | list<[CrossRegionCopyAction](shapes-1.md#crossregioncopyaction)> | yes | length 0..3 | The rule for copying shared snapshots across Regions. |

### ArchiveRetainRule

- Kind: structure
- [Custom snapshot policies only] Specifies information about the archive storage tier retention period.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RetentionArchiveTier` | [RetentionArchiveTier](shapes-1.md#retentionarchivetier) | yes |  | Information about retention period in the Amazon EBS Snapshots Archive. For more information, see [Archive Amazon EBS snapshots](https://docs.aws.amazon.com/AWSEC2/latest/WindowsGuide/snapshot-archive.html). |

### ArchiveRule

- Kind: structure
- [Custom snapshot policies only] Specifies a snapshot archiving rule for a schedule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RetainRule` | [ArchiveRetainRule](shapes-1.md#archiveretainrule) | yes |  | Information about the retention period for the snapshot archiving rule. |

### CopyInterval

- Kind: structure
- [MultiAvailabilityZone policies only] Specifies the interval at which the policy copies snapshots to the destination Regions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Interval` | integer | yes | range 1.. | The interval between copies, in the unit that you specify for `IntervalUnit`. |
| `IntervalUnit` | [CopyIntervalUnitValues](shapes-1.md#copyintervalunitvalues) | yes |  | The unit of time for the copy interval.<br>- `HOURS`; The interval is specified in hours.<br>- `DAYS`; The interval is specified in days. |

### CopyIntervalUnitValues

- Kind: enum

| Value | Description |
|---|---|
| `HOURS` |  |
| `DAYS` |  |

### CreateRule

- Kind: structure
- [Custom snapshot and AMI policies only] Specifies when the policy should create snapshots or AMIs.<br>Note:<br>- You must specify either CronExpression, or Interval, IntervalUnit, and Times.<br>- If you need to specify an [ArchiveRule](https://docs.aws.amazon.com/dlm/latest/APIReference/API_ArchiveRule.html) for the schedule, then you must specify a creation frequency of at least 28 days.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Location` | [LocationValues](shapes-1.md#locationvalues) | no |  | [Custom snapshot policies only] Specifies the destination for snapshots created by the policy. The allowed destinations depend on the location of the targeted resources.<br>- If the policy targets resources in a Region, then you must create snapshots in the same Region as the source resource.<br>- If the policy targets resources in a Local Zone, you can create snapshots in the same Local Zone or in its parent Region.<br>- If the policy targets resources on an Outpost, then you can create snapshots on the same Outpost or in its parent Region.<br>Specify one of the following values:<br>- To create snapshots in the same Region as the source resource, specify `CLOUD`.<br>- To create snapshots in the same Local Zone as the source resource, specify `LOCAL_ZONE`.<br>- To create snapshots on the same Outpost as the source resource, specify `OUTPOST_LOCAL`.<br>Default: `CLOUD` |
| `Interval` | integer | no | range 1.. | The interval between snapshots. The supported values are 1, 2, 3, 4, 6, 8, 12, and 24. |
| `IntervalUnit` | [IntervalUnitValues](shapes-1.md#intervalunitvalues) | no |  | The interval unit. |
| `Times` | list<string> | no | length 0..1 | The time, in UTC, to start the operation. The supported format is hh:mm.<br>The operation occurs within a one-hour window following the specified time. If you do not specify a time, Amazon Data Lifecycle Manager selects a time within the next 24 hours. |
| `CronExpression` | string | no | length 17..106; pattern `^cron\([^\n]{11,100}\)$` | The schedule, as a Cron expression. The schedule interval must be between 1 hour and 1 year. For more information, see the [Cron and rate expressions](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-scheduled-rule-pattern.html) in the Amazon EventBridge User Guide. |
| `Scripts` | list<[Script](shapes-1.md#script)> | no | length 0..1 | [Custom snapshot policies that target instances only] Specifies pre and/or post scripts for a snapshot lifecycle policy that targets instances. This is useful for creating application-consistent snapshots, or for performing specific administrative tasks before or after Amazon Data Lifecycle Manager initiates snapshot creation.<br>For more information, see [Automating application-consistent snapshots with pre and post scripts](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/automate-app-consistent-backups.html). |

### CrossRegionCopyAction

- Kind: structure
- [Event-based policies only] Specifies a cross-Region copy action for event-based policies.<br>Note:<br>To specify a cross-Region copy rule for snapshot and AMI policies, use [CrossRegionCopyRule](https://docs.aws.amazon.com/dlm/latest/APIReference/API_CrossRegionCopyRule.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Target` | string | yes | length 0..2048; pattern `^[\w:\-\/\*]+$` | The target Region. |
| `EncryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | yes |  | The encryption settings for the copied snapshot. |
| `RetainRule` | [CrossRegionCopyRetainRule](shapes-1.md#crossregioncopyretainrule) | no |  |  |

### CrossRegionCopyConfiguration

- Kind: structure
- [MultiAvailabilityZone policies only] Specifies the cross-Region copy settings for a MultiAvailabilityZone policy, including the copy interval and destination Regions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CopyInterval` | [CopyInterval](shapes-1.md#copyinterval) | no |  | Specifies how often the policy copies snapshots to the destination Regions. The first cross-Region copy is created after the first snapshot of the volume completes in-region. After that, the policy copies cross-Region at the specified interval, each time copying the most recent completed snapshot of the volume. |
| `Destinations` | list<[CrossRegionCopyTarget](shapes-1.md#crossregioncopytarget)> | no | length 1..3 | The destination Regions for the snapshot copies, specified as a list of `CrossRegionCopyTarget`. You can specify up to 3 destinations. You can specify each Region only once, and you can't specify the Region in which the policy is created. |

### CrossRegionCopyDeprecateRule

- Kind: structure
- [Custom AMI policies only] Specifies an AMI deprecation rule for cross-Region AMI copies created by an AMI policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Interval` | integer | no | range 1.. | The period after which to deprecate the cross-Region AMI copies. The period must be less than or equal to the cross-Region AMI copy retention period, and it can't be greater than 10 years. This is equivalent to 120 months, 520 weeks, or 3650 days. |
| `IntervalUnit` | [RetentionIntervalUnitValues](shapes-1.md#retentionintervalunitvalues) | no |  | The unit of time in which to measure the Interval. For example, to deprecate a cross-Region AMI copy after 3 months, specify `Interval=3` and `IntervalUnit=MONTHS`. |

### CrossRegionCopyRetainRule

- Kind: structure
- Specifies a retention rule for cross-Region snapshot copies created by snapshot or event-based policies, or cross-Region AMI copies created by AMI policies. After the retention period expires, the cross-Region copy is deleted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Interval` | integer | no | range 1.. | The amount of time to retain a cross-Region snapshot or AMI copy. The maximum is 100 years. This is equivalent to 1200 months, 5200 weeks, or 36500 days. |
| `IntervalUnit` | [RetentionIntervalUnitValues](shapes-1.md#retentionintervalunitvalues) | no |  | The unit of time for time-based retention. For example, to retain a cross-Region copy for 3 months, specify `Interval=3` and `IntervalUnit=MONTHS`. |

### CrossRegionCopyRule

- Kind: structure
- [Custom snapshot and AMI policies only] Specifies a cross-Region copy rule for a snapshot and AMI policies.<br>Note:<br>To specify a cross-Region copy action for event-based polices, use [CrossRegionCopyAction](https://docs.aws.amazon.com/dlm/latest/APIReference/API_CrossRegionCopyAction.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TargetRegion` | string | no | length 0..16; pattern `^([a-z]+-){2,3}\d$` | Note:<br>Use this parameter for AMI policies only. For snapshot policies, use Target instead. For snapshot policies created before the Target parameter was introduced, this parameter indicates the target Region for snapshot copies.<br>[Custom AMI policies only] The target Region or the Amazon Resource Name (ARN) of the target Outpost for the snapshot copies. |
| `Target` | string | no | length 0..2048; pattern `^[\w:\-\/\*]+$` | Note:<br>Use this parameter for snapshot policies only. For AMI policies, use TargetRegion instead.<br>[Custom snapshot policies only] The target Region or the Amazon Resource Name (ARN) of the target Outpost for the snapshot copies. |
| `Encrypted` | boolean | yes |  | To encrypt a copy of an unencrypted snapshot if encryption by default is not enabled, enable encryption using this parameter. Copies of encrypted snapshots are encrypted, even if this parameter is false or if encryption by default is not enabled. |
| `CmkArn` | string | no | length 0..2048; pattern `^arn:aws(-[a-z]{1,4}){0,2}:kms:([a-z]+-){2,3}\d:\d+:key/` | The Amazon Resource Name (ARN) of the KMS key to use for EBS encryption. If this parameter is not specified, the default KMS key for the account is used. |
| `CopyTags` | boolean | no |  | Indicates whether to copy all user-defined tags from the source snapshot or AMI to the cross-Region copy. |
| `RetainRule` | [CrossRegionCopyRetainRule](shapes-1.md#crossregioncopyretainrule) | no |  | The retention rule that indicates how long the cross-Region snapshot or AMI copies are to be retained in the destination Region. |
| `DeprecateRule` | [CrossRegionCopyDeprecateRule](shapes-1.md#crossregioncopydeprecaterule) | no |  | [Custom AMI policies only] The AMI deprecation rule for cross-Region AMI copies created by the rule. |

### CrossRegionCopyTarget

- Kind: structure
- [Default and MultiAvailabilityZone policies only] Specifies a destination Region for cross-Region copy actions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TargetRegion` | string | no | length 0..16; pattern `^([a-z]+-){2,3}\d$` | The target Region, for example `us-east-1`. |

### DefaultPoliciesTypeValues

- Kind: enum

| Value | Description |
|---|---|
| `VOLUME` |  |
| `INSTANCE` |  |
| `ALL` |  |

### DefaultPolicyTypeValues

- Kind: enum

| Value | Description |
|---|---|
| `VOLUME` |  |
| `INSTANCE` |  |

### DeprecateRule

- Kind: structure
- [Custom AMI policies only] Specifies an AMI deprecation rule for AMIs created by an AMI lifecycle policy.<br>For age-based schedules, you must specify Interval and IntervalUnit. For count-based schedules, you must specify Count.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Count` | integer | no | range 1..1000 | If the schedule has a count-based retention rule, this parameter specifies the number of oldest AMIs to deprecate. The count must be less than or equal to the schedule's retention count, and it can't be greater than 1000. |
| `Interval` | integer | no | range 1.. | If the schedule has an age-based retention rule, this parameter specifies the period after which to deprecate AMIs created by the schedule. The period must be less than or equal to the schedule's retention period, and it can't be greater than 10 years. This is equivalent to 120 months, 520 weeks, or 3650 days. |
| `IntervalUnit` | [RetentionIntervalUnitValues](shapes-1.md#retentionintervalunitvalues) | no |  | The unit of time in which to measure the Interval. |

### EncryptionConfiguration

- Kind: structure
- [Event-based policies only] Specifies the encryption settings for cross-Region snapshot copies created by event-based policies.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Encrypted` | boolean | yes |  | To encrypt a copy of an unencrypted snapshot when encryption by default is not enabled, enable encryption using this parameter. Copies of encrypted snapshots are encrypted, even if this parameter is false or when encryption by default is not enabled. |
| `CmkArn` | string | no | length 0..2048; pattern `^arn:aws(-[a-z]{1,4}){0,2}:kms:([a-z]+-){2,3}\d:\d+:key/` | The Amazon Resource Name (ARN) of the KMS key to use for EBS encryption. If this parameter is not specified, the default KMS key for the account is used. |

### EventParameters

- Kind: structure
- [Event-based policies only] Specifies an event that activates an event-based policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EventType` | [EventTypeValues](shapes-1.md#eventtypevalues) | yes |  | The type of event. Currently, only snapshot sharing events are supported. |
| `SnapshotOwner` | list<string> | yes | length 0..50 | The IDs of the Amazon Web Services accounts that can trigger policy by sharing snapshots with your account. The policy only runs if one of the specified Amazon Web Services accounts shares a snapshot with your account. |
| `DescriptionRegex` | string | yes | length 0..1000; pattern `^[\p{all}]*$` | The snapshot description that can trigger the policy. The description pattern is specified using a regular expression. The policy runs only if a snapshot with a description that matches the specified pattern is shared with your account.<br>For example, specifying `^.*Created for policy: policy-1234567890abcdef0.*$` configures the policy to run only if snapshots created by policy `policy-1234567890abcdef0` are shared with your account. |

### EventSource

- Kind: structure
- [Event-based policies only] Specifies an event that activates an event-based policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [EventSourceValues](shapes-1.md#eventsourcevalues) | yes |  | The source of the event. Currently only managed Amazon EventBridge (formerly known as Amazon CloudWatch) events are supported. |
| `Parameters` | [EventParameters](shapes-1.md#eventparameters) | no |  | Information about the event. |

### EventSourceValues

- Kind: enum

| Value | Description |
|---|---|
| `MANAGED_CWE` |  |

### EventTypeValues

- Kind: enum

| Value | Description |
|---|---|
| `shareSnapshot` |  |

### Exclusions

- Kind: structure
- [Default and MultiAvailabilityZone policies only] Specifies exclusion parameters for volumes or instances for which you do not want to create snapshots or AMIs. The policy will not create snapshots or AMIs for target resources that match any of the specified exclusion parameters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExcludeBootVolumes` | boolean | no |  | [Default and MultiAvailabilityZone policies for EBS snapshots only] Indicates whether to exclude volumes that are attached to instances as the boot volume. If you exclude boot volumes, only volumes attached as data (non-boot) volumes will be backed up by the policy. To exclude boot volumes, specify `true`. |
| `ExcludeVolumeTypes` | list<string> | no | length 0..6 | [Default and MultiAvailabilityZone policies for EBS snapshots only] Specifies the volume types to exclude. Volumes of the specified types will not be targeted by the policy. |
| `ExcludeTags` | list<[Tag](shapes-1.md#tag)> | no | length 0..50 | [Default and MultiAvailabilityZone policies only] Specifies the tags of the volumes or instances to exclude. Resources that have any of the specified tags are not targeted by the policy. |

### ExecutionHandlerServiceValues

- Kind: enum

| Value | Description |
|---|---|
| `AWS_SYSTEMS_MANAGER` |  |

### FastRestoreRule

- Kind: structure
- [Custom snapshot policies only] Specifies a rule for enabling fast snapshot restore for snapshots created by snapshot policies. You can enable fast snapshot restore based on either a count or a time interval.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Count` | integer | no | range 1..1000 | The number of snapshots to be enabled with fast snapshot restore. |
| `Interval` | integer | no | range 1.. | The amount of time to enable fast snapshot restore. The maximum is 100 years. This is equivalent to 1200 months, 5200 weeks, or 36500 days. |
| `IntervalUnit` | [RetentionIntervalUnitValues](shapes-1.md#retentionintervalunitvalues) | no |  | The unit of time for enabling fast snapshot restore. |
| `AvailabilityZones` | list<string> | no | length 1..10 | The Availability Zones in which to enable fast snapshot restore. |
| `AvailabilityZoneIds` | list<string> | no | length 1..10 | The Availability Zone Ids in which to enable fast snapshot restore. |

### GettablePolicyStateValues

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |
| `ERROR` |  |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- The service failed in an unexpected way.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `Code` | string | no |  |  |

### IntervalUnitValues

- Kind: enum

| Value | Description |
|---|---|
| `HOURS` |  |

### InvalidRequestException

- Kind: structure (error, client, HTTP 400)
- Bad request. The request is missing required parameters or has invalid parameters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `Code` | string | no |  |  |
| `RequiredParameters` | list<string> | no |  | The request omitted one or more required parameters. |
| `MutuallyExclusiveParameters` | list<string> | no |  | The request included parameters that cannot be provided together. |

### LifecyclePolicy

- Kind: structure
- Information about a lifecycle policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicyId` | string | no | length 0..64; pattern `^policy-[a-f0-9]+$` | The identifier of the lifecycle policy. |
| `Description` | string | no | length 0..500; pattern `^[0-9A-Za-z _-]+$` | The description of the lifecycle policy. |
| `State` | [GettablePolicyStateValues](shapes-1.md#gettablepolicystatevalues) | no |  | The activation state of the lifecycle policy. |
| `StatusMessage` | string | no | length 0..500; pattern `^[\p{all}]*$` | The description of the status. |
| `ExecutionRoleArn` | string | no | length 0..2048; pattern `^arn:aws(-[a-z]{1,4}){0,2}:iam::\d+:role/` | The Amazon Resource Name (ARN) of the IAM role used to run the operations specified by the lifecycle policy. |
| `DateCreated` | timestamp | no |  | The local date and time when the lifecycle policy was created. |
| `DateModified` | timestamp | no |  | The local date and time when the lifecycle policy was last modified. |
| `PolicyDetails` | [PolicyDetails](shapes-1.md#policydetails) | no |  | The configuration of the lifecycle policy |
| `Tags` | map<string, string> | no | length 1..200 | The tags. |
| `PolicyArn` | string | no | length 0..2048; pattern `^arn:aws(-[a-z]{1,4}){0,2}:dlm:[A-Za-z0-9_/.-]{0,63}:\d+:policy/[0-9A-Za-z_-]{1,128}$` | The Amazon Resource Name (ARN) of the policy. |
| `DefaultPolicy` | boolean | no |  | Indicates whether the policy is a default lifecycle policy or a custom lifecycle policy.<br>- `true` - the policy is a default policy.<br>- `false` - the policy is a custom policy or a MultiAvailabilityZone policy. |
| `PolicyClass` | [PolicyClassValues](shapes-1.md#policyclassvalues) | no |  | The class of the lifecycle policy. Returned only for policies that have a class. Currently, the only value returned is `MULTI_AVAILABILITY_ZONE_POLICY`. |

### LifecyclePolicySummary

- Kind: structure
- Summary information about a lifecycle policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicyId` | string | no | length 0..64; pattern `^policy-[a-f0-9]+$` | The identifier of the lifecycle policy. |
| `Description` | string | no | length 0..500; pattern `^[0-9A-Za-z _-]+$` | The description of the lifecycle policy. |
| `State` | [GettablePolicyStateValues](shapes-1.md#gettablepolicystatevalues) | no |  | The activation state of the lifecycle policy. |
| `Tags` | map<string, string> | no | length 1..200 | The tags. |
| `PolicyType` | [PolicyTypeValues](shapes-1.md#policytypevalues) | no |  | The type of policy. `EBS_SNAPSHOT_MANAGEMENT` indicates that the policy manages the lifecycle of Amazon EBS snapshots. `IMAGE_MANAGEMENT` indicates that the policy manages the lifecycle of EBS-backed AMIs. `EVENT_BASED_POLICY` indicates that the policy automates cross-account snapshot copies for snapshots that are shared with your account. |
| `DefaultPolicy` | boolean | no |  | [Default policies only] The type of default policy. Values include:<br>- `VOLUME` - Default policy for EBS snapshots<br>- `INSTANCE` - Default policy for EBS-backed AMIs |
| `PolicyClass` | [PolicyClassValues](shapes-1.md#policyclassvalues) | no |  | The class of the lifecycle policy. Returned only for policies that have a class. Currently, the only value returned is `MULTI_AVAILABILITY_ZONE_POLICY`. |

### LimitExceededException

- Kind: structure (error, client, HTTP 429)
- The request failed because a limit was exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `Code` | string | no |  |  |
| `ResourceType` | string | no | length 0..500; pattern `^[\p{all}]*$` | Value is the type of resource for which a limit was exceeded. |

### LocationValues

- Kind: enum

| Value | Description |
|---|---|
| `CLOUD` |  |
| `OUTPOST_LOCAL` |  |
| `LOCAL_ZONE` |  |

### Parameters

- Kind: structure
- [Custom snapshot and AMI policies only] Specifies optional parameters for snapshot and AMI policies. The set of valid parameters depends on the combination of policy type and target resource type.<br>If you choose to exclude boot volumes and you specify tags that consequently exclude all of the additional data volumes attached to an instance, then Amazon Data Lifecycle Manager will not create any snapshots for the affected instance, and it will emit a `SnapshotsCreateFailed` Amazon CloudWatch metric. For more information, see [Monitor your policies using Amazon CloudWatch](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/monitor-dlm-cw-metrics.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExcludeBootVolume` | boolean | no |  | [Custom snapshot policies that target instances only] Indicates whether to exclude the root volume from multi-volume snapshot sets. The default is `false`. If you specify `true`, then the root volumes attached to targeted instances will be excluded from the multi-volume snapshot sets created by the policy. |
| `NoReboot` | boolean | no |  | [Custom AMI policies only] Indicates whether targeted instances are rebooted when the lifecycle policy runs. `true` indicates that targeted instances are not rebooted when the policy runs. `false` indicates that target instances are rebooted when the policy runs. The default is `true` (instances are not rebooted). |
| `ExcludeDataVolumeTags` | list<[Tag](shapes-1.md#tag)> | no | length 0..50 | [Custom snapshot policies that target instances only] The tags used to identify data (non-root) volumes to exclude from multi-volume snapshot sets.<br>If you create a snapshot lifecycle policy that targets instances and you specify tags for this parameter, then data volumes with the specified tags that are attached to targeted instances will be excluded from the multi-volume snapshot sets created by the policy. |

### PolicyClassValues

- Kind: enum

| Value | Description |
|---|---|
| `MULTI_AVAILABILITY_ZONE_POLICY` |  |

### PolicyDetails

- Kind: structure
- Specifies the configuration of a lifecycle policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicyType` | [PolicyTypeValues](shapes-1.md#policytypevalues) | no |  | The type of policy. Specify `EBS_SNAPSHOT_MANAGEMENT` to create a lifecycle policy that manages the lifecycle of Amazon EBS snapshots. Specify `IMAGE_MANAGEMENT` to create a lifecycle policy that manages the lifecycle of EBS-backed AMIs. Specify `EVENT_BASED_POLICY` to create an event-based policy that performs specific actions when a defined event occurs in your Amazon Web Services account.<br>The default is `EBS_SNAPSHOT_MANAGEMENT`. |
| `ResourceTypes` | list<[ResourceTypeValues](shapes-1.md#resourcetypevalues)> | no | length 1..1 | [Custom snapshot policies only] The target resource type for snapshot and AMI lifecycle policies. Use `VOLUME`to create snapshots of individual volumes or use `INSTANCE` to create multi-volume snapshots from the volumes for an instance. |
| `ResourceLocations` | list<[ResourceLocationValues](shapes-1.md#resourcelocationvalues)> | no | length 1..1 | [Custom snapshot and AMI policies only] The location of the resources to backup.<br>- If the source resources are located in a Region, specify `CLOUD`. In this case, the policy targets all resources of the specified type with matching target tags across all Availability Zones in the Region.<br>- [Custom snapshot policies only] If the source resources are located in a Local Zone, specify `LOCAL_ZONE`. In this case, the policy targets all resources of the specified type with matching target tags across all Local Zones in the Region.<br>- If the source resources are located on an Outpost in your account, specify `OUTPOST`. In this case, the policy targets all resources of the specified type with matching target tags across all of the Outposts in your account. |
| `TargetTags` | list<[Tag](shapes-1.md#tag)> | no | length 1..50 | [Custom snapshot and AMI policies only] The single tag that identifies targeted resources for this policy. |
| `Schedules` | list<[Schedule](shapes-1.md#schedule)> | no | length 1..4 | [Custom snapshot and AMI policies only] The schedules of policy-defined actions for snapshot and AMI lifecycle policies. A policy can have up to four schedules—one mandatory schedule and up to three optional schedules. |
| `Parameters` | [Parameters](shapes-1.md#parameters) | no |  | [Custom snapshot and AMI policies only] A set of optional parameters for snapshot and AMI lifecycle policies.<br>Note:<br>If you are modifying a policy that was created or previously modified using the Amazon Data Lifecycle Manager console, then you must include this parameter and specify either the default values or the new values that you require. You can't omit this parameter or set its values to null. |
| `EventSource` | [EventSource](shapes-1.md#eventsource) | no |  | [Event-based policies only] The event that activates the event-based policy. |
| `Actions` | list<[Action](shapes-1.md#action)> | no | length 1..1 | [Event-based policies only] The actions to be performed when the event-based policy is activated. You can specify only one action per policy. |
| `PolicyLanguage` | [PolicyLanguageValues](shapes-1.md#policylanguagevalues) | no |  | The type of policy to create. Specify one of the following:<br>- `SIMPLIFIED` To create a default or MultiAvailabilityZone policy.<br>- `STANDARD` To create a custom policy. |
| `ResourceType` | [ResourceTypeValues](shapes-1.md#resourcetypevalues) | no |  | [Default policies only] Specify the type of default policy to create.<br>- To create a default policy for EBS snapshots, that creates snapshots of all volumes in the Region that do not have recent backups, specify `VOLUME`.<br>- To create a default policy for EBS-backed AMIs, that creates EBS-backed AMIs from all instances in the Region that do not have recent backups, specify `INSTANCE`.<br>[MultiAvailabilityZone policies only] For MultiAvailabilityZone policies, this value is always `VOLUME`. |
| `CreateInterval` | integer | no | range 1.. | [Default policies only] Specifies how often the policy should run and create snapshots or AMIs. The creation frequency can range from 1 to 7 days. If you do not specify a value, the default is 1.<br>Default: 1 |
| `RetainInterval` | integer | no | range 1.. | [Default policies only] Specifies how long the policy should retain snapshots or AMIs before deleting them. The retention period can range from 2 to 14 days, but it must be greater than the creation frequency to ensure that the policy retains at least 1 snapshot or AMI at any given time. If you do not specify a value, the default is 7.<br>Default: 7 |
| `CopyTags` | boolean | no |  | [Default and MultiAvailabilityZone policies only] Indicates whether the policy should copy tags from the source resource to the snapshot or AMI. If you do not specify a value, the default is `false`.<br>Default: false |
| `CrossRegionCopyTargets` | list<[CrossRegionCopyTarget](shapes-1.md#crossregioncopytarget)> | no | length 0..3 | [Default policies only] Specifies destination Regions for snapshot or AMI copies. You can specify up to 3 destination Regions. If you do not want to create cross-Region copies, omit this parameter.<br>[MultiAvailabilityZone policies only] Use `CrossRegionCopyConfiguration` instead. |
| `CrossRegionCopyConfiguration` | [CrossRegionCopyConfiguration](shapes-1.md#crossregioncopyconfiguration) | no |  | [MultiAvailabilityZone policies only] Specifies the cross-Region copy settings for the policy, including the copy interval and destination Regions. |
| `ExtendDeletion` | boolean | no |  | [Default policies only] Defines the snapshot or AMI retention behavior for the policy if the source volume or instance is deleted, or if the policy enters the error, disabled, or deleted state.<br>By default (ExtendDeletion=false):<br>- If a source resource is deleted, Amazon Data Lifecycle Manager will continue to delete previously created snapshots or AMIs, up to but not including the last one, based on the specified retention period. If you want Amazon Data Lifecycle Manager to delete all snapshots or AMIs, including the last one, specify `true`.<br>- If a policy enters the error, disabled, or deleted state, Amazon Data Lifecycle Manager stops deleting snapshots and AMIs. If you want Amazon Data Lifecycle Manager to continue deleting snapshots or AMIs, including the last one, if the policy enters one of these states, specify `true`.<br>If you enable extended deletion (ExtendDeletion=true), you override both default behaviors simultaneously.<br>If you do not specify a value, the default is `false`.<br>Default: false |
| `Exclusions` | [Exclusions](shapes-1.md#exclusions) | no |  | [Default and MultiAvailabilityZone policies only] Specifies exclusion parameters for volumes or instances for which you do not want to create snapshots or AMIs. The policy will not create snapshots or AMIs for target resources that match any of the specified exclusion parameters. |

### PolicyLanguageValues

- Kind: enum

| Value | Description |
|---|---|
| `SIMPLIFIED` |  |
| `STANDARD` |  |

### PolicyTypeValues

- Kind: enum

| Value | Description |
|---|---|
| `EBS_SNAPSHOT_MANAGEMENT` |  |
| `IMAGE_MANAGEMENT` |  |
| `EVENT_BASED_POLICY` |  |

### ResourceLocationValues

- Kind: enum

| Value | Description |
|---|---|
| `CLOUD` |  |
| `OUTPOST` |  |
| `LOCAL_ZONE` |  |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- A requested resource was not found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `Code` | string | no |  |  |
| `ResourceType` | string | no | length 0..500; pattern `^[\p{all}]*$` | Value is the type of resource that was not found. |
| `ResourceIds` | list<string> | no |  | Value is a list of resource IDs that were not found. |

### ResourceTypeValues

- Kind: enum

| Value | Description |
|---|---|
| `VOLUME` |  |
| `INSTANCE` |  |

### RetainRule

- Kind: structure
- [Custom snapshot and AMI policies only] Specifies a retention rule for snapshots created by snapshot policies, or for AMIs created by AMI policies.<br>Note:<br>For snapshot policies that have an [ArchiveRule](https://docs.aws.amazon.com/dlm/latest/APIReference/API_ArchiveRule.html), this retention rule applies to standard tier retention. When the retention threshold is met, snapshots are moved from the standard to the archive tier.<br>For snapshot policies that do not have an ArchiveRule, snapshots are permanently deleted when this retention threshold is met.<br>You can retain snapshots based on either a count or a time interval.<br>- Count-based retention<br>You must specify Count. If you specify an [ArchiveRule](https://docs.aws.amazon.com/dlm/latest/APIReference/API_ArchiveRule.html) for the schedule, then you can specify a retention count of `0` to archive snapshots immediately after creation. If you specify a [FastRestoreRule](https://docs.aws.amazon.com/dlm/latest/APIReference/API_FastRestoreRule.html), [ShareRule](https://docs.aws.amazon.com/dlm/latest/APIReference/API_ShareRule.html), or a [CrossRegionCopyRule](https://docs.aws.amazon.com/dlm/latest/APIReference/API_CrossRegionCopyRule.html), then you must specify a retention count of `1` or more.<br>- Age-based retention<br>You must specify Interval and IntervalUnit. If you specify an [ArchiveRule](https://docs.aws.amazon.com/dlm/latest/APIReference/API_ArchiveRule.html) for the schedule, then you can specify a retention interval of `0` days to archive snapshots immediately after creation. If you specify a [FastRestoreRule](https://docs.aws.amazon.com/dlm/latest/APIReference/API_FastRestoreRule.html), [ShareRule](https://docs.aws.amazon.com/dlm/latest/APIReference/API_ShareRule.html), or a [CrossRegionCopyRule](https://docs.aws.amazon.com/dlm/latest/APIReference/API_CrossRegionCopyRule.html), then you must specify a retention interval of `1` day or more.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Count` | integer | no | range 0..1000 | The number of snapshots to retain for each volume, up to a maximum of 1000. For example if you want to retain a maximum of three snapshots, specify `3`. When the fourth snapshot is created, the oldest retained snapshot is deleted, or it is moved to the archive tier if you have specified an [ArchiveRule](https://docs.aws.amazon.com/dlm/latest/APIReference/API_ArchiveRule.html). |
| `Interval` | integer | no | range 0.. | The amount of time to retain each snapshot. The maximum is 100 years. This is equivalent to 1200 months, 5200 weeks, or 36500 days. |
| `IntervalUnit` | [RetentionIntervalUnitValues](shapes-1.md#retentionintervalunitvalues) | no |  | The unit of time for time-based retention. For example, to retain snapshots for 3 months, specify `Interval=3` and `IntervalUnit=MONTHS`. Once the snapshot has been retained for 3 months, it is deleted, or it is moved to the archive tier if you have specified an [ArchiveRule](https://docs.aws.amazon.com/dlm/latest/APIReference/API_ArchiveRule.html). |

### RetentionArchiveTier

- Kind: structure
- [Custom snapshot policies only] Describes the retention rule for archived snapshots. Once the archive retention threshold is met, the snapshots are permanently deleted from the archive tier.<br>Note:<br>The archive retention rule must retain snapshots in the archive tier for a minimum of 90 days.<br>For count-based schedules, you must specify Count. For age-based schedules, you must specify Interval and IntervalUnit.<br>For more information about using snapshot archiving, see [Considerations for snapshot lifecycle policies](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/snapshot-ami-policy.html#dlm-archive).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Count` | integer | no | range 1..1000 | The maximum number of snapshots to retain in the archive storage tier for each volume. The count must ensure that each snapshot remains in the archive tier for at least 90 days. For example, if the schedule creates snapshots every 30 days, you must specify a count of 3 or more to ensure that each snapshot is archived for at least 90 days. |
| `Interval` | integer | no | range 1.. | Specifies the period of time to retain snapshots in the archive tier. After this period expires, the snapshot is permanently deleted. |
| `IntervalUnit` | [RetentionIntervalUnitValues](shapes-1.md#retentionintervalunitvalues) | no |  | The unit of time in which to measure the Interval. For example, to retain a snapshots in the archive tier for 6 months, specify `Interval=6` and `IntervalUnit=MONTHS`. |

### RetentionIntervalUnitValues

- Kind: enum

| Value | Description |
|---|---|
| `DAYS` |  |
| `WEEKS` |  |
| `MONTHS` |  |
| `YEARS` |  |

### Schedule

- Kind: structure
- [Custom snapshot and AMI policies only] Specifies a schedule for a snapshot or AMI lifecycle policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 0..120; pattern `^[0-9A-Za-z _-]+$` | The name of the schedule. |
| `CopyTags` | boolean | no |  | Copy all user-defined tags on a source volume to snapshots of the volume created by this policy. |
| `TagsToAdd` | list<[Tag](shapes-1.md#tag)> | no | length 0..45 | The tags to apply to policy-created resources. These user-defined tags are in addition to the Amazon Web Services-added lifecycle tags. |
| `VariableTags` | list<[Tag](shapes-1.md#tag)> | no | length 0..45 | [AMI policies and snapshot policies that target instances only] A collection of key/value pairs with values determined dynamically when the policy is executed. Keys may be any valid Amazon EC2 tag key. Values must be in one of the two following formats: `$(instance-id)` or `$(timestamp)`. Variable tags are only valid for EBS Snapshot Management – Instance policies. |
| `CreateRule` | [CreateRule](shapes-1.md#createrule) | no |  | The creation rule. |
| `RetainRule` | [RetainRule](shapes-1.md#retainrule) | no |  | The retention rule for snapshots or AMIs created by the policy. |
| `FastRestoreRule` | [FastRestoreRule](shapes-1.md#fastrestorerule) | no |  | [Custom snapshot policies only] The rule for enabling fast snapshot restore. |
| `CrossRegionCopyRules` | list<[CrossRegionCopyRule](shapes-1.md#crossregioncopyrule)> | no | length 0..3 | Specifies a rule for copying snapshots or AMIs across Regions.<br>Note:<br>You can't specify cross-Region copy rules for policies that create snapshots on an Outpost or in a Local Zone. If the policy creates snapshots in a Region, then snapshots can be copied to up to three Regions or Outposts. |
| `ShareRules` | list<[ShareRule](shapes-1.md#sharerule)> | no | length 0..1 | [Custom snapshot policies only] The rule for sharing snapshots with other Amazon Web Services accounts. |
| `DeprecateRule` | [DeprecateRule](shapes-1.md#deprecaterule) | no |  | [Custom AMI policies only] The AMI deprecation rule for the schedule. |
| `ArchiveRule` | [ArchiveRule](shapes-1.md#archiverule) | no |  | [Custom snapshot policies that target volumes only] The snapshot archiving rule for the schedule. When you specify an archiving rule, snapshots are automatically moved from the standard tier to the archive tier once the schedule's retention threshold is met. Snapshots are then retained in the archive tier for the archive retention period that you specify.<br>For more information about using snapshot archiving, see [Considerations for snapshot lifecycle policies](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/snapshot-ami-policy.html#dlm-archive). |

### Script

- Kind: structure
- [Custom snapshot policies that target instances only] Information about pre and/or post scripts for a snapshot lifecycle policy that targets instances. For more information, see [Automating application-consistent snapshots with pre and post scripts](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/automate-app-consistent-backups.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Stages` | list<[StageValues](shapes-1.md#stagevalues)> | no | length 1..2 | Indicate which scripts Amazon Data Lifecycle Manager should run on target instances. Pre scripts run before Amazon Data Lifecycle Manager initiates snapshot creation. Post scripts run after Amazon Data Lifecycle Manager initiates snapshot creation.<br>- To run a pre script only, specify `PRE`. In this case, Amazon Data Lifecycle Manager calls the SSM document with the `pre-script` parameter before initiating snapshot creation.<br>- To run a post script only, specify `POST`. In this case, Amazon Data Lifecycle Manager calls the SSM document with the `post-script` parameter after initiating snapshot creation.<br>- To run both pre and post scripts, specify both `PRE` and `POST`. In this case, Amazon Data Lifecycle Manager calls the SSM document with the `pre-script` parameter before initiating snapshot creation, and then it calls the SSM document again with the `post-script` parameter after initiating snapshot creation.<br>If you are automating VSS Backups, omit this parameter.<br>Default: PRE and POST |
| `ExecutionHandlerService` | [ExecutionHandlerServiceValues](shapes-1.md#executionhandlerservicevalues) | no |  | Indicates the service used to execute the pre and/or post scripts.<br>- If you are using custom SSM documents or automating application-consistent snapshots of SAP HANA workloads, specify `AWS_SYSTEMS_MANAGER`.<br>- If you are automating VSS Backups, omit this parameter.<br>Default: AWS_SYSTEMS_MANAGER |
| `ExecutionHandler` | string | yes | length 0..200; pattern `^([a-zA-Z0-9_\-.]{3,128}\|[a-zA-Z0-9_\-.:/]{3,200}\|[A-Z0-9_]+)$` | The SSM document that includes the pre and/or post scripts to run.<br>- If you are automating VSS backups, specify `AWS_VSS_BACKUP`. In this case, Amazon Data Lifecycle Manager automatically uses the `AWSEC2-CreateVssSnapshot` SSM document.<br>- If you are automating application-consistent snapshots for SAP HANA workloads, specify `AWSSystemsManagerSAP-CreateDLMSnapshotForSAPHANA`.<br>- If you are using a custom SSM document that you own, specify either the name or ARN of the SSM document. If you are using a custom SSM document that is shared with you, specify the ARN of the SSM document. |
| `ExecuteOperationOnScriptFailure` | boolean | no |  | Indicates whether Amazon Data Lifecycle Manager should default to crash-consistent snapshots if the pre script fails.<br>- To default to crash consistent snapshot if the pre script fails, specify `true`.<br>- To skip the instance for snapshot creation if the pre script fails, specify `false`.<br>This parameter is supported only if you run a pre script. If you run a post script only, omit this parameter.<br>Default: true |
| `ExecutionTimeout` | integer | no | range 10..300 | Specifies a timeout period, in seconds, after which Amazon Data Lifecycle Manager fails the script run attempt if it has not completed. If a script does not complete within its timeout period, Amazon Data Lifecycle Manager fails the attempt. The timeout period applies to the pre and post scripts individually.<br>If you are automating VSS Backups, omit this parameter.<br>Default: 10 |
| `MaximumRetryCount` | integer | no | range 0..3 | Specifies the number of times Amazon Data Lifecycle Manager should retry scripts that fail.<br>- If the pre script fails, Amazon Data Lifecycle Manager retries the entire snapshot creation process, including running the pre and post scripts.<br>- If the post script fails, Amazon Data Lifecycle Manager retries the post script only; in this case, the pre script will have completed and the snapshot might have been created.<br>If you do not want Amazon Data Lifecycle Manager to retry failed scripts, specify `0`.<br>Default: 0 |

### SettablePolicyStateValues

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### ShareRule

- Kind: structure
- [Custom snapshot policies only] Specifies a rule for sharing snapshots across Amazon Web Services accounts.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TargetAccounts` | list<string> | yes | length 1.. | The IDs of the Amazon Web Services accounts with which to share the snapshots. |
| `UnshareInterval` | integer | no | range 1.. | The period after which snapshots that are shared with other Amazon Web Services accounts are automatically unshared. |
| `UnshareIntervalUnit` | [RetentionIntervalUnitValues](shapes-1.md#retentionintervalunitvalues) | no |  | The unit of time for the automatic unsharing interval. |

### StageValues

- Kind: enum

| Value | Description |
|---|---|
| `PRE` |  |
| `POST` |  |

### Tag

- Kind: structure
- Specifies a tag for a resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 0..500; pattern `^[\p{all}]*$` | The tag key. |
| `Value` | string | yes | length 0..500; pattern `^[\p{all}]*$` | The tag value. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/dlm/service/2018-01-12/dlm-2018-01-12.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
