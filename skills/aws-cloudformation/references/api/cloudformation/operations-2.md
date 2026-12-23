---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/cloudformation/service/2010-05-15/cloudformation-2010-05-15.json
---

# AWS CloudFormation operations (cloudformation) (part 2/2)

## Signature / Usage

Operations of `cloudformation` (sdkId `CloudFormation`, protocol `awsQuery`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `DeleteTypePolicy`

- Deletes the type policy for a private resource type. The type must be in your current account and Region. After you delete the policy, other accounts can't use the type. Only the management account can call this action. The account must belong to an organization in Organizations.<br>Deleting a type policy doesn't deregister or change the type. The type stays registered in your account. The type might have no type policy. In that case, the call still succeeds and changes nothing.<br>Before you delete a type policy, check your member accounts. They might have stacks that use this type. After you delete the policy, those accounts can't use the type. Stack operations that rely on it might fail.<br>CloudFormation records `DeleteTypePolicy` calls as events in CloudTrail. These events appear in the management account. We recommend that you watch them.<br>For more about sharing resource types, see PutTypePolicy.
- HTTP: `POST /` with `Action=DeleteTypePolicy`
- CLI: `aws cloudformation delete-type-policy`
- boto3: `delete_type_policy` (client `cloudformation`)
- IAM actions: `cloudformation:DeleteTypePolicy`
- Idempotent

Request (`DeleteTypePolicyInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [RegistryType](shapes-1.md#registrytype) | yes |  | The kind of extension. The only supported value is `RESOURCE`. |
| `TypeName` | string | yes | length 10..204; pattern `^[A-Za-z0-9]{2,64}::[A-Za-z0-9]{2,64}::[A-Za-z0-9]{2,64}(::MODULE){0,1}$` | The name of the private resource type whose type policy you want to delete, for example `MyOrg::Storage::Bucket`. |

Response (`DeleteTypePolicyOutput`):

(no members)

Errors: [`CFNRegistryException`](shapes-1.md#cfnregistryexception), [`TypeNotFoundException`](shapes-2.md#typenotfoundexception)

### `GetTypePolicy`

- Returns the type policy for a private resource type. The type must be in your current account and Region. A type policy says which accounts can use the type. Those accounts are in your organization. Only the management account can call this action. The account must belong to an organization in Organizations.<br>The type might have no type policy yet. In that case, this action returns a `TypePolicyNotFoundException` error.<br>For more about sharing resource types, see PutTypePolicy.
- HTTP: `POST /` with `Action=GetTypePolicy`
- CLI: `aws cloudformation get-type-policy`
- boto3: `get_type_policy` (client `cloudformation`)
- IAM actions: `cloudformation:GetTypePolicy`
- Idempotent

Request (`GetTypePolicyInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [RegistryType](shapes-1.md#registrytype) | yes |  | The kind of extension. The only supported value is `RESOURCE`. |
| `TypeName` | string | yes | length 10..204; pattern `^[A-Za-z0-9]{2,64}::[A-Za-z0-9]{2,64}::[A-Za-z0-9]{2,64}(::MODULE){0,1}$` | The name of the private resource type whose type policy you want to return, for example `MyOrg::Storage::Bucket`. |

Response (`GetTypePolicyOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PolicyDocument` | string | length 1..8192 | The type policy document, in JSON format. CloudFormation returns the policy in a normalized form, so key order and whitespace might differ from the document that you specified in PutTypePolicy. |
| `OrganizationId` | string | length 12..34; pattern `^o-[a-z0-9]{10,32}$` | The ID of the organization in Organizations that the type policy applies to. |
| `OwnerAccountId` | string | length 1..12 | The ID of the Amazon Web Services account that owns the resource type and the type policy. This is the management account of the organization. |
| `UpdatedAt` | timestamp |  | The date and time when the type policy was created or last updated. |

Errors: [`CFNRegistryException`](shapes-1.md#cfnregistryexception), [`TypeNotFoundException`](shapes-2.md#typenotfoundexception), [`TypePolicyNotFoundException`](shapes-2.md#typepolicynotfoundexception)

### `ListExports`

- Lists all exported output values in the account and Region in which you call this action. Use this action to see the exported output values that you can import into other stacks. To import values, use the [Fn::ImportValue](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/intrinsic-function-reference-importvalue.html) function.<br>For more information, see [Get exported outputs from a deployed CloudFormation stack](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-stack-exports.html).
- HTTP: `POST /` with `Action=ListExports`
- CLI: `aws cloudformation list-exports`
- boto3: `list_exports` (client `cloudformation`)
- IAM actions: `cloudformation:ListExports`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Exports`

Request (`ListExportsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 1..1024 | The token for the next set of items to return. (You received this token from a previous call.) |

Response (`ListExportsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Exports` | list<[Export](shapes-1.md#export)> |  | The output for the ListExports action. |
| `NextToken` | string | length 1..1024 | If the output exceeds 100 exported output values, a string that identifies the next page of exports. If there is no additional page, this value is null. |

### `ListGeneratedTemplates`

- Lists your generated templates in this Region.
- HTTP: `POST /` with `Action=ListGeneratedTemplates`
- CLI: `aws cloudformation list-generated-templates`
- boto3: `list_generated_templates` (client `cloudformation`)
- IAM actions: `cloudformation:ListGeneratedTemplates`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Summaries`, pageSize `MaxResults`

Request (`ListGeneratedTemplatesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 1..1024 | The token for the next set of items to return. (You received this token from a previous call.) |
| `MaxResults` | integer | no | range 1..100 | If the number of available results exceeds this maximum, the response includes a `NextToken` value that you can use for the `NextToken` parameter to get the next set of results. By default the `ListGeneratedTemplates` API action will return at most 50 results in each response. The maximum value is 100. |

Response (`ListGeneratedTemplatesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Summaries` | list<[TemplateSummary](shapes-2.md#templatesummary)> |  | A list of summaries of the generated templates. |
| `NextToken` | string | length 1..1024 | If the request doesn't return all the remaining results, `NextToken` is set to a token. To retrieve the next set of results, call `ListGeneratedTemplates` again and use that value for the `NextToken` parameter. If the request returns all results, `NextToken` is set to an empty string. |

### `ListHookResults`

- Returns summaries of invoked Hooks. For more information, see [View invocation summaries for CloudFormation Hooks](https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/hooks-view-invocations.html) in the CloudFormation Hooks User Guide.<br>This operation supports the following parameter combinations:<br>- No parameters: Returns all Hook invocation summaries.<br>- `TypeArn` only: Returns summaries for a specific Hook.<br>- `TypeArn` and `Status`: Returns summaries for a specific Hook filtered by status.<br>- `TargetId` and `TargetType`: Returns summaries for a specific Hook invocation target.<br>- `HookCategory` only: Returns summaries for the specified category.<br>- `HookCategory`, `TargetId`, and `TargetType` set to `CHANGE_SET`: Returns summaries for the specified category and change set.<br>A response can contain no results and a `NextToken`. Continue calling with `NextToken` until no token is returned.
- HTTP: `POST /` with `Action=ListHookResults`
- CLI: `aws cloudformation list-hook-results`
- boto3: `list_hook_results` (client `cloudformation`)
- IAM actions: `cloudformation:ListAllHookResults`, `cloudformation:ListHookResults`

Request (`ListHookResultsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TargetType` | [ListHookResultsTargetType](shapes-1.md#listhookresultstargettype) | no |  | Filters results by target type. Currently, only `CHANGE_SET` and `CLOUD_CONTROL` are supported filter options.<br>Required when `TargetId` is specified and cannot be used otherwise. |
| `TargetId` | string | no | length 1..1600; pattern `^[a-zA-Z][-a-zA-Z0-9]*\|arn:[-a-zA-Z0-9:/]*\|^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | Filters results by the unique identifier of the target the Hook was invoked against.<br>For change sets, this is the change set ARN. When the target is a Cloud Control API operation, this value must be the `HookRequestToken` returned by the Cloud Control API request. For more information on the `HookRequestToken`, see [ProgressEvent](https://docs.aws.amazon.com/cloudcontrolapi/latest/APIReference/API_ProgressEvent.html).<br>Required when `TargetType` is specified and cannot be used otherwise. |
| `TypeArn` | string | no | length 0..1024; pattern `^arn:aws[A-Za-z0-9-]{0,64}:cloudformation:[A-Za-z0-9-]{1,64}:([0-9]{12})?:type/hook/[A-Za-z0-9-]+/?$` | Filters results by the ARN of the Hook. Can be used alone or in combination with `Status`. |
| `Status` | [HookStatus](shapes-1.md#hookstatus) | no |  | Filters results by the status of Hook invocations. Can only be used in combination with `TypeArn`. Valid values are:<br>- `HOOK_IN_PROGRESS`: The Hook is currently running.<br>- `HOOK_COMPLETE_SUCCEEDED`: The Hook completed successfully.<br>- `HOOK_COMPLETE_FAILED`: The Hook completed but failed validation.<br>- `HOOK_FAILED`: The Hook encountered an error during execution. |
| `NextToken` | string | no | length 1..1024 | The token for the next set of items to return. (You received this token from a previous call.) |
| `HookCategory` | [HookCategory](shapes-1.md#hookcategory) | no |  | Filters results by Hook category. Can be used alone or with a `CHANGE_SET` target. Can't be used with `TypeArn` or `Status`. Valid values are:<br>MANAGED<br>Results from Hooks managed by Amazon Web Services.<br>CUSTOM<br>Results from all other Hooks, including Amazon Web Services published Hooks that you activate. |

Response (`ListHookResultsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TargetType` | [ListHookResultsTargetType](shapes-1.md#listhookresultstargettype) |  | The target type. |
| `TargetId` | string | length 1..1600; pattern `^[a-zA-Z][-a-zA-Z0-9]*\|arn:[-a-zA-Z0-9:/]*\|^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier of the Hook invocation target. |
| `HookResults` | list<[HookResultSummary](shapes-1.md#hookresultsummary)> |  | A list of `HookResultSummary` structures that provides the status and Hook status reason for each Hook invocation for the specified target. |
| `NextToken` | string | length 1..1024 | Pagination token, `null` or empty if no more results. |

Errors: [`HookResultNotFoundException`](shapes-1.md#hookresultnotfoundexception)

### `ListImports`

- Lists all stacks that are importing an exported output value. To modify or remove an exported output value, first use this action to see which stacks are using it. To see the exported output values in your account, see ListExports.<br>For more information about importing an exported output value, see the [Fn::ImportValue](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/intrinsic-function-reference-importvalue.html) function.
- HTTP: `POST /` with `Action=ListImports`
- CLI: `aws cloudformation list-imports`
- boto3: `list_imports` (client `cloudformation`)
- IAM actions: `cloudformation:ListImports`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Imports`

Request (`ListImportsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExportName` | string | yes |  | The name of the exported output value. CloudFormation returns the stack names that are importing this value. |
| `NextToken` | string | no | length 1..1024 | The token for the next set of items to return. (You received this token from a previous call.) |

Response (`ListImportsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Imports` | list<string> |  | A list of stack names that are importing the specified exported output value. |
| `NextToken` | string | length 1..1024 | A string that identifies the next page of exports. If there is no additional page, this value is null. |

### `ListResourceScanRelatedResources`

- Lists the related resources for a list of resources from a resource scan. The response indicates whether each returned resource is already managed by CloudFormation.
- HTTP: `POST /` with `Action=ListResourceScanRelatedResources`
- CLI: `aws cloudformation list-resource-scan-related-resources`
- boto3: `list_resource_scan_related_resources` (client `cloudformation`)
- IAM actions: `cloudformation:ListResourceScanRelatedResources`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `RelatedResources`, pageSize `MaxResults`

Request (`ListResourceScanRelatedResourcesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceScanId` | string | yes |  | The Amazon Resource Name (ARN) of the resource scan. |
| `Resources` | list<[ScannedResourceIdentifier](shapes-2.md#scannedresourceidentifier)> | yes |  | The list of resources for which you want to get the related resources. Up to 100 resources can be provided. |
| `NextToken` | string | no | length 1..1024 | The token for the next set of items to return. (You received this token from a previous call.) |
| `MaxResults` | integer | no | range 1..100 | If the number of available results exceeds this maximum, the response includes a `NextToken` value that you can use for the `NextToken` parameter to get the next set of results. By default the `ListResourceScanRelatedResources` API action will return up to 100 results in each response. The maximum value is 100. |

Response (`ListResourceScanRelatedResourcesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RelatedResources` | list<[ScannedResource](shapes-2.md#scannedresource)> |  | List of up to `MaxResults` resources in the specified resource scan related to the specified resources. |
| `NextToken` | string | length 1..1024 | If the request doesn't return all the remaining results, `NextToken` is set to a token. To retrieve the next set of results, call `ListResourceScanRelatedResources` again and use that value for the `NextToken` parameter. If the request returns all results, `NextToken` is set to an empty string. |

Errors: [`ResourceScanInProgressException`](shapes-1.md#resourcescaninprogressexception), [`ResourceScanNotFoundException`](shapes-1.md#resourcescannotfoundexception)

Example from the model (`smithy.api#examples` of `ListResourceScanRelatedResources`, lines 9198-9252 of the model file, verbatim): To list resource scan related resources

```json
          {
            "title": "To list resource scan related resources",
            "documentation": "This example lists the resources related to the passed in resources",
            "input": {
              "ResourceScanId": "arn:aws:cloudformation:us-east-1:123456789012:resourceScan/c19304f6-c4f1-4ff8-8e1f-35162e41d7e1",
              "Resources": [
                {
                  "ResourceType": "AWS::S3::Bucket",
                  "ResourceIdentifier": {
                    "BucketName": "jazz-bucket"
                  }
                },
                {
                  "ResourceType": "AWS::EC2::DHCPOptions",
                  "ResourceIdentifier": {
                    "DhcpOptionsId": "random-id123"
                  }
                }
              ]
            },
            "output": {
              "RelatedResources": [
                {
                  "ResourceType": "AWS::EC2::VPCDHCPOptionsAssociation",
                  "ResourceIdentifier": {
                    "VpcId": "vpc-0123456abcdefg",
                    "DhcpOptionsId": "dopt-98765edcba"
                  },
                  "ManagedByStack": false
                },
                {
                  "ResourceType": "AWS::EC2::VPC",
                  "ResourceIdentifier": {
                    "VpcId": "vpc-0123456abcdefgabc"
                  },
                  "ManagedByStack": false
                },
                {
                  "ResourceType": "AWS::EC2::VPCDHCPOptionsAssociation",
                  "ResourceIdentifier": {
                    "VpcId": "vpc-123456abcdef",
                    "DhcpOptionsId": "dopt-98765edcba"
                  },
                  "ManagedByStack": false
                },
                {
                  "ResourceType": "AWS::EC2::VPC",
                  "ResourceIdentifier": {
                    "VpcId": "vpc-12345678abcd"
                  },
                  "ManagedByStack": false
                }
              ]
            }
          }
```

### `ListResourceScanResources`

- Lists the resources from a resource scan. The results can be filtered by resource identifier, resource type prefix, tag key, and tag value. Only resources that match all specified filters are returned. The response indicates whether each returned resource is already managed by CloudFormation.
- HTTP: `POST /` with `Action=ListResourceScanResources`
- CLI: `aws cloudformation list-resource-scan-resources`
- boto3: `list_resource_scan_resources` (client `cloudformation`)
- IAM actions: `cloudformation:ListResourceScanResources`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Resources`, pageSize `MaxResults`

Request (`ListResourceScanResourcesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceScanId` | string | yes |  | The Amazon Resource Name (ARN) of the resource scan. |
| `ResourceIdentifier` | string | no |  | If specified, the returned resources will have the specified resource identifier (or one of them in the case where the resource has multiple identifiers). |
| `ResourceTypePrefix` | string | no |  | If specified, the returned resources will be of any of the resource types with the specified prefix. |
| `TagKey` | string | no | length 1..128 | If specified, the returned resources will have a matching tag key. |
| `TagValue` | string | no | length 1..256 | If specified, the returned resources will have a matching tag value. |
| `NextToken` | string | no | length 1..1024 | The token for the next set of items to return. (You received this token from a previous call.) |
| `MaxResults` | integer | no |  | If the number of available results exceeds this maximum, the response includes a `NextToken` value that you can use for the `NextToken` parameter to get the next set of results. By default the `ListResourceScanResources` API action will return at most 100 results in each response. The maximum value is 100. |

Response (`ListResourceScanResourcesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Resources` | list<[ScannedResource](shapes-2.md#scannedresource)> |  | List of up to `MaxResults` resources in the specified resource scan that match all of the specified filters. |
| `NextToken` | string | length 1..1024 | If the request doesn't return all the remaining results, `NextToken` is set to a token. To retrieve the next set of results, call `ListResourceScanResources` again and use that value for the `NextToken` parameter. If the request returns all results, `NextToken` is set to an empty string. |

Errors: [`ResourceScanInProgressException`](shapes-1.md#resourcescaninprogressexception), [`ResourceScanNotFoundException`](shapes-1.md#resourcescannotfoundexception)

### `ListResourceScans`

- List the resource scans from newest to oldest. By default it will return up to 10 resource scans.
- HTTP: `POST /` with `Action=ListResourceScans`
- CLI: `aws cloudformation list-resource-scans`
- boto3: `list_resource_scans` (client `cloudformation`)
- IAM actions: `cloudformation:ListResourceScans`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ResourceScanSummaries`, pageSize `MaxResults`

Request (`ListResourceScansInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 1..1024 | The token for the next set of items to return. (You received this token from a previous call.) |
| `MaxResults` | integer | no |  | If the number of available results exceeds this maximum, the response includes a `NextToken` value that you can use for the `NextToken` parameter to get the next set of results. The default value is 10. The maximum value is 100. |
| `ScanTypeFilter` | [ScanType](shapes-2.md#scantype) | no |  | The scan type that you want to get summary information about. The default is `FULL`. |

Response (`ListResourceScansOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResourceScanSummaries` | list<[ResourceScanSummary](shapes-1.md#resourcescansummary)> |  | The list of scans returned. |
| `NextToken` | string | length 1..1024 | If the request doesn't return all the remaining results, `NextToken` is set to a token. To retrieve the next set of results, call `ListResourceScans` again and use that value for the `NextToken` parameter. If the request returns all results, `NextToken` is set to an empty string. |

### `ListStackInstanceResourceDrifts`

- Returns drift information for resources in a stack instance.<br>Note:<br>`ListStackInstanceResourceDrifts` returns drift information for the most recent drift detection operation. If an operation is in progress, it may only return partial results.
- HTTP: `POST /` with `Action=ListStackInstanceResourceDrifts`
- CLI: `aws cloudformation list-stack-instance-resource-drifts`
- boto3: `list_stack_instance_resource_drifts` (client `cloudformation`)
- IAM actions: `cloudformation:ListStackInstanceResourceDrifts`

Request (`ListStackInstanceResourceDriftsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StackSetName` | string | yes | pattern `^[a-zA-Z][-a-zA-Z0-9]*(?::[a-zA-Z0-9]{8}-[a-zA-Z0-9]{4}-[a-zA-Z0-9]{4}-[a-zA-Z0-9]{4}-[a-zA-Z0-9]{12})?$` | The name or unique ID of the StackSet that you want to list drifted resources for. |
| `NextToken` | string | no | length 1..1024 | The token for the next set of items to return. (You received this token from a previous call.) |
| `MaxResults` | integer | no | range 1..100 | The maximum number of results to be returned with a single call. If the number of available results exceeds this maximum, the response includes a `NextToken` value that you can assign to the `NextToken` request parameter to get the next set of results. |
| `StackInstanceResourceDriftStatuses` | list<[StackResourceDriftStatus](shapes-2.md#stackresourcedriftstatus)> | no | length 1..4 | The resource drift status of the stack instance.<br>- `DELETED`: The resource differs from its expected template configuration in that the resource has been deleted.<br>- `MODIFIED`: One or more resource properties differ from their expected template values.<br>- `IN_SYNC`: The resource's actual configuration matches its expected template configuration.<br>- `NOT_CHECKED`: CloudFormation doesn't currently return this value. |
| `StackInstanceAccount` | string | yes | pattern `^[0-9]{12}$` | The name of the Amazon Web Services account that you want to list resource drifts for. |
| `StackInstanceRegion` | string | yes | pattern `^[a-zA-Z0-9-]{1,128}$` | The name of the Region where you want to list resource drifts. |
| `OperationId` | string | yes | length 1..128; pattern `^[a-zA-Z0-9][-a-zA-Z0-9]*$` | The unique ID of the drift operation. |
| `CallAs` | [CallAs](shapes-1.md#callas) | no |  | [Service-managed permissions] Specifies whether you are acting as an account administrator in the organization's management account or as a delegated administrator in a member account.<br>By default, `SELF` is specified. Use `SELF` for StackSets with self-managed permissions.<br>- If you are signed in to the management account, specify `SELF`.<br>- If you are signed in to a delegated administrator account, specify `DELEGATED_ADMIN`.<br>Your Amazon Web Services account must be registered as a delegated administrator in the management account. For more information, see [Register a delegated administrator](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stacksets-orgs-delegated-admin.html) in the CloudFormation User Guide. |

Response (`ListStackInstanceResourceDriftsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Summaries` | list<[StackInstanceResourceDriftsSummary](shapes-2.md#stackinstanceresourcedriftssummary)> |  | A list of `StackInstanceResourceDriftsSummary` structures that contain information about the specified stack instances. |
| `NextToken` | string | length 1..1024 | If the previous paginated request didn't return all of the remaining results, the response object's `NextToken` parameter value is set to a token. To retrieve the next set of results, call this action again and assign that token to the request object's `NextToken` parameter. If there are no remaining results, the previous response object's `NextToken` parameter is set to `null`. |

Errors: [`OperationNotFoundException`](shapes-1.md#operationnotfoundexception), [`StackInstanceNotFoundException`](shapes-2.md#stackinstancenotfoundexception), [`StackSetNotFoundException`](shapes-2.md#stacksetnotfoundexception)

### `ListStackInstances`

- Returns summary information about stack instances that are associated with the specified StackSet. You can filter for stack instances that are associated with a specific Amazon Web Services account name or Region, or that have a specific status.
- HTTP: `POST /` with `Action=ListStackInstances`
- CLI: `aws cloudformation list-stack-instances`
- boto3: `list_stack_instances` (client `cloudformation`)
- IAM actions: `cloudformation:ListStackInstances`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Summaries`, pageSize `MaxResults`

Request (`ListStackInstancesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StackSetName` | string | yes |  | The name or unique ID of the StackSet that you want to list stack instances for. |
| `NextToken` | string | no | length 1..1024 | The token for the next set of items to return. (You received this token from a previous call.) |
| `MaxResults` | integer | no | range 1..100 | The maximum number of results to be returned with a single call. If the number of available results exceeds this maximum, the response includes a `NextToken` value that you can assign to the `NextToken` request parameter to get the next set of results. |
| `Filters` | list<[StackInstanceFilter](shapes-2.md#stackinstancefilter)> | no | length 0..3 | The filter to apply to stack instances |
| `StackInstanceAccount` | string | no | pattern `^[0-9]{12}$` | The name of the Amazon Web Services account that you want to list stack instances for. |
| `StackInstanceRegion` | string | no | pattern `^[a-zA-Z0-9-]{1,128}$` | The name of the Region where you want to list stack instances. |
| `CallAs` | [CallAs](shapes-1.md#callas) | no |  | [Service-managed permissions] Specifies whether you are acting as an account administrator in the organization's management account or as a delegated administrator in a member account.<br>By default, `SELF` is specified. Use `SELF` for StackSets with self-managed permissions.<br>- If you are signed in to the management account, specify `SELF`.<br>- If you are signed in to a delegated administrator account, specify `DELEGATED_ADMIN`.<br>Your Amazon Web Services account must be registered as a delegated administrator in the management account. For more information, see [Register a delegated administrator](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stacksets-orgs-delegated-admin.html) in the CloudFormation User Guide. |

Response (`ListStackInstancesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Summaries` | list<[StackInstanceSummary](shapes-2.md#stackinstancesummary)> |  | A list of `StackInstanceSummary` structures that contain information about the specified stack instances. |
| `NextToken` | string | length 1..1024 | If the request doesn't return all the remaining results, `NextToken` is set to a token. To retrieve the next set of results, call `ListStackInstances` again and assign that token to the request object's `NextToken` parameter. If the request returns all results, `NextToken` is set to `null`. |

Errors: [`StackSetNotFoundException`](shapes-2.md#stacksetnotfoundexception)

### `ListStackRefactorActions`

- Lists the stack refactor actions that will be taken after calling the ExecuteStackRefactor action.
- HTTP: `POST /` with `Action=ListStackRefactorActions`
- CLI: `aws cloudformation list-stack-refactor-actions`
- boto3: `list_stack_refactor_actions` (client `cloudformation`)
- IAM actions: `cloudformation:ListStackRefactorActions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `StackRefactorActions`, pageSize `MaxResults`

Request (`ListStackRefactorActionsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StackRefactorId` | string | yes |  | The ID associated with the stack refactor created from the CreateStackRefactor action. |
| `NextToken` | string | no | length 1..1024 | The token for the next set of items to return. (You received this token from a previous call.) |
| `MaxResults` | integer | no | range 1..100 | The maximum number of results to be returned with a single call. If the number of available results exceeds this maximum, the response includes a `NextToken` value that you can assign to the `NextToken` request parameter to get the next set of results. |

Response (`ListStackRefactorActionsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `StackRefactorActions` | list<[StackRefactorAction](shapes-2.md#stackrefactoraction)> |  | The stack refactor actions. |
| `NextToken` | string | length 1..1024 | If the request doesn't return all the remaining results, `NextToken` is set to a token. To retrieve the next set of results, call this action again and assign that token to the request object's `NextToken` parameter. If the request returns all results, `NextToken` is set to `null`. |

### `ListStackRefactors`

- Lists all account stack refactor operations and their statuses.
- HTTP: `POST /` with `Action=ListStackRefactors`
- CLI: `aws cloudformation list-stack-refactors`
- boto3: `list_stack_refactors` (client `cloudformation`)
- IAM actions: `cloudformation:ListStackRefactors`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `StackRefactorSummaries`, pageSize `MaxResults`

Request (`ListStackRefactorsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExecutionStatusFilter` | list<[StackRefactorExecutionStatus](shapes-2.md#stackrefactorexecutionstatus)> | no |  | Execution status to use as a filter. Specify one or more execution status codes to list only stack refactors with the specified execution status codes. |
| `NextToken` | string | no | length 1..1024 | The token for the next set of items to return. (You received this token from a previous call.) |
| `MaxResults` | integer | no | range 1..100 | The maximum number of results to be returned with a single call. If the number of available results exceeds this maximum, the response includes a `NextToken` value that you can assign to the `NextToken` request parameter to get the next set of results. |

Response (`ListStackRefactorsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `StackRefactorSummaries` | list<[StackRefactorSummary](shapes-2.md#stackrefactorsummary)> |  | Provides a summary of a stack refactor, including the following:<br>- `StackRefactorId`<br>- `Status`<br>- `StatusReason`<br>- `ExecutionStatus`<br>- `ExecutionStatusReason`<br>- `Description` |
| `NextToken` | string | length 1..1024 | If the request doesn't return all the remaining results, `NextToken` is set to a token. To retrieve the next set of results, call this action again and assign that token to the request object's `NextToken` parameter. If the request returns all results, `NextToken` is set to `null`. |

### `ListStackResources`

- Returns descriptions of all resources of the specified stack.<br>For deleted stacks, ListStackResources returns resource information for up to 90 days after the stack has been deleted.
- HTTP: `POST /` with `Action=ListStackResources`
- CLI: `aws cloudformation list-stack-resources`
- boto3: `list_stack_resources` (client `cloudformation`)
- IAM actions: `cloudformation:ListStackResources`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `StackResourceSummaries`

Request (`ListStackResourcesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StackName` | string | yes |  | The name or the unique stack ID that is associated with the stack, which aren't always interchangeable:<br>- Running stacks: You can specify either the stack's name or its unique stack ID.<br>- Deleted stacks: You must specify the unique stack ID. |
| `NextToken` | string | no | length 1..1024 | The token for the next set of items to return. (You received this token from a previous call.) |

Response (`ListStackResourcesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `StackResourceSummaries` | list<[StackResourceSummary](shapes-2.md#stackresourcesummary)> |  | A list of `StackResourceSummary` structures. |
| `NextToken` | string | length 1..1024 | If the output exceeds 1 MB, a string that identifies the next page of stack resources. If no additional page exists, this value is null. |

### `ListStackSetAutoDeploymentTargets`

- Returns summary information about deployment targets for a StackSet.
- HTTP: `POST /` with `Action=ListStackSetAutoDeploymentTargets`
- CLI: `aws cloudformation list-stack-set-auto-deployment-targets`
- boto3: `list_stack_set_auto_deployment_targets` (client `cloudformation`)
- IAM actions: `cloudformation:ListStackSetAutoDeploymentTargets`

Request (`ListStackSetAutoDeploymentTargetsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StackSetName` | string | yes | pattern `^[a-zA-Z][-a-zA-Z0-9]*(?::[a-zA-Z0-9]{8}-[a-zA-Z0-9]{4}-[a-zA-Z0-9]{4}-[a-zA-Z0-9]{4}-[a-zA-Z0-9]{12})?$` | The name or unique ID of the StackSet that you want to get automatic deployment targets for. |
| `NextToken` | string | no | length 1..1024 | The token for the next set of items to return. (You received this token from a previous call.) |
| `MaxResults` | integer | no | range 1..100 | The maximum number of results to be returned with a single call. If the number of available results exceeds this maximum, the response includes a `NextToken` value that you can assign to the `NextToken` request parameter to get the next set of results. |
| `CallAs` | [CallAs](shapes-1.md#callas) | no |  | Specifies whether you are acting as an account administrator in the organization's management account or as a delegated administrator in a member account.<br>By default, `SELF` is specified. Use `SELF` for StackSets with self-managed permissions.<br>- If you are signed in to the management account, specify `SELF`.<br>- If you are signed in to a delegated administrator account, specify `DELEGATED_ADMIN`.<br>Your Amazon Web Services account must be registered as a delegated administrator in the management account. For more information, see [Register a delegated administrator](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stacksets-orgs-delegated-admin.html) in the CloudFormation User Guide. |

Response (`ListStackSetAutoDeploymentTargetsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Summaries` | list<[StackSetAutoDeploymentTargetSummary](shapes-2.md#stacksetautodeploymenttargetsummary)> |  | An array of summaries of the deployment targets for the StackSet. |
| `NextToken` | string | length 1..1024 | If the request doesn't return all the remaining results, `NextToken` is set to a token. To retrieve the next set of results, call [ListStackSetAutoDeploymentTargets](https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_ListStackSetAutoDeploymentTargets.html) again and use that value for the `NextToken` parameter. If the request returns all results, `NextToken` is set to an empty string. |

Errors: [`StackSetNotFoundException`](shapes-2.md#stacksetnotfoundexception)

### `ListStackSetOperationResults`

- Returns summary information about the results of a StackSet operation.<br>Note:<br>This API provides eventually consistent reads meaning it may take some time but will eventually return the most up-to-date data.
- HTTP: `POST /` with `Action=ListStackSetOperationResults`
- CLI: `aws cloudformation list-stack-set-operation-results`
- boto3: `list_stack_set_operation_results` (client `cloudformation`)
- IAM actions: `cloudformation:ListStackSetOperationResults`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Summaries`, pageSize `MaxResults`

Request (`ListStackSetOperationResultsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StackSetName` | string | yes |  | The name or unique ID of the StackSet that you want to get operation results for. |
| `OperationId` | string | yes | length 1..128; pattern `^[a-zA-Z0-9][-a-zA-Z0-9]*$` | The ID of the StackSet operation. |
| `NextToken` | string | no | length 1..1024 | The token for the next set of items to return. (You received this token from a previous call.) |
| `MaxResults` | integer | no | range 1..100 | The maximum number of results to be returned with a single call. If the number of available results exceeds this maximum, the response includes a `NextToken` value that you can assign to the `NextToken` request parameter to get the next set of results. |
| `CallAs` | [CallAs](shapes-1.md#callas) | no |  | [Service-managed permissions] Specifies whether you are acting as an account administrator in the organization's management account or as a delegated administrator in a member account.<br>By default, `SELF` is specified. Use `SELF` for StackSets with self-managed permissions.<br>- If you are signed in to the management account, specify `SELF`.<br>- If you are signed in to a delegated administrator account, specify `DELEGATED_ADMIN`.<br>Your Amazon Web Services account must be registered as a delegated administrator in the management account. For more information, see [Register a delegated administrator](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stacksets-orgs-delegated-admin.html) in the CloudFormation User Guide. |
| `Filters` | list<[OperationResultFilter](shapes-1.md#operationresultfilter)> | no | length 0..1 | The filter to apply to operation results. |

Response (`ListStackSetOperationResultsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Summaries` | list<[StackSetOperationResultSummary](shapes-2.md#stacksetoperationresultsummary)> |  | A list of `StackSetOperationResultSummary` structures that contain information about the specified operation results, for accounts and Amazon Web Services Regions that are included in the operation. |
| `NextToken` | string | length 1..1024 | If the request doesn't return all results, `NextToken` is set to a token. To retrieve the next set of results, call `ListOperationResults` again and assign that token to the request object's `NextToken` parameter. If there are no remaining results, `NextToken` is set to `null`. |

Errors: [`OperationNotFoundException`](shapes-1.md#operationnotfoundexception), [`StackSetNotFoundException`](shapes-2.md#stacksetnotfoundexception)

### `ListStackSetOperations`

- Returns summary information about operations performed on a StackSet.<br>Reports role provisioning and stack instances deployment progress in `StatusDetails.Stages`. The breakdown for each Amazon Web Services Region is available only from DescribeStackSetOperation.<br>Note:<br>This API provides eventually consistent reads meaning it may take some time but will eventually return the most up-to-date data.
- HTTP: `POST /` with `Action=ListStackSetOperations`
- CLI: `aws cloudformation list-stack-set-operations`
- boto3: `list_stack_set_operations` (client `cloudformation`)
- IAM actions: `cloudformation:ListStackSetOperations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Summaries`, pageSize `MaxResults`

Request (`ListStackSetOperationsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StackSetName` | string | yes |  | The name or unique ID of the StackSet that you want to get operation summaries for. |
| `NextToken` | string | no | length 1..1024 | The token for the next set of items to return. (You received this token from a previous call.) |
| `MaxResults` | integer | no | range 1..100 | The maximum number of results to be returned with a single call. If the number of available results exceeds this maximum, the response includes a `NextToken` value that you can assign to the `NextToken` request parameter to get the next set of results. |
| `CallAs` | [CallAs](shapes-1.md#callas) | no |  | [Service-managed permissions] Specifies whether you are acting as an account administrator in the organization's management account or as a delegated administrator in a member account.<br>By default, `SELF` is specified. Use `SELF` for StackSets with self-managed permissions.<br>- If you are signed in to the management account, specify `SELF`.<br>- If you are signed in to a delegated administrator account, specify `DELEGATED_ADMIN`.<br>Your Amazon Web Services account must be registered as a delegated administrator in the management account. For more information, see [Register a delegated administrator](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stacksets-orgs-delegated-admin.html) in the CloudFormation User Guide. |

Response (`ListStackSetOperationsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Summaries` | list<[StackSetOperationSummary](shapes-2.md#stacksetoperationsummary)> |  | A list of `StackSetOperationSummary` structures that contain summary information about operations for the specified StackSet. |
| `NextToken` | string | length 1..1024 | If the request doesn't return all results, `NextToken` is set to a token. To retrieve the next set of results, call `ListOperationResults` again and assign that token to the request object's `NextToken` parameter. If there are no remaining results, `NextToken` is set to `null`. |

Errors: [`StackSetNotFoundException`](shapes-2.md#stacksetnotfoundexception)

### `ListStackSets`

- Returns summary information about StackSets that are associated with the user.<br>Note:<br>This API provides strongly consistent reads meaning it will always return the most up-to-date data.<br>- [Self-managed permissions] If you set the `CallAs` parameter to `SELF` while signed in to your Amazon Web Services account, `ListStackSets` returns all self-managed StackSets in your Amazon Web Services account.<br>- [Service-managed permissions] If you set the `CallAs` parameter to `SELF` while signed in to the organization's management account, `ListStackSets` returns all StackSets in the management account.<br>- [Service-managed permissions] If you set the `CallAs` parameter to `DELEGATED_ADMIN` while signed in to your member account, `ListStackSets` returns all StackSets with service-managed permissions in the management account.
- HTTP: `POST /` with `Action=ListStackSets`
- CLI: `aws cloudformation list-stack-sets`
- boto3: `list_stack_sets` (client `cloudformation`)
- IAM actions: `cloudformation:ListStackSets`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Summaries`, pageSize `MaxResults`

Request (`ListStackSetsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 1..1024 | The token for the next set of items to return. (You received this token from a previous call.) |
| `MaxResults` | integer | no | range 1..100 | The maximum number of results to be returned with a single call. If the number of available results exceeds this maximum, the response includes a `NextToken` value that you can assign to the `NextToken` request parameter to get the next set of results. |
| `Status` | [StackSetStatus](shapes-2.md#stacksetstatus) | no |  | The status of the StackSets that you want to get summary information about. |
| `CallAs` | [CallAs](shapes-1.md#callas) | no |  | [Service-managed permissions] Specifies whether you are acting as an account administrator in the management account or as a delegated administrator in a member account.<br>By default, `SELF` is specified. Use `SELF` for StackSets with self-managed permissions.<br>- If you are signed in to the management account, specify `SELF`.<br>- If you are signed in to a delegated administrator account, specify `DELEGATED_ADMIN`.<br>Your Amazon Web Services account must be registered as a delegated administrator in the management account. For more information, see [Register a delegated administrator](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stacksets-orgs-delegated-admin.html) in the CloudFormation User Guide. |

Response (`ListStackSetsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Summaries` | list<[StackSetSummary](shapes-2.md#stacksetsummary)> |  | A list of `StackSetSummary` structures that contain information about the user's StackSets. |
| `NextToken` | string | length 1..1024 | If the request doesn't return all of the remaining results, `NextToken` is set to a token. To retrieve the next set of results, call `ListStackInstances` again and assign that token to the request object's `NextToken` parameter. If the request returns all results, `NextToken` is set to `null`. |

### `ListStacks`

- Returns the summary information for stacks whose status matches the specified `StackStatusFilter`. Summary information for stacks that have been deleted is kept for 90 days after the stack is deleted. If no `StackStatusFilter` is specified, summary information for all stacks is returned (including existing stacks and stacks that have been deleted).
- HTTP: `POST /` with `Action=ListStacks`
- CLI: `aws cloudformation list-stacks`
- boto3: `list_stacks` (client `cloudformation`)
- IAM actions: `cloudformation:ListStacks`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `StackSummaries`

Request (`ListStacksInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 1..1024 | The token for the next set of items to return. (You received this token from a previous call.) |
| `StackStatusFilter` | list<[StackStatus](shapes-2.md#stackstatus)> | no |  | Stack status to use as a filter. Specify one or more stack status codes to list only stacks with the specified status codes. For a complete list of stack status codes, see the `StackStatus` parameter of the Stack data type. |

Response (`ListStacksOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `StackSummaries` | list<[StackSummary](shapes-2.md#stacksummary)> |  | A list of `StackSummary` structures that contains information about the specified stacks. |
| `NextToken` | string | length 1..1024 | If the output exceeds 1 MB in size, a string that identifies the next page of stacks. If no additional page exists, this value is null. |

### `ListTypeRegistrations`

- Returns a list of registration tokens for the specified extension(s).
- HTTP: `POST /` with `Action=ListTypeRegistrations`
- CLI: `aws cloudformation list-type-registrations`
- boto3: `list_type_registrations` (client `cloudformation`)
- IAM actions: `cloudformation:ListTypeRegistrations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`
- Idempotent

Request (`ListTypeRegistrationsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [RegistryType](shapes-1.md#registrytype) | no |  | The kind of extension.<br>Conditional: You must specify either `TypeName` and `Type`, or `TypeArn`. |
| `TypeName` | string | no | length 10..204; pattern `^[A-Za-z0-9]{2,64}::[A-Za-z0-9]{2,64}::[A-Za-z0-9]{2,64}(::MODULE){0,1}$` | The name of the extension.<br>Conditional: You must specify either `TypeName` and `Type`, or `TypeArn`. |
| `TypeArn` | string | no | length 0..1024; pattern `^arn:aws[A-Za-z0-9-]{0,64}:cloudformation:[A-Za-z0-9-]{1,64}:([0-9]{12})?:type/.+$` | The Amazon Resource Name (ARN) of the extension.<br>Conditional: You must specify either `TypeName` and `Type`, or `TypeArn`. |
| `RegistrationStatusFilter` | [RegistrationStatus](shapes-1.md#registrationstatus) | no |  | The current status of the extension registration request.<br>The default is `IN_PROGRESS`. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of results to be returned with a single call. If the number of available results exceeds this maximum, the response includes a `NextToken` value that you can assign to the `NextToken` request parameter to get the next set of results. |
| `NextToken` | string | no | length 1..1024 | The token for the next set of items to return. (You received this token from a previous call.) |

Response (`ListTypeRegistrationsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RegistrationTokenList` | list<string> |  | A list of extension registration tokens.<br>Use DescribeTypeRegistration to return detailed information about a type registration request. |
| `NextToken` | string | length 1..1024 | If the request doesn't return all the remaining results, `NextToken` is set to a token. To retrieve the next set of results, call this action again and assign that token to the request object's `NextToken` parameter. If the request returns all results, `NextToken` is set to `null`. |

Errors: [`CFNRegistryException`](shapes-1.md#cfnregistryexception)

### `ListTypeVersions`

- Returns summary information about the versions of an extension.
- HTTP: `POST /` with `Action=ListTypeVersions`
- CLI: `aws cloudformation list-type-versions`
- boto3: `list_type_versions` (client `cloudformation`)
- IAM actions: `cloudformation:ListTypeVersions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`
- Idempotent

Request (`ListTypeVersionsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [RegistryType](shapes-1.md#registrytype) | no |  | The kind of the extension.<br>Conditional: You must specify either `TypeName` and `Type`, or `Arn`. |
| `TypeName` | string | no | length 10..204; pattern `^[A-Za-z0-9]{2,64}::[A-Za-z0-9]{2,64}::[A-Za-z0-9]{2,64}(::MODULE){0,1}$` | The name of the extension for which you want version summary information.<br>Conditional: You must specify either `TypeName` and `Type`, or `Arn`. |
| `Arn` | string | no | length 0..1024; pattern `^arn:aws[A-Za-z0-9-]{0,64}:cloudformation:[A-Za-z0-9-]{1,64}:([0-9]{12})?:type/.+$` | The Amazon Resource Name (ARN) of the extension for which you want version summary information.<br>Conditional: You must specify either `TypeName` and `Type`, or `Arn`. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of results to be returned with a single call. If the number of available results exceeds this maximum, the response includes a `NextToken` value that you can assign to the `NextToken` request parameter to get the next set of results. |
| `NextToken` | string | no | length 1..1024 | The token for the next set of items to return. (You received this token from a previous call.) |
| `DeprecatedStatus` | [DeprecatedStatus](shapes-1.md#deprecatedstatus) | no |  | The deprecation status of the extension versions that you want to get summary information about.<br>Valid values include:<br>- `LIVE`: The extension version is registered and can be used in CloudFormation operations, dependent on its provisioning behavior and visibility scope.<br>- `DEPRECATED`: The extension version has been deregistered and can no longer be used in CloudFormation operations.<br>The default is `LIVE`. |
| `PublisherId` | string | no | length 1..40; pattern `^[0-9a-zA-Z]{12,40}$` | The publisher ID of the extension publisher.<br>Extensions published by Amazon aren't assigned a publisher ID. |

Response (`ListTypeVersionsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TypeVersionSummaries` | list<[TypeVersionSummary](shapes-2.md#typeversionsummary)> |  | A list of `TypeVersionSummary` structures that contain information about the specified extension's versions. |
| `NextToken` | string | length 1..1024 | If the request doesn't return all of the remaining results, `NextToken` is set to a token. To retrieve the next set of results, call this action again and assign that token to the request object's `NextToken` parameter. If the request returns all results, `NextToken` is set to `null`. |

Errors: [`CFNRegistryException`](shapes-1.md#cfnregistryexception)

### `ListTypes`

- Returns summary information about all extensions, including your private resource types, modules, and Hooks as well as all public extensions from Amazon Web Services and third-party publishers.
- HTTP: `POST /` with `Action=ListTypes`
- CLI: `aws cloudformation list-types`
- boto3: `list_types` (client `cloudformation`)
- IAM actions: `cloudformation:ListTypes`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `TypeSummaries`, pageSize `MaxResults`
- Idempotent

Request (`ListTypesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Visibility` | [Visibility](shapes-2.md#visibility) | no |  | The scope at which the extensions are visible and usable in CloudFormation operations.<br>Valid values include:<br>- `PRIVATE`: Extensions that are visible and usable within this account and Region. This includes:<br>- Private extensions you have registered in this account and Region.<br>- Public extensions that you have activated in this account and Region.<br>- `PUBLIC`: Extensions that are publicly visible and available to be activated within any Amazon Web Services account. This includes extensions from Amazon Web Services and third-party publishers.<br>The default is `PRIVATE`. |
| `ProvisioningType` | [ProvisioningType](shapes-1.md#provisioningtype) | no |  | For resource types, the provisioning behavior of the resource type. CloudFormation determines the provisioning type during registration, based on the types of handlers in the schema handler package submitted.<br>Valid values include:<br>- `FULLY_MUTABLE`: The resource type includes an update handler to process updates to the type during stack update operations.<br>- `IMMUTABLE`: The resource type doesn't include an update handler, so the type can't be updated and must instead be replaced during stack update operations.<br>- `NON_PROVISIONABLE`: The resource type doesn't include create, read, and delete handlers, and therefore can't actually be provisioned.<br>The default is `FULLY_MUTABLE`. |
| `DeprecatedStatus` | [DeprecatedStatus](shapes-1.md#deprecatedstatus) | no |  | The deprecation status of the extension that you want to get summary information about.<br>Valid values include:<br>- `LIVE`: The extension is registered for use in CloudFormation operations.<br>- `DEPRECATED`: The extension has been deregistered and can no longer be used in CloudFormation operations. |
| `Type` | [RegistryType](shapes-1.md#registrytype) | no |  | The type of extension. |
| `Filters` | [TypeFilters](shapes-2.md#typefilters) | no |  | Filter criteria to use in determining which extensions to return.<br>Filters must be compatible with `Visibility` to return valid results. For example, specifying `AWS_TYPES` for `Category` and `PRIVATE` for `Visibility` returns an empty list of types, but specifying `PUBLIC` for `Visibility` returns the desired list. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of results to be returned with a single call. If the number of available results exceeds this maximum, the response includes a `NextToken` value that you can assign to the `NextToken` request parameter to get the next set of results. |
| `NextToken` | string | no | length 1..1024 | The token for the next set of items to return. (You received this token from a previous call.) |

Response (`ListTypesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TypeSummaries` | list<[TypeSummary](shapes-2.md#typesummary)> |  | A list of `TypeSummary` structures that contain information about the specified extensions. |
| `NextToken` | string | length 1..1024 | If the request doesn't return all the remaining results, `NextToken` is set to a token. To retrieve the next set of results, call this action again and assign that token to the request object's `NextToken` parameter. If the request returns all results, `NextToken` is set to `null`. |

Errors: [`CFNRegistryException`](shapes-1.md#cfnregistryexception)

### `PublishType`

- Publishes the specified extension to the CloudFormation registry as a public extension in this Region. Public extensions are available for use by all CloudFormation users. For more information about publishing extensions, see [Publishing extensions to make them available for public use](https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/publish-extension.html) in the CloudFormation Command Line Interface (CLI) User Guide.<br>To publish an extension, you must be registered as a publisher with CloudFormation. For more information, see [RegisterPublisher](https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_RegisterPublisher.html).
- HTTP: `POST /` with `Action=PublishType`
- CLI: `aws cloudformation publish-type`
- boto3: `publish_type` (client `cloudformation`)
- IAM actions: `cloudformation:PublishType`
- Idempotent

Request (`PublishTypeInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [ThirdPartyType](shapes-2.md#thirdpartytype) | no |  | The type of the extension.<br>Conditional: You must specify `Arn`, or `TypeName` and `Type`. |
| `Arn` | string | no | length 0..1024; pattern `^arn:aws[A-Za-z0-9-]{0,64}:cloudformation:[A-Za-z0-9-]{1,64}:[0-9]{12}:type/.+$` | The Amazon Resource Name (ARN) of the extension.<br>Conditional: You must specify `Arn`, or `TypeName` and `Type`. |
| `TypeName` | string | no | length 10..204; pattern `^[A-Za-z0-9]{2,64}::[A-Za-z0-9]{2,64}::[A-Za-z0-9]{2,64}(::MODULE){0,1}$` | The name of the extension.<br>Conditional: You must specify `Arn`, or `TypeName` and `Type`. |
| `PublicVersionNumber` | string | no | length 5..; pattern `^(0\|[1-9]\d*)\.(0\|[1-9]\d*)\.(.*)$` | The version number to assign to this version of the extension.<br>Use the following format, and adhere to semantic versioning when assigning a version number to your extension:<br>`MAJOR.MINOR.PATCH`<br>For more information, see [Semantic Versioning 2.0.0](https://semver.org/).<br>If you don't specify a version number, CloudFormation increments the version number by one minor version release.<br>You cannot specify a version number the first time you publish a type. CloudFormation automatically sets the first version number to be `1.0.0`. |

Response (`PublishTypeOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PublicTypeArn` | string | length 0..1024; pattern `^arn:aws[A-Za-z0-9-]{0,64}:cloudformation:[A-Za-z0-9-]{1,64}:([0-9]{12})?:type/.+$` | The Amazon Resource Name (ARN) assigned to the public extension upon publication. |

Errors: [`CFNRegistryException`](shapes-1.md#cfnregistryexception), [`TypeNotFoundException`](shapes-2.md#typenotfoundexception)

### `PutTypePolicy`

- Creates or replaces the type policy for a private resource type. The type must be in your current account and Region. A type policy shares the type with other accounts. Those accounts are in your organization in Organizations. Allowed accounts can use the type in their templates. They refer to it by its type name. They don't need to register or activate it.<br>You must call this action as the organization's management account. That account must own the type. To register the type, use RegisterType. You can share only private resource types (`RESOURCE`). You can't share modules or Hooks. You can't share a type with accounts outside the organization. A type policy works only in the Region where you create it.<br>Each type has no more than one type policy. If a policy already exists, `PutTypePolicy` replaces it.<br>A type policy uses the IAM JSON policy format. It can have 1 to 25 statements. The document can be up to 8,192 characters. A type policy must meet the following requirements:<br>- `Version` must be `2012-10-17`.<br>- `Effect` must be `Allow` or `Deny`. An explicit `Deny` beats any `Allow`.<br>- `Action` must be exactly `cloudformation:DescribeType`.<br>- `Resource` must be the unversioned ARN of the type. Use the ARN in the management account and current Region. For example: `arn:aws:cloudformation:us-east-1:123456789012:type/resource/MyOrg-Storage-Bucket`. Don't add a version ID. Don't add a trailing wildcard such as `/*`.<br>- `Principal` must be `"*"` or an `AWS` principal. An `AWS` principal lists 1 to 50 account IDs or account root ARNs. A `"*"` principal must also include a `Condition`. The condition must use `aws:PrincipalOrgID` or `aws:PrincipalOrgPaths`.<br>- `Condition` supports only a few operators and keys. Use `StringEquals` with `aws:PrincipalOrgID`. Or use `ForAnyValue:StringEquals` or `ForAnyValue:StringLike` with `aws:PrincipalOrgPaths`. Condition values must stay in your own organization. `ForAnyValue:StringEquals` matches an account's full path. To cover an organizational unit (OU), use `ForAnyValue:StringLike`. This also covers its child OUs. Use a path that ends in `/*`.<br>- `NotAction`, `NotResource`, and `NotPrincipal` aren't supported. `Sid` values must be alphanumeric.<br>A shared type has these security notes:<br>- Credentials in member accounts – The type's execution role isn't shared. The management account set that role. It did so when it registered the type. In a member account, the type's handlers need Amazon Web Services credentials. They get them from the stack operation's `RoleARN` parameter. The caller sets this service role. Without a `RoleARN`, the handlers get no credentials. CloudFormation doesn't pass the caller's credentials to them. The shared type might call Amazon Web Services services. Then the member account must set a `RoleARN`. That role must grant the permissions the type needs.<br>- Handler logs – The management account can set a logging configuration (`LoggingConfig`). It sets this when it registers the type. If it does, CloudFormation sends handler logs to the management account's log group. These logs come from stack operations in member accounts. They can include resource property values. They can also include error messages.<br>- Name precedence – Templates refer to types by name. A member account might have its own private type with the same name. A public or Amazon Web Services type might also share the name. In either case, CloudFormation uses that type instead of the shared type. To prevent this, deny `cloudformation:RegisterType` for those accounts. Use IAM policies or service control policies (SCPs).<br>- Monitoring – CloudFormation records `PutTypePolicy` and `DeleteTypePolicy` calls as events in CloudTrail. These events appear in the management account. Watch them. They track which accounts can use your types.<br>To view a type policy, use GetTypePolicy. To stop sharing a type, use DeleteTypePolicy.<br>Type policies aren't supported in the Amazon Web Services GovCloud (US) Regions or the Amazon Web Services China Regions.
- HTTP: `POST /` with `Action=PutTypePolicy`
- CLI: `aws cloudformation put-type-policy`
- boto3: `put_type_policy` (client `cloudformation`)
- IAM actions: `cloudformation:PutTypePolicy`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `cloudformation:DescribeType`, `cloudformation:RegisterType`
- Idempotent

Request (`PutTypePolicyInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [RegistryType](shapes-1.md#registrytype) | yes |  | The kind of extension. The only supported value is `RESOURCE`. |
| `TypeName` | string | yes | length 10..204; pattern `^[A-Za-z0-9]{2,64}::[A-Za-z0-9]{2,64}::[A-Za-z0-9]{2,64}(::MODULE){0,1}$` | The name of the private resource type to share, for example `MyOrg::Storage::Bucket`. The resource type must be registered in the management account in the current Region and must not be deprecated. |
| `PolicyDocument` | string | yes | length 1..8192 | The type policy document, in JSON format, that specifies which accounts in your organization can use the resource type. The document can be up to 8,192 characters.<br>Each statement's `Resource` must be exactly the unversioned ARN of the resource type, for example `arn:aws:cloudformation:us-east-1:123456789012:type/resource/MyOrg-Storage-Bucket`, with no version ID and no trailing wildcard. For the full list of policy requirements, see PutTypePolicy. |

Response (`PutTypePolicyOutput`):

(no members)

Errors: [`CFNRegistryException`](shapes-1.md#cfnregistryexception), [`TypeNotFoundException`](shapes-2.md#typenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `RecordHandlerProgress`

- Reports progress of a resource handler to CloudFormation.<br>Reserved for use by the [CloudFormation CLI](https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/what-is-cloudformation-cli.html). Don't use this API in your code.
- HTTP: `POST /` with `Action=RecordHandlerProgress`
- CLI: `aws cloudformation record-handler-progress`
- boto3: `record_handler_progress` (client `cloudformation`)
- IAM actions: `cloudformation:RecordHandlerProgress`
- Idempotent

Request (`RecordHandlerProgressInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BearerToken` | string | yes | length 1..128 | Reserved for use by the [CloudFormation CLI](https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/what-is-cloudformation-cli.html). |
| `OperationStatus` | [OperationStatus](shapes-1.md#operationstatus) | yes |  | Reserved for use by the [CloudFormation CLI](https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/what-is-cloudformation-cli.html). |
| `CurrentOperationStatus` | [OperationStatus](shapes-1.md#operationstatus) | no |  | Reserved for use by the [CloudFormation CLI](https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/what-is-cloudformation-cli.html). |
| `StatusMessage` | string | no | length 0..1024 | Reserved for use by the [CloudFormation CLI](https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/what-is-cloudformation-cli.html). |
| `ErrorCode` | [HandlerErrorCode](shapes-1.md#handlererrorcode) | no |  | Reserved for use by the [CloudFormation CLI](https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/what-is-cloudformation-cli.html). |
| `ResourceModel` | string | no | length 1..16384 | Reserved for use by the [CloudFormation CLI](https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/what-is-cloudformation-cli.html). |
| `ClientRequestToken` | string | no | length 1..128; pattern `^[a-zA-Z0-9][-a-zA-Z0-9]*$` | Reserved for use by the [CloudFormation CLI](https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/what-is-cloudformation-cli.html). |

Response (`RecordHandlerProgressOutput`):

(no members)

Errors: [`InvalidStateTransitionException`](shapes-1.md#invalidstatetransitionexception), [`OperationStatusCheckFailedException`](shapes-1.md#operationstatuscheckfailedexception)

### `RegisterPublisher`

- Registers your account as a publisher of public extensions in the CloudFormation registry. Public extensions are available for use by all CloudFormation users. This publisher ID applies to your account in all Amazon Web Services Regions.<br>For information about requirements for registering as a public extension publisher, see [Prerequisite: Registering your account to publish CloudFormation extensions](https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/publish-extension.html#publish-extension-prereqs) in the CloudFormation Command Line Interface (CLI) User Guide.
- HTTP: `POST /` with `Action=RegisterPublisher`
- CLI: `aws cloudformation register-publisher`
- boto3: `register_publisher` (client `cloudformation`)
- IAM actions: `cloudformation:RegisterPublisher`
- Idempotent

Request (`RegisterPublisherInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceptTermsAndConditions` | boolean | no |  | Whether you accept the [Terms and Conditions](https://cloudformation-registry-documents.s3.amazonaws.com/Terms_and_Conditions_for_AWS_CloudFormation_Registry_Publishers.pdf) for publishing extensions in the CloudFormation registry. You must accept the terms and conditions in order to register to publish public extensions to the CloudFormation registry.<br>The default is `false`. |
| `ConnectionArn` | string | no | length 1..256; pattern `^arn:aws(-[\w]+)*:.+:.+:[0-9]{12}:.+$` | If you are using a Bitbucket or GitHub account for identity verification, the Amazon Resource Name (ARN) for your connection to that account.<br>For more information, see [Prerequisite: Registering your account to publish CloudFormation extensions](https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/publish-extension.html#publish-extension-prereqs) in the CloudFormation Command Line Interface (CLI) User Guide. |

Response (`RegisterPublisherOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PublisherId` | string | length 1..40; pattern `^[0-9a-zA-Z]{12,40}$` | The ID assigned this account by CloudFormation for publishing extensions. |

Errors: [`CFNRegistryException`](shapes-1.md#cfnregistryexception)

### `RegisterType`

- Registers an extension with the CloudFormation service. Registering an extension makes it available for use in CloudFormation templates in your Amazon Web Services account, and includes:<br>- Validating the extension schema.<br>- Determining which handlers, if any, have been specified for the extension.<br>- Making the extension available for use in your account.<br>For more information about how to develop extensions and ready them for registration, see [Creating resource types using the CloudFormation CLI](https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/resource-types.html) in the CloudFormation Command Line Interface (CLI) User Guide.<br>You can have a maximum of 50 resource extension versions registered at a time. This maximum is per account and per Region. Use [DeregisterType](https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_DeregisterType.html) to deregister specific extension versions if necessary.<br>Once you have initiated a registration request using RegisterType, you can use DescribeTypeRegistration to monitor the progress of the registration request.<br>Once you have registered a private extension in your account and Region, use [SetTypeConfiguration](https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_SetTypeConfiguration.html) to specify configuration properties for the extension. For more information, see [Edit configuration data for extensions in your account](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/registry-set-configuration.html) in the CloudFormation User Guide.
- HTTP: `POST /` with `Action=RegisterType`
- CLI: `aws cloudformation register-type`
- boto3: `register_type` (client `cloudformation`)
- IAM actions: `cloudformation:RegisterType`, `iam:PassRole`
- Idempotent

Request (`RegisterTypeInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [RegistryType](shapes-1.md#registrytype) | no |  | The kind of extension. |
| `TypeName` | string | yes | length 10..204; pattern `^[A-Za-z0-9]{2,64}::[A-Za-z0-9]{2,64}::[A-Za-z0-9]{2,64}(::MODULE){0,1}$` | The name of the extension being registered.<br>We suggest that extension names adhere to the following patterns:<br>- For resource types, `company_or_organization::service::type`.<br>- For modules, `company_or_organization::service::type::MODULE`.<br>- For Hooks, `MyCompany::Testing::MyTestHook`.<br>Note:<br>The following organization namespaces are reserved and can't be used in your extension names:<br>- `Alexa`<br>- `AMZN`<br>- `Amazon`<br>- `AWS`<br>- `Custom`<br>- `Dev` |
| `SchemaHandlerPackage` | string | yes | length 1..4096 | A URL to the S3 bucket that contains the extension project package that contains the necessary files for the extension you want to register.<br>For information about generating a schema handler package for the extension you want to register, see [submit](https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/resource-type-cli-submit.html) in the CloudFormation Command Line Interface (CLI) User Guide.<br>Note:<br>The user registering the extension must be able to access the package in the S3 bucket. That's, the user needs to have [GetObject](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetObject.html) permissions for the schema handler package. For more information, see [Actions, Resources, and Condition Keys for Amazon S3](https://docs.aws.amazon.com/IAM/latest/UserGuide/list_amazons3.html) in the Identity and Access Management User Guide. |
| `LoggingConfig` | [LoggingConfig](shapes-1.md#loggingconfig) | no |  | Specifies logging configuration information for an extension. |
| `ExecutionRoleArn` | string | no | length 1..256; pattern `^arn:.+:iam::[0-9]{12}:role/.+$` | The Amazon Resource Name (ARN) of the IAM role for CloudFormation to assume when invoking the extension.<br>For CloudFormation to assume the specified execution role, the role must contain a trust relationship with the CloudFormation service principal (`resources.cloudformation.amazonaws.com`). For more information about adding trust relationships, see [Modifying a role trust policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/roles-managingrole-editing-console.html#roles-managingrole_edit-trust-policy) in the Identity and Access Management User Guide.<br>If your extension calls Amazon Web Services APIs in any of its handlers, you must create an [IAM execution role](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles.html) that includes the necessary permissions to call those Amazon Web Services APIs, and provision that execution role in your account. When CloudFormation needs to invoke the resource type handler, CloudFormation assumes this execution role to create a temporary session token, which it then passes to the resource type handler, thereby supplying your resource type with the appropriate credentials. |
| `ClientRequestToken` | string | no | length 1..128; pattern `^[a-zA-Z0-9][-a-zA-Z0-9]*$` | A unique identifier that acts as an idempotency key for this registration request. Specifying a client request token prevents CloudFormation from generating more than one version of an extension from the same registration request, even if the request is submitted multiple times. |

Response (`RegisterTypeOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RegistrationToken` | string | length 1..128; pattern `^[a-zA-Z0-9][-a-zA-Z0-9]*$` | The identifier for this registration request.<br>Use this registration token when calling DescribeTypeRegistration, which returns information about the status and IDs of the extension registration. |

Errors: [`CFNRegistryException`](shapes-1.md#cfnregistryexception)

### `RemoveAlias`

- Removes an alias from a stack. After the alias is removed successfully, it can no longer be used to reference the stack in API calls.
- HTTP: `POST /` with `Action=RemoveAlias`
- CLI: `aws cloudformation remove-alias`
- boto3: `remove_alias` (client `cloudformation`)
- IAM actions: `cloudformation:RemoveAlias`

Request (`RemoveAliasInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AliasName` | string | yes | length 1..128 | The alias name to remove. |

Response: none

Example from the model (`smithy.api#examples` of `RemoveAlias`, lines 12305-12311 of the model file, verbatim): Example – Remove an alias from a stack

```json
          {
            "title": "Example \u2013 Remove an alias from a stack",
            "documentation": "The following example removes the alias MyAlias from your stack:",
            "input": {
              "AliasName": "MyAlias"
            }
          }
```

### `RollbackStack`

- When specifying `RollbackStack`, you preserve the state of previously provisioned resources when an operation fails. You can check the status of the stack through the DescribeStacks operation.<br>Rolls back the specified stack to the last known stable state from `CREATE_FAILED` or `UPDATE_FAILED` stack statuses.<br>This operation will delete a stack if it doesn't contain a last known stable state. A last known stable state includes any status in a `*_COMPLETE`. This includes the following stack statuses.<br>- `CREATE_COMPLETE`<br>- `UPDATE_COMPLETE`<br>- `UPDATE_ROLLBACK_COMPLETE`<br>- `IMPORT_COMPLETE`<br>- `IMPORT_ROLLBACK_COMPLETE`
- HTTP: `POST /` with `Action=RollbackStack`
- CLI: `aws cloudformation rollback-stack`
- boto3: `rollback_stack` (client `cloudformation`)
- IAM actions: `cloudformation:RollbackStack`, `iam:PassRole`

Request (`RollbackStackInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StackName` | string | yes | length 1..; pattern `^([a-zA-Z][-a-zA-Z0-9]*)\|(arn:\b(aws\|aws-us-gov\|aws-cn)\b:[-a-zA-Z0-9:/._+]*)$` | The name that's associated with the stack. |
| `RoleARN` | string | no | length 20..2048 | The Amazon Resource Name (ARN) of an IAM role that CloudFormation assumes to rollback the stack. |
| `ClientRequestToken` | string | no | length 1..128; pattern `^[a-zA-Z0-9][-a-zA-Z0-9]*$` | A unique identifier for this `RollbackStack` request. |
| `RetainExceptOnCreate` | boolean | no |  | When set to `true`, newly created resources are deleted when the operation rolls back. This includes newly created resources marked with a deletion policy of `Retain`.<br>Default: `false` |
| `DeploymentConfig` | [DeploymentConfig](shapes-1.md#deploymentconfig) | no |  | The deployment configuration for this stack operation, including the deployment mode. |

Response (`RollbackStackOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `StackId` | string |  | Unique identifier of the stack. |
| `OperationId` | string |  | A unique identifier for this rollback operation that can be used to track the operation's progress and events. |

Errors: [`TokenAlreadyExistsException`](shapes-2.md#tokenalreadyexistsexception)

### `SetAlias`

- Assigns an alias to an existing stack. An alias is an alternative name for a stack that can be used in place of the stack name in any CloudFormation API call that accepts the `StackName` parameter. This enables you to effectively rename a stack without recreating it.<br>After setting an alias, both the original stack name and the alias resolve to the same stack. Setting an alias does not change the stack's ARN, physical resource IDs, or any deployed resources.<br>Note:<br>Each stack can have at most one alias. To change a stack's alias, first remove the existing alias using RemoveAlias, then set a new one.
- HTTP: `POST /` with `Action=SetAlias`
- CLI: `aws cloudformation set-alias`
- boto3: `set_alias` (client `cloudformation`)
- IAM actions: `cloudformation:SetAlias`

Request (`SetAliasInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StackName` | string | yes |  | The name or unique stack ID of the stack to assign an alias to. |
| `AliasName` | string | yes | length 1..128 | The alias to assign to the stack. The alias can then be used in place of the stack name in any API call that accepts `StackName`.<br>The name must be unique within the same account and Region. It cannot match an existing stack name or another active alias.<br>Note:<br>An alias name can contain only alphanumeric characters (case-sensitive) and hyphens. It must start with an alphabetic character and can't be longer than 128 characters. |

Response: none

Errors: [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`LimitExceededException`](shapes-1.md#limitexceededexception)

Example from the model (`smithy.api#examples` of `SetAlias`, lines 13796-13803 of the model file, verbatim): Example – Set an alias for a stack

```json
          {
            "title": "Example \u2013 Set an alias for a stack",
            "documentation": "The following example assigns the alias MyAlias to the stack MyStack:",
            "input": {
              "StackName": "MyStack",
              "AliasName": "MyAlias"
            }
          }
```

### `SetStackPolicy`

- Sets a stack policy for a specified stack.
- HTTP: `POST /` with `Action=SetStackPolicy`
- CLI: `aws cloudformation set-stack-policy`
- boto3: `set_stack_policy` (client `cloudformation`)
- IAM actions: `cloudformation:SetStackPolicy`

Request (`SetStackPolicyInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StackName` | string | yes |  | The name or unique stack ID that you want to associate a policy with. |
| `StackPolicyBody` | string | no | length 1..16384 | Structure that contains the stack policy body. For more information, see [Prevent updates to stack resources](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/protect-stack-resources.html) in the CloudFormation User Guide. You can specify either the `StackPolicyBody` or the `StackPolicyURL` parameter, but not both. |
| `StackPolicyURL` | string | no | length 1..5120 | Location of a file that contains the stack policy. The URL must point to a policy (maximum size: 16 KB) located in an Amazon S3 bucket in the same Amazon Web Services Region as the stack. The location for an Amazon S3 bucket must start with `https://`. URLs from S3 static websites are not supported.<br>You can specify either the `StackPolicyBody` or the `StackPolicyURL` parameter, but not both. |

Response: none

### `SetTypeConfiguration`

- Specifies the configuration data for a CloudFormation extension, such as a resource or Hook, in the given account and Region.<br>For more information, see [Edit configuration data for extensions in your account](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/registry-set-configuration.html) in the CloudFormation User Guide.<br>To view the current configuration data for an extension, refer to the `ConfigurationSchema` element of [DescribeType](https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_DescribeType.html).<br>Important:<br>It's strongly recommended that you use dynamic references to restrict sensitive configuration definitions, such as third-party credentials. For more information, see [Specify values stored in other services using dynamic references](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/dynamic-references.html) in the CloudFormation User Guide.<br>For more information about setting the configuration data for resource types, see [Defining the account-level configuration of an extension](https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/resource-type-model.html#resource-type-howto-configuration) in the CloudFormation Command Line Interface (CLI) User Guide. For more information about setting the configuration data for Hooks, see the [CloudFormation Hooks User Guide](https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/what-is-cloudformation-hooks.html).
- HTTP: `POST /` with `Action=SetTypeConfiguration`
- CLI: `aws cloudformation set-type-configuration`
- boto3: `set_type_configuration` (client `cloudformation`)
- IAM actions: `cloudformation:SetTypeConfiguration`

Request (`SetTypeConfigurationInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TypeArn` | string | no | length 0..1024; pattern `^arn:aws[A-Za-z0-9-]{0,64}:cloudformation:[A-Za-z0-9-]{1,64}:([0-9]{12})?:type/.+$` | The Amazon Resource Name (ARN) for the extension in this account and Region.<br>For public extensions, this will be the ARN assigned when you call the [ActivateType](https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_ActivateType.html) API operation in this account and Region. For private extensions, this will be the ARN assigned when you call the [RegisterType](https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_RegisterType.html) API operation in this account and Region.<br>Do not include the extension versions suffix at the end of the ARN. You can set the configuration for an extension, but not for a specific extension version. |
| `Configuration` | string | yes | length 1..204800; pattern `^[\s\S]+$` | The configuration data for the extension in this account and Region.<br>The configuration data must be formatted as JSON and validate against the extension's schema returned in the `Schema` response element of [DescribeType](https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_DescribeType.html). |
| `ConfigurationAlias` | string | no | length 1..256; pattern `^[a-zA-Z0-9]{1,256}$` | An alias by which to refer to this extension configuration data.<br>Conditional: Specifying a configuration alias is required when setting a configuration for a resource type extension. |
| `TypeName` | string | no | length 10..204; pattern `^[A-Za-z0-9]{2,64}::[A-Za-z0-9]{2,64}::[A-Za-z0-9]{2,64}(::MODULE){0,1}$` | The name of the extension.<br>Conditional: You must specify `TypeArn`, or `Type` and `TypeName`. |
| `Type` | [ThirdPartyType](shapes-2.md#thirdpartytype) | no |  | The type of extension.<br>Conditional: You must specify `TypeArn`, or `Type` and `TypeName`. |

Response (`SetTypeConfigurationOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ConfigurationArn` | string | length 0..1024; pattern `^arn:aws[A-Za-z0-9-]{0,64}:cloudformation:[A-Za-z0-9-]{1,64}:([0-9]{12})?:type-configuration/.+$` | The Amazon Resource Name (ARN) for the configuration data in this account and Region.<br>Conditional: You must specify `ConfigurationArn`, or `Type` and `TypeName`. |

Errors: [`CFNRegistryException`](shapes-1.md#cfnregistryexception), [`TypeNotFoundException`](shapes-2.md#typenotfoundexception)

### `SetTypeDefaultVersion`

- Specify the default version of an extension. The default version of an extension will be used in CloudFormation operations.
- HTTP: `POST /` with `Action=SetTypeDefaultVersion`
- CLI: `aws cloudformation set-type-default-version`
- boto3: `set_type_default_version` (client `cloudformation`)
- IAM actions: `cloudformation:SetTypeDefaultVersion`
- Idempotent

Request (`SetTypeDefaultVersionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | length 0..1024; pattern `^arn:aws[A-Za-z0-9-]{0,64}:cloudformation:[A-Za-z0-9-]{1,64}:[0-9]{12}:type/.+$` | The Amazon Resource Name (ARN) of the extension for which you want version summary information.<br>Conditional: You must specify either `TypeName` and `Type`, or `Arn`. |
| `Type` | [RegistryType](shapes-1.md#registrytype) | no |  | The kind of extension.<br>Conditional: You must specify either `TypeName` and `Type`, or `Arn`. |
| `TypeName` | string | no | length 10..204; pattern `^[A-Za-z0-9]{2,64}::[A-Za-z0-9]{2,64}::[A-Za-z0-9]{2,64}(::MODULE){0,1}$` | The name of the extension.<br>Conditional: You must specify either `TypeName` and `Type`, or `Arn`. |
| `VersionId` | string | no | length 1..128; pattern `^[A-Za-z0-9-]+$` | The ID of a specific version of the extension. The version ID is the value at the end of the Amazon Resource Name (ARN) assigned to the extension version when it is registered. |

Response (`SetTypeDefaultVersionOutput`):

(no members)

Errors: [`CFNRegistryException`](shapes-1.md#cfnregistryexception), [`TypeNotFoundException`](shapes-2.md#typenotfoundexception)

### `SignalResource`

- Sends a signal to the specified resource with a success or failure status. You can use the `SignalResource` operation in conjunction with a creation policy or update policy. CloudFormation doesn't proceed with a stack creation or update until resources receive the required number of signals or the timeout period is exceeded. The `SignalResource` operation is useful in cases where you want to send signals from anywhere other than an Amazon EC2 instance.
- HTTP: `POST /` with `Action=SignalResource`
- CLI: `aws cloudformation signal-resource`
- boto3: `signal_resource` (client `cloudformation`)
- IAM actions: `cloudformation:SignalResource`

Request (`SignalResourceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StackName` | string | yes | length 1..; pattern `^([a-zA-Z][-a-zA-Z0-9]*)\|(arn:\b(aws\|aws-us-gov\|aws-cn)\b:[-a-zA-Z0-9:/._+]*)$` | The stack name or unique stack ID that includes the resource that you want to signal. |
| `LogicalResourceId` | string | yes |  | The logical ID of the resource that you want to signal. The logical ID is the name of the resource that given in the template. |
| `UniqueId` | string | yes | length 1..64 | A unique ID of the signal. When you signal Amazon EC2 instances or Auto Scaling groups, specify the instance ID that you are signaling as the unique ID. If you send multiple signals to a single resource (such as signaling a wait condition), each signal requires a different unique ID. |
| `Status` | [ResourceSignalStatus](shapes-1.md#resourcesignalstatus) | yes |  | The status of the signal, which is either success or failure. A failure signal causes CloudFormation to immediately fail the stack creation or update. |

Response: none

### `StartResourceScan`

- Starts a scan of the resources in this account in this Region. You can the status of a scan using the `ListResourceScans` API action.
- HTTP: `POST /` with `Action=StartResourceScan`
- CLI: `aws cloudformation start-resource-scan`
- boto3: `start_resource_scan` (client `cloudformation`)
- IAM actions: `cloudformation:StartResourceScan`

Request (`StartResourceScanInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientRequestToken` | string | no | length 1..128; pattern `^[a-zA-Z0-9][-a-zA-Z0-9]*$` | A unique identifier for this `StartResourceScan` request. Specify this token if you plan to retry requests so that CloudFormation knows that you're not attempting to start a new resource scan. |
| `ScanFilters` | list<[ScanFilter](shapes-1.md#scanfilter)> | no | length 1..1 | The scan filters to use. |

Response (`StartResourceScanOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResourceScanId` | string |  | The Amazon Resource Name (ARN) of the resource scan. The format is `arn:${Partition}:cloudformation:${Region}:${Account}:resourceScan/${Id}`. An example is `arn:aws:cloudformation:us-east-1:123456789012:resourceScan/f5b490f7-7ed4-428a-aa06-31ff25db0772`. |

Errors: [`ResourceScanInProgressException`](shapes-1.md#resourcescaninprogressexception), [`ResourceScanLimitExceededException`](shapes-1.md#resourcescanlimitexceededexception)

Example from the model (`smithy.api#examples` of `StartResourceScan`, lines 17029-17035 of the model file, verbatim): To start a resource scan

```json
          {
            "title": "To start a resource scan",
            "documentation": "This example shows how to start a new resource scan",
            "output": {
              "ResourceScanId": "arn:aws:cloudformation:us-east-1:123456789012:resourceScan/88f09db1-d211-4cb7-964b-434e2b8469ca"
            }
          }
```

### `StopStackSetOperation`

- Stops an in-progress operation on a StackSet and its associated stack instances. StackSets will cancel all the unstarted stack instance deployments and wait for those are in-progress to complete.
- HTTP: `POST /` with `Action=StopStackSetOperation`
- CLI: `aws cloudformation stop-stack-set-operation`
- boto3: `stop_stack_set_operation` (client `cloudformation`)
- IAM actions: `cloudformation:StopStackSetOperation`

Request (`StopStackSetOperationInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StackSetName` | string | yes |  | The name or unique ID of the StackSet that you want to stop the operation for. |
| `OperationId` | string | yes | length 1..128; pattern `^[a-zA-Z0-9][-a-zA-Z0-9]*$` | The ID of the stack operation. |
| `CallAs` | [CallAs](shapes-1.md#callas) | no |  | Specifies whether you are acting as an account administrator in the organization's management account or as a delegated administrator in a member account. Valid only if the StackSet uses service-managed permissions.<br>By default, `SELF` is specified. Use `SELF` for StackSets with self-managed permissions.<br>- If you are signed in to the management account, specify `SELF`.<br>- If you are signed in to a delegated administrator account, specify `DELEGATED_ADMIN`.<br>Your Amazon Web Services account must be registered as a delegated administrator in the management account. For more information, see [Register a delegated administrator](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stacksets-orgs-delegated-admin.html) in the CloudFormation User Guide. |

Response (`StopStackSetOperationOutput`):

(no members)

Errors: [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`OperationNotFoundException`](shapes-1.md#operationnotfoundexception), [`StackSetNotFoundException`](shapes-2.md#stacksetnotfoundexception)

### `TestType`

- Tests a registered extension to make sure it meets all necessary requirements for being published in the CloudFormation registry.<br>- For resource types, this includes passing all contracts tests defined for the type.<br>- For modules, this includes determining if the module's model meets all necessary requirements.<br>For more information, see [Testing your public extension before publishing](https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/publish-extension.html#publish-extension-testing) in the CloudFormation Command Line Interface (CLI) User Guide.<br>If you don't specify a version, CloudFormation uses the default version of the extension in your account and Region for testing.<br>To perform testing, CloudFormation assumes the execution role specified when the type was registered. For more information, see [RegisterType](https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_RegisterType.html).<br>Once you've initiated testing on an extension using `TestType`, you can pass the returned `TypeVersionArn` into [DescribeType](https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_DescribeType.html) to monitor the current test status and test status description for the extension.<br>An extension must have a test status of `PASSED` before it can be published. For more information, see [Publishing extensions to make them available for public use](https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/resource-type-publish.html) in the CloudFormation Command Line Interface (CLI) User Guide.
- HTTP: `POST /` with `Action=TestType`
- CLI: `aws cloudformation test-type`
- boto3: `test_type` (client `cloudformation`)
- IAM actions: `cloudformation:TestType`
- Idempotent

Request (`TestTypeInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | length 0..1024; pattern `^arn:aws[A-Za-z0-9-]{0,64}:cloudformation:[A-Za-z0-9-]{1,64}:([0-9]{12})?:type/.+$` | The Amazon Resource Name (ARN) of the extension.<br>Conditional: You must specify `Arn`, or `TypeName` and `Type`. |
| `Type` | [ThirdPartyType](shapes-2.md#thirdpartytype) | no |  | The type of the extension to test.<br>Conditional: You must specify `Arn`, or `TypeName` and `Type`. |
| `TypeName` | string | no | length 10..204; pattern `^[A-Za-z0-9]{2,64}::[A-Za-z0-9]{2,64}::[A-Za-z0-9]{2,64}(::MODULE){0,1}$` | The name of the extension to test.<br>Conditional: You must specify `Arn`, or `TypeName` and `Type`. |
| `VersionId` | string | no | length 1..128; pattern `^[A-Za-z0-9-]+$` | The version of the extension to test.<br>You can specify the version id with either `Arn`, or with `TypeName` and `Type`.<br>If you don't specify a version, CloudFormation uses the default version of the extension in this account and Region for testing. |
| `LogDeliveryBucket` | string | no | length 3..63; pattern `^[\s\S]+$` | The S3 bucket to which CloudFormation delivers the contract test execution logs.<br>CloudFormation delivers the logs by the time contract testing has completed and the extension has been assigned a test type status of `PASSED` or `FAILED`.<br>The user calling `TestType` must be able to access items in the specified S3 bucket. Specifically, the user needs the following permissions:<br>- `GetObject`<br>- `PutObject`<br>For more information, see [Actions, Resources, and Condition Keys for Amazon S3](https://docs.aws.amazon.com/service-authorization/latest/reference/list_amazons3.html) in the Identity and Access Management User Guide. |

Response (`TestTypeOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TypeVersionArn` | string | length 0..1024; pattern `^arn:aws[A-Za-z0-9-]{0,64}:cloudformation:[A-Za-z0-9-]{1,64}:([0-9]{12})?:type/.+$` | The Amazon Resource Name (ARN) of the extension. |

Errors: [`CFNRegistryException`](shapes-1.md#cfnregistryexception), [`TypeNotFoundException`](shapes-2.md#typenotfoundexception)

### `UpdateGeneratedTemplate`

- Updates a generated template. This can be used to change the name, add and remove resources, refresh resources, and change the `DeletionPolicy` and `UpdateReplacePolicy` settings. You can check the status of the update to the generated template using the `DescribeGeneratedTemplate` API action.
- HTTP: `POST /` with `Action=UpdateGeneratedTemplate`
- CLI: `aws cloudformation update-generated-template`
- boto3: `update_generated_template` (client `cloudformation`)
- IAM actions: `cloudformation:UpdateGeneratedTemplate`

Request (`UpdateGeneratedTemplateInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GeneratedTemplateName` | string | yes | length 1..128 | The name or Amazon Resource Name (ARN) of a generated template. |
| `NewGeneratedTemplateName` | string | no | length 1..128 | An optional new name to assign to the generated template. |
| `AddResources` | list<[ResourceDefinition](shapes-1.md#resourcedefinition)> | no | length 1..500 | An optional list of resources to be added to the generated template. |
| `RemoveResources` | list<string> | no | length 1..500 | A list of logical ids for resources to remove from the generated template. |
| `RefreshAllResources` | boolean | no |  | If `true`, update the resource properties in the generated template with their current live state. This feature is useful when the resource properties in your generated a template does not reflect the live state of the resource properties. This happens when a user update the resource properties after generating a template. |
| `TemplateConfiguration` | [TemplateConfiguration](shapes-2.md#templateconfiguration) | no |  | The configuration details of the generated template, including the `DeletionPolicy` and `UpdateReplacePolicy`. |

Response (`UpdateGeneratedTemplateOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GeneratedTemplateId` | string | length 1..256 | The Amazon Resource Name (ARN) of the generated template. The format is `arn:${Partition}:cloudformation:${Region}:${Account}:generatedtemplate/${Id}`. For example, `arn:aws:cloudformation:us-east-1:123456789012:generatedtemplate/2e8465c1-9a80-43ea-a3a3-4f2d692fe6dc`. |

Errors: [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`GeneratedTemplateNotFoundException`](shapes-1.md#generatedtemplatenotfoundexception), [`LimitExceededException`](shapes-1.md#limitexceededexception)

Example from the model (`smithy.api#examples` of `UpdateGeneratedTemplate`, lines 18126-18149 of the model file, verbatim): To add resources to a generated template

```json
          {
            "title": "To add resources to a generated template",
            "documentation": "This example adds resources to a generated template",
            "input": {
              "GeneratedTemplateName": "JazzyTemplate",
              "AddResources": [
                {
                  "ResourceType": "AWS::S3::Bucket",
                  "ResourceIdentifier": {
                    "BucketName": "jazz-bucket"
                  }
                },
                {
                  "ResourceType": "AWS::EC2::DHCPOptions",
                  "ResourceIdentifier": {
                    "DhcpOptionsId": "random-id123"
                  }
                }
              ]
            },
            "output": {
              "GeneratedTemplateId": "arn:aws:cloudformation:us-east-1:123456789012:generatedtemplate/88f09db1-d211-4cb7-964b-434e2b8469ca"
            }
          },
```

Example from the model (`smithy.api#examples` of `UpdateGeneratedTemplate`, lines 18150-18160 of the model file, verbatim): To update a generated template's name

```json
          {
            "title": "To update a generated template's name",
            "documentation": "This example updates a generated template with a new name.",
            "input": {
              "GeneratedTemplateName": "JazzyTemplate",
              "NewGeneratedTemplateName": "JazzierTemplate"
            },
            "output": {
              "GeneratedTemplateId": "arn:aws:cloudformation:us-east-1:123456789012:generatedtemplate/88f09db1-d211-4cb7-964b-434e2b8469ca"
            }
          },
```

Example from the model (`smithy.api#examples` of `UpdateGeneratedTemplate`, lines 18161-18174 of the model file, verbatim): To remove resources from a generated template

```json
          {
            "title": "To remove resources from a generated template",
            "documentation": "This example removes resources from a generated template",
            "input": {
              "GeneratedTemplateName": "JazzyTemplate",
              "RemoveResources": [
                "LogicalResourceId1",
                "LogicalResourceId2"
              ]
            },
            "output": {
              "GeneratedTemplateId": "arn:aws:cloudformation:us-east-1:123456789012:generatedtemplate/88f09db1-d211-4cb7-964b-434e2b8469ca"
            }
          }
```

### `UpdateStack`

- Updates a stack as specified in the template. After the call completes successfully, the stack update starts. You can check the status of the stack through the DescribeStacks action.<br>To get a copy of the template for an existing stack, you can use the GetTemplate action.<br>For more information about updating a stack and monitoring the progress of the update, see [Managing Amazon Web Services resources as a single unit with CloudFormation stacks](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stacks.html) in the CloudFormation User Guide.
- HTTP: `POST /` with `Action=UpdateStack`
- CLI: `aws cloudformation update-stack`
- boto3: `update_stack` (client `cloudformation`)
- IAM actions: `cloudformation:SetStackPolicy`, `cloudformation:TagResource`, `cloudformation:UntagResource`, `cloudformation:UpdateStack`, `iam:PassRole`

Request (`UpdateStackInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StackName` | string | yes |  | The name or unique stack ID of the stack to update. |
| `TemplateBody` | string | no | length 1.. | Structure that contains the template body with a minimum length of 1 byte and a maximum length of 51,200 bytes.<br>Conditional: You must specify only one of the following parameters: `TemplateBody`, `TemplateURL`, or set the `UsePreviousTemplate` to `true`. |
| `TemplateURL` | string | no | length 1..5120 | The URL of a file that contains the template body. The URL must point to a template that's located in an Amazon S3 bucket or a Systems Manager document. The location for an Amazon S3 bucket must start with `https://`.<br>Conditional: You must specify only one of the following parameters: `TemplateBody`, `TemplateURL`, or set the `UsePreviousTemplate` to `true`. |
| `UsePreviousTemplate` | boolean | no |  | Reuse the existing template that is associated with the stack that you are updating.<br>When using templates with the `AWS::LanguageExtensions` transform, provide the template instead of using `UsePreviousTemplate` to ensure new parameter values and Systems Manager parameter updates are applied correctly. For more information, see [AWS::LanguageExtensions transform](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/transform-aws-languageextensions.html).<br>Conditional: You must specify only one of the following parameters: `TemplateBody`, `TemplateURL`, or set the `UsePreviousTemplate` to `true`. |
| `StackPolicyDuringUpdateBody` | string | no | length 1..16384 | Structure that contains the temporary overriding stack policy body. You can specify either the `StackPolicyDuringUpdateBody` or the `StackPolicyDuringUpdateURL` parameter, but not both.<br>If you want to update protected resources, specify a temporary overriding stack policy during this update. If you don't specify a stack policy, the current policy that is associated with the stack will be used. |
| `StackPolicyDuringUpdateURL` | string | no | length 1..5120 | Location of a file that contains the temporary overriding stack policy. The URL must point to a policy (max size: 16KB) located in an S3 bucket in the same Region as the stack. The location for an Amazon S3 bucket must start with `https://`. URLs from S3 static websites are not supported.<br>You can specify either the `StackPolicyDuringUpdateBody` or the `StackPolicyDuringUpdateURL` parameter, but not both.<br>If you want to update protected resources, specify a temporary overriding stack policy during this update. If you don't specify a stack policy, the current policy that is associated with the stack will be used. |
| `Parameters` | list<[Parameter](shapes-1.md#parameter)> | no |  | A list of `Parameter` structures that specify input parameters for the stack. For more information, see the [Parameter](https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_Parameter.html) data type. |
| `Capabilities` | list<[Capability](shapes-1.md#capability)> | no |  | In some cases, you must explicitly acknowledge that your stack template contains certain capabilities in order for CloudFormation to update the stack.<br>- `CAPABILITY_IAM` and `CAPABILITY_NAMED_IAM`<br>Some stack templates might include resources that can affect permissions in your Amazon Web Services account, for example, by creating new IAM users. For those stacks, you must explicitly acknowledge this by specifying one of these capabilities.<br>The following IAM resources require you to specify either the `CAPABILITY_IAM` or `CAPABILITY_NAMED_IAM` capability.<br>- If you have IAM resources, you can specify either capability.<br>- If you have IAM resources with custom names, you must specify `CAPABILITY_NAMED_IAM`.<br>- If you don't specify either of these capabilities, CloudFormation returns an `InsufficientCapabilities` error.<br>If your stack template contains these resources, we suggest that you review all permissions associated with them and edit their permissions if necessary.<br>- [AWS::IAM::AccessKey](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-iam-accesskey.html)<br>- [AWS::IAM::Group](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-iam-group.html)<br>- [AWS::IAM::InstanceProfile](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-iam-instanceprofile.html)<br>- [AWS::IAM::ManagedPolicy](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-iam-managedpolicy.html)<br>- [AWS::IAM::Policy](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-iam-policy.html)<br>- [AWS::IAM::Role](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-iam-role.html)<br>- [AWS::IAM::User](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-iam-user.html)<br>- [AWS::IAM::UserToGroupAddition](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-iam-usertogroupaddition.html)<br>For more information, see [Acknowledging IAM resources in CloudFormation templates](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/control-access-with-iam.html#using-iam-capabilities).<br>- `CAPABILITY_AUTO_EXPAND`<br>Some template contain macros. Macros perform custom processing on templates; this can include simple actions like find-and-replace operations, all the way to extensive transformations of entire templates. Because of this, users typically create a change set from the processed template, so that they can review the changes resulting from the macros before actually updating the stack. If your stack template contains one or more macros, and you choose to update a stack directly from the processed template, without first reviewing the resulting changes in a change set, you must acknowledge this capability. This includes the [AWS::Include](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/transform-aws-include.html) and [AWS::Serverless](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/transform-aws-serverless.html) transforms, which are macros hosted by CloudFormation.<br>If you want to update a stack from a stack template that contains macros and nested stacks, you must update the stack directly from the template using this capability.<br>Important:<br>You should only update stacks directly from a stack template that contains macros if you know what processing the macro performs.<br>Each macro relies on an underlying Lambda service function for processing stack templates. Be aware that the Lambda function owner can update the function operation without CloudFormation being notified.<br>For more information, see [Perform custom processing on CloudFormation templates with template macros](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/template-macros.html).<br>Note:<br>Only one of the `Capabilities` and `ResourceType` parameters can be specified. |
| `ResourceTypes` | list<string> | no |  | Specifies which resource types you can work with, such as `AWS::EC2::Instance` or `Custom::MyCustomInstance`.<br>If the list of resource types doesn't include a resource that you're updating, the stack update fails. By default, CloudFormation grants permissions to all resource types. IAM uses this parameter for CloudFormation-specific condition keys in IAM policies. For more information, see [Control CloudFormation access with Identity and Access Management](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/control-access-with-iam.html).<br>Note:<br>Only one of the `Capabilities` and `ResourceType` parameters can be specified. |
| `RoleARN` | string | no | length 20..2048 | The Amazon Resource Name (ARN) of an IAM role that CloudFormation assumes to update the stack. CloudFormation uses the role's credentials to make calls on your behalf. CloudFormation always uses this role for all future operations on the stack. Provided that users have permission to operate on the stack, CloudFormation uses this role even if the users don't have permission to pass it. Ensure that the role grants least privilege.<br>If you don't specify a value, CloudFormation uses the role that was previously associated with the stack. If no role is available, CloudFormation uses a temporary session that is generated from your user credentials. |
| `RollbackConfiguration` | [RollbackConfiguration](shapes-1.md#rollbackconfiguration) | no |  | The rollback triggers for CloudFormation to monitor during stack creation and updating operations, and for the specified monitoring period afterwards. |
| `StackPolicyBody` | string | no | length 1..16384 | Structure that contains a new stack policy body. You can specify either the `StackPolicyBody` or the `StackPolicyURL` parameter, but not both.<br>You might update the stack policy, for example, in order to protect a new resource that you created during a stack update. If you don't specify a stack policy, the current policy that is associated with the stack is unchanged. |
| `StackPolicyURL` | string | no | length 1..5120 | Location of a file that contains the updated stack policy. The URL must point to a policy (max size: 16KB) located in an S3 bucket in the same Region as the stack. The location for an Amazon S3 bucket must start with `https://`. URLs from S3 static websites are not supported.<br>You can specify either the `StackPolicyBody` or the `StackPolicyURL` parameter, but not both.<br>You might update the stack policy, for example, in order to protect a new resource that you created during a stack update. If you don't specify a stack policy, the current policy that is associated with the stack is unchanged. |
| `NotificationARNs` | list<string> | no | length 0..5 | Amazon Simple Notification Service topic Amazon Resource Names (ARNs) that CloudFormation associates with the stack. Specify an empty list to remove all notification topics. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no | length 0..50 | Key-value pairs to associate with this stack. CloudFormation also propagates these tags to supported resources in the stack. You can specify a maximum number of 50 tags.<br>If you don't specify this parameter, CloudFormation doesn't modify the stack's tags. If you specify an empty value, CloudFormation removes all associated tags. |
| `DisableRollback` | boolean | no |  | Preserve the state of previously provisioned resources when an operation fails.<br>Default: `False` |
| `ClientRequestToken` | string | no | length 1..128; pattern `^[a-zA-Z0-9][-a-zA-Z0-9]*$` | A unique identifier for this `UpdateStack` request. Specify this token if you plan to retry requests so that CloudFormation knows that you're not attempting to update a stack with the same name. You might retry `UpdateStack` requests to ensure that CloudFormation successfully received them.<br>All events triggered by a given stack operation are assigned the same client request token, which you can use to track operations. For example, if you execute a `CreateStack` operation with the token `token1`, then all the `StackEvents` generated by that operation will have `ClientRequestToken` set as `token1`.<br>In the console, stack operations display the client request token on the Events tab. Stack operations that are initiated from the console use the token format Console-StackOperation-ID, which helps you easily identify the stack operation . For example, if you create a stack using the console, each stack event would be assigned the same token in the following format: `Console-CreateStack-7f59c3cf-00d2-40c7-b2ff-e75db0987002`. |
| `RetainExceptOnCreate` | boolean | no |  | When set to `true`, newly created resources are deleted when the operation rolls back. This includes newly created resources marked with a deletion policy of `Retain`.<br>Default: `false` |
| `DeploymentConfig` | [DeploymentConfig](shapes-1.md#deploymentconfig) | no |  | The deployment configuration for this stack operation, including the deployment mode. |
| `DisableValidation` | boolean | no |  | Set to `true` to disable pre-deployment validations in changeset or stack operations.<br>Default: `false` |

Response (`UpdateStackOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `StackId` | string |  | Unique identifier of the stack. |
| `OperationId` | string |  | A unique identifier for this update operation that can be used to track the operation's progress and events. |

Errors: [`InsufficientCapabilitiesException`](shapes-1.md#insufficientcapabilitiesexception), [`TokenAlreadyExistsException`](shapes-2.md#tokenalreadyexistsexception)

### `UpdateStackInstances`

- Updates the parameter values for stack instances for the specified accounts, within the specified Amazon Web Services Regions. A stack instance refers to a stack in a specific account and Region.<br>You can only update stack instances in Amazon Web Services Regions and accounts where they already exist; to create additional stack instances, use [CreateStackInstances](https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_CreateStackInstances.html).<br>During StackSet updates, any parameters overridden for a stack instance aren't updated, but retain their overridden value.<br>You can only update the parameter values that are specified in the StackSet. To add or delete a parameter itself, use [UpdateStackSet](https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_UpdateStackSet.html) to update the StackSet template. If you add a parameter to a template, before you can override the parameter value specified in the StackSet you must first use [UpdateStackSet](https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_UpdateStackSet.html) to update all stack instances with the updated template and parameter value specified in the StackSet. Once a stack instance has been updated with the new parameter, you can then override the parameter value using `UpdateStackInstances`.<br>Note:<br>The maximum number of organizational unit (OUs) supported by a `UpdateStackInstances` operation is 50.<br>If you need more than 50, consider the following options:<br>- Batch processing: If you don't want to expose your OU hierarchy, split up the operations into multiple calls with less than 50 OUs each.<br>- Parent OU strategy: If you don't mind exposing the OU hierarchy, target a parent OU that contains all desired child OUs.
- HTTP: `POST /` with `Action=UpdateStackInstances`
- CLI: `aws cloudformation update-stack-instances`
- boto3: `update_stack_instances` (client `cloudformation`)
- IAM actions: `cloudformation:UpdateStackInstances`

Request (`UpdateStackInstancesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StackSetName` | string | yes | pattern `^[a-zA-Z][-a-zA-Z0-9]*(?::[a-zA-Z0-9]{8}-[a-zA-Z0-9]{4}-[a-zA-Z0-9]{4}-[a-zA-Z0-9]{4}-[a-zA-Z0-9]{12})?$` | The name or unique ID of the StackSet associated with the stack instances. |
| `Accounts` | list<string> | no |  | [Self-managed permissions] The account IDs of one or more Amazon Web Services accounts in which you want to update parameter values for stack instances. The overridden parameter values will be applied to all stack instances in the specified accounts and Amazon Web Services Regions.<br>You can specify `Accounts` or `DeploymentTargets`, but not both. |
| `DeploymentTargets` | [DeploymentTargets](shapes-1.md#deploymenttargets) | no |  | [Service-managed permissions] The Organizations accounts in which you want to update parameter values for stack instances. If your update targets OUs, the overridden parameter values only apply to the accounts that are currently in the target OUs and their child OUs. Accounts added to the target OUs and their child OUs in the future won't use the overridden values.<br>You can specify `Accounts` or `DeploymentTargets`, but not both. |
| `Regions` | list<string> | yes |  | The names of one or more Amazon Web Services Regions in which you want to update parameter values for stack instances. The overridden parameter values will be applied to all stack instances in the specified accounts and Amazon Web Services Regions. |
| `ParameterOverrides` | list<[Parameter](shapes-1.md#parameter)> | no |  | A list of input parameters whose values you want to update for the specified stack instances.<br>Any overridden parameter values will be applied to all stack instances in the specified accounts and Amazon Web Services Regions. When specifying parameters and their values, be aware of how CloudFormation sets parameter values during stack instance update operations:<br>- To override the current value for a parameter, include the parameter and specify its value.<br>- To leave an overridden parameter set to its present value, include the parameter and specify `UsePreviousValue` as `true`. (You can't specify both a value and set `UsePreviousValue` to `true`.)<br>- To set an overridden parameter back to the value specified in the StackSet, specify a parameter list but don't include the parameter in the list.<br>- To leave all parameters set to their present values, don't specify this property at all.<br>During StackSet updates, any parameter values overridden for a stack instance aren't updated, but retain their overridden value.<br>You can only override the parameter values that are specified in the StackSet. To add or delete a parameter itself, use `UpdateStackSet` to update the StackSet template. If you add a parameter to a template, before you can override the parameter value specified in the StackSet you must first use [UpdateStackSet](https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_UpdateStackSet.html) to update all stack instances with the updated template and parameter value specified in the StackSet. Once a stack instance has been updated with the new parameter, you can then override the parameter value using `UpdateStackInstances`. |
| `OperationPreferences` | [StackSetOperationPreferences](shapes-2.md#stacksetoperationpreferences) | no |  | Preferences for how CloudFormation performs this StackSet operation. |
| `OperationId` | string | no | length 1..128; pattern `^[a-zA-Z0-9][-a-zA-Z0-9]*$` | The unique identifier for this StackSet operation.<br>The operation ID also functions as an idempotency token, to ensure that CloudFormation performs the StackSet operation only once, even if you retry the request multiple times. You might retry StackSet operation requests to ensure that CloudFormation successfully received them.<br>If you don't specify an operation ID, the SDK generates one automatically. |
| `CallAs` | [CallAs](shapes-1.md#callas) | no |  | [Service-managed permissions] Specifies whether you are acting as an account administrator in the organization's management account or as a delegated administrator in a member account.<br>By default, `SELF` is specified. Use `SELF` for StackSets with self-managed permissions.<br>- If you are signed in to the management account, specify `SELF`.<br>- If you are signed in to a delegated administrator account, specify `DELEGATED_ADMIN`.<br>Your Amazon Web Services account must be registered as a delegated administrator in the management account. For more information, see [Register a delegated administrator](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stacksets-orgs-delegated-admin.html) in the CloudFormation User Guide. |

Response (`UpdateStackInstancesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OperationId` | string | length 1..128; pattern `^[a-zA-Z0-9][-a-zA-Z0-9]*$` | The unique identifier for this StackSet operation. |

Errors: [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`OperationIdAlreadyExistsException`](shapes-1.md#operationidalreadyexistsexception), [`OperationInProgressException`](shapes-1.md#operationinprogressexception), [`StackInstanceNotFoundException`](shapes-2.md#stackinstancenotfoundexception), [`StackSetNotFoundException`](shapes-2.md#stacksetnotfoundexception), [`StaleRequestException`](shapes-2.md#stalerequestexception)

### `UpdateStackSet`

- Updates the StackSet and associated stack instances in the specified accounts and Amazon Web Services Regions.<br>Even if the StackSet operation created by updating the StackSet fails (completely or partially, below or above a specified failure tolerance), the StackSet is updated with your changes. Subsequent CreateStackInstances calls on the specified StackSet use the updated StackSet.<br>Note:<br>The maximum number of organizational unit (OUs) supported by a `UpdateStackSet` operation is 50.<br>If you need more than 50, consider the following options:<br>- Batch processing: If you don't want to expose your OU hierarchy, split up the operations into multiple calls with less than 50 OUs each.<br>- Parent OU strategy: If you don't mind exposing the OU hierarchy, target a parent OU that contains all desired child OUs.
- HTTP: `POST /` with `Action=UpdateStackSet`
- CLI: `aws cloudformation update-stack-set`
- boto3: `update_stack_set` (client `cloudformation`)
- IAM actions: `cloudformation:TagResource`, `cloudformation:UntagResource`, `cloudformation:UpdateStackSet`, `iam:PassRole`

Request (`UpdateStackSetInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StackSetName` | string | yes |  | The name or unique ID of the StackSet that you want to update. |
| `Description` | string | no | length 1..1024 | A brief description of updates that you are making. |
| `TemplateBody` | string | no | length 1.. | The structure that contains the template body, with a minimum length of 1 byte and a maximum length of 51,200 bytes.<br>Conditional: You must specify only one of the following parameters: `TemplateBody` or `TemplateURL`—or set `UsePreviousTemplate` to true. |
| `TemplateURL` | string | no | length 1..5120 | The URL of a file that contains the template body. The URL must point to a template (maximum size: 1 MB) that is located in an Amazon S3 bucket or a Systems Manager document. The location for an Amazon S3 bucket must start with `https://`. S3 static website URLs are not supported.<br>Conditional: You must specify only one of the following parameters: `TemplateBody` or `TemplateURL`—or set `UsePreviousTemplate` to true. |
| `UsePreviousTemplate` | boolean | no |  | Use the existing template that's associated with the StackSet that you're updating.<br>Conditional: You must specify only one of the following parameters: `TemplateBody` or `TemplateURL`—or set `UsePreviousTemplate` to true. |
| `Parameters` | list<[Parameter](shapes-1.md#parameter)> | no |  | A list of input parameters for the StackSet template. |
| `Capabilities` | list<[Capability](shapes-1.md#capability)> | no |  | In some cases, you must explicitly acknowledge that your stack template contains certain capabilities in order for CloudFormation to update the StackSet and its associated stack instances.<br>- `CAPABILITY_IAM` and `CAPABILITY_NAMED_IAM`<br>Some stack templates might include resources that can affect permissions in your Amazon Web Services account, for example, by creating new IAM users. For those stacks sets, you must explicitly acknowledge this by specifying one of these capabilities.<br>The following IAM resources require you to specify either the `CAPABILITY_IAM` or `CAPABILITY_NAMED_IAM` capability.<br>- If you have IAM resources, you can specify either capability.<br>- If you have IAM resources with custom names, you must specify `CAPABILITY_NAMED_IAM`.<br>- If you don't specify either of these capabilities, CloudFormation returns an `InsufficientCapabilities` error.<br>If your stack template contains these resources, we recommend that you review all permissions associated with them and edit their permissions if necessary.<br>- [AWS::IAM::AccessKey](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-iam-accesskey.html)<br>- [AWS::IAM::Group](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-iam-group.html)<br>- [AWS::IAM::InstanceProfile](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-iam-instanceprofile.html)<br>- [AWS::IAM::Policy](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-iam-policy.html)<br>- [AWS::IAM::Role](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-iam-role.html)<br>- [AWS::IAM::User](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-iam-user.html)<br>- [AWS::IAM::UserToGroupAddition](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-iam-usertogroupaddition.html)<br>For more information, see [Acknowledging IAM resources in CloudFormation templates](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/control-access-with-iam.html#using-iam-capabilities).<br>- `CAPABILITY_AUTO_EXPAND`<br>Some templates reference macros. If your StackSet template references one or more macros, you must update the StackSet directly from the processed template, without first reviewing the resulting changes in a change set. To update the StackSet directly, you must acknowledge this capability. For more information, see [Perform custom processing on CloudFormation templates with template macros](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/template-macros.html).<br>Important:<br>With service-managed permissions, CloudFormation can process macros, nested stacks, and transforms in your StackSet template only when you provide a custom execution role template. (Macros include the [AWS::Include](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/transform-aws-include.html) and [AWS::Serverless](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/transform-aws-serverless.html) transforms, which are macros hosted by CloudFormation.) The default service-managed execution role can't provision them: if you reference a macro in your template, the StackSet operation fails even when you specify this capability.<br>To use macros, nested stacks, or transforms with service-managed permissions, specify a custom execution role template in `ExecutionRoleTemplateBody` or `ExecutionRoleTemplateUrl`, and specify both `CAPABILITY_NAMED_IAM` and `CAPABILITY_AUTO_EXPAND`. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no | length 0..50 | The key-value pairs to associate with this StackSet and the stacks created from it. CloudFormation also propagates these tags to supported resources that are created in the stacks. You can specify a maximum number of 50 tags.<br>If you specify tags for this parameter, those tags replace any list of tags that are currently associated with this StackSet. This means:<br>- If you don't specify this parameter, CloudFormation doesn't modify the stack's tags.<br>- If you specify any tags using this parameter, you must specify all the tags that you want associated with this StackSet, even tags you've specified before (for example, when creating the StackSet or during a previous update of the StackSet.). Any tags that you don't include in the updated list of tags are removed from the StackSet, and therefore from the stacks and resources as well.<br>- If you specify an empty value, CloudFormation removes all currently associated tags.<br>If you specify new tags as part of an `UpdateStackSet` action, CloudFormation checks to see if you have the required IAM permission to tag resources. If you omit tags that are currently associated with the StackSet from the list of tags you specify, CloudFormation assumes that you want to remove those tags from the StackSet, and checks to see if you have permission to untag resources. If you don't have the necessary permission(s), the entire `UpdateStackSet` action fails with an `access denied` error, and the StackSet is not updated. |
| `OperationPreferences` | [StackSetOperationPreferences](shapes-2.md#stacksetoperationpreferences) | no |  | Preferences for how CloudFormation performs this StackSet operation. |
| `AdministrationRoleARN` | string | no | length 20..2048 | [Self-managed permissions] The Amazon Resource Name (ARN) of the IAM role to use to update this StackSet.<br>Specify an IAM role only if you are using customized administrator roles to control which users or groups can manage specific StackSets within the same administrator account. For more information, see [Grant self-managed permissions](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stacksets-prereqs-self-managed.html) in the CloudFormation User Guide.<br>If you specified a customized administrator role when you created the StackSet, you must specify a customized administrator role, even if it is the same customized administrator role used with this StackSet previously. |
| `ExecutionRoleName` | string | no | length 1..64; pattern `^[a-zA-Z_0-9+=,.@-]+$` | The name of the IAM execution role that CloudFormation uses for StackSet operations in your target accounts.<br>[Self-managed permissions] The name of the IAM execution role to use to update the stack set. If you do not specify an execution role, CloudFormation uses the `AWSCloudFormationStackSetExecutionRole` role for the StackSet operation. Specify an IAM role only if you are using customized execution roles to control which stack resources users and groups can include in their StackSets.<br>If you specify a customized execution role, CloudFormation uses that role to update the stack. If you do not specify a customized execution role, CloudFormation performs the update using the role previously associated with the StackSet, so long as you have permissions to perform operations on the StackSet.<br>[Service-managed permissions] Set this name when you use custom execution roles. The role that your custom execution role template provisions in your target accounts must have this same name, and the name must begin with `stacksets-exec-custom-`. You don't need to specify this parameter if an execution role name is already configured for the StackSet and you aren't changing it. |
| `DeploymentTargets` | [DeploymentTargets](shapes-1.md#deploymenttargets) | no |  | [Service-managed permissions] The Organizations accounts in which to update associated stack instances.<br>To update all the stack instances associated with this StackSet, do not specify `DeploymentTargets` or `Regions`.<br>If the StackSet update includes changes to the template (that is, if `TemplateBody` or `TemplateURL` is specified), or the `Parameters`, CloudFormation marks all stack instances with a status of `OUTDATED` prior to updating the stack instances in the specified accounts and Amazon Web Services Regions. If the StackSet update doesn't include changes to the template or parameters, CloudFormation updates the stack instances in the specified accounts and Regions, while leaving all other stack instances with their existing stack instance status. |
| `PermissionModel` | [PermissionModels](shapes-1.md#permissionmodels) | no |  | Describes how the IAM roles required for StackSet operations are created. You cannot modify `PermissionModel` if there are stack instances associated with your stack set.<br>- With `self-managed` permissions, you must create the administrator and execution roles required to deploy to target accounts. For more information, see [Grant self-managed permissions](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stacksets-prereqs-self-managed.html).<br>- With `service-managed` permissions, StackSets automatically creates the IAM roles required to deploy to accounts managed by Organizations. For more information, see [Activate trusted access for StackSets with Organizations](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stacksets-orgs-activate-trusted-access.html). |
| `AutoDeployment` | [AutoDeployment](shapes-1.md#autodeployment) | no |  | [Service-managed permissions] Describes whether StackSets automatically deploys to Organizations accounts that are added to a target organization or organizational unit (OU). For more information, see [Enable or disable automatic deployments for StackSets in Organizations](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stacksets-orgs-manage-auto-deployment.html) in the CloudFormation User Guide.<br>If you specify `AutoDeployment`, don't specify `DeploymentTargets` or `Regions`. |
| `OperationId` | string | no | length 1..128; pattern `^[a-zA-Z0-9][-a-zA-Z0-9]*$` | The unique ID for this StackSet operation.<br>The operation ID also functions as an idempotency token, to ensure that CloudFormation performs the StackSet operation only once, even if you retry the request multiple times. You might retry StackSet operation requests to ensure that CloudFormation successfully received them.<br>If you don't specify an operation ID, CloudFormation generates one automatically.<br>Repeating this StackSet operation with a new operation ID retries all stack instances whose status is `OUTDATED`. |
| `Accounts` | list<string> | no |  | [Self-managed permissions] The accounts in which to update associated stack instances. If you specify accounts, you must also specify the Amazon Web Services Regions in which to update StackSet instances.<br>To update all the stack instances associated with this StackSet, don't specify the `Accounts` or `Regions` properties.<br>If the StackSet update includes changes to the template (that is, if the `TemplateBody` or `TemplateURL` properties are specified), or the `Parameters` property, CloudFormation marks all stack instances with a status of `OUTDATED` prior to updating the stack instances in the specified accounts and Amazon Web Services Regions. If the StackSet update does not include changes to the template or parameters, CloudFormation updates the stack instances in the specified accounts and Amazon Web Services Regions, while leaving all other stack instances with their existing stack instance status. |
| `Regions` | list<string> | no |  | The Amazon Web Services Regions in which to update associated stack instances. If you specify Regions, you must also specify accounts in which to update StackSet instances.<br>To update all the stack instances associated with this StackSet, do not specify the `Accounts` or `Regions` properties.<br>If the StackSet update includes changes to the template (that is, if the `TemplateBody` or `TemplateURL` properties are specified), or the `Parameters` property, CloudFormation marks all stack instances with a status of `OUTDATED` prior to updating the stack instances in the specified accounts and Regions. If the StackSet update does not include changes to the template or parameters, CloudFormation updates the stack instances in the specified accounts and Regions, while leaving all other stack instances with their existing stack instance status. |
| `CallAs` | [CallAs](shapes-1.md#callas) | no |  | [Service-managed permissions] Specifies whether you are acting as an account administrator in the organization's management account or as a delegated administrator in a member account.<br>By default, `SELF` is specified. Use `SELF` for StackSets with self-managed permissions.<br>- If you are signed in to the management account, specify `SELF`.<br>- If you are signed in to a delegated administrator account, specify `DELEGATED_ADMIN`.<br>Your Amazon Web Services account must be registered as a delegated administrator in the management account. For more information, see [Register a delegated administrator](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stacksets-orgs-delegated-admin.html) in the CloudFormation User Guide. |
| `ManagedExecution` | [ManagedExecution](shapes-1.md#managedexecution) | no |  | Describes whether CloudFormation performs non-conflicting operations concurrently and queues conflicting operations. |
| `ExecutionRoleTemplateBody` | string | no | length 1.. | The body of the template that creates or updates a custom execution role in target accounts. This parameter applies only when the permissions model is `SERVICE_MANAGED`.<br>Conditional: Specify either `ExecutionRoleTemplateBody` or `ExecutionRoleTemplateUrl`, but not both. If you don't specify either, CloudFormation uses the default service-managed execution role in target accounts. |
| `ExecutionRoleTemplateUrl` | string | no | length 1..5120 | The URL of an Amazon S3 object that contains the template that creates or updates a custom execution role in target accounts. This parameter applies only when the permissions model is `SERVICE_MANAGED`.<br>Conditional: Specify either `ExecutionRoleTemplateBody` or `ExecutionRoleTemplateUrl`, but not both. If you don't specify either, CloudFormation uses the default service-managed execution role in target accounts. |
| `UseAdminExecutionRole` | boolean | no |  | Specifies whether CloudFormation uses the default service-managed execution role instead of a custom execution role in target accounts. If you set this to `true`, CloudFormation ignores any custom execution role template specified in `ExecutionRoleTemplateBody` or `ExecutionRoleTemplateUrl`. |
| `StackSetOutputBucket` | string | no |  | The name of the Amazon S3 bucket that stores the execution role stack template body. CloudFormation uses this bucket only when you specify a custom execution role template. |

Response (`UpdateStackSetOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OperationId` | string | length 1..128; pattern `^[a-zA-Z0-9][-a-zA-Z0-9]*$` | The unique ID for this StackSet operation. |

Errors: [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`OperationIdAlreadyExistsException`](shapes-1.md#operationidalreadyexistsexception), [`OperationInProgressException`](shapes-1.md#operationinprogressexception), [`StackInstanceNotFoundException`](shapes-2.md#stackinstancenotfoundexception), [`StackSetNotFoundException`](shapes-2.md#stacksetnotfoundexception), [`StaleRequestException`](shapes-2.md#stalerequestexception)

### `UpdateTerminationProtection`

- Updates termination protection for the specified stack. If a user attempts to delete a stack with termination protection enabled, the operation fails and the stack remains unchanged. For more information, see [Protect a CloudFormation stack from being deleted](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-protect-stacks.html) in the CloudFormation User Guide.<br>For [nested stacks](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-nested-stacks.html), termination protection is set on the root stack and can't be changed directly on the nested stack.
- HTTP: `POST /` with `Action=UpdateTerminationProtection`
- CLI: `aws cloudformation update-termination-protection`
- boto3: `update_termination_protection` (client `cloudformation`)
- IAM actions: `cloudformation:UpdateTerminationProtection`

Request (`UpdateTerminationProtectionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EnableTerminationProtection` | boolean | yes |  | Whether to enable termination protection on the specified stack. |
| `StackName` | string | yes | length 1..; pattern `^([a-zA-Z][-a-zA-Z0-9]*)\|(arn:\b(aws\|aws-us-gov\|aws-cn)\b:[-a-zA-Z0-9:/._+]*)$` | The name or unique ID of the stack for which you want to set termination protection. |

Response (`UpdateTerminationProtectionOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `StackId` | string |  | The unique ID of the stack. |

### `ValidateTemplate`

- Validates a specified template. CloudFormation first checks if the template is valid JSON. If it isn't, CloudFormation checks if the template is valid YAML. If both these checks fail, CloudFormation returns a template validation error.
- HTTP: `POST /` with `Action=ValidateTemplate`
- CLI: `aws cloudformation validate-template`
- boto3: `validate_template` (client `cloudformation`)
- IAM actions: `cloudformation:ValidateTemplate`

Request (`ValidateTemplateInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TemplateBody` | string | no | length 1.. | Structure that contains the template body with a minimum length of 1 byte and a maximum length of 51,200 bytes.<br>Conditional: You must pass `TemplateURL` or `TemplateBody`. If both are passed, only `TemplateBody` is used. |
| `TemplateURL` | string | no | length 1..5120 | The URL of a file that contains the template body. The URL must point to a template (max size: 1 MB) that is located in an Amazon S3 bucket or a Systems Manager document. The location for an Amazon S3 bucket must start with `https://`.<br>Conditional: You must pass `TemplateURL` or `TemplateBody`. If both are passed, only `TemplateBody` is used. |

Response (`ValidateTemplateOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Parameters` | list<[TemplateParameter](shapes-2.md#templateparameter)> |  | A list of `TemplateParameter` structures. |
| `Description` | string | length 1..1024 | The description found within the template. |
| `Capabilities` | list<[Capability](shapes-1.md#capability)> |  | The capabilities found within the template. If your template contains IAM resources, you must specify the CAPABILITY_IAM or CAPABILITY_NAMED_IAM value for this parameter when you use the CreateStack or UpdateStack actions with your template; otherwise, those actions return an InsufficientCapabilities error.<br>For more information, see [Acknowledging IAM resources in CloudFormation templates](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/control-access-with-iam.html#using-iam-capabilities). |
| `CapabilitiesReason` | string |  | The list of resources that generated the values in the `Capabilities` response element. |
| `DeclaredTransforms` | list<string> |  | A list of the transforms that are declared in the template. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/cloudformation/service/2010-05-15/cloudformation-2010-05-15.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Mentions deprecation: input members of the operation `PutTypePolicy`: the model description of `TypeName` says "The name of the private resource type to share, for example MyOrg::Storage::Bucket. The resource type must be registered in the management account in the current Region and must not be deprecated." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_cloudcontrol.html, https://docs.aws.amazon.com/service-authorization/latest/reference/list_cloudformation.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation. "Also named in the description" lists permissions that the operation's own description names but the reference does not map to it.
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/cloudformation/2010-05-15/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Corrected from the official docs: the model documentation of `ListStackResourcesInput` says "The input for the ListStackResource action."; the operation is `ListStackResources`; the model has no operation `ListStackResource`, and the API Reference page repeats the model text. The AWS CloudFormation API Reference (ListStackResources) (https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_ListStackResources.html, retrieved 2026-12-02) states "Returns descriptions of all resources of the specified stack.". The table keeps the model text.
- Corrected from the official docs: the model documentation of `ListStackSetOperationResultsOutput.NextToken` says "call ListOperationResults again"; the operation that returns this token is `ListStackSetOperationResults`; the model has no operation `ListOperationResults`, and the API Reference page repeats the model text. The AWS CloudFormation API Reference (ListStackSetOperationResults) (https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_ListStackSetOperationResults.html, retrieved 2026-12-02) states "Returns summary information about the results of a StackSet operation.". The table keeps the model text.
- Corrected from the official docs: the model documentation of `ListStackSetOperationsOutput.NextToken` says "call ListOperationResults again"; the operation that returns this token is `ListStackSetOperations`; the model has no operation `ListOperationResults`, and the API Reference page repeats the model text. The AWS CloudFormation API Reference (ListStackSetOperations) (https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_ListStackSetOperations.html, retrieved 2026-12-02) states "Returns summary information about operations performed on a StackSet.". The table keeps the model text.
- Corrected from the official docs: the model documentation of `ListTypeRegistrationsInput.Type` says "You must specify either TypeName and Type, or Arn."; `ListTypeRegistrationsInput` has no member `Arn`; the request member that carries the extension ARN is `TypeArn`, and the API Reference page repeats the model text under `Type`, `TypeName` and `TypeArn`. The AWS CloudFormation API Reference (ListTypeRegistrations, `TypeArn`) (https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_ListTypeRegistrations.html, retrieved 2026-12-17) states "The Amazon Resource Name (ARN) of the extension.". The table shows the corrected text "The kind of extension.<br>Conditional: You must specify either `TypeName` and `Type`, or `TypeArn`." instead of the model text.
- Corrected from the official docs: the model documentation of `ListTypeRegistrationsInput.TypeName` says "You must specify either TypeName and Type, or Arn."; `ListTypeRegistrationsInput` has no member `Arn`; the request member that carries the extension ARN is `TypeArn`, and the API Reference page repeats the model text under `Type`, `TypeName` and `TypeArn`. The AWS CloudFormation API Reference (ListTypeRegistrations, `TypeArn`) (https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_ListTypeRegistrations.html, retrieved 2026-12-17) states "The Amazon Resource Name (ARN) of the extension.". The table shows the corrected text "The name of the extension.<br>Conditional: You must specify either `TypeName` and `Type`, or `TypeArn`." instead of the model text.
- Corrected from the official docs: the model documentation of `ListTypeRegistrationsInput.TypeArn` says "You must specify either TypeName and Type, or Arn."; `ListTypeRegistrationsInput` has no member `Arn`; the request member that carries the extension ARN is `TypeArn`, and the API Reference page repeats the model text under `Type`, `TypeName` and `TypeArn`. The AWS CloudFormation API Reference (ListTypeRegistrations, `TypeArn`) (https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_ListTypeRegistrations.html, retrieved 2026-12-17) states "The Amazon Resource Name (ARN) of the extension.". The table shows the corrected text "The Amazon Resource Name (ARN) of the extension.<br>Conditional: You must specify either `TypeName` and `Type`, or `TypeArn`." instead of the model text.
- Corrected from the official docs: the model documentation of `SetTypeConfigurationInput.TypeName` says "You must specify ConfigurationArn, or Type and TypeName."; `ConfigurationArn` is listed on the API Reference page only under "Response Elements" ("The following element is returned by the service."), so it cannot be specified in the request; the request member that identifies the extension by ARN is `TypeArn`, and the API Reference page repeats the model text under `Type`, `TypeName` and the `ConfigurationArn` response element. The AWS CloudFormation API Reference (SetTypeConfiguration, `TypeArn`) (https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_SetTypeConfiguration.html, retrieved 2026-12-17) states "The Amazon Resource Name (ARN) for the extension in this account and Region.". The table shows the corrected text "The name of the extension.<br>Conditional: You must specify `TypeArn`, or `Type` and `TypeName`." instead of the model text.
- Corrected from the official docs: the model documentation of `SetTypeConfigurationInput.Type` says "You must specify ConfigurationArn, or Type and TypeName."; `ConfigurationArn` is listed on the API Reference page only under "Response Elements" ("The following element is returned by the service."), so it cannot be specified in the request; the request member that identifies the extension by ARN is `TypeArn`, and the API Reference page repeats the model text under `Type`, `TypeName` and the `ConfigurationArn` response element. The AWS CloudFormation API Reference (SetTypeConfiguration, `TypeArn`) (https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_SetTypeConfiguration.html, retrieved 2026-12-17) states "The Amazon Resource Name (ARN) for the extension in this account and Region.". The table shows the corrected text "The type of extension.<br>Conditional: You must specify `TypeArn`, or `Type` and `TypeName`." instead of the model text.
- Source inconsistency: the model documentation of `SetTypeConfigurationOutput.ConfigurationArn` says "You must specify ConfigurationArn, or Type and TypeName."; the AWS CloudFormation API Reference (SetTypeConfiguration, Response Elements) (https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_SetTypeConfiguration.html, retrieved 2026-12-17) states "The following element is returned by the service."; that condition is the one of the request members `Type` and `TypeName`; `ConfigurationArn` is a response element and cannot be specified in the request, where the member that identifies the extension by ARN is `TypeArn`. The table keeps the model text.
- Corrected from the official docs: the model documentation of `UpdateStackInput.Capabilities` says "Only one of the Capabilities and ResourceType parameters can be specified."; the model has no member `ResourceType`; the parameter of `UpdateStackInput` is `ResourceTypes`. The AWS CloudFormation API Reference (UpdateStack, request parameter `ResourceTypes`) (https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_UpdateStack.html, retrieved 2026-12-17) states "Specifies which resource types you can work with, such as `AWS::EC2::Instance` or `Custom::MyCustomInstance`.". The table keeps the model text.
- 2 official example(s) of the operations on this page are not shown: the secret-pattern gate matched a value that is neither one of the documented AWS example credentials on its allowlist nor a value containing the uppercase placeholder marker `EXAMPLE`.
- Source: https://docs.aws.amazon.com/cli/latest/reference/cloudformation/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
