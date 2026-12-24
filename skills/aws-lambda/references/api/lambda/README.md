# AWS Lambda API (lambda)

| Name | Description | Path |
|---|---|---|
| `AddLayerVersionPermission` | Adds permissions to the resource-based policy of a version of an Lambda layer. | [operations-1.md](operations-1.md#addlayerversionpermission) |
| `AddPermission` | Grants a principal permission to use a function. | [operations-1.md](operations-1.md#addpermission) |
| `CancelDurableExecutionJob` | Cancels a job. | [operations-3.md](operations-3.md#canceldurableexecutionjob) |
| `CheckpointDurableExecution` | Saves the progress of a durable function execution during runtime. | [operations-1.md](operations-1.md#checkpointdurableexecution) |
| `CreateAlias` | Creates an alias for a Lambda Event Function version. | [operations-1.md](operations-1.md#createalias) |
| `CreateCapacityProvider` | Creates a capacity provider that manages compute resources for Lambda Event Functions | [operations-1.md](operations-1.md#createcapacityprovider) |
| `CreateCodeSigningConfig` | Creates a code signing configuration. | [operations-1.md](operations-1.md#createcodesigningconfig) |
| `CreateEventSourceMapping` | Creates a mapping between an event source and an Lambda Event Function. | [operations-1.md](operations-1.md#createeventsourcemapping) |
| `CreateFunction` | Creates a Lambda Event Function. | [operations-1.md](operations-1.md#createfunction) |
| `CreateFunctionUrlConfig` | Creates a Lambda function URL with the specified configuration parameters. | [operations-1.md](operations-1.md#createfunctionurlconfig) |
| `CreateLayer` | Creates an Lambda layer resource. | [operations-3.md](operations-3.md#createlayer) |
| `DeleteAlias` | Deletes a Lambda Event Function alias. | [operations-1.md](operations-1.md#deletealias) |
| `DeleteCapacityProvider` | Deletes a capacity provider. | [operations-1.md](operations-1.md#deletecapacityprovider) |
| `DeleteCodeSigningConfig` | Deletes the code signing configuration. | [operations-1.md](operations-1.md#deletecodesigningconfig) |
| `DeleteDurableExecution` | Deletes a completed Lambda durable execution and its data. | [operations-1.md](operations-1.md#deletedurableexecution) |
| `DeleteEventSourceMapping` | Deletes an event source mapping. | [operations-1.md](operations-1.md#deleteeventsourcemapping) |
| `DeleteFunction` | Deletes a Lambda Event Function. | [operations-1.md](operations-1.md#deletefunction) |
| `DeleteFunctionCodeSigningConfig` | Removes the code signing configuration from the function. | [operations-1.md](operations-1.md#deletefunctioncodesigningconfig) |
| `DeleteFunctionConcurrency` | Removes a concurrent execution limit from a Lambda Event Function. | [operations-1.md](operations-1.md#deletefunctionconcurrency) |
| `DeleteFunctionEventInvokeConfig` | Deletes the configuration for asynchronous invocation for a function, version, or alias. | [operations-1.md](operations-1.md#deletefunctioneventinvokeconfig) |
| `DeleteFunctionUrlConfig` | Deletes a Lambda function URL. | [operations-1.md](operations-1.md#deletefunctionurlconfig) |
| `DeleteLayer` | Deletes an Lambda layer resource and all of its versions. | [operations-3.md](operations-3.md#deletelayer) |
| `DeleteLayerVersion` | Deletes a version of an Lambda layer. | [operations-1.md](operations-1.md#deletelayerversion) |
| `DeleteProvisionedConcurrencyConfig` | Deletes the provisioned concurrency configuration for a function. | [operations-1.md](operations-1.md#deleteprovisionedconcurrencyconfig) |
| `DeleteResourcePolicy` | Deletes a resource-based policy from a Lambda resource. | [operations-1.md](operations-1.md#deleteresourcepolicy) |
| `GetAccountSettings` | Retrieves details about your account's limits and usage in an Amazon Web Services Region. | [operations-1.md](operations-1.md#getaccountsettings) |
| `GetAlias` | Returns details about a Lambda Event Function alias. | [operations-1.md](operations-1.md#getalias) |
| `GetCapacityProvider` | Retrieves information about a specific capacity provider, including its configuration, state, and associated resources. | [operations-1.md](operations-1.md#getcapacityprovider) |
| `GetCodeSigningConfig` | Returns information about the specified code signing configuration. | [operations-1.md](operations-1.md#getcodesigningconfig) |
| `GetDurableExecution` | Retrieves detailed information about a specific durable execution, including its current status, input payload, result ... | [operations-1.md](operations-1.md#getdurableexecution) |
| `GetDurableExecutionHistory` | Retrieves the execution history for a durable execution, showing all the steps, callbacks, and events that occurred ... | [operations-1.md](operations-1.md#getdurableexecutionhistory) |
| `GetDurableExecutionJob` | Returns details about a job, including its status. | [operations-3.md](operations-3.md#getdurableexecutionjob) |
| `GetDurableExecutionState` | Retrieves the current execution state required for the replay process during durable function execution. | [operations-1.md](operations-1.md#getdurableexecutionstate) |
| `GetEventSourceMapping` | Returns details about an event source mapping. | [operations-1.md](operations-1.md#geteventsourcemapping) |
| `GetFunction` | Returns information about a Lambda Event Function or function version, with a link to download the deployment package ... | [operations-1.md](operations-1.md#getfunction) |
| `GetFunctionCodeSigningConfig` | Returns the code signing configuration for the specified function. | [operations-1.md](operations-1.md#getfunctioncodesigningconfig) |
| `GetFunctionConcurrency` | Returns details about the reserved concurrency configuration for a function. | [operations-1.md](operations-1.md#getfunctionconcurrency) |
| `GetFunctionConfiguration` | Returns the version-specific settings of a Lambda Event Function or version. | [operations-2.md](operations-2.md#getfunctionconfiguration) |
| `GetFunctionEventInvokeConfig` | Retrieves the configuration for asynchronous invocation for a function, version, or alias. | [operations-2.md](operations-2.md#getfunctioneventinvokeconfig) |
| `GetFunctionRecursionConfig` | Returns your function's recursive loop detection configuration. | [operations-2.md](operations-2.md#getfunctionrecursionconfig) |
| `GetFunctionScalingConfig` | Retrieves the scaling configuration for a Lambda Managed Instances function. | [operations-2.md](operations-2.md#getfunctionscalingconfig) |
| `GetFunctionUrlConfig` | Returns details about a Lambda function URL. | [operations-2.md](operations-2.md#getfunctionurlconfig) |
| `GetLayer` | Gets information about an Lambda layer resource, including its state and description. | [operations-3.md](operations-3.md#getlayer) |
| `GetLayerVersion` | Returns information about a version of an Lambda layer, with a link to download the layer archive that's valid for 10 ... | [operations-2.md](operations-2.md#getlayerversion) |
| `GetLayerVersionByArn` | Returns information about a version of an Lambda layer, with a link to download the layer archive that's valid for 10 ... | [operations-2.md](operations-2.md#getlayerversionbyarn) |
| `GetLayerVersionPolicy` | Returns the permission policy for a version of an Lambda layer. | [operations-2.md](operations-2.md#getlayerversionpolicy) |
| `GetPolicy` | Returns the resource-based IAM policy for a function, version, or alias. | [operations-2.md](operations-2.md#getpolicy) |
| `GetProvisionedConcurrencyConfig` | Retrieves the provisioned concurrency configuration for a function's alias or version. | [operations-2.md](operations-2.md#getprovisionedconcurrencyconfig) |
| `GetResourcePolicy` | Retrieves the resource-based policy attached to a Lambda resource. | [operations-2.md](operations-2.md#getresourcepolicy) |
| `GetRuntimeManagementConfig` | Retrieves the runtime management configuration for a function's version. | [operations-2.md](operations-2.md#getruntimemanagementconfig) |
| `Invoke` | Invokes a Lambda Event Function. | [operations-2.md](operations-2.md#invoke) |
| `InvokeAsync` | Invokes a function asynchronously. | [operations-2.md](operations-2.md#invokeasync) |
| `InvokeWithResponseStream` | Configure your Lambda Event Functions to stream response payloads back to clients. | [operations-2.md](operations-2.md#invokewithresponsestream) |
| `ListAliases` | Returns a list of aliases for a Lambda Event Function. | [operations-2.md](operations-2.md#listaliases) |
| `ListCapacityProviders` | Returns a list of capacity providers in your account. | [operations-2.md](operations-2.md#listcapacityproviders) |
| `ListCodeSigningConfigs` | Returns a list of code signing configurations. | [operations-2.md](operations-2.md#listcodesigningconfigs) |
| `ListDurableExecutionJobs` | Returns the jobs for a Lambda durable function, newest first. | [operations-3.md](operations-3.md#listdurableexecutionjobs) |
| `ListDurableExecutionsByFunction` | Returns a list of durable executions for a specified Lambda function. | [operations-2.md](operations-2.md#listdurableexecutionsbyfunction) |
| `ListEventSourceMappings` | Lists event source mappings. | [operations-2.md](operations-2.md#listeventsourcemappings) |
| `ListFunctionEventInvokeConfigs` | Retrieves a list of configurations for asynchronous invocation for a Lambda Event Function. | [operations-2.md](operations-2.md#listfunctioneventinvokeconfigs) |
| `ListFunctionUrlConfigs` | Returns a list of Lambda function URLs for the specified function. | [operations-2.md](operations-2.md#listfunctionurlconfigs) |
| `ListFunctionVersionsByCapacityProvider` | Returns a list of function versions that are configured to use a specific capacity provider. | [operations-2.md](operations-2.md#listfunctionversionsbycapacityprovider) |
| `ListFunctions` | Returns a list of Lambda Event Functions, with the version-specific configuration of each. | [operations-2.md](operations-2.md#listfunctions) |
| `ListFunctionsByCodeSigningConfig` | List the functions that use the specified code signing configuration. | [operations-2.md](operations-2.md#listfunctionsbycodesigningconfig) |
| `ListLayerVersions` | Lists the versions of an Lambda layer. | [operations-2.md](operations-2.md#listlayerversions) |
| `ListLayers` | Lists Lambda layers and shows information about the latest version of each. | [operations-2.md](operations-2.md#listlayers) |
| `ListProvisionedConcurrencyConfigs` | Retrieves a list of provisioned concurrency configurations for a function. | [operations-2.md](operations-2.md#listprovisionedconcurrencyconfigs) |
| `ListTags` | Returns the tags of a function, event source mapping, code signing configuration, capacity provider, network connector, ... | [operations-2.md](operations-2.md#listtags) |
| `ListVersionsByFunction` | Returns a list of versions of a Lambda Event Function, with the version-specific configuration of each. | [operations-2.md](operations-2.md#listversionsbyfunction) |
| `PauseDurableExecution` | Pauses a running durable execution. | [operations-3.md](operations-3.md#pausedurableexecution) |
| `PublishLayerVersion` | Creates an Lambda layer from a ZIP archive. | [operations-3.md](operations-3.md#publishlayerversion) |
| `PublishVersion` | Creates a version from the current code and configuration of a Lambda Event Function. | [operations-3.md](operations-3.md#publishversion) |
| `PutFunctionCodeSigningConfig` | Update the code signing configuration for the function. | [operations-3.md](operations-3.md#putfunctioncodesigningconfig) |
| `PutFunctionConcurrency` | Sets the maximum number of simultaneous executions for a Lambda Event Function, and reserves capacity for that ... | [operations-3.md](operations-3.md#putfunctionconcurrency) |
| `PutFunctionEventInvokeConfig` | Configures options for asynchronous invocation on a function, version, or alias. | [operations-3.md](operations-3.md#putfunctioneventinvokeconfig) |
| `PutFunctionRecursionConfig` | Sets the recursive loop detection configuration for a Lambda Event Function. | [operations-3.md](operations-3.md#putfunctionrecursionconfig) |
| `PutFunctionScalingConfig` | Sets the scaling configuration for a Lambda Managed Instances function. | [operations-3.md](operations-3.md#putfunctionscalingconfig) |
| `PutProvisionedConcurrencyConfig` | Adds a provisioned concurrency configuration to a function's alias or version. | [operations-3.md](operations-3.md#putprovisionedconcurrencyconfig) |
| `PutResourcePolicy` | Adds a resource-based policy to a Lambda resource. | [operations-3.md](operations-3.md#putresourcepolicy) |
| `PutRuntimeManagementConfig` | Sets the runtime management configuration for a function's version. | [operations-3.md](operations-3.md#putruntimemanagementconfig) |
| `RemoveLayerVersionPermission` | Removes a statement from the permissions policy for a version of an Lambda layer. | [operations-3.md](operations-3.md#removelayerversionpermission) |
| `RemovePermission` | Revokes function-use permission from an Amazon Web Services service or another Amazon Web Services account. | [operations-3.md](operations-3.md#removepermission) |
| `ResumeDurableExecution` | Resumes a paused durable execution. | [operations-3.md](operations-3.md#resumedurableexecution) |
| `SendDurableExecutionCallbackFailure` | Sends a failure response for a callback operation in a durable execution. | [operations-3.md](operations-3.md#senddurableexecutioncallbackfailure) |
| `SendDurableExecutionCallbackHeartbeat` | Sends a heartbeat signal for a long-running callback operation to prevent timeout. | [operations-3.md](operations-3.md#senddurableexecutioncallbackheartbeat) |
| `SendDurableExecutionCallbackSuccess` | Sends a successful completion response for a callback operation in a durable execution. | [operations-3.md](operations-3.md#senddurableexecutioncallbacksuccess) |
| `StopDurableExecution` | Stops a running or paused durable execution. | [operations-3.md](operations-3.md#stopdurableexecution) |
| `StopDurableExecutionsByFunction` | Starts a durable execution job that stops the durable executions of a Lambda durable function that match the filters. | [operations-4.md](operations-4.md#stopdurableexecutionsbyfunction) |
| `TagResource` | Adds tags to a function, event source mapping, code signing configuration, capacity provider, network connector, ... | [operations-3.md](operations-3.md#tagresource) |
| `UntagResource` | Removes tags from a function, event source mapping, code signing configuration, capacity provider, network connector, ... | [operations-3.md](operations-3.md#untagresource) |
| `UpdateAlias` | Updates the configuration of a Lambda Event Function alias. | [operations-3.md](operations-3.md#updatealias) |
| `UpdateCapacityProvider` | Updates the configuration of an existing capacity provider. | [operations-3.md](operations-3.md#updatecapacityprovider) |
| `UpdateCodeSigningConfig` | Update the code signing configuration. | [operations-3.md](operations-3.md#updatecodesigningconfig) |
| `UpdateEventSourceMapping` | Updates an event source mapping. | [operations-3.md](operations-3.md#updateeventsourcemapping) |
| `UpdateFunctionCode` | Updates a Lambda Event Function's code. | [operations-3.md](operations-3.md#updatefunctioncode) |
| `UpdateFunctionConfiguration` | Modifies the version-specific settings of a Lambda Event Function. | [operations-3.md](operations-3.md#updatefunctionconfiguration) |
| `UpdateFunctionEventInvokeConfig` | Updates the configuration for asynchronous invocation for a function, version, or alias. | [operations-3.md](operations-3.md#updatefunctioneventinvokeconfig) |
| `UpdateFunctionUrlConfig` | Updates the configuration for a function URL of a Lambda Event Function. | [operations-3.md](operations-3.md#updatefunctionurlconfig) |
| `UpdateLayer` | Updates the description of an Lambda layer resource. | [operations-4.md](operations-4.md#updatelayer) |
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `lambda`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `lambda`. | [shapes-2.md](shapes-2.md) |
