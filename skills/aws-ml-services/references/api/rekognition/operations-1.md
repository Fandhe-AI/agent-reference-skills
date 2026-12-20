---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/rekognition/service/2016-06-27/rekognition-2016-06-27.json
---

# Amazon Rekognition operations (rekognition) (part 1/3)

## Signature / Usage

Operations of `rekognition` (sdkId `Rekognition`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `AssociateFaces`

- Associates one or more faces with an existing UserID. Takes an array of `FaceIds`. Each `FaceId` that are present in the `FaceIds` list is associated with the provided UserID. The number of FaceIds that can be used as input in a single request is limited to 100.<br>Note that the total number of faces that can be associated with a single `UserID` is also limited to 100. Once a `UserID` has 100 faces associated with it, no additional faces can be added. If more API calls are made after the limit is reached, a `ServiceQuotaExceededException` will result.<br>The `UserMatchThreshold` parameter specifies the minimum user match confidence required for the face to be associated with a UserID that has at least one `FaceID` already associated. This ensures that the `FaceIds` are associated with the right UserID. The value ranges from 0-100 and default value is 75.<br>If successful, an array of `AssociatedFace` objects containing the associated `FaceIds` is returned. If a given face is already associated with the given `UserID`, it will be ignored and will not be returned in the response. If a given face is already associated to a different `UserID`, isn't found in the collection, doesn’t meet the `UserMatchThreshold`, or there are already 100 faces associated with the `UserID`, it will be returned as part of an array of `UnsuccessfulFaceAssociations.`<br>The `UserStatus` reflects the status of an operation which updates a UserID representation with a list of given faces. The `UserStatus` can be:<br>- ACTIVE - All associations or disassociations of FaceID(s) for a UserID are complete.<br>- CREATED - A UserID has been created, but has no FaceID(s) associated with it.<br>- UPDATING - A UserID is being updated and there are current associations or disassociations of FaceID(s) taking place.
- HTTP: `POST /` with `X-Amz-Target: RekognitionService.AssociateFaces`
- CLI: `aws rekognition associate-faces`
- boto3: `associate_faces` (client `rekognition`)
- IAM actions: `rekognition:AssociateFaces`

Request (`AssociateFacesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CollectionId` | string | yes | length 1..255; pattern `^[a-zA-Z0-9_.\-]+$` | The ID of an existing collection containing the UserID. |
| `UserId` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.\-:]+$` | The ID for the existing UserID. |
| `FaceIds` | list<string> | yes | length 1..100 | An array of FaceIDs to associate with the UserID. |
| `UserMatchThreshold` | float | no | range 0..100 | An optional value specifying the minimum confidence in the UserID match to return. The default value is 75. |
| `ClientRequestToken` | string | no | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | Idempotent token used to identify the request to `AssociateFaces`. If you use the same token with multiple `AssociateFaces` requests, the same response is returned. Use ClientRequestToken to prevent the same request from being processed more than once. |

Response (`AssociateFacesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AssociatedFaces` | list<[AssociatedFace](shapes-1.md#associatedface)> | length 0..100 | An array of AssociatedFace objects containing FaceIDs that have been successfully associated with the UserID. Returned if the AssociateFaces action is successful. |
| `UnsuccessfulFaceAssociations` | list<[UnsuccessfulFaceAssociation](shapes-2.md#unsuccessfulfaceassociation)> | length 0..500 | An array of UnsuccessfulAssociation objects containing FaceIDs that are not successfully associated along with the reasons. Returned if the AssociateFaces action is successful. |
| `UserStatus` | [UserStatus](shapes-2.md#userstatus) |  | The status of an update made to a UserID. Reflects if the UserID has been updated for every requested change. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`IdempotentParameterMismatchException`](shapes-1.md#idempotentparametermismatchexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `CompareFaces`

- Compares a face in the source input image with each of the 100 largest faces detected in the target input image.<br>If the source image contains multiple faces, the service detects the largest face and compares it with each face detected in the target image.<br>Note:<br>CompareFaces uses machine learning algorithms, which are probabilistic. A false negative is an incorrect prediction that a face in the target image has a low similarity confidence score when compared to the face in the source image. To reduce the probability of false negatives, we recommend that you compare the target image against multiple source images. If you plan to use `CompareFaces` to make a decision that impacts an individual's rights, privacy, or access to services, we recommend that you pass the result to a human for review and further validation before taking action.<br>You pass the input and target images either as base64-encoded image bytes or as references to images in an Amazon S3 bucket. If you use the AWS CLI to call Amazon Rekognition operations, passing image bytes isn't supported. The image must be formatted as a PNG or JPEG file.<br>In response, the operation returns an array of face matches ordered by similarity score in descending order. For each face match, the response provides a bounding box of the face, facial landmarks, pose details (pitch, roll, and yaw), quality (brightness and sharpness), and confidence value (indicating the level of confidence that the bounding box contains a face). The response also provides a similarity score, which indicates how closely the faces match.<br>Note:<br>By default, only faces with a similarity score of greater than or equal to 80% are returned in the response. You can change this value by specifying the `SimilarityThreshold` parameter.<br>`CompareFaces` also returns an array of faces that don't match the source image. For each face, it returns a bounding box, confidence value, landmarks, pose details, and quality. The response also returns information about the face in the source image, including the bounding box of the face and confidence value.<br>The `QualityFilter` input parameter allows you to filter out detected faces that don’t meet a required quality bar. The quality bar is based on a variety of common use cases. Use `QualityFilter` to set the quality bar by specifying `LOW`, `MEDIUM`, or `HIGH`. If you do not want to filter detected faces, specify `NONE`. The default value is `NONE`.<br>If the image doesn't contain Exif metadata, `CompareFaces` returns orientation information for the source and target images. Use these values to display the images with the correct image orientation.<br>If no faces are detected in the source or target images, `CompareFaces` returns an `InvalidParameterException` error.<br>Note:<br>This is a stateless API operation. That is, data returned by this operation doesn't persist.<br>For an example, see Comparing Faces in Images in the Amazon Rekognition Developer Guide.<br>This operation requires permissions to perform the `rekognition:CompareFaces` action.
- HTTP: `POST /` with `X-Amz-Target: RekognitionService.CompareFaces`
- CLI: `aws rekognition compare-faces`
- boto3: `compare_faces` (client `rekognition`)
- IAM actions: `rekognition:CompareFaces`

Request (`CompareFacesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceImage` | [Image](shapes-2.md#image) | yes |  | The input image as base64-encoded bytes or an S3 object. If you use the AWS CLI to call Amazon Rekognition operations, passing base64-encoded image bytes is not supported.<br>If you are using an AWS SDK to call Amazon Rekognition, you might not need to base64-encode image bytes passed using the `Bytes` field. For more information, see Images in the Amazon Rekognition developer guide. |
| `TargetImage` | [Image](shapes-2.md#image) | yes |  | The target image as base64-encoded bytes or an S3 object. If you use the AWS CLI to call Amazon Rekognition operations, passing base64-encoded image bytes is not supported.<br>If you are using an AWS SDK to call Amazon Rekognition, you might not need to base64-encode image bytes passed using the `Bytes` field. For more information, see Images in the Amazon Rekognition developer guide. |
| `SimilarityThreshold` | float | no | range 0..100 | The minimum level of confidence in the face matches that a match must meet to be included in the `FaceMatches` array. |
| `QualityFilter` | [QualityFilter](shapes-1.md#qualityfilter) | no |  | A filter that specifies a quality bar for how much filtering is done to identify faces. Filtered faces aren't compared. If you specify `AUTO`, Amazon Rekognition chooses the quality bar. If you specify `LOW`, `MEDIUM`, or `HIGH`, filtering removes all faces that don’t meet the chosen quality bar. The quality bar is based on a variety of common use cases. Low-quality detections can occur for a number of reasons. Some examples are an object that's misidentified as a face, a face that's too blurry, or a face with a pose that's too extreme to use. If you specify `NONE`, no filtering is performed. The default value is `NONE`.<br>To use quality filtering, the collection you are using must be associated with version 3 of the face model or higher. |

Response (`CompareFacesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SourceImageFace` | [ComparedSourceImageFace](shapes-1.md#comparedsourceimageface) |  | The face in the source image that was used for comparison. |
| `FaceMatches` | list<[CompareFacesMatch](shapes-2.md#comparefacesmatch)> |  | An array of faces in the target image that match the source image face. Each `CompareFacesMatch` object provides the bounding box, the confidence level that the bounding box contains a face, and the similarity score for the face in the bounding box and the face in the source image. |
| `UnmatchedFaces` | list<[ComparedFace](shapes-2.md#comparedface)> |  | An array of faces in the target image that did not match the source image face. |
| `SourceImageOrientationCorrection` | [OrientationCorrection](shapes-1.md#orientationcorrection) |  | The value of `SourceImageOrientationCorrection` is always null.<br>If the input image is in .jpeg format, it might contain exchangeable image file format (Exif) metadata that includes the image's orientation. Amazon Rekognition uses this orientation information to perform image correction. The bounding box coordinates are translated to represent object locations after the orientation information in the Exif metadata is used to correct the image orientation. Images in .png format don't contain Exif metadata.<br>Amazon Rekognition doesn’t perform image correction for images in .png format and .jpeg images without orientation information in the image Exif metadata. The bounding box coordinates aren't translated and represent the object locations before the image is rotated. |
| `TargetImageOrientationCorrection` | [OrientationCorrection](shapes-1.md#orientationcorrection) |  | The value of `TargetImageOrientationCorrection` is always null.<br>If the input image is in .jpeg format, it might contain exchangeable image file format (Exif) metadata that includes the image's orientation. Amazon Rekognition uses this orientation information to perform image correction. The bounding box coordinates are translated to represent object locations after the orientation information in the Exif metadata is used to correct the image orientation. Images in .png format don't contain Exif metadata.<br>Amazon Rekognition doesn’t perform image correction for images in .png format and .jpeg images without orientation information in the image Exif metadata. The bounding box coordinates aren't translated and represent the object locations before the image is rotated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ImageTooLargeException`](shapes-1.md#imagetoolargeexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidImageFormatException`](shapes-1.md#invalidimageformatexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidS3ObjectException`](shapes-1.md#invalids3objectexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

Example from the model (`smithy.api#examples` of `CompareFaces`, lines 836-879 of the model file, verbatim): To compare two images

```json
          {
            "title": "To compare two images",
            "documentation": "This operation compares the largest face detected in the source image with each face detected in the target image.",
            "input": {
              "SourceImage": {
                "S3Object": {
                  "Bucket": "mybucket",
                  "Name": "mysourceimage"
                }
              },
              "TargetImage": {
                "S3Object": {
                  "Bucket": "mybucket",
                  "Name": "mytargetimage"
                }
              },
              "SimilarityThreshold": 90
            },
            "output": {
              "FaceMatches": [
                {
                  "Face": {
                    "BoundingBox": {
                      "Width": 0.25,
                      "Top": 0.4933333396911621,
                      "Left": 0.31888890266418457,
                      "Height": 0.33481481671333313
                    },
                    "Confidence": 99.9991226196289
                  },
                  "Similarity": 100
                }
              ],
              "SourceImageFace": {
                "BoundingBox": {
                  "Width": 0.25,
                  "Top": 0.4933333396911621,
                  "Left": 0.31888890266418457,
                  "Height": 0.33481481671333313
                },
                "Confidence": 99.9991226196289
              }
            }
          }
```

### `CopyProjectVersion`

- Note:<br>This operation applies only to Amazon Rekognition Custom Labels.<br>Copies a version of an Amazon Rekognition Custom Labels model from a source project to a destination project. The source and destination projects can be in different AWS accounts but must be in the same AWS Region. You can't copy a model to another AWS service.<br>To copy a model version to a different AWS account, you need to create a resource-based policy known as a project policy. You attach the project policy to the source project by calling PutProjectPolicy. The project policy gives permission to copy the model version from a trusting AWS account to a trusted account.<br>For more information creating and attaching a project policy, see Attaching a project policy (SDK) in the Amazon Rekognition Custom Labels Developer Guide.<br>If you are copying a model version to a project in the same AWS account, you don't need to create a project policy.<br>Note:<br>Copying project versions is supported only for Custom Labels models.<br>To copy a model, the destination project, source project, and source model version must already exist.<br>Copying a model version takes a while to complete. To get the current status, call DescribeProjectVersions and check the value of `Status` in the ProjectVersionDescription object. The copy operation has finished when the value of `Status` is `COPYING_COMPLETED`.<br>This operation requires permissions to perform the `rekognition:CopyProjectVersion` action.
- HTTP: `POST /` with `X-Amz-Target: RekognitionService.CopyProjectVersion`
- CLI: `aws rekognition copy-project-version`
- boto3: `copy_project_version` (client `rekognition`)
- IAM actions: `rekognition:CopyProjectVersion`, `rekognition:CreateProjectVersion`, `rekognition:TagResource`

Request (`CopyProjectVersionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceProjectArn` | string | yes | length 20..2048; pattern `^(^arn:[a-z\d-]+:rekognition:[a-z\d-]+:\d{12}:project\/[a-zA-Z0-9_.\-]{1,255}\/[0-9]+$)$` | The ARN of the source project in the trusting AWS account. |
| `SourceProjectVersionArn` | string | yes | length 20..2048; pattern `^(^arn:[a-z\d-]+:rekognition:[a-z\d-]+:\d{12}:project\/[a-zA-Z0-9_.\-]{1,255}\/version\/[a-zA-Z0-9_.\-]{1,255}\/[0-9]+$)$` | The ARN of the model version in the source project that you want to copy to a destination project. |
| `DestinationProjectArn` | string | yes | length 20..2048; pattern `^(^arn:[a-z\d-]+:rekognition:[a-z\d-]+:\d{12}:project\/[a-zA-Z0-9_.\-]{1,255}\/[0-9]+$)$` | The ARN of the project in the trusted AWS account that you want to copy the model version to. |
| `VersionName` | string | yes | length 1..255; pattern `^[a-zA-Z0-9_.\-]+$` | A name for the version of the model that's copied to the destination project. |
| `OutputConfig` | [OutputConfig](shapes-1.md#outputconfig) | yes |  | The S3 bucket and folder location where the training output for the source model version is placed. |
| `Tags` | map<string, string> | no | length 0..200 | The key-value tags to assign to the model version. |
| `KmsKeyId` | string | no | length 1..2048; pattern `^[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,2048}$` | The identifier for your AWS Key Management Service key (AWS KMS key). You can supply the Amazon Resource Name (ARN) of your KMS key, the ID of your KMS key, an alias for your KMS key, or an alias ARN. The key is used to encrypt training results and manifest files written to the output Amazon S3 bucket (`OutputConfig`).<br>If you choose to use your own KMS key, you need the following permissions on the KMS key.<br>- kms:CreateGrant<br>- kms:DescribeKey<br>- kms:GenerateDataKey<br>- kms:Decrypt<br>If you don't specify a value for `KmsKeyId`, images copied into the service are encrypted using a key that AWS owns and manages. |

Response (`CopyProjectVersionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ProjectVersionArn` | string | length 20..2048; pattern `^(^arn:[a-z\d-]+:rekognition:[a-z\d-]+:\d{12}:project\/[a-zA-Z0-9_.\-]{1,255}\/version\/[a-zA-Z0-9_.\-]{1,255}\/[0-9]+$)$` | The ARN of the copied model version in the destination project. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ResourceInUseException`](shapes-2.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

Example from the model (`smithy.api#examples` of `CopyProjectVersion`, lines 1326-1346 of the model file, verbatim): CopyProjectVersion

```json
          {
            "title": "CopyProjectVersion",
            "documentation": "Copies a version of an Amazon Rekognition Custom Labels model from a source project to a destination project.",
            "input": {
              "SourceProjectArn": "arn:aws:rekognition:us-east-1:111122223333:project/SourceProject/16565123456",
              "SourceProjectVersionArn": "arn:aws:rekognition:us-east-1:111122223333:project/SourceProject/version/model_1/1656611123456",
              "DestinationProjectArn": "arn:aws:rekognition:us-east-1:555555555555:project/DestinationProject/1656705098765",
              "VersionName": "DestinationVersionName_cross_account",
              "OutputConfig": {
                "S3Bucket": "bucket-name",
                "S3KeyPrefix": "path_to_folder"
              },
              "Tags": {
                "key1": "val1"
              },
              "KmsKeyId": "arn:1234abcd-12ab-34cd-56ef-1234567890ab"
            },
            "output": {
              "ProjectVersionArn": "arn:aws:rekognition:us-east-1:555555555555:project/DestinationProject/version/DestinationVersionName_cross_account/16567050987651"
            }
          }
```

### `CreateCollection`

- Creates a collection in an AWS Region. You can add faces to the collection using the IndexFaces operation.<br>For example, you might create collections, one for each of your application users. A user can then index faces using the `IndexFaces` operation and persist results in a specific collection. Then, a user can search the collection for faces in the user-specific container.<br>When you create a collection, it is associated with the latest version of the face model version.<br>Note:<br>Collection names are case-sensitive.<br>This operation requires permissions to perform the `rekognition:CreateCollection` action. If you want to tag your collection, you also require permission to perform the `rekognition:TagResource` operation.
- HTTP: `POST /` with `X-Amz-Target: RekognitionService.CreateCollection`
- CLI: `aws rekognition create-collection`
- boto3: `create_collection` (client `rekognition`)
- IAM actions: `rekognition:CreateCollection`, `rekognition:TagResource`

Request (`CreateCollectionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CollectionId` | string | yes | length 1..255; pattern `^[a-zA-Z0-9_.\-]+$` | ID for the collection that you are creating. |
| `Tags` | map<string, string> | no | length 0..200 | A set of tags (key-value pairs) that you want to attach to the collection. |

Response (`CreateCollectionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `StatusCode` | integer | range 0.. | HTTP status code indicating the result of the operation. |
| `CollectionArn` | string |  | Amazon Resource Name (ARN) of the collection. You can use this to manage permissions on your resources. |
| `FaceModelVersion` | string |  | Version number of the face detection model associated with the collection you are creating. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ResourceAlreadyExistsException`](shapes-2.md#resourcealreadyexistsexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

Example from the model (`smithy.api#examples` of `CreateCollection`, lines 1474-1484 of the model file, verbatim): To create a collection

```json
          {
            "title": "To create a collection",
            "documentation": "This operation creates a Rekognition collection for storing image data.",
            "input": {
              "CollectionId": "myphotos"
            },
            "output": {
              "StatusCode": 200,
              "CollectionArn": "aws:rekognition:us-west-2:123456789012:collection/myphotos"
            }
          }
```

### `CreateDataset`

- Note:<br>This operation applies only to Amazon Rekognition Custom Labels.<br>Creates a new Amazon Rekognition Custom Labels dataset. You can create a dataset by using an Amazon Sagemaker format manifest file or by copying an existing Amazon Rekognition Custom Labels dataset.<br>To create a training dataset for a project, specify `TRAIN` for the value of `DatasetType`. To create the test dataset for a project, specify `TEST` for the value of `DatasetType`.<br>The response from `CreateDataset` is the Amazon Resource Name (ARN) for the dataset. Creating a dataset takes a while to complete. Use DescribeDataset to check the current status. The dataset created successfully if the value of `Status` is `CREATE_COMPLETE`.<br>To check if any non-terminal errors occurred, call ListDatasetEntries and check for the presence of `errors` lists in the JSON Lines.<br>Dataset creation fails if a terminal error occurs (`Status` = `CREATE_FAILED`). Currently, you can't access the terminal error information.<br>For more information, see Creating dataset in the Amazon Rekognition Custom Labels Developer Guide.<br>This operation requires permissions to perform the `rekognition:CreateDataset` action. If you want to copy an existing dataset, you also require permission to perform the `rekognition:ListDatasetEntries` action.
- HTTP: `POST /` with `X-Amz-Target: RekognitionService.CreateDataset`
- CLI: `aws rekognition create-dataset`
- boto3: `create_dataset` (client `rekognition`)
- IAM actions: `rekognition:CreateDataset`, `rekognition:ListDatasetEntries`, `rekognition:TagResource`

Request (`CreateDatasetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatasetSource` | [DatasetSource](shapes-2.md#datasetsource) | no |  | The source files for the dataset. You can specify the ARN of an existing dataset or specify the Amazon S3 bucket location of an Amazon Sagemaker format manifest file. If you don't specify `datasetSource`, an empty dataset is created. To add labeled images to the dataset, You can use the console or call UpdateDatasetEntries. |
| `DatasetType` | [DatasetType](shapes-1.md#datasettype) | yes |  | The type of the dataset. Specify `TRAIN` to create a training dataset. Specify `TEST` to create a test dataset. |
| `ProjectArn` | string | yes | length 20..2048; pattern `^(^arn:[a-z\d-]+:rekognition:[a-z\d-]+:\d{12}:project\/[a-zA-Z0-9_.\-]{1,255}\/[0-9]+$)$` | The ARN of the Amazon Rekognition Custom Labels project to which you want to asssign the dataset. |
| `Tags` | map<string, string> | no | length 0..200 | A set of tags (key-value pairs) that you want to attach to the dataset. |

Response (`CreateDatasetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DatasetArn` | string | length 20..2048; pattern `^(^arn:[a-z\d-]+:rekognition:[a-z\d-]+:\d{12}:project\/[a-zA-Z0-9_.\-]{1,255}\/dataset\/(train\|test)\/[0-9]+$)$` | The ARN of the created Amazon Rekognition Custom Labels dataset. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidS3ObjectException`](shapes-1.md#invalids3objectexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ResourceAlreadyExistsException`](shapes-2.md#resourcealreadyexistsexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

Example from the model (`smithy.api#examples` of `CreateDataset`, lines 1575-1593 of the model file, verbatim): To create an Amazon Rekognition Custom Labels dataset

```json
          {
            "title": "To create an Amazon Rekognition Custom Labels dataset",
            "documentation": "Creates an Amazon Rekognition Custom Labels dataset with a manifest file stored in an Amazon S3 bucket.",
            "input": {
              "DatasetSource": {
                "GroundTruthManifest": {
                  "S3Object": {
                    "Bucket": "my-bucket",
                    "Name": "datasets/flowers_training/manifests/output/output.manifest"
                  }
                }
              },
              "DatasetType": "TRAIN",
              "ProjectArn": "arn:aws:rekognition:us-east-1:111122223333:project/my-project/1690474772815"
            },
            "output": {
              "DatasetArn": "arn:aws:rekognition:us-east-1:111122223333:project/my-project/dataset/train/1690476084535"
            }
          }
```

### `CreateFaceLivenessSession`

- This API operation initiates a Face Liveness session. It returns a `SessionId`, which you can use to start streaming Face Liveness video and get the results for a Face Liveness session.<br>You can use the `OutputConfig` option in the Settings parameter to provide an Amazon S3 bucket location. The Amazon S3 bucket stores reference images and audit images. If no Amazon S3 bucket is defined, raw bytes are sent instead.<br>You can use `AuditImagesLimit` to limit the number of audit images returned when `GetFaceLivenessSessionResults` is called. This number is between 0 and 4. By default, it is set to 0. The limit is best effort and based on the duration of the selfie-video.<br>You can use the `ChallengePreferences` option in the `Settings` parameter to choose between the 'FaceMovementAndLightChallenge' or FaceMovementChallenge' settings. See the [Shared Responsibility](https://docs.aws.amazon.com/rekognition/latest/dg/face-liveness-shared-responsibility-model.html) page for details on guidance for which setting to choose between these two settings depending on your use case and preferences. This parameter is optional and if no parameter is provided, then the 'FaceMovementAndLightChallenge' settings is applied by default.
- HTTP: `POST /` with `X-Amz-Target: RekognitionService.CreateFaceLivenessSession`
- CLI: `aws rekognition create-face-liveness-session`
- boto3: `create_face_liveness_session` (client `rekognition`)
- IAM actions: `rekognition:CreateFaceLivenessSession`
- Idempotent

Request (`CreateFaceLivenessSessionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KmsKeyId` | string | no | length 1..2048; pattern `^[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,2048}$` | The identifier for your AWS Key Management Service key (AWS KMS key). Used to encrypt audit images and reference images. |
| `Settings` | [CreateFaceLivenessSessionRequestSettings](shapes-2.md#createfacelivenesssessionrequestsettings) | no |  | A session settings object. It contains settings for the operation to be performed. For Face Liveness, it accepts `OutputConfig` and `AuditImagesLimit`. |
| `ClientRequestToken` | string | no | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | Idempotent token is used to recognize the Face Liveness request. If the same token is used with multiple `CreateFaceLivenessSession` requests, the same session is returned. This token is employed to avoid unintentionally creating the same session multiple times. |

Response (`CreateFaceLivenessSessionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SessionId` | string | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | A unique 128-bit UUID identifying a Face Liveness session. A new sessionID must be used for every Face Liveness check. If a given sessionID is used for subsequent Face Liveness checks, the checks will fail. Additionally, a SessionId expires 3 minutes after it's sent, making all Liveness data associated with the session (e.g., sessionID, reference image, audit images, etc.) unavailable. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `CreateProject`

- Creates a new Amazon Rekognition project. A project is a group of resources (datasets, model versions) that you use to create and manage a Amazon Rekognition Custom Labels Model or custom adapter. You can specify a feature to create the project with, if no feature is specified then Custom Labels is used by default. For adapters, you can also choose whether or not to have the project auto update by using the AutoUpdate argument. This operation requires permissions to perform the `rekognition:CreateProject` action.
- HTTP: `POST /` with `X-Amz-Target: RekognitionService.CreateProject`
- CLI: `aws rekognition create-project`
- boto3: `create_project` (client `rekognition`)
- IAM actions: `rekognition:CreateProject`, `rekognition:TagResource`

Request (`CreateProjectRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProjectName` | string | yes | length 1..255; pattern `^[a-zA-Z0-9_.\-]+$` | The name of the project to create. |
| `Feature` | [CustomizationFeature](shapes-1.md#customizationfeature) | no |  | Specifies feature that is being customized. If no value is provided CUSTOM_LABELS is used as a default. |
| `AutoUpdate` | [ProjectAutoUpdate](shapes-1.md#projectautoupdate) | no |  | Specifies whether automatic retraining should be attempted for the versions of the project. Automatic retraining is done as a best effort. Required argument for Content Moderation. Applicable only to adapters. |
| `Tags` | map<string, string> | no | length 0..200 | A set of tags (key-value pairs) that you want to attach to the project. |

Response (`CreateProjectResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ProjectArn` | string | length 20..2048; pattern `^(^arn:[a-z\d-]+:rekognition:[a-z\d-]+:\d{12}:project\/[a-zA-Z0-9_.\-]{1,255}\/[0-9]+$)$` | The Amazon Resource Name (ARN) of the new project. You can use the ARN to configure IAM access to the project. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ResourceInUseException`](shapes-2.md#resourceinuseexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

Example from the model (`smithy.api#examples` of `CreateProject`, lines 1776-1785 of the model file, verbatim): To create an Amazon Rekognition Custom Labels project

```json
          {
            "title": "To create an Amazon Rekognition Custom Labels project",
            "documentation": "Creates an Amazon Rekognition Custom Labels project.",
            "input": {
              "ProjectName": "my-project"
            },
            "output": {
              "ProjectArn": "arn:aws:rekognition:us-east-1:111122223333:project/my-project/1690405809285"
            }
          }
```

### `CreateProjectVersion`

- Creates a new version of Amazon Rekognition project (like a Custom Labels model or a custom adapter) and begins training. Models and adapters are managed as part of a Rekognition project. The response from `CreateProjectVersion` is an Amazon Resource Name (ARN) for the project version.<br>The FeatureConfig operation argument allows you to configure specific model or adapter settings. You can provide a description to the project version by using the VersionDescription argment. Training can take a while to complete. You can get the current status by calling DescribeProjectVersions. Training completed successfully if the value of the `Status` field is `TRAINING_COMPLETED`. Once training has successfully completed, call DescribeProjectVersions to get the training results and evaluate the model.<br>This operation requires permissions to perform the `rekognition:CreateProjectVersion` action.<br>Note:<br>The following applies only to projects with Amazon Rekognition Custom Labels as the chosen feature:<br>You can train a model in a project that doesn't have associated datasets by specifying manifest files in the `TrainingData` and `TestingData` fields.<br>If you open the console after training a model with manifest files, Amazon Rekognition Custom Labels creates the datasets for you using the most recent manifest files. You can no longer train a model version for the project by specifying manifest files.<br>Instead of training with a project without associated datasets, we recommend that you use the manifest files to create training and test datasets for the project.
- HTTP: `POST /` with `X-Amz-Target: RekognitionService.CreateProjectVersion`
- CLI: `aws rekognition create-project-version`
- boto3: `create_project_version` (client `rekognition`)
- IAM actions: `rekognition:CreateProjectVersion`, `rekognition:TagResource`

Request (`CreateProjectVersionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProjectArn` | string | yes | length 20..2048; pattern `^(^arn:[a-z\d-]+:rekognition:[a-z\d-]+:\d{12}:project\/[a-zA-Z0-9_.\-]{1,255}\/[0-9]+$)$` | The ARN of the Amazon Rekognition project that will manage the project version you want to train. |
| `VersionName` | string | yes | length 1..255; pattern `^[a-zA-Z0-9_.\-]+$` | A name for the version of the project version. This value must be unique. |
| `OutputConfig` | [OutputConfig](shapes-1.md#outputconfig) | yes |  | The Amazon S3 bucket location to store the results of training. The bucket can be any S3 bucket in your AWS account. You need `s3:PutObject` permission on the bucket. |
| `TrainingData` | [TrainingData](shapes-2.md#trainingdata) | no |  | Specifies an external manifest that the services uses to train the project version. If you specify `TrainingData` you must also specify `TestingData`. The project must not have any associated datasets. |
| `TestingData` | [TestingData](shapes-2.md#testingdata) | no |  | Specifies an external manifest that the service uses to test the project version. If you specify `TestingData` you must also specify `TrainingData`. The project must not have any associated datasets. |
| `Tags` | map<string, string> | no | length 0..200 | A set of tags (key-value pairs) that you want to attach to the project version. |
| `KmsKeyId` | string | no | length 1..2048; pattern `^[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,2048}$` | The identifier for your AWS Key Management Service key (AWS KMS key). You can supply the Amazon Resource Name (ARN) of your KMS key, the ID of your KMS key, an alias for your KMS key, or an alias ARN. The key is used to encrypt training images, test images, and manifest files copied into the service for the project version. Your source images are unaffected. The key is also used to encrypt training results and manifest files written to the output Amazon S3 bucket (`OutputConfig`).<br>If you choose to use your own KMS key, you need the following permissions on the KMS key.<br>- kms:CreateGrant<br>- kms:DescribeKey<br>- kms:GenerateDataKey<br>- kms:Decrypt<br>If you don't specify a value for `KmsKeyId`, images copied into the service are encrypted using a key that AWS owns and manages. |
| `VersionDescription` | string | no | length 1..255; pattern `^[a-zA-Z0-9-_. ()':,;?]+$` | A description applied to the project version being created. |
| `FeatureConfig` | [CustomizationFeatureConfig](shapes-1.md#customizationfeatureconfig) | no |  | Feature-specific configuration of the training job. If the job configuration does not match the feature type associated with the project, an InvalidParameterException is returned. |

Response (`CreateProjectVersionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ProjectVersionArn` | string | length 20..2048; pattern `^(^arn:[a-z\d-]+:rekognition:[a-z\d-]+:\d{12}:project\/[a-zA-Z0-9_.\-]{1,255}\/version\/[a-zA-Z0-9_.\-]{1,255}\/[0-9]+$)$` | The ARN of the model or the project version that was created. Use `DescribeProjectVersion` to get the current status of the training operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ResourceInUseException`](shapes-2.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

Example from the model (`smithy.api#examples` of `CreateProjectVersion`, lines 1876-1890 of the model file, verbatim): To train an Amazon Rekognition Custom Labels model

```json
          {
            "title": "To train an Amazon Rekognition Custom Labels model",
            "documentation": "Trains a version of an Amazon Rekognition Custom Labels model.",
            "input": {
              "ProjectArn": "arn:aws:rekognition:us-east-1:111122223333:project/my-project/1690474772815",
              "VersionName": "1",
              "OutputConfig": {
                "S3Bucket": "output_bucket",
                "S3KeyPrefix": "output_folder"
              }
            },
            "output": {
              "ProjectVersionArn": "arn:aws:rekognition:us-east-1:111122223333:project/my-project/version/1/1690556751958"
            }
          }
```

### `CreateStreamProcessor`

- Important:<br>Service availability notice: Streaming Video and Bulk Image Analysis is no longer available to new customers. For more information, see [Rekognition feature availability changes](https://docs.aws.amazon.com/rekognition/latest/dg/rekognition-availability-changes.html).<br>This change does not impact the availability of other Amazon Rekognition features.<br>Creates an Amazon Rekognition stream processor that you can use to detect and recognize faces or to detect labels in a streaming video.<br>Amazon Rekognition Video is a consumer of live video from Amazon Kinesis Video Streams. There are two different settings for stream processors in Amazon Rekognition: detecting faces and detecting labels.<br>- If you are creating a stream processor for detecting faces, you provide as input a Kinesis video stream (`Input`) and a Kinesis data stream (`Output`) stream for receiving the output. You must use the `FaceSearch` option in `Settings`, specifying the collection that contains the faces you want to recognize. After you have finished analyzing a streaming video, use StopStreamProcessor to stop processing.<br>- If you are creating a stream processor to detect labels, you provide as input a Kinesis video stream (`Input`), Amazon S3 bucket information (`Output`), and an Amazon SNS topic ARN (`NotificationChannel`). You can also provide a KMS key ID to encrypt the data sent to your Amazon S3 bucket. You specify what you want to detect by using the `ConnectedHome` option in settings, and selecting one of the following: `PERSON`, `PET`, `PACKAGE`, `ALL` You can also specify where in the frame you want Amazon Rekognition to monitor with `RegionsOfInterest`. When you run the StartStreamProcessor operation on a label detection stream processor, you input start and stop information to determine the length of the processing time.<br>Use `Name` to assign an identifier for the stream processor. You use `Name` to manage the stream processor. For example, you can start processing the source video by calling StartStreamProcessor with the `Name` field.<br>This operation requires permissions to perform the `rekognition:CreateStreamProcessor` action. If you want to tag your stream processor, you also require permission to perform the `rekognition:TagResource` operation.
- HTTP: `POST /` with `X-Amz-Target: RekognitionService.CreateStreamProcessor`
- CLI: `aws rekognition create-stream-processor`
- boto3: `create_stream_processor` (client `rekognition`)
- IAM actions: `rekognition:CreateStreamProcessor`, `rekognition:TagResource`, `iam:PassRole`

Request (`CreateStreamProcessorRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Input` | [StreamProcessorInput](shapes-2.md#streamprocessorinput) | yes |  | Kinesis video stream stream that provides the source streaming video. If you are using the AWS CLI, the parameter name is `StreamProcessorInput`. This is required for both face search and label detection stream processors. |
| `Output` | [StreamProcessorOutput](shapes-2.md#streamprocessoroutput) | yes |  | Kinesis data stream stream or Amazon S3 bucket location to which Amazon Rekognition Video puts the analysis results. If you are using the AWS CLI, the parameter name is `StreamProcessorOutput`. This must be a S3Destination of an Amazon S3 bucket that you own for a label detection stream processor or a Kinesis data stream ARN for a face search stream processor. |
| `Name` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.\-]+$` | An identifier you assign to the stream processor. You can use `Name` to manage the stream processor. For example, you can get the current status of the stream processor by calling DescribeStreamProcessor. `Name` is idempotent. This is required for both face search and label detection stream processors. |
| `Settings` | [StreamProcessorSettings](shapes-2.md#streamprocessorsettings) | yes |  | Input parameters used in a streaming video analyzed by a stream processor. You can use `FaceSearch` to recognize faces in a streaming video, or you can use `ConnectedHome` to detect labels. |
| `RoleArn` | string | yes | pattern `^arn:aws:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Number (ARN) of the IAM role that allows access to the stream processor. The IAM role provides Rekognition read permissions for a Kinesis stream. It also provides write permissions to an Amazon S3 bucket and Amazon Simple Notification Service topic for a label detection stream processor. This is required for both face search and label detection stream processors. |
| `Tags` | map<string, string> | no | length 0..200 | A set of tags (key-value pairs) that you want to attach to the stream processor. |
| `NotificationChannel` | [StreamProcessorNotificationChannel](shapes-2.md#streamprocessornotificationchannel) | no |  |  |
| `KmsKeyId` | string | no | length 1..2048; pattern `^[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,2048}$` | The identifier for your AWS Key Management Service key (AWS KMS key). This is an optional parameter for label detection stream processors and should not be used to create a face search stream processor. You can supply the Amazon Resource Name (ARN) of your KMS key, the ID of your KMS key, an alias for your KMS key, or an alias ARN. The key is used to encrypt results and data published to your Amazon S3 bucket, which includes image frames and hero images. Your source images are unaffected. |
| `RegionsOfInterest` | list<[RegionOfInterest](shapes-2.md#regionofinterest)> | no | length 0..10 | Specifies locations in the frames where Amazon Rekognition checks for objects or people. You can specify up to 10 regions of interest, and each region has either a polygon or a bounding box. This is an optional parameter for label detection stream processors and should not be used to create a face search stream processor. |
| `DataSharingPreference` | [StreamProcessorDataSharingPreference](shapes-2.md#streamprocessordatasharingpreference) | no |  | Shows whether you are sharing data with Rekognition to improve model performance. You can choose this option at the account level or on a per-stream basis. Note that if you opt out at the account level this setting is ignored on individual streams. |

Response (`CreateStreamProcessorResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `StreamProcessorArn` | string | pattern `^(^arn:[a-z\d-]+:rekognition:[a-z\d-]+:\d{12}:streamprocessor\/.+$)$` | Amazon Resource Number for the newly created stream processor. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ResourceInUseException`](shapes-2.md#resourceinuseexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `CreateUser`

- Creates a new User within a collection specified by `CollectionId`. Takes `UserId` as a parameter, which is a user provided ID which should be unique within the collection. The provided `UserId` will alias the system generated UUID to make the `UserId` more user friendly.<br>Uses a `ClientToken`, an idempotency token that ensures a call to `CreateUser` completes only once. If the value is not supplied, the AWS SDK generates an idempotency token for the requests. This prevents retries after a network error results from making multiple `CreateUser` calls.
- HTTP: `POST /` with `X-Amz-Target: RekognitionService.CreateUser`
- CLI: `aws rekognition create-user`
- boto3: `create_user` (client `rekognition`)
- IAM actions: `rekognition:CreateUser`

Request (`CreateUserRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CollectionId` | string | yes | length 1..255; pattern `^[a-zA-Z0-9_.\-]+$` | The ID of an existing collection to which the new UserID needs to be created. |
| `UserId` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.\-:]+$` | ID for the UserID to be created. This ID needs to be unique within the collection. |
| `ClientRequestToken` | string | no | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | Idempotent token used to identify the request to `CreateUser`. If you use the same token with multiple `CreateUser` requests, the same response is returned. Use ClientRequestToken to prevent the same request from being processed more than once. |

Response (`CreateUserResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`IdempotentParameterMismatchException`](shapes-1.md#idempotentparametermismatchexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

Example from the model (`smithy.api#examples` of `CreateUser`, lines 2135-2142 of the model file, verbatim): CreateUser

```json
          {
            "title": "CreateUser",
            "documentation": "Creates a new User within a collection specified by CollectionId.",
            "input": {
              "CollectionId": "MyCollection",
              "UserId": "DemoUser"
            }
          }
```

### `DeleteCollection`

- Deletes the specified collection. Note that this operation removes all faces in the collection. For an example, see [Deleting a collection](https://docs.aws.amazon.com/rekognition/latest/dg/delete-collection-procedure.html).<br>This operation requires permissions to perform the `rekognition:DeleteCollection` action.
- HTTP: `POST /` with `X-Amz-Target: RekognitionService.DeleteCollection`
- CLI: `aws rekognition delete-collection`
- boto3: `delete_collection` (client `rekognition`)
- IAM actions: `rekognition:DeleteCollection`

Request (`DeleteCollectionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CollectionId` | string | yes | length 1..255; pattern `^[a-zA-Z0-9_.\-]+$` | ID of the collection to delete. |

Response (`DeleteCollectionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `StatusCode` | integer | range 0.. | HTTP status code that indicates the result of the operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

Example from the model (`smithy.api#examples` of `DeleteCollection`, lines 2653-2662 of the model file, verbatim): To delete a collection

```json
          {
            "title": "To delete a collection",
            "documentation": "This operation deletes a Rekognition collection.",
            "input": {
              "CollectionId": "myphotos"
            },
            "output": {
              "StatusCode": 200
            }
          }
```

### `DeleteDataset`

- Note:<br>This operation applies only to Amazon Rekognition Custom Labels.<br>Deletes an existing Amazon Rekognition Custom Labels dataset. Deleting a dataset might take while. Use DescribeDataset to check the current status. The dataset is still deleting if the value of `Status` is `DELETE_IN_PROGRESS`. If you try to access the dataset after it is deleted, you get a `ResourceNotFoundException` exception.<br>You can't delete a dataset while it is creating (`Status` = `CREATE_IN_PROGRESS`) or if the dataset is updating (`Status` = `UPDATE_IN_PROGRESS`).<br>This operation requires permissions to perform the `rekognition:DeleteDataset` action.
- HTTP: `POST /` with `X-Amz-Target: RekognitionService.DeleteDataset`
- CLI: `aws rekognition delete-dataset`
- boto3: `delete_dataset` (client `rekognition`)
- IAM actions: `rekognition:DeleteDataset`

Request (`DeleteDatasetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatasetArn` | string | yes | length 20..2048; pattern `^(^arn:[a-z\d-]+:rekognition:[a-z\d-]+:\d{12}:project\/[a-zA-Z0-9_.\-]{1,255}\/dataset\/(train\|test)\/[0-9]+$)$` | The ARN of the Amazon Rekognition Custom Labels dataset that you want to delete. |

Response (`DeleteDatasetResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ResourceInUseException`](shapes-2.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

Example from the model (`smithy.api#examples` of `DeleteDataset`, lines 2732-2739 of the model file, verbatim): To delete an Amazon Rekognition Custom Labels dataset

```json
          {
            "title": "To delete an Amazon Rekognition Custom Labels dataset",
            "documentation": "Deletes an Amazon Rekognition Custom Labels dataset.",
            "input": {
              "DatasetArn": "arn:aws:rekognition:us-east-1:111122223333:project/my-project/dataset/test/1690556733321"
            },
            "output": {}
          }
```

### `DeleteFaces`

- Deletes faces from a collection. You specify a collection ID and an array of face IDs to remove from the collection.<br>This operation requires permissions to perform the `rekognition:DeleteFaces` action.
- HTTP: `POST /` with `X-Amz-Target: RekognitionService.DeleteFaces`
- CLI: `aws rekognition delete-faces`
- boto3: `delete_faces` (client `rekognition`)
- IAM actions: `rekognition:DeleteFaces`

Request (`DeleteFacesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CollectionId` | string | yes | length 1..255; pattern `^[a-zA-Z0-9_.\-]+$` | Collection from which to remove the specific faces. |
| `FaceIds` | list<string> | yes | length 1..4096 | An array of face IDs to delete. |

Response (`DeleteFacesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DeletedFaces` | list<string> | length 1..4096 | An array of strings (face IDs) of the faces that were deleted. |
| `UnsuccessfulFaceDeletions` | list<[UnsuccessfulFaceDeletion](shapes-2.md#unsuccessfulfacedeletion)> | length 0..4096 | An array of any faces that weren't deleted. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

Example from the model (`smithy.api#examples` of `DeleteFaces`, lines 2796-2810 of the model file, verbatim): To delete a face

```json
          {
            "title": "To delete a face",
            "documentation": "This operation deletes one or more faces from a Rekognition collection.",
            "input": {
              "CollectionId": "myphotos",
              "FaceIds": [
                "ff43d742-0c13-5d16-a3e8-03d3f58e980b"
              ]
            },
            "output": {
              "DeletedFaces": [
                "ff43d742-0c13-5d16-a3e8-03d3f58e980b"
              ]
            }
          }
```

### `DeleteProject`

- Deletes a Amazon Rekognition project. To delete a project you must first delete all models or adapters associated with the project. To delete a model or adapter, see DeleteProjectVersion.<br>`DeleteProject` is an asynchronous operation. To check if the project is deleted, call DescribeProjects. The project is deleted when the project no longer appears in the response. Be aware that deleting a given project will also delete any `ProjectPolicies` associated with that project.<br>This operation requires permissions to perform the `rekognition:DeleteProject` action.
- HTTP: `POST /` with `X-Amz-Target: RekognitionService.DeleteProject`
- CLI: `aws rekognition delete-project`
- boto3: `delete_project` (client `rekognition`)
- IAM actions: `rekognition:DeleteProject`

Request (`DeleteProjectRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProjectArn` | string | yes | length 20..2048; pattern `^(^arn:[a-z\d-]+:rekognition:[a-z\d-]+:\d{12}:project\/[a-zA-Z0-9_.\-]{1,255}\/[0-9]+$)$` | The Amazon Resource Name (ARN) of the project that you want to delete. |

Response (`DeleteProjectResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Status` | [ProjectStatus](shapes-1.md#projectstatus) |  | The current status of the delete project operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ResourceInUseException`](shapes-2.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

Example from the model (`smithy.api#examples` of `DeleteProject`, lines 2890-2899 of the model file, verbatim): To delete an Amazon Rekognition Custom Labels project

```json
          {
            "title": "To delete an Amazon Rekognition Custom Labels project",
            "documentation": "Deletes an Amazon Rekognition Custom Labels projects.",
            "input": {
              "ProjectArn": "arn:aws:rekognition:us-east-1:111122223333:project/my-project/1690405809285"
            },
            "output": {
              "Status": "DELETING"
            }
          }
```

### `DeleteProjectPolicy`

- Note:<br>This operation applies only to Amazon Rekognition Custom Labels.<br>Deletes an existing project policy.<br>To get a list of project policies attached to a project, call ListProjectPolicies. To attach a project policy to a project, call PutProjectPolicy.<br>This operation requires permissions to perform the `rekognition:DeleteProjectPolicy` action.
- HTTP: `POST /` with `X-Amz-Target: RekognitionService.DeleteProjectPolicy`
- CLI: `aws rekognition delete-project-policy`
- boto3: `delete_project_policy` (client `rekognition`)
- IAM actions: `rekognition:DeleteProjectPolicy`

Request (`DeleteProjectPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProjectArn` | string | yes | length 20..2048; pattern `^(^arn:[a-z\d-]+:rekognition:[a-z\d-]+:\d{12}:project\/[a-zA-Z0-9_.\-]{1,255}\/[0-9]+$)$` | The Amazon Resource Name (ARN) of the project that the project policy you want to delete is attached to. |
| `PolicyName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.\-]+$` | The name of the policy that you want to delete. |
| `PolicyRevisionId` | string | no | length 0..64; pattern `^[0-9A-Fa-f]+$` | The ID of the project policy revision that you want to delete. |

Response (`DeleteProjectPolicyResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidPolicyRevisionIdException`](shapes-1.md#invalidpolicyrevisionidexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

Example from the model (`smithy.api#examples` of `DeleteProjectPolicy`, lines 2937-2946 of the model file, verbatim): DeleteProjectPolicy

```json
          {
            "title": "DeleteProjectPolicy",
            "documentation": "This operation deletes a revision of an existing project policy from an Amazon Rekognition Custom Labels project.",
            "input": {
              "ProjectArn": "arn:aws:rekognition:us-east-1:111122223333:project/SourceProject/1656557123456",
              "PolicyName": "testPolicy1",
              "PolicyRevisionId": "3b274c25e9203a56a99e00e3ff205fbc"
            },
            "output": {}
          }
```

### `DeleteProjectVersion`

- Deletes a Rekognition project model or project version, like a Amazon Rekognition Custom Labels model or a custom adapter.<br>You can't delete a project version if it is running or if it is training. To check the status of a project version, use the Status field returned from DescribeProjectVersions. To stop a project version call StopProjectVersion. If the project version is training, wait until it finishes.<br>This operation requires permissions to perform the `rekognition:DeleteProjectVersion` action.
- HTTP: `POST /` with `X-Amz-Target: RekognitionService.DeleteProjectVersion`
- CLI: `aws rekognition delete-project-version`
- boto3: `delete_project_version` (client `rekognition`)
- IAM actions: `rekognition:DeleteProjectVersion`

Request (`DeleteProjectVersionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProjectVersionArn` | string | yes | length 20..2048; pattern `^(^arn:[a-z\d-]+:rekognition:[a-z\d-]+:\d{12}:project\/[a-zA-Z0-9_.\-]{1,255}\/version\/[a-zA-Z0-9_.\-]{1,255}\/[0-9]+$)$` | The Amazon Resource Name (ARN) of the project version that you want to delete. |

Response (`DeleteProjectVersionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Status` | [ProjectVersionStatus](shapes-1.md#projectversionstatus) |  | The status of the deletion operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ResourceInUseException`](shapes-2.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

Example from the model (`smithy.api#examples` of `DeleteProjectVersion`, lines 3048-3057 of the model file, verbatim): To delete an Amazon Rekognition Custom Labels model

```json
          {
            "title": "To delete an Amazon Rekognition Custom Labels model",
            "documentation": "Deletes a version of an Amazon Rekognition Custom Labels model.",
            "input": {
              "ProjectVersionArn": "arn:aws:rekognition:us-east-1:111122223333:project/my-project/version/1/1690556751958"
            },
            "output": {
              "Status": "DELETING"
            }
          }
```

### `DeleteStreamProcessor`

- Important:<br>Service availability notice: Streaming Video and Bulk Image Analysis is no longer available to new customers. For more information, see [Rekognition feature availability changes](https://docs.aws.amazon.com/rekognition/latest/dg/rekognition-availability-changes.html).<br>This change does not impact the availability of other Amazon Rekognition features.<br>Deletes the stream processor identified by `Name`. You assign the value for `Name` when you create the stream processor with CreateStreamProcessor. You might not be able to use the same name for a stream processor for a few seconds after calling `DeleteStreamProcessor`.
- HTTP: `POST /` with `X-Amz-Target: RekognitionService.DeleteStreamProcessor`
- CLI: `aws rekognition delete-stream-processor`
- boto3: `delete_stream_processor` (client `rekognition`)
- IAM actions: `rekognition:DeleteStreamProcessor`

Request (`DeleteStreamProcessorRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.\-]+$` | The name of the stream processor you want to delete. |

Response (`DeleteStreamProcessorResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ResourceInUseException`](shapes-2.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `DeleteUser`

- Deletes the specified UserID within the collection. Faces that are associated with the UserID are disassociated from the UserID before deleting the specified UserID. If the specified `Collection` or `UserID` is already deleted or not found, a `ResourceNotFoundException` will be thrown. If the action is successful with a 200 response, an empty HTTP body is returned.
- HTTP: `POST /` with `X-Amz-Target: RekognitionService.DeleteUser`
- CLI: `aws rekognition delete-user`
- boto3: `delete_user` (client `rekognition`)
- IAM actions: `rekognition:DeleteUser`

Request (`DeleteUserRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CollectionId` | string | yes | length 1..255; pattern `^[a-zA-Z0-9_.\-]+$` | The ID of an existing collection from which the UserID needs to be deleted. |
| `UserId` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.\-:]+$` | ID for the UserID to be deleted. |
| `ClientRequestToken` | string | no | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | Idempotent token used to identify the request to `DeleteUser`. If you use the same token with multiple `DeleteUser`requests, the same response is returned. Use ClientRequestToken to prevent the same request from being processed more than once. |

Response (`DeleteUserResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`IdempotentParameterMismatchException`](shapes-1.md#idempotentparametermismatchexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `DescribeCollection`

- Describes the specified collection. You can use `DescribeCollection` to get information, such as the number of faces indexed into a collection and the version of the model used by the collection for face detection.<br>For more information, see Describing a Collection in the Amazon Rekognition Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: RekognitionService.DescribeCollection`
- CLI: `aws rekognition describe-collection`
- boto3: `describe_collection` (client `rekognition`)
- IAM actions: `rekognition:DescribeCollection`

Request (`DescribeCollectionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CollectionId` | string | yes | length 1..255; pattern `^[a-zA-Z0-9_.\-]+$` | The ID of the collection to describe. |

Response (`DescribeCollectionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FaceCount` | long | range 0.. | The number of faces that are indexed into the collection. To index faces into a collection, use IndexFaces. |
| `FaceModelVersion` | string |  | The version of the face model that's used by the collection for face detection.<br>For more information, see Model versioning in the Amazon Rekognition Developer Guide. |
| `CollectionARN` | string |  | The Amazon Resource Name (ARN) of the collection. |
| `CreationTimestamp` | timestamp |  | The number of milliseconds since the Unix epoch time until the creation of the collection. The Unix epoch time is 00:00:00 Coordinated Universal Time (UTC), Thursday, 1 January 1970. |
| `UserCount` | long | range 0.. | The number of UserIDs assigned to the specified colleciton. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `DescribeDataset`

- Note:<br>This operation applies only to Amazon Rekognition Custom Labels.<br>Describes an Amazon Rekognition Custom Labels dataset. You can get information such as the current status of a dataset and statistics about the images and labels in a dataset.<br>This operation requires permissions to perform the `rekognition:DescribeDataset` action.
- HTTP: `POST /` with `X-Amz-Target: RekognitionService.DescribeDataset`
- CLI: `aws rekognition describe-dataset`
- boto3: `describe_dataset` (client `rekognition`)
- IAM actions: `rekognition:DescribeDataset`

Request (`DescribeDatasetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatasetArn` | string | yes | length 20..2048; pattern `^(^arn:[a-z\d-]+:rekognition:[a-z\d-]+:\d{12}:project\/[a-zA-Z0-9_.\-]{1,255}\/dataset\/(train\|test)\/[0-9]+$)$` | The Amazon Resource Name (ARN) of the dataset that you want to describe. |

Response (`DescribeDatasetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DatasetDescription` | [DatasetDescription](shapes-1.md#datasetdescription) |  | The description for the dataset. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `DescribeProjectVersions`

- Lists and describes the versions of an Amazon Rekognition project. You can specify up to 10 model or adapter versions in `ProjectVersionArns`. If you don't specify a value, descriptions for all model/adapter versions in the project are returned.<br>This operation requires permissions to perform the `rekognition:DescribeProjectVersions` action.
- HTTP: `POST /` with `X-Amz-Target: RekognitionService.DescribeProjectVersions`
- CLI: `aws rekognition describe-project-versions`
- boto3: `describe_project_versions` (client `rekognition`)
- IAM actions: `rekognition:DescribeProjectVersions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ProjectVersionDescriptions`, pageSize `MaxResults`

Request (`DescribeProjectVersionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProjectArn` | string | yes | length 20..2048; pattern `^(^arn:[a-z\d-]+:rekognition:[a-z\d-]+:\d{12}:project\/[a-zA-Z0-9_.\-]{1,255}\/[0-9]+$)$` | The Amazon Resource Name (ARN) of the project that contains the model/adapter you want to describe. |
| `VersionNames` | list<string> | no | length 1..10 | A list of model or project version names that you want to describe. You can add up to 10 model or project version names to the list. If you don't specify a value, all project version descriptions are returned. A version name is part of a project version ARN. For example, `my-model.2020-01-21T09.10.15` is the version name in the following ARN. `arn:aws:rekognition:us-east-1:123456789012:project/getting-started/version/my-model.2020-01-21T09.10.15/1234567890123`. |
| `NextToken` | string | no | length 0..1024 | If the previous response was incomplete (because there is more results to retrieve), Amazon Rekognition returns a pagination token in the response. You can use this pagination token to retrieve the next set of results. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of results to return per paginated call. The largest value you can specify is 100. If you specify a value greater than 100, a ValidationException error occurs. The default value is 100. |

Response (`DescribeProjectVersionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ProjectVersionDescriptions` | list<[ProjectVersionDescription](shapes-2.md#projectversiondescription)> |  | A list of project version descriptions. The list is sorted by the creation date and time of the project versions, latest to earliest. |
| `NextToken` | string | length 0..1024 | If the previous response was incomplete (because there is more results to retrieve), Amazon Rekognition returns a pagination token in the response. You can use this pagination token to retrieve the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidPaginationTokenException`](shapes-1.md#invalidpaginationtokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `DescribeProjects`

- Gets information about your Rekognition projects.<br>This operation requires permissions to perform the `rekognition:DescribeProjects` action.
- HTTP: `POST /` with `X-Amz-Target: RekognitionService.DescribeProjects`
- CLI: `aws rekognition describe-projects`
- boto3: `describe_projects` (client `rekognition`)
- IAM actions: `rekognition:DescribeProjects`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ProjectDescriptions`, pageSize `MaxResults`

Request (`DescribeProjectsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 0..1024 | If the previous response was incomplete (because there is more results to retrieve), Rekognition returns a pagination token in the response. You can use this pagination token to retrieve the next set of results. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of results to return per paginated call. The largest value you can specify is 100. If you specify a value greater than 100, a ValidationException error occurs. The default value is 100. |
| `ProjectNames` | list<string> | no | length 1..10 | A list of the projects that you want Rekognition to describe. If you don't specify a value, the response includes descriptions for all the projects in your AWS account. |
| `Features` | list<[CustomizationFeature](shapes-1.md#customizationfeature)> | no | length 1..2 | Specifies the type of customization to filter projects by. If no value is specified, CUSTOM_LABELS is used as a default. |

Response (`DescribeProjectsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ProjectDescriptions` | list<[ProjectDescription](shapes-1.md#projectdescription)> |  | A list of project descriptions. The list is sorted by the date and time the projects are created. |
| `NextToken` | string | length 0..1024 | If the previous response was incomplete (because there is more results to retrieve), Amazon Rekognition returns a pagination token in the response. You can use this pagination token to retrieve the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidPaginationTokenException`](shapes-1.md#invalidpaginationtokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `DescribeStreamProcessor`

- Important:<br>Service availability notice: Streaming Video and Bulk Image Analysis is no longer available to new customers. For more information, see [Rekognition feature availability changes](https://docs.aws.amazon.com/rekognition/latest/dg/rekognition-availability-changes.html).<br>This change does not impact the availability of other Amazon Rekognition features.<br>Provides information about a stream processor created by CreateStreamProcessor. You can get information about the input and output streams, the input parameters for the face recognition being performed, and the current status of the stream processor.
- HTTP: `POST /` with `X-Amz-Target: RekognitionService.DescribeStreamProcessor`
- CLI: `aws rekognition describe-stream-processor`
- boto3: `describe_stream_processor` (client `rekognition`)
- IAM actions: `rekognition:DescribeStreamProcessor`

Request (`DescribeStreamProcessorRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.\-]+$` | Name of the stream processor for which you want information. |

Response (`DescribeStreamProcessorResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Name` | string | length 1..128; pattern `^[a-zA-Z0-9_.\-]+$` | Name of the stream processor. |
| `StreamProcessorArn` | string | pattern `^(^arn:[a-z\d-]+:rekognition:[a-z\d-]+:\d{12}:streamprocessor\/.+$)$` | ARN of the stream processor. |
| `Status` | [StreamProcessorStatus](shapes-2.md#streamprocessorstatus) |  | Current status of the stream processor. |
| `StatusMessage` | string |  | Detailed status message about the stream processor. |
| `CreationTimestamp` | timestamp |  | Date and time the stream processor was created |
| `LastUpdateTimestamp` | timestamp |  | The time, in Unix format, the stream processor was last updated. For example, when the stream processor moves from a running state to a failed state, or when the user starts or stops the stream processor. |
| `Input` | [StreamProcessorInput](shapes-2.md#streamprocessorinput) |  | Kinesis video stream that provides the source streaming video. |
| `Output` | [StreamProcessorOutput](shapes-2.md#streamprocessoroutput) |  | Kinesis data stream to which Amazon Rekognition Video puts the analysis results. |
| `RoleArn` | string | pattern `^arn:aws:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | ARN of the IAM role that allows access to the stream processor. |
| `Settings` | [StreamProcessorSettings](shapes-2.md#streamprocessorsettings) |  | Input parameters used in a streaming video analyzed by a stream processor. You can use `FaceSearch` to recognize faces in a streaming video, or you can use `ConnectedHome` to detect labels. |
| `NotificationChannel` | [StreamProcessorNotificationChannel](shapes-2.md#streamprocessornotificationchannel) |  |  |
| `KmsKeyId` | string | length 1..2048; pattern `^[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,2048}$` | The identifier for your AWS Key Management Service key (AWS KMS key). This is an optional parameter for label detection stream processors. |
| `RegionsOfInterest` | list<[RegionOfInterest](shapes-2.md#regionofinterest)> | length 0..10 | Specifies locations in the frames where Amazon Rekognition checks for objects or people. This is an optional parameter for label detection stream processors. |
| `DataSharingPreference` | [StreamProcessorDataSharingPreference](shapes-2.md#streamprocessordatasharingpreference) |  | Shows whether you are sharing data with Rekognition to improve model performance. You can choose this option at the account level or on a per-stream basis. Note that if you opt out at the account level this setting is ignored on individual streams. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `DetectCustomLabels`

- Note:<br>This operation applies only to Amazon Rekognition Custom Labels.<br>Detects custom labels in a supplied image by using an Amazon Rekognition Custom Labels model.<br>You specify which version of a model version to use by using the `ProjectVersionArn` input parameter.<br>You pass the input image as base64-encoded image bytes or as a reference to an image in an Amazon S3 bucket. If you use the AWS CLI to call Amazon Rekognition operations, passing image bytes is not supported. The image must be either a PNG or JPEG formatted file.<br>For each object that the model version detects on an image, the API returns a (`CustomLabel`) object in an array (`CustomLabels`). Each `CustomLabel` object provides the label name (`Name`), the level of confidence that the image contains the object (`Confidence`), and object location information, if it exists, for the label on the image (`Geometry`).<br>To filter labels that are returned, specify a value for `MinConfidence`. `DetectCustomLabelsLabels` only returns labels with a confidence that's higher than the specified value. The value of `MinConfidence` maps to the assumed threshold values created during training. For more information, see Assumed threshold in the Amazon Rekognition Custom Labels Developer Guide. Amazon Rekognition Custom Labels metrics expresses an assumed threshold as a floating point value between 0-1. The range of `MinConfidence` normalizes the threshold value to a percentage value (0-100). Confidence responses from `DetectCustomLabels` are also returned as a percentage. You can use `MinConfidence` to change the precision and recall or your model. For more information, see Analyzing an image in the Amazon Rekognition Custom Labels Developer Guide.<br>If you don't specify a value for `MinConfidence`, `DetectCustomLabels` returns labels based on the assumed threshold of each label.<br>This is a stateless API operation. That is, the operation does not persist any data.<br>This operation requires permissions to perform the `rekognition:DetectCustomLabels` action.<br>For more information, see Analyzing an image in the Amazon Rekognition Custom Labels Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: RekognitionService.DetectCustomLabels`
- CLI: `aws rekognition detect-custom-labels`
- boto3: `detect_custom_labels` (client `rekognition`)
- IAM actions: `rekognition:DetectCustomLabels`

Request (`DetectCustomLabelsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProjectVersionArn` | string | yes | length 20..2048; pattern `^(^arn:[a-z\d-]+:rekognition:[a-z\d-]+:\d{12}:project\/[a-zA-Z0-9_.\-]{1,255}\/version\/[a-zA-Z0-9_.\-]{1,255}\/[0-9]+$)$` | The ARN of the model version that you want to use. Only models associated with Custom Labels projects accepted by the operation. If a provided ARN refers to a model version associated with a project for a different feature type, then an InvalidParameterException is returned. |
| `Image` | [Image](shapes-2.md#image) | yes |  |  |
| `MaxResults` | integer | no | range 0.. | Maximum number of results you want the service to return in the response. The service returns the specified number of highest confidence labels ranked from highest confidence to lowest. |
| `MinConfidence` | float | no | range 0..100 | Specifies the minimum confidence level for the labels to return. `DetectCustomLabels` doesn't return any labels with a confidence value that's lower than this specified value. If you specify a value of 0, `DetectCustomLabels` returns all labels, regardless of the assumed threshold applied to each label. If you don't specify a value for `MinConfidence`, `DetectCustomLabels` returns labels based on the assumed threshold of each label. |

Response (`DetectCustomLabelsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CustomLabels` | list<[CustomLabel](shapes-1.md#customlabel)> |  | An array of custom labels detected in the input image. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ImageTooLargeException`](shapes-1.md#imagetoolargeexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidImageFormatException`](shapes-1.md#invalidimageformatexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidS3ObjectException`](shapes-1.md#invalids3objectexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ResourceNotReadyException`](shapes-2.md#resourcenotreadyexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

Example from the model (`smithy.api#examples` of `DetectCustomLabels`, lines 3798-3824 of the model file, verbatim): To detect custom labels in an image with an Amazon Rekognition Custom Labels model

```json
          {
            "title": "To detect custom labels in an image with an Amazon Rekognition Custom Labels model",
            "documentation": "Detects custom labels in an image with an Amazon Rekognition Custom Labels model",
            "input": {
              "ProjectVersionArn": "arn:aws:rekognition:us-east-1:111122223333:project/my-project/version/my-project.2023-07-31T11.49.37/1690829378219",
              "Image": {
                "S3Object": {
                  "Bucket": "custom-labels-console-us-east-1-1111111111",
                  "Name": "assets/flowers_1_test_dataset/camellia4.jpg"
                }
              },
              "MaxResults": 100,
              "MinConfidence": 50
            },
            "output": {
              "CustomLabels": [
                {
                  "Name": "with_leaves",
                  "Confidence": 67.56399536132812
                },
                {
                  "Name": "without_leaves",
                  "Confidence": 50.65699768066406
                }
              ]
            }
          }
```

### `DetectFaces`

- Detects faces within an image that is provided as input.<br>`DetectFaces` detects the 100 largest faces in the image. For each face detected, the operation returns face details. These details include a bounding box of the face, a confidence value (that the bounding box contains a face), and a fixed set of attributes such as facial landmarks (for example, coordinates of eye and mouth), pose, presence of facial occlusion, and so on.<br>The face-detection algorithm is most effective on frontal faces. For non-frontal or obscured faces, the algorithm might not detect the faces or might detect faces with lower confidence.<br>You pass the input image either as base64-encoded image bytes or as a reference to an image in an Amazon S3 bucket. If you use the AWS CLI to call Amazon Rekognition operations, passing image bytes is not supported. The image must be either a PNG or JPEG formatted file.<br>Note:<br>This is a stateless API operation. That is, the operation does not persist any data.<br>This operation requires permissions to perform the `rekognition:DetectFaces` action.
- HTTP: `POST /` with `X-Amz-Target: RekognitionService.DetectFaces`
- CLI: `aws rekognition detect-faces`
- boto3: `detect_faces` (client `rekognition`)
- IAM actions: `rekognition:DetectFaces`

Request (`DetectFacesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Image` | [Image](shapes-2.md#image) | yes |  | The input image as base64-encoded bytes or an S3 object. If you use the AWS CLI to call Amazon Rekognition operations, passing base64-encoded image bytes is not supported.<br>If you are using an AWS SDK to call Amazon Rekognition, you might not need to base64-encode image bytes passed using the `Bytes` field. For more information, see Images in the Amazon Rekognition developer guide. |
| `Attributes` | list<[Attribute](shapes-1.md#attribute)> | no |  | An array of facial attributes you want to be returned. A `DEFAULT` subset of facial attributes - `BoundingBox`, `Confidence`, `Pose`, `Quality`, and `Landmarks` - will always be returned. You can request for specific facial attributes (in addition to the default list) - by using [`"DEFAULT", "FACE_OCCLUDED"`] or just [`"FACE_OCCLUDED"`]. You can request for all facial attributes by using [`"ALL"]`. Requesting more attributes may increase response time.<br>If you provide both, `["ALL", "DEFAULT"]`, the service uses a logical "AND" operator to determine which attributes to return (in this case, all attributes).<br>Note that while the FaceOccluded and EyeDirection attributes are supported when using `DetectFaces`, they aren't supported when analyzing videos with `StartFaceDetection` and `GetFaceDetection`. |

Response (`DetectFacesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FaceDetails` | list<[FaceDetail](shapes-2.md#facedetail)> |  | Details of each face found in the image. |
| `OrientationCorrection` | [OrientationCorrection](shapes-1.md#orientationcorrection) |  | The value of `OrientationCorrection` is always null.<br>If the input image is in .jpeg format, it might contain exchangeable image file format (Exif) metadata that includes the image's orientation. Amazon Rekognition uses this orientation information to perform image correction. The bounding box coordinates are translated to represent object locations after the orientation information in the Exif metadata is used to correct the image orientation. Images in .png format don't contain Exif metadata.<br>Amazon Rekognition doesn’t perform image correction for images in .png format and .jpeg images without orientation information in the image Exif metadata. The bounding box coordinates aren't translated and represent the object locations before the image is rotated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ImageTooLargeException`](shapes-1.md#imagetoolargeexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidImageFormatException`](shapes-1.md#invalidimageformatexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidS3ObjectException`](shapes-1.md#invalids3objectexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

Example from the model (`smithy.api#examples` of `DetectFaces`, lines 3912-3973 of the model file, verbatim): To detect faces in an image

```json
          {
            "title": "To detect faces in an image",
            "documentation": "This operation detects faces in an image stored in an AWS S3 bucket.",
            "input": {
              "Image": {
                "S3Object": {
                  "Bucket": "mybucket",
                  "Name": "myphoto"
                }
              }
            },
            "output": {
              "FaceDetails": [
                {
                  "BoundingBox": {
                    "Width": 0.23999999463558197,
                    "Top": 0.33666667342185974,
                    "Left": 0.5555555820465088,
                    "Height": 0.18000000715255737
                  },
                  "Landmarks": [
                    {
                      "Y": 0.40819624066352844,
                      "X": 0.6394737362861633,
                      "Type": "eyeLeft"
                    },
                    {
                      "Y": 0.41039225459098816,
                      "X": 0.7266660928726196,
                      "Type": "eyeRight"
                    },
                    {
                      "Y": 0.44240960478782654,
                      "X": 0.6912462115287781,
                      "Type": "eyeRight"
                    },
                    {
                      "Y": 0.46700039505958557,
                      "X": 0.6306198239326477,
                      "Type": "mouthDown"
                    },
                    {
                      "Y": 0.47114261984825134,
                      "X": 0.7215608954429626,
                      "Type": "mouthUp"
                    }
                  ],
                  "Pose": {
                    "Yaw": 13.693790435791016,
                    "Roll": 0.9950747489929199,
                    "Pitch": 4.050806522369385
                  },
                  "Quality": {
                    "Sharpness": 80,
                    "Brightness": 37.60169982910156
                  },
                  "Confidence": 100
                }
              ],
              "OrientationCorrection": "ROTATE_0"
            }
          }
```

### `DetectLabels`

- Detects instances of real-world entities within an image (JPEG or PNG) provided as input. This includes objects like flower, tree, and table; events like wedding, graduation, and birthday party; and concepts like landscape, evening, and nature.<br>For an example, see Analyzing images stored in an Amazon S3 bucket in the Amazon Rekognition Developer Guide.<br>You pass the input image as base64-encoded image bytes or as a reference to an image in an Amazon S3 bucket. If you use the AWS CLI to call Amazon Rekognition operations, passing image bytes is not supported. The image must be either a PNG or JPEG formatted file.<br>Optional Parameters<br>You can specify one or both of the `GENERAL_LABELS` and `IMAGE_PROPERTIES` feature types when calling the DetectLabels API. Including `GENERAL_LABELS` will ensure the response includes the labels detected in the input image, while including `IMAGE_PROPERTIES`will ensure the response includes information about the image quality and color.<br>When using `GENERAL_LABELS` and/or `IMAGE_PROPERTIES` you can provide filtering criteria to the Settings parameter. You can filter with sets of individual labels or with label categories. You can specify inclusive filters, exclusive filters, or a combination of inclusive and exclusive filters. For more information on filtering see [Detecting Labels in an Image](https://docs.aws.amazon.com/rekognition/latest/dg/labels-detect-labels-image.html).<br>When getting labels, you can specify `MinConfidence` to control the confidence threshold for the labels returned. The default is 55%. You can also add the `MaxLabels` parameter to limit the number of labels returned. The default and upper limit is 1000 labels. These arguments are only valid when supplying GENERAL_LABELS as a feature type.<br>Response Elements<br>For each object, scene, and concept the API returns one or more labels. The API returns the following types of information about labels:<br>- Name - The name of the detected label.<br>- Confidence - The level of confidence in the label assigned to a detected object.<br>- Parents - The ancestor labels for a detected label. DetectLabels returns a hierarchical taxonomy of detected labels. For example, a detected car might be assigned the label car. The label car has two parent labels: Vehicle (its parent) and Transportation (its grandparent). The response includes the all ancestors for a label, where every ancestor is a unique label. In the previous example, Car, Vehicle, and Transportation are returned as unique labels in the response.<br>- Aliases - Possible Aliases for the label.<br>- Categories - The label categories that the detected label belongs to.<br>- BoundingBox — Bounding boxes are described for all instances of detected common object labels, returned in an array of Instance objects. An Instance object contains a BoundingBox object, describing the location of the label on the input image. It also includes the confidence for the accuracy of the detected bounding box.<br>The API returns the following information regarding the image, as part of the ImageProperties structure:<br>- Quality - Information about the Sharpness, Brightness, and Contrast of the input image, scored between 0 to 100. Image quality is returned for the entire image, as well as the background and the foreground.<br>- Dominant Color - An array of the dominant colors in the image.<br>- Foreground - Information about the sharpness, brightness, and dominant colors of the input image’s foreground.<br>- Background - Information about the sharpness, brightness, and dominant colors of the input image’s background.<br>The list of returned labels will include at least one label for every detected object, along with information about that label. In the following example, suppose the input image has a lighthouse, the sea, and a rock. The response includes all three labels, one for each object, as well as the confidence in the label:<br>`{Name: lighthouse, Confidence: 98.4629}`<br>`{Name: rock,Confidence: 79.2097}`<br>`{Name: sea,Confidence: 75.061}`<br>The list of labels can include multiple labels for the same object. For example, if the input image shows a flower (for example, a tulip), the operation might return the following three labels.<br>`{Name: flower,Confidence: 99.0562}`<br>`{Name: plant,Confidence: 99.0562}`<br>`{Name: tulip,Confidence: 99.0562}`<br>In this example, the detection algorithm more precisely identifies the flower as a tulip.<br>Note:<br>If the object detected is a person, the operation doesn't provide the same facial details that the DetectFaces operation provides.<br>This is a stateless API operation that doesn't return any data.<br>This operation requires permissions to perform the `rekognition:DetectLabels` action.
- HTTP: `POST /` with `X-Amz-Target: RekognitionService.DetectLabels`
- CLI: `aws rekognition detect-labels`
- boto3: `detect_labels` (client `rekognition`)
- IAM actions: `rekognition:DetectLabels`

Request (`DetectLabelsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Image` | [Image](shapes-2.md#image) | yes |  | The input image as base64-encoded bytes or an S3 object. If you use the AWS CLI to call Amazon Rekognition operations, passing image bytes is not supported. Images stored in an S3 Bucket do not need to be base64-encoded.<br>If you are using an AWS SDK to call Amazon Rekognition, you might not need to base64-encode image bytes passed using the `Bytes` field. For more information, see Images in the Amazon Rekognition developer guide. |
| `MaxLabels` | integer | no | range 0.. | Maximum number of labels you want the service to return in the response. The service returns the specified number of highest confidence labels. Only valid when GENERAL_LABELS is specified as a feature type in the Feature input parameter. |
| `MinConfidence` | float | no | range 0..100 | Specifies the minimum confidence level for the labels to return. Amazon Rekognition doesn't return any labels with confidence lower than this specified value.<br>If `MinConfidence` is not specified, the operation returns labels with a confidence values greater than or equal to 55 percent. Only valid when GENERAL_LABELS is specified as a feature type in the Feature input parameter. |
| `Features` | list<[DetectLabelsFeatureName](shapes-1.md#detectlabelsfeaturename)> | no | length 0..2 | A list of the types of analysis to perform. Specifying GENERAL_LABELS uses the label detection feature, while specifying IMAGE_PROPERTIES returns information regarding image color and quality. If no option is specified GENERAL_LABELS is used by default. |
| `Settings` | [DetectLabelsSettings](shapes-1.md#detectlabelssettings) | no |  | A list of the filters to be applied to returned detected labels and image properties. Specified filters can be inclusive, exclusive, or a combination of both. Filters can be used for individual labels or label categories. The exact label names or label categories must be supplied. For a full list of labels and label categories, see [Detecting labels](https://docs.aws.amazon.com/rekognition/latest/dg/labels.html). |

Response (`DetectLabelsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Labels` | list<[Label](shapes-1.md#label)> |  | An array of labels for the real-world objects detected. |
| `OrientationCorrection` | [OrientationCorrection](shapes-1.md#orientationcorrection) |  | The value of `OrientationCorrection` is always null.<br>If the input image is in .jpeg format, it might contain exchangeable image file format (Exif) metadata that includes the image's orientation. Amazon Rekognition uses this orientation information to perform image correction. The bounding box coordinates are translated to represent object locations after the orientation information in the Exif metadata is used to correct the image orientation. Images in .png format don't contain Exif metadata.<br>Amazon Rekognition doesn’t perform image correction for images in .png format and .jpeg images without orientation information in the image Exif metadata. The bounding box coordinates aren't translated and represent the object locations before the image is rotated. |
| `LabelModelVersion` | string |  | Version number of the label detection model that was used to detect labels. |
| `ImageProperties` | [DetectLabelsImageProperties](shapes-1.md#detectlabelsimageproperties) |  | Information about the properties of the input image, such as brightness, sharpness, contrast, and dominant colors. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ImageTooLargeException`](shapes-1.md#imagetoolargeexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidImageFormatException`](shapes-1.md#invalidimageformatexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidS3ObjectException`](shapes-1.md#invalids3objectexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

Example from the model (`smithy.api#examples` of `DetectLabels`, lines 4055-4080 of the model file, verbatim): To detect labels

```json
          {
            "title": "To detect labels",
            "documentation": "This operation detects labels in the supplied image",
            "input": {
              "Image": {
                "S3Object": {
                  "Bucket": "mybucket",
                  "Name": "myphoto"
                }
              },
              "MaxLabels": 123,
              "MinConfidence": 70
            },
            "output": {
              "Labels": [
                {
                  "Confidence": 99.25072479248047,
                  "Name": "People"
                },
                {
                  "Confidence": 99.25074005126953,
                  "Name": "Person"
                }
              ]
            }
          }
```

### `DetectModerationLabels`

- Detects unsafe content in a specified JPEG or PNG format image. Use `DetectModerationLabels` to moderate images depending on your requirements. For example, you might want to filter images that contain nudity, but not images containing suggestive content.<br>To filter images, use the labels returned by `DetectModerationLabels` to determine which types of content are appropriate.<br>For information about moderation labels, see Detecting Unsafe Content in the Amazon Rekognition Developer Guide.<br>You pass the input image either as base64-encoded image bytes or as a reference to an image in an Amazon S3 bucket. If you use the AWS CLI to call Amazon Rekognition operations, passing image bytes is not supported. The image must be either a PNG or JPEG formatted file.<br>You can specify an adapter to use when retrieving label predictions by providing a `ProjectVersionArn` to the `ProjectVersion` argument.
- HTTP: `POST /` with `X-Amz-Target: RekognitionService.DetectModerationLabels`
- CLI: `aws rekognition detect-moderation-labels`
- boto3: `detect_moderation_labels` (client `rekognition`)
- IAM actions: `rekognition:DetectModerationLabels`

Request (`DetectModerationLabelsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Image` | [Image](shapes-2.md#image) | yes |  | The input image as base64-encoded bytes or an S3 object. If you use the AWS CLI to call Amazon Rekognition operations, passing base64-encoded image bytes is not supported.<br>If you are using an AWS SDK to call Amazon Rekognition, you might not need to base64-encode image bytes passed using the `Bytes` field. For more information, see Images in the Amazon Rekognition developer guide. |
| `MinConfidence` | float | no | range 0..100 | Specifies the minimum confidence level for the labels to return. Amazon Rekognition doesn't return any labels with a confidence level lower than this specified value.<br>If you don't specify `MinConfidence`, the operation returns labels with confidence values greater than or equal to 50 percent. |
| `HumanLoopConfig` | [HumanLoopConfig](shapes-1.md#humanloopconfig) | no |  | Sets up the configuration for human evaluation, including the FlowDefinition the image will be sent to. |
| `ProjectVersion` | string | no | length 20..2048; pattern `^(^arn:[a-z\d-]+:rekognition:[a-z\d-]+:\d{12}:project\/[a-zA-Z0-9_.\-]{1,255}\/version\/[a-zA-Z0-9_.\-]{1,255}\/[0-9]+$)$` | Identifier for the custom adapter. Expects the ProjectVersionArn as a value. Use the CreateProject or CreateProjectVersion APIs to create a custom adapter. |

Response (`DetectModerationLabelsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ModerationLabels` | list<[ModerationLabel](shapes-1.md#moderationlabel)> |  | Array of detected Moderation labels. For video operations, this includes the time, in milliseconds from the start of the video, they were detected. |
| `ModerationModelVersion` | string |  | Version number of the base moderation detection model that was used to detect unsafe content. |
| `HumanLoopActivationOutput` | [HumanLoopActivationOutput](shapes-1.md#humanloopactivationoutput) |  | Shows the results of the human in the loop evaluation. |
| `ProjectVersion` | string | length 20..2048; pattern `^(^arn:[a-z\d-]+:rekognition:[a-z\d-]+:\d{12}:project\/[a-zA-Z0-9_.\-]{1,255}\/version\/[a-zA-Z0-9_.\-]{1,255}\/[0-9]+$)$` | Identifier of the custom adapter that was used during inference. If during inference the adapter was EXPIRED, then the parameter will not be returned, indicating that a base moderation detection project version was used. |
| `ContentTypes` | list<[ContentType](shapes-1.md#contenttype)> | length 0..50 | A list of predicted results for the type of content an image contains. For example, the image content might be from animation, sports, or a video game. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`HumanLoopQuotaExceededException`](shapes-1.md#humanloopquotaexceededexception), [`ImageTooLargeException`](shapes-1.md#imagetoolargeexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidImageFormatException`](shapes-1.md#invalidimageformatexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidS3ObjectException`](shapes-1.md#invalids3objectexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ResourceNotReadyException`](shapes-2.md#resourcenotreadyexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `DetectProtectiveEquipment`

- Detects Personal Protective Equipment (PPE) worn by people detected in an image. Amazon Rekognition can detect the following types of PPE.<br>- Face cover<br>- Hand cover<br>- Head cover<br>You pass the input image as base64-encoded image bytes or as a reference to an image in an Amazon S3 bucket. The image must be either a PNG or JPG formatted file.<br>`DetectProtectiveEquipment` detects PPE worn by up to 15 persons detected in an image.<br>For each person detected in the image the API returns an array of body parts (face, head, left-hand, right-hand). For each body part, an array of detected items of PPE is returned, including an indicator of whether or not the PPE covers the body part. The API returns the confidence it has in each detection (person, PPE, body part and body part coverage). It also returns a bounding box (BoundingBox) for each detected person and each detected item of PPE.<br>You can optionally request a summary of detected PPE items with the `SummarizationAttributes` input parameter. The summary provides the following information.<br>- The persons detected as wearing all of the types of PPE that you specify.<br>- The persons detected as not wearing all of the types PPE that you specify.<br>- The persons detected where PPE adornment could not be determined.<br>This is a stateless API operation. That is, the operation does not persist any data.<br>This operation requires permissions to perform the `rekognition:DetectProtectiveEquipment` action.
- HTTP: `POST /` with `X-Amz-Target: RekognitionService.DetectProtectiveEquipment`
- CLI: `aws rekognition detect-protective-equipment`
- boto3: `detect_protective_equipment` (client `rekognition`)
- IAM actions: `rekognition:DetectProtectiveEquipment`

Request (`DetectProtectiveEquipmentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Image` | [Image](shapes-2.md#image) | yes |  | The image in which you want to detect PPE on detected persons. The image can be passed as image bytes or you can reference an image stored in an Amazon S3 bucket. |
| `SummarizationAttributes` | [ProtectiveEquipmentSummarizationAttributes](shapes-1.md#protectiveequipmentsummarizationattributes) | no |  | An array of PPE types that you want to summarize. |

Response (`DetectProtectiveEquipmentResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ProtectiveEquipmentModelVersion` | string |  | The version number of the PPE detection model used to detect PPE in the image. |
| `Persons` | list<[ProtectiveEquipmentPerson](shapes-1.md#protectiveequipmentperson)> |  | An array of persons detected in the image (including persons not wearing PPE). |
| `Summary` | [ProtectiveEquipmentSummary](shapes-1.md#protectiveequipmentsummary) |  | Summary information for the types of PPE specified in the `SummarizationAttributes` input parameter. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ImageTooLargeException`](shapes-1.md#imagetoolargeexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidImageFormatException`](shapes-1.md#invalidimageformatexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidS3ObjectException`](shapes-1.md#invalids3objectexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `DetectText`

- Detects text in the input image and converts it into machine-readable text.<br>Pass the input image as base64-encoded image bytes or as a reference to an image in an Amazon S3 bucket. If you use the AWS CLI to call Amazon Rekognition operations, you must pass it as a reference to an image in an Amazon S3 bucket. For the AWS CLI, passing image bytes is not supported. The image must be either a .png or .jpeg formatted file.<br>The `DetectText` operation returns text in an array of TextDetection elements, `TextDetections`. Each `TextDetection` element provides information about a single word or line of text that was detected in the image.<br>A word is one or more script characters that are not separated by spaces. `DetectText` can detect up to 100 words in an image.<br>A line is a string of equally spaced words. A line isn't necessarily a complete sentence. For example, a driver's license number is detected as a line. A line ends when there is no aligned text after it. Also, a line ends when there is a large gap between words, relative to the length of the words. This means, depending on the gap between words, Amazon Rekognition may detect multiple lines in text aligned in the same direction. Periods don't represent the end of a line. If a sentence spans multiple lines, the `DetectText` operation returns multiple lines.<br>To determine whether a `TextDetection` element is a line of text or a word, use the `TextDetection` object `Type` field.<br>To be detected, text must be within +/- 90 degrees orientation of the horizontal axis.<br>For more information, see Detecting text in the Amazon Rekognition Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: RekognitionService.DetectText`
- CLI: `aws rekognition detect-text`
- boto3: `detect_text` (client `rekognition`)
- IAM actions: `rekognition:DetectText`

Request (`DetectTextRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Image` | [Image](shapes-2.md#image) | yes |  | The input image as base64-encoded bytes or an Amazon S3 object. If you use the AWS CLI to call Amazon Rekognition operations, you can't pass image bytes.<br>If you are using an AWS SDK to call Amazon Rekognition, you might not need to base64-encode image bytes passed using the `Bytes` field. For more information, see Images in the Amazon Rekognition developer guide. |
| `Filters` | [DetectTextFilters](shapes-2.md#detecttextfilters) | no |  | Optional parameters that let you set the criteria that the text must meet to be included in your response. |

Response (`DetectTextResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TextDetections` | list<[TextDetection](shapes-2.md#textdetection)> |  | An array of text that was detected in the input image. |
| `TextModelVersion` | string |  | The model version used to detect text. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ImageTooLargeException`](shapes-1.md#imagetoolargeexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidImageFormatException`](shapes-1.md#invalidimageformatexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidS3ObjectException`](shapes-1.md#invalids3objectexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `DisassociateFaces`

- Removes the association between a `Face` supplied in an array of `FaceIds` and the User. If the User is not present already, then a `ResourceNotFound` exception is thrown. If successful, an array of faces that are disassociated from the User is returned. If a given face is already disassociated from the given UserID, it will be ignored and not be returned in the response. If a given face is already associated with a different User or not found in the collection it will be returned as part of `UnsuccessfulDisassociations`. You can remove 1 - 100 face IDs from a user at one time.
- HTTP: `POST /` with `X-Amz-Target: RekognitionService.DisassociateFaces`
- CLI: `aws rekognition disassociate-faces`
- boto3: `disassociate_faces` (client `rekognition`)
- IAM actions: `rekognition:DisassociateFaces`

Request (`DisassociateFacesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CollectionId` | string | yes | length 1..255; pattern `^[a-zA-Z0-9_.\-]+$` | The ID of an existing collection containing the UserID. |
| `UserId` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.\-:]+$` | ID for the existing UserID. |
| `ClientRequestToken` | string | no | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | Idempotent token used to identify the request to `DisassociateFaces`. If you use the same token with multiple `DisassociateFaces` requests, the same response is returned. Use ClientRequestToken to prevent the same request from being processed more than once. |
| `FaceIds` | list<string> | yes | length 1..100 | An array of face IDs to disassociate from the UserID. |

Response (`DisassociateFacesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DisassociatedFaces` | list<[DisassociatedFace](shapes-1.md#disassociatedface)> | length 0..100 | An array of DissociatedFace objects containing FaceIds that are successfully disassociated with the UserID is returned. Returned if the DisassociatedFaces action is successful. |
| `UnsuccessfulFaceDisassociations` | list<[UnsuccessfulFaceDisassociation](shapes-2.md#unsuccessfulfacedisassociation)> | length 0..500 | An array of UnsuccessfulDisassociation objects containing FaceIds that are not successfully associated, along with the reasons for the failure to associate. Returned if the DisassociateFaces action is successful. |
| `UserStatus` | [UserStatus](shapes-2.md#userstatus) |  | The status of an update made to a User. Reflects if the User has been updated for every requested change. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`IdempotentParameterMismatchException`](shapes-1.md#idempotentparametermismatchexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `DistributeDatasetEntries`

- Note:<br>This operation applies only to Amazon Rekognition Custom Labels.<br>Distributes the entries (images) in a training dataset across the training dataset and the test dataset for a project. `DistributeDatasetEntries` moves 20% of the training dataset images to the test dataset. An entry is a JSON Line that describes an image.<br>You supply the Amazon Resource Names (ARN) of a project's training dataset and test dataset. The training dataset must contain the images that you want to split. The test dataset must be empty. The datasets must belong to the same project. To create training and test datasets for a project, call CreateDataset.<br>Distributing a dataset takes a while to complete. To check the status call `DescribeDataset`. The operation is complete when the `Status` field for the training dataset and the test dataset is `UPDATE_COMPLETE`. If the dataset split fails, the value of `Status` is `UPDATE_FAILED`.<br>This operation requires permissions to perform the `rekognition:DistributeDatasetEntries` action.
- HTTP: `POST /` with `X-Amz-Target: RekognitionService.DistributeDatasetEntries`
- CLI: `aws rekognition distribute-dataset-entries`
- boto3: `distribute_dataset_entries` (client `rekognition`)
- IAM actions: `rekognition:DistributeDatasetEntries`

Request (`DistributeDatasetEntriesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Datasets` | list<[DistributeDataset](shapes-1.md#distributedataset)> | yes | length 2..2 | The ARNS for the training dataset and test dataset that you want to use. The datasets must belong to the same project. The test dataset must be empty. |

Response (`DistributeDatasetEntriesResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ResourceNotReadyException`](shapes-2.md#resourcenotreadyexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

Example from the model (`smithy.api#examples` of `DistributeDatasetEntries`, lines 4859-4873 of the model file, verbatim): To distribute an Amazon Rekognition Custom Labels dataset

```json
          {
            "title": "To distribute an Amazon Rekognition Custom Labels dataset",
            "documentation": "Distributes an Amazon Rekognition Custom Labels training dataset to a test dataset.",
            "input": {
              "Datasets": [
                {
                  "Arn": "arn:aws:rekognition:us-east-1:111122223333:project/my-proj-2/dataset/train/1690564858106"
                },
                {
                  "Arn": "arn:aws:rekognition:us-east-1:111122223333:project/my-proj-2/dataset/test/1690564858106"
                }
              ]
            },
            "output": {}
          }
```

### `GetCelebrityInfo`

- Gets the name and additional information about a celebrity based on their Amazon Rekognition ID. The additional information is returned as an array of URLs. If there is no additional information about the celebrity, this list is empty.<br>For more information, see Getting information about a celebrity in the Amazon Rekognition Developer Guide.<br>This operation requires permissions to perform the `rekognition:GetCelebrityInfo` action.
- HTTP: `POST /` with `X-Amz-Target: RekognitionService.GetCelebrityInfo`
- CLI: `aws rekognition get-celebrity-info`
- boto3: `get_celebrity_info` (client `rekognition`)
- IAM actions: `rekognition:GetCelebrityInfo`

Request (`GetCelebrityInfoRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | pattern `^[0-9A-Za-z]*$` | The ID for the celebrity. You get the celebrity ID from a call to the RecognizeCelebrities operation, which recognizes celebrities in an image. |

Response (`GetCelebrityInfoResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Urls` | list<string> | length 0..255 | An array of URLs pointing to additional celebrity information. |
| `Name` | string |  | The name of the celebrity. |
| `KnownGender` | [KnownGender](shapes-1.md#knowngender) |  | Retrieves the known gender for the celebrity. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `GetCelebrityRecognition`

- Gets the celebrity recognition results for a Amazon Rekognition Video analysis started by StartCelebrityRecognition.<br>Celebrity recognition in a video is an asynchronous operation. Analysis is started by a call to StartCelebrityRecognition which returns a job identifier (`JobId`).<br>When the celebrity recognition operation finishes, Amazon Rekognition Video publishes a completion status to the Amazon Simple Notification Service topic registered in the initial call to `StartCelebrityRecognition`. To get the results of the celebrity recognition analysis, first check that the status value published to the Amazon SNS topic is `SUCCEEDED`. If so, call `GetCelebrityDetection` and pass the job identifier (`JobId`) from the initial call to `StartCelebrityDetection`.<br>For more information, see Working With Stored Videos in the Amazon Rekognition Developer Guide.<br>`GetCelebrityRecognition` returns detected celebrities and the time(s) they are detected in an array (`Celebrities`) of CelebrityRecognition objects. Each `CelebrityRecognition` contains information about the celebrity in a CelebrityDetail object and the time, `Timestamp`, the celebrity was detected. This CelebrityDetail object stores information about the detected celebrity's face attributes, a face bounding box, known gender, the celebrity's name, and a confidence estimate.<br>Note:<br>`GetCelebrityRecognition` only returns the default facial attributes (`BoundingBox`, `Confidence`, `Landmarks`, `Pose`, and `Quality`). The `BoundingBox` field only applies to the detected face instance. The other facial attributes listed in the `Face` object of the following response syntax are not returned. For more information, see FaceDetail in the Amazon Rekognition Developer Guide.<br>By default, the `Celebrities` array is sorted by time (milliseconds from the start of the video). You can also sort the array by celebrity by specifying the value `ID` in the `SortBy` input parameter.<br>The `CelebrityDetail` object includes the celebrity identifer and additional information urls. If you don't store the additional information urls, you can get them later by calling GetCelebrityInfo with the celebrity identifer.<br>No information is returned for faces not recognized as celebrities.<br>Use MaxResults parameter to limit the number of labels returned. If there are more results than specified in `MaxResults`, the value of `NextToken` in the operation response contains a pagination token for getting the next set of results. To get the next page of results, call `GetCelebrityDetection` and populate the `NextToken` request parameter with the token value returned from the previous call to `GetCelebrityRecognition`.
- HTTP: `POST /` with `X-Amz-Target: RekognitionService.GetCelebrityRecognition`
- CLI: `aws rekognition get-celebrity-recognition`
- boto3: `get_celebrity_recognition` (client `rekognition`)
- IAM actions: `rekognition:GetCelebrityRecognition`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`GetCelebrityRecognitionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | Job identifier for the required celebrity recognition analysis. You can get the job identifer from a call to `StartCelebrityRecognition`. |
| `MaxResults` | integer | no | range 1.. | Maximum number of results to return per paginated call. The largest value you can specify is 1000. If you specify a value greater than 1000, a maximum of 1000 results is returned. The default value is 1000. |
| `NextToken` | string | no | length 0..255 | If the previous response was incomplete (because there is more recognized celebrities to retrieve), Amazon Rekognition Video returns a pagination token in the response. You can use this pagination token to retrieve the next set of celebrities. |
| `SortBy` | [CelebrityRecognitionSortBy](shapes-1.md#celebrityrecognitionsortby) | no |  | Sort to use for celebrities returned in `Celebrities` field. Specify `ID` to sort by the celebrity identifier, specify `TIMESTAMP` to sort by the time the celebrity was recognized. |

Response (`GetCelebrityRecognitionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `JobStatus` | [VideoJobStatus](shapes-2.md#videojobstatus) |  | The current status of the celebrity recognition job. |
| `StatusMessage` | string |  | If the job fails, `StatusMessage` provides a descriptive error message. |
| `VideoMetadata` | [VideoMetadata](shapes-2.md#videometadata) |  | Information about a video that Amazon Rekognition Video analyzed. `Videometadata` is returned in every page of paginated responses from a Amazon Rekognition Video operation. |
| `NextToken` | string | length 0..255 | If the response is truncated, Amazon Rekognition Video returns this token that you can use in the subsequent request to retrieve the next set of celebrities. |
| `Celebrities` | list<[CelebrityRecognition](shapes-2.md#celebrityrecognition)> |  | Array of celebrities recognized in the video. |
| `JobId` | string | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | Job identifier for the celebrity recognition operation for which you want to obtain results. The job identifer is returned by an initial call to StartCelebrityRecognition. |
| `Video` | [Video](shapes-2.md#video) |  |  |
| `JobTag` | string | length 1..1024; pattern `^[a-zA-Z0-9_.\-:+=\/]+$` | A job identifier specified in the call to StartCelebrityRecognition and returned in the job completion notification sent to your Amazon Simple Notification Service topic. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidPaginationTokenException`](shapes-1.md#invalidpaginationtokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `GetContentModeration`

- Gets the inappropriate, unwanted, or offensive content analysis results for a Amazon Rekognition Video analysis started by StartContentModeration. For a list of moderation labels in Amazon Rekognition, see [Using the image and video moderation APIs](https://docs.aws.amazon.com/rekognition/latest/dg/moderation.html#moderation-api).<br>Amazon Rekognition Video inappropriate or offensive content detection in a stored video is an asynchronous operation. You start analysis by calling StartContentModeration which returns a job identifier (`JobId`). When analysis finishes, Amazon Rekognition Video publishes a completion status to the Amazon Simple Notification Service topic registered in the initial call to `StartContentModeration`. To get the results of the content analysis, first check that the status value published to the Amazon SNS topic is `SUCCEEDED`. If so, call `GetContentModeration` and pass the job identifier (`JobId`) from the initial call to `StartContentModeration`.<br>For more information, see Working with Stored Videos in the Amazon Rekognition Devlopers Guide.<br>`GetContentModeration` returns detected inappropriate, unwanted, or offensive content moderation labels, and the time they are detected, in an array, `ModerationLabels`, of ContentModerationDetection objects.<br>By default, the moderated labels are returned sorted by time, in milliseconds from the start of the video. You can also sort them by moderated label by specifying `NAME` for the `SortBy` input parameter.<br>Since video analysis can return a large number of results, use the `MaxResults` parameter to limit the number of labels returned in a single call to `GetContentModeration`. If there are more results than specified in `MaxResults`, the value of `NextToken` in the operation response contains a pagination token for getting the next set of results. To get the next page of results, call `GetContentModeration` and populate the `NextToken` request parameter with the value of `NextToken` returned from the previous call to `GetContentModeration`.<br>For more information, see moderating content in the Amazon Rekognition Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: RekognitionService.GetContentModeration`
- CLI: `aws rekognition get-content-moderation`
- boto3: `get_content_moderation` (client `rekognition`)
- IAM actions: `rekognition:GetContentModeration`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`GetContentModerationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | The identifier for the inappropriate, unwanted, or offensive content moderation job. Use `JobId` to identify the job in a subsequent call to `GetContentModeration`. |
| `MaxResults` | integer | no | range 1.. | Maximum number of results to return per paginated call. The largest value you can specify is 1000. If you specify a value greater than 1000, a maximum of 1000 results is returned. The default value is 1000. |
| `NextToken` | string | no | length 0..255 | If the previous response was incomplete (because there is more data to retrieve), Amazon Rekognition returns a pagination token in the response. You can use this pagination token to retrieve the next set of content moderation labels. |
| `SortBy` | [ContentModerationSortBy](shapes-1.md#contentmoderationsortby) | no |  | Sort to use for elements in the `ModerationLabelDetections` array. Use `TIMESTAMP` to sort array elements by the time labels are detected. Use `NAME` to alphabetically group elements for a label together. Within each label group, the array element are sorted by detection confidence. The default sort is by `TIMESTAMP`. |
| `AggregateBy` | [ContentModerationAggregateBy](shapes-1.md#contentmoderationaggregateby) | no |  | Defines how to aggregate results of the StartContentModeration request. Default aggregation option is TIMESTAMPS. SEGMENTS mode aggregates moderation labels over time. |

Response (`GetContentModerationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `JobStatus` | [VideoJobStatus](shapes-2.md#videojobstatus) |  | The current status of the content moderation analysis job. |
| `StatusMessage` | string |  | If the job fails, `StatusMessage` provides a descriptive error message. |
| `VideoMetadata` | [VideoMetadata](shapes-2.md#videometadata) |  | Information about a video that Amazon Rekognition analyzed. `Videometadata` is returned in every page of paginated responses from `GetContentModeration`. |
| `ModerationLabels` | list<[ContentModerationDetection](shapes-1.md#contentmoderationdetection)> |  | The detected inappropriate, unwanted, or offensive content moderation labels and the time(s) they were detected. |
| `NextToken` | string | length 0..255 | If the response is truncated, Amazon Rekognition Video returns this token that you can use in the subsequent request to retrieve the next set of content moderation labels. |
| `ModerationModelVersion` | string |  | Version number of the moderation detection model that was used to detect inappropriate, unwanted, or offensive content. |
| `JobId` | string | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | Job identifier for the content moderation operation for which you want to obtain results. The job identifer is returned by an initial call to StartContentModeration. |
| `Video` | [Video](shapes-2.md#video) |  |  |
| `JobTag` | string | length 1..1024; pattern `^[a-zA-Z0-9_.\-:+=\/]+$` | A job identifier specified in the call to StartContentModeration and returned in the job completion notification sent to your Amazon Simple Notification Service topic. |
| `GetRequestMetadata` | [GetContentModerationRequestMetadata](shapes-1.md#getcontentmoderationrequestmetadata) |  | Information about the paramters used when getting a response. Includes information on aggregation and sorting methods. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidPaginationTokenException`](shapes-1.md#invalidpaginationtokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `GetFaceDetection`

- Gets face detection results for a Amazon Rekognition Video analysis started by StartFaceDetection.<br>Face detection with Amazon Rekognition Video is an asynchronous operation. You start face detection by calling StartFaceDetection which returns a job identifier (`JobId`). When the face detection operation finishes, Amazon Rekognition Video publishes a completion status to the Amazon Simple Notification Service topic registered in the initial call to `StartFaceDetection`. To get the results of the face detection operation, first check that the status value published to the Amazon SNS topic is `SUCCEEDED`. If so, call GetFaceDetection and pass the job identifier (`JobId`) from the initial call to `StartFaceDetection`.<br>`GetFaceDetection` returns an array of detected faces (`Faces`) sorted by the time the faces were detected.<br>Use MaxResults parameter to limit the number of labels returned. If there are more results than specified in `MaxResults`, the value of `NextToken` in the operation response contains a pagination token for getting the next set of results. To get the next page of results, call `GetFaceDetection` and populate the `NextToken` request parameter with the token value returned from the previous call to `GetFaceDetection`.<br>Note that for the `GetFaceDetection` operation, the returned values for `FaceOccluded` and `EyeDirection` will always be "null".
- HTTP: `POST /` with `X-Amz-Target: RekognitionService.GetFaceDetection`
- CLI: `aws rekognition get-face-detection`
- boto3: `get_face_detection` (client `rekognition`)
- IAM actions: `rekognition:GetFaceDetection`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`GetFaceDetectionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | Unique identifier for the face detection job. The `JobId` is returned from `StartFaceDetection`. |
| `MaxResults` | integer | no | range 1.. | Maximum number of results to return per paginated call. The largest value you can specify is 1000. If you specify a value greater than 1000, a maximum of 1000 results is returned. The default value is 1000. |
| `NextToken` | string | no | length 0..255 | If the previous response was incomplete (because there are more faces to retrieve), Amazon Rekognition Video returns a pagination token in the response. You can use this pagination token to retrieve the next set of faces. |

Response (`GetFaceDetectionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `JobStatus` | [VideoJobStatus](shapes-2.md#videojobstatus) |  | The current status of the face detection job. |
| `StatusMessage` | string |  | If the job fails, `StatusMessage` provides a descriptive error message. |
| `VideoMetadata` | [VideoMetadata](shapes-2.md#videometadata) |  | Information about a video that Amazon Rekognition Video analyzed. `Videometadata` is returned in every page of paginated responses from a Amazon Rekognition video operation. |
| `NextToken` | string | length 0..255 | If the response is truncated, Amazon Rekognition returns this token that you can use in the subsequent request to retrieve the next set of faces. |
| `Faces` | list<[FaceDetection](shapes-2.md#facedetection)> |  | An array of faces detected in the video. Each element contains a detected face's details and the time, in milliseconds from the start of the video, the face was detected. |
| `JobId` | string | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | Job identifier for the face detection operation for which you want to obtain results. The job identifer is returned by an initial call to StartFaceDetection. |
| `Video` | [Video](shapes-2.md#video) |  |  |
| `JobTag` | string | length 1..1024; pattern `^[a-zA-Z0-9_.\-:+=\/]+$` | A job identifier specified in the call to StartFaceDetection and returned in the job completion notification sent to your Amazon Simple Notification Service topic. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidPaginationTokenException`](shapes-1.md#invalidpaginationtokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `GetFaceLivenessSessionResults`

- Retrieves the results of a specific Face Liveness session. It requires the `sessionId` as input, which was created using `CreateFaceLivenessSession`. Returns the corresponding Face Liveness confidence score, a reference image that includes a face bounding box, and audit images that also contain face bounding boxes. The Face Liveness confidence score ranges from 0 to 100.<br>The number of audit images returned by `GetFaceLivenessSessionResults` is defined by the `AuditImagesLimit` paramater when calling `CreateFaceLivenessSession`. Reference images are always returned when possible.<br>For a session that has completed, the response can also include a `Feedback` list describing conditions that were detected in the selfie-video, such as low lighting or an obstructed face, and `Metadata` about the client that streamed the session.
- HTTP: `POST /` with `X-Amz-Target: RekognitionService.GetFaceLivenessSessionResults`
- CLI: `aws rekognition get-face-liveness-session-results`
- boto3: `get_face_liveness_session_results` (client `rekognition`)
- IAM actions: `rekognition:GetFaceLivenessSessionResults`

Request (`GetFaceLivenessSessionResultsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SessionId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | A unique 128-bit UUID. This is used to uniquely identify the session and also acts as an idempotency token for all operations associated with the session. |

Response (`GetFaceLivenessSessionResultsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SessionId` | string | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The sessionId for which this request was called. |
| `Status` | [LivenessSessionStatus](shapes-1.md#livenesssessionstatus) |  | Represents a status corresponding to the state of the session. Possible statuses are: CREATED, IN_PROGRESS, SUCCEEDED, FAILED, EXPIRED. |
| `Confidence` | float | range 0..100 | Probabalistic confidence score for if the person in the given video was live, represented as a float value between 0 to 100. |
| `ReferenceImage` | [AuditImage](shapes-2.md#auditimage) |  | A high-quality image from the Face Liveness video that can be used for face comparison or search. It includes a bounding box of the face and the Base64-encoded bytes that return an image. If the CreateFaceLivenessSession request included an OutputConfig argument, the image will be uploaded to an S3Object specified in the output configuration. In case the reference image is not returned, it's recommended to retry the Liveness check. |
| `AuditImages` | list<[AuditImage](shapes-2.md#auditimage)> |  | A set of images from the Face Liveness video that can be used for audit purposes. It includes a bounding box of the face and the Base64-encoded bytes that return an image. If the CreateFaceLivenessSession request included an OutputConfig argument, the image will be uploaded to an S3Object specified in the output configuration. If no Amazon S3 bucket is defined, raw bytes are sent instead. |
| `Challenge` | [Challenge](shapes-1.md#challenge) |  | Contains information regarding the challenge type used for the Face Liveness check. |
| `Feedback` | list<[FeedbackItem](shapes-1.md#feedbackitem)> | length 0..10 | A list of conditions that were detected in the Face Liveness video and that contributed to the returned `Confidence` score. Each item contains a code and a human-readable message. Feedback is returned only for sessions with a `Status` of `SUCCEEDED`, and the list is empty when no such conditions were detected. |
| `Metadata` | [SessionMetadata](shapes-2.md#sessionmetadata) |  | Metadata about the client that streamed the video for the Face Liveness session. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`SessionNotFoundException`](shapes-2.md#sessionnotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `GetFaceSearch`

- Gets the face search results for Amazon Rekognition Video face search started by StartFaceSearch. The search returns faces in a collection that match the faces of persons detected in a video. It also includes the time(s) that faces are matched in the video.<br>Face search in a video is an asynchronous operation. You start face search by calling to StartFaceSearch which returns a job identifier (`JobId`). When the search operation finishes, Amazon Rekognition Video publishes a completion status to the Amazon Simple Notification Service topic registered in the initial call to `StartFaceSearch`. To get the search results, first check that the status value published to the Amazon SNS topic is `SUCCEEDED`. If so, call `GetFaceSearch` and pass the job identifier (`JobId`) from the initial call to `StartFaceSearch`.<br>For more information, see Searching Faces in a Collection in the Amazon Rekognition Developer Guide.<br>The search results are retured in an array, `Persons`, of PersonMatch objects. Each`PersonMatch` element contains details about the matching faces in the input collection, person information (facial attributes, bounding boxes, and person identifer) for the matched person, and the time the person was matched in the video.<br>Note:<br>`GetFaceSearch` only returns the default facial attributes (`BoundingBox`, `Confidence`, `Landmarks`, `Pose`, and `Quality`). The other facial attributes listed in the `Face` object of the following response syntax are not returned. For more information, see FaceDetail in the Amazon Rekognition Developer Guide.<br>By default, the `Persons` array is sorted by the time, in milliseconds from the start of the video, persons are matched. You can also sort by persons by specifying `INDEX` for the `SORTBY` input parameter.
- HTTP: `POST /` with `X-Amz-Target: RekognitionService.GetFaceSearch`
- CLI: `aws rekognition get-face-search`
- boto3: `get_face_search` (client `rekognition`)
- IAM actions: `rekognition:GetFaceSearch`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`GetFaceSearchRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | The job identifer for the search request. You get the job identifier from an initial call to `StartFaceSearch`. |
| `MaxResults` | integer | no | range 1.. | Maximum number of results to return per paginated call. The largest value you can specify is 1000. If you specify a value greater than 1000, a maximum of 1000 results is returned. The default value is 1000. |
| `NextToken` | string | no | length 0..255 | If the previous response was incomplete (because there is more search results to retrieve), Amazon Rekognition Video returns a pagination token in the response. You can use this pagination token to retrieve the next set of search results. |
| `SortBy` | [FaceSearchSortBy](shapes-1.md#facesearchsortby) | no |  | Sort to use for grouping faces in the response. Use `TIMESTAMP` to group faces by the time that they are recognized. Use `INDEX` to sort by recognized faces. |

Response (`GetFaceSearchResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `JobStatus` | [VideoJobStatus](shapes-2.md#videojobstatus) |  | The current status of the face search job. |
| `StatusMessage` | string |  | If the job fails, `StatusMessage` provides a descriptive error message. |
| `NextToken` | string | length 0..255 | If the response is truncated, Amazon Rekognition Video returns this token that you can use in the subsequent request to retrieve the next set of search results. |
| `VideoMetadata` | [VideoMetadata](shapes-2.md#videometadata) |  | Information about a video that Amazon Rekognition analyzed. `Videometadata` is returned in every page of paginated responses from a Amazon Rekognition Video operation. |
| `Persons` | list<[PersonMatch](shapes-2.md#personmatch)> |  | An array of persons, PersonMatch, in the video whose face(s) match the face(s) in an Amazon Rekognition collection. It also includes time information for when persons are matched in the video. You specify the input collection in an initial call to `StartFaceSearch`. Each `Persons` element includes a time the person was matched, face match details (`FaceMatches`) for matching faces in the collection, and person information (`Person`) for the matched person. |
| `JobId` | string | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | Job identifier for the face search operation for which you want to obtain results. The job identifer is returned by an initial call to StartFaceSearch. |
| `Video` | [Video](shapes-2.md#video) |  |  |
| `JobTag` | string | length 1..1024; pattern `^[a-zA-Z0-9_.\-:+=\/]+$` | A job identifier specified in the call to StartFaceSearch and returned in the job completion notification sent to your Amazon Simple Notification Service topic. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidPaginationTokenException`](shapes-1.md#invalidpaginationtokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `GetLabelDetection`

- Gets the label detection results of a Amazon Rekognition Video analysis started by StartLabelDetection.<br>The label detection operation is started by a call to StartLabelDetection which returns a job identifier (`JobId`). When the label detection operation finishes, Amazon Rekognition publishes a completion status to the Amazon Simple Notification Service topic registered in the initial call to `StartlabelDetection`.<br>To get the results of the label detection operation, first check that the status value published to the Amazon SNS topic is `SUCCEEDED`. If so, call GetLabelDetection and pass the job identifier (`JobId`) from the initial call to `StartLabelDetection`.<br>`GetLabelDetection` returns an array of detected labels (`Labels`) sorted by the time the labels were detected. You can also sort by the label name by specifying `NAME` for the `SortBy` input parameter. If there is no `NAME` specified, the default sort is by timestamp.<br>You can select how results are aggregated by using the `AggregateBy` input parameter. The default aggregation method is `TIMESTAMPS`. You can also aggregate by `SEGMENTS`, which aggregates all instances of labels detected in a given segment.<br>The returned Labels array may include the following attributes:<br>- Name - The name of the detected label.<br>- Confidence - The level of confidence in the label assigned to a detected object.<br>- Parents - The ancestor labels for a detected label. GetLabelDetection returns a hierarchical taxonomy of detected labels. For example, a detected car might be assigned the label car. The label car has two parent labels: Vehicle (its parent) and Transportation (its grandparent). The response includes the all ancestors for a label, where every ancestor is a unique label. In the previous example, Car, Vehicle, and Transportation are returned as unique labels in the response.<br>- Aliases - Possible Aliases for the label.<br>- Categories - The label categories that the detected label belongs to.<br>- BoundingBox — Bounding boxes are described for all instances of detected common object labels, returned in an array of Instance objects. An Instance object contains a BoundingBox object, describing the location of the label on the input image. It also includes the confidence for the accuracy of the detected bounding box.<br>- Timestamp - Time, in milliseconds from the start of the video, that the label was detected. For aggregation by `SEGMENTS`, the `StartTimestampMillis`, `EndTimestampMillis`, and `DurationMillis` structures are what define a segment. Although the “Timestamp” structure is still returned with each label, its value is set to be the same as `StartTimestampMillis`.<br>Timestamp and Bounding box information are returned for detected Instances, only if aggregation is done by `TIMESTAMPS`. If aggregating by `SEGMENTS`, information about detected instances isn’t returned.<br>The version of the label model used for the detection is also returned.<br>Note `DominantColors` isn't returned for `Instances`, although it is shown as part of the response in the sample seen below.<br>Use `MaxResults` parameter to limit the number of labels returned. If there are more results than specified in `MaxResults`, the value of `NextToken` in the operation response contains a pagination token for getting the next set of results. To get the next page of results, call `GetlabelDetection` and populate the `NextToken` request parameter with the token value returned from the previous call to `GetLabelDetection`.<br>If you are retrieving results while using the Amazon Simple Notification Service, note that you will receive an "ERROR" notification if the job encounters an issue.
- HTTP: `POST /` with `X-Amz-Target: RekognitionService.GetLabelDetection`
- CLI: `aws rekognition get-label-detection`
- boto3: `get_label_detection` (client `rekognition`)
- IAM actions: `rekognition:GetLabelDetection`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`GetLabelDetectionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | Job identifier for the label detection operation for which you want results returned. You get the job identifer from an initial call to `StartlabelDetection`. |
| `MaxResults` | integer | no | range 1.. | Maximum number of results to return per paginated call. The largest value you can specify is 1000. If you specify a value greater than 1000, a maximum of 1000 results is returned. The default value is 1000. |
| `NextToken` | string | no | length 0..255 | If the previous response was incomplete (because there are more labels to retrieve), Amazon Rekognition Video returns a pagination token in the response. You can use this pagination token to retrieve the next set of labels. |
| `SortBy` | [LabelDetectionSortBy](shapes-1.md#labeldetectionsortby) | no |  | Sort to use for elements in the `Labels` array. Use `TIMESTAMP` to sort array elements by the time labels are detected. Use `NAME` to alphabetically group elements for a label together. Within each label group, the array element are sorted by detection confidence. The default sort is by `TIMESTAMP`. |
| `AggregateBy` | [LabelDetectionAggregateBy](shapes-1.md#labeldetectionaggregateby) | no |  | Defines how to aggregate the returned results. Results can be aggregated by timestamps or segments. |

Response (`GetLabelDetectionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `JobStatus` | [VideoJobStatus](shapes-2.md#videojobstatus) |  | The current status of the label detection job. |
| `StatusMessage` | string |  | If the job fails, `StatusMessage` provides a descriptive error message. |
| `VideoMetadata` | [VideoMetadata](shapes-2.md#videometadata) |  | Information about a video that Amazon Rekognition Video analyzed. `Videometadata` is returned in every page of paginated responses from a Amazon Rekognition video operation. |
| `NextToken` | string | length 0..255 | If the response is truncated, Amazon Rekognition Video returns this token that you can use in the subsequent request to retrieve the next set of labels. |
| `Labels` | list<[LabelDetection](shapes-1.md#labeldetection)> |  | An array of labels detected in the video. Each element contains the detected label and the time, in milliseconds from the start of the video, that the label was detected. |
| `LabelModelVersion` | string |  | Version number of the label detection model that was used to detect labels. |
| `JobId` | string | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | Job identifier for the label detection operation for which you want to obtain results. The job identifer is returned by an initial call to StartLabelDetection. |
| `Video` | [Video](shapes-2.md#video) |  |  |
| `JobTag` | string | length 1..1024; pattern `^[a-zA-Z0-9_.\-:+=\/]+$` | A job identifier specified in the call to StartLabelDetection and returned in the job completion notification sent to your Amazon Simple Notification Service topic. |
| `GetRequestMetadata` | [GetLabelDetectionRequestMetadata](shapes-1.md#getlabeldetectionrequestmetadata) |  | Information about the paramters used when getting a response. Includes information on aggregation and sorting methods. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidPaginationTokenException`](shapes-1.md#invalidpaginationtokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `GetMediaAnalysisJob`

- Important:<br>Service availability notice: Streaming Video and Bulk Image Analysis is no longer available to new customers. For more information, see [Rekognition feature availability changes](https://docs.aws.amazon.com/rekognition/latest/dg/rekognition-availability-changes.html).<br>This change does not impact the availability of other Amazon Rekognition features.<br>Retrieves the results for a given media analysis job. Takes a `JobId` returned by StartMediaAnalysisJob.
- HTTP: `POST /` with `X-Amz-Target: RekognitionService.GetMediaAnalysisJob`
- CLI: `aws rekognition get-media-analysis-job`
- boto3: `get_media_analysis_job` (client `rekognition`)
- IAM actions: `rekognition:GetMediaAnalysisJob`

Request (`GetMediaAnalysisJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | Unique identifier for the media analysis job for which you want to retrieve results. |

Response (`GetMediaAnalysisJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `JobId` | string | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | The identifier for the media analysis job. |
| `JobName` | string | length 1..64; pattern `^[a-zA-Z0-9_.\-]+$` | The name of the media analysis job. |
| `OperationsConfig` | [MediaAnalysisOperationsConfig](shapes-1.md#mediaanalysisoperationsconfig) |  | Operation configurations that were provided during job creation. |
| `Status` | [MediaAnalysisJobStatus](shapes-1.md#mediaanalysisjobstatus) |  | The current status of the media analysis job. |
| `FailureDetails` | [MediaAnalysisJobFailureDetails](shapes-1.md#mediaanalysisjobfailuredetails) |  | Details about the error that resulted in failure of the job. |
| `CreationTimestamp` | timestamp |  | The Unix date and time when the job was started. |
| `CompletionTimestamp` | timestamp |  | The Unix date and time when the job finished. |
| `Input` | [MediaAnalysisInput](shapes-2.md#mediaanalysisinput) |  | Reference to the input manifest that was provided in the job creation request. |
| `OutputConfig` | [MediaAnalysisOutputConfig](shapes-1.md#mediaanalysisoutputconfig) |  | Output configuration that was provided in the creation request. |
| `KmsKeyId` | string | length 1..2048; pattern `^[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,2048}$` | KMS Key that was provided in the creation request. |
| `Results` | [MediaAnalysisResults](shapes-2.md#mediaanalysisresults) |  | Output manifest that contains prediction results. |
| `ManifestSummary` | [MediaAnalysisManifestSummary](shapes-2.md#mediaanalysismanifestsummary) |  | The summary manifest provides statistics on input manifest and errors identified in the input manifest. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/rekognition/service/2016-06-27/rekognition-2016-06-27.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_rekognition.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/rekognition/2016-06-27/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- 3 official example(s) of the operations on this page are not shown: the secret-pattern gate matched a value that is neither one of the documented AWS example credentials on its allowlist nor a value containing the uppercase placeholder marker `EXAMPLE`.
- Source: https://docs.aws.amazon.com/cli/latest/reference/rekognition/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
