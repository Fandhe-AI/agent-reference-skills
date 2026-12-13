---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/aiops/service/2018-05-10/aiops-2018-05-10.json
---

# AWS AI Ops operations (aiops)

## Signature / Usage

Operations of `aiops` (sdkId `AIOps`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CreateInvestigationGroup`, built from the `smithy.api#http` trait; no values or body.

```http
POST /investigationGroups HTTP/1.1
```

## Options / Props

### `CreateInvestigationGroup`

- Creates an investigation group in your account. Creating an investigation group is a one-time setup task for each Region in your account. It is a necessary task to be able to perform investigations.<br>Settings in the investigation group help you centrally manage the common properties of your investigations, such as the following:<br>- Who can access the investigations<br>- Whether investigation data is encrypted with a customer managed Key Management Service key.<br>- How long investigations and their data are retained by default.<br>Currently, you can have one investigation group in each Region in your account. Each investigation in a Region is a part of the investigation group in that Region<br>To create an investigation group and set up CloudWatch investigations, you must be signed in to an IAM principal that has either the `AIOpsConsoleAdminPolicy` or the `AdministratorAccess` IAM policy attached, or to an account that has similar permissions.<br>Important:<br>You can configure CloudWatch alarms to start investigations and add events to investigations. If you create your investigation group with `CreateInvestigationGroup` and you want to enable alarms to do this, you must use `PutInvestigationGroupPolicy` to create a resource policy that grants this permission to CloudWatch alarms.<br>For more information about configuring CloudWatch alarms, see [Using Amazon CloudWatch alarms](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/AlarmThatSendsEmail.html)
- HTTP: `POST /investigationGroups` (success 201)
- CLI: `aws aiops create-investigation-group`
- boto3: `create_investigation_group` (client `aiops`)
- IAM actions: `aiops:CreateInvestigationGroup`, `aiops:TagResource`, `iam:PassRole`
- Idempotent

Request (`CreateInvestigationGroupInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | length 1..512; pattern `^[\-_A-Za-z0-9\[\]\(\)\{\}\.: ]+$` | Provides a name for the investigation group. |
| `roleArn` | string | body | yes | length 20..2048; pattern `^arn:.*$` | Specify the ARN of the IAM role that CloudWatch investigations will use when it gathers investigation data. The permissions in this role determine which of your resources that CloudWatch investigations will have access to during investigations.<br>For more information, see [How to control what data CloudWatch investigations has access to during investigations](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/Investigations-Security.html#Investigations-Security-Data). |
| `encryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | body | no |  | Use this structure if you want to use a customer managed KMS key to encrypt your investigation data. If you omit this parameter, CloudWatch investigations will use an Amazon Web Services key to encrypt the data. For more information, see [Encryption of investigation data](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/Investigations-Security.html#Investigations-KMS). |
| `retentionInDays` | long | body | no | range 7..90 | Specify how long that investigation data is kept. For more information, see [Operational investigation data retention](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/Investigations-Retention.html).<br>If you omit this parameter, the default of 90 days is used. |
| `tags` | map<string, string> | body | no |  | A list of key-value pairs to associate with the investigation group. You can associate as many as 50 tags with an investigation group. To be able to associate tags when you create the investigation group, you must have the `cloudwatch:TagResource` permission.<br>Tags can help you organize and categorize your resources. You can also use them to scope user permissions by granting a user permission to access or change only resources with certain tag values. |
| `tagKeyBoundaries` | list<string> | body | no |  | Enter the existing custom tag keys for custom applications in your system. Resource tags help CloudWatch investigations narrow the search space when it is unable to discover definite relationships between resources. For example, to discover that an Amazon ECS service depends on an Amazon RDS database, CloudWatch investigations can discover this relationship using data sources such as X-Ray and CloudWatch Application Signals. However, if you haven't deployed these features, CloudWatch investigations will attempt to identify possible relationships. Tag boundaries can be used to narrow the resources that will be discovered by CloudWatch investigations in these cases.<br>You don't need to enter tags created by myApplications or CloudFormation, because CloudWatch investigations can automatically detect those tags. |
| `chatbotNotificationChannel` | map<string, list<string>> | body | no |  | Use this structure to integrate CloudWatch investigations with chat applications. This structure is a string array. For the first string, specify the ARN of an Amazon SNS topic. For the array of strings, specify the ARNs of one or more chat applications configurations that you want to associate with that topic. For more information about these configuration ARNs, see [Getting started with Amazon Q in chat applications](https://docs.aws.amazon.com/chatbot/latest/adminguide/getting-started.html) and [Resource type defined by Amazon Web Services Chatbot](https://docs.aws.amazon.com/service-authorization/latest/reference/list_awschatbot.html#awschatbot-resources-for-iam-policies). |
| `isCloudTrailEventHistoryEnabled` | boolean | body | no |  | Specify `true` to enable CloudWatch investigations to have access to change events that are recorded by CloudTrail. The default is `true`. |
| `crossAccountConfigurations` | list<[CrossAccountConfiguration](shapes-1.md#crossaccountconfiguration)> | body | no | length 0..25 | List of `sourceRoleArn` values that have been configured for cross-account access. |

Response (`CreateInvestigationGroupOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | body | pattern `^arn:(aws\|aws-us-gov\|aws-cn\|aws-iso\|aws-iso-b):aiops:[a-zA-Z0-9-]*:[0-9]{12}:investigation-group\/[A-Za-z0-9]{16}$` | The ARN of the investigation group that you just created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteInvestigationGroup`

- Deletes the specified investigation group from your account. You can currently have one investigation group per Region in your account. After you delete an investigation group, you can later create a new investigation group in the same Region.
- HTTP: `DELETE /investigationGroups/{identifier}` (success 200)
- CLI: `aws aiops delete-investigation-group`
- boto3: `delete_investigation_group` (client `aiops`)
- IAM actions: `aiops:DeleteInvestigationGroup`
- Idempotent

Request (`DeleteInvestigationGroupRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `identifier` | string | uri | yes | pattern `^(?:[\-_A-Za-z0-9]{1,512}\|arn:(aws\|aws-us-gov\|aws-cn\|aws-iso\|aws-iso-b):aiops:[a-zA-Z0-9-]*:[0-9]{12}:investigation-group\/[A-Za-z0-9]{16})$` | Specify either the name or the ARN of the investigation group that you want to delete. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `DeleteInvestigationGroupPolicy`

- Removes the IAM resource policy from being associated with the investigation group that you specify.
- HTTP: `DELETE /investigationGroups/{identifier}/policy` (success 200)
- CLI: `aws aiops delete-investigation-group-policy`
- boto3: `delete_investigation_group_policy` (client `aiops`)
- IAM actions: `aiops:DeleteInvestigationGroupPolicy`
- Idempotent

Request (`DeleteInvestigationGroupPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `identifier` | string | uri | yes | pattern `^(?:[\-_A-Za-z0-9]{1,512}\|arn:(aws\|aws-us-gov\|aws-cn\|aws-iso\|aws-iso-b):aiops:[a-zA-Z0-9-]*:[0-9]{12}:investigation-group\/[A-Za-z0-9]{16})$` | Specify either the name or the ARN of the investigation group that you want to remove the policy from. |

Response (`DeleteInvestigationGroupPolicyOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetInvestigationGroup`

- Returns the configuration information for the specified investigation group.
- HTTP: `GET /investigationGroups/{identifier}` (success 200)
- CLI: `aws aiops get-investigation-group`
- boto3: `get_investigation_group` (client `aiops`)
- IAM actions: `aiops:GetInvestigationGroup`
- Read-only

Request (`GetInvestigationGroupRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `identifier` | string | uri | yes | pattern `^(?:[\-_A-Za-z0-9]{1,512}\|arn:(aws\|aws-us-gov\|aws-cn\|aws-iso\|aws-iso-b):aiops:[a-zA-Z0-9-]*:[0-9]{12}:investigation-group\/[A-Za-z0-9]{16})$` | Specify either the name or the ARN of the investigation group that you want to view. This is used to set the name of the investigation group. |

Response (`GetInvestigationGroupResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `createdBy` | string | body | length 1..512; pattern `^[\-_\/A-Za-z0-9:\.]+$` | The name of the user who created the investigation group. |
| `createdAt` | long | body |  | The date and time that the investigation group was created. |
| `lastModifiedBy` | string | body | length 1..512; pattern `^[\-_\/A-Za-z0-9:\.]+$` | The name of the user who created the investigation group. |
| `lastModifiedAt` | long | body |  | The date and time that the investigation group was most recently modified. |
| `name` | string | body | length 1..512; pattern `^[\-_A-Za-z0-9\[\]\(\)\{\}\.: ]+$` | The name of the investigation group. |
| `arn` | string | body | pattern `^arn:(aws\|aws-us-gov\|aws-cn\|aws-iso\|aws-iso-b):aiops:[a-zA-Z0-9-]*:[0-9]{12}:investigation-group\/[A-Za-z0-9]{16}$` | The Amazon Resource Name (ARN) of the investigation group. |
| `roleArn` | string | body | length 20..2048; pattern `^arn:.*$` | The ARN of the IAM role that the investigation group uses for permissions to gather data. |
| `encryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | body |  | Specifies the customer managed KMS key that the investigation group uses to encrypt data, if there is one. If not, the investigation group uses an Amazon Web Services key to encrypt the data. |
| `retentionInDays` | long | body | range 7..90 | Specifies how long that investigation data is kept. |
| `chatbotNotificationChannel` | map<string, list<string>> | body |  | This structure is a string array. The first string is the ARN of a Amazon SNS topic. The array of strings display the ARNs of chat applications configurations that are associated with that topic. For more information about these configuration ARNs, see [Getting started with Amazon Q in chat applications](https://docs.aws.amazon.com/chatbot/latest/adminguide/getting-started.html) and [Resource type defined by Amazon Web Services Chatbot](https://docs.aws.amazon.com/service-authorization/latest/reference/list_awschatbot.html#awschatbot-resources-for-iam-policies). |
| `tagKeyBoundaries` | list<string> | body |  | Displays the custom tag keys for custom applications in your system that you have specified in the investigation group. Resource tags help CloudWatch investigations narrow the search space when it is unable to discover definite relationships between resources. |
| `isCloudTrailEventHistoryEnabled` | boolean | body |  | Specifies whether CloudWatch investigationshas access to change events that are recorded by CloudTrail. |
| `crossAccountConfigurations` | list<[CrossAccountConfiguration](shapes-1.md#crossaccountconfiguration)> | body | length 0..25 | Lists the `AWSAccountId` of the accounts configured for cross-account access and the results of the last scan performed on each account. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `GetInvestigationGroupPolicy`

- Returns the JSON of the IAM resource policy associated with the specified investigation group in a string. For example, `{\"Version\":\"2012-10-17\",\"Statement\":[{\"Effect\":\"Allow\",\"Principal\":{\"Service\":\"aiops.alarms.cloudwatch.amazonaws.com\"},\"Action\":[\"aiops:CreateInvestigation\",\"aiops:CreateInvestigationEvent\"],\"Resource\":\"*\",\"Condition\":{\"StringEquals\":{\"aws:SourceAccount\":\"111122223333\"},\"ArnLike\":{\"aws:SourceArn\":\"arn:aws:cloudwatch:us-east-1:111122223333:alarm:*\"}}}]}`.
- HTTP: `GET /investigationGroups/{identifier}/policy` (success 200)
- CLI: `aws aiops get-investigation-group-policy`
- boto3: `get_investigation_group_policy` (client `aiops`)
- IAM actions: `aiops:GetInvestigationGroupPolicy`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `aiops:CreateInvestigation`, `aiops:CreateInvestigationEvent`
- Read-only

Request (`GetInvestigationGroupPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `identifier` | string | uri | yes | pattern `^(?:[\-_A-Za-z0-9]{1,512}\|arn:(aws\|aws-us-gov\|aws-cn\|aws-iso\|aws-iso-b):aiops:[a-zA-Z0-9-]*:[0-9]{12}:investigation-group\/[A-Za-z0-9]{16})$` | Specify either the name or the ARN of the investigation group that you want to view the policy of. |

Response (`GetInvestigationGroupPolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `investigationGroupArn` | string | body | pattern `^arn:(aws\|aws-us-gov\|aws-cn\|aws-iso\|aws-iso-b):aiops:[a-zA-Z0-9-]*:[0-9]{12}:investigation-group\/[A-Za-z0-9]{16}$` | The Amazon Resource Name (ARN) of the investigation group that you want to view the policy of. |
| `policy` | string | body | length 1..32768; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]+$` | The policy, in JSON format. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListInvestigationGroups`

- Returns the ARN and name of each investigation group in the account.
- HTTP: `GET /investigationGroups` (success 200)
- CLI: `aws aiops list-investigation-groups`
- boto3: `list_investigation_groups` (client `aiops`)
- IAM actions: `aiops:ListInvestigationGroups`
- Paginated: inputToken `nextToken`, pageSize `maxResults`, outputToken `nextToken`, items `investigationGroups`
- Read-only

Request (`ListInvestigationGroupsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no | length 0..2048; sensitive | Include this value, if it was returned by the previous operation, to get the next set of service operations. |
| `maxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of results to return in one operation. If you omit this parameter, the default of 50 is used. |

Response (`ListInvestigationGroupsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length 0..2048; sensitive | Include this value in your next use of this operation to get the next set of service operations. |
| `investigationGroups` | list<[ListInvestigationGroupsModel](shapes-1.md#listinvestigationgroupsmodel)> | body |  | An array of structures, where each structure contains the information about one investigation group in the account. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `ListTagsForResource`

- Displays the tags associated with a CloudWatch investigations resource. Currently, investigation groups support tagging.
- HTTP: `GET /tags/{resourceArn}`
- CLI: `aws aiops list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `aiops`)
- IAM actions: `aiops:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes |  | The ARN of the CloudWatch investigations resource that you want to view tags for. You can use the `ListInvestigationGroups` operation to find the ARNs of investigation groups.<br>The ARN format for an investigation group is `arn:aws:aiops:Region:account-id:investigation-group:investigation-group-id`. |

Response (`ListTagsForResourceOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tags` | map<string, string> | body |  | The list of tag keys and values associated with the resource you specified. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `PutInvestigationGroupPolicy`

- Creates an IAM resource policy and assigns it to the specified investigation group.<br>If you create your investigation group with `CreateInvestigationGroup` and you want to enable CloudWatch alarms to create investigations and add events to investigations, you must use this operation to create a policy similar to this example.<br>`{ "Version": "2008-10-17", "Statement": [ { "Effect": "Allow", "Principal": { "Service": "aiops.alarms.cloudwatch.amazonaws.com" }, "Action": [ "aiops:CreateInvestigation", "aiops:CreateInvestigationEvent" ], "Resource": "*", "Condition": { "StringEquals": { "aws:SourceAccount": "account-id" }, "ArnLike": { "aws:SourceArn": "arn:aws:cloudwatch:region:account-id:alarm:*" } } } ] }`
- HTTP: `POST /investigationGroups/{identifier}/policy` (success 200)
- CLI: `aws aiops put-investigation-group-policy`
- boto3: `put_investigation_group_policy` (client `aiops`)
- IAM actions: `aiops:PutInvestigationGroupPolicy`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `aiops:CreateInvestigation`, `aiops:CreateInvestigationEvent`
- Idempotent

Request (`PutInvestigationGroupPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `identifier` | string | uri | yes | pattern `^(?:[\-_A-Za-z0-9]{1,512}\|arn:(aws\|aws-us-gov\|aws-cn\|aws-iso\|aws-iso-b):aiops:[a-zA-Z0-9-]*:[0-9]{12}:investigation-group\/[A-Za-z0-9]{16})$` | Specify either the name or the ARN of the investigation group that you want to assign the policy to. |
| `policy` | string | body | yes | length 1..32768; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]+$` | The policy, in JSON format. |

Response (`PutInvestigationGroupPolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `investigationGroupArn` | string | body | pattern `^arn:(aws\|aws-us-gov\|aws-cn\|aws-iso\|aws-iso-b):aiops:[a-zA-Z0-9-]*:[0-9]{12}:investigation-group\/[A-Za-z0-9]{16}$` | The ARN of the investigation group that will use this policy. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `TagResource`

- Assigns one or more tags (key-value pairs) to the specified resource.<br>Tags can help you organize and categorize your resources. You can also use them to scope user permissions by granting a user permission to access or change only resources with certain tag values.<br>Tags don't have any semantic meaning to Amazon Web Services and are interpreted strictly as strings of characters.<br>You can associate as many as 50 tags with a resource.
- HTTP: `POST /tags/{resourceArn}`
- CLI: `aws aiops tag-resource`
- boto3: `tag_resource` (client `aiops`)
- IAM actions: `aiops:TagResource`
- Idempotent

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the resource that you want to apply the tags to. You can use the `ListInvestigationGroups` operation to find the ARNs of investigation groups. |
| `tags` | map<string, string> | body | yes |  | The list of key-value pairs to associate with the resource. |

Response (`TagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UntagResource`

- Removes one or more tags from the specified resource.
- HTTP: `DELETE /tags/{resourceArn}`
- CLI: `aws aiops untag-resource`
- boto3: `untag_resource` (client `aiops`)
- IAM actions: `aiops:UntagResource`
- Idempotent

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the resource that you want to remove the tags from. You can use the`ListInvestigationGroups` operation to find the ARNs of investigation groups. |
| `tagKeys` | list<string> | query `tagKeys` | yes | length ..50 | The list of tag keys to remove from the resource. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateInvestigationGroup`

- Updates the configuration of the specified investigation group.
- HTTP: `PATCH /investigationGroups/{identifier}` (success 200)
- CLI: `aws aiops update-investigation-group`
- boto3: `update_investigation_group` (client `aiops`)
- IAM actions: `aiops:UpdateInvestigationGroup`, `iam:PassRole`
- Idempotent

Request (`UpdateInvestigationGroupRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `identifier` | string | uri | yes | pattern `^(?:[\-_A-Za-z0-9]{1,512}\|arn:(aws\|aws-us-gov\|aws-cn\|aws-iso\|aws-iso-b):aiops:[a-zA-Z0-9-]*:[0-9]{12}:investigation-group\/[A-Za-z0-9]{16})$` | Specify either the name or the ARN of the investigation group that you want to modify. |
| `roleArn` | string | body | no | length 20..2048; pattern `^arn:.*$` | Specify this field if you want to change the IAM role that CloudWatch investigations will use when it gathers investigation data. To do so, specify the ARN of the new role.<br>The permissions in this role determine which of your resources that CloudWatch investigations will have access to during investigations.<br>For more information, see [How to control what data CloudWatch investigations has access to during investigations](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/Investigations-Security.html#Investigations-Security-Data). |
| `encryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | body | no |  | Use this structure if you want to use a customer managed KMS key to encrypt your investigation data. If you omit this parameter, CloudWatch investigations will use an Amazon Web Services key to encrypt the data. For more information, see [Encryption of investigation data](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/Investigations-Security.html#Investigations-KMS). |
| `tagKeyBoundaries` | list<string> | body | no |  | Enter the existing custom tag keys for custom applications in your system. Resource tags help CloudWatch investigations narrow the search space when it is unable to discover definite relationships between resources. For example, to discover that an Amazon ECS service depends on an Amazon RDS database, CloudWatch investigations can discover this relationship using data sources such as X-Ray and CloudWatch Application Signals. However, if you haven't deployed these features, CloudWatch investigations will attempt to identify possible relationships. Tag boundaries can be used to narrow the resources that will be discovered by CloudWatch investigations in these cases.<br>You don't need to enter tags created by myApplications or CloudFormation, because CloudWatch investigations can automatically detect those tags. |
| `chatbotNotificationChannel` | map<string, list<string>> | body | no |  | Use this structure to integrate CloudWatch investigations with chat applications. This structure is a string array. For the first string, specify the ARN of an Amazon SNS topic. For the array of strings, specify the ARNs of one or more chat applications configurations that you want to associate with that topic. For more information about these configuration ARNs, see [Getting started with Amazon Q in chat applications](https://docs.aws.amazon.com/chatbot/latest/adminguide/getting-started.html) and [Resource type defined by Amazon Web Services Chatbot](https://docs.aws.amazon.com/service-authorization/latest/reference/list_awschatbot.html#awschatbot-resources-for-iam-policies). |
| `isCloudTrailEventHistoryEnabled` | boolean | body | no |  | Specify `true` to enable CloudWatch investigations to have access to change events that are recorded by CloudTrail. The default is `true`. |
| `crossAccountConfigurations` | list<[CrossAccountConfiguration](shapes-1.md#crossaccountconfiguration)> | body | no | length 0..25 | Used to configure cross-account access for an investigation group. It allows the investigation group to access resources in other accounts. |

Response (`UpdateInvestigationGroupOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/aiops/service/2018-05-10/aiops-2018-05-10.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_aiops.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation. "Also named in the description" lists permissions that the operation's own description names but the reference does not map to it.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/aiops/2018-05-10/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/aiops/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
