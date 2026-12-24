---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_lambda.html
---

# AWS Lambda IAM actions, resources and condition keys (`lambda`)

## Signature / Usage

Use `lambda:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `lambda` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-security.html (lines 29-38 of its Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-security.md, retrieved 2026-12-24, verbatim: a policy example from the service's own documentation):

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": "lambda:PassCapacityProvider",
      "Resource": "arn:aws:lambda:*:*:capacity-provider:trusted-workloads-*"
    }
  ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `lambda:AddLayerVersionPermission` | Grants permission to add permissions to the resource-based policy of a version of an AWS Lambda layer | Permissions management, Write | layerVersion\* | `aws:ResourceTag/${TagKey}` |
| `lambda:AddPermission` | Grants permission to give an AWS service or another account permission to use an AWS Lambda function | Permissions management, Write | function\* | `aws:ResourceTag/${TagKey}`, `lambda:FunctionUrlAuthType`, `lambda:Principal` |
| `lambda:CancelDurableExecutionJob` | Grants permission to cancel an in-progress job for an AWS Lambda durable function | Write | function\* | `aws:ResourceTag/${TagKey}` |
| `lambda:CheckpointDurableExecution` | Grants permission to save the progress of an AWS Lambda durable execution | Write | durable execution\* | `aws:ResourceTag/${TagKey}` |
| `lambda:CreateAlias` | Grants permission to create an alias for a Lambda function version | Write | function\* | `aws:ResourceTag/${TagKey}` |
| `lambda:CreateCapacityProvider` | Grants permission to create an AWS Lambda capacity provider | Write | capacityProvider\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `lambda:SecurityGroupIds`, `lambda:SubnetIds` |
| `lambda:CreateCodeSigningConfig` | Grants permission to create an AWS Lambda code signing config | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `lambda:CreateEventSourceMapping` | Grants permission to create a mapping between an event source and an AWS Lambda function | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys`, `lambda:FunctionArn` |
| `lambda:CreateFunction` | Grants permission to create an AWS Lambda function | Write | function\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `lambda:CodeSigningConfigArn`, `lambda:Layer`, `lambda:SecurityGroupIds`, `lambda:SubnetIds`, `lambda:VpcIds` |
| `lambda:CreateFunctionUrlConfig` | Grants permission to create a function url configuration for a Lambda function | Write | function\* | `aws:ResourceTag/${TagKey}`, `lambda:FunctionArn`, `lambda:FunctionUrlAuthType` |
| `lambda:CreateLayer` | Grants permission to create an AWS Lambda layer | Write | layer\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `lambda:CreateMicrovmAuthToken` | Grants permission to create an auth token for an AWS Lambda MicroVM | Write | microvmImage\* | `aws:ResourceTag/${TagKey}` |
| `lambda:CreateMicrovmImage` | Grants permission to create an AWS Lambda MicroVM image | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `lambda:CreateMicrovmShellAuthToken` | Grants permission to create a shell auth token for an AWS Lambda MicroVM | Write | microvmImage\* | `aws:ResourceTag/${TagKey}` |
| `lambda:CreateNetworkConnector` | Grants permission to create an AWS Lambda network connector | Write | networkConnector\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `lambda:SecurityGroupIds`, `lambda:SubnetIds` |
| `lambda:CreateRuntime` | Grants permission to create an AWS Lambda customer-managed runtime | Write | runtime\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `lambda:CreateRuntimeAlias` | Grants permission to create an AWS Lambda customer-managed runtime alias | Write | runtimeAlias\* | `aws:ResourceTag/${TagKey}` |
| `lambda:CreateRuntimeVersion` | Grants permission to create an AWS Lambda customer-managed runtime version | Write | runtimeVersion\* | `aws:ResourceTag/${TagKey}` |
| `lambda:CreateWebFunction` | Grants permission to create a Lambda web function | Write | webFunction\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `lambda:Request/WebFunctionAuthType` |
| `lambda:CreateWebFunctionEndpoint` | Grants permission to create an endpoint for a Lambda web function | Write | webFunction\* | `aws:ResourceTag/${TagKey}`, `lambda:Request/WebFunctionAuthType` |
| `lambda:CreateWebFunctionRevision` | Grants permission to create a revision for a Lambda web function | Write | webFunction\* | `aws:ResourceTag/${TagKey}` |
| `lambda:DeleteAlias` | Grants permission to delete an AWS Lambda function alias | Write | function\* | `aws:ResourceTag/${TagKey}` |
| `lambda:DeleteCapacityProvider` | Grants permission to delete an AWS Lambda capacity provider | Write | capacityProvider\* | `aws:ResourceTag/${TagKey}` |
| `lambda:DeleteCodeSigningConfig` | Grants permission to delete an AWS Lambda code signing config | Write | code signing config\* | `aws:ResourceTag/${TagKey}` |
| `lambda:DeleteDurableExecution` | Grants permission to delete an AWS Lambda durable execution | Write | durable execution\* | `aws:ResourceTag/${TagKey}` |
| `lambda:DeleteEventSourceMapping` | Grants permission to delete an AWS Lambda event source mapping | Write | eventSourceMapping\* | `aws:ResourceTag/${TagKey}`, `lambda:FunctionArn` |
| `lambda:DeleteFunction` | Grants permission to delete an AWS Lambda function | Write | function\* | `aws:ResourceTag/${TagKey}` |
| `lambda:DeleteFunctionCodeSigningConfig` | Grants permission to detach a code signing config from an AWS Lambda function | Write | function\* | `aws:ResourceTag/${TagKey}` |
| `lambda:DeleteFunctionConcurrency` | Grants permission to remove a concurrent execution limit from an AWS Lambda function | Write | function\* | `aws:ResourceTag/${TagKey}` |
| `lambda:DeleteFunctionEventInvokeConfig` | Grants permission to delete the configuration for asynchronous invocation for an AWS Lambda function, version, or alias | Write | function\* | `aws:ResourceTag/${TagKey}` |
| `lambda:DeleteFunctionUrlConfig` | Grants permission to delete function url configuration for a Lambda function | Write | function\* | `aws:ResourceTag/${TagKey}`, `lambda:FunctionArn`, `lambda:FunctionUrlAuthType` |
| `lambda:DeleteLayer` | Grants permission to delete an AWS Lambda layer and all of its versions | Write | layer\* | `aws:ResourceTag/${TagKey}` |
| `lambda:DeleteLayerVersion` | Grants permission to delete a version of an AWS Lambda layer | Write | layerVersion\* | `aws:ResourceTag/${TagKey}` |
| `lambda:DeleteMicrovmImage` | Grants permission to delete an AWS Lambda MicroVM image | Write | microvmImage\* | `aws:ResourceTag/${TagKey}` |
| `lambda:DeleteMicrovmImageVersion` | Grants permission to delete a version of an AWS Lambda MicroVM image | Write | microvmImage\* | `aws:ResourceTag/${TagKey}` |
| `lambda:DeleteNetworkConnector` | Grants permission to delete an AWS Lambda network connector | Write | networkConnector\* | `aws:ResourceTag/${TagKey}` |
| `lambda:DeleteProvisionedConcurrencyConfig` | Grants permission to delete the provisioned concurrency configuration for an AWS Lambda function | Write | function alias, function version | `aws:ResourceTag/${TagKey}` |
| `lambda:DeleteResourcePolicy` | Grants permission to detach a policy from an AWS Lambda resource, additionally requiring lambda:RemovePermission only for a function resource | Permissions management, Write | function, runtime, webFunction | `aws:ResourceTag/${TagKey}` |
| `lambda:DeleteRuntime` | Grants permission to delete an AWS Lambda customer-managed runtime | Write | runtime\* | `aws:ResourceTag/${TagKey}` |
| `lambda:DeleteRuntimeAlias` | Grants permission to delete an AWS Lambda customer-managed runtime alias | Write | runtimeAlias\* | `aws:ResourceTag/${TagKey}` |
| `lambda:DeleteRuntimeVersion` | Grants permission to delete an AWS Lambda customer-managed runtime version | Write | runtimeVersion\* | `aws:ResourceTag/${TagKey}` |
| `lambda:DeleteWebFunction` | Grants permission to delete a Lambda web function | Write | webFunction\* | `aws:ResourceTag/${TagKey}` |
| `lambda:DeleteWebFunctionEndpoint` | Grants permission to delete an endpoint for a Lambda web function | Write | webFunctionEndpoint\* | `aws:ResourceTag/${TagKey}`, `lambda:Resource/WebFunctionAuthType` |
| `lambda:DeleteWebFunctionRevision` | Grants permission to delete a revision for a Lambda web function | Write | webFunctionRevision\* | `aws:ResourceTag/${TagKey}` |
| `lambda:GetAccountSettings` | Grants permission to view details about an account's limits and usage in an AWS Region | Read | not listed | not listed |
| `lambda:GetAlias` | Grants permission to view details about an AWS Lambda function alias | Read | function\* | `aws:ResourceTag/${TagKey}` |
| `lambda:GetCapacityProvider` | Grants permission to view details about an AWS Lambda capacity provider | Read | capacityProvider\* | `aws:ResourceTag/${TagKey}` |
| `lambda:GetCodeSigningConfig` | Grants permission to view details about an AWS Lambda code signing config | Read | code signing config\* | `aws:ResourceTag/${TagKey}` |
| `lambda:GetDurableExecution` | Grants permission to view details of an AWS Lambda durable execution | Read | durable execution\* | `aws:ResourceTag/${TagKey}` |
| `lambda:GetDurableExecutionHistory` | Grants permission to view execution history of an AWS Lambda durable execution | Read | durable execution\* | `aws:ResourceTag/${TagKey}` |
| `lambda:GetDurableExecutionJob` | Grants permission to get details of a job for an AWS Lambda durable function | Read | function\* | `aws:ResourceTag/${TagKey}` |
| `lambda:GetDurableExecutionState` | Grants permission to view current state of an AWS Lambda durable execution | Read | durable execution\* | `aws:ResourceTag/${TagKey}` |
| `lambda:GetEventSourceMapping` | Grants permission to view details about an AWS Lambda event source mapping | Read | eventSourceMapping\* | `aws:ResourceTag/${TagKey}`, `lambda:FunctionArn` |
| `lambda:GetFunction` | Grants permission to view details about an AWS Lambda function | Read | function\* | `aws:ResourceTag/${TagKey}` |
| `lambda:GetFunctionCodeSigningConfig` | Grants permission to view the code signing config arn attached to an AWS Lambda function | Read | function\* | `aws:ResourceTag/${TagKey}` |
| `lambda:GetFunctionConcurrency` | Grants permission to view details about the reserved concurrency configuration for a function | Read | function\* | `aws:ResourceTag/${TagKey}` |
| `lambda:GetFunctionConfiguration` | Grants permission to view details about the version-specific settings of an AWS Lambda function or version | Read | function\* | `aws:ResourceTag/${TagKey}` |
| `lambda:GetFunctionEventInvokeConfig` | Grants permission to view the configuration for asynchronous invocation for a function, version, or alias | Read | function\* | `aws:ResourceTag/${TagKey}` |
| `lambda:GetFunctionRecursionConfig` | Grants permission to view the recursion configuration of an AWS Lambda function | Read | function\* | `aws:ResourceTag/${TagKey}` |
| `lambda:GetFunctionScalingConfig` | Grants permission to view the scaling configuration of an AWS Lambda function running on a capacity provider | Read | function\* | `aws:ResourceTag/${TagKey}` |
| `lambda:GetFunctionUrlConfig` | Grants permission to read function url configuration for a Lambda function | Read | function\* | `aws:ResourceTag/${TagKey}`, `lambda:FunctionArn`, `lambda:FunctionUrlAuthType` |
| `lambda:GetLayer` | Grants permission to view details about an AWS Lambda layer | Read | layer\* | `aws:ResourceTag/${TagKey}` |
| `lambda:GetLayerVersion` | Grants permission to view details about a version of an AWS Lambda layer. Note this action also supports GetLayerVersionByArn API | Read | layerVersion\* | `aws:ResourceTag/${TagKey}` |
| `lambda:GetLayerVersionPolicy` | Grants permission to view the resource-based policy for a version of an AWS Lambda layer | Read | layerVersion\* | `aws:ResourceTag/${TagKey}` |
| `lambda:GetMicrovm` | Grants permission to view information about an AWS Lambda MicroVM | Read | microvmImage\* | `aws:ResourceTag/${TagKey}` |
| `lambda:GetMicrovmImage` | Grants permission to view information about an AWS Lambda MicroVM image | Read | microvmImage\* | `aws:ResourceTag/${TagKey}` |
| `lambda:GetMicrovmImageBuild` | Grants permission to view information about a build of an AWS Lambda MicroVM image version | Read | microvmImage\* | `aws:ResourceTag/${TagKey}` |
| `lambda:GetMicrovmImageVersion` | Grants permission to view information about a version of an AWS Lambda MicroVM image | Read | microvmImage\* | `aws:ResourceTag/${TagKey}` |
| `lambda:GetNetworkConnector` | Grants permission to view details about an AWS Lambda network connector | Read | networkConnector\* | `aws:ResourceTag/${TagKey}` |
| `lambda:GetPolicy` | Grants permission to view the resource-based policy for an AWS Lambda function, version, or alias | Read | function\* | `aws:ResourceTag/${TagKey}` |
| `lambda:GetProvisionedConcurrencyConfig` | Grants permission to view the provisioned concurrency configuration for an AWS Lambda function's alias or version | Read | function alias, function version | `aws:ResourceTag/${TagKey}` |
| `lambda:GetResourcePolicy` | Grants permission to view a policy for an AWS Lambda resource, additionally requiring lambda:GetPolicy only for a function resource | Read | function, runtime, webFunction | `aws:ResourceTag/${TagKey}` |
| `lambda:GetRuntime` | Grants permission to view details about an AWS Lambda customer-managed runtime | Read | runtime\* | `aws:ResourceTag/${TagKey}` |
| `lambda:GetRuntimeAlias` | Grants permission to view details about an AWS Lambda customer-managed runtime alias | Read | runtimeAlias\* | `aws:ResourceTag/${TagKey}` |
| `lambda:GetRuntimeManagementConfig` | Grants permission to view the runtime management configuration of an AWS Lambda function | Read | function\* | `aws:ResourceTag/${TagKey}` |
| `lambda:GetRuntimeVersion` | Grants permission to view details about an AWS Lambda customer-managed runtime version | Read | runtimeVersion\* | `aws:ResourceTag/${TagKey}` |
| `lambda:GetWebAccountSettings` | Grants permission to view the account settings | Read | not listed | not listed |
| `lambda:GetWebFunction` | Grants permission to view details about a Lambda web function | Read | webFunction\* | `aws:ResourceTag/${TagKey}` |
| `lambda:GetWebFunctionEndpoint` | Grants permission to view details about an endpoint for a Lambda web function | Read | webFunctionEndpoint\* | `aws:ResourceTag/${TagKey}`, `lambda:Resource/WebFunctionAuthType` |
| `lambda:GetWebFunctionRevision` | Grants permission to view details about a revision for a Lambda web function | Read | webFunctionRevision\* | `aws:ResourceTag/${TagKey}` |
| `lambda:InvokeAsync` | Grants permission to invoke a function asynchronously (Deprecated) | Write | function\* | `aws:ResourceTag/${TagKey}` |
| `lambda:InvokeFunction` | Grants permission to invoke an AWS Lambda function | Write | function\* | `aws:ResourceTag/${TagKey}`, `lambda:EventSourceToken`, `lambda:InvokedViaFunctionUrl` |
| `lambda:ListAliases` | Grants permission to retrieve a list of aliases for an AWS Lambda function | List | function\* | `aws:ResourceTag/${TagKey}` |
| `lambda:ListCapacityProviders` | Grants permission to retrieve a list of AWS Lambda capacity providers | List | not listed | not listed |
| `lambda:ListCodeSigningConfigs` | Grants permission to retrieve a list of AWS Lambda code signing configs | List | not listed | not listed |
| `lambda:ListDurableExecutionJobs` | Grants permission to list jobs for an AWS Lambda durable function | List | function\* | `aws:ResourceTag/${TagKey}` |
| `lambda:ListDurableExecutionsByFunction` | Grants permission to retrieve a list of AWS Lambda durable executions of an AWS Lambda durable function | List | function\* | `aws:ResourceTag/${TagKey}` |
| `lambda:ListEventSourceMappings` | Grants permission to retrieve a list of AWS Lambda event source mappings | List | not listed | not listed |
| `lambda:ListFunctionEventInvokeConfigs` | Grants permission to retrieve a list of configurations for asynchronous invocation for a function | List | function\* | `aws:ResourceTag/${TagKey}` |
| `lambda:ListFunctionUrlConfigs` | Grants permission to read function url configurations for a function | List | function\* | `aws:ResourceTag/${TagKey}`, `lambda:FunctionUrlAuthType` |
| `lambda:ListFunctionVersionsByCapacityProvider` | Grants permission to retrieve a list of AWS Lambda function versions by the capacity provider assigned | List | capacityProvider\* | `aws:ResourceTag/${TagKey}` |
| `lambda:ListFunctions` | Grants permission to retrieve a list of AWS Lambda functions, with the version-specific configuration of each function | List | not listed | not listed |
| `lambda:ListFunctionsByCodeSigningConfig` | Grants permission to retrieve a list of AWS Lambda functions by the code signing config assigned | List | code signing config\* | `aws:ResourceTag/${TagKey}` |
| `lambda:ListLayerVersions` | Grants permission to retrieve a list of versions of an AWS Lambda layer | List | layer\* | `aws:ResourceTag/${TagKey}` |
| `lambda:ListLayers` | Grants permission to retrieve a list of AWS Lambda layers, with details about the latest version of each layer | List | not listed | not listed |
| `lambda:ListManagedMicrovmImageVersions` | Grants permission to retrieve a list of versions for a managed AWS Lambda MicroVM image | List | microvmImage\* | `aws:ResourceTag/${TagKey}` |
| `lambda:ListManagedMicrovmImages` | Grants permission to retrieve a list of managed AWS Lambda MicroVM images | List | not listed | not listed |
| `lambda:ListMicrovmImageBuilds` | Grants permission to retrieve a list of builds for an AWS Lambda MicroVM image version | List | microvmImage\* | `aws:ResourceTag/${TagKey}` |
| `lambda:ListMicrovmImageVersions` | Grants permission to retrieve a list of versions for an AWS Lambda MicroVM image | List | microvmImage\* | `aws:ResourceTag/${TagKey}` |
| `lambda:ListMicrovmImages` | Grants permission to retrieve a list of AWS Lambda MicroVM images | List | not listed | not listed |
| `lambda:ListMicrovms` | Grants permission to retrieve a list of AWS Lambda MicroVMs | List | not listed | not listed |
| `lambda:ListNetworkConnectorVersions` | Grants permission to retrieve a list of versions of an AWS Lambda network connector | List | networkConnector\* | `aws:ResourceTag/${TagKey}` |
| `lambda:ListNetworkConnectors` | Grants permission to retrieve a list of AWS Lambda network connectors | List | not listed | not listed |
| `lambda:ListProvisionedConcurrencyConfigs` | Grants permission to retrieve a list of provisioned concurrency configurations for an AWS Lambda function | List | function\* | `aws:ResourceTag/${TagKey}` |
| `lambda:ListRuntimeAliases` | Grants permission to retrieve a list of AWS Lambda customer-managed runtime aliases | List | runtime\* | `aws:ResourceTag/${TagKey}` |
| `lambda:ListRuntimeVersions` | Grants permission to retrieve a list of AWS Lambda customer-managed runtime versions | List | runtime\* | `aws:ResourceTag/${TagKey}` |
| `lambda:ListRuntimes` | Grants permission to retrieve a list of AWS Lambda customer-managed runtimes | List | not listed | not listed |
| `lambda:ListTags` | Grants permission to retrieve a list of tags for an AWS Lambda function, event source mapping, capacity provider, code signing configuration, layer, network connector, MicroVM image resource, a web function resource, or a runtime resource | Read | capacityProvider, code signing config, eventSourceMapping, function, layer, microvmImage, networkConnector, runtime, webFunction | `aws:ResourceTag/${TagKey}` |
| `lambda:ListVersionsByFunction` | Grants permission to retrieve a list of versions for an AWS Lambda function | List | function\* | `aws:ResourceTag/${TagKey}` |
| `lambda:ListWebFunctionEndpoints` | Grants permission to retrieve a list of endpoints for a Lambda web function | List | webFunction\* | `aws:ResourceTag/${TagKey}` |
| `lambda:ListWebFunctionRevisions` | Grants permission to retrieve a list of revisions for a Lambda web function | List | webFunction\* | `aws:ResourceTag/${TagKey}` |
| `lambda:ListWebFunctions` | Grants permission to retrieve a list of Lambda web functions | List | not listed | not listed |
| `lambda:PauseDurableExecution` | Grants permission to pause an AWS Lambda durable execution | Write | durable execution\* | `aws:ResourceTag/${TagKey}` |
| `lambda:PublishLayerVersion` | Grants permission to create an AWS Lambda layer | Write | layer\* | `aws:ResourceTag/${TagKey}` |
| `lambda:PublishVersion` | Grants permission to create an AWS Lambda function version | Write | function\* | `aws:ResourceTag/${TagKey}` |
| `lambda:PutFunctionCodeSigningConfig` | Grants permission to attach a code signing config to an AWS Lambda function | Write | function\* | `aws:ResourceTag/${TagKey}`, `lambda:CodeSigningConfigArn` |
| `lambda:PutFunctionConcurrency` | Grants permission to configure reserved concurrency for an AWS Lambda function | Write | function\* | `aws:ResourceTag/${TagKey}` |
| `lambda:PutFunctionEventInvokeConfig` | Grants permission to configures options for asynchronous invocation on an AWS Lambda function, version, or alias | Write | function\* | `aws:ResourceTag/${TagKey}` |
| `lambda:PutFunctionRecursionConfig` | Grants permission to update the recursion configuration of an AWS Lambda function | Write | function\* | `aws:ResourceTag/${TagKey}` |
| `lambda:PutFunctionScalingConfig` | Grants permission to update the scaling configuration of an AWS Lambda function running on a capacity provider | Write | function\* | `aws:ResourceTag/${TagKey}` |
| `lambda:PutProvisionedConcurrencyConfig` | Grants permission to configure provisioned concurrency for an AWS Lambda function's alias or version | Write | function alias, function version | `aws:ResourceTag/${TagKey}` |
| `lambda:PutResourcePolicy` | Grants permission to attach a policy to an AWS Lambda resource, additionally requiring lambda:AddPermission and lambda:RemovePermission only for a function resource | Permissions management, Write | function, runtime, webFunction | `aws:ResourceTag/${TagKey}` |
| `lambda:PutRuntimeManagementConfig` | Grants permission to update the runtime management configuration of an AWS Lambda function | Write | function\* | `aws:ResourceTag/${TagKey}` |
| `lambda:RemoveLayerVersionPermission` | Grants permission to remove a statement from the permissions policy for a version of an AWS Lambda layer | Permissions management, Write | layerVersion\* | `aws:ResourceTag/${TagKey}` |
| `lambda:RemovePermission` | Grants permission to revoke function-use permission from an AWS service or another account | Permissions management, Write | function\* | `aws:ResourceTag/${TagKey}`, `lambda:FunctionUrlAuthType`, `lambda:Principal` |
| `lambda:RestoreRuntime` | Grants permission to restore an AWS Lambda customer-managed runtime | Write | runtime\* | `aws:ResourceTag/${TagKey}` |
| `lambda:ResumeDurableExecution` | Grants permission to resume a paused AWS Lambda durable execution | Write | durable execution\* | `aws:ResourceTag/${TagKey}` |
| `lambda:ResumeMicrovm` | Grants permission to resume a suspended AWS Lambda MicroVM | Write | microvmImage\* | `aws:ResourceTag/${TagKey}` |
| `lambda:RunMicrovm` | Grants permission to run an AWS Lambda MicroVM from a MicroVM image | Write | microvmImage\* | `aws:ResourceTag/${TagKey}` |
| `lambda:SendDurableExecutionCallbackFailure` | Grants permission to send a failure response for a callback operation in an AWS Lambda durable execution | Write | durable execution\* | `aws:ResourceTag/${TagKey}` |
| `lambda:SendDurableExecutionCallbackHeartbeat` | Grants permission to send a heartbeat for a callback operation in an AWS Lambda durable execution | Write | durable execution\* | `aws:ResourceTag/${TagKey}` |
| `lambda:SendDurableExecutionCallbackSuccess` | Grants permission to send a successful response for a callback operation in an AWS Lambda durable execution | Write | durable execution\* | `aws:ResourceTag/${TagKey}` |
| `lambda:StopDurableExecution` | Grants permission to stop an AWS Lambda durable execution | Write | durable execution\* | `aws:ResourceTag/${TagKey}` |
| `lambda:StopDurableExecutionsByFunction` | Grants permission to stop all durable executions of an AWS Lambda durable function matching the specified filters | Write | function\* | `aws:ResourceTag/${TagKey}`, `lambda:ExecutionStatuses` |
| `lambda:SuspendMicrovm` | Grants permission to suspend an AWS Lambda MicroVM | Write | microvmImage\* | `aws:ResourceTag/${TagKey}` |
| `lambda:TagResource` | Grants permission to add tags to an AWS Lambda function, event source mapping, capacity provider, code signing configuration, layer, network connector, MicroVM image resource, a web function resource, or a runtime resource | Tagging, Write | capacityProvider, code signing config, eventSourceMapping, function, layer, microvmImage, networkConnector, runtime, webFunction | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `lambda:TerminateMicrovm` | Grants permission to terminate an AWS Lambda MicroVM | Write | microvmImage\* | `aws:ResourceTag/${TagKey}` |
| `lambda:UntagResource` | Grants permission to remove tags from an AWS Lambda function, event source mapping, capacity provider, code signing configuration, layer, network connector, MicroVM image resource, a web function resource, or a runtime resource | Tagging, Write | capacityProvider, code signing config, eventSourceMapping, function, layer, microvmImage, networkConnector, runtime, webFunction | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `lambda:UpdateAlias` | Grants permission to update the configuration of an AWS Lambda function's alias | Write | function\* | `aws:ResourceTag/${TagKey}` |
| `lambda:UpdateCapacityProvider` | Grants permission to update an AWS Lambda capacity provider | Write | capacityProvider\* | `aws:ResourceTag/${TagKey}` |
| `lambda:UpdateCodeSigningConfig` | Grants permission to update an AWS Lambda code signing config | Write | code signing config\* | `aws:ResourceTag/${TagKey}` |
| `lambda:UpdateEventSourceMapping` | Grants permission to update the configuration of an AWS Lambda event source mapping | Write | eventSourceMapping\* | `aws:ResourceTag/${TagKey}`, `lambda:FunctionArn` |
| `lambda:UpdateFunctionCode` | Grants permission to update the code of an AWS Lambda function | Write | function\* | `aws:ResourceTag/${TagKey}` |
| `lambda:UpdateFunctionCodeSigningConfig` | Grants permission to update the code signing config of an AWS Lambda function | Write | code signing config\*, function\* | `aws:ResourceTag/${TagKey}` |
| `lambda:UpdateFunctionConfiguration` | Grants permission to modify the version-specific settings of an AWS Lambda function | Write | function\* | `aws:ResourceTag/${TagKey}`, `lambda:Layer`, `lambda:SecurityGroupIds`, `lambda:SubnetIds`, `lambda:VpcIds` |
| `lambda:UpdateFunctionEventInvokeConfig` | Grants permission to modify the configuration for asynchronous invocation for an AWS Lambda function, version, or alias | Write | function\* | `aws:ResourceTag/${TagKey}` |
| `lambda:UpdateFunctionUrlConfig` | Grants permission to update a function url configuration for a Lambda function | Write | function\* | `aws:ResourceTag/${TagKey}`, `lambda:FunctionArn`, `lambda:FunctionUrlAuthType` |
| `lambda:UpdateLayer` | Grants permission to update the configuration of an AWS Lambda layer | Write | layer\* | `aws:ResourceTag/${TagKey}` |
| `lambda:UpdateMicrovmImage` | Grants permission to update an AWS Lambda MicroVM image | Write | microvmImage\* | `aws:ResourceTag/${TagKey}` |
| `lambda:UpdateMicrovmImageVersion` | Grants permission to update a version of an AWS Lambda MicroVM image | Write | microvmImage\* | `aws:ResourceTag/${TagKey}` |
| `lambda:UpdateNetworkConnector` | Grants permission to update an AWS Lambda network connector | Write | networkConnector\* | `aws:ResourceTag/${TagKey}` |
| `lambda:UpdateRuntime` | Grants permission to update an AWS Lambda customer-managed runtime | Write | runtime\* | `aws:ResourceTag/${TagKey}` |
| `lambda:UpdateRuntimeAlias` | Grants permission to update an AWS Lambda customer-managed runtime alias | Write | runtimeAlias\* | `aws:ResourceTag/${TagKey}` |
| `lambda:UpdateRuntimeVersion` | Grants permission to update an AWS Lambda customer-managed runtime version | Write | runtimeVersion\* | `aws:ResourceTag/${TagKey}` |
| `lambda:UpdateWebFunctionEndpoint` | Grants permission to update an endpoint for a Lambda web function | Write | webFunctionEndpoint\* | `aws:ResourceTag/${TagKey}`, `lambda:Request/WebFunctionAuthType`, `lambda:Resource/WebFunctionAuthType` |
| `lambda:AssociateRuntimeAlias` | Grants permission to associate a customer-managed runtime alias with Lambda Event function | Write | runtimeAlias\* | `aws:ResourceTag/${TagKey}` |
| `lambda:AssociateRuntimeVersion` | Grants permission to associate a customer-managed runtime version with Lambda Event function | Write | runtimeVersion\* | `aws:ResourceTag/${TagKey}` |
| `lambda:ConnectMicrovm` | Grants permission to connect to a Lambda MicroVM via HTTP (VPC Endpoint only) | Write | not listed | not listed |
| `lambda:DisableReplication` | Grants permission to disable replication for a Lambda@Edge function | Permissions management, Write | function\* | `aws:ResourceTag/${TagKey}` |
| `lambda:EnableReplication` | Grants permission to enable replication for a Lambda@Edge function | Permissions management, Write | function\* | `aws:ResourceTag/${TagKey}` |
| `lambda:InvokeFunctionUrl` | Grants permission to invoke an AWS Lambda function through url | Write | function\* | `aws:ResourceTag/${TagKey}`, `lambda:EventSourceToken`, `lambda:FunctionArn`, `lambda:FunctionUrlAuthType` |
| `lambda:InvokeWebFunctionEndpoint` | Grants permission to invoke a Lambda web function endpoint via HTTP | Write | webFunctionEndpoint\* | `aws:ResourceTag/${TagKey}`, `lambda:Resource/WebFunctionAuthType` |
| `lambda:PassCapacityProvider` | Grants permission to pass an AWS Lambda capacity provider to a service | Write | capacityProvider\* | `aws:ResourceTag/${TagKey}` |
| `lambda:PassNetworkConnector` | Grants permission to pass an AWS Lambda network connector to a service | Write | not listed | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `capacityProvider` | `arn:${Partition}:lambda:${Region}:${Account}:capacity-provider:${CapacityProviderName}` | `aws:ResourceTag/${TagKey}` |
| `code signing config` | `arn:${Partition}:lambda:${Region}:${Account}:code-signing-config:${CodeSigningConfigId}` | `aws:ResourceTag/${TagKey}` |
| `durable execution` | `arn:${Partition}:lambda:${Region}:${Account}:function:${FunctionName}:${Version}/durable-execution/${ExecutionName}/${ExecutionId}` | `aws:ResourceTag/${TagKey}` |
| `eventSourceMapping` | `arn:${Partition}:lambda:${Region}:${Account}:event-source-mapping:${UUID}` | `aws:ResourceTag/${TagKey}` |
| `function` | `arn:${Partition}:lambda:${Region}:${Account}:function:${FunctionName}` | `aws:ResourceTag/${TagKey}` |
| `function alias` | `arn:${Partition}:lambda:${Region}:${Account}:function:${FunctionName}:${Alias}` | `aws:ResourceTag/${TagKey}` |
| `function version` | `arn:${Partition}:lambda:${Region}:${Account}:function:${FunctionName}:${Version}` | `aws:ResourceTag/${TagKey}` |
| `layer` | `arn:${Partition}:lambda:${Region}:${Account}:layer:${LayerName}` | `aws:ResourceTag/${TagKey}` |
| `layerVersion` | `arn:${Partition}:lambda:${Region}:${Account}:layer:${LayerName}:${LayerVersion}` | `aws:ResourceTag/${TagKey}` |
| `microvmImage` | `arn:${Partition}:lambda:${Region}:${Account}:microvm-image:${MicrovmImageName}` | `aws:ResourceTag/${TagKey}` |
| `networkConnector` | `arn:${Partition}:lambda:${Region}:${Account}:network-connector:${NetworkConnectorId}` | `aws:ResourceTag/${TagKey}` |
| `runtime` | `arn:${Partition}:lambda:${Region}:${Account}:runtime/${RuntimeName}` | `aws:ResourceTag/${TagKey}` |
| `runtimeAlias` | `arn:${Partition}:lambda:${Region}:${Account}:runtime/${RuntimeName}/alias/${Name}` | `aws:ResourceTag/${TagKey}` |
| `runtimeVersion` | `arn:${Partition}:lambda:${Region}:${Account}:runtime/${RuntimeName}/version/${Name}` | `aws:ResourceTag/${TagKey}` |
| `webFunction` | `arn:${Partition}:lambda:${Region}:${Account}:web-function/${FunctionName}` | `aws:ResourceTag/${TagKey}` |
| `webFunctionEndpoint` | `arn:${Partition}:lambda:${Region}:${Account}:web-function/${FunctionName}/endpoint/${EndpointName}` | `aws:ResourceTag/${TagKey}` |
| `webFunctionRevision` | `arn:${Partition}:lambda:${Region}:${Account}:web-function/${FunctionName}/revision/${RevisionId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the resource | String |
| `aws:TagKeys` | Filters access by the tag keys that are passed in the request | ArrayOfString |
| `lambda:CodeSigningConfigArn` | Filters access by the ARN of an AWS Lambda code signing config | ARN |
| `lambda:EventSourceToken` | Filters access by the ID from a non-AWS event source configured for the AWS Lambda function | String |
| `lambda:ExecutionStatuses` | Filters access by the statuses of the AWS Lambda durable executions specified in the request. Available during StopDurableExecutionsByFunction operation | ArrayOfString |
| `lambda:FunctionArn` | Filters access by the ARN of an AWS Lambda function | ARN |
| `lambda:FunctionUrlAuthType` | Filters access by authorization type specified in request. Available during CreateFunctionUrlConfig, UpdateFunctionUrlConfig, DeleteFunctionUrlConfig, GetFunctionUrlConfig, ListFunctionUrlConfig, AddPermission and RemovePermission operations | String |
| `lambda:InvokedViaFunctionUrl` | Limits the scope of lambda:InvokeFunction action to Function URLs only. Available during AddPermission operation | Bool |
| `lambda:Layer` | Filters access by the ARN of a version of an AWS Lambda layer | ArrayOfString |
| `lambda:Principal` | Filters access by restricting the AWS service or account that can invoke a function | String |
| `lambda:Request/WebFunctionAuthType` | Filters access by the auth type specified in the request. Available during CreateWebFunction, CreateWebFunctionEndpoint, and UpdateWebFunctionEndpoint operations | String |
| `lambda:Resource/WebFunctionAuthType` | Filters access by the auth type configured on the web function endpoint resource. Available during InvokeWebFunctionEndpoint, UpdateWebFunctionEndpoint, DeleteWebFunctionEndpoint, and GetWebFunctionEndpoint operations | String |
| `lambda:SecurityGroupIds` | Filters access by the ID of security groups configured for the AWS Lambda function | ArrayOfString |
| `lambda:SourceFunctionArn` | Filters access by the ARN of the AWS Lambda function from which the request originated | ARN |
| `lambda:SubnetIds` | Filters access by the ID of subnets configured for the AWS Lambda function | ArrayOfString |
| `lambda:VpcIds` | Filters access by the ID of the VPC configured for the AWS Lambda function | String |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AddEventSource` | `lambda` | `iam:PassRole` |
| `AddLayerVersionPermission` | `lambda` | `lambda:AddLayerVersionPermission` |
| `AddPermission` | `lambda` | `lambda:AddPermission` |
| `CancelDurableExecutionJob` | `lambda` | `lambda:CancelDurableExecutionJob` |
| `CheckpointDurableExecution` | `lambda` | `lambda:CheckpointDurableExecution` |
| `CreateAlias` | `lambda` | `lambda:CreateAlias` |
| `CreateCapacityProvider` | `lambda` | `lambda:CreateCapacityProvider`, `lambda:TagResource`, `iam:PassRole` |
| `CreateCodeSigningConfig` | `lambda` | `lambda:CreateCodeSigningConfig`, `lambda:TagResource` |
| `CreateEventSourceMapping` | `lambda` | `lambda:CreateEventSourceMapping`, `lambda:TagResource` |
| `CreateFunction` | `lambda` | `lambda:AssociateRuntimeAlias`, `lambda:AssociateRuntimeVersion`, `lambda:CreateFunction`, `lambda:GetLayerVersion`, `lambda:PassCapacityProvider`, `lambda:TagResource`, `iam:PassRole` |
| `CreateFunctionUrlConfig` | `lambda` | `lambda:CreateFunctionUrlConfig` |
| `CreateLayer` | `lambda` | `lambda:CreateLayer`, `lambda:TagResource` |
| `DeleteAlias` | `lambda` | `lambda:DeleteAlias` |
| `DeleteCapacityProvider` | `lambda` | `lambda:DeleteCapacityProvider` |
| `DeleteCodeSigningConfig` | `lambda` | `lambda:DeleteCodeSigningConfig` |
| `DeleteDurableExecution` | `lambda` | `lambda:DeleteDurableExecution` |
| `DeleteEventSourceMapping` | `lambda` | `lambda:DeleteEventSourceMapping` |
| `DeleteFunction` | `lambda` | `lambda:DeleteFunction` |
| `DeleteFunctionCodeSigningConfig` | `lambda` | `lambda:DeleteFunctionCodeSigningConfig` |
| `DeleteFunctionConcurrency` | `lambda` | `lambda:DeleteFunctionConcurrency` |
| `DeleteFunctionEventInvokeConfig` | `lambda` | `lambda:DeleteFunctionEventInvokeConfig` |
| `DeleteFunctionUrlConfig` | `lambda` | `lambda:DeleteFunctionUrlConfig` |
| `DeleteLayer` | `lambda` | `lambda:DeleteLayer` |
| `DeleteLayerVersion` | `lambda` | `lambda:DeleteLayerVersion` |
| `DeleteProvisionedConcurrencyConfig` | `lambda` | `lambda:DeleteProvisionedConcurrencyConfig` |
| `DeleteResourcePolicy` | `lambda` | `lambda:DeleteResourcePolicy`, `lambda:RemovePermission` |
| `GetAccountSettings` | `lambda` | `lambda:GetAccountSettings` |
| `GetAlias` | `lambda` | `lambda:GetAlias` |
| `GetCapacityProvider` | `lambda` | `lambda:GetCapacityProvider` |
| `GetCodeSigningConfig` | `lambda` | `lambda:GetCodeSigningConfig` |
| `GetDurableExecution` | `lambda` | `lambda:GetDurableExecution` |
| `GetDurableExecutionHistory` | `lambda` | `lambda:GetDurableExecutionHistory` |
| `GetDurableExecutionJob` | `lambda` | `lambda:GetDurableExecutionJob` |
| `GetDurableExecutionState` | `lambda` | `lambda:GetDurableExecutionState` |
| `GetEventSourceMapping` | `lambda` | `lambda:GetEventSourceMapping` |
| `GetFunction` | `lambda` | `lambda:GetFunction`, `lambda:ListTags` |
| `GetFunctionCodeSigningConfig` | `lambda` | `lambda:GetFunctionCodeSigningConfig` |
| `GetFunctionConcurrency` | `lambda` | `lambda:GetFunctionConcurrency` |
| `GetFunctionConfiguration` | `lambda` | `lambda:GetFunctionConfiguration` |
| `GetFunctionEventInvokeConfig` | `lambda` | `lambda:GetFunctionEventInvokeConfig` |
| `GetFunctionRecursionConfig` | `lambda` | `lambda:GetFunctionRecursionConfig` |
| `GetFunctionScalingConfig` | `lambda` | `lambda:GetFunctionScalingConfig` |
| `GetFunctionUrlConfig` | `lambda` | `lambda:GetFunctionUrlConfig` |
| `GetLayer` | `lambda` | `lambda:GetLayer` |
| `GetLayerVersion` | `lambda` | `lambda:GetLayerVersion` |
| `GetLayerVersionByArn` | `lambda` | `lambda:GetLayerVersion` |
| `GetLayerVersionPolicy` | `lambda` | `lambda:GetLayerVersionPolicy` |
| `GetPolicy` | `lambda` | `lambda:GetPolicy` |
| `GetProvisionedConcurrencyConfig` | `lambda` | `lambda:GetProvisionedConcurrencyConfig` |
| `GetResourcePolicy` | `lambda` | `lambda:GetPolicy`, `lambda:GetResourcePolicy` |
| `GetRuntimeManagementConfig` | `lambda` | `lambda:GetRuntimeManagementConfig` |
| `Invoke` | `lambda` | `lambda:InvokeFunction` |
| `InvokeAsync` | `lambda` | `lambda:InvokeAsync` |
| `InvokeWithResponseStream` | `lambda` | `lambda:InvokeFunction` |
| `ListAliases` | `lambda` | `lambda:ListAliases` |
| `ListCapacityProviders` | `lambda` | `lambda:ListCapacityProviders` |
| `ListCodeSigningConfigs` | `lambda` | `lambda:ListCodeSigningConfigs` |
| `ListDurableExecutionJobs` | `lambda` | `lambda:ListDurableExecutionJobs` |
| `ListDurableExecutionsByFunction` | `lambda` | `lambda:ListDurableExecutionsByFunction` |
| `ListEventSourceMappings` | `lambda` | `lambda:ListEventSourceMappings` |
| `ListFunctionEventInvokeConfigs` | `lambda` | `lambda:ListFunctionEventInvokeConfigs` |
| `ListFunctionUrlConfigs` | `lambda` | `lambda:ListFunctionUrlConfigs` |
| `ListFunctionVersionsByCapacityProvider` | `lambda` | `lambda:ListFunctionVersionsByCapacityProvider` |
| `ListFunctions` | `lambda` | `lambda:ListFunctions` |
| `ListFunctionsByCodeSigningConfig` | `lambda` | `lambda:ListFunctionsByCodeSigningConfig` |
| `ListLayerVersions` | `lambda` | `lambda:ListLayerVersions` |
| `ListLayers` | `lambda` | `lambda:ListLayers` |
| `ListProvisionedConcurrencyConfigs` | `lambda` | `lambda:ListProvisionedConcurrencyConfigs` |
| `ListTags` | `lambda` | `lambda:ListTags` |
| `ListVersionsByFunction` | `lambda` | `lambda:ListVersionsByFunction` |
| `PauseDurableExecution` | `lambda` | `lambda:PauseDurableExecution` |
| `PublishLayerVersion` | `lambda` | `lambda:PublishLayerVersion` |
| `PublishVersion` | `lambda` | `lambda:PublishVersion` |
| `PutFunctionCodeSigningConfig` | `lambda` | `lambda:PutFunctionCodeSigningConfig` |
| `PutFunctionConcurrency` | `lambda` | `lambda:PutFunctionConcurrency` |
| `PutFunctionEventInvokeConfig` | `lambda` | `lambda:PutFunctionEventInvokeConfig` |
| `PutFunctionRecursionConfig` | `lambda` | `lambda:PutFunctionRecursionConfig` |
| `PutFunctionScalingConfig` | `lambda` | `lambda:PutFunctionScalingConfig` |
| `PutProvisionedConcurrencyConfig` | `lambda` | `lambda:PutProvisionedConcurrencyConfig` |
| `PutResourcePolicy` | `lambda` | `lambda:AddPermission`, `lambda:PutResourcePolicy`, `lambda:RemovePermission` |
| `PutRuntimeManagementConfig` | `lambda` | `lambda:AssociateRuntimeVersion`, `lambda:PutRuntimeManagementConfig` |
| `RemoveLayerVersionPermission` | `lambda` | `lambda:RemoveLayerVersionPermission` |
| `RemovePermission` | `lambda` | `lambda:RemovePermission` |
| `ResumeDurableExecution` | `lambda` | `lambda:ResumeDurableExecution` |
| `SendDurableExecutionCallbackFailure` | `lambda` | `lambda:SendDurableExecutionCallbackFailure` |
| `SendDurableExecutionCallbackHeartbeat` | `lambda` | `lambda:SendDurableExecutionCallbackHeartbeat` |
| `SendDurableExecutionCallbackSuccess` | `lambda` | `lambda:SendDurableExecutionCallbackSuccess` |
| `StopDurableExecution` | `lambda` | `lambda:StopDurableExecution` |
| `StopDurableExecutionsByFunction` | `lambda` | `lambda:StopDurableExecutionsByFunction` |
| `TagResource` | `lambda` | `lambda:TagResource` |
| `UntagResource` | `lambda` | `lambda:UntagResource` |
| `UpdateAlias` | `lambda` | `lambda:UpdateAlias` |
| `UpdateCapacityProvider` | `lambda` | `lambda:UpdateCapacityProvider` |
| `UpdateCodeSigningConfig` | `lambda` | `lambda:UpdateCodeSigningConfig` |
| `UpdateEventSourceMapping` | `lambda` | `lambda:UpdateEventSourceMapping` |
| `UpdateFunctionCode` | `lambda` | `lambda:UpdateFunctionCode` |
| `UpdateFunctionConfiguration` | `lambda` | `lambda:AssociateRuntimeAlias`, `lambda:AssociateRuntimeVersion`, `lambda:GetLayerVersion`, `lambda:PassCapacityProvider`, `lambda:UpdateFunctionConfiguration`, `iam:PassRole` |
| `UpdateFunctionEventInvokeConfig` | `lambda` | `lambda:UpdateFunctionEventInvokeConfig` |
| `UpdateFunctionUrlConfig` | `lambda` | `lambda:UpdateFunctionUrlConfig` |
| `UpdateLayer` | `lambda` | `lambda:UpdateLayer` |
| `CreateNetworkConnector` | `lambda-core` | `lambda:CreateNetworkConnector`, `lambda:TagResource`, `iam:PassRole` |
| `CreateRuntime` | `lambda-core` | `lambda:CreateRuntime`, `lambda:TagResource` |
| `CreateRuntimeAlias` | `lambda-core` | `lambda:CreateRuntimeAlias` |
| `CreateRuntimeVersion` | `lambda-core` | `lambda:CreateRuntimeVersion` |
| `DeleteNetworkConnector` | `lambda-core` | `lambda:DeleteNetworkConnector` |
| `DeleteRuntime` | `lambda-core` | `lambda:DeleteRuntime` |
| `DeleteRuntimeAlias` | `lambda-core` | `lambda:DeleteRuntimeAlias` |
| `DeleteRuntimeVersion` | `lambda-core` | `lambda:DeleteRuntimeVersion` |
| `GetNetworkConnector` | `lambda-core` | `lambda:GetNetworkConnector` |
| `GetRuntime` | `lambda-core` | `lambda:GetRuntime` |
| `GetRuntimeAlias` | `lambda-core` | `lambda:GetRuntimeAlias` |
| `GetRuntimeVersion` | `lambda-core` | `lambda:GetRuntimeVersion` |
| `ListNetworkConnectorVersions` | `lambda-core` | `lambda:ListNetworkConnectorVersions` |
| `ListNetworkConnectors` | `lambda-core` | `lambda:ListNetworkConnectors` |
| `ListRuntimeAliases` | `lambda-core` | `lambda:ListRuntimeAliases` |
| `ListRuntimeVersions` | `lambda-core` | `lambda:ListRuntimeVersions` |
| `ListRuntimes` | `lambda-core` | `lambda:ListRuntimes` |
| `RestoreRuntime` | `lambda-core` | `lambda:RestoreRuntime` |
| `UpdateNetworkConnector` | `lambda-core` | `lambda:UpdateNetworkConnector`, `iam:PassRole` |
| `UpdateRuntime` | `lambda-core` | `lambda:UpdateRuntime` |
| `UpdateRuntimeAlias` | `lambda-core` | `lambda:UpdateRuntimeAlias` |
| `UpdateRuntimeVersion` | `lambda-core` | `lambda:UpdateRuntimeVersion` |
| `CreateMicrovmAuthToken` | `lambda-microvms` | `lambda:CreateMicrovmAuthToken` |
| `CreateMicrovmImage` | `lambda-microvms` | `lambda:CreateMicrovmImage`, `lambda:PassNetworkConnector`, `lambda:TagResource`, `iam:PassRole` |
| `CreateMicrovmShellAuthToken` | `lambda-microvms` | `lambda:CreateMicrovmShellAuthToken` |
| `DeleteMicrovmImage` | `lambda-microvms` | `lambda:DeleteMicrovmImage` |
| `DeleteMicrovmImageVersion` | `lambda-microvms` | `lambda:DeleteMicrovmImageVersion` |
| `GetMicrovm` | `lambda-microvms` | `lambda:GetMicrovm` |
| `GetMicrovmImage` | `lambda-microvms` | `lambda:GetMicrovmImage` |
| `GetMicrovmImageBuild` | `lambda-microvms` | `lambda:GetMicrovmImageBuild` |
| `GetMicrovmImageVersion` | `lambda-microvms` | `lambda:GetMicrovmImageVersion` |
| `ListManagedMicrovmImageVersions` | `lambda-microvms` | `lambda:ListManagedMicrovmImageVersions` |
| `ListManagedMicrovmImages` | `lambda-microvms` | `lambda:ListManagedMicrovmImages` |
| `ListMicrovmImageBuilds` | `lambda-microvms` | `lambda:ListMicrovmImageBuilds` |
| `ListMicrovmImageVersions` | `lambda-microvms` | `lambda:ListMicrovmImageVersions` |
| `ListMicrovmImages` | `lambda-microvms` | `lambda:ListMicrovmImages` |
| `ListMicrovms` | `lambda-microvms` | `lambda:ListMicrovms` |
| `ListTags` | `lambda-microvms` | not listed |
| `ResumeMicrovm` | `lambda-microvms` | `lambda:ResumeMicrovm` |
| `RunMicrovm` | `lambda-microvms` | `lambda:PassNetworkConnector`, `lambda:RunMicrovm`, `iam:PassRole` |
| `SuspendMicrovm` | `lambda-microvms` | `lambda:SuspendMicrovm` |
| `TagResource` | `lambda-microvms` | not listed |
| `TerminateMicrovm` | `lambda-microvms` | `lambda:TerminateMicrovm` |
| `UntagResource` | `lambda-microvms` | not listed |
| `UpdateMicrovmImage` | `lambda-microvms` | `lambda:PassNetworkConnector`, `lambda:UpdateMicrovmImage`, `iam:PassRole` |
| `UpdateMicrovmImageVersion` | `lambda-microvms` | `lambda:UpdateMicrovmImageVersion` |
| `CreateWebFunction` | `lambda-web` | `lambda:CreateWebFunction`, `lambda:PassNetworkConnector`, `lambda:TagResource`, `iam:PassRole` |
| `CreateWebFunctionEndpoint` | `lambda-web` | `lambda:CreateWebFunctionEndpoint` |
| `CreateWebFunctionRevision` | `lambda-web` | `lambda:CreateWebFunctionRevision`, `lambda:PassNetworkConnector`, `iam:PassRole` |
| `DeleteResourcePolicy` | `lambda-web` | not listed |
| `DeleteWebFunction` | `lambda-web` | `lambda:DeleteWebFunction` |
| `DeleteWebFunctionEndpoint` | `lambda-web` | `lambda:DeleteWebFunctionEndpoint` |
| `DeleteWebFunctionRevision` | `lambda-web` | `lambda:DeleteWebFunctionRevision` |
| `GetResourcePolicy` | `lambda-web` | not listed |
| `GetWebAccountSettings` | `lambda-web` | `lambda:GetWebAccountSettings` |
| `GetWebFunction` | `lambda-web` | `lambda:GetWebFunction` |
| `GetWebFunctionEndpoint` | `lambda-web` | `lambda:GetWebFunctionEndpoint` |
| `GetWebFunctionRevision` | `lambda-web` | `lambda:GetWebFunctionRevision` |
| `ListTags` | `lambda-web` | not listed |
| `ListWebFunctionEndpoints` | `lambda-web` | `lambda:ListWebFunctionEndpoints` |
| `ListWebFunctionRevisions` | `lambda-web` | `lambda:ListWebFunctionRevisions` |
| `ListWebFunctions` | `lambda-web` | `lambda:ListWebFunctions` |
| `PutResourcePolicy` | `lambda-web` | not listed |
| `TagResource` | `lambda-web` | not listed |
| `UntagResource` | `lambda-web` | not listed |
| `UpdateWebFunctionEndpoint` | `lambda-web` | `lambda:UpdateWebFunctionEndpoint` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_lambda.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there, except the rows of "API operations and the actions they authorize" named under "Checked against the actions table" below. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-security.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-security.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.
- Checked against the actions table: the "API operations defined by" entry of the reference lists same-named operations of several APIs under one item. For the rows of `DeleteResourcePolicy` (SDK client `lambda-web`), `GetResourcePolicy` (SDK client `lambda-web`), `ListTags` (SDK client `lambda-microvms`), `ListTags` (SDK client `lambda-web`), `PutResourcePolicy` (SDK client `lambda-web`), `TagResource` (SDK client `lambda-microvms`), `TagResource` (SDK client `lambda-web`), `UntagResource` (SDK client `lambda-microvms`), `UntagResource` (SDK client `lambda-web`), the entry lists actions whose own entries in the actions table link to an operation of another API. Those actions are left out of these rows, the other actions of the entry are kept, and actions whose entries in the actions table link to this API's operation are added (the same mapping as the API reference pages generated from the service models). "not listed" in these rows means that no action remains.

## Related

- [README](README.md)
