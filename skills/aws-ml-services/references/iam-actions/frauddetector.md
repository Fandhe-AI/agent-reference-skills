---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_frauddetector.html
---

# Amazon Fraud Detector IAM actions, resources and condition keys (`frauddetector`)

## Signature / Usage

Use `frauddetector:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `frauddetector` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/frauddetector/latest/ug/security_iam_id-based-policy-examples.html (lines 101-112 of its Markdown twin https://docs.aws.amazon.com/frauddetector/latest/ug/security_iam_id-based-policy-examples.md, retrieved 2026-12-17, verbatim: a policy example from the service's own documentation):

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "frauddetector:*"
            ],
            "Resource": "*"
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `frauddetector:BatchCreateVariable` | Grants permission to create a batch of variables | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `frauddetector:BatchGetVariable` | Grants permission to get a batch of variables | List | variable\* | `aws:ResourceTag/${TagKey}` |
| `frauddetector:CancelBatchImportJob` | Grants permission to cancel the specified batch import job | Write | batch-import\* | `aws:ResourceTag/${TagKey}` |
| `frauddetector:CancelBatchPredictionJob` | Grants permission to cancel the specified batch prediction job | Write | batch-prediction\* | `aws:ResourceTag/${TagKey}` |
| `frauddetector:CreateBatchImportJob` | Grants permission to create a batch import job | Write | batch-import\*, event-type\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `frauddetector:CreateBatchPredictionJob` | Grants permission to create a batch prediction job | Write | batch-prediction\*, detector\*, detector-version\*, event-type\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `frauddetector:CreateDetectorVersion` | Grants permission to create a detector version. The detector version starts in a DRAFT status | Write | detector\*, external-model, model-version | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `frauddetector:CreateList` | Grants permission to create a list | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `frauddetector:CreateModel` | Grants permission to create a model using the specified model type | Write | event-type\*, model\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `frauddetector:CreateModelVersion` | Grants permission to create a version of the model using the specified model type and model id | Write | model\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `frauddetector:CreateRule` | Grants permission to create a rule for use with the specified detector | Write | detector\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `frauddetector:CreateVariable` | Grants permission to create a variable | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `frauddetector:DeleteBatchImportJob` | Grants permission to delete a batch import job | Write | batch-import\* | `aws:ResourceTag/${TagKey}` |
| `frauddetector:DeleteBatchPredictionJob` | Grants permission to delete a batch prediction job | Write | batch-prediction\* | `aws:ResourceTag/${TagKey}` |
| `frauddetector:DeleteDetector` | Grants permission to delete the detector. Before deleting a detector, you must first delete all detector versions and rule versions associated with the detector | Write | detector\* | `aws:ResourceTag/${TagKey}` |
| `frauddetector:DeleteDetectorVersion` | Grants permission to delete the detector version. You cannot delete detector versions that are in ACTIVE status | Write | detector-version\* | `aws:ResourceTag/${TagKey}` |
| `frauddetector:DeleteEntityType` | Grants permission to delete an entity type. You cannot delete an entity type that is included in an event type | Write | entity-type\* | `aws:ResourceTag/${TagKey}` |
| `frauddetector:DeleteEvent` | Grants permission to deletes the specified event | Write | event-type\* | `aws:ResourceTag/${TagKey}` |
| `frauddetector:DeleteEventType` | Grants permission to delete an event type. You cannot delete an event type that is used in a detector or a model | Write | event-type\* | `aws:ResourceTag/${TagKey}` |
| `frauddetector:DeleteEventsByEventType` | Grants permission to delete events for the specified event type | Write | event-type\* | `aws:ResourceTag/${TagKey}` |
| `frauddetector:DeleteExternalModel` | Grants permission to remove a SageMaker model from Amazon Fraud Detector. You can remove an Amazon SageMaker model if it is not associated with a detector version | Write | external-model\* | `aws:ResourceTag/${TagKey}` |
| `frauddetector:DeleteLabel` | Grants permission to delete a label. You cannot delete labels that are included in an event type in Amazon Fraud Detector. You cannot delete a label assigned to an event ID. You must first delete the relevant event ID | Write | label\* | `aws:ResourceTag/${TagKey}` |
| `frauddetector:DeleteList` | Grants permission to delete a list | Write | list\* | `aws:ResourceTag/${TagKey}` |
| `frauddetector:DeleteModel` | Grants permission to delete a model. You can delete models and model versions in Amazon Fraud Detector, provided that they are not associated with a detector version | Write | model\* | `aws:ResourceTag/${TagKey}` |
| `frauddetector:DeleteModelVersion` | Grants permission to delete a model version. You can delete models and model versions in Amazon Fraud Detector, provided that they are not associated with a detector version | Write | model-version\* | `aws:ResourceTag/${TagKey}` |
| `frauddetector:DeleteOutcome` | Grants permission to delete an outcome. You cannot delete an outcome that is used in a rule version | Write | outcome\* | `aws:ResourceTag/${TagKey}` |
| `frauddetector:DeleteRule` | Grants permission to delete the rule. You cannot delete a rule if it is used by an ACTIVE or INACTIVE detector version | Write | rule\* | `aws:ResourceTag/${TagKey}` |
| `frauddetector:DeleteVariable` | Grants permission to delete a variable. You cannot delete variables that are included in an event type in Amazon Fraud Detector | Write | variable\* | `aws:ResourceTag/${TagKey}` |
| `frauddetector:DescribeDetector` | Grants permission to get all versions for a specified detector | Read | detector\* | `aws:ResourceTag/${TagKey}` |
| `frauddetector:DescribeModelVersions` | Grants permission to get all of the model versions for the specified model type or for the specified model type and model ID. You can also get details for a single, specified model version | Read | model-version | `aws:ResourceTag/${TagKey}` |
| `frauddetector:GetBatchImportJobs` | Grants permission to get all batch import jobs or a specific job if you specify a job ID | List | batch-import | `aws:ResourceTag/${TagKey}` |
| `frauddetector:GetBatchPredictionJobs` | Grants permission to get all batch prediction jobs or a specific job if you specify a job ID. This is a paginated API. If you provide a null maxResults, this action retrieves a maximum of 50 records per page. If you provide a maxResults, the value must be between 1 and 50. To get the next page results, provide the pagination token from the GetBatchPredictionJobsResponse as part of your request. A null pagination token fetches the records from the beginning | List | batch-prediction | `aws:ResourceTag/${TagKey}` |
| `frauddetector:GetDeleteEventsByEventTypeStatus` | Grants permission to get a specific event type DeleteEventsByEventType API execution status | Read | event-type\* | `aws:ResourceTag/${TagKey}` |
| `frauddetector:GetDetectorVersion` | Grants permission to get a particular detector version | Read | detector-version\* | `aws:ResourceTag/${TagKey}` |
| `frauddetector:GetDetectors` | Grants permission to get all detectors or a single detector if a detectorId is specified. This is a paginated API. If you provide a null maxResults, this action retrieves a maximum of 10 records per page. If you provide a maxResults, the value must be between 5 and 10. To get the next page results, provide the pagination token from the GetDetectorsResponse as part of your request. A null pagination token fetches the records from the beginning | List | detector | `aws:ResourceTag/${TagKey}` |
| `frauddetector:GetEntityTypes` | Grants permission to get all entity types or a specific entity type if a name is specified. This is a paginated API. If you provide a null maxResults, this action retrieves a maximum of 10 records per page. If you provide a maxResults, the value must be between 5 and 10. To get the next page results, provide the pagination token from the GetEntityTypesResponse as part of your request. A null pagination token fetches the records from the beginning | List | entity-type | `aws:ResourceTag/${TagKey}` |
| `frauddetector:GetEvent` | Grants permission to get the details of the specified event | Read | event-type\* | `aws:ResourceTag/${TagKey}` |
| `frauddetector:GetEventPrediction` | Grants permission to evaluate an event against a detector version. If a version ID is not provided, the detector's (ACTIVE) version is used | Read | detector\*, detector-version\*, event-type\* | `aws:ResourceTag/${TagKey}` |
| `frauddetector:GetEventPredictionMetadata` | Grants permission to get more details of a particular prediction | Read | detector\*, detector-version\*, event-type\* | `aws:ResourceTag/${TagKey}` |
| `frauddetector:GetEventTypes` | Grants permission to get all event types or a specific event type if name is provided. This is a paginated API. If you provide a null maxResults, this action retrieves a maximum of 10 records per page. If you provide a maxResults, the value must be between 5 and 10. To get the next page results, provide the pagination token from the GetEventTypesResponse as part of your request. A null pagination token fetches the records from the beginning | List | event-type | `aws:ResourceTag/${TagKey}` |
| `frauddetector:GetExternalModels` | Grants permission to get the details for one or more Amazon SageMaker models that have been imported into the service. This is a paginated API. If you provide a null maxResults, this actions retrieves a maximum of 10 records per page. If you provide a maxResults, the value must be between 5 and 10. To get the next page results, provide the pagination token from the GetExternalModelsResult as part of your request. A null pagination token fetches the records from the beginning | List | external-model | `aws:ResourceTag/${TagKey}` |
| `frauddetector:GetKMSEncryptionKey` | Grants permission to get the encryption key if a Key Management Service (KMS) customer master key (CMK) has been specified to be used to encrypt content in Amazon Fraud Detector | Read | not listed | not listed |
| `frauddetector:GetLabels` | Grants permission to get all labels or a specific label if name is provided. This is a paginated API. If you provide a null maxResults, this action retrieves a maximum of 50 records per page. If you provide a maxResults, the value must be between 10 and 50. To get the next page results, provide the pagination token from the GetGetLabelsResponse as part of your request. A null pagination token fetches the records from the beginning | List | label | `aws:ResourceTag/${TagKey}` |
| `frauddetector:GetListElements` | Grants permission to get elements of a list | Read | list\* | `aws:ResourceTag/${TagKey}` |
| `frauddetector:GetListsMetadata` | Grants permission to get metadata about lists | List | list | `aws:ResourceTag/${TagKey}` |
| `frauddetector:GetModelVersion` | Grants permission to get the details of the specified model version | Read | model-version\* | `aws:ResourceTag/${TagKey}` |
| `frauddetector:GetModels` | Grants permission to get one or more models. Gets all models for the AWS account if no model type and no model id provided. Gets all models for the AWS account and model type, if the model type is specified but model id is not provided. Gets a specific model if (model type, model id) tuple is specified | List | model | `aws:ResourceTag/${TagKey}` |
| `frauddetector:GetOutcomes` | Grants permission to get one or more outcomes. This is a paginated API. If you provide a null maxResults, this actions retrieves a maximum of 100 records per page. If you provide a maxResults, the value must be between 50 and 100. To get the next page results, provide the pagination token from the GetOutcomesResult as part of your request. A null pagination token fetches the records from the beginning | List | outcome | `aws:ResourceTag/${TagKey}` |
| `frauddetector:GetRules` | Grants permission to get all rules for a detector (paginated) if ruleId and ruleVersion are not specified. Gets all rules for the detector and the ruleId if present (paginated). Gets a specific rule if both the ruleId and the ruleVersion are specified | List | rule | `aws:ResourceTag/${TagKey}` |
| `frauddetector:GetVariables` | Grants permission to get all of the variables or the specific variable. This is a paginated API. Providing null maxSizePerPage results in retrieving maximum of 100 records per page. If you provide maxSizePerPage the value must be between 50 and 100. To get the next page result, a provide a pagination token from GetVariablesResult as part of your request. Null pagination token fetches the records from the beginning | List | variable | `aws:ResourceTag/${TagKey}` |
| `frauddetector:ListEventPredictions` | Grants permission to get a list of past predictions | List | detector, detector-version, event-type | `aws:ResourceTag/${TagKey}` |
| `frauddetector:ListTagsForResource` | Grants permission to list all tags associated with the resource. This is a paginated API. To get the next page results, provide the pagination token from the response as part of your request. A null pagination token fetches the records from the beginning | Read | batch-import, batch-prediction, detector, detector-version, entity-type, event-type, external-model, label, list, model, model-version, outcome, rule, variable | `aws:ResourceTag/${TagKey}` |
| `frauddetector:PutDetector` | Grants permission to create or update a detector | Write | detector\*, event-type\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `frauddetector:PutEntityType` | Grants permission to create or update an entity type. An entity represents who is performing the event. As part of a fraud prediction, you pass the entity ID to indicate the specific entity who performed the event. An entity type classifies the entity. Example classifications include customer, merchant, or account | Write | entity-type\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `frauddetector:PutEventType` | Grants permission to create or update an event type. An event is a business activity that is evaluated for fraud risk. With Amazon Fraud Detector, you generate fraud predictions for events. An event type defines the structure for an event sent to Amazon Fraud Detector. This includes the variables sent as part of the event, the entity performing the event (such as a customer), and the labels that classify the event. Example event types include online payment transactions, account registrations, and authentications | Write | event-type\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `frauddetector:PutExternalModel` | Grants permission to create or update an Amazon SageMaker model endpoint. You can also use this action to update the configuration of the model endpoint, including the IAM role and/or the mapped variables | Write | event-type\*, external-model\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `frauddetector:PutKMSEncryptionKey` | Grants permission to specify the Key Management Service (KMS) customer master key (CMK) to be used to encrypt content in Amazon Fraud Detector | Write | not listed | not listed |
| `frauddetector:PutLabel` | Grants permission to create or update label. A label classifies an event as fraudulent or legitimate. Labels are associated with event types and used to train supervised machine learning models in Amazon Fraud Detector | Write | label\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `frauddetector:PutOutcome` | Grants permission to create or update an outcome | Write | outcome\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `frauddetector:SendEvent` | Grants permission to send event | Write | event-type\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `frauddetector:TagResource` | Grants permission to assign tags to a resource | Tagging, Write | batch-import, batch-prediction, detector, detector-version, entity-type, event-type, external-model, label, list, model, model-version, outcome, rule, variable | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `frauddetector:UntagResource` | Grants permission to remove tags from a resource | Tagging, Write | batch-import, batch-prediction, detector, detector-version, entity-type, event-type, external-model, label, list, model, model-version, outcome, rule, variable | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `frauddetector:UpdateDetectorVersion` | Grants permission to update a detector version. The detector version attributes that you can update include models, external model endpoints, rules, rule execution mode, and description. You can only update a DRAFT detector version | Write | detector\*, external-model, model-version | `aws:ResourceTag/${TagKey}` |
| `frauddetector:UpdateDetectorVersionMetadata` | Grants permission to update the detector version's description. You can update the metadata for any detector version (DRAFT, ACTIVE, or INACTIVE) | Write | detector-version\* | `aws:ResourceTag/${TagKey}` |
| `frauddetector:UpdateDetectorVersionStatus` | Grants permission to update the detector version's status. You can perform the following promotions or demotions using UpdateDetectorVersionStatus: DRAFT to ACTIVE, ACTIVE to INACTIVE, and INACTIVE to ACTIVE | Write | detector-version\* | `aws:ResourceTag/${TagKey}` |
| `frauddetector:UpdateEventLabel` | Grants permission to update an existing event record's label value | Write | event-type\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `frauddetector:UpdateList` | Grants permission to update a list | Write | list\* | `aws:ResourceTag/${TagKey}` |
| `frauddetector:UpdateModel` | Grants permission to update a model. You can update the description attribute using this action | Write | model\* | `aws:ResourceTag/${TagKey}` |
| `frauddetector:UpdateModelVersion` | Grants permission to update a model version. Updating a model version retrains an existing model version using updated training data and produces a new minor version of the model. You can update the training data set location and data access role attributes using this action. This action creates and trains a new minor version of the model, for example version 1.01, 1.02, 1.03 | Write | model\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `frauddetector:UpdateModelVersionStatus` | Grants permission to update the status of a model version | Write | model-version\* | `aws:ResourceTag/${TagKey}` |
| `frauddetector:UpdateRuleMetadata` | Grants permission to update a rule's metadata. The description attribute can be updated | Write | rule\* | `aws:ResourceTag/${TagKey}` |
| `frauddetector:UpdateRuleVersion` | Grants permission to update a rule version resulting in a new rule version. Updates a rule version resulting in a new rule version (version 1, 2, 3 ...) | Write | rule\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `frauddetector:UpdateVariable` | Grants permission to update a variable | Write | variable\* | `aws:ResourceTag/${TagKey}` |
| `frauddetector:GetBatchImportJobValidationReport` | Grants permission to get the data validation report of a specific batch import job | Read | batch-import\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `batch-import` | `arn:${Partition}:frauddetector:${Region}:${Account}:batch-import/${ResourcePath}` | `aws:ResourceTag/${TagKey}` |
| `batch-prediction` | `arn:${Partition}:frauddetector:${Region}:${Account}:batch-prediction/${ResourcePath}` | `aws:ResourceTag/${TagKey}` |
| `detector` | `arn:${Partition}:frauddetector:${Region}:${Account}:detector/${ResourcePath}` | `aws:ResourceTag/${TagKey}` |
| `detector-version` | `arn:${Partition}:frauddetector:${Region}:${Account}:detector-version/${ResourcePath}` | `aws:ResourceTag/${TagKey}` |
| `entity-type` | `arn:${Partition}:frauddetector:${Region}:${Account}:entity-type/${ResourcePath}` | `aws:ResourceTag/${TagKey}` |
| `event-type` | `arn:${Partition}:frauddetector:${Region}:${Account}:event-type/${ResourcePath}` | `aws:ResourceTag/${TagKey}` |
| `external-model` | `arn:${Partition}:frauddetector:${Region}:${Account}:external-model/${ResourcePath}` | `aws:ResourceTag/${TagKey}` |
| `label` | `arn:${Partition}:frauddetector:${Region}:${Account}:label/${ResourcePath}` | `aws:ResourceTag/${TagKey}` |
| `list` | `arn:${Partition}:frauddetector:${Region}:${Account}:list/${ResourcePath}` | `aws:ResourceTag/${TagKey}` |
| `model` | `arn:${Partition}:frauddetector:${Region}:${Account}:model/${ResourcePath}` | `aws:ResourceTag/${TagKey}` |
| `model-version` | `arn:${Partition}:frauddetector:${Region}:${Account}:model-version/${ResourcePath}` | `aws:ResourceTag/${TagKey}` |
| `outcome` | `arn:${Partition}:frauddetector:${Region}:${Account}:outcome/${ResourcePath}` | `aws:ResourceTag/${TagKey}` |
| `rule` | `arn:${Partition}:frauddetector:${Region}:${Account}:rule/${ResourcePath}` | `aws:ResourceTag/${TagKey}` |
| `variable` | `arn:${Partition}:frauddetector:${Region}:${Account}:variable/${ResourcePath}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters actions based on the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters actions based on the tags associated with the resource | String |
| `aws:TagKeys` | Filters actions based on the tag keys that are passed in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `BatchCreateVariable` | not listed | `frauddetector:BatchCreateVariable`, `frauddetector:TagResource` |
| `BatchGetVariable` | not listed | `frauddetector:BatchGetVariable` |
| `CancelBatchImportJob` | not listed | `frauddetector:CancelBatchImportJob` |
| `CancelBatchPredictionJob` | not listed | `frauddetector:CancelBatchPredictionJob` |
| `CreateBatchImportJob` | not listed | `frauddetector:CreateBatchImportJob`, `frauddetector:TagResource`, `iam:PassRole` |
| `CreateBatchPredictionJob` | not listed | `frauddetector:CreateBatchPredictionJob`, `frauddetector:TagResource`, `iam:PassRole` |
| `CreateDetectorVersion` | not listed | `frauddetector:CreateDetectorVersion`, `frauddetector:TagResource` |
| `CreateList` | not listed | `frauddetector:CreateList`, `frauddetector:TagResource` |
| `CreateModel` | not listed | `frauddetector:CreateModel`, `frauddetector:TagResource` |
| `CreateModelVersion` | not listed | `frauddetector:CreateModelVersion`, `frauddetector:TagResource`, `iam:PassRole` |
| `CreateRule` | not listed | `frauddetector:CreateRule`, `frauddetector:TagResource` |
| `CreateVariable` | not listed | `frauddetector:CreateVariable`, `frauddetector:TagResource` |
| `DeleteBatchImportJob` | not listed | `frauddetector:DeleteBatchImportJob` |
| `DeleteBatchPredictionJob` | not listed | `frauddetector:DeleteBatchPredictionJob` |
| `DeleteDetector` | not listed | `frauddetector:DeleteDetector` |
| `DeleteDetectorVersion` | not listed | `frauddetector:DeleteDetectorVersion` |
| `DeleteEntityType` | not listed | `frauddetector:DeleteEntityType` |
| `DeleteEvent` | not listed | `frauddetector:DeleteEvent` |
| `DeleteEventType` | not listed | `frauddetector:DeleteEventType` |
| `DeleteEventsByEventType` | not listed | `frauddetector:DeleteEventsByEventType` |
| `DeleteExternalModel` | not listed | `frauddetector:DeleteExternalModel` |
| `DeleteLabel` | not listed | `frauddetector:DeleteLabel` |
| `DeleteList` | not listed | `frauddetector:DeleteList` |
| `DeleteModel` | not listed | `frauddetector:DeleteModel` |
| `DeleteModelVersion` | not listed | `frauddetector:DeleteModelVersion` |
| `DeleteOutcome` | not listed | `frauddetector:DeleteOutcome` |
| `DeleteRule` | not listed | `frauddetector:DeleteRule` |
| `DeleteVariable` | not listed | `frauddetector:DeleteVariable` |
| `DescribeDetector` | not listed | `frauddetector:DescribeDetector` |
| `DescribeModelVersions` | not listed | `frauddetector:DescribeModelVersions` |
| `GetBatchImportJobs` | not listed | `frauddetector:GetBatchImportJobs` |
| `GetBatchPredictionJobs` | not listed | `frauddetector:GetBatchPredictionJobs` |
| `GetDeleteEventsByEventTypeStatus` | not listed | `frauddetector:GetDeleteEventsByEventTypeStatus` |
| `GetDetectorVersion` | not listed | `frauddetector:GetDetectorVersion` |
| `GetDetectors` | not listed | `frauddetector:GetDetectors` |
| `GetEntityTypes` | not listed | `frauddetector:GetEntityTypes` |
| `GetEvent` | not listed | `frauddetector:GetEvent` |
| `GetEventPrediction` | not listed | `frauddetector:GetEventPrediction` |
| `GetEventPredictionMetadata` | not listed | `frauddetector:GetEventPredictionMetadata` |
| `GetEventTypes` | not listed | `frauddetector:GetEventTypes` |
| `GetExternalModels` | not listed | `frauddetector:GetExternalModels` |
| `GetKMSEncryptionKey` | not listed | `frauddetector:GetKMSEncryptionKey` |
| `GetLabels` | not listed | `frauddetector:GetLabels` |
| `GetListElements` | not listed | `frauddetector:GetListElements` |
| `GetListsMetadata` | not listed | `frauddetector:GetListsMetadata` |
| `GetModelVersion` | not listed | `frauddetector:GetModelVersion` |
| `GetModels` | not listed | `frauddetector:GetModels` |
| `GetOutcomes` | not listed | `frauddetector:GetOutcomes` |
| `GetRules` | not listed | `frauddetector:GetRules` |
| `GetVariables` | not listed | `frauddetector:GetVariables` |
| `ListEventPredictions` | not listed | `frauddetector:ListEventPredictions` |
| `ListTagsForResource` | not listed | `frauddetector:ListTagsForResource` |
| `PutDetector` | not listed | `frauddetector:PutDetector`, `frauddetector:TagResource` |
| `PutEntityType` | not listed | `frauddetector:PutEntityType`, `frauddetector:TagResource` |
| `PutEventType` | not listed | `frauddetector:PutEventType`, `frauddetector:TagResource` |
| `PutExternalModel` | not listed | `frauddetector:PutExternalModel`, `frauddetector:TagResource`, `iam:PassRole` |
| `PutLabel` | not listed | `frauddetector:PutLabel`, `frauddetector:TagResource` |
| `PutOutcome` | not listed | `frauddetector:PutOutcome`, `frauddetector:TagResource` |
| `SendEvent` | not listed | `frauddetector:SendEvent` |
| `TagResource` | not listed | `frauddetector:TagResource` |
| `UntagResource` | not listed | `frauddetector:UntagResource` |
| `UpdateDetectorVersion` | not listed | `frauddetector:UpdateDetectorVersion` |
| `UpdateDetectorVersionMetadata` | not listed | `frauddetector:UpdateDetectorVersionMetadata` |
| `UpdateDetectorVersionStatus` | not listed | `frauddetector:UpdateDetectorVersionStatus` |
| `UpdateEventLabel` | not listed | `frauddetector:UpdateEventLabel` |
| `UpdateList` | not listed | `frauddetector:UpdateList` |
| `UpdateModel` | not listed | `frauddetector:UpdateModel` |
| `UpdateModelVersionStatus` | not listed | `frauddetector:UpdateModelVersionStatus` |
| `UpdateRuleMetadata` | not listed | `frauddetector:UpdateRuleMetadata` |
| `UpdateRuleVersion` | not listed | `frauddetector:TagResource`, `frauddetector:UpdateRuleVersion` |
| `UpdateVariable` | not listed | `frauddetector:UpdateVariable` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_frauddetector.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/frauddetector/latest/ug/security_iam_id-based-policy-examples.html (retrieved 2026-12-17 as the Markdown twin https://docs.aws.amazon.com/frauddetector/latest/ug/security_iam_id-based-policy-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.
- API operations without an entry: the "API operations defined by" section of the reference has 71 entries for this prefix (the rows of "API operations and the actions they authorize"). For 2 further operations of the service API, the actions table links a same-named action to the operation's API Reference page; the section has no entry for them, so they have no row here. The API reference pages generated from the service models show those actions on the operation's `IAM actions` line.

## Related

- [README](README.md)
