---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/rbin/service/2021-06-15/rbin-2021-06-15.json
---

# Amazon Recycle Bin operations (rbin)

## Signature / Usage

Operations of `rbin` (sdkId `rbin`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CreateRule`, built from the `smithy.api#http` trait; no values or body.

```http
POST /rules HTTP/1.1
```

## Options / Props

### `CreateRule`

- Creates a Recycle Bin retention rule. You can create two types of retention rules:<br>- Tag-level retention rules - These retention rules use resource tags to identify the resources to protect. For each retention rule, you specify one or more tag key and value pairs. Resources (of the specified type) that have at least one of these tag key and value pairs are automatically retained in the Recycle Bin upon deletion. Use this type of retention rule to protect specific resources in your account based on their tags.<br>- Region-level retention rules - These retention rules, by default, apply to all of the resources (of the specified type) in the Region, even if the resources are not tagged. However, you can specify exclusion tags to exclude resources that have specific tags. Use this type of retention rule to protect all resources of a specific type in a Region.<br>For more information, see [Create Recycle Bin retention rules](https://docs.aws.amazon.com/ebs/latest/userguide/recycle-bin.html) in the Amazon EBS User Guide.
- HTTP: `POST /rules` (success 201)
- CLI: `aws rbin create-rule`
- boto3: `create_rule` (client `rbin`)
- IAM actions: `rbin:CreateRule`, `rbin:LockRule`, `rbin:TagResource`

Request (`CreateRuleRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `RetentionPeriod` | [RetentionPeriod](shapes-1.md#retentionperiod) | body | yes |  | Information about the retention period for which the retention rule is to retain resources. |
| `Description` | string | body | no | pattern `^[\S ]{0,255}$` | The retention rule description. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | body | no | length 0..200 | Information about the tags to assign to the retention rule. |
| `ResourceType` | [ResourceType](shapes-1.md#resourcetype) | body | yes |  | The resource type to be retained by the retention rule. Currently, only EBS volumes, EBS snapshots, and EBS-backed AMIs are supported.<br>- To retain EBS volumes, specify `EBS_VOLUME`.<br>- To retain EBS snapshots, specify `EBS_SNAPSHOT`<br>- To retain EBS-backed AMIs, specify `EC2_IMAGE`. |
| `ResourceTags` | list<[ResourceTag](shapes-1.md#resourcetag)> | body | no | length 0..50 | [Tag-level retention rules only] Specifies the resource tags to use to identify resources that are to be retained by a tag-level retention rule. For tag-level retention rules, only deleted resources, of the specified resource type, that have one or more of the specified tag key and value pairs are retained. If a resource is deleted, but it does not have any of the specified tag key and value pairs, it is immediately deleted without being retained by the retention rule.<br>You can add the same tag key and value pair to a maximum or five retention rules.<br>To create a Region-level retention rule, omit this parameter. A Region-level retention rule does not have any resource tags specified. It retains all deleted resources of the specified resource type in the Region in which the rule is created, even if the resources are not tagged. |
| `LockConfiguration` | [LockConfiguration](shapes-1.md#lockconfiguration) | body | no |  | Information about the retention rule lock configuration. |
| `ExcludeResourceTags` | list<[ResourceTag](shapes-1.md#resourcetag)> | body | no | length 0..5 | [Region-level retention rules only] Specifies the exclusion tags to use to identify resources that are to be excluded, or ignored, by a Region-level retention rule. Resources that have any of these tags are not retained by the retention rule upon deletion.<br>You can't specify exclusion tags for tag-level retention rules. |

Response (`CreateRuleResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Identifier` | string | body | pattern `^[0-9a-zA-Z]{11}$` | The unique ID of the retention rule. |
| `RetentionPeriod` | [RetentionPeriod](shapes-1.md#retentionperiod) | body |  |  |
| `Description` | string | body | pattern `^[\S ]{0,255}$` | The retention rule description. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | body | length 0..200 | Information about the tags assigned to the retention rule. |
| `ResourceType` | [ResourceType](shapes-1.md#resourcetype) | body |  | The resource type retained by the retention rule. |
| `ResourceTags` | list<[ResourceTag](shapes-1.md#resourcetag)> | body | length 0..50 | [Tag-level retention rules only] Information about the resource tags used to identify resources that are retained by the retention rule. |
| `Status` | [RuleStatus](shapes-1.md#rulestatus) | body |  | The state of the retention rule. Only retention rules that are in the `available` state retain resources. |
| `LockConfiguration` | [LockConfiguration](shapes-1.md#lockconfiguration) | body |  | Information about the retention rule lock configuration. |
| `LockState` | [LockState](shapes-1.md#lockstate) | body |  | [Region-level retention rules only] The lock state for the retention rule.<br>- `locked` - The retention rule is locked and can't be modified or deleted.<br>- `pending_unlock` - The retention rule has been unlocked but it is still within the unlock delay period. The retention rule can be modified or deleted only after the unlock delay period has expired.<br>- `unlocked` - The retention rule is unlocked and it can be modified or deleted by any user with the required permissions.<br>- `null` - The retention rule has never been locked. Once a retention rule has been locked, it can transition between the `locked` and `unlocked` states only; it can never transition back to `null`. |
| `RuleArn` | string | body | length 0..1011; pattern `^arn:\S+:rbin:[a-z\-0-9]{0,63}:[0-9]{12}:rule/[0-9a-zA-Z]{11}{0,1011}$` | The Amazon Resource Name (ARN) of the retention rule. |
| `ExcludeResourceTags` | list<[ResourceTag](shapes-1.md#resourcetag)> | body | length 0..5 | [Region-level retention rules only] Information about the exclusion tags used to identify resources that are to be excluded, or ignored, by the retention rule. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteRule`

- Deletes a Recycle Bin retention rule. For more information, see [Delete Recycle Bin retention rules](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/recycle-bin-working-with-rules.html#recycle-bin-delete-rule) in the Amazon Elastic Compute Cloud User Guide.
- HTTP: `DELETE /rules/{Identifier}` (success 204)
- CLI: `aws rbin delete-rule`
- boto3: `delete_rule` (client `rbin`)
- IAM actions: `rbin:DeleteRule`

Request (`DeleteRuleRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Identifier` | string | uri | yes | pattern `^[0-9a-zA-Z]{11}$` | The unique ID of the retention rule. |

Response (`DeleteRuleResponse`):

(no members)

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetRule`

- Gets information about a Recycle Bin retention rule.
- HTTP: `GET /rules/{Identifier}` (success 200)
- CLI: `aws rbin get-rule`
- boto3: `get_rule` (client `rbin`)
- IAM actions: `rbin:GetRule`

Request (`GetRuleRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Identifier` | string | uri | yes | pattern `^[0-9a-zA-Z]{11}$` | The unique ID of the retention rule. |

Response (`GetRuleResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Identifier` | string | body | pattern `^[0-9a-zA-Z]{11}$` | The unique ID of the retention rule. |
| `Description` | string | body | pattern `^[\S ]{0,255}$` | The retention rule description. |
| `ResourceType` | [ResourceType](shapes-1.md#resourcetype) | body |  | The resource type retained by the retention rule. |
| `RetentionPeriod` | [RetentionPeriod](shapes-1.md#retentionperiod) | body |  | Information about the retention period for which the retention rule is to retain resources. |
| `ResourceTags` | list<[ResourceTag](shapes-1.md#resourcetag)> | body | length 0..50 | [Tag-level retention rules only] Information about the resource tags used to identify resources that are retained by the retention rule. |
| `Status` | [RuleStatus](shapes-1.md#rulestatus) | body |  | The state of the retention rule. Only retention rules that are in the `available` state retain resources. |
| `LockConfiguration` | [LockConfiguration](shapes-1.md#lockconfiguration) | body |  | Information about the retention rule lock configuration. |
| `LockState` | [LockState](shapes-1.md#lockstate) | body |  | [Region-level retention rules only] The lock state for the retention rule.<br>- `locked` - The retention rule is locked and can't be modified or deleted.<br>- `pending_unlock` - The retention rule has been unlocked but it is still within the unlock delay period. The retention rule can be modified or deleted only after the unlock delay period has expired.<br>- `unlocked` - The retention rule is unlocked and it can be modified or deleted by any user with the required permissions.<br>- `null` - The retention rule has never been locked. Once a retention rule has been locked, it can transition between the `locked` and `unlocked` states only; it can never transition back to `null`. |
| `LockEndTime` | timestamp | body |  | The date and time at which the unlock delay is set to expire. Only returned for retention rules that have been unlocked and that are still within the unlock delay period. |
| `RuleArn` | string | body | length 0..1011; pattern `^arn:\S+:rbin:[a-z\-0-9]{0,63}:[0-9]{12}:rule/[0-9a-zA-Z]{11}{0,1011}$` | The Amazon Resource Name (ARN) of the retention rule. |
| `ExcludeResourceTags` | list<[ResourceTag](shapes-1.md#resourcetag)> | body | length 0..5 | [Region-level retention rules only] Information about the exclusion tags used to identify resources that are to be excluded, or ignored, by the retention rule. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListRules`

- Lists the Recycle Bin retention rules in the Region.
- HTTP: `POST /list-rules` (success 200)
- CLI: `aws rbin list-rules`
- boto3: `list_rules` (client `rbin`)
- IAM actions: `rbin:ListRules`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Rules`, pageSize `MaxResults`

Request (`ListRulesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | body | no | range 1..1000 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `NextToken` value. |
| `NextToken` | string | body | no | pattern `^[A-Za-z0-9+/=]{1,2048}$` | The token for the next page of results. |
| `ResourceType` | [ResourceType](shapes-1.md#resourcetype) | body | yes |  | The resource type retained by the retention rule. Only retention rules that retain the specified resource type are listed. Currently, only EBS volumes, EBS snapshots, and EBS-backed AMIs are supported.<br>- To list retention rules that retain EBS volumes, specify `EBS_VOLUME`.<br>- To list retention rules that retain EBS snapshots, specify `EBS_SNAPSHOT`.<br>- To list retention rules that retain EBS-backed AMIs, specify `EC2_IMAGE`. |
| `ResourceTags` | list<[ResourceTag](shapes-1.md#resourcetag)> | body | no | length 0..50 | [Tag-level retention rules only] Information about the resource tags used to identify resources that are retained by the retention rule. |
| `LockState` | [LockState](shapes-1.md#lockstate) | body | no |  | The lock state of the retention rules to list. Only retention rules with the specified lock state are returned. |
| `ExcludeResourceTags` | list<[ResourceTag](shapes-1.md#resourcetag)> | body | no | length 0..5 | [Region-level retention rules only] Information about the exclusion tags used to identify resources that are to be excluded, or ignored, by the retention rule. |

Response (`ListRulesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Rules` | list<[RuleSummary](shapes-1.md#rulesummary)> | body |  | Information about the retention rules. |
| `NextToken` | string | body | pattern `^[A-Za-z0-9+/=]{1,2048}$` | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTagsForResource`

- Lists the tags assigned to a retention rule.
- HTTP: `GET /tags/{ResourceArn}` (success 200)
- CLI: `aws rbin list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `rbin`)
- IAM actions: `rbin:ListTagsForResource`

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes | length 0..1011; pattern `^arn:\S+:rbin:[a-z\-0-9]{0,63}:[0-9]{12}:rule/[0-9a-zA-Z]{11}{0,1011}$` | The Amazon Resource Name (ARN) of the retention rule. |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Tags` | list<[Tag](shapes-1.md#tag)> | body | length 0..200 | Information about the tags assigned to the retention rule. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `LockRule`

- Locks a Region-level retention rule. A locked retention rule can't be modified or deleted.<br>Note:<br>You can't lock tag-level retention rules, or Region-level retention rules that have exclusion tags.
- HTTP: `PATCH /rules/{Identifier}/lock` (success 200)
- CLI: `aws rbin lock-rule`
- boto3: `lock_rule` (client `rbin`)
- IAM actions: `rbin:LockRule`

Request (`LockRuleRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Identifier` | string | uri | yes | pattern `^[0-9a-zA-Z]{11}$` | The unique ID of the retention rule. |
| `LockConfiguration` | [LockConfiguration](shapes-1.md#lockconfiguration) | body | yes |  | Information about the retention rule lock configuration. |

Response (`LockRuleResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Identifier` | string | body | pattern `^[0-9a-zA-Z]{11}$` | The unique ID of the retention rule. |
| `Description` | string | body | pattern `^[\S ]{0,255}$` | The retention rule description. |
| `ResourceType` | [ResourceType](shapes-1.md#resourcetype) | body |  | The resource type retained by the retention rule. |
| `RetentionPeriod` | [RetentionPeriod](shapes-1.md#retentionperiod) | body |  |  |
| `ResourceTags` | list<[ResourceTag](shapes-1.md#resourcetag)> | body | length 0..50 | [Tag-level retention rules only] Information about the resource tags used to identify resources that are retained by the retention rule. |
| `Status` | [RuleStatus](shapes-1.md#rulestatus) | body |  | The state of the retention rule. Only retention rules that are in the `available` state retain resources. |
| `LockConfiguration` | [LockConfiguration](shapes-1.md#lockconfiguration) | body |  | Information about the retention rule lock configuration. |
| `LockState` | [LockState](shapes-1.md#lockstate) | body |  | [Region-level retention rules only] The lock state for the retention rule.<br>- `locked` - The retention rule is locked and can't be modified or deleted.<br>- `pending_unlock` - The retention rule has been unlocked but it is still within the unlock delay period. The retention rule can be modified or deleted only after the unlock delay period has expired.<br>- `unlocked` - The retention rule is unlocked and it can be modified or deleted by any user with the required permissions.<br>- `null` - The retention rule has never been locked. Once a retention rule has been locked, it can transition between the `locked` and `unlocked` states only; it can never transition back to `null`. |
| `RuleArn` | string | body | length 0..1011; pattern `^arn:\S+:rbin:[a-z\-0-9]{0,63}:[0-9]{12}:rule/[0-9a-zA-Z]{11}{0,1011}$` | The Amazon Resource Name (ARN) of the retention rule. |
| `ExcludeResourceTags` | list<[ResourceTag](shapes-1.md#resourcetag)> | body | length 0..5 | [Region-level retention rules only] Information about the exclusion tags used to identify resources that are to be excluded, or ignored, by the retention rule. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `TagResource`

- Assigns tags to the specified retention rule.
- HTTP: `POST /tags/{ResourceArn}` (success 201)
- CLI: `aws rbin tag-resource`
- boto3: `tag_resource` (client `rbin`)
- IAM actions: `rbin:TagResource`

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes | length 0..1011; pattern `^arn:\S+:rbin:[a-z\-0-9]{0,63}:[0-9]{12}:rule/[0-9a-zA-Z]{11}{0,1011}$` | The Amazon Resource Name (ARN) of the retention rule. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | body | yes | length 0..200 | Information about the tags to assign to the retention rule. |

Response (`TagResourceResponse`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `UnlockRule`

- Unlocks a retention rule. After a retention rule is unlocked, it can be modified or deleted only after the unlock delay period expires.
- HTTP: `PATCH /rules/{Identifier}/unlock` (success 200)
- CLI: `aws rbin unlock-rule`
- boto3: `unlock_rule` (client `rbin`)
- IAM actions: `rbin:UnlockRule`

Request (`UnlockRuleRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Identifier` | string | uri | yes | pattern `^[0-9a-zA-Z]{11}$` | The unique ID of the retention rule. |

Response (`UnlockRuleResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Identifier` | string | body | pattern `^[0-9a-zA-Z]{11}$` | The unique ID of the retention rule. |
| `Description` | string | body | pattern `^[\S ]{0,255}$` | The retention rule description. |
| `ResourceType` | [ResourceType](shapes-1.md#resourcetype) | body |  | The resource type retained by the retention rule. |
| `RetentionPeriod` | [RetentionPeriod](shapes-1.md#retentionperiod) | body |  |  |
| `ResourceTags` | list<[ResourceTag](shapes-1.md#resourcetag)> | body | length 0..50 | [Tag-level retention rules only] Information about the resource tags used to identify resources that are retained by the retention rule. |
| `Status` | [RuleStatus](shapes-1.md#rulestatus) | body |  | The state of the retention rule. Only retention rules that are in the `available` state retain resources. |
| `LockConfiguration` | [LockConfiguration](shapes-1.md#lockconfiguration) | body |  | Information about the retention rule lock configuration. |
| `LockState` | [LockState](shapes-1.md#lockstate) | body |  | [Region-level retention rules only] The lock state for the retention rule.<br>- `locked` - The retention rule is locked and can't be modified or deleted.<br>- `pending_unlock` - The retention rule has been unlocked but it is still within the unlock delay period. The retention rule can be modified or deleted only after the unlock delay period has expired.<br>- `unlocked` - The retention rule is unlocked and it can be modified or deleted by any user with the required permissions.<br>- `null` - The retention rule has never been locked. Once a retention rule has been locked, it can transition between the `locked` and `unlocked` states only; it can never transition back to `null`. |
| `LockEndTime` | timestamp | body |  | The date and time at which the unlock delay is set to expire. Only returned for retention rules that have been unlocked and that are still within the unlock delay period. |
| `RuleArn` | string | body | length 0..1011; pattern `^arn:\S+:rbin:[a-z\-0-9]{0,63}:[0-9]{12}:rule/[0-9a-zA-Z]{11}{0,1011}$` | The Amazon Resource Name (ARN) of the retention rule. |
| `ExcludeResourceTags` | list<[ResourceTag](shapes-1.md#resourcetag)> | body | length 0..5 | [Region-level retention rules only] Information about the exclusion tags used to identify resources that are to be excluded, or ignored, by the retention rule. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UntagResource`

- Unassigns a tag from a retention rule.
- HTTP: `DELETE /tags/{ResourceArn}` (success 204)
- CLI: `aws rbin untag-resource`
- boto3: `untag_resource` (client `rbin`)
- IAM actions: `rbin:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes | length 0..1011; pattern `^arn:\S+:rbin:[a-z\-0-9]{0,63}:[0-9]{12}:rule/[0-9a-zA-Z]{11}{0,1011}$` | The Amazon Resource Name (ARN) of the retention rule. |
| `TagKeys` | list<string> | query `tagKeys` | yes | length 0..200 | The tag keys of the tags to unassign. All tags that have the specified tag key are unassigned. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateRule`

- Updates an existing Recycle Bin retention rule. You can update a retention rule's description, resource tags, and retention period at any time after creation. You can't update a retention rule's resource type after creation. For more information, see [Update Recycle Bin retention rules](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/recycle-bin-working-with-rules.html#recycle-bin-update-rule) in the Amazon Elastic Compute Cloud User Guide.
- HTTP: `PATCH /rules/{Identifier}` (success 200)
- CLI: `aws rbin update-rule`
- boto3: `update_rule` (client `rbin`)
- IAM actions: `rbin:UpdateRule`

Request (`UpdateRuleRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Identifier` | string | uri | yes | pattern `^[0-9a-zA-Z]{11}$` | The unique ID of the retention rule. |
| `RetentionPeriod` | [RetentionPeriod](shapes-1.md#retentionperiod) | body | no |  | Information about the retention period for which the retention rule is to retain resources. |
| `Description` | string | body | no | pattern `^[\S ]{0,255}$` | The retention rule description. |
| `ResourceType` | [ResourceType](shapes-1.md#resourcetype) | body | no |  | Note:<br>This parameter is currently not supported. You can't update a retention rule's resource type after creation. |
| `ResourceTags` | list<[ResourceTag](shapes-1.md#resourcetag)> | body | no | length 0..50 | [Tag-level retention rules only] Specifies the resource tags to use to identify resources that are to be retained by a tag-level retention rule. For tag-level retention rules, only deleted resources, of the specified resource type, that have one or more of the specified tag key and value pairs are retained. If a resource is deleted, but it does not have any of the specified tag key and value pairs, it is immediately deleted without being retained by the retention rule.<br>You can add the same tag key and value pair to a maximum or five retention rules.<br>To create a Region-level retention rule, omit this parameter. A Region-level retention rule does not have any resource tags specified. It retains all deleted resources of the specified resource type in the Region in which the rule is created, even if the resources are not tagged. |
| `ExcludeResourceTags` | list<[ResourceTag](shapes-1.md#resourcetag)> | body | no | length 0..5 | [Region-level retention rules only] Specifies the exclusion tags to use to identify resources that are to be excluded, or ignored, by a Region-level retention rule. Resources that have any of these tags are not retained by the retention rule upon deletion.<br>You can't specify exclusion tags for tag-level retention rules. |

Response (`UpdateRuleResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Identifier` | string | body | pattern `^[0-9a-zA-Z]{11}$` | The unique ID of the retention rule. |
| `RetentionPeriod` | [RetentionPeriod](shapes-1.md#retentionperiod) | body |  |  |
| `Description` | string | body | pattern `^[\S ]{0,255}$` | The retention rule description. |
| `ResourceType` | [ResourceType](shapes-1.md#resourcetype) | body |  | The resource type retained by the retention rule. |
| `ResourceTags` | list<[ResourceTag](shapes-1.md#resourcetag)> | body | length 0..50 | [Tag-level retention rules only] Information about the resource tags used to identify resources that are retained by the retention rule. |
| `Status` | [RuleStatus](shapes-1.md#rulestatus) | body |  | The state of the retention rule. Only retention rules that are in the `available` state retain resources. |
| `LockState` | [LockState](shapes-1.md#lockstate) | body |  | [Region-level retention rules only] The lock state for the retention rule.<br>- `locked` - The retention rule is locked and can't be modified or deleted.<br>- `pending_unlock` - The retention rule has been unlocked but it is still within the unlock delay period. The retention rule can be modified or deleted only after the unlock delay period has expired.<br>- `unlocked` - The retention rule is unlocked and it can be modified or deleted by any user with the required permissions.<br>- `null` - The retention rule has never been locked. Once a retention rule has been locked, it can transition between the `locked` and `unlocked` states only; it can never transition back to `null`. |
| `LockEndTime` | timestamp | body |  | The date and time at which the unlock delay is set to expire. Only returned for retention rules that have been unlocked and that are still within the unlock delay period. |
| `RuleArn` | string | body | length 0..1011; pattern `^arn:\S+:rbin:[a-z\-0-9]{0,63}:[0-9]{12}:rule/[0-9a-zA-Z]{11}{0,1011}$` | The Amazon Resource Name (ARN) of the retention rule. |
| `ExcludeResourceTags` | list<[ResourceTag](shapes-1.md#resourcetag)> | body | length 0..5 | [Region-level retention rules only] Information about the exclusion tags used to identify resources that are to be excluded, or ignored, by the retention rule. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/rbin/service/2021-06-15/rbin-2021-06-15.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_rbin.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/rbin/2021-06-15/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/rbin/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
