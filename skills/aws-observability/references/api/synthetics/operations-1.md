---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/synthetics/service/2017-10-11/synthetics-2017-10-11.json
---

# Synthetics operations (synthetics)

## Signature / Usage

Operations of `synthetics` (sdkId `synthetics`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AssociateResource`, built from the `smithy.api#http` trait; no values or body.

```http
PATCH /group/{GroupIdentifier}/associate HTTP/1.1
```

## Options / Props

### `AssociateResource`

- Associates a canary with a group. Using groups can help you with managing and automating your canaries, and you can also view aggregated run results and statistics for all canaries in a group.<br>You must run this operation in the Region where the canary exists.
- HTTP: `PATCH /group/{GroupIdentifier}/associate` (success 200)
- CLI: `aws synthetics associate-resource`
- boto3: `associate_resource` (client `synthetics`)
- IAM actions: `synthetics:AssociateResource`

Request (`AssociateResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GroupIdentifier` | string | uri | yes | length 1..128 | Specifies the group. You can specify the group name, the ARN, or the group ID as the `GroupIdentifier`. |
| `ResourceArn` | string | body | yes | length 1..2048; pattern `^arn:(aws[a-zA-Z-]*)?:synthetics:[a-z]{2,4}(-[a-z]{2,4})?-[a-z]+-\d{1}:\d{12}:canary:[0-9a-z_\-]{1,255}$` | The ARN of the canary that you want to associate with the specified group. |

Response (`AssociateResourceResponse`):

(no members)

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateCanary`

- Creates a canary. Canaries are scripts that monitor your endpoints and APIs from the outside-in. Canaries help you check the availability and latency of your web services and troubleshoot anomalies by investigating load time data, screenshots of the UI, logs, and metrics. You can set up a canary to run continuously or just once.<br>Do not use `CreateCanary` to modify an existing canary. Use [UpdateCanary](https://docs.aws.amazon.com/AmazonSynthetics/latest/APIReference/API_UpdateCanary.html) instead.<br>To create canaries, you must have the `CloudWatchSyntheticsFullAccess` policy. If you are creating a new IAM role for the canary, you also need the `iam:CreateRole`, `iam:CreatePolicy` and `iam:AttachRolePolicy` permissions. For more information, see [Necessary Roles and Permissions](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Synthetics_Canaries_Roles).<br>Do not include secrets or proprietary information in your canary names. The canary name makes up part of the Amazon Resource Name (ARN) for the canary, and the ARN is included in outbound calls over the internet. For more information, see [Security Considerations for Synthetics Canaries](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/servicelens_canaries_security.html).
- HTTP: `POST /canary` (success 200)
- CLI: `aws synthetics create-canary`
- boto3: `create_canary` (client `synthetics`)
- IAM actions: `synthetics:CreateCanary`, `synthetics:TagResource`, `iam:PassRole`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `iam:CreateRole`, `iam:CreatePolicy`, `iam:AttachRolePolicy`

Request (`CreateCanaryRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | body | yes | length 1..255; pattern `^[0-9a-z_\-]+$` | The name for this canary. Be sure to give it a descriptive name that distinguishes it from other canaries in your account.<br>Do not include secrets or proprietary information in your canary names. The canary name makes up part of the canary ARN, and the ARN is included in outbound calls over the internet. For more information, see [Security Considerations for Synthetics Canaries](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/servicelens_canaries_security.html). |
| `Code` | [CanaryCodeInput](shapes-1.md#canarycodeinput) | body | yes |  | A structure that includes the entry point from which the canary should start running your script. If the script is stored in an Amazon S3 bucket, the bucket name, key, and version are also included. |
| `ArtifactS3Location` | string | body | yes | length 1..1024 | The location in Amazon S3 where Synthetics stores artifacts from the test runs of this canary. Artifacts include the log file, screenshots, and HAR files. The name of the Amazon S3 bucket can't include a period (.). |
| `ExecutionRoleArn` | string | body | yes | length 1..2048; pattern `^arn:(aws[a-zA-Z-]*)?:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The ARN of the IAM role to be used to run the canary. This role must already exist, and must include `lambda.amazonaws.com` as a principal in the trust policy. The role must also have the following permissions:<br>- `s3:PutObject`<br>- `s3:GetBucketLocation`<br>- `s3:ListAllMyBuckets`<br>- `cloudwatch:PutMetricData`<br>- `logs:CreateLogGroup`<br>- `logs:CreateLogStream`<br>- `logs:PutLogEvents` |
| `Schedule` | [CanaryScheduleInput](shapes-1.md#canaryscheduleinput) | body | yes |  | A structure that contains information about how often the canary is to run and when these test runs are to stop. |
| `RunConfig` | [CanaryRunConfigInput](shapes-1.md#canaryrunconfiginput) | body | no |  | A structure that contains the configuration for individual canary runs, such as timeout value and environment variables.<br>Important:<br>Environment variable keys and values are encrypted at rest using Amazon Web Services owned KMS keys. However, the environment variables are not encrypted on the client side. Do not store sensitive information in them. |
| `SuccessRetentionPeriodInDays` | integer | body | no | range 1..1024 | The number of days to retain data about successful runs of this canary. If you omit this field, the default of 31 days is used. The valid range is 1 to 455 days.<br>This setting affects the range of information returned by [GetCanaryRuns](https://docs.aws.amazon.com/AmazonSynthetics/latest/APIReference/API_GetCanaryRuns.html), as well as the range of information displayed in the Synthetics console. |
| `FailureRetentionPeriodInDays` | integer | body | no | range 1..1024 | The number of days to retain data about failed runs of this canary. If you omit this field, the default of 31 days is used. The valid range is 1 to 455 days.<br>This setting affects the range of information returned by [GetCanaryRuns](https://docs.aws.amazon.com/AmazonSynthetics/latest/APIReference/API_GetCanaryRuns.html), as well as the range of information displayed in the Synthetics console. |
| `RuntimeVersion` | string | body | yes | length 1..1024 | Specifies the runtime version to use for the canary. For a list of valid runtime versions and more information about runtime versions, see [Canary Runtime Versions](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Synthetics_Canaries_Library.html). |
| `VpcConfig` | [VpcConfigInput](shapes-1.md#vpcconfiginput) | body | no |  | If this canary is to test an endpoint in a VPC, this structure contains information about the subnet and security groups of the VPC endpoint. For more information, see [Running a Canary in a VPC](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Synthetics_Canaries_VPC.html). |
| `ResourcesToReplicateTags` | list<[ResourceToTag](shapes-1.md#resourcetotag)> | body | no | length 1..1 | To have the tags that you apply to this canary also be applied to the Lambda function that the canary uses, specify this parameter with the value `lambda-function`.<br>If you specify this parameter and don't specify any tags in the `Tags` parameter, the canary creation fails. |
| `ProvisionedResourceCleanup` | [ProvisionedResourceCleanupSetting](shapes-1.md#provisionedresourcecleanupsetting) | body | no |  | Specifies whether to also delete the Lambda functions and layers used by this canary when the canary is deleted. If you omit this parameter, the default of `AUTOMATIC` is used, which means that the Lambda functions and layers will be deleted when the canary is deleted.<br>If the value of this parameter is `OFF`, then the value of the `DeleteLambda` parameter of the [DeleteCanary](https://docs.aws.amazon.com/AmazonSynthetics/latest/APIReference/API_DeleteCanary.html) operation determines whether the Lambda functions and layers will be deleted. |
| `BrowserConfigs` | list<[BrowserConfig](shapes-1.md#browserconfig)> | body | no | length 1..2 | CloudWatch Synthetics now supports multibrowser canaries for `syn-nodejs-puppeteer-11.0` and `syn-nodejs-playwright-3.0` runtimes. This feature allows you to run your canaries on both Firefox and Chrome browsers. To create a multibrowser canary, you need to specify the BrowserConfigs with a list of browsers you want to use.<br>Note:<br>If not specified, `browserConfigs` defaults to Chrome. |
| `AddReplicaLocations` | list<[AddReplicaLocationInput](shapes-1.md#addreplicalocationinput)> | body | no | length 1..50 | A list of locations (Amazon Web Services Regions) to add as replicas for the canary. Each location specifies a Region and optional VPC configuration for the replica. You can add up to 50 replica locations. |
| `Tags` | map<string, string> | body | no | length 1..50 | A list of key-value pairs to associate with the canary. You can associate as many as 50 tags with a canary.<br>Tags can help you organize and categorize your resources. You can also use them to scope user permissions, by granting a user permission to access or change only the resources that have certain tag values.<br>To have the tags that you apply to this canary also be applied to the Lambda function that the canary uses, specify this parameter with the value `lambda-function`. |
| `ArtifactConfig` | [ArtifactConfigInput](shapes-1.md#artifactconfiginput) | body | no |  | A structure that contains the configuration for canary artifacts, including the encryption-at-rest settings for artifacts that the canary uploads to Amazon S3. |
| `KmsKeyArn` | string | body | no | length 1..2048; pattern `^arn:(aws[a-zA-Z-]*)?:kms:[a-z]{2,4}(-[a-z]{2,4})?-[a-z]+-\d{1}:\d{12}:key/[\w\-\/]+$` | The Amazon Resource Name (ARN) of the customer-managed AWS Key Management Service (AWS KMS) key used to encrypt the canary's AWS Lambda function environment variables at rest. If you don't specify a value, the service uses an AWS-managed key. |

Response (`CreateCanaryResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Canary` | [Canary](shapes-1.md#canary) | body |  | The full details about the canary you have created. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`RequestEntityTooLargeException`](shapes-1.md#requestentitytoolargeexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateGroup`

- Creates a group which you can use to associate canaries with each other, including cross-Region canaries. Using groups can help you with managing and automating your canaries, and you can also view aggregated run results and statistics for all canaries in a group.<br>Groups are global resources. When you create a group, it is replicated across Amazon Web Services Regions, and you can view it and add canaries to it from any Region. Although the group ARN format reflects the Region name where it was created, a group is not constrained to any Region. This means that you can put canaries from multiple Regions into the same group, and then use that group to view and manage all of those canaries in a single view.<br>Groups are supported in all Regions except the Regions that are disabled by default. For more information about these Regions, see [Enabling a Region](https://docs.aws.amazon.com/general/latest/gr/rande-manage.html#rande-manage-enable).<br>Each group can contain as many as 10 canaries. You can have as many as 20 groups in your account. Any single canary can be a member of up to 10 groups.
- HTTP: `POST /group` (success 200)
- CLI: `aws synthetics create-group`
- boto3: `create_group` (client `synthetics`)
- IAM actions: `synthetics:CreateGroup`, `synthetics:TagResource`

Request (`CreateGroupRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | body | yes | length 1..64 | The name for the group. It can include any Unicode characters.<br>The names for all groups in your account, across all Regions, must be unique. |
| `Tags` | map<string, string> | body | no | length 1..50 | A list of key-value pairs to associate with the group. You can associate as many as 50 tags with a group.<br>Tags can help you organize and categorize your resources. You can also use them to scope user permissions, by granting a user permission to access or change only the resources that have certain tag values. |

Response (`CreateGroupResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Group` | [Group](shapes-1.md#group) | body |  | A structure that contains information about the group that was just created. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteCanary`

- Permanently deletes the specified canary.<br>If the canary's `ProvisionedResourceCleanup` field is set to `AUTOMATIC` or you specify `DeleteLambda` in this operation as `true`, CloudWatch Synthetics also deletes the Lambda functions and layers that are used by the canary.<br>Other resources used and created by the canary are not automatically deleted. After you delete a canary, you should also delete the following:<br>- The CloudWatch alarms created for this canary. These alarms have a name of `Synthetics-Alarm-first-198-characters-of-canary-name-canaryId-alarm number`<br>- Amazon S3 objects and buckets, such as the canary's artifact location.<br>- IAM roles created for the canary. If they were created in the console, these roles have the name `role/service-role/CloudWatchSyntheticsRole-First-21-Characters-of-CanaryName`<br>- CloudWatch Logs log groups created for the canary. These logs groups have the name `/aws/lambda/cwsyn-First-21-Characters-of-CanaryName`<br>Before you delete a canary, you might want to use `GetCanary` to display the information about this canary. Make note of the information returned by this operation so that you can delete these resources after you delete the canary.
- HTTP: `DELETE /canary/{Name}` (success 200)
- CLI: `aws synthetics delete-canary`
- boto3: `delete_canary` (client `synthetics`)
- IAM actions: `synthetics:DeleteCanary`

Request (`DeleteCanaryRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | uri | yes | length 1..255; pattern `^[0-9a-z_\-]+$` | The name of the canary that you want to delete. To find the names of your canaries, use [DescribeCanaries](https://docs.aws.amazon.com/AmazonSynthetics/latest/APIReference/API_DescribeCanaries.html). |
| `DeleteLambda` | boolean | query `deleteLambda` | no | model default `false` | Specifies whether to also delete the Lambda functions and layers used by this canary. The default is `false`.<br>Your setting for this parameter is used only if the canary doesn't have `AUTOMATIC` for its `ProvisionedResourceCleanup` field. If that field is set to `AUTOMATIC`, then the Lambda functions and layers will be deleted when this canary is deleted.<br>Type: Boolean |

Response (`DeleteCanaryResponse`):

(no members)

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteGroup`

- Deletes a group. The group doesn't need to be empty to be deleted. If there are canaries in the group, they are not deleted when you delete the group.<br>Groups are a global resource that appear in all Regions, but the request to delete a group must be made from its home Region. You can find the home Region of a group within its ARN.
- HTTP: `DELETE /group/{GroupIdentifier}` (success 200)
- CLI: `aws synthetics delete-group`
- boto3: `delete_group` (client `synthetics`)
- IAM actions: `synthetics:DeleteGroup`

Request (`DeleteGroupRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GroupIdentifier` | string | uri | yes | length 1..128 | Specifies which group to delete. You can specify the group name, the ARN, or the group ID as the `GroupIdentifier`. |

Response (`DeleteGroupResponse`):

(no members)

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeCanaries`

- This operation returns a list of the canaries in your account, along with full details about each canary.<br>This operation supports resource-level authorization using an IAM policy and the `Names` parameter. If you specify the `Names` parameter, the operation is successful only if you have authorization to view all the canaries that you specify in your request. If you do not have permission to view any of the canaries, the request fails with a 403 response.<br>You are required to use the `Names` parameter if you are logged on to a user or role that has an IAM policy that restricts which canaries that you are allowed to view. For more information, see [Limiting a user to viewing specific canaries](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Synthetics_Canaries_Restricted.html).
- HTTP: `POST /canaries` (success 200)
- CLI: `aws synthetics describe-canaries`
- boto3: `describe_canaries` (client `synthetics`)
- IAM actions: `synthetics:DescribeCanaries`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`DescribeCanariesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NextToken` | string | body | no | length 4..252 | A token that indicates that there is more data available. You can use this token in a subsequent operation to retrieve the next set of results. |
| `MaxResults` | integer | body | no | range 1..20 | Specify this parameter to limit how many canaries are returned each time you use the `DescribeCanaries` operation. If you omit this parameter, the default of 20 is used. |
| `Names` | list<string> | body | no | length 1..5 | Use this parameter to return only canaries that match the names that you specify here. You can specify as many as five canary names.<br>If you specify this parameter, the operation is successful only if you have authorization to view all the canaries that you specify in your request. If you do not have permission to view any of the canaries, the request fails with a 403 response.<br>You are required to use this parameter if you are logged on to a user or role that has an IAM policy that restricts which canaries that you are allowed to view. For more information, see [Limiting a user to viewing specific canaries](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Synthetics_Canaries_Restricted.html). |

Response (`DescribeCanariesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Canaries` | list<[Canary](shapes-1.md#canary)> | body |  | Returns an array. Each item in the array contains the full information about one canary. |
| `NextToken` | string | body | length 4..252 | A token that indicates that there is more data available. You can use this token in a subsequent `DescribeCanaries` operation to retrieve the next set of results. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeCanariesLastRun`

- Use this operation to see information from the most recent run of each canary that you have created.<br>This operation supports resource-level authorization using an IAM policy and the `Names` parameter. If you specify the `Names` parameter, the operation is successful only if you have authorization to view all the canaries that you specify in your request. If you do not have permission to view any of the canaries, the request fails with a 403 response.<br>You are required to use the `Names` parameter if you are logged on to a user or role that has an IAM policy that restricts which canaries that you are allowed to view. For more information, see [Limiting a user to viewing specific canaries](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Synthetics_Canaries_Restricted.html).
- HTTP: `POST /canaries/last-run` (success 200)
- CLI: `aws synthetics describe-canaries-last-run`
- boto3: `describe_canaries_last_run` (client `synthetics`)
- IAM actions: `synthetics:DescribeCanariesLastRun`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`DescribeCanariesLastRunRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NextToken` | string | body | no | length 4..252 | A token that indicates that there is more data available. You can use this token in a subsequent `DescribeCanariesLastRun` operation to retrieve the next set of results. |
| `MaxResults` | integer | body | no | range 1..100 | Specify this parameter to limit how many runs are returned each time you use the `DescribeLastRun` operation. If you omit this parameter, the default of 100 is used. |
| `Names` | list<string> | body | no | length 1..5 | Use this parameter to return only canaries that match the names that you specify here. You can specify as many as five canary names.<br>If you specify this parameter, the operation is successful only if you have authorization to view all the canaries that you specify in your request. If you do not have permission to view any of the canaries, the request fails with a 403 response.<br>You are required to use the `Names` parameter if you are logged on to a user or role that has an IAM policy that restricts which canaries that you are allowed to view. For more information, see [Limiting a user to viewing specific canaries](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Synthetics_Canaries_Restricted.html). |
| `BrowserType` | [BrowserType](shapes-1.md#browsertype) | body | no |  | The type of browser to use for the canary run. |

Response (`DescribeCanariesLastRunResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CanariesLastRun` | list<[CanaryLastRun](shapes-1.md#canarylastrun)> | body |  | An array that contains the information from the most recent run of each canary. |
| `NextToken` | string | body | length 4..252 | A token that indicates that there is more data available. You can use this token in a subsequent `DescribeCanariesLastRun` operation to retrieve the next set of results. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeRuntimeVersions`

- Returns a list of Synthetics canary runtime versions. For more information, see [Canary Runtime Versions](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Synthetics_Canaries_Library.html).
- HTTP: `POST /runtime-versions` (success 200)
- CLI: `aws synthetics describe-runtime-versions`
- boto3: `describe_runtime_versions` (client `synthetics`)
- IAM actions: `synthetics:DescribeRuntimeVersions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`DescribeRuntimeVersionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NextToken` | string | body | no | length 4..252 | A token that indicates that there is more data available. You can use this token in a subsequent `DescribeRuntimeVersions` operation to retrieve the next set of results. |
| `MaxResults` | integer | body | no | range 1..100 | Specify this parameter to limit how many runs are returned each time you use the `DescribeRuntimeVersions` operation. If you omit this parameter, the default of 100 is used. |

Response (`DescribeRuntimeVersionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RuntimeVersions` | list<[RuntimeVersion](shapes-1.md#runtimeversion)> | body |  | An array of objects that display the details about each Synthetics canary runtime version. |
| `NextToken` | string | body | length 4..252 | A token that indicates that there is more data available. You can use this token in a subsequent `DescribeRuntimeVersions` operation to retrieve the next set of results. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ValidationException`](shapes-1.md#validationexception)

### `DisassociateResource`

- Removes a canary from a group. You must run this operation in the Region where the canary exists.
- HTTP: `PATCH /group/{GroupIdentifier}/disassociate` (success 200)
- CLI: `aws synthetics disassociate-resource`
- boto3: `disassociate_resource` (client `synthetics`)
- IAM actions: `synthetics:DisassociateResource`

Request (`DisassociateResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GroupIdentifier` | string | uri | yes | length 1..128 | Specifies the group. You can specify the group name, the ARN, or the group ID as the `GroupIdentifier`. |
| `ResourceArn` | string | body | yes | length 1..2048; pattern `^arn:(aws[a-zA-Z-]*)?:synthetics:[a-z]{2,4}(-[a-z]{2,4})?-[a-z]+-\d{1}:\d{12}:canary:[0-9a-z_\-]{1,255}$` | The ARN of the canary that you want to remove from the specified group. |

Response (`DisassociateResourceResponse`):

(no members)

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetCanary`

- Retrieves complete information about one canary. You must specify the name of the canary that you want. To get a list of canaries and their names, use [DescribeCanaries](https://docs.aws.amazon.com/AmazonSynthetics/latest/APIReference/API_DescribeCanaries.html).
- HTTP: `GET /canary/{Name}` (success 200)
- CLI: `aws synthetics get-canary`
- boto3: `get_canary` (client `synthetics`)
- IAM actions: `synthetics:GetCanary`

Request (`GetCanaryRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | uri | yes | length 1..255; pattern `^[0-9a-z_\-]+$` | The name of the canary that you want details for. |
| `DryRunId` | string | query `dryRunId` | no | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The DryRunId associated with an existing canary’s dry run. You can use this DryRunId to retrieve information about the dry run. |

Response (`GetCanaryResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Canary` | [Canary](shapes-1.md#canary) | body |  | A structure that contains the full information about the canary. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetCanaryRuns`

- Retrieves a list of runs for a specified canary.
- HTTP: `POST /canary/{Name}/runs` (success 200)
- CLI: `aws synthetics get-canary-runs`
- boto3: `get_canary_runs` (client `synthetics`)
- IAM actions: `synthetics:GetCanaryRuns`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`GetCanaryRunsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | uri | yes | length 1..255; pattern `^[0-9a-z_\-]+$` | The name of the canary that you want to see runs for. |
| `NextToken` | string | body | no | length 4..252 | A token that indicates that there is more data available. You can use this token in a subsequent `GetCanaryRuns` operation to retrieve the next set of results.<br>Note:<br>When auto retry is enabled for the canary, the first subsequent retry is suffixed with \*1 indicating its the first retry and the next subsequent try is suffixed with \*2. |
| `MaxResults` | integer | body | no | range 1..100 | Specify this parameter to limit how many runs are returned each time you use the `GetCanaryRuns` operation. If you omit this parameter, the default of 100 is used. |
| `DryRunId` | string | body | no | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The DryRunId associated with an existing canary’s dry run. You can use this DryRunId to retrieve information about the dry run. |
| `RunType` | [RunType](shapes-1.md#runtype) | body | no |  | - When you provide `RunType=CANARY_RUN` and `dryRunId`, you will get an exception<br>- When a value is not provided for `RunType`, the default value is `CANARY_RUN`<br>- When `CANARY_RUN` is provided, all canary runs excluding dry runs are returned<br>- When `DRY_RUN` is provided, all dry runs excluding canary runs are returned |

Response (`GetCanaryRunsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CanaryRuns` | list<[CanaryRun](shapes-1.md#canaryrun)> | body |  | An array of structures. Each structure contains the details of one of the retrieved canary runs. |
| `NextToken` | string | body | length 4..252 | A token that indicates that there is more data available. You can use this token in a subsequent `GetCanaryRuns` operation to retrieve the next set of results. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetGroup`

- Returns information about one group. Groups are a global resource, so you can use this operation from any Region.
- HTTP: `GET /group/{GroupIdentifier}` (success 200)
- CLI: `aws synthetics get-group`
- boto3: `get_group` (client `synthetics`)
- IAM actions: `synthetics:GetGroup`

Request (`GetGroupRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GroupIdentifier` | string | uri | yes | length 1..128 | Specifies the group to return information for. You can specify the group name, the ARN, or the group ID as the `GroupIdentifier`. |

Response (`GetGroupResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Group` | [Group](shapes-1.md#group) | body |  | A structure that contains information about the group. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListAssociatedGroups`

- Returns a list of the groups that the specified canary is associated with. The canary that you specify must be in the current Region.
- HTTP: `POST /resource/{ResourceArn}/groups` (success 200)
- CLI: `aws synthetics list-associated-groups`
- boto3: `list_associated_groups` (client `synthetics`)
- IAM actions: `synthetics:ListAssociatedGroups`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListAssociatedGroupsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NextToken` | string | body | no | length 1..512; pattern `^.+$` | A token that indicates that there is more data available. You can use this token in a subsequent operation to retrieve the next set of results. |
| `MaxResults` | integer | body | no | range 1..20 | Specify this parameter to limit how many groups are returned each time you use the `ListAssociatedGroups` operation. If you omit this parameter, the default of 20 is used. |
| `ResourceArn` | string | uri | yes | length 1..2048; pattern `^arn:(aws[a-zA-Z-]*)?:synthetics:[a-z]{2,4}(-[a-z]{2,4})?-[a-z]+-\d{1}:\d{12}:canary:[0-9a-z_\-]{1,255}$` | The ARN of the canary that you want to view groups for. |

Response (`ListAssociatedGroupsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Groups` | list<[GroupSummary](shapes-1.md#groupsummary)> | body |  | An array of structures that contain information about the groups that this canary is associated with. |
| `NextToken` | string | body | length 1..512; pattern `^.+$` | A token that indicates that there is more data available. You can use this token in a subsequent `ListAssociatedGroups` operation to retrieve the next set of results. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListGroupResources`

- This operation returns a list of the ARNs of the canaries that are associated with the specified group.
- HTTP: `POST /group/{GroupIdentifier}/resources` (success 200)
- CLI: `aws synthetics list-group-resources`
- boto3: `list_group_resources` (client `synthetics`)
- IAM actions: `synthetics:ListGroupResources`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListGroupResourcesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NextToken` | string | body | no | length 1..512; pattern `^.+$` | A token that indicates that there is more data available. You can use this token in a subsequent operation to retrieve the next set of results. |
| `MaxResults` | integer | body | no | range 1..20 | Specify this parameter to limit how many canary ARNs are returned each time you use the `ListGroupResources` operation. If you omit this parameter, the default of 20 is used. |
| `GroupIdentifier` | string | uri | yes | length 1..128 | Specifies the group to return information for. You can specify the group name, the ARN, or the group ID as the `GroupIdentifier`. |

Response (`ListGroupResourcesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Resources` | list<string> | body |  | An array of ARNs. These ARNs are for the canaries that are associated with the group. |
| `NextToken` | string | body | length 1..512; pattern `^.+$` | A token that indicates that there is more data available. You can use this token in a subsequent `ListGroupResources` operation to retrieve the next set of results. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListGroups`

- Returns a list of all groups in the account, displaying their names, unique IDs, and ARNs. The groups from all Regions are returned.
- HTTP: `POST /groups` (success 200)
- CLI: `aws synthetics list-groups`
- boto3: `list_groups` (client `synthetics`)
- IAM actions: `synthetics:ListGroups`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListGroupsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NextToken` | string | body | no | length 1..512; pattern `^.+$` | A token that indicates that there is more data available. You can use this token in a subsequent operation to retrieve the next set of results. |
| `MaxResults` | integer | body | no | range 1..20 | Specify this parameter to limit how many groups are returned each time you use the `ListGroups` operation. If you omit this parameter, the default of 20 is used. |

Response (`ListGroupsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Groups` | list<[GroupSummary](shapes-1.md#groupsummary)> | body |  | An array of structures that each contain information about one group. |
| `NextToken` | string | body | length 4..252 | A token that indicates that there is more data available. You can use this token in a subsequent `ListGroups` operation to retrieve the next set of results. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTagsForResource`

- Displays the tags associated with a canary or group.
- HTTP: `GET /tags/{ResourceArn}` (success 200)
- CLI: `aws synthetics list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `synthetics`)
- IAM actions: `synthetics:ListTagsForResource`

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes | length 1..2048; pattern `^arn:(aws[a-zA-Z-]*)?:synthetics:[a-z]{2,4}(-[a-z]{2,4})?-[a-z]+-\d{1}:\d{12}:(canary\|group):[0-9a-z_\-]+$` | The ARN of the canary or group that you want to view tags for.<br>The ARN format of a canary is `arn:aws:synthetics:Region:account-id:canary:canary-name`.<br>The ARN format of a group is `arn:aws:synthetics:Region:account-id:group:group-name` |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Tags` | map<string, string> | body | length 1..50 | The list of tag keys and values associated with the resource that you specified. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `StartCanary`

- Use this operation to run a canary that has already been created. The frequency of the canary runs is determined by the value of the canary's `Schedule`. To see a canary's schedule, use [GetCanary](https://docs.aws.amazon.com/AmazonSynthetics/latest/APIReference/API_GetCanary.html).
- HTTP: `POST /canary/{Name}/start` (success 200)
- CLI: `aws synthetics start-canary`
- boto3: `start_canary` (client `synthetics`)
- IAM actions: `synthetics:StartCanary`

Request (`StartCanaryRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | uri | yes | length 1..255; pattern `^[0-9a-z_\-]+$` | The name of the canary that you want to run. To find canary names, use [DescribeCanaries](https://docs.aws.amazon.com/AmazonSynthetics/latest/APIReference/API_DescribeCanaries.html). |

Response (`StartCanaryResponse`):

(no members)

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `StartCanaryDryRun`

- Use this operation to start a dry run for a canary that has already been created
- HTTP: `POST /canary/{Name}/dry-run/start` (success 200)
- CLI: `aws synthetics start-canary-dry-run`
- boto3: `start_canary_dry_run` (client `synthetics`)
- IAM actions: `synthetics:StartCanaryDryRun`, `iam:PassRole`

Request (`StartCanaryDryRunRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | uri | yes | length 1..255; pattern `^[0-9a-z_\-]+$` | The name of the canary that you want to dry run. To find canary names, use [DescribeCanaries](https://docs.aws.amazon.com/AmazonSynthetics/latest/APIReference/API_DescribeCanaries.html). |
| `Code` | [CanaryCodeInput](shapes-1.md#canarycodeinput) | body | no |  |  |
| `RuntimeVersion` | string | body | no | length 1..1024 | Specifies the runtime version to use for the canary. For a list of valid runtime versions and for more information about runtime versions, see [Canary Runtime Versions](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Synthetics_Canaries_Library.html). |
| `RunConfig` | [CanaryRunConfigInput](shapes-1.md#canaryrunconfiginput) | body | no |  |  |
| `VpcConfig` | [VpcConfigInput](shapes-1.md#vpcconfiginput) | body | no |  |  |
| `ExecutionRoleArn` | string | body | no | length 1..2048; pattern `^arn:(aws[a-zA-Z-]*)?:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The ARN of the IAM role to be used to run the canary. This role must already exist, and must include `lambda.amazonaws.com` as a principal in the trust policy. The role must also have the following permissions: |
| `SuccessRetentionPeriodInDays` | integer | body | no | range 1..1024 | The number of days to retain data about successful runs of this canary. If you omit this field, the default of 31 days is used. The valid range is 1 to 455 days.<br>This setting affects the range of information returned by [GetCanaryRuns](https://docs.aws.amazon.com/AmazonSynthetics/latest/APIReference/API_GetCanaryRuns.html), as well as the range of information displayed in the Synthetics console. |
| `FailureRetentionPeriodInDays` | integer | body | no | range 1..1024 | The number of days to retain data about failed runs of this canary. If you omit this field, the default of 31 days is used. The valid range is 1 to 455 days.<br>This setting affects the range of information returned by [GetCanaryRuns](https://docs.aws.amazon.com/AmazonSynthetics/latest/APIReference/API_GetCanaryRuns.html), as well as the range of information displayed in the Synthetics console. |
| `VisualReference` | [VisualReferenceInput](shapes-1.md#visualreferenceinput) | body | no |  |  |
| `ArtifactS3Location` | string | body | no | length 1..1024 | The location in Amazon S3 where Synthetics stores artifacts from the test runs of this canary. Artifacts include the log file, screenshots, and HAR files. The name of the Amazon S3 bucket can't include a period (.). |
| `ArtifactConfig` | [ArtifactConfigInput](shapes-1.md#artifactconfiginput) | body | no |  |  |
| `ProvisionedResourceCleanup` | [ProvisionedResourceCleanupSetting](shapes-1.md#provisionedresourcecleanupsetting) | body | no |  | Specifies whether to also delete the Lambda functions and layers used by this canary when the canary is deleted. If you omit this parameter, the default of `AUTOMATIC` is used, which means that the Lambda functions and layers will be deleted when the canary is deleted.<br>If the value of this parameter is `OFF`, then the value of the `DeleteLambda` parameter of the [DeleteCanary](https://docs.aws.amazon.com/AmazonSynthetics/latest/APIReference/API_DeleteCanary.html) operation determines whether the Lambda functions and layers will be deleted. |
| `BrowserConfigs` | list<[BrowserConfig](shapes-1.md#browserconfig)> | body | no | length 1..2 | A structure that specifies the browser type to use for a canary run. CloudWatch Synthetics supports running canaries on both `CHROME` and `FIREFOX` browsers.<br>Note:<br>If not specified, `browserConfigs` defaults to Chrome. |
| `VisualReferences` | list<[VisualReferenceInput](shapes-1.md#visualreferenceinput)> | body | no | length 1..2 | A list of visual reference configurations for the canary, one for each browser type that the canary is configured to run on. Visual references are used for visual monitoring comparisons.<br>`syn-nodejs-puppeteer-11.0` and above, and `syn-nodejs-playwright-3.0` and above, only supports `visualReferences`. `visualReference` field is not supported.<br>Versions older than `syn-nodejs-puppeteer-11.0` supports both `visualReference` and `visualReferences` for backward compatibility. It is recommended to use `visualReferences` for consistency and future compatibility. |

Response (`StartCanaryDryRunResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DryRunConfig` | [DryRunConfigOutput](shapes-1.md#dryrunconfigoutput) | body |  | Returns the dry run configurations for a canary. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `StopCanary`

- Stops the canary to prevent all future runs. If the canary is currently running,the run that is in progress completes on its own, publishes metrics, and uploads artifacts, but it is not recorded in Synthetics as a completed run.<br>You can use `StartCanary` to start it running again with the canary’s current schedule at any point in the future.
- HTTP: `POST /canary/{Name}/stop` (success 200)
- CLI: `aws synthetics stop-canary`
- boto3: `stop_canary` (client `synthetics`)
- IAM actions: `synthetics:StopCanary`

Request (`StopCanaryRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | uri | yes | length 1..255; pattern `^[0-9a-z_\-]+$` | The name of the canary that you want to stop. To find the names of your canaries, use [ListCanaries](https://docs.aws.amazon.com/AmazonSynthetics/latest/APIReference/API_DescribeCanaries.html). |

Response (`StopCanaryResponse`):

(no members)

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `TagResource`

- Assigns one or more tags (key-value pairs) to the specified canary or group.<br>Tags can help you organize and categorize your resources. You can also use them to scope user permissions, by granting a user permission to access or change only resources with certain tag values.<br>Tags don't have any semantic meaning to Amazon Web Services and are interpreted strictly as strings of characters.<br>You can use the `TagResource` action with a resource that already has tags. If you specify a new tag key for the resource, this tag is appended to the list of tags associated with the resource. If you specify a tag key that is already associated with the resource, the new tag value that you specify replaces the previous value for that tag.<br>You can associate as many as 50 tags with a canary or group.
- HTTP: `POST /tags/{ResourceArn}` (success 200)
- CLI: `aws synthetics tag-resource`
- boto3: `tag_resource` (client `synthetics`)
- IAM actions: `synthetics:TagResource`

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes | length 1..2048; pattern `^arn:(aws[a-zA-Z-]*)?:synthetics:[a-z]{2,4}(-[a-z]{2,4})?-[a-z]+-\d{1}:\d{12}:(canary\|group):[0-9a-z_\-]+$` | The ARN of the canary or group that you're adding tags to.<br>The ARN format of a canary is `arn:aws:synthetics:Region:account-id:canary:canary-name`.<br>The ARN format of a group is `arn:aws:synthetics:Region:account-id:group:group-name` |
| `Tags` | map<string, string> | body | yes | length 1..50 | The list of key-value pairs to associate with the resource. |

Response (`TagResourceResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `UntagResource`

- Removes one or more tags from the specified resource.
- HTTP: `DELETE /tags/{ResourceArn}` (success 200)
- CLI: `aws synthetics untag-resource`
- boto3: `untag_resource` (client `synthetics`)
- IAM actions: `synthetics:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes | length 1..2048; pattern `^arn:(aws[a-zA-Z-]*)?:synthetics:[a-z]{2,4}(-[a-z]{2,4})?-[a-z]+-\d{1}:\d{12}:(canary\|group):[0-9a-z_\-]+$` | The ARN of the canary or group that you're removing tags from.<br>The ARN format of a canary is `arn:aws:synthetics:Region:account-id:canary:canary-name`.<br>The ARN format of a group is `arn:aws:synthetics:Region:account-id:group:group-name` |
| `TagKeys` | list<string> | query `tagKeys` | yes | length 1..50 | The list of tag keys to remove from the resource. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `UpdateCanary`

- Updates the configuration of a canary that has already been created.<br>For multibrowser canaries, you can add or remove browsers by updating the browserConfig list in the update call. For example:<br>- To add Firefox to a canary that currently uses Chrome, specify browserConfigs as [CHROME, FIREFOX]<br>- To remove Firefox and keep only Chrome, specify browserConfigs as [CHROME]<br>You can't use this operation to update the tags of an existing canary. To change the tags of an existing canary, use [TagResource](https://docs.aws.amazon.com/AmazonSynthetics/latest/APIReference/API_TagResource.html).<br>Note:<br>When you use the `dryRunId` field when updating a canary, the only other field you can provide is the `Schedule`. Adding any other field will thrown an exception.
- HTTP: `PATCH /canary/{Name}` (success 200)
- CLI: `aws synthetics update-canary`
- boto3: `update_canary` (client `synthetics`)
- IAM actions: `synthetics:UpdateCanary`, `iam:PassRole`

Request (`UpdateCanaryRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | uri | yes | length 1..255; pattern `^[0-9a-z_\-]+$` | The name of the canary that you want to update. To find the names of your canaries, use [DescribeCanaries](https://docs.aws.amazon.com/AmazonSynthetics/latest/APIReference/API_DescribeCanaries.html).<br>You cannot change the name of a canary that has already been created. |
| `Code` | [CanaryCodeInput](shapes-1.md#canarycodeinput) | body | no |  | A structure that includes the entry point from which the canary should start running your script. If the script is stored in an Amazon S3 bucket, the bucket name, key, and version are also included. |
| `ExecutionRoleArn` | string | body | no | length 1..2048; pattern `^arn:(aws[a-zA-Z-]*)?:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The ARN of the IAM role to be used to run the canary. This role must already exist, and must include `lambda.amazonaws.com` as a principal in the trust policy. The role must also have the following permissions:<br>- `s3:PutObject`<br>- `s3:GetBucketLocation`<br>- `s3:ListAllMyBuckets`<br>- `cloudwatch:PutMetricData`<br>- `logs:CreateLogGroup`<br>- `logs:CreateLogStream`<br>- `logs:CreateLogStream` |
| `RuntimeVersion` | string | body | no | length 1..1024 | Specifies the runtime version to use for the canary. For a list of valid runtime versions and for more information about runtime versions, see [Canary Runtime Versions](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Synthetics_Canaries_Library.html). |
| `Schedule` | [CanaryScheduleInput](shapes-1.md#canaryscheduleinput) | body | no |  | A structure that contains information about how often the canary is to run, and when these runs are to stop. |
| `RunConfig` | [CanaryRunConfigInput](shapes-1.md#canaryrunconfiginput) | body | no |  | A structure that contains the timeout value that is used for each individual run of the canary.<br>Important:<br>Environment variable keys and values are encrypted at rest using Amazon Web Services owned KMS keys. However, the environment variables are not encrypted on the client side. Do not store sensitive information in them. |
| `SuccessRetentionPeriodInDays` | integer | body | no | range 1..1024 | The number of days to retain data about successful runs of this canary.<br>This setting affects the range of information returned by [GetCanaryRuns](https://docs.aws.amazon.com/AmazonSynthetics/latest/APIReference/API_GetCanaryRuns.html), as well as the range of information displayed in the Synthetics console. |
| `FailureRetentionPeriodInDays` | integer | body | no | range 1..1024 | The number of days to retain data about failed runs of this canary.<br>This setting affects the range of information returned by [GetCanaryRuns](https://docs.aws.amazon.com/AmazonSynthetics/latest/APIReference/API_GetCanaryRuns.html), as well as the range of information displayed in the Synthetics console. |
| `VpcConfig` | [VpcConfigInput](shapes-1.md#vpcconfiginput) | body | no |  | If this canary is to test an endpoint in a VPC, this structure contains information about the subnet and security groups of the VPC endpoint. For more information, see [Running a Canary in a VPC](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Synthetics_Canaries_VPC.html). |
| `VisualReference` | [VisualReferenceInput](shapes-1.md#visualreferenceinput) | body | no |  | Defines the screenshots to use as the baseline for comparisons during visual monitoring comparisons during future runs of this canary. If you omit this parameter, no changes are made to any baseline screenshots that the canary might be using already.<br>Visual monitoring is supported only on canaries running the syn-puppeteer-node-3.2 runtime or later. For more information, see [Visual monitoring](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Synthetics_Library_SyntheticsLogger_VisualTesting.html) and [Visual monitoring blueprint](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Synthetics_Canaries_Blueprints_VisualTesting.html) |
| `ArtifactS3Location` | string | body | no | length 1..1024 | The location in Amazon S3 where Synthetics stores artifacts from the test runs of this canary. Artifacts include the log file, screenshots, and HAR files. The name of the Amazon S3 bucket can't include a period (.). |
| `ArtifactConfig` | [ArtifactConfigInput](shapes-1.md#artifactconfiginput) | body | no |  | A structure that contains the configuration for canary artifacts, including the encryption-at-rest settings for artifacts that the canary uploads to Amazon S3. |
| `ProvisionedResourceCleanup` | [ProvisionedResourceCleanupSetting](shapes-1.md#provisionedresourcecleanupsetting) | body | no |  | Specifies whether to also delete the Lambda functions and layers used by this canary when the canary is deleted.<br>If the value of this parameter is `OFF`, then the value of the `DeleteLambda` parameter of the [DeleteCanary](https://docs.aws.amazon.com/AmazonSynthetics/latest/APIReference/API_DeleteCanary.html) operation determines whether the Lambda functions and layers will be deleted. |
| `DryRunId` | string | body | no | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | Update the existing canary using the updated configurations from the DryRun associated with the DryRunId.<br>Note:<br>When you use the `dryRunId` field when updating a canary, the only other field you can provide is the `Schedule`. Adding any other field will thrown an exception. |
| `VisualReferences` | list<[VisualReferenceInput](shapes-1.md#visualreferenceinput)> | body | no | length 1..2 | A list of visual reference configurations for the canary, one for each browser type that the canary is configured to run on. Visual references are used for visual monitoring comparisons.<br>`syn-nodejs-puppeteer-11.0` and above, and `syn-nodejs-playwright-3.0` and above, only supports `visualReferences`. `visualReference` field is not supported.<br>Versions older than `syn-nodejs-puppeteer-11.0` supports both `visualReference` and `visualReferences` for backward compatibility. It is recommended to use `visualReferences` for consistency and future compatibility.<br>For multibrowser visual monitoring, you can update the baseline for all configured browsers in a single update call by specifying a list of VisualReference objects, one per browser. Each VisualReference object maps to a specific browser configuration, allowing you to manage visual baselines for multiple browsers simultaneously.<br>For single configuration canaries using Chrome browser (default browser), use visualReferences for `syn-nodejs-puppeteer-11.0` and above, and `syn-nodejs-playwright-3.0` and above canaries. The browserType in the visualReference object is not mandatory. |
| `BrowserConfigs` | list<[BrowserConfig](shapes-1.md#browserconfig)> | body | no | length 1..2 | A structure that specifies the browser type to use for a canary run. CloudWatch Synthetics supports running canaries on both `CHROME` and `FIREFOX` browsers.<br>Note:<br>If not specified, `browserConfigs` defaults to Chrome. |
| `AddReplicaLocations` | list<[AddReplicaLocationInput](shapes-1.md#addreplicalocationinput)> | body | no | length 1..50 | A list of locations (Amazon Web Services Regions) to add as replicas for the canary. Each location specifies a Region and optional VPC configuration for the replica. You can add up to 50 replica locations. |
| `RemoveReplicaLocations` | list<string> | body | no | length 1.. | A list of locations (Amazon Web Services Regions) to remove as replicas for the canary. You must specify at least one location to remove. All replicas can be removed in a single API call and you cannot remove the primary location. |
| `KmsKeyArn` | string | body | no | length 1..2048; pattern `^arn:(aws[a-zA-Z-]*)?:kms:[a-z]{2,4}(-[a-z]{2,4})?-[a-z]+-\d{1}:\d{12}:key/[\w\-\/]+$` | The Amazon Resource Name (ARN) of the customer-managed AWS Key Management Service (AWS KMS) key used to encrypt the canary's AWS Lambda function environment variables at rest. If you don't specify a value, the service uses an AWS-managed key. If you omit this parameter, the service retains the existing value. To revert to the AWS-managed key, set this parameter to an empty string. |

Response (`UpdateCanaryResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`RequestEntityTooLargeException`](shapes-1.md#requestentitytoolargeexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/synthetics/service/2017-10-11/synthetics-2017-10-11.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_synthetics.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation. "Also named in the description" lists permissions that the operation's own description names but the reference does not map to it.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/synthetics/2017-10-11/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/synthetics/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
