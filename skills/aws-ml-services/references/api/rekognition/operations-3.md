---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/rekognition/service/2016-06-27/rekognition-2016-06-27.json
---

# Amazon Rekognition operations (rekognition) (part 3/3)

## Signature / Usage

Operations of `rekognition` (sdkId `Rekognition`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `UntagResource`

- Removes one or more tags from an Amazon Rekognition collection, stream processor, or Custom Labels model.<br>This operation requires permissions to perform the `rekognition:UntagResource` action.
- HTTP: `POST /` with `X-Amz-Target: RekognitionService.UntagResource`
- CLI: `aws rekognition untag-resource`
- boto3: `untag_resource` (client `rekognition`)
- IAM actions: `rekognition:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 20..2048 | Amazon Resource Name (ARN) of the model, collection, or stream processor that you want to remove the tags from. |
| `TagKeys` | list<string> | yes | length 0..200 | A list of the tags that you want to remove. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `UpdateDatasetEntries`

- Note:<br>This operation applies only to Amazon Rekognition Custom Labels.<br>Adds or updates one or more entries (images) in a dataset. An entry is a JSON Line which contains the information for a single image, including the image location, assigned labels, and object location bounding boxes. For more information, see Image-Level labels in manifest files and Object localization in manifest files in the Amazon Rekognition Custom Labels Developer Guide.<br>If the `source-ref` field in the JSON line references an existing image, the existing image in the dataset is updated. If `source-ref` field doesn't reference an existing image, the image is added as a new image to the dataset.<br>You specify the changes that you want to make in the `Changes` input parameter. There isn't a limit to the number JSON Lines that you can change, but the size of `Changes` must be less than 5MB.<br>`UpdateDatasetEntries` returns immediatly, but the dataset update might take a while to complete. Use DescribeDataset to check the current status. The dataset updated successfully if the value of `Status` is `UPDATE_COMPLETE`.<br>To check if any non-terminal errors occured, call ListDatasetEntries and check for the presence of `errors` lists in the JSON Lines.<br>Dataset update fails if a terminal error occurs (`Status` = `UPDATE_FAILED`). Currently, you can't access the terminal error information from the Amazon Rekognition Custom Labels SDK.<br>This operation requires permissions to perform the `rekognition:UpdateDatasetEntries` action.
- HTTP: `POST /` with `X-Amz-Target: RekognitionService.UpdateDatasetEntries`
- CLI: `aws rekognition update-dataset-entries`
- boto3: `update_dataset_entries` (client `rekognition`)
- IAM actions: `rekognition:UpdateDatasetEntries`

Request (`UpdateDatasetEntriesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatasetArn` | string | yes | length 20..2048; pattern `^(^arn:[a-z\d-]+:rekognition:[a-z\d-]+:\d{12}:project\/[a-zA-Z0-9_.\-]{1,255}\/dataset\/(train\|test)\/[0-9]+$)$` | The Amazon Resource Name (ARN) of the dataset that you want to update. |
| `Changes` | [DatasetChanges](shapes-1.md#datasetchanges) | yes |  | The changes that you want to make to the dataset. |

Response (`UpdateDatasetEntriesResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ResourceInUseException`](shapes-2.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

Example from the model (`smithy.api#examples` of `UpdateDatasetEntries`, lines 16017-16027 of the model file, verbatim): To-add dataset entries to an Amazon Rekognition Custom Labels dataset

```json
          {
            "title": "To-add dataset entries to an Amazon Rekognition Custom Labels dataset",
            "documentation": "Adds dataset entries to an Amazon Rekognition Custom Labels dataset.",
            "input": {
              "DatasetArn": "arn:aws:rekognition:us-east-1:111122223333:project/my-proj-2/dataset/train/1690564858106",
              "Changes": {
                "GroundTruth": "{\"source-ref\":\"s3://custom-labels-console-us-east-1-111111111/assets/flowers_1_test_dataset/mediterranean_spurge4.jpg\",\"mediterranean_spurge\":1,\"mediterranean_spurge-metadata\":{\"confidence\":1,\"job-name\":\"labeling-job/mediterranean_spurge\",\"class-name\":\"mediterranean_spurge\",\"human-annotated\":\"yes\",\"creation-date\":\"2021-07-11T03:33:42.025Z\",\"type\":\"groundtruth/image-classification\"},\"with_leaves\":1,\"with_leaves-metadata\":{\"confidence\":1,\"job-name\":\"labeling-job/with_leaves\",\"class-name\":\"with_leaves\",\"human-annotated\":\"yes\",\"creation-date\":\"2021-07-11T03:33:42.025Z\",\"type\":\"groundtruth/image-classification\"}}"
              }
            },
            "output": {}
          }
```

### `UpdateStreamProcessor`

- Important:<br>Service availability notice: Streaming Video and Bulk Image Analysis is no longer available to new customers. For more information, see [Rekognition feature availability changes](https://docs.aws.amazon.com/rekognition/latest/dg/rekognition-availability-changes.html).<br>This change does not impact the availability of other Amazon Rekognition features.<br>Allows you to update a stream processor. You can change some settings and regions of interest and delete certain parameters.
- HTTP: `POST /` with `X-Amz-Target: RekognitionService.UpdateStreamProcessor`
- CLI: `aws rekognition update-stream-processor`
- boto3: `update_stream_processor` (client `rekognition`)
- IAM actions: `rekognition:UpdateStreamProcessor`

Request (`UpdateStreamProcessorRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.\-]+$` | Name of the stream processor that you want to update. |
| `SettingsForUpdate` | [StreamProcessorSettingsForUpdate](shapes-2.md#streamprocessorsettingsforupdate) | no |  | The stream processor settings that you want to update. Label detection settings can be updated to detect different labels with a different minimum confidence. |
| `RegionsOfInterestForUpdate` | list<[RegionOfInterest](shapes-2.md#regionofinterest)> | no | length 0..10 | Specifies locations in the frames where Amazon Rekognition checks for objects or people. This is an optional parameter for label detection stream processors. |
| `DataSharingPreferenceForUpdate` | [StreamProcessorDataSharingPreference](shapes-2.md#streamprocessordatasharingpreference) | no |  | Shows whether you are sharing data with Rekognition to improve model performance. You can choose this option at the account level or on a per-stream basis. Note that if you opt out at the account level this setting is ignored on individual streams. |
| `ParametersToDelete` | list<[StreamProcessorParameterToDelete](shapes-2.md#streamprocessorparametertodelete)> | no |  | A list of parameters you want to delete from the stream processor. |

Response (`UpdateStreamProcessorResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ResourceInUseException`](shapes-2.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/rekognition/service/2016-06-27/rekognition-2016-06-27.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_rekognition.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/rekognition/2016-06-27/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/rekognition/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
