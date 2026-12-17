# AWS Clean Rooms ML API (cleanroomsml)

| Name | Description | Path |
|---|---|---|
| `CancelTrainedModel` | Submits a request to cancel the trained model job. | [operations-1.md](operations-1.md#canceltrainedmodel) |
| `CancelTrainedModelInferenceJob` | Submits a request to cancel a trained model inference job. | [operations-1.md](operations-1.md#canceltrainedmodelinferencejob) |
| `CreateAudienceModel` | Defines the information necessary to create an audience model. | [operations-1.md](operations-1.md#createaudiencemodel) |
| `CreateConfiguredAudienceModel` | Defines the information necessary to create a configured audience model. | [operations-1.md](operations-1.md#createconfiguredaudiencemodel) |
| `CreateConfiguredModelAlgorithm` | Creates a configured model algorithm using a container image stored in an ECR repository. | [operations-1.md](operations-1.md#createconfiguredmodelalgorithm) |
| `CreateConfiguredModelAlgorithmAssociation` | Associates a configured model algorithm to a collaboration for use by any member of the collaboration. | [operations-1.md](operations-1.md#createconfiguredmodelalgorithmassociation) |
| `CreateMLInputChannel` | Provides the information to create an ML input channel. | [operations-1.md](operations-1.md#createmlinputchannel) |
| `CreateTrainedModel` | Creates a trained model from an associated configured model algorithm using data from any member of the collaboration. | [operations-1.md](operations-1.md#createtrainedmodel) |
| `CreateTrainingDataset` | Defines the information necessary to create a training dataset. | [operations-1.md](operations-1.md#createtrainingdataset) |
| `DeleteAudienceGenerationJob` | Deletes the specified audience generation job, and removes all data associated with the job. | [operations-1.md](operations-1.md#deleteaudiencegenerationjob) |
| `DeleteAudienceModel` | Specifies an audience model that you want to delete. | [operations-1.md](operations-1.md#deleteaudiencemodel) |
| `DeleteConfiguredAudienceModel` | Deletes the specified configured audience model. | [operations-1.md](operations-1.md#deleteconfiguredaudiencemodel) |
| `DeleteConfiguredAudienceModelPolicy` | Deletes the specified configured audience model policy. | [operations-1.md](operations-1.md#deleteconfiguredaudiencemodelpolicy) |
| `DeleteConfiguredModelAlgorithm` | Deletes a configured model algorithm. | [operations-1.md](operations-1.md#deleteconfiguredmodelalgorithm) |
| `DeleteConfiguredModelAlgorithmAssociation` | Deletes a configured model algorithm association. | [operations-1.md](operations-1.md#deleteconfiguredmodelalgorithmassociation) |
| `DeleteMLConfiguration` | Deletes a ML modeling configuration. | [operations-1.md](operations-1.md#deletemlconfiguration) |
| `DeleteMLInputChannelData` | Provides the information necessary to delete an ML input channel. | [operations-1.md](operations-1.md#deletemlinputchanneldata) |
| `DeleteTrainedModelOutput` | Deletes the model artifacts stored by the service. | [operations-1.md](operations-1.md#deletetrainedmodeloutput) |
| `DeleteTrainingDataset` | Specifies a training dataset that you want to delete. | [operations-1.md](operations-1.md#deletetrainingdataset) |
| `GetAudienceGenerationJob` | Returns information about an audience generation job. | [operations-1.md](operations-1.md#getaudiencegenerationjob) |
| `GetAudienceModel` | Returns information about an audience model | [operations-1.md](operations-1.md#getaudiencemodel) |
| `GetCollaborationConfiguredModelAlgorithmAssociation` | Returns information about the configured model algorithm association in a collaboration. | [operations-1.md](operations-1.md#getcollaborationconfiguredmodelalgorithmassociation) |
| `GetCollaborationMLInputChannel` | Returns information about a specific ML input channel in a collaboration. | [operations-1.md](operations-1.md#getcollaborationmlinputchannel) |
| `GetCollaborationTrainedModel` | Returns information about a trained model in a collaboration. | [operations-1.md](operations-1.md#getcollaborationtrainedmodel) |
| `GetConfiguredAudienceModel` | Returns information about a specified configured audience model. | [operations-1.md](operations-1.md#getconfiguredaudiencemodel) |
| `GetConfiguredAudienceModelPolicy` | Returns information about a configured audience model policy. | [operations-1.md](operations-1.md#getconfiguredaudiencemodelpolicy) |
| `GetConfiguredModelAlgorithm` | Returns information about a configured model algorithm. | [operations-1.md](operations-1.md#getconfiguredmodelalgorithm) |
| `GetConfiguredModelAlgorithmAssociation` | Returns information about a configured model algorithm association. | [operations-1.md](operations-1.md#getconfiguredmodelalgorithmassociation) |
| `GetMLConfiguration` | Returns information about a specific ML configuration. | [operations-1.md](operations-1.md#getmlconfiguration) |
| `GetMLInputChannel` | Returns information about an ML input channel. | [operations-1.md](operations-1.md#getmlinputchannel) |
| `GetTrainedModel` | Returns information about a trained model. | [operations-1.md](operations-1.md#gettrainedmodel) |
| `GetTrainedModelInferenceJob` | Returns information about a trained model inference job. | [operations-1.md](operations-1.md#gettrainedmodelinferencejob) |
| `GetTrainingDataset` | Returns information about a training dataset. | [operations-1.md](operations-1.md#gettrainingdataset) |
| `ListAudienceExportJobs` | Returns a list of the audience export jobs. | [operations-1.md](operations-1.md#listaudienceexportjobs) |
| `ListAudienceGenerationJobs` | Returns a list of audience generation jobs. | [operations-1.md](operations-1.md#listaudiencegenerationjobs) |
| `ListAudienceModels` | Returns a list of audience models. | [operations-1.md](operations-1.md#listaudiencemodels) |
| `ListCollaborationConfiguredModelAlgorithmAssociations` | Returns a list of the configured model algorithm associations in a collaboration. | [operations-1.md](operations-1.md#listcollaborationconfiguredmodelalgorithmassociations) |
| `ListCollaborationMLInputChannels` | Returns a list of the ML input channels in a collaboration. | [operations-1.md](operations-1.md#listcollaborationmlinputchannels) |
| `ListCollaborationTrainedModelExportJobs` | Returns a list of the export jobs for a trained model in a collaboration. | [operations-1.md](operations-1.md#listcollaborationtrainedmodelexportjobs) |
| `ListCollaborationTrainedModelInferenceJobs` | Returns a list of trained model inference jobs in a specified collaboration. | [operations-1.md](operations-1.md#listcollaborationtrainedmodelinferencejobs) |
| `ListCollaborationTrainedModels` | Returns a list of the trained models in a collaboration. | [operations-1.md](operations-1.md#listcollaborationtrainedmodels) |
| `ListConfiguredAudienceModels` | Returns a list of the configured audience models. | [operations-1.md](operations-1.md#listconfiguredaudiencemodels) |
| `ListConfiguredModelAlgorithmAssociations` | Returns a list of configured model algorithm associations. | [operations-1.md](operations-1.md#listconfiguredmodelalgorithmassociations) |
| `ListConfiguredModelAlgorithms` | Returns a list of configured model algorithms. | [operations-1.md](operations-1.md#listconfiguredmodelalgorithms) |
| `ListMLInputChannels` | Returns a list of ML input channels. | [operations-1.md](operations-1.md#listmlinputchannels) |
| `ListTagsForResource` | Returns a list of tags for a provided resource. | [operations-1.md](operations-1.md#listtagsforresource) |
| `ListTrainedModelInferenceJobs` | Returns a list of trained model inference jobs that match the request parameters. | [operations-1.md](operations-1.md#listtrainedmodelinferencejobs) |
| `ListTrainedModelVersions` | Returns a list of trained model versions for a specified trained model. | [operations-1.md](operations-1.md#listtrainedmodelversions) |
| `ListTrainedModels` | Returns a list of trained models. | [operations-1.md](operations-1.md#listtrainedmodels) |
| `ListTrainingDatasets` | Returns a list of training datasets. | [operations-1.md](operations-1.md#listtrainingdatasets) |
| `PutConfiguredAudienceModelPolicy` | Create or update the resource policy for a configured audience model. | [operations-1.md](operations-1.md#putconfiguredaudiencemodelpolicy) |
| `PutMLConfiguration` | Assigns information about an ML configuration. | [operations-2.md](operations-2.md#putmlconfiguration) |
| `StartAudienceExportJob` | Export an audience of a specified size after you have generated an audience. | [operations-2.md](operations-2.md#startaudienceexportjob) |
| `StartAudienceGenerationJob` | Information necessary to start the audience generation job. | [operations-2.md](operations-2.md#startaudiencegenerationjob) |
| `StartTrainedModelExportJob` | Provides the information necessary to start a trained model export job. | [operations-2.md](operations-2.md#starttrainedmodelexportjob) |
| `StartTrainedModelInferenceJob` | Defines the information necessary to begin a trained model inference job. | [operations-2.md](operations-2.md#starttrainedmodelinferencejob) |
| `TagResource` | Adds metadata tags to a specified resource. | [operations-2.md](operations-2.md#tagresource) |
| `UntagResource` | Removes metadata tags from a specified resource. | [operations-2.md](operations-2.md#untagresource) |
| `UpdateConfiguredAudienceModel` | Provides the information necessary to update a configured audience model. | [operations-2.md](operations-2.md#updateconfiguredaudiencemodel) |
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `cleanroomsml`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `cleanroomsml`. | [shapes-2.md](shapes-2.md) |
