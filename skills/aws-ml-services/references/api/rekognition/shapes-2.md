---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/rekognition/service/2016-06-27/rekognition-2016-06-27.json
---

# Amazon Rekognition data types (rekognition) (part 2/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `rekognition`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/rekognition/service/2016-06-27/rekognition-2016-06-27.json#L73-L83 (shape `Asset`, lines 73-83 of the model file, verbatim):

```json
    "com.amazonaws.rekognition#Asset": {
      "type": "structure",
      "members": {
        "GroundTruthManifest": {
          "target": "com.amazonaws.rekognition#GroundTruthManifest"
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>Assets are the images that you use to train and evaluate a model version. \n         Assets can also contain validation information that you use to debug a failed model training.\n         </p>"
      }
    },
```

## Options / Props

### Asset

- Kind: structure
- Assets are the images that you use to train and evaluate a model version. Assets can also contain validation information that you use to debug a failed model training.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GroundTruthManifest` | [GroundTruthManifest](shapes-2.md#groundtruthmanifest) | no |  |  |

### AuditImage

- Kind: structure
- An image that is picked from the Face Liveness video and returned for audit trail purposes, returned as Base64-encoded bytes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Bytes` | blob | no | length 1..204800; sensitive | The Base64-encoded bytes representing an image selected from the Face Liveness video and returned for audit purposes. |
| `S3Object` | [S3Object](shapes-2.md#s3object) | no |  |  |
| `BoundingBox` | [BoundingBox](shapes-1.md#boundingbox) | no |  |  |

### Celebrity

- Kind: structure
- Provides information about a celebrity recognized by the RecognizeCelebrities operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Urls` | list<string> | no | length 0..255 | An array of URLs pointing to additional information about the celebrity. If there is no additional information about the celebrity, this list is empty. |
| `Name` | string | no |  | The name of the celebrity. |
| `Id` | string | no | pattern `^[0-9A-Za-z]*$` | A unique identifier for the celebrity. |
| `Face` | [ComparedFace](shapes-2.md#comparedface) | no |  | Provides information about the celebrity's face, such as its location on the image. |
| `MatchConfidence` | float | no | range 0..100 | The confidence, in percentage, that Amazon Rekognition has that the recognized face is the celebrity. |
| `KnownGender` | [KnownGender](shapes-1.md#knowngender) | no |  |  |

### CelebrityDetail

- Kind: structure
- Information about a recognized celebrity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Urls` | list<string> | no | length 0..255 | An array of URLs pointing to additional celebrity information. |
| `Name` | string | no |  | The name of the celebrity. |
| `Id` | string | no | pattern `^[0-9A-Za-z]*$` | The unique identifier for the celebrity. |
| `Confidence` | float | no | range 0..100 | The confidence, in percentage, that Amazon Rekognition has that the recognized face is the celebrity. |
| `BoundingBox` | [BoundingBox](shapes-1.md#boundingbox) | no |  | Bounding box around the body of a celebrity. |
| `Face` | [FaceDetail](shapes-2.md#facedetail) | no |  | Face details for the recognized celebrity. |
| `KnownGender` | [KnownGender](shapes-1.md#knowngender) | no |  | Retrieves the known gender for the celebrity. |

### CelebrityRecognition

- Kind: structure
- Information about a detected celebrity and the time the celebrity was detected in a stored video. For more information, see GetCelebrityRecognition in the Amazon Rekognition Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Timestamp` | long | no | model default `0` | The time, in milliseconds from the start of the video, that the celebrity was recognized. Note that `Timestamp` is not guaranteed to be accurate to the individual frame where the celebrity first appears. |
| `Celebrity` | [CelebrityDetail](shapes-2.md#celebritydetail) | no |  | Information about a recognized celebrity. |

### ChallengePreference

- Kind: structure
- An ordered list of preferred challenge type and versions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [ChallengeType](shapes-1.md#challengetype) | yes |  | The types of challenges that have been selected for the Face Liveness session. |
| `Versions` | [Versions](shapes-2.md#versions) | no |  | The version of the challenges that have been selected for the Face Liveness session. |

### CompareFacesMatch

- Kind: structure
- Provides information about a face in a target image that matches the source image face analyzed by `CompareFaces`. The `Face` property contains the bounding box of the face in the target image. The `Similarity` property is the confidence that the source image face matches the face in the bounding box.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Similarity` | float | no | range 0..100 | Level of confidence that the faces match. |
| `Face` | [ComparedFace](shapes-2.md#comparedface) | no |  | Provides face metadata (bounding box and confidence that the bounding box actually contains a face). |

### ComparedFace

- Kind: structure
- Provides face metadata for target image faces that are analyzed by `CompareFaces` and `RecognizeCelebrities`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BoundingBox` | [BoundingBox](shapes-1.md#boundingbox) | no |  | Bounding box of the face. |
| `Confidence` | float | no | range 0..100 | Level of confidence that what the bounding box contains is a face. |
| `Landmarks` | list<[Landmark](shapes-1.md#landmark)> | no |  | An array of facial landmarks. |
| `Pose` | [Pose](shapes-1.md#pose) | no |  | Indicates the pose of the face as determined by its pitch, roll, and yaw. |
| `Quality` | [ImageQuality](shapes-1.md#imagequality) | no |  | Identifies face image brightness and sharpness. |
| `Emotions` | list<[Emotion](shapes-1.md#emotion)> | no |  | The emotions that appear to be expressed on the face, and the confidence level in the determination. Valid values include "Happy", "Sad", "Angry", "Confused", "Disgusted", "Surprised", "Calm", "Unknown", and "Fear". |
| `Smile` | [Smile](shapes-2.md#smile) | no |  | Indicates whether or not the face is smiling, and the confidence level in the determination. |

### CreateFaceLivenessSessionRequestSettings

- Kind: structure
- A session settings object. It contains settings for the operation to be performed. It accepts arguments for OutputConfig and AuditImagesLimit.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OutputConfig` | [LivenessOutputConfig](shapes-1.md#livenessoutputconfig) | no |  | Can specify the location of an Amazon S3 bucket, where reference and audit images will be stored. Note that the Amazon S3 bucket must be located in the caller's AWS account and in the same region as the Face Liveness end-point. Additionally, the Amazon S3 object keys are auto-generated by the Face Liveness system. Requires that the caller has the `s3:PutObject` permission on the Amazon S3 bucket. |
| `AuditImagesLimit` | integer | no | range 0..4 | Number of audit images to be returned back. Takes an integer between 0-4. Any integer less than 0 will return 0, any integer above 4 will return 4 images in the response. By default, it is set to 0. The limit is best effort and is based on the actual duration of the selfie-video. |
| `ChallengePreferences` | list<[ChallengePreference](shapes-2.md#challengepreference)> | no |  | Indicates preferred challenge types and versions for the Face Liveness session to be created. |

### DatasetSource

- Kind: structure
- The source that Amazon Rekognition Custom Labels uses to create a dataset. To use an Amazon Sagemaker format manifest file, specify the S3 bucket location in the `GroundTruthManifest` field. The S3 bucket must be in your AWS account. To create a copy of an existing dataset, specify the Amazon Resource Name (ARN) of an existing dataset in `DatasetArn`.<br>You need to specify a value for `DatasetArn` or `GroundTruthManifest`, but not both. if you supply both values, or if you don't specify any values, an InvalidParameterException exception occurs.<br>For more information, see CreateDataset.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GroundTruthManifest` | [GroundTruthManifest](shapes-2.md#groundtruthmanifest) | no |  |  |
| `DatasetArn` | string | no | length 20..2048; pattern `^(^arn:[a-z\d-]+:rekognition:[a-z\d-]+:\d{12}:project\/[a-zA-Z0-9_.\-]{1,255}\/dataset\/(train\|test)\/[0-9]+$)$` | The ARN of an Amazon Rekognition Custom Labels dataset that you want to copy. |

### DetectTextFilters

- Kind: structure
- A set of optional parameters that you can use to set the criteria that the text must meet to be included in your response. `WordFilter` looks at a word’s height, width, and minimum confidence. `RegionOfInterest` lets you set a specific region of the image to look for text in.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WordFilter` | [DetectionFilter](shapes-1.md#detectionfilter) | no |  |  |
| `RegionsOfInterest` | list<[RegionOfInterest](shapes-2.md#regionofinterest)> | no | length 0..10 | A Filter focusing on a certain area of the image. Uses a `BoundingBox` object to set the region of the image. |

### EvaluationResult

- Kind: structure
- The evaluation results for the training of a model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `F1Score` | float | no |  | The F1 score for the evaluation of all labels. The F1 score metric evaluates the overall precision and recall performance of the model as a single value. A higher value indicates better precision and recall performance. A lower score indicates that precision, recall, or both are performing poorly. |
| `Summary` | [Summary](shapes-2.md#summary) | no |  | The S3 bucket that contains the training summary. |

### FaceDetail

- Kind: structure
- Structure containing attributes of the face that the algorithm detected.<br>A `FaceDetail` object contains either the default facial attributes or all facial attributes. The default attributes are `BoundingBox`, `Confidence`, `Landmarks`, `Pose`, and `Quality`.<br>GetFaceDetection is the only Amazon Rekognition Video stored video operation that can return a `FaceDetail` object with all attributes. To specify which attributes to return, use the `FaceAttributes` input parameter for StartFaceDetection. The following Amazon Rekognition Video operations return only the default attributes. The corresponding Start operations don't have a `FaceAttributes` input parameter:<br>- GetCelebrityRecognition<br>- GetPersonTracking<br>- GetFaceSearch<br>The Amazon Rekognition Image DetectFaces and IndexFaces operations can return all facial attributes. To specify which attributes to return, use the `Attributes` input parameter for `DetectFaces`. For `IndexFaces`, use the `DetectAttributes` input parameter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BoundingBox` | [BoundingBox](shapes-1.md#boundingbox) | no |  | Bounding box of the face. Default attribute. |
| `AgeRange` | [AgeRange](shapes-1.md#agerange) | no |  | The estimated age range, in years, for the face. Low represents the lowest estimated age and High represents the highest estimated age. |
| `Smile` | [Smile](shapes-2.md#smile) | no |  | Indicates whether or not the face is smiling, and the confidence level in the determination. |
| `Eyeglasses` | [Eyeglasses](shapes-1.md#eyeglasses) | no |  | Indicates whether or not the face is wearing eye glasses, and the confidence level in the determination. |
| `Sunglasses` | [Sunglasses](shapes-2.md#sunglasses) | no |  | Indicates whether or not the face is wearing sunglasses, and the confidence level in the determination. |
| `Gender` | [Gender](shapes-1.md#gender) | no |  | The predicted gender of a detected face. |
| `Beard` | [Beard](shapes-1.md#beard) | no |  | Indicates whether or not the face has a beard, and the confidence level in the determination. |
| `Mustache` | [Mustache](shapes-1.md#mustache) | no |  | Indicates whether or not the face has a mustache, and the confidence level in the determination. |
| `EyesOpen` | [EyeOpen](shapes-1.md#eyeopen) | no |  | Indicates whether or not the eyes on the face are open, and the confidence level in the determination. |
| `MouthOpen` | [MouthOpen](shapes-1.md#mouthopen) | no |  | Indicates whether or not the mouth on the face is open, and the confidence level in the determination. |
| `Emotions` | list<[Emotion](shapes-1.md#emotion)> | no |  | The emotions that appear to be expressed on the face, and the confidence level in the determination. The API is only making a determination of the physical appearance of a person's face. It is not a determination of the person’s internal emotional state and should not be used in such a way. For example, a person pretending to have a sad face might not be sad emotionally. |
| `Landmarks` | list<[Landmark](shapes-1.md#landmark)> | no |  | Indicates the location of landmarks on the face. Default attribute. |
| `Pose` | [Pose](shapes-1.md#pose) | no |  | Indicates the pose of the face as determined by its pitch, roll, and yaw. Default attribute. |
| `Quality` | [ImageQuality](shapes-1.md#imagequality) | no |  | Identifies image brightness and sharpness. Default attribute. |
| `Confidence` | float | no | range 0..100 | Confidence level that the bounding box contains a face (and not a different object such as a tree). Default attribute. |
| `FaceOccluded` | [FaceOccluded](shapes-1.md#faceoccluded) | no |  | `FaceOccluded` should return "true" with a high confidence score if a detected face’s eyes, nose, and mouth are partially captured or if they are covered by masks, dark sunglasses, cell phones, hands, or other objects. `FaceOccluded` should return "false" with a high confidence score if common occurrences that do not impact face verification are detected, such as eye glasses, lightly tinted sunglasses, strands of hair, and others. |
| `EyeDirection` | [EyeDirection](shapes-1.md#eyedirection) | no |  | Indicates the direction the eyes are gazing in, as defined by pitch and yaw. |

### FaceDetection

- Kind: structure
- Information about a face detected in a video analysis request and the time the face was detected in the video.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Timestamp` | long | no | model default `0` | Time, in milliseconds from the start of the video, that the face was detected. Note that `Timestamp` is not guaranteed to be accurate to the individual frame where the face first appears. |
| `Face` | [FaceDetail](shapes-2.md#facedetail) | no |  | The face properties for the detected face. |

### FaceRecord

- Kind: structure
- Object containing both the face metadata (stored in the backend database), and facial attributes that are detected but aren't stored in the database.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Face` | [Face](shapes-1.md#face) | no |  | Describes the face properties such as the bounding box, face ID, image ID of the input image, and external image ID that you assigned. |
| `FaceDetail` | [FaceDetail](shapes-2.md#facedetail) | no |  | Structure containing attributes of the face that the algorithm detected. |

### GroundTruthManifest

- Kind: structure
- The S3 bucket that contains an Amazon Sagemaker Ground Truth format manifest file.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Object` | [S3Object](shapes-2.md#s3object) | no |  |  |

### Image

- Kind: structure
- Provides the input image either as bytes or an S3 object.<br>You pass image bytes to an Amazon Rekognition API operation by using the `Bytes` property. For example, you would use the `Bytes` property to pass an image loaded from a local file system. Image bytes passed by using the `Bytes` property must be base64-encoded. Your code may not need to encode image bytes if you are using an AWS SDK to call Amazon Rekognition API operations.<br>For more information, see Analyzing an Image Loaded from a Local File System in the Amazon Rekognition Developer Guide.<br>You pass images stored in an S3 bucket to an Amazon Rekognition API operation by using the `S3Object` property. Images stored in an S3 bucket do not need to be base64-encoded.<br>The region for the S3 bucket containing the S3 object must match the region you use for Amazon Rekognition operations.<br>If you use the AWS CLI to call Amazon Rekognition operations, passing image bytes using the Bytes property is not supported. You must first upload the image to an Amazon S3 bucket and then call the operation using the S3Object property.<br>For Amazon Rekognition to process an S3 object, the user must have permission to access the S3 object. For more information, see How Amazon Rekognition works with IAM in the Amazon Rekognition Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Bytes` | blob | no | length 1..5242880 | Blob of image bytes up to 5 MBs. Note that the maximum image size you can pass to `DetectCustomLabels` is 4MB. |
| `S3Object` | [S3Object](shapes-2.md#s3object) | no |  | Identifies an S3 object as the image source. |

### MatchedUser

- Kind: structure
- Contains metadata for a UserID matched with a given face.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserId` | string | no | length 1..128; pattern `^[a-zA-Z0-9_.\-:]+$` | A provided ID for the UserID. Unique within the collection. |
| `UserStatus` | [UserStatus](shapes-2.md#userstatus) | no |  | The status of the user matched to a provided FaceID. |

### MediaAnalysisInput

- Kind: structure
- Contains input information for a media analysis job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Object` | [S3Object](shapes-2.md#s3object) | yes |  |  |

### MediaAnalysisJobDescription

- Kind: structure
- Description for a media analysis job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | The identifier for a media analysis job. |
| `JobName` | string | no | length 1..64; pattern `^[a-zA-Z0-9_.\-]+$` | The name of a media analysis job. |
| `OperationsConfig` | [MediaAnalysisOperationsConfig](shapes-1.md#mediaanalysisoperationsconfig) | yes |  | Operation configurations that were provided during job creation. |
| `Status` | [MediaAnalysisJobStatus](shapes-1.md#mediaanalysisjobstatus) | yes |  | The status of the media analysis job being retrieved. |
| `FailureDetails` | [MediaAnalysisJobFailureDetails](shapes-1.md#mediaanalysisjobfailuredetails) | no |  | Details about the error that resulted in failure of the job. |
| `CreationTimestamp` | timestamp | yes |  | The Unix date and time when the job was started. |
| `CompletionTimestamp` | timestamp | no |  | The Unix date and time when the job finished. |
| `Input` | [MediaAnalysisInput](shapes-2.md#mediaanalysisinput) | yes |  | Reference to the input manifest that was provided in the job creation request. |
| `OutputConfig` | [MediaAnalysisOutputConfig](shapes-1.md#mediaanalysisoutputconfig) | yes |  | Output configuration that was provided in the creation request. |
| `KmsKeyId` | string | no | length 1..2048; pattern `^[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,2048}$` | KMS Key that was provided in the creation request. |
| `Results` | [MediaAnalysisResults](shapes-2.md#mediaanalysisresults) | no |  | Output manifest that contains prediction results. |
| `ManifestSummary` | [MediaAnalysisManifestSummary](shapes-2.md#mediaanalysismanifestsummary) | no |  | Provides statistics on input manifest and errors identified in the input manifest. |

### MediaAnalysisManifestSummary

- Kind: structure
- Summary that provides statistics on input manifest and errors identified in the input manifest.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Object` | [S3Object](shapes-2.md#s3object) | no |  |  |

### MediaAnalysisResults

- Kind: structure
- Contains the results for a media analysis job created with StartMediaAnalysisJob.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Object` | [S3Object](shapes-2.md#s3object) | no |  |  |
| `ModelVersions` | [MediaAnalysisModelVersions](shapes-1.md#mediaanalysismodelversions) | no |  | Information about the model versions for the features selected in a given job. |

### PersonDetail

- Kind: structure
- Details about a person detected in a video analysis request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Index` | long | no | model default `0` | Identifier for the person detected person within a video. Use to keep track of the person throughout the video. The identifier is not stored by Amazon Rekognition. |
| `BoundingBox` | [BoundingBox](shapes-1.md#boundingbox) | no |  | Bounding box around the detected person. |
| `Face` | [FaceDetail](shapes-2.md#facedetail) | no |  | Face details for the detected person. |

### PersonDetection

- Kind: structure
- Details and path tracking information for a single time a person's path is tracked in a video. Amazon Rekognition operations that track people's paths return an array of `PersonDetection` objects with elements for each time a person's path is tracked in a video.<br>For more information, see GetPersonTracking in the Amazon Rekognition Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Timestamp` | long | no | model default `0` | The time, in milliseconds from the start of the video, that the person's path was tracked. Note that `Timestamp` is not guaranteed to be accurate to the individual frame where the person's path first appears. |
| `Person` | [PersonDetail](shapes-2.md#persondetail) | no |  | Details about a person whose path was tracked in a video. |

### PersonMatch

- Kind: structure
- Information about a person whose face matches a face(s) in an Amazon Rekognition collection. Includes information about the faces in the Amazon Rekognition collection (FaceMatch), information about the person (PersonDetail), and the time stamp for when the person was detected in a video. An array of `PersonMatch` objects is returned by GetFaceSearch.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Timestamp` | long | no | model default `0` | The time, in milliseconds from the beginning of the video, that the person was matched in the video. |
| `Person` | [PersonDetail](shapes-2.md#persondetail) | no |  | Information about the matched person. |
| `FaceMatches` | list<[FaceMatch](shapes-1.md#facematch)> | no |  | Information about the faces in the input collection that match the face of a person in the video. |

### ProjectVersionDescription

- Kind: structure
- A description of a version of a Amazon Rekognition project version.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProjectVersionArn` | string | no | length 20..2048; pattern `^(^arn:[a-z\d-]+:rekognition:[a-z\d-]+:\d{12}:project\/[a-zA-Z0-9_.\-]{1,255}\/version\/[a-zA-Z0-9_.\-]{1,255}\/[0-9]+$)$` | The Amazon Resource Name (ARN) of the project version. |
| `CreationTimestamp` | timestamp | no |  | The Unix datetime for the date and time that training started. |
| `MinInferenceUnits` | integer | no | range 1.. | The minimum number of inference units used by the model. Applies only to Custom Labels projects. For more information, see StartProjectVersion. |
| `Status` | [ProjectVersionStatus](shapes-1.md#projectversionstatus) | no |  | The current status of the model version. |
| `StatusMessage` | string | no |  | A descriptive message for an error or warning that occurred. |
| `BillableTrainingTimeInSeconds` | long | no | range 0.. | The duration, in seconds, that you were billed for a successful training of the model version. This value is only returned if the model version has been successfully trained. |
| `TrainingEndTimestamp` | timestamp | no |  | The Unix date and time that training of the model ended. |
| `OutputConfig` | [OutputConfig](shapes-1.md#outputconfig) | no |  | The location where training results are saved. |
| `TrainingDataResult` | [TrainingDataResult](shapes-2.md#trainingdataresult) | no |  | Contains information about the training results. |
| `TestingDataResult` | [TestingDataResult](shapes-2.md#testingdataresult) | no |  | Contains information about the testing results. |
| `EvaluationResult` | [EvaluationResult](shapes-2.md#evaluationresult) | no |  | The training results. `EvaluationResult` is only returned if training is successful. |
| `ManifestSummary` | [GroundTruthManifest](shapes-2.md#groundtruthmanifest) | no |  | The location of the summary manifest. The summary manifest provides aggregate data validation results for the training and test datasets. |
| `KmsKeyId` | string | no | length 1..2048; pattern `^[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,2048}$` | The identifer for the AWS Key Management Service key (AWS KMS key) that was used to encrypt the model during training. |
| `MaxInferenceUnits` | integer | no | range 1.. | The maximum number of inference units Amazon Rekognition uses to auto-scale the model. Applies only to Custom Labels projects. For more information, see StartProjectVersion. |
| `SourceProjectVersionArn` | string | no | length 20..2048; pattern `^(^arn:[a-z\d-]+:rekognition:[a-z\d-]+:\d{12}:project\/[a-zA-Z0-9_.\-]{1,255}\/version\/[a-zA-Z0-9_.\-]{1,255}\/[0-9]+$)$` | If the model version was copied from a different project, `SourceProjectVersionArn` contains the ARN of the source model version. |
| `VersionDescription` | string | no | length 1..255; pattern `^[a-zA-Z0-9-_. ()':,;?]+$` | A user-provided description of the project version. |
| `Feature` | [CustomizationFeature](shapes-1.md#customizationfeature) | no |  | The feature that was customized. |
| `BaseModelVersion` | string | no |  | The base detection model version used to create the project version. |
| `FeatureConfig` | [CustomizationFeatureConfig](shapes-1.md#customizationfeatureconfig) | no |  | Feature specific configuration that was applied during training. |

### RegionOfInterest

- Kind: structure
- Specifies a location within the frame that Rekognition checks for objects of interest such as text, labels, or faces. It uses a `BoundingBox` or `Polygon` to set a region of the screen.<br>A word, face, or label is included in the region if it is more than half in that region. If there is more than one region, the word, face, or label is compared with all regions of the screen. Any object of interest that is more than half in a region is kept in the results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BoundingBox` | [BoundingBox](shapes-1.md#boundingbox) | no |  | The box representing a region of interest on screen. |
| `Polygon` | list<[Point](shapes-1.md#point)> | no |  | Specifies a shape made up of up to 10 `Point` objects to define a region of interest. |

### ResourceAlreadyExistsException

- Kind: structure (error, client)
- A resource with the specified ID already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `Code` | string | no |  |  |
| `Logref` | string | no |  | A universally unique identifier (UUID) for the request. |

### ResourceInUseException

- Kind: structure (error, client)
- The specified resource is already being used.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `Code` | string | no |  |  |
| `Logref` | string | no |  | A universally unique identifier (UUID) for the request. |

### ResourceNotFoundException

- Kind: structure (error, client)
- The resource specified in the request cannot be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `Code` | string | no |  |  |
| `Logref` | string | no |  | A universally unique identifier (UUID) for the request. |

### ResourceNotReadyException

- Kind: structure (error, client)
- The requested resource isn't ready. For example, this exception occurs when you call `DetectCustomLabels` with a model version that isn't deployed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `Code` | string | no |  |  |
| `Logref` | string | no |  | A universally unique identifier (UUID) for the request. |

### S3Destination

- Kind: structure
- The Amazon S3 bucket location to which Amazon Rekognition publishes the detailed inference results of a video analysis operation. These results include the name of the stream processor resource, the session ID of the stream processing session, and labeled timestamps and bounding boxes for detected labels.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Bucket` | string | no | length 3..255; pattern `^[0-9A-Za-z\.\-_]*$` | The name of the Amazon S3 bucket you want to associate with the streaming video project. You must be the owner of the Amazon S3 bucket. |
| `KeyPrefix` | string | no | length 0..1024 | The prefix value of the location within the bucket that you want the information to be published to. For more information, see [Using prefixes](https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-prefixes.html). |

### S3Object

- Kind: structure
- Provides the S3 bucket name and object name.<br>The region for the S3 bucket containing the S3 object must match the region you use for Amazon Rekognition operations.<br>For Amazon Rekognition to process an S3 object, the user must have permission to access the S3 object. For more information, see How Amazon Rekognition works with IAM in the Amazon Rekognition Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Bucket` | string | no | length 3..255; pattern `^[0-9A-Za-z\.\-_]*$` | Name of the S3 bucket. |
| `Name` | string | no | length 1..1024 | S3 object key name. |
| `Version` | string | no | length 1..1024 | If the bucket is versioning enabled, you can specify the object version. |

### SearchedFace

- Kind: structure
- Provides face metadata such as FaceId, BoundingBox, Confidence of the input face used for search.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FaceId` | string | no | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | Unique identifier assigned to the face. |

### SearchedFaceDetails

- Kind: structure
- Contains data regarding the input face used for a search.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FaceDetail` | [FaceDetail](shapes-2.md#facedetail) | no |  |  |

### SearchedUser

- Kind: structure
- Contains metadata about a User searched for within a collection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserId` | string | no | length 1..128; pattern `^[a-zA-Z0-9_.\-:]+$` | A provided ID for the UserID. Unique within the collection. |

### SegmentDetection

- Kind: structure
- A technical cue or shot detection segment detected in a video. An array of `SegmentDetection` objects containing all segments detected in a stored video is returned by GetSegmentDetection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [SegmentType](shapes-2.md#segmenttype) | no |  | The type of the segment. Valid values are `TECHNICAL_CUE` and `SHOT`. |
| `StartTimestampMillis` | long | no | model default `0` | The start time of the detected segment in milliseconds from the start of the video. This value is rounded down. For example, if the actual timestamp is 100.6667 milliseconds, Amazon Rekognition Video returns a value of 100 millis. |
| `EndTimestampMillis` | long | no | model default `0` | The end time of the detected segment, in milliseconds, from the start of the video. This value is rounded down. |
| `DurationMillis` | long | no | range 0.. | The duration of the detected segment in milliseconds. |
| `StartTimecodeSMPTE` | string | no |  | The frame-accurate SMPTE timecode, from the start of a video, for the start of a detected segment. `StartTimecode` is in HH:MM:SS:fr format (and ;fr for drop frame-rates). |
| `EndTimecodeSMPTE` | string | no |  | The frame-accurate SMPTE timecode, from the start of a video, for the end of a detected segment. `EndTimecode` is in HH:MM:SS:fr format (and ;fr for drop frame-rates). |
| `DurationSMPTE` | string | no |  | The duration of the timecode for the detected segment in SMPTE format. |
| `TechnicalCueSegment` | [TechnicalCueSegment](shapes-2.md#technicalcuesegment) | no |  | If the segment is a technical cue, contains information about the technical cue. |
| `ShotSegment` | [ShotSegment](shapes-2.md#shotsegment) | no |  | If the segment is a shot detection, contains information about the shot detection. |
| `StartFrameNumber` | long | no | range 0.. | The frame number of the start of a video segment, using a frame index that starts with 0. |
| `EndFrameNumber` | long | no | range 0.. | The frame number at the end of a video segment, using a frame index that starts with 0. |
| `DurationFrames` | long | no | range 0.. | The duration of a video segment, expressed in frames. |

### SegmentType

- Kind: enum

| Value | Description |
|---|---|
| `TECHNICAL_CUE` |  |
| `SHOT` |  |

### SegmentTypeInfo

- Kind: structure
- Information about the type of a segment requested in a call to StartSegmentDetection. An array of `SegmentTypeInfo` objects is returned by the response from GetSegmentDetection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [SegmentType](shapes-2.md#segmenttype) | no |  | The type of a segment (technical cue or shot detection). |
| `ModelVersion` | string | no |  | The version of the model used to detect segments. |

### ServiceQuotaExceededException

- Kind: structure (error, client)
- The size of the collection exceeds the allowed limit. For more information, see Guidelines and quotas in Amazon Rekognition in the Amazon Rekognition Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `Code` | string | no |  |  |
| `Logref` | string | no |  | A universally unique identifier (UUID) for the request. |

### SessionMetadata

- Kind: structure
- Contains metadata about the client that streamed the video for a Face Liveness session.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SDKType` | string | yes | length 1..64 | The type of SDK that was used to stream the video for the Face Liveness session.<br>Note:<br>This value is self-reported by the client that streamed the session, and Amazon Rekognition doesn't verify it. Don't rely on it for authentication, authorization, or any other security decision. |

### SessionNotFoundException

- Kind: structure (error, client)
- Occurs when a given sessionId is not found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `Code` | string | no |  |  |
| `Logref` | string | no |  | A universally unique identifier (UUID) for the request. |

### ShotSegment

- Kind: structure
- Information about a shot detection segment detected in a video. For more information, see SegmentDetection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Index` | long | no | range 0.. | An Identifier for a shot detection segment detected in a video. |
| `Confidence` | float | no | range 50..100 | The confidence that Amazon Rekognition Video has in the accuracy of the detected segment. |

### Smile

- Kind: structure
- Indicates whether or not the face is smiling, and the confidence level in the determination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | boolean | no | model default `false` | Boolean value that indicates whether the face is smiling or not. |
| `Confidence` | float | no | range 0..100 | Level of confidence in the determination. |

### StartSegmentDetectionFilters

- Kind: structure
- Filters applied to the technical cue or shot detection segments. For more information, see StartSegmentDetection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TechnicalCueFilter` | [StartTechnicalCueDetectionFilter](shapes-2.md#starttechnicalcuedetectionfilter) | no |  | Filters that are specific to technical cues. |
| `ShotFilter` | [StartShotDetectionFilter](shapes-2.md#startshotdetectionfilter) | no |  | Filters that are specific to shot detections. |

### StartShotDetectionFilter

- Kind: structure
- Filters for the shot detection segments returned by `GetSegmentDetection`. For more information, see StartSegmentDetectionFilters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MinSegmentConfidence` | float | no | range 50..100 | Specifies the minimum confidence that Amazon Rekognition Video must have in order to return a detected segment. Confidence represents how certain Amazon Rekognition is that a segment is correctly identified. 0 is the lowest confidence. 100 is the highest confidence. Amazon Rekognition Video doesn't return any segments with a confidence level lower than this specified value.<br>If you don't specify `MinSegmentConfidence`, the `GetSegmentDetection` returns segments with confidence values greater than or equal to 50 percent. |

### StartTechnicalCueDetectionFilter

- Kind: structure
- Filters for the technical segments returned by GetSegmentDetection. For more information, see StartSegmentDetectionFilters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MinSegmentConfidence` | float | no | range 50..100 | Specifies the minimum confidence that Amazon Rekognition Video must have in order to return a detected segment. Confidence represents how certain Amazon Rekognition is that a segment is correctly identified. 0 is the lowest confidence. 100 is the highest confidence. Amazon Rekognition Video doesn't return any segments with a confidence level lower than this specified value.<br>If you don't specify `MinSegmentConfidence`, `GetSegmentDetection` returns segments with confidence values greater than or equal to 50 percent. |
| `BlackFrame` | [BlackFrame](shapes-1.md#blackframe) | no |  | A filter that allows you to control the black frame detection by specifying the black levels and pixel coverage of black pixels in a frame. Videos can come from multiple sources, formats, and time periods, with different standards and varying noise levels for black frames that need to be accounted for. |

### StartTextDetectionFilters

- Kind: structure
- Set of optional parameters that let you set the criteria text must meet to be included in your response. `WordFilter` looks at a word's height, width and minimum confidence. `RegionOfInterest` lets you set a specific region of the screen to look for text in.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WordFilter` | [DetectionFilter](shapes-1.md#detectionfilter) | no |  | Filters focusing on qualities of the text, such as confidence or size. |
| `RegionsOfInterest` | list<[RegionOfInterest](shapes-2.md#regionofinterest)> | no | length 0..10 | Filter focusing on a certain area of the frame. Uses a `BoundingBox` object to set the region of the screen. |

### StreamProcessingStartSelector

- Kind: structure
- This is a required parameter for label detection stream processors and should not be used to start a face search stream processor.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KVSStreamStartSelector` | [KinesisVideoStreamStartSelector](shapes-1.md#kinesisvideostreamstartselector) | no |  | Specifies the starting point in the stream to start processing. This can be done with a producer timestamp or a fragment number in a Kinesis stream. |

### StreamProcessingStopSelector

- Kind: structure
- Specifies when to stop processing the stream. You can specify a maximum amount of time to process the video.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxDurationInSeconds` | long | no | range 1..120 | Specifies the maximum amount of time in seconds that you want the stream to be processed. The largest amount of time is 2 minutes. The default is 10 seconds. |

### StreamProcessor

- Kind: structure
- An object that recognizes faces or labels in a streaming video. An Amazon Rekognition stream processor is created by a call to CreateStreamProcessor. The request parameters for `CreateStreamProcessor` describe the Kinesis video stream source for the streaming video, face recognition parameters, and where to stream the analysis resullts.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..128; pattern `^[a-zA-Z0-9_.\-]+$` | Name of the Amazon Rekognition stream processor. |
| `Status` | [StreamProcessorStatus](shapes-2.md#streamprocessorstatus) | no |  | Current status of the Amazon Rekognition stream processor. |

### StreamProcessorDataSharingPreference

- Kind: structure
- Allows you to opt in or opt out to share data with Rekognition to improve model performance. You can choose this option at the account level or on a per-stream basis. Note that if you opt out at the account level this setting is ignored on individual streams.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OptIn` | boolean | yes | model default `false` | If this option is set to true, you choose to share data with Rekognition to improve model performance. |

### StreamProcessorInput

- Kind: structure
- Information about the source streaming video.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KinesisVideoStream` | [KinesisVideoStream](shapes-1.md#kinesisvideostream) | no |  | The Kinesis video stream input stream for the source streaming video. |

### StreamProcessorNotificationChannel

- Kind: structure
- The Amazon Simple Notification Service topic to which Amazon Rekognition publishes the object detection results and completion status of a video analysis operation.<br>Amazon Rekognition publishes a notification the first time an object of interest or a person is detected in the video stream. For example, if Amazon Rekognition detects a person at second 2, a pet at second 4, and a person again at second 5, Amazon Rekognition sends 2 object class detected notifications, one for a person at second 2 and one for a pet at second 4.<br>Amazon Rekognition also publishes an an end-of-session notification with a summary when the stream processing session is complete.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SNSTopicArn` | string | yes | pattern `^(^arn:aws:sns:.*:\w{12}:.+$)$` | The Amazon Resource Number (ARN) of the Amazon Amazon Simple Notification Service topic to which Amazon Rekognition posts the completion status. |

### StreamProcessorOutput

- Kind: structure
- Information about the Amazon Kinesis Data Streams stream to which a Amazon Rekognition Video stream processor streams the results of a video analysis. For more information, see CreateStreamProcessor in the Amazon Rekognition Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KinesisDataStream` | [KinesisDataStream](shapes-1.md#kinesisdatastream) | no |  | The Amazon Kinesis Data Streams stream to which the Amazon Rekognition stream processor streams the analysis results. |
| `S3Destination` | [S3Destination](shapes-2.md#s3destination) | no |  | The Amazon S3 bucket location to which Amazon Rekognition publishes the detailed inference results of a video analysis operation. |

### StreamProcessorParameterToDelete

- Kind: enum

| Value | Description |
|---|---|
| `ConnectedHomeMinConfidence` |  |
| `RegionsOfInterest` |  |

### StreamProcessorSettings

- Kind: structure
- Input parameters used in a streaming video analyzed by a Amazon Rekognition stream processor. You can use `FaceSearch` to recognize faces in a streaming video, or you can use `ConnectedHome` to detect labels.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FaceSearch` | [FaceSearchSettings](shapes-1.md#facesearchsettings) | no |  | Face search settings to use on a streaming video. |
| `ConnectedHome` | [ConnectedHomeSettings](shapes-1.md#connectedhomesettings) | no |  |  |

### StreamProcessorSettingsForUpdate

- Kind: structure
- The stream processor settings that you want to update. `ConnectedHome` settings can be updated to detect different labels with a different minimum confidence.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConnectedHomeForUpdate` | [ConnectedHomeSettingsForUpdate](shapes-1.md#connectedhomesettingsforupdate) | no |  | The label detection settings you want to use for your stream processor. |

### StreamProcessorStatus

- Kind: enum

| Value | Description |
|---|---|
| `STOPPED` |  |
| `STARTING` |  |
| `RUNNING` |  |
| `FAILED` |  |
| `STOPPING` |  |
| `UPDATING` |  |

### Summary

- Kind: structure
- The S3 bucket that contains the training summary. The training summary includes aggregated evaluation metrics for the entire testing dataset and metrics for each individual label.<br>You get the training summary S3 bucket location by calling DescribeProjectVersions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Object` | [S3Object](shapes-2.md#s3object) | no |  |  |

### Sunglasses

- Kind: structure
- Indicates whether or not the face is wearing sunglasses, and the confidence level in the determination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | boolean | no | model default `false` | Boolean value that indicates whether the face is wearing sunglasses or not. |
| `Confidence` | float | no | range 0..100 | Level of confidence in the determination. |

### TechnicalCueSegment

- Kind: structure
- Information about a technical cue segment. For more information, see SegmentDetection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [TechnicalCueType](shapes-2.md#technicalcuetype) | no |  | The type of the technical cue. |
| `Confidence` | float | no | range 50..100 | The confidence that Amazon Rekognition Video has in the accuracy of the detected segment. |

### TechnicalCueType

- Kind: enum

| Value | Description |
|---|---|
| `ColorBars` |  |
| `EndCredits` |  |
| `BlackFrames` |  |
| `OpeningCredits` |  |
| `StudioLogo` |  |
| `Slate` |  |
| `Content` |  |

### TestingData

- Kind: structure
- The dataset used for testing. Optionally, if `AutoCreate` is set, Amazon Rekognition uses the training dataset to create a test dataset with a temporary split of the training dataset.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Assets` | list<[Asset](shapes-2.md#asset)> | no |  | The assets used for testing. |
| `AutoCreate` | boolean | no | model default `false` | If specified, Rekognition splits training dataset to create a test dataset for the training job. |

### TestingDataResult

- Kind: structure
- Sagemaker Groundtruth format manifest files for the input, output and validation datasets that are used and created during testing.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Input` | [TestingData](shapes-2.md#testingdata) | no |  | The testing dataset that was supplied for training. |
| `Output` | [TestingData](shapes-2.md#testingdata) | no |  | The subset of the dataset that was actually tested. Some images (assets) might not be tested due to file formatting and other issues. |
| `Validation` | [ValidationData](shapes-2.md#validationdata) | no |  | The location of the data validation manifest. The data validation manifest is created for the test dataset during model training. |

### TextDetection

- Kind: structure
- Information about a word or line of text detected by DetectText.<br>The `DetectedText` field contains the text that Amazon Rekognition detected in the image.<br>Every word and line has an identifier (`Id`). Each word belongs to a line and has a parent identifier (`ParentId`) that identifies the line of text in which the word appears. The word `Id` is also an index for the word within a line of words.<br>For more information, see Detecting text in the Amazon Rekognition Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DetectedText` | string | no |  | The word or line of text recognized by Amazon Rekognition. |
| `Type` | [TextTypes](shapes-2.md#texttypes) | no |  | The type of text that was detected. |
| `Id` | integer | no | range 0.. | The identifier for the detected text. The identifier is only unique for a single call to `DetectText`. |
| `ParentId` | integer | no | range 0.. | The Parent identifier for the detected text identified by the value of `ID`. If the type of detected text is `LINE`, the value of `ParentId` is `Null`. |
| `Confidence` | float | no | range 0..100 | The confidence that Amazon Rekognition has in the accuracy of the detected text and the accuracy of the geometry points around the detected text. |
| `Geometry` | [Geometry](shapes-1.md#geometry) | no |  | The location of the detected text on the image. Includes an axis aligned coarse bounding box surrounding the text and a finer grain polygon for more accurate spatial information. |

### TextDetectionResult

- Kind: structure
- Information about text detected in a video. Incudes the detected text, the time in milliseconds from the start of the video that the text was detected, and where it was detected on the screen.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Timestamp` | long | no | model default `0` | The time, in milliseconds from the start of the video, that the text was detected. Note that `Timestamp` is not guaranteed to be accurate to the individual frame where the text first appears. |
| `TextDetection` | [TextDetection](shapes-2.md#textdetection) | no |  | Details about text detected in a video. |

### TextTypes

- Kind: enum

| Value | Description |
|---|---|
| `LINE` |  |
| `WORD` |  |

### ThrottlingException

- Kind: structure (error, server)
- Amazon Rekognition is temporarily unable to process the request. Try your call again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `Code` | string | no |  |  |
| `Logref` | string | no |  | A universally unique identifier (UUID) for the request. |

### TrainingData

- Kind: structure
- The dataset used for training.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Assets` | list<[Asset](shapes-2.md#asset)> | no |  | A manifest file that contains references to the training images and ground-truth annotations. |

### TrainingDataResult

- Kind: structure
- The data validation manifest created for the training dataset during model training.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Input` | [TrainingData](shapes-2.md#trainingdata) | no |  | The training data that you supplied. |
| `Output` | [TrainingData](shapes-2.md#trainingdata) | no |  | Reference to images (assets) that were actually used during training with trained model predictions. |
| `Validation` | [ValidationData](shapes-2.md#validationdata) | no |  | A manifest that you supplied for training, with validation results for each line. |

### UnindexedFace

- Kind: structure
- A face that IndexFaces detected, but didn't index. Use the `Reasons` response attribute to determine why a face wasn't indexed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Reasons` | list<[Reason](shapes-1.md#reason)> | no |  | An array of reasons that specify why a face wasn't indexed.<br>- EXTREME_POSE - The face is at a pose that can't be detected. For example, the head is turned too far away from the camera.<br>- EXCEEDS_MAX_FACES - The number of faces detected is already higher than that specified by the `MaxFaces` input parameter for `IndexFaces`.<br>- LOW_BRIGHTNESS - The image is too dark.<br>- LOW_SHARPNESS - The image is too blurry.<br>- LOW_CONFIDENCE - The face was detected with a low confidence.<br>- SMALL_BOUNDING_BOX - The bounding box around the face is too small. |
| `FaceDetail` | [FaceDetail](shapes-2.md#facedetail) | no |  | The structure that contains attributes of a face that `IndexFaces`detected, but didn't index. |

### UnsearchedFace

- Kind: structure
- Face details inferred from the image but not used for search. The response attribute contains reasons for why a face wasn't used for Search.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FaceDetails` | [FaceDetail](shapes-2.md#facedetail) | no |  |  |
| `Reasons` | list<[UnsearchedFaceReason](shapes-2.md#unsearchedfacereason)> | no |  | Reasons why a face wasn't used for Search. |

### UnsearchedFaceReason

- Kind: enum

| Value | Description |
|---|---|
| `FACE_NOT_LARGEST` |  |
| `EXCEEDS_MAX_FACES` |  |
| `EXTREME_POSE` |  |
| `LOW_BRIGHTNESS` |  |
| `LOW_SHARPNESS` |  |
| `LOW_CONFIDENCE` |  |
| `SMALL_BOUNDING_BOX` |  |
| `LOW_FACE_QUALITY` |  |

### UnsuccessfulFaceAssociation

- Kind: structure
- Contains metadata like FaceId, UserID, and Reasons, for a face that was unsuccessfully associated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FaceId` | string | no | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | A unique identifier assigned to the face. |
| `UserId` | string | no | length 1..128; pattern `^[a-zA-Z0-9_.\-:]+$` | A provided ID for the UserID. Unique within the collection. |
| `Confidence` | float | no | range 0..100 | Match confidence with the UserID, provides information regarding if a face association was unsuccessful because it didn't meet UserMatchThreshold. |
| `Reasons` | list<[UnsuccessfulFaceAssociationReason](shapes-2.md#unsuccessfulfaceassociationreason)> | no |  | The reason why the association was unsuccessful. |

### UnsuccessfulFaceAssociationReason

- Kind: enum

| Value | Description |
|---|---|
| `FACE_NOT_FOUND` |  |
| `ASSOCIATED_TO_A_DIFFERENT_USER` |  |
| `LOW_MATCH_CONFIDENCE` |  |

### UnsuccessfulFaceDeletion

- Kind: structure
- Contains metadata like FaceId, UserID, and Reasons, for a face that was unsuccessfully deleted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FaceId` | string | no | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | A unique identifier assigned to the face. |
| `UserId` | string | no | length 1..128; pattern `^[a-zA-Z0-9_.\-:]+$` | A provided ID for the UserID. Unique within the collection. |
| `Reasons` | list<[UnsuccessfulFaceDeletionReason](shapes-2.md#unsuccessfulfacedeletionreason)> | no |  | The reason why the deletion was unsuccessful. |

### UnsuccessfulFaceDeletionReason

- Kind: enum

| Value | Description |
|---|---|
| `ASSOCIATED_TO_AN_EXISTING_USER` |  |
| `FACE_NOT_FOUND` |  |

### UnsuccessfulFaceDisassociation

- Kind: structure
- Contains metadata like FaceId, UserID, and Reasons, for a face that was unsuccessfully disassociated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FaceId` | string | no | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | A unique identifier assigned to the face. |
| `UserId` | string | no | length 1..128; pattern `^[a-zA-Z0-9_.\-:]+$` | A provided ID for the UserID. Unique within the collection. |
| `Reasons` | list<[UnsuccessfulFaceDisassociationReason](shapes-2.md#unsuccessfulfacedisassociationreason)> | no |  | The reason why the deletion was unsuccessful. |

### UnsuccessfulFaceDisassociationReason

- Kind: enum

| Value | Description |
|---|---|
| `FACE_NOT_FOUND` |  |
| `ASSOCIATED_TO_A_DIFFERENT_USER` |  |

### User

- Kind: structure
- Metadata of the user stored in a collection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserId` | string | no | length 1..128; pattern `^[a-zA-Z0-9_.\-:]+$` | A provided ID for the User. Unique within the collection. |
| `UserStatus` | [UserStatus](shapes-2.md#userstatus) | no |  | Communicates if the UserID has been updated with latest set of faces to be associated with the UserID. |

### UserMatch

- Kind: structure
- Provides UserID metadata along with the confidence in the match of this UserID with the input face.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Similarity` | float | no | range 0..100 | Describes the UserID metadata. |
| `User` | [MatchedUser](shapes-2.md#matcheduser) | no |  | Confidence in the match of this UserID with the input face. |

### UserStatus

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `UPDATING` |  |
| `CREATING` |  |
| `CREATED` |  |

### ValidationData

- Kind: structure
- Contains the Amazon S3 bucket location of the validation data for a model training job.<br>The validation data includes error information for individual JSON Lines in the dataset. For more information, see Debugging a Failed Model Training in the Amazon Rekognition Custom Labels Developer Guide.<br>You get the `ValidationData` object for the training dataset (TrainingDataResult) and the test dataset (TestingDataResult) by calling DescribeProjectVersions.<br>The assets array contains a single Asset object. The GroundTruthManifest field of the Asset object contains the S3 bucket location of the validation data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Assets` | list<[Asset](shapes-2.md#asset)> | no |  | The assets that comprise the validation data. |

### Versions

- Kind: structure
- Object specifying the acceptable range of challenge versions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Minimum` | string | no | length 5..11; pattern `^(0\|[1-9]\d{0,2})\.(0\|[1-9]\d{0,2})\.(0\|[1-9]\d{0,2})$` | The desired minimum version for the challenge. |
| `Maximum` | string | no | length 5..11; pattern `^(0\|[1-9]\d{0,2})\.(0\|[1-9]\d{0,2})\.(0\|[1-9]\d{0,2})$` | The desired maximum version for the challenge. |

### Video

- Kind: structure
- Video file stored in an Amazon S3 bucket. Amazon Rekognition video start operations such as StartLabelDetection use `Video` to specify a video for analysis. The supported file formats are .mp4, .mov and .avi.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Object` | [S3Object](shapes-2.md#s3object) | no |  | The Amazon S3 bucket name and file name for the video. |

### VideoColorRange

- Kind: enum

| Value | Description |
|---|---|
| `FULL` |  |
| `LIMITED` |  |

### VideoJobStatus

- Kind: enum

| Value | Description |
|---|---|
| `IN_PROGRESS` |  |
| `SUCCEEDED` |  |
| `FAILED` |  |

### VideoMetadata

- Kind: structure
- Information about a video that Amazon Rekognition analyzed. `Videometadata` is returned in every page of paginated responses from a Amazon Rekognition video operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Codec` | string | no |  | Type of compression used in the analyzed video. |
| `DurationMillis` | long | no | range 0.. | Length of the video in milliseconds. |
| `Format` | string | no |  | Format of the analyzed video. Possible values are MP4, MOV and AVI. |
| `FrameRate` | float | no |  | Number of frames per second in the video. |
| `FrameHeight` | long | no | range 0.. | Vertical pixel dimension of the video. |
| `FrameWidth` | long | no | range 0.. | Horizontal pixel dimension of the video. |
| `ColorRange` | [VideoColorRange](shapes-2.md#videocolorrange) | no |  | A description of the range of luminance values in a video, either LIMITED (16 to 235) or FULL (0 to 255). |

### VideoTooLargeException

- Kind: structure (error, client)
- The file size or duration of the supplied media is too large. The maximum file size is 10GB. The maximum duration is 6 hours.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `Code` | string | no |  |  |
| `Logref` | string | no |  | A universally unique identifier (UUID) for the request. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/rekognition/service/2016-06-27/rekognition-2016-06-27.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
