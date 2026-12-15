# EC2 Image Builder API (imagebuilder)

| Name | Description | Path |
|---|---|---|
| `CancelImageCreation` | Cancels the creation of an image. | [operations-1.md](operations-1.md#cancelimagecreation) |
| `CancelLifecycleExecution` | Cancels a lifecycle execution – a single run of lifecycle actions that a lifecycle policy or a StartResourceStateUpdate ... | [operations-1.md](operations-1.md#cancellifecycleexecution) |
| `CreateComponent` | Creates a new component that can be used to build, validate, test, and assess your image. | [operations-1.md](operations-1.md#createcomponent) |
| `CreateContainerRecipe` | Creates a new container recipe. | [operations-1.md](operations-1.md#createcontainerrecipe) |
| `CreateDistributionConfiguration` | Creates a new distribution configuration. | [operations-1.md](operations-1.md#createdistributionconfiguration) |
| `CreateImage` | Creates a new image along with all configured output resources defined in the distribution configuration. | [operations-1.md](operations-1.md#createimage) |
| `CreateImagePipeline` | Creates a new image pipeline. | [operations-1.md](operations-1.md#createimagepipeline) |
| `CreateImageRecipe` | Creates a new image recipe. | [operations-1.md](operations-1.md#createimagerecipe) |
| `CreateInfrastructureConfiguration` | Creates a new infrastructure configuration. | [operations-1.md](operations-1.md#createinfrastructureconfiguration) |
| `CreateLifecyclePolicy` | Creates a lifecycle policy resource. | [operations-1.md](operations-1.md#createlifecyclepolicy) |
| `CreateWorkflow` | Creates a new workflow or a new version of an existing workflow. | [operations-1.md](operations-1.md#createworkflow) |
| `DeleteComponent` | Deletes a component build version. | [operations-1.md](operations-1.md#deletecomponent) |
| `DeleteContainerRecipe` | Deletes a container recipe. | [operations-1.md](operations-1.md#deletecontainerrecipe) |
| `DeleteDistributionConfiguration` | Deletes a distribution configuration. | [operations-1.md](operations-1.md#deletedistributionconfiguration) |
| `DeleteImage` | Deletes an Image Builder image resource. | [operations-1.md](operations-1.md#deleteimage) |
| `DeleteImagePipeline` | Deletes an image pipeline. | [operations-1.md](operations-1.md#deleteimagepipeline) |
| `DeleteImageRecipe` | Deletes an image recipe. | [operations-1.md](operations-1.md#deleteimagerecipe) |
| `DeleteInfrastructureConfiguration` | Deletes an infrastructure configuration. | [operations-1.md](operations-1.md#deleteinfrastructureconfiguration) |
| `DeleteLifecyclePolicy` | Deletes the specified lifecycle policy resource. | [operations-1.md](operations-1.md#deletelifecyclepolicy) |
| `DeleteWorkflow` | Deletes a specific workflow resource. | [operations-1.md](operations-1.md#deleteworkflow) |
| `DistributeImage` | Distributes an existing AMI to target Regions and accounts without running the full image build process. | [operations-1.md](operations-1.md#distributeimage) |
| `GetComponent` | Retrieves a component object. | [operations-2.md](operations-2.md#getcomponent) |
| `GetComponentPolicy` | Retrieves a component policy. | [operations-2.md](operations-2.md#getcomponentpolicy) |
| `GetContainerRecipe` | Retrieves a container recipe. | [operations-2.md](operations-2.md#getcontainerrecipe) |
| `GetContainerRecipePolicy` | Retrieves the policy for a container recipe. | [operations-2.md](operations-2.md#getcontainerrecipepolicy) |
| `GetDistributionConfiguration` | Retrieves a distribution configuration. | [operations-2.md](operations-2.md#getdistributionconfiguration) |
| `GetImage` | Retrieves an image. | [operations-2.md](operations-2.md#getimage) |
| `GetImagePipeline` | Retrieves an image pipeline. | [operations-2.md](operations-2.md#getimagepipeline) |
| `GetImagePolicy` | Retrieves an image policy. | [operations-2.md](operations-2.md#getimagepolicy) |
| `GetImageRecipe` | Retrieves an image recipe. | [operations-2.md](operations-2.md#getimagerecipe) |
| `GetImageRecipePolicy` | Retrieves an image recipe policy. | [operations-2.md](operations-2.md#getimagerecipepolicy) |
| `GetInfrastructureConfiguration` | Retrieves an infrastructure configuration. | [operations-2.md](operations-2.md#getinfrastructureconfiguration) |
| `GetLifecycleExecution` | Retrieves runtime information for a lifecycle execution – a single run of lifecycle actions that a lifecycle policy or ... | [operations-2.md](operations-2.md#getlifecycleexecution) |
| `GetLifecyclePolicy` | Retrieves details for the specified image lifecycle policy. | [operations-2.md](operations-2.md#getlifecyclepolicy) |
| `GetMarketplaceResource` | Verifies the subscription and performs resource dependency checks on the requested Amazon Web Services Marketplace ... | [operations-2.md](operations-2.md#getmarketplaceresource) |
| `GetWorkflow` | Retrieves a workflow resource object. | [operations-2.md](operations-2.md#getworkflow) |
| `GetWorkflowExecution` | Retrieves runtime information for a specific runtime instance of the workflow. | [operations-2.md](operations-2.md#getworkflowexecution) |
| `GetWorkflowStepExecution` | Retrieves runtime information for a specific runtime instance of the workflow step. | [operations-2.md](operations-2.md#getworkflowstepexecution) |
| `ImportComponent` | Imports a component and transforms its data into a component document. | [operations-2.md](operations-2.md#importcomponent) |
| `ImportDiskImage` | Imports a Windows operating system image from a verified Microsoft ISO disk file. | [operations-2.md](operations-2.md#importdiskimage) |
| `ImportVmImage` | Creates an Image Builder image resource from an Amazon EC2 VM import task. | [operations-2.md](operations-2.md#importvmimage) |
| `ListComponentBuildVersions` | Returns a list of component build versions for the specified component version ARN. | [operations-2.md](operations-2.md#listcomponentbuildversions) |
| `ListComponents` | Returns the list of components that you have access to. | [operations-2.md](operations-2.md#listcomponents) |
| `ListContainerRecipes` | Returns a list of container recipes. | [operations-2.md](operations-2.md#listcontainerrecipes) |
| `ListDistributionConfigurations` | Returns a list of distribution configurations. | [operations-2.md](operations-2.md#listdistributionconfigurations) |
| `ListImageBuildVersions` | Returns a list of image build versions. | [operations-2.md](operations-2.md#listimagebuildversions) |
| `ListImagePackages` | Lists the packages that are associated with an image build version, as determined by Amazon Web Services Systems ... | [operations-3.md](operations-3.md#listimagepackages) |
| `ListImagePipelineImages` | Returns a list of images created by the specified pipeline. | [operations-3.md](operations-3.md#listimagepipelineimages) |
| `ListImagePipelines` | Returns a list of image pipelines. | [operations-3.md](operations-3.md#listimagepipelines) |
| `ListImageRecipes` | Returns a list of image recipes. | [operations-3.md](operations-3.md#listimagerecipes) |
| `ListImageScanFindingAggregations` | Returns a list of image scan aggregations for your account. | [operations-3.md](operations-3.md#listimagescanfindingaggregations) |
| `ListImageScanFindings` | Returns a list of image scan findings for your account. | [operations-3.md](operations-3.md#listimagescanfindings) |
| `ListImages` | Returns the list of images that you have access to. | [operations-3.md](operations-3.md#listimages) |
| `ListInfrastructureConfigurations` | Returns a list of infrastructure configurations. | [operations-3.md](operations-3.md#listinfrastructureconfigurations) |
| `ListLifecycleExecutionResources` | Lists resources that the runtime instance of the image lifecycle identified for lifecycle actions. | [operations-3.md](operations-3.md#listlifecycleexecutionresources) |
| `ListLifecycleExecutions` | Retrieves the lifecycle runtime history for the specified resource. | [operations-3.md](operations-3.md#listlifecycleexecutions) |
| `ListLifecyclePolicies` | Retrieves a list of lifecycle policies in your Amazon Web Services account. | [operations-3.md](operations-3.md#listlifecyclepolicies) |
| `ListTagsForResource` | Returns the list of tags for the specified resource. | [operations-3.md](operations-3.md#listtagsforresource) |
| `ListWaitingWorkflowSteps` | Lists the workflow steps in your Amazon Web Services account that have paused at a `WaitForAction` step, and are ... | [operations-3.md](operations-3.md#listwaitingworkflowsteps) |
| `ListWorkflowBuildVersions` | Returns a list of build versions for a specific workflow resource. | [operations-3.md](operations-3.md#listworkflowbuildversions) |
| `ListWorkflowExecutions` | Returns a list of workflow runtime instance metadata objects for a specific image build version. | [operations-3.md](operations-3.md#listworkflowexecutions) |
| `ListWorkflowStepExecutions` | Returns runtime data for each step in a runtime instance of the workflow that you specify in the request. | [operations-3.md](operations-3.md#listworkflowstepexecutions) |
| `ListWorkflows` | Lists workflow versions based on filtering parameters. | [operations-3.md](operations-3.md#listworkflows) |
| `PutComponentPolicy` | Applies a policy to a component. | [operations-3.md](operations-3.md#putcomponentpolicy) |
| `PutContainerRecipePolicy` | Applies a policy to a container recipe. | [operations-3.md](operations-3.md#putcontainerrecipepolicy) |
| `PutImagePolicy` | Applies a policy to an image. | [operations-3.md](operations-3.md#putimagepolicy) |
| `PutImageRecipePolicy` | Applies a policy to an image recipe. | [operations-3.md](operations-3.md#putimagerecipepolicy) |
| `RetryImage` | Retries a failed or canceled image build without rebuilding the phases that already completed. | [operations-3.md](operations-3.md#retryimage) |
| `SendWorkflowStepAction` | Sends an action to a workflow step that has paused at a `WaitForAction` step, so that image creation can continue. | [operations-3.md](operations-3.md#sendworkflowstepaction) |
| `StartImagePipelineExecution` | Manually triggers a pipeline to create an image. | [operations-3.md](operations-3.md#startimagepipelineexecution) |
| `StartResourceStateUpdate` | Begins an ad-hoc state change for the specified image build version. | [operations-4.md](operations-4.md#startresourcestateupdate) |
| `TagResource` | Adds a tag to a resource. | [operations-4.md](operations-4.md#tagresource) |
| `UntagResource` | Removes a tag from a resource. | [operations-4.md](operations-4.md#untagresource) |
| `UpdateDistributionConfiguration` | Updates a distribution configuration. | [operations-4.md](operations-4.md#updatedistributionconfiguration) |
| `UpdateImagePipeline` | Updates an image pipeline. | [operations-4.md](operations-4.md#updateimagepipeline) |
| `UpdateInfrastructureConfiguration` | Updates an infrastructure configuration. | [operations-4.md](operations-4.md#updateinfrastructureconfiguration) |
| `UpdateLifecyclePolicy` | Updates the specified lifecycle policy. | [operations-4.md](operations-4.md#updatelifecyclepolicy) |
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `imagebuilder`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `imagebuilder`. | [shapes-2.md](shapes-2.md) |
