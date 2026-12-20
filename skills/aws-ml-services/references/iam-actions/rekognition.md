---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_rekognition.html
---

# Amazon Rekognition IAM actions, resources and condition keys (`rekognition`)

## Signature / Usage

Use `rekognition:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `rekognition` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/rekognition/latest/dg/security_iam_resource-based-policy-examples.html (lines 20-32 of its Markdown twin https://docs.aws.amazon.com/rekognition/latest/dg/security_iam_resource-based-policy-examples.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
{
  "Version":"2012-10-17",
  "Statement":[
    {
      "Effect":"Allow",
      "Principal":{
        "AWS":"arn:aws:iam::123456789012:role/Admin"
      },
      "Action":"rekognition:CopyProjectVersion",
      "Resource":"arn:aws:rekognition:us-east-1:123456789012:project/my_project/version/test_1/1627045542080"
    }
  ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `rekognition:AssociateFaces` | Grants permission to associate multiple individual faces with a single user | Write | collection\* | `aws:ResourceTag/${TagKey}` |
| `rekognition:CompareFaces` | Grants permission to compare faces in the source input image with each face detected in the target input image | Read | not listed | not listed |
| `rekognition:CopyProjectVersion` | Grants permission to copy an existing model version to a new model version | Write | project\*, projectversion\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `rekognition:CreateCollection` | Grants permission to create a collection in an AWS Region | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `rekognition:CreateDataset` | Grants permission to create a new Amazon Rekognition Custom Labels dataset | Write | project\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `rekognition:CreateFaceLivenessSession` | Grants permission to create a face liveness session | Write | not listed | not listed |
| `rekognition:CreateProject` | Grants permission to create an Amazon Rekognition Custom Labels project | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `rekognition:CreateProjectVersion` | Grants permission to begin training a new version of a model | Write | project\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `rekognition:CreateStreamProcessor` | Grants permission to create an Amazon Rekognition stream processor | Write | collection\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `rekognition:CreateUser` | Grants permission to create a new user in a collection using a unique user ID you provide | Write | collection\* | `aws:ResourceTag/${TagKey}` |
| `rekognition:DeleteCollection` | Grants permission to delete the specified collection | Write | collection\* | `aws:ResourceTag/${TagKey}` |
| `rekognition:DeleteDataset` | Grants permission to delete an existing Amazon Rekognition Custom Labels dataset | Write | dataset\* | `aws:ResourceTag/${TagKey}` |
| `rekognition:DeleteFaces` | Grants permission to delete faces from a collection | Write | collection\* | `aws:ResourceTag/${TagKey}` |
| `rekognition:DeleteProject` | Grants permission to delete a project | Write | project\* | `aws:ResourceTag/${TagKey}` |
| `rekognition:DeleteProjectPolicy` | Grants permission to delete a resource policy attached to a project | Write | project\* | `aws:ResourceTag/${TagKey}` |
| `rekognition:DeleteProjectVersion` | Grants permission to delete a model | Write | projectversion\* | `aws:ResourceTag/${TagKey}` |
| `rekognition:DeleteStreamProcessor` | Grants permission to delete the specified stream processor | Write | streamprocessor\* | `aws:ResourceTag/${TagKey}` |
| `rekognition:DeleteUser` | Grants permission to delete a user from a collection based on the provided user ID | Write | collection\* | `aws:ResourceTag/${TagKey}` |
| `rekognition:DescribeCollection` | Grants permission to read details about a collection | Read | collection\* | `aws:ResourceTag/${TagKey}` |
| `rekognition:DescribeDataset` | Grants permission to describe an Amazon Rekognition Custom Labels dataset | Read | dataset\* | `aws:ResourceTag/${TagKey}` |
| `rekognition:DescribeProjectVersions` | Grants permission to list the versions of a model in an Amazon Rekognition Custom Labels project | Read | project\* | `aws:ResourceTag/${TagKey}` |
| `rekognition:DescribeProjects` | Grants permission to list Amazon Rekognition Custom Labels projects | Read | not listed | not listed |
| `rekognition:DescribeStreamProcessor` | Grants permission to get information about the specified stream processor | Read | streamprocessor\* | `aws:ResourceTag/${TagKey}` |
| `rekognition:DetectCustomLabels` | Grants permission to detect custom labels in a supplied image | Read | projectversion\* | `aws:ResourceTag/${TagKey}` |
| `rekognition:DetectFaces` | Grants permission to detect human faces within an image provided as input | Read | not listed | not listed |
| `rekognition:DetectLabels` | Grants permission to detect instances of real-world labels within an image provided as input | Read | not listed | not listed |
| `rekognition:DetectModerationLabels` | Grants permission to detect moderation labels within the input image | Read | projectversion | `aws:ResourceTag/${TagKey}` |
| `rekognition:DetectProtectiveEquipment` | Grants permission to detect Personal Protective Equipment in the input image | Read | not listed | not listed |
| `rekognition:DetectText` | Grants permission to detect text in the input image and convert it into machine-readable text | Read | not listed | not listed |
| `rekognition:DisassociateFaces` | Grants permission to remove the association between a user ID and a face ID | Write | collection\* | `aws:ResourceTag/${TagKey}` |
| `rekognition:DistributeDatasetEntries` | Grants permission to distribute the entries in a training dataset across the training dataset and the test dataset for a project | Write | dataset\* | `aws:ResourceTag/${TagKey}` |
| `rekognition:GetCelebrityInfo` | Grants permission to read the name, and additional information, of a celebrity | Read | not listed | not listed |
| `rekognition:GetCelebrityRecognition` | Grants permission to read the celebrity recognition results found in a stored video by an asynchronous celebrity recognition job | Read | not listed | not listed |
| `rekognition:GetContentModeration` | Grants permission to read the content moderation analysis results found in a stored video by an asynchronous content moderation job | Read | not listed | not listed |
| `rekognition:GetFaceDetection` | Grants permission to read the faces detection results found in a stored video by an asynchronous face detection job | Read | not listed | not listed |
| `rekognition:GetFaceLivenessSessionResults` | Grants permission to get results of a face liveness session | Read | not listed | not listed |
| `rekognition:GetFaceSearch` | Grants permission to read the matching collection faces found in a stored video by an asynchronous face search job | Read | not listed | not listed |
| `rekognition:GetLabelDetection` | Grants permission to read the label detected resuls found in a stored video by an asynchronous label detection job | Read | not listed | not listed |
| `rekognition:GetMediaAnalysisJob` | Grants permission to read the reference to job results in S3 and additional information about a media analysis job | Read | not listed | not listed |
| `rekognition:GetPersonTracking` | Grants permission to read the list of persons detected in a stored video by an asynchronous person tracking job | Read | not listed | not listed |
| `rekognition:GetSegmentDetection` | Grants permission to get the vdeo segments found in a stored video by an asynchronous segment detection job | Read | not listed | not listed |
| `rekognition:GetTextDetection` | Grants permission to get the text found in a stored video by an asynchronous text detection job | Read | not listed | not listed |
| `rekognition:IndexFaces` | Grants permission to update an existing collection with faces detected in the input image | Write | collection\* | `aws:ResourceTag/${TagKey}` |
| `rekognition:ListCollections` | Grants permission to read the collection Id's in your account | Read | not listed | not listed |
| `rekognition:ListDatasetEntries` | Grants permission to list the dataset entries in an existing Amazon Rekognition Custom Labels dataset | Read | dataset\* | `aws:ResourceTag/${TagKey}` |
| `rekognition:ListDatasetLabels` | Grants permission to list the labels in a dataset | Read | dataset\* | `aws:ResourceTag/${TagKey}` |
| `rekognition:ListFaces` | Grants permission to read metadata for faces in the specificed collection | Read | collection\* | `aws:ResourceTag/${TagKey}` |
| `rekognition:ListMediaAnalysisJobs` | Grants permission to read the list of media analysis jobs | Read | not listed | not listed |
| `rekognition:ListProjectPolicies` | Grants permission to list the resource policies attached to a project | Read | project\* | `aws:ResourceTag/${TagKey}` |
| `rekognition:ListStreamProcessors` | Grants permission to get a list of your stream processors | List | not listed | not listed |
| `rekognition:ListTagsForResource` | Grants permission to return a list of tags associated with a resource | Read | collection, dataset, project, projectversion, streamprocessor | `aws:ResourceTag/${TagKey}` |
| `rekognition:ListUsers` | Grants permission to list UserIds and the UserStatus | Read | collection\* | `aws:ResourceTag/${TagKey}` |
| `rekognition:PutProjectPolicy` | Grants permission to attach a resource policy to a project | Write | project\* | `aws:ResourceTag/${TagKey}` |
| `rekognition:RecognizeCelebrities` | Grants permission to detect celebrities in the input image | Read | not listed | not listed |
| `rekognition:SearchFaces` | Grants permission to search the specificed collection for the supplied face ID | Read | collection\* | `aws:ResourceTag/${TagKey}` |
| `rekognition:SearchFacesByImage` | Grants permission to search the specificed collection for the largest face in the input image | Read | collection\* | `aws:ResourceTag/${TagKey}` |
| `rekognition:SearchUsers` | Grants permission to search the specificed collection for user match result with given either face ID or user ID | Read | collection\* | `aws:ResourceTag/${TagKey}` |
| `rekognition:SearchUsersByImage` | Grants permission to search the specificed collection for user match result by using the largest face in the input image | Read | collection\* | `aws:ResourceTag/${TagKey}` |
| `rekognition:StartCelebrityRecognition` | Grants permission to start the asynchronous recognition of celebrities in a stored video | Write | not listed | not listed |
| `rekognition:StartContentModeration` | Grants permission to start asynchronous detection of explicit or suggestive adult content in a stored video | Write | not listed | not listed |
| `rekognition:StartFaceDetection` | Grants permission to start asynchronous detection of faces in a stored video | Write | not listed | not listed |
| `rekognition:StartFaceLivenessSession` | Grants permission to start streaming video for a face liveness session | Write | not listed | not listed |
| `rekognition:StartFaceSearch` | Grants permission to start an asynchronous search for faces in a collection that match the faces of persons detected in a stored video | Write | collection\* | `aws:ResourceTag/${TagKey}` |
| `rekognition:StartLabelDetection` | Grants permission to start asynchronous detection of labels in a stored video | Write | not listed | not listed |
| `rekognition:StartMediaAnalysisJob` | Grants permission to start a media analysis job | Write | projectversion | `aws:ResourceTag/${TagKey}` |
| `rekognition:StartPersonTracking` | Grants permission to start the asynchronous tracking of persons in a stored video | Write | not listed | not listed |
| `rekognition:StartProjectVersion` | Grants permission to start running a model version | Write | projectversion\* | `aws:ResourceTag/${TagKey}` |
| `rekognition:StartSegmentDetection` | Grants permission to start the asynchronous detection of segments in a stored video | Write | not listed | not listed |
| `rekognition:StartStreamProcessor` | Grants permission to start running a stream processor | Write | streamprocessor\* | `aws:ResourceTag/${TagKey}` |
| `rekognition:StartTextDetection` | Grants permission to start the asynchronous detection of text in a stored video | Write | not listed | not listed |
| `rekognition:StopProjectVersion` | Grants permission to stop a running model version | Write | projectversion\* | `aws:ResourceTag/${TagKey}` |
| `rekognition:StopStreamProcessor` | Grants permission to stop a running stream processor | Write | streamprocessor\* | `aws:ResourceTag/${TagKey}` |
| `rekognition:TagResource` | Grants permission to add one or more tags to a resource | Tagging, Write | collection, dataset, project, projectversion, streamprocessor | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `rekognition:UntagResource` | Grants permission to remove one or more tags from a resource | Tagging, Write | collection, dataset, project, projectversion, streamprocessor | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `rekognition:UpdateDatasetEntries` | Grants permission to add or update one or more JSON Lines (entries) in a dataset | Write | dataset\* | `aws:ResourceTag/${TagKey}` |
| `rekognition:UpdateStreamProcessor` | Grants permission to modify properties for a stream processor | Write | streamprocessor\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `collection` | `arn:${Partition}:rekognition:${Region}:${Account}:collection/${CollectionId}` | `aws:ResourceTag/${TagKey}` |
| `dataset` | `arn:${Partition}:rekognition:${Region}:${Account}:project/${ProjectName}/dataset/${DatasetType}/${CreationTimestamp}` | `aws:ResourceTag/${TagKey}` |
| `project` | `arn:${Partition}:rekognition:${Region}:${Account}:project/${ProjectName}/${CreationTimestamp}` | `aws:ResourceTag/${TagKey}` |
| `projectversion` | `arn:${Partition}:rekognition:${Region}:${Account}:project/${ProjectName}/version/${VersionName}/${CreationTimestamp}` | `aws:ResourceTag/${TagKey}` |
| `streamprocessor` | `arn:${Partition}:rekognition:${Region}:${Account}:streamprocessor/${StreamprocessorId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by tags associated with the resource | String |
| `aws:TagKeys` | Filters access by tag keys that are passed in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AssociateFaces` | not listed | `rekognition:AssociateFaces` |
| `CompareFaces` | not listed | `rekognition:CompareFaces` |
| `CopyProjectVersion` | not listed | `rekognition:CopyProjectVersion`, `rekognition:CreateProjectVersion`, `rekognition:TagResource` |
| `CreateCollection` | not listed | `rekognition:CreateCollection`, `rekognition:TagResource` |
| `CreateDataset` | not listed | `rekognition:CreateDataset`, `rekognition:ListDatasetEntries`, `rekognition:TagResource` |
| `CreateFaceLivenessSession` | not listed | `rekognition:CreateFaceLivenessSession` |
| `CreateProject` | not listed | `rekognition:CreateProject`, `rekognition:TagResource` |
| `CreateProjectVersion` | not listed | `rekognition:CreateProjectVersion`, `rekognition:TagResource` |
| `CreateStreamProcessor` | not listed | `rekognition:CreateStreamProcessor`, `rekognition:TagResource`, `iam:PassRole` |
| `CreateUser` | not listed | `rekognition:CreateUser` |
| `DeleteCollection` | not listed | `rekognition:DeleteCollection` |
| `DeleteDataset` | not listed | `rekognition:DeleteDataset` |
| `DeleteFaces` | not listed | `rekognition:DeleteFaces` |
| `DeleteProject` | not listed | `rekognition:DeleteProject` |
| `DeleteProjectPolicy` | not listed | `rekognition:DeleteProjectPolicy` |
| `DeleteProjectVersion` | not listed | `rekognition:DeleteProjectVersion` |
| `DeleteStreamProcessor` | not listed | `rekognition:DeleteStreamProcessor` |
| `DeleteUser` | not listed | `rekognition:DeleteUser` |
| `DescribeCollection` | not listed | `rekognition:DescribeCollection` |
| `DescribeDataset` | not listed | `rekognition:DescribeDataset` |
| `DescribeProjectVersions` | not listed | `rekognition:DescribeProjectVersions` |
| `DescribeProjects` | not listed | `rekognition:DescribeProjects` |
| `DescribeStreamProcessor` | not listed | `rekognition:DescribeStreamProcessor` |
| `DetectCustomLabels` | not listed | `rekognition:DetectCustomLabels` |
| `DetectFaces` | not listed | `rekognition:DetectFaces` |
| `DetectLabels` | not listed | `rekognition:DetectLabels` |
| `DetectModerationLabels` | not listed | `rekognition:DetectModerationLabels` |
| `DetectProtectiveEquipment` | not listed | `rekognition:DetectProtectiveEquipment` |
| `DetectText` | not listed | `rekognition:DetectText` |
| `DisassociateFaces` | not listed | `rekognition:DisassociateFaces` |
| `DistributeDatasetEntries` | not listed | `rekognition:DistributeDatasetEntries` |
| `GetCelebrityInfo` | not listed | `rekognition:GetCelebrityInfo` |
| `GetCelebrityRecognition` | not listed | `rekognition:GetCelebrityRecognition` |
| `GetContentModeration` | not listed | `rekognition:GetContentModeration` |
| `GetFaceDetection` | not listed | `rekognition:GetFaceDetection` |
| `GetFaceLivenessSessionResults` | not listed | `rekognition:GetFaceLivenessSessionResults` |
| `GetFaceSearch` | not listed | `rekognition:GetFaceSearch` |
| `GetLabelDetection` | not listed | `rekognition:GetLabelDetection` |
| `GetMediaAnalysisJob` | not listed | `rekognition:GetMediaAnalysisJob` |
| `GetPersonTracking` | not listed | `rekognition:GetPersonTracking` |
| `GetSegmentDetection` | not listed | `rekognition:GetSegmentDetection` |
| `GetTextDetection` | not listed | `rekognition:GetTextDetection` |
| `IndexFaces` | not listed | `rekognition:IndexFaces` |
| `ListCollections` | not listed | `rekognition:ListCollections` |
| `ListDatasetEntries` | not listed | `rekognition:ListDatasetEntries` |
| `ListDatasetLabels` | not listed | `rekognition:ListDatasetLabels` |
| `ListFaces` | not listed | `rekognition:ListFaces` |
| `ListMediaAnalysisJobs` | not listed | `rekognition:ListMediaAnalysisJobs` |
| `ListProjectPolicies` | not listed | `rekognition:ListProjectPolicies` |
| `ListStreamProcessors` | not listed | `rekognition:ListStreamProcessors` |
| `ListTagsForResource` | not listed | `rekognition:ListTagsForResource` |
| `ListUsers` | not listed | `rekognition:ListUsers` |
| `PutProjectPolicy` | not listed | `rekognition:PutProjectPolicy` |
| `RecognizeCelebrities` | not listed | `rekognition:RecognizeCelebrities` |
| `SearchFaces` | not listed | `rekognition:SearchFaces` |
| `SearchFacesByImage` | not listed | `rekognition:SearchFacesByImage` |
| `SearchUsers` | not listed | `rekognition:SearchUsers` |
| `SearchUsersByImage` | not listed | `rekognition:SearchUsersByImage` |
| `StartCelebrityRecognition` | not listed | `rekognition:StartCelebrityRecognition`, `iam:PassRole` |
| `StartContentModeration` | not listed | `rekognition:StartContentModeration`, `iam:PassRole` |
| `StartFaceDetection` | not listed | `rekognition:StartFaceDetection`, `iam:PassRole` |
| `StartFaceSearch` | not listed | `rekognition:StartFaceSearch`, `iam:PassRole` |
| `StartLabelDetection` | not listed | `rekognition:StartLabelDetection`, `iam:PassRole` |
| `StartMediaAnalysisJob` | not listed | `rekognition:StartMediaAnalysisJob` |
| `StartProjectVersion` | not listed | `rekognition:StartProjectVersion` |
| `StartSegmentDetection` | not listed | `rekognition:StartSegmentDetection`, `iam:PassRole` |
| `StartStreamProcessor` | not listed | `rekognition:StartStreamProcessor` |
| `StartTextDetection` | not listed | `rekognition:StartTextDetection`, `iam:PassRole` |
| `StopProjectVersion` | not listed | `rekognition:StopProjectVersion` |
| `StopStreamProcessor` | not listed | `rekognition:StopStreamProcessor` |
| `TagResource` | not listed | `rekognition:TagResource` |
| `UntagResource` | not listed | `rekognition:UntagResource` |
| `UpdateDatasetEntries` | not listed | `rekognition:UpdateDatasetEntries` |
| `UpdateStreamProcessor` | not listed | `rekognition:UpdateStreamProcessor` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_rekognition.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/rekognition/latest/dg/security_iam_resource-based-policy-examples.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/rekognition/latest/dg/security_iam_resource-based-policy-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.
- API operations without an entry: the "API operations defined by" section of the reference has 74 entries for this prefix (the rows of "API operations and the actions they authorize"). For 1 further operation of the service API, the actions table links a same-named action to the operation's API Reference page; the section has no entry for them, so they have no row here. The API reference pages generated from the service models show those actions on the operation's `IAM actions` line.

## Related

- [README](README.md)
