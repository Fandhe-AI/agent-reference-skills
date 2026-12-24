---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_cleanroomsml.html
---

# AWS Clean Rooms ML IAM actions, resources and condition keys (`cleanrooms-ml`)

## Signature / Usage

Use `cleanrooms-ml:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `cleanrooms-ml` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/clean-rooms/latest/userguide/ml-behaviors.html (lines 26-47 of its Markdown twin https://docs.aws.amazon.com/clean-rooms/latest/userguide/ml-behaviors.md, retrieved 2026-12-24, verbatim except for the placeholder braces removed as noted below: a resource-based policy example, not an identity-based policy, from the service's own documentation):

Adapted (not in the official docs): the Markdown twin wraps 7 placeholder values in this policy in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "Clean-Rooms-CAMA-ID",
            "Effect": "Allow",
            "Principal": {
                "AWS": [
                    "111122223333" 
                ]
            },
            "Action": [
                "cleanrooms-ml:StartAudienceGenerationJob"
            ],
            "Resource": [
                "arn:aws:cleanrooms-ml:us-east-1:444455556666:configured-audience-model/id",
                "arn:aws:cleanrooms-ml:us-east-1:444455556666:audience-generation-job/*"
            ],
            "Condition":{"StringEquals":{"cleanrooms-ml:CollaborationId":"UUID"}}
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `cleanrooms-ml:CancelTrainedModel` | Grants permission to cancel a trained model | Write | TrainedModel\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `cleanrooms-ml:CancelTrainedModelInferenceJob` | Grants permission to cancel a trained model inference job | Write | TrainedModelInferenceJob\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `cleanrooms-ml:CreateAudienceModel` | Grants permission to create an audience model | Write | trainingdataset\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `cleanrooms-ml:CreateConfiguredAudienceModel` | Grants permission to create a configured audience model | Write | audiencemodel\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `cleanrooms-ml:CreateConfiguredModelAlgorithm` | Grants permission to create a configured model algorithm | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `cleanrooms-ml:CreateConfiguredModelAlgorithmAssociation` | Grants permission to create a configured model algorithm association | Write | ConfiguredModelAlgorithm\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `cleanrooms-ml:CreateMLInputChannel` | Grants permission to create an ML input channel | Write | ConfiguredModelAlgorithmAssociation\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `cleanrooms-ml:CreateTrainedModel` | Grants permission to create a trained model | Write | ConfiguredModelAlgorithmAssociation\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `cleanrooms-ml:CreateTrainingDataset` | Grants permission to create a training dataset, or seed audience. In Clean Rooms ML, the TrainingDataset is metadata that points to a Glue table, which is read only during AudienceModel creation | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `cleanrooms-ml:DeleteAudienceGenerationJob` | Grants permission to delete the specified audience generation job, and removes all data associated with the job | Write | audiencegenerationjob\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `cleanrooms-ml:DeleteAudienceModel` | Grants permission to delete the specified audience generation job, and removes all data associated with the job | Write | audiencemodel\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `cleanrooms-ml:DeleteConfiguredAudienceModel` | Grants permission to delete the specified configured audience model | Write | configuredaudiencemodel\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `cleanrooms-ml:DeleteConfiguredAudienceModelPolicy` | Grants permission to delete the specified configured audience model policy | Write | configuredaudiencemodel\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `cleanrooms-ml:DeleteConfiguredModelAlgorithm` | Grants permission to delete a configured model algorithm | Write | ConfiguredModelAlgorithm\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `cleanrooms-ml:DeleteConfiguredModelAlgorithmAssociation` | Grants permission to delete a configured model algorithm association | Write | ConfiguredModelAlgorithmAssociation\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `cleanrooms-ml:DeleteMLConfiguration` | Grants permission to delete an ML configuration | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `cleanrooms-ml:DeleteMLInputChannelData` | Grants permission to delete all data associated with the ML input channel | Write | MLInputChannel\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `cleanrooms-ml:DeleteTrainedModelOutput` | Grants permission to delete all output associated with the trained model | Write | TrainedModel\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `cleanrooms-ml:DeleteTrainingDataset` | Grants permission to delete a training dataset | Write | trainingdataset\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `cleanrooms-ml:GetAudienceGenerationJob` | Grants permission to return information about an audience generation job | Read | audiencegenerationjob\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `cleanrooms-ml:GetAudienceModel` | Grants permission to return information about an audience model | Read | audiencemodel\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `cleanrooms-ml:GetCollaborationConfiguredModelAlgorithmAssociation` | Grants permission to return information about a configured model algorithm association created by any member in the collaboration | Read | ConfiguredModelAlgorithmAssociation\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `cleanrooms-ml:CollaborationId` |
| `cleanrooms-ml:GetCollaborationMLInputChannel` | Grants permission to return information about an ML input channel created by any member in the collaboration | Read | MLInputChannel\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `cleanrooms-ml:CollaborationId` |
| `cleanrooms-ml:GetCollaborationTrainedModel` | Grants permission to return information about a trained model created by any member in the collaboration | Read | TrainedModel\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `cleanrooms-ml:CollaborationId` |
| `cleanrooms-ml:GetConfiguredAudienceModel` | Grants permission to return information about a configured audience model | Read | configuredaudiencemodel\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `cleanrooms-ml:GetConfiguredAudienceModelPolicy` | Grants permission to return information about a configured audience model policy | Read | configuredaudiencemodel\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `cleanrooms-ml:GetConfiguredModelAlgorithm` | Grants permission to return information about a configured model algorithm | Read | ConfiguredModelAlgorithm\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `cleanrooms-ml:GetConfiguredModelAlgorithmAssociation` | Grants permission to return information about a configured model algorithm association | Read | ConfiguredModelAlgorithmAssociation\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `cleanrooms-ml:GetMLConfiguration` | Grants permission to return information about an ML configuration | Read | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `cleanrooms-ml:GetMLInputChannel` | Grants permission to return information about an ML input channel | Read | MLInputChannel\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `cleanrooms-ml:GetTrainedModel` | Grants permission to return information about a trained model | Read | TrainedModel\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `cleanrooms-ml:GetTrainedModelInferenceJob` | Grants permission to return information about a trained model inference job | Read | TrainedModelInferenceJob\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `cleanrooms-ml:GetTrainingDataset` | Grants permission to return information about a training dataset | Read | trainingdataset\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `cleanrooms-ml:ListAudienceExportJobs` | Grants permission to return a list of the audience export jobs | List | audiencegenerationjob | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `cleanrooms-ml:ListAudienceGenerationJobs` | Grants permission to return a list of audience generation jobs | List | configuredaudiencemodel | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `cleanrooms-ml:ListAudienceModels` | Grants permission to return a list of audience models | List | not listed | not listed |
| `cleanrooms-ml:ListCollaborationConfiguredModelAlgorithmAssociations` | Grants permission to return a list of configured model algorithms created by any member in the collaboration | List | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys`, `cleanrooms-ml:CollaborationId` |
| `cleanrooms-ml:ListCollaborationMLInputChannels` | Grants permission to return a list of ML input channels created by any member in the collaboration | List | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys`, `cleanrooms-ml:CollaborationId` |
| `cleanrooms-ml:ListCollaborationTrainedModelExportJobs` | Grants permission to return a list of trained model export jobs started by any member in the collaboration | List | TrainedModel\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `cleanrooms-ml:CollaborationId` |
| `cleanrooms-ml:ListCollaborationTrainedModelInferenceJobs` | Grants permission to return a list of trained model inference jobs started by any member in the collaboration | List | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys`, `cleanrooms-ml:CollaborationId` |
| `cleanrooms-ml:ListCollaborationTrainedModels` | Grants permission to return a list of trained models created by any member in the collaboration | List | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys`, `cleanrooms-ml:CollaborationId` |
| `cleanrooms-ml:ListConfiguredAudienceModels` | Grants permission to return a list of configured audience models | List | not listed | not listed |
| `cleanrooms-ml:ListConfiguredModelAlgorithmAssociations` | Grants permission to return a list of configured model algorithm associations | List | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `cleanrooms-ml:ListConfiguredModelAlgorithms` | Grants permission to return a list of configured model algorithms | List | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `cleanrooms-ml:ListMLInputChannels` | Grants permission to return a list of ML input channels | List | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `cleanrooms-ml:ListTagsForResource` | Grants permission to return a list of tags for a provided resource | List | audiencegenerationjob, audiencemodel, configuredaudiencemodel, trainingdataset | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `cleanrooms-ml:ListTrainedModelInferenceJobs` | Grants permission to return a list of trained model inference jobs | List | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `cleanrooms-ml:ListTrainedModelVersions` | Grants permission to return a list of trained model versions | List | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `cleanrooms-ml:ListTrainedModels` | Grants permission to return a list of trained models | List | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `cleanrooms-ml:ListTrainingDatasets` | Grants permission to return a list of training datasets | List | not listed | not listed |
| `cleanrooms-ml:PutConfiguredAudienceModelPolicy` | Grants permission to create or update the resource policy for a configured audience model | Permissions management, Write | configuredaudiencemodel\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms-ml:PutMLConfiguration` | Grants permission to put an ML configuration | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `cleanrooms-ml:StartAudienceExportJob` | Grants permission to export an audience of a specified size after you have generated an audience | Write | audiencegenerationjob\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `cleanrooms-ml:StartAudienceGenerationJob` | Grants permission to start the audience generation job | Write | configuredaudiencemodel\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `cleanrooms-ml:CollaborationId` |
| `cleanrooms-ml:StartTrainedModelExportJob` | Grants permission to start a trained model export job | Write | TrainedModel\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `cleanrooms-ml:StartTrainedModelInferenceJob` | Grants permission to start a trained model inference job | Write | ConfiguredModelAlgorithmAssociation\*, MLInputChannel\*, TrainedModel\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `cleanrooms-ml:TagResource` | Grants permission to tag a specific resource | Tagging, Write | ConfiguredModelAlgorithm, ConfiguredModelAlgorithmAssociation, MLInputChannel, TrainedModel, TrainedModelInferenceJob, audiencegenerationjob, audiencemodel, configuredaudiencemodel, trainingdataset | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `cleanrooms-ml:UnTagResource` | Grants permission to untag a specific resource | Tagging, Write | ConfiguredModelAlgorithm, ConfiguredModelAlgorithmAssociation, MLInputChannel, TrainedModel, TrainedModelInferenceJob, audiencegenerationjob, audiencemodel, configuredaudiencemodel, trainingdataset | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `cleanrooms-ml:UpdateConfiguredAudienceModel` | Grants permission to update a configured audience model. | Write | audiencemodel, configuredaudiencemodel\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `ConfiguredModelAlgorithm` | `arn:${Partition}:cleanrooms-ml:${Region}:${Account}:configured-model-algorithm/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `ConfiguredModelAlgorithmAssociation` | `arn:${Partition}:cleanrooms-ml:${Region}:${Account}:membership/${MembershipId}/configured-model-algorithm-association/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `MLInputChannel` | `arn:${Partition}:cleanrooms-ml:${Region}:${Account}:membership/${MembershipId}/ml-input-channel/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `TrainedModel` | `arn:${Partition}:cleanrooms-ml:${Region}:${Account}:membership/${MembershipId}/trained-model/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `TrainedModelInferenceJob` | `arn:${Partition}:cleanrooms-ml:${Region}:${Account}:membership/${MembershipId}/trained-model-inference-job/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `audiencegenerationjob` | `arn:${Partition}:cleanrooms-ml:${Region}:${Account}:audience-generation-job/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `audiencemodel` | `arn:${Partition}:cleanrooms-ml:${Region}:${Account}:audience-model/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `configuredaudiencemodel` | `arn:${Partition}:cleanrooms-ml:${Region}:${Account}:configured-audience-model/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `trainingdataset` | `arn:${Partition}:cleanrooms-ml:${Region}:${Account}:training-dataset/${ResourceId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the presence of tag key-value pairs in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by tag key-value pairs attached to the resource | String |
| `aws:TagKeys` | Filters access by the presence of tag keys in the request | ArrayOfString |
| `cleanrooms-ml:CollaborationId` | Filters access by Clean rooms collaboration id | String |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CancelTrainedModel` | not listed | `cleanrooms-ml:CancelTrainedModel` |
| `CancelTrainedModelInferenceJob` | not listed | `cleanrooms-ml:CancelTrainedModelInferenceJob` |
| `CreateAudienceModel` | not listed | `cleanrooms-ml:CreateAudienceModel`, `cleanrooms-ml:TagResource` |
| `CreateConfiguredAudienceModel` | not listed | `cleanrooms-ml:CreateConfiguredAudienceModel`, `cleanrooms-ml:TagResource`, `iam:PassRole` |
| `CreateConfiguredModelAlgorithm` | not listed | `cleanrooms-ml:CreateConfiguredModelAlgorithm`, `cleanrooms-ml:TagResource`, `iam:PassRole` |
| `CreateConfiguredModelAlgorithmAssociation` | not listed | `cleanrooms-ml:CreateConfiguredModelAlgorithmAssociation`, `cleanrooms-ml:TagResource` |
| `CreateMLInputChannel` | not listed | `cleanrooms-ml:CreateMLInputChannel`, `cleanrooms-ml:TagResource`, `iam:PassRole` |
| `CreateTrainedModel` | not listed | `cleanrooms-ml:CreateTrainedModel`, `cleanrooms-ml:TagResource` |
| `CreateTrainingDataset` | not listed | `cleanrooms-ml:CreateTrainingDataset`, `cleanrooms-ml:TagResource`, `iam:PassRole` |
| `DeleteAudienceGenerationJob` | not listed | `cleanrooms-ml:DeleteAudienceGenerationJob` |
| `DeleteAudienceModel` | not listed | `cleanrooms-ml:DeleteAudienceModel` |
| `DeleteConfiguredAudienceModel` | not listed | `cleanrooms-ml:DeleteConfiguredAudienceModel` |
| `DeleteConfiguredAudienceModelPolicy` | not listed | `cleanrooms-ml:DeleteConfiguredAudienceModelPolicy` |
| `DeleteConfiguredModelAlgorithm` | not listed | `cleanrooms-ml:DeleteConfiguredModelAlgorithm` |
| `DeleteConfiguredModelAlgorithmAssociation` | not listed | `cleanrooms-ml:DeleteConfiguredModelAlgorithmAssociation` |
| `DeleteMLConfiguration` | not listed | `cleanrooms-ml:DeleteMLConfiguration` |
| `DeleteMLInputChannelData` | not listed | `cleanrooms-ml:DeleteMLInputChannelData` |
| `DeleteTrainedModelOutput` | not listed | `cleanrooms-ml:DeleteTrainedModelOutput` |
| `DeleteTrainingDataset` | not listed | `cleanrooms-ml:DeleteTrainingDataset` |
| `GetAudienceGenerationJob` | not listed | `cleanrooms-ml:GetAudienceGenerationJob` |
| `GetAudienceModel` | not listed | `cleanrooms-ml:GetAudienceModel` |
| `GetCollaborationConfiguredModelAlgorithmAssociation` | not listed | `cleanrooms-ml:GetCollaborationConfiguredModelAlgorithmAssociation` |
| `GetCollaborationMLInputChannel` | not listed | `cleanrooms-ml:GetCollaborationMLInputChannel` |
| `GetCollaborationTrainedModel` | not listed | `cleanrooms-ml:GetCollaborationTrainedModel` |
| `GetConfiguredAudienceModel` | not listed | `cleanrooms-ml:GetConfiguredAudienceModel` |
| `GetConfiguredAudienceModelPolicy` | not listed | `cleanrooms-ml:GetConfiguredAudienceModelPolicy` |
| `GetConfiguredModelAlgorithm` | not listed | `cleanrooms-ml:GetConfiguredModelAlgorithm` |
| `GetConfiguredModelAlgorithmAssociation` | not listed | `cleanrooms-ml:GetConfiguredModelAlgorithmAssociation` |
| `GetMLConfiguration` | not listed | `cleanrooms-ml:GetMLConfiguration` |
| `GetMLInputChannel` | not listed | `cleanrooms-ml:GetMLInputChannel` |
| `GetTrainedModel` | not listed | `cleanrooms-ml:GetTrainedModel` |
| `GetTrainedModelInferenceJob` | not listed | `cleanrooms-ml:GetTrainedModelInferenceJob` |
| `GetTrainingDataset` | not listed | `cleanrooms-ml:GetTrainingDataset` |
| `ListAudienceExportJobs` | not listed | `cleanrooms-ml:ListAudienceExportJobs` |
| `ListAudienceGenerationJobs` | not listed | `cleanrooms-ml:ListAudienceGenerationJobs` |
| `ListAudienceModels` | not listed | `cleanrooms-ml:ListAudienceModels` |
| `ListCollaborationConfiguredModelAlgorithmAssociations` | not listed | `cleanrooms-ml:ListCollaborationConfiguredModelAlgorithmAssociations` |
| `ListCollaborationMLInputChannels` | not listed | `cleanrooms-ml:ListCollaborationMLInputChannels` |
| `ListCollaborationTrainedModelExportJobs` | not listed | `cleanrooms-ml:ListCollaborationTrainedModelExportJobs` |
| `ListCollaborationTrainedModelInferenceJobs` | not listed | `cleanrooms-ml:ListCollaborationTrainedModelInferenceJobs` |
| `ListCollaborationTrainedModels` | not listed | `cleanrooms-ml:ListCollaborationTrainedModels` |
| `ListConfiguredAudienceModels` | not listed | `cleanrooms-ml:ListConfiguredAudienceModels` |
| `ListConfiguredModelAlgorithmAssociations` | not listed | `cleanrooms-ml:ListConfiguredModelAlgorithmAssociations` |
| `ListConfiguredModelAlgorithms` | not listed | `cleanrooms-ml:ListConfiguredModelAlgorithms` |
| `ListMLInputChannels` | not listed | `cleanrooms-ml:ListMLInputChannels` |
| `ListTagsForResource` | not listed | `cleanrooms-ml:ListTagsForResource` |
| `ListTrainedModelInferenceJobs` | not listed | `cleanrooms-ml:ListTrainedModelInferenceJobs` |
| `ListTrainedModelVersions` | not listed | `cleanrooms-ml:ListTrainedModelVersions` |
| `ListTrainedModels` | not listed | `cleanrooms-ml:ListTrainedModels` |
| `ListTrainingDatasets` | not listed | `cleanrooms-ml:ListTrainingDatasets` |
| `PutConfiguredAudienceModelPolicy` | not listed | `cleanrooms-ml:PutConfiguredAudienceModelPolicy` |
| `PutMLConfiguration` | not listed | `cleanrooms-ml:PutMLConfiguration`, `iam:PassRole` |
| `StartAudienceExportJob` | not listed | `cleanrooms-ml:StartAudienceExportJob` |
| `StartAudienceGenerationJob` | not listed | `cleanrooms-ml:StartAudienceGenerationJob`, `cleanrooms-ml:TagResource`, `iam:PassRole` |
| `StartTrainedModelExportJob` | not listed | `cleanrooms-ml:StartTrainedModelExportJob` |
| `StartTrainedModelInferenceJob` | not listed | `cleanrooms-ml:StartTrainedModelInferenceJob`, `cleanrooms-ml:TagResource` |
| `TagResource` | not listed | `cleanrooms-ml:TagResource` |
| `UntagResource` | not listed | `cleanrooms-ml:UnTagResource` |
| `UpdateConfiguredAudienceModel` | not listed | `cleanrooms-ml:UpdateConfiguredAudienceModel`, `iam:PassRole` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_cleanroomsml.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/clean-rooms/latest/userguide/ml-behaviors.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/clean-rooms/latest/userguide/ml-behaviors.md). The policy example in Signature / Usage (a resource-based policy example, not an identity-based policy) is copied from this page of the service's own documentation with the change described in the next line (code in the AWS documentation: MIT-0).
- Adapted from the official docs: in lines 26-47 the Markdown twin wraps 7 placeholder values of the policy example in double curly braces (for example `{{111122223333}}`); only the braces were removed, leaving the values unchanged.
- Caution about the policy example above (https://docs.aws.amazon.com/clean-rooms/latest/userguide/ml-behaviors.html): besides the `configured-audience-model` ARN it lists an `audience-generation-job` ARN in `Resource`, but the actions table gives only the `configuredaudiencemodel` resource type for `cleanrooms-ml:StartAudienceGenerationJob`.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
