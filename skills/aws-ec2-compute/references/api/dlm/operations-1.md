---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/dlm/service/2018-01-12/dlm-2018-01-12.json
---

# Amazon Data Lifecycle Manager operations (dlm)

## Signature / Usage

Operations of `dlm` (sdkId `DLM`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CreateLifecyclePolicy`, built from the `smithy.api#http` trait; no values or body.

```http
POST /policies HTTP/1.1
```

## Options / Props

### `CreateLifecyclePolicy`

- Creates an Amazon Data Lifecycle Manager lifecycle policy. Amazon Data Lifecycle Manager supports the following policy types:<br>- Custom EBS snapshot policy<br>- Custom EBS-backed AMI policy<br>- Cross-account copy event policy<br>- Default policy for EBS snapshots<br>- Default policy for EBS-backed AMIs<br>For more information, see [Default policies vs custom policies](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/policy-differences.html).<br>Important:<br>If you create a default policy, you can specify the request parameters either in the request body, or in the PolicyDetails request structure, but not both.
- HTTP: `POST /policies` (success 200)
- CLI: `aws dlm create-lifecycle-policy`
- boto3: `create_lifecycle_policy` (client `dlm`)
- IAM actions: `dlm:CreateLifecyclePolicy`, `dlm:TagResource`, `iam:PassRole`

Request (`CreateLifecyclePolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ExecutionRoleArn` | string | body | yes | length 0..2048; pattern `^arn:aws(-[a-z]{1,3}){0,2}:iam::\d+:role/` | The Amazon Resource Name (ARN) of the IAM role used to run the operations specified by the lifecycle policy. |
| `Description` | string | body | yes | length 0..500; pattern `^[0-9A-Za-z _-]+$` | A description of the lifecycle policy. The characters ^[0-9A-Za-z \_-]+$ are supported. |
| `State` | [SettablePolicyStateValues](shapes-1.md#settablepolicystatevalues) | body | yes |  | The activation state of the lifecycle policy after creation. |
| `PolicyDetails` | [PolicyDetails](shapes-1.md#policydetails) | body | no |  | The configuration details of the lifecycle policy.<br>Important:<br>If you create a default policy, you can specify the request parameters either in the request body, or in the PolicyDetails request structure, but not both. |
| `Tags` | map<string, string> | body | no | length 1..200 | The tags to apply to the lifecycle policy during creation. |
| `DefaultPolicy` | [DefaultPolicyTypeValues](shapes-1.md#defaultpolicytypevalues) | body | no |  | [Default policies only] Specify the type of default policy to create.<br>- To create a default policy for EBS snapshots, that creates snapshots of all volumes in the Region that do not have recent backups, specify `VOLUME`.<br>- To create a default policy for EBS-backed AMIs, that creates EBS-backed AMIs from all instances in the Region that do not have recent backups, specify `INSTANCE`. |
| `CreateInterval` | integer | body | no | range 1.. | [Default policies only] Specifies how often the policy should run and create snapshots or AMIs. The creation frequency can range from 1 to 7 days. If you do not specify a value, the default is 1.<br>Default: 1 |
| `RetainInterval` | integer | body | no | range 1.. | [Default policies only] Specifies how long the policy should retain snapshots or AMIs before deleting them. The retention period can range from 2 to 14 days, but it must be greater than the creation frequency to ensure that the policy retains at least 1 snapshot or AMI at any given time. If you do not specify a value, the default is 7.<br>Default: 7 |
| `CopyTags` | boolean | body | no |  | [Default policies only] Indicates whether the policy should copy tags from the source resource to the snapshot or AMI. If you do not specify a value, the default is `false`.<br>Default: false |
| `ExtendDeletion` | boolean | body | no |  | [Default policies only] Defines the snapshot or AMI retention behavior for the policy if the source volume or instance is deleted, or if the policy enters the error, disabled, or deleted state.<br>By default (ExtendDeletion=false):<br>- If a source resource is deleted, Amazon Data Lifecycle Manager will continue to delete previously created snapshots or AMIs, up to but not including the last one, based on the specified retention period. If you want Amazon Data Lifecycle Manager to delete all snapshots or AMIs, including the last one, specify `true`.<br>- If a policy enters the error, disabled, or deleted state, Amazon Data Lifecycle Manager stops deleting snapshots and AMIs. If you want Amazon Data Lifecycle Manager to continue deleting snapshots or AMIs, including the last one, if the policy enters one of these states, specify `true`.<br>If you enable extended deletion (ExtendDeletion=true), you override both default behaviors simultaneously.<br>If you do not specify a value, the default is `false`.<br>Default: false |
| `CrossRegionCopyTargets` | list<[CrossRegionCopyTarget](shapes-1.md#crossregioncopytarget)> | body | no | length 0..3 | [Default policies only] Specifies destination Regions for snapshot or AMI copies. You can specify up to 3 destination Regions. If you do not want to create cross-Region copies, omit this parameter. |
| `Exclusions` | [Exclusions](shapes-1.md#exclusions) | body | no |  | [Default policies only] Specifies exclusion parameters for volumes or instances for which you do not want to create snapshots or AMIs. The policy will not create snapshots or AMIs for target resources that match any of the specified exclusion parameters. |

Response (`CreateLifecyclePolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `PolicyId` | string | body | length 0..64; pattern `^policy-[a-f0-9]+$` | The identifier of the lifecycle policy. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `DeleteLifecyclePolicy`

- Deletes the specified lifecycle policy and halts the automated operations that the policy specified.<br>For more information about deleting a policy, see [Delete lifecycle policies](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/view-modify-delete.html#delete).
- HTTP: `DELETE /policies/{PolicyId}` (success 200)
- CLI: `aws dlm delete-lifecycle-policy`
- boto3: `delete_lifecycle_policy` (client `dlm`)
- IAM actions: `dlm:DeleteLifecyclePolicy`

Request (`DeleteLifecyclePolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `PolicyId` | string | uri | yes | length 0..64; pattern `^policy-[a-f0-9]+$` | The identifier of the lifecycle policy. |

Response (`DeleteLifecyclePolicyResponse`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetLifecyclePolicies`

- Gets summary information about all or the specified data lifecycle policies.<br>To get complete information about a policy, use [GetLifecyclePolicy](https://docs.aws.amazon.com/dlm/latest/APIReference/API_GetLifecyclePolicy.html).
- HTTP: `GET /policies` (success 200)
- CLI: `aws dlm get-lifecycle-policies`
- boto3: `get_lifecycle_policies` (client `dlm`)
- IAM actions: `dlm:GetLifecyclePolicies`

Request (`GetLifecyclePoliciesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `PolicyIds` | list<string> | query `policyIds` | no |  | The identifiers of the data lifecycle policies. |
| `State` | [GettablePolicyStateValues](shapes-1.md#gettablepolicystatevalues) | query `state` | no |  | The activation state. |
| `ResourceTypes` | list<[ResourceTypeValues](shapes-1.md#resourcetypevalues)> | query `resourceTypes` | no | length 1..1 | The resource type. |
| `TargetTags` | list<string> | query `targetTags` | no | length 1..50 | The target tag for a policy.<br>Tags are strings in the format `key=value`. |
| `TagsToAdd` | list<string> | query `tagsToAdd` | no | length 0..50 | The tags to add to objects created by the policy.<br>Tags are strings in the format `key=value`.<br>These user-defined tags are added in addition to the Amazon Web Services-added lifecycle tags. |
| `DefaultPolicyType` | [DefaultPoliciesTypeValues](shapes-1.md#defaultpoliciestypevalues) | query `defaultPolicyType` | no |  | [Default policies only] Specifies the type of default policy to get. Specify one of the following:<br>- `VOLUME` - To get only the default policy for EBS snapshots<br>- `INSTANCE` - To get only the default policy for EBS-backed AMIs<br>- `ALL` - To get all default policies |

Response (`GetLifecyclePoliciesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Policies` | list<[LifecyclePolicySummary](shapes-1.md#lifecyclepolicysummary)> | body |  | Summary information about the lifecycle policies. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetLifecyclePolicy`

- Gets detailed information about the specified lifecycle policy.
- HTTP: `GET /policies/{PolicyId}` (success 200)
- CLI: `aws dlm get-lifecycle-policy`
- boto3: `get_lifecycle_policy` (client `dlm`)
- IAM actions: `dlm:GetLifecyclePolicy`

Request (`GetLifecyclePolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `PolicyId` | string | uri | yes | length 0..64; pattern `^policy-[a-f0-9]+$` | The identifier of the lifecycle policy. |

Response (`GetLifecyclePolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Policy` | [LifecyclePolicy](shapes-1.md#lifecyclepolicy) | body |  | Detailed information about the lifecycle policy. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListTagsForResource`

- Lists the tags for the specified resource.
- HTTP: `GET /tags/{ResourceArn}` (success 200)
- CLI: `aws dlm list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `dlm`)
- IAM actions: `dlm:ListTagsForResource`

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes | length 0..2048; pattern `^arn:aws(-[a-z]{1,3}){0,2}:dlm:[A-Za-z0-9_/.-]{0,63}:\d+:policy/[0-9A-Za-z_-]{1,128}$` | The Amazon Resource Name (ARN) of the resource. |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Tags` | map<string, string> | body | length 1..200 | Information about the tags. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `TagResource`

- Adds the specified tags to the specified resource.
- HTTP: `POST /tags/{ResourceArn}` (success 200)
- CLI: `aws dlm tag-resource`
- boto3: `tag_resource` (client `dlm`)
- IAM actions: `dlm:TagResource`

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes | length 0..2048; pattern `^arn:aws(-[a-z]{1,3}){0,2}:dlm:[A-Za-z0-9_/.-]{0,63}:\d+:policy/[0-9A-Za-z_-]{1,128}$` | The Amazon Resource Name (ARN) of the resource. |
| `Tags` | map<string, string> | body | yes | length 1..200 | One or more tags. |

Response (`TagResourceResponse`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `UntagResource`

- Removes the specified tags from the specified resource.
- HTTP: `DELETE /tags/{ResourceArn}` (success 200)
- CLI: `aws dlm untag-resource`
- boto3: `untag_resource` (client `dlm`)
- IAM actions: `dlm:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes | length 0..2048; pattern `^arn:aws(-[a-z]{1,3}){0,2}:dlm:[A-Za-z0-9_/.-]{0,63}:\d+:policy/[0-9A-Za-z_-]{1,128}$` | The Amazon Resource Name (ARN) of the resource. |
| `TagKeys` | list<string> | query `tagKeys` | yes | length 1..200 | The tag keys. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `UpdateLifecyclePolicy`

- Updates the specified lifecycle policy.<br>For more information about updating a policy, see [Modify lifecycle policies](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/view-modify-delete.html#modify).
- HTTP: `PATCH /policies/{PolicyId}` (success 200)
- CLI: `aws dlm update-lifecycle-policy`
- boto3: `update_lifecycle_policy` (client `dlm`)
- IAM actions: `dlm:UpdateLifecyclePolicy`, `iam:PassRole`

Request (`UpdateLifecyclePolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `PolicyId` | string | uri | yes | length 0..64; pattern `^policy-[a-f0-9]+$` | The identifier of the lifecycle policy. |
| `ExecutionRoleArn` | string | body | no | length 0..2048; pattern `^arn:aws(-[a-z]{1,3}){0,2}:iam::\d+:role/` | The Amazon Resource Name (ARN) of the IAM role used to run the operations specified by the lifecycle policy. |
| `State` | [SettablePolicyStateValues](shapes-1.md#settablepolicystatevalues) | body | no |  | The desired activation state of the lifecycle policy after creation. |
| `Description` | string | body | no | length 0..500; pattern `^[0-9A-Za-z _-]+$` | A description of the lifecycle policy. |
| `PolicyDetails` | [PolicyDetails](shapes-1.md#policydetails) | body | no |  | The configuration of the lifecycle policy. You cannot update the policy type or the resource type. |
| `CreateInterval` | integer | body | no | range 1.. | [Default policies only] Specifies how often the policy should run and create snapshots or AMIs. The creation frequency can range from 1 to 7 days. |
| `RetainInterval` | integer | body | no | range 1.. | [Default policies only] Specifies how long the policy should retain snapshots or AMIs before deleting them. The retention period can range from 2 to 14 days, but it must be greater than the creation frequency to ensure that the policy retains at least 1 snapshot or AMI at any given time. |
| `CopyTags` | boolean | body | no |  | [Default policies only] Indicates whether the policy should copy tags from the source resource to the snapshot or AMI. |
| `ExtendDeletion` | boolean | body | no |  | [Default policies only] Defines the snapshot or AMI retention behavior for the policy if the source volume or instance is deleted, or if the policy enters the error, disabled, or deleted state.<br>By default (ExtendDeletion=false):<br>- If a source resource is deleted, Amazon Data Lifecycle Manager will continue to delete previously created snapshots or AMIs, up to but not including the last one, based on the specified retention period. If you want Amazon Data Lifecycle Manager to delete all snapshots or AMIs, including the last one, specify `true`.<br>- If a policy enters the error, disabled, or deleted state, Amazon Data Lifecycle Manager stops deleting snapshots and AMIs. If you want Amazon Data Lifecycle Manager to continue deleting snapshots or AMIs, including the last one, if the policy enters one of these states, specify `true`.<br>If you enable extended deletion (ExtendDeletion=true), you override both default behaviors simultaneously.<br>Default: false |
| `CrossRegionCopyTargets` | list<[CrossRegionCopyTarget](shapes-1.md#crossregioncopytarget)> | body | no | length 0..3 | [Default policies only] Specifies destination Regions for snapshot or AMI copies. You can specify up to 3 destination Regions. If you do not want to create cross-Region copies, omit this parameter. |
| `Exclusions` | [Exclusions](shapes-1.md#exclusions) | body | no |  | [Default policies only] Specifies exclusion parameters for volumes or instances for which you do not want to create snapshots or AMIs. The policy will not create snapshots or AMIs for target resources that match any of the specified exclusion parameters. |

Response (`UpdateLifecyclePolicyResponse`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/dlm/service/2018-01-12/dlm-2018-01-12.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_dlm.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/dlm/2018-01-12/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/dlm/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
