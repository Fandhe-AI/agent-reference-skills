---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_imagebuilder.html
---

# Amazon EC2 Image Builder IAM actions, resources and condition keys (`imagebuilder`)

## Signature / Usage

Use `imagebuilder:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `imagebuilder` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/imagebuilder/latest/userguide/security-iam.html (lines 110-125 of its Markdown twin https://docs.aws.amazon.com/imagebuilder/latest/userguide/security-iam.md, retrieved 2026-12-01, verbatim except for the placeholder braces removed as noted below: a policy example from the service's own documentation):

Adapted (not in the official docs): the Markdown twin wraps 1 placeholder value in this policy in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```json
{
  "Version":"2012-10-17",
  "Id": "IBPolicyId1",
  "Statement": [
    {
      "Sid": "IPAllow",
      "Effect": "Allow",
      "Action": "imagebuilder:GetComponent",
      "Resource": "arn:aws:imagebuilder:*::examplecomponent/*",
      "Condition": {
         "IpAddress": {"aws:SourceIp": "54.240.143.0/24"},
         "NotIpAddress": {"aws:SourceIp": "54.240.143.188/32"} 
      } 
    } 
  ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `imagebuilder:CancelImageCreation` | Grants permission to cancel an image creation | Write | image\* | `aws:ResourceTag/${TagKey}` |
| `imagebuilder:CancelLifecycleExecution` | Grants permission to cancel a lifecycle execution | Write | lifecycleExecution\* | not listed |
| `imagebuilder:CreateComponent` | Grants permission to create a new component | Write | component\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `imagebuilder:CreateContainerRecipe` | Grants permission to create a new Container Recipe | Write | containerRecipe\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `imagebuilder:CreateDistributionConfiguration` | Grants permission to create a new distribution configuration | Write | distributionConfiguration\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `imagebuilder:CreateImage` | Grants permission to create a new image | Write | image\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `imagebuilder:CreateImagePipeline` | Grants permission to create a new image pipeline | Write | imagePipeline\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `imagebuilder:CreateImageRecipe` | Grants permission to create a new Image Recipe | Write | imageRecipe\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `imagebuilder:CreateInfrastructureConfiguration` | Grants permission to create a new infrastructure configuration | Write | infrastructureConfiguration\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `imagebuilder:CreatedResourceTag/${TagKey}`, `imagebuilder:CreatedResourceTagKeys`, `imagebuilder:Ec2MetadataHttpTokens`, `imagebuilder:StatusTopicArn` |
| `imagebuilder:CreateLifecyclePolicy` | Grants permission to create a new lifecycle policy | Write | lifecyclePolicy\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `imagebuilder:LifecyclePolicyResourceType` |
| `imagebuilder:CreateWorkflow` | Grants permission to create a new workflow | Write | workflow\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `imagebuilder:DeleteComponent` | Grants permission to delete a component | Write | component\* | `aws:ResourceTag/${TagKey}` |
| `imagebuilder:DeleteContainerRecipe` | Grants permission to delete a container recipe | Write | containerRecipe\* | `aws:ResourceTag/${TagKey}` |
| `imagebuilder:DeleteDistributionConfiguration` | Grants permission to delete a distribution configuration | Write | distributionConfiguration\* | `aws:ResourceTag/${TagKey}` |
| `imagebuilder:DeleteImage` | Grants permission to delete an image | Write | image\* | `aws:ResourceTag/${TagKey}` |
| `imagebuilder:DeleteImagePipeline` | Grants permission to delete an image pipeline | Write | imagePipeline\* | `aws:ResourceTag/${TagKey}` |
| `imagebuilder:DeleteImageRecipe` | Grants permission to delete an image recipe | Write | imageRecipe\* | `aws:ResourceTag/${TagKey}` |
| `imagebuilder:DeleteInfrastructureConfiguration` | Grants permission to delete an infrastructure configuration | Write | infrastructureConfiguration\* | `aws:ResourceTag/${TagKey}` |
| `imagebuilder:DeleteLifecyclePolicy` | Grants permission to delete a lifecycle policy | Write | lifecyclePolicy\* | `aws:ResourceTag/${TagKey}` |
| `imagebuilder:DeleteWorkflow` | Grants permission to delete a workflow | Write | workflow\* | `aws:ResourceTag/${TagKey}` |
| `imagebuilder:DistributeImage` | Grants permission to distribute an image | Write | image\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `imagebuilder:GetComponent` | Grants permission to view details about a component | Read | component\* | `aws:ResourceTag/${TagKey}` |
| `imagebuilder:GetComponentPolicy` | Grants permission to view the resource policy associated with a component | Read | component\* | `aws:ResourceTag/${TagKey}` |
| `imagebuilder:GetContainerRecipe` | Grants permission to view details about a container recipe | Read | containerRecipe\* | `aws:ResourceTag/${TagKey}` |
| `imagebuilder:GetContainerRecipePolicy` | Grants permission to view the resource policy associated with a container recipe | Read | containerRecipe\* | `aws:ResourceTag/${TagKey}` |
| `imagebuilder:GetDistributionConfiguration` | Grants permission to view details about a distribution configuration | Read | distributionConfiguration\* | `aws:ResourceTag/${TagKey}` |
| `imagebuilder:GetImage` | Grants permission to view details about an image | Read | image\* | `aws:ResourceTag/${TagKey}` |
| `imagebuilder:GetImagePipeline` | Grants permission to view details about an image pipeline | Read | imagePipeline\* | `aws:ResourceTag/${TagKey}` |
| `imagebuilder:GetImagePolicy` | Grants permission to view the resource policy associated with an image | Read | image\* | `aws:ResourceTag/${TagKey}` |
| `imagebuilder:GetImageRecipe` | Grants permission to view details about an image recipe | Read | imageRecipe\* | `aws:ResourceTag/${TagKey}` |
| `imagebuilder:GetImageRecipePolicy` | Grants permission to view the resource policy associated with an image recipe | Read | imageRecipe\* | `aws:ResourceTag/${TagKey}` |
| `imagebuilder:GetInfrastructureConfiguration` | Grants permission to view details about an infrastructure configuration | Read | infrastructureConfiguration\* | `aws:ResourceTag/${TagKey}` |
| `imagebuilder:GetLifecycleExecution` | Grants permission to view details about a lifecycle execution | Read | lifecycleExecution\* | not listed |
| `imagebuilder:GetLifecyclePolicy` | Grants permission to view details about a lifecycle policy | Read | lifecyclePolicy\* | `aws:ResourceTag/${TagKey}` |
| `imagebuilder:GetMarketplaceResource` | Grants permission to retrieve Marketplace provided resource | Read | component\* | `aws:ResourceTag/${TagKey}` |
| `imagebuilder:GetWorkflow` | Grants permission to view details about a workflow | Read | workflow\* | `aws:ResourceTag/${TagKey}` |
| `imagebuilder:GetWorkflowExecution` | Grants permission to view details about a workflow execution | Read | workflowExecution\* | not listed |
| `imagebuilder:GetWorkflowStepExecution` | Grants permission to view details about a workflow step execution | Read | workflowStepExecution\* | not listed |
| `imagebuilder:ImportComponent` | Grants permission to import a new component | Write | component\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `imagebuilder:ImportDiskImage` | Grants permission to import a disk image | Write | imageVersion\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `imagebuilder:ImportVmImage` | Grants permission to import an image | Write | imageVersion\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `imagebuilder:ListComponentBuildVersions` | Grants permission to list the component build versions in your account | List | allComponentBuildVersions\* | not listed |
| `imagebuilder:ListComponents` | Grants permission to list the component versions owned by or shared with your account | List | not listed | not listed |
| `imagebuilder:ListContainerRecipes` | Grants permission to list the container recipes owned by or shared with your account | List | not listed | not listed |
| `imagebuilder:ListDistributionConfigurations` | Grants permission to list the distribution configurations in your account | List | not listed | not listed |
| `imagebuilder:ListImageBuildVersions` | Grants permission to list the image build versions in your account | List | allImageBuildVersions\* | not listed |
| `imagebuilder:ListImagePackages` | Grants permission to return a list of packages installed on the specified image | List | image\* | `aws:ResourceTag/${TagKey}` |
| `imagebuilder:ListImagePipelineImages` | Grants permission to return a list of images created by the specified pipeline | List | imagePipeline\* | `aws:ResourceTag/${TagKey}` |
| `imagebuilder:ListImagePipelines` | Grants permission to list the image pipelines in your account | List | not listed | not listed |
| `imagebuilder:ListImageRecipes` | Grants permission to list the image recipes owned by or shared with your account | List | not listed | not listed |
| `imagebuilder:ListImageScanFindingAggregations` | Grants permission to list aggregations on the image scan findings in your account | List | image, imagePipeline | `aws:ResourceTag/${TagKey}` |
| `imagebuilder:ListImageScanFindings` | Grants permission to list the image scan findings for the images in your account | List | image, imagePipeline | `aws:ResourceTag/${TagKey}` |
| `imagebuilder:ListImages` | Grants permission to list the image versions owned by or shared with your account | List | not listed | not listed |
| `imagebuilder:ListInfrastructureConfigurations` | Grants permission to list the infrastructure configurations in your account | List | not listed | not listed |
| `imagebuilder:ListLifecycleExecutionResources` | Grants permission to list resources for the specified lifecycle execution | List | lifecycleExecution\* | not listed |
| `imagebuilder:ListLifecycleExecutions` | Grants permission to list lifecycle executions for the specified resource | List | image, lifecyclePolicy | `aws:ResourceTag/${TagKey}` |
| `imagebuilder:ListLifecyclePolicies` | Grants permission to list the lifecycle policies in your account | List | not listed | not listed |
| `imagebuilder:ListTagsForResource` | Grants permission to list tags for an Image Builder resource | Read | component, containerRecipe, distributionConfiguration, image, imagePipeline, imageRecipe, infrastructureConfiguration, lifecyclePolicy, workflow | `aws:ResourceTag/${TagKey}` |
| `imagebuilder:ListWaitingWorkflowSteps` | Grants permission to list waiting workflow steps for the caller account | List | not listed | not listed |
| `imagebuilder:ListWorkflowBuildVersions` | Grants permission to list the workflow build versions in your account | List | allWorkflowBuildVersions\* | not listed |
| `imagebuilder:ListWorkflowExecutions` | Grants permission to list workflow executions for the specified image | List | image\* | `aws:ResourceTag/${TagKey}` |
| `imagebuilder:ListWorkflowStepExecutions` | Grants permission to list workflow step executions for the specified workflow | List | workflowExecution\* | not listed |
| `imagebuilder:ListWorkflows` | Grants permission to list the workflow versions owned by or shared with your account | List | not listed | not listed |
| `imagebuilder:PutComponentPolicy` | Grants permission to set the resource policy associated with a component | Permissions management, Write | component\* | `aws:ResourceTag/${TagKey}` |
| `imagebuilder:PutContainerRecipePolicy` | Grants permission to set the resource policy associated with a container recipe | Permissions management, Write | containerRecipe\* | `aws:ResourceTag/${TagKey}` |
| `imagebuilder:PutImagePolicy` | Grants permission to set the resource policy associated with an image | Permissions management, Write | image\* | `aws:ResourceTag/${TagKey}` |
| `imagebuilder:PutImageRecipePolicy` | Grants permission to set the resource policy associated with an image recipe | Permissions management, Write | imageRecipe\* | `aws:ResourceTag/${TagKey}` |
| `imagebuilder:RetryImage` | Grants permission to retry an image creation | Write | image\* | `aws:ResourceTag/${TagKey}` |
| `imagebuilder:SendWorkflowStepAction` | Grants permission to send an action to a workflow step | Write | image\*, workflowStepExecution\* | `aws:ResourceTag/${TagKey}` |
| `imagebuilder:StartImagePipelineExecution` | Grants permission to create a new image from a pipeline | Write | imagePipeline\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `imagebuilder:StartResourceStateUpdate` | Grants permission to start a state update for the specified resource | Write | image\* | `aws:ResourceTag/${TagKey}` |
| `imagebuilder:TagResource` | Grants permission to tag an Image Builder resource | Tagging, Write | component, containerRecipe, distributionConfiguration, image, imagePipeline, imageRecipe, infrastructureConfiguration, lifecyclePolicy, workflow | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `imagebuilder:UntagResource` | Grants permission to untag an Image Builder resource | Tagging, Write | component, containerRecipe, distributionConfiguration, image, imagePipeline, imageRecipe, infrastructureConfiguration, lifecyclePolicy, workflow | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `imagebuilder:UpdateDistributionConfiguration` | Grants permission to update an existing distribution configuration | Write | distributionConfiguration\* | `aws:ResourceTag/${TagKey}` |
| `imagebuilder:UpdateImagePipeline` | Grants permission to update an existing image pipeline | Write | imagePipeline\* | `aws:ResourceTag/${TagKey}` |
| `imagebuilder:UpdateInfrastructureConfiguration` | Grants permission to update an existing infrastructure configuration | Write | infrastructureConfiguration\* | `aws:ResourceTag/${TagKey}`, `imagebuilder:CreatedResourceTag/${TagKey}`, `imagebuilder:CreatedResourceTagKeys`, `imagebuilder:Ec2MetadataHttpTokens`, `imagebuilder:StatusTopicArn` |
| `imagebuilder:UpdateLifecyclePolicy` | Grants permission to update an existing lifecycle policy | Write | lifecyclePolicy\* | `aws:ResourceTag/${TagKey}`, `imagebuilder:LifecyclePolicyResourceType` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `allComponentBuildVersions` | `arn:${Partition}:imagebuilder:${Region}:${Account}:component/${ComponentName}/${ComponentVersion}/*` | not listed |
| `allImageBuildVersions` | `arn:${Partition}:imagebuilder:${Region}:${Account}:image/${ImageName}/${ImageVersion}/*` | not listed |
| `allWorkflowBuildVersions` | `arn:${Partition}:imagebuilder:${Region}:${Account}:workflow/${WorkflowType}/${WorkflowName}/${WorkflowVersion}/*` | not listed |
| `component` | `arn:${Partition}:imagebuilder:${Region}:${Account}:component/${ComponentName}/${ComponentVersion}/${ComponentBuildVersion}` | `aws:ResourceTag/${TagKey}` |
| `containerRecipe` | `arn:${Partition}:imagebuilder:${Region}:${Account}:container-recipe/${ContainerRecipeName}/${ContainerRecipeVersion}` | `aws:ResourceTag/${TagKey}` |
| `distributionConfiguration` | `arn:${Partition}:imagebuilder:${Region}:${Account}:distribution-configuration/${DistributionConfigurationName}` | `aws:ResourceTag/${TagKey}` |
| `image` | `arn:${Partition}:imagebuilder:${Region}:${Account}:image/${ImageName}/${ImageVersion}/${ImageBuildVersion}` | `aws:ResourceTag/${TagKey}` |
| `imagePipeline` | `arn:${Partition}:imagebuilder:${Region}:${Account}:image-pipeline/${ImagePipelineName}` | `aws:ResourceTag/${TagKey}` |
| `imageRecipe` | `arn:${Partition}:imagebuilder:${Region}:${Account}:image-recipe/${ImageRecipeName}/${ImageRecipeVersion}` | `aws:ResourceTag/${TagKey}` |
| `imageVersion` | `arn:${Partition}:imagebuilder:${Region}:${Account}:image/${ImageName}/${ImageVersion}` | `aws:ResourceTag/${TagKey}` |
| `infrastructureConfiguration` | `arn:${Partition}:imagebuilder:${Region}:${Account}:infrastructure-configuration/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `lifecycleExecution` | `arn:${Partition}:imagebuilder:${Region}:${Account}:lifecycle-execution/${LifecycleExecutionId}` | not listed |
| `lifecyclePolicy` | `arn:${Partition}:imagebuilder:${Region}:${Account}:lifecycle-policy/${LifecyclePolicyName}` | `aws:ResourceTag/${TagKey}` |
| `workflow` | `arn:${Partition}:imagebuilder:${Region}:${Account}:workflow/${WorkflowType}/${WorkflowName}/${WorkflowVersion}/${WorkflowBuildVersion}` | `aws:ResourceTag/${TagKey}` |
| `workflowExecution` | `arn:${Partition}:imagebuilder:${Region}:${Account}:workflow-execution/${WorkflowExecutionId}` | not listed |
| `workflowStepExecution` | `arn:${Partition}:imagebuilder:${Region}:${Account}:workflow-step-execution/${WorkflowStepExecutionId}` | not listed |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the presence of tag key-value pairs in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by tag key-value pairs attached to the resource | String |
| `aws:TagKeys` | Filters access by the presence of tag keys in the request | ArrayOfString |
| `imagebuilder:CreatedResourceTag/${TagKey}` | Filters access by the tag key-value pairs attached to the resource created by Image Builder | String |
| `imagebuilder:CreatedResourceTagKeys` | Filters access by the presence of tag keys in the request | ArrayOfString |
| `imagebuilder:Ec2MetadataHttpTokens` | Filters access by the EC2 Instance Metadata HTTP Token Requirement specified in the request | String |
| `imagebuilder:LifecyclePolicyResourceType` | Filters access by the Lifecycle Policy Resource Type specified in the request | String |
| `imagebuilder:StatusTopicArn` | Filters access by the SNS Topic Arn in the request to which terminal state notifications will be published | ARN |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CancelImageCreation` | not listed | `imagebuilder:CancelImageCreation` |
| `CancelLifecycleExecution` | not listed | `imagebuilder:CancelLifecycleExecution` |
| `CreateComponent` | not listed | `imagebuilder:CreateComponent`, `imagebuilder:TagResource` |
| `CreateContainerRecipe` | not listed | `imagebuilder:CreateContainerRecipe`, `imagebuilder:GetComponent`, `imagebuilder:GetImage`, `imagebuilder:TagResource` |
| `CreateDistributionConfiguration` | not listed | `imagebuilder:CreateDistributionConfiguration`, `imagebuilder:TagResource`, `iam:PassRole` |
| `CreateImage` | not listed | `imagebuilder:CreateImage`, `imagebuilder:GetContainerRecipe`, `imagebuilder:GetDistributionConfiguration`, `imagebuilder:GetImageRecipe`, `imagebuilder:GetInfrastructureConfiguration`, `imagebuilder:GetWorkflow`, `imagebuilder:TagResource`, `iam:PassRole` |
| `CreateImagePipeline` | not listed | `imagebuilder:CreateImagePipeline`, `imagebuilder:GetContainerRecipe`, `imagebuilder:GetDistributionConfiguration`, `imagebuilder:GetImageRecipe`, `imagebuilder:GetInfrastructureConfiguration`, `imagebuilder:GetWorkflow`, `imagebuilder:TagResource`, `iam:PassRole` |
| `CreateImageRecipe` | not listed | `imagebuilder:CreateImageRecipe`, `imagebuilder:GetComponent`, `imagebuilder:GetImage`, `imagebuilder:TagResource` |
| `CreateInfrastructureConfiguration` | not listed | `imagebuilder:CreateInfrastructureConfiguration`, `imagebuilder:TagResource`, `iam:GetInstanceProfile`, `iam:PassRole` |
| `CreateLifecyclePolicy` | not listed | `imagebuilder:CreateLifecyclePolicy`, `imagebuilder:TagResource`, `iam:PassRole` |
| `CreateWorkflow` | not listed | `imagebuilder:CreateWorkflow`, `imagebuilder:TagResource` |
| `DeleteComponent` | not listed | `imagebuilder:DeleteComponent` |
| `DeleteContainerRecipe` | not listed | `imagebuilder:DeleteContainerRecipe` |
| `DeleteDistributionConfiguration` | not listed | `imagebuilder:DeleteDistributionConfiguration` |
| `DeleteImage` | not listed | `imagebuilder:DeleteImage` |
| `DeleteImagePipeline` | not listed | `imagebuilder:DeleteImagePipeline` |
| `DeleteImageRecipe` | not listed | `imagebuilder:DeleteImageRecipe` |
| `DeleteInfrastructureConfiguration` | not listed | `imagebuilder:DeleteInfrastructureConfiguration` |
| `DeleteLifecyclePolicy` | not listed | `imagebuilder:DeleteLifecyclePolicy` |
| `DeleteWorkflow` | not listed | `imagebuilder:DeleteWorkflow` |
| `DistributeImage` | not listed | `imagebuilder:DistributeImage`, `imagebuilder:GetDistributionConfiguration`, `imagebuilder:GetImage`, `imagebuilder:TagResource`, `iam:PassRole` |
| `GetComponent` | not listed | `imagebuilder:GetComponent` |
| `GetComponentPolicy` | not listed | `imagebuilder:GetComponentPolicy` |
| `GetContainerRecipe` | not listed | `imagebuilder:GetContainerRecipe` |
| `GetContainerRecipePolicy` | not listed | `imagebuilder:GetContainerRecipePolicy` |
| `GetDistributionConfiguration` | not listed | `imagebuilder:GetDistributionConfiguration` |
| `GetImage` | not listed | `imagebuilder:GetImage` |
| `GetImagePipeline` | not listed | `imagebuilder:GetImagePipeline` |
| `GetImagePolicy` | not listed | `imagebuilder:GetImagePolicy` |
| `GetImageRecipe` | not listed | `imagebuilder:GetImageRecipe` |
| `GetImageRecipePolicy` | not listed | `imagebuilder:GetImageRecipePolicy` |
| `GetInfrastructureConfiguration` | not listed | `imagebuilder:GetInfrastructureConfiguration` |
| `GetLifecycleExecution` | not listed | `imagebuilder:GetLifecycleExecution` |
| `GetLifecyclePolicy` | not listed | `imagebuilder:GetLifecyclePolicy` |
| `GetMarketplaceResource` | not listed | `imagebuilder:GetMarketplaceResource` |
| `GetWorkflow` | not listed | `imagebuilder:GetWorkflow` |
| `GetWorkflowExecution` | not listed | `imagebuilder:GetWorkflowExecution` |
| `GetWorkflowStepExecution` | not listed | `imagebuilder:GetWorkflowStepExecution` |
| `ImportComponent` | not listed | `imagebuilder:ImportComponent`, `imagebuilder:TagResource` |
| `ImportDiskImage` | not listed | `imagebuilder:GetInfrastructureConfiguration`, `imagebuilder:ImportDiskImage`, `imagebuilder:TagResource`, `iam:PassRole` |
| `ImportVmImage` | not listed | `imagebuilder:ImportVmImage`, `imagebuilder:TagResource` |
| `ListComponentBuildVersions` | not listed | `imagebuilder:ListComponentBuildVersions` |
| `ListComponents` | not listed | `imagebuilder:ListComponents` |
| `ListContainerRecipes` | not listed | `imagebuilder:ListContainerRecipes` |
| `ListDistributionConfigurations` | not listed | `imagebuilder:ListDistributionConfigurations` |
| `ListImageBuildVersions` | not listed | `imagebuilder:ListImageBuildVersions` |
| `ListImagePackages` | not listed | `imagebuilder:ListImagePackages` |
| `ListImagePipelineImages` | not listed | `imagebuilder:ListImagePipelineImages` |
| `ListImagePipelines` | not listed | `imagebuilder:ListImagePipelines` |
| `ListImageRecipes` | not listed | `imagebuilder:ListImageRecipes` |
| `ListImageScanFindingAggregations` | not listed | `imagebuilder:ListImageScanFindingAggregations` |
| `ListImageScanFindings` | not listed | `imagebuilder:ListImageScanFindings` |
| `ListImages` | not listed | `imagebuilder:ListImages` |
| `ListInfrastructureConfigurations` | not listed | `imagebuilder:ListInfrastructureConfigurations` |
| `ListLifecycleExecutionResources` | not listed | `imagebuilder:ListLifecycleExecutionResources` |
| `ListLifecycleExecutions` | not listed | `imagebuilder:ListLifecycleExecutions` |
| `ListLifecyclePolicies` | not listed | `imagebuilder:ListLifecyclePolicies` |
| `ListTagsForResource` | not listed | `imagebuilder:ListTagsForResource` |
| `ListWaitingWorkflowSteps` | not listed | `imagebuilder:ListWaitingWorkflowSteps` |
| `ListWorkflowBuildVersions` | not listed | `imagebuilder:ListWorkflowBuildVersions` |
| `ListWorkflowExecutions` | not listed | `imagebuilder:ListWorkflowExecutions` |
| `ListWorkflowStepExecutions` | not listed | `imagebuilder:ListWorkflowStepExecutions` |
| `ListWorkflows` | not listed | `imagebuilder:ListWorkflows` |
| `PutComponentPolicy` | not listed | `imagebuilder:PutComponentPolicy` |
| `PutContainerRecipePolicy` | not listed | `imagebuilder:PutContainerRecipePolicy` |
| `PutImagePolicy` | not listed | `imagebuilder:PutImagePolicy` |
| `PutImageRecipePolicy` | not listed | `imagebuilder:PutImageRecipePolicy` |
| `RetryImage` | not listed | `imagebuilder:RetryImage` |
| `SendWorkflowStepAction` | not listed | `imagebuilder:SendWorkflowStepAction` |
| `StartImagePipelineExecution` | not listed | `imagebuilder:StartImagePipelineExecution`, `imagebuilder:TagResource` |
| `StartResourceStateUpdate` | not listed | `imagebuilder:StartResourceStateUpdate`, `iam:PassRole` |
| `TagResource` | not listed | `imagebuilder:TagResource` |
| `UntagResource` | not listed | `imagebuilder:UntagResource` |
| `UpdateDistributionConfiguration` | not listed | `imagebuilder:UpdateDistributionConfiguration`, `iam:PassRole` |
| `UpdateImagePipeline` | not listed | `imagebuilder:GetContainerRecipe`, `imagebuilder:GetDistributionConfiguration`, `imagebuilder:GetImageRecipe`, `imagebuilder:GetInfrastructureConfiguration`, `imagebuilder:GetWorkflow`, `imagebuilder:TagResource`, `imagebuilder:UpdateImagePipeline`, `iam:PassRole` |
| `UpdateInfrastructureConfiguration` | not listed | `imagebuilder:UpdateInfrastructureConfiguration`, `iam:GetInstanceProfile`, `iam:PassRole` |
| `UpdateLifecyclePolicy` | not listed | `imagebuilder:UpdateLifecyclePolicy`, `iam:PassRole` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_imagebuilder.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/imagebuilder/latest/userguide/security-iam.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/imagebuilder/latest/userguide/security-iam.md). The policy example in Signature / Usage is copied from this page of the service's own documentation with the change described in the next line (code in the AWS documentation: MIT-0).
- Adapted from the official docs: in lines 110-125 the Markdown twin wraps 1 placeholder value of the policy example in double curly braces (for example `{{examplecomponent}}`); only the braces were removed, leaving the values unchanged.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
