---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/rekognition/service/2016-06-27/rekognition-2016-06-27.json
---

# Amazon Rekognition operations (rekognition) (part 2/3)

## Signature / Usage

Operations of `rekognition` (sdkId `Rekognition`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `GetPersonTracking`

- Note:<br>End of support notice: On October 31, 2025, AWS will discontinue support for Amazon Rekognition People Pathing. After October 31, 2025, you will no longer be able to use the Rekognition People Pathing capability. For more information, visit this [blog post](https://aws.amazon.com/blogs/machine-learning/transitioning-from-amazon-rekognition-people-pathing-exploring-other-alternatives/).<br>Gets the path tracking results of a Amazon Rekognition Video analysis started by StartPersonTracking.<br>The person path tracking operation is started by a call to `StartPersonTracking` which returns a job identifier (`JobId`). When the operation finishes, Amazon Rekognition Video publishes a completion status to the Amazon Simple Notification Service topic registered in the initial call to `StartPersonTracking`.<br>To get the results of the person path tracking operation, first check that the status value published to the Amazon SNS topic is `SUCCEEDED`. If so, call GetPersonTracking and pass the job identifier (`JobId`) from the initial call to `StartPersonTracking`.<br>`GetPersonTracking` returns an array, `Persons`, of tracked persons and the time(s) their paths were tracked in the video.<br>Note:<br>`GetPersonTracking` only returns the default facial attributes (`BoundingBox`, `Confidence`, `Landmarks`, `Pose`, and `Quality`). The other facial attributes listed in the `Face` object of the following response syntax are not returned.<br>For more information, see FaceDetail in the Amazon Rekognition Developer Guide.<br>By default, the array is sorted by the time(s) a person's path is tracked in the video. You can sort by tracked persons by specifying `INDEX` for the `SortBy` input parameter.<br>Use the `MaxResults` parameter to limit the number of items returned. If there are more results than specified in `MaxResults`, the value of `NextToken` in the operation response contains a pagination token for getting the next set of results. To get the next page of results, call `GetPersonTracking` and populate the `NextToken` request parameter with the token value returned from the previous call to `GetPersonTracking`.
- HTTP: `POST /` with `X-Amz-Target: RekognitionService.GetPersonTracking`
- CLI: `aws rekognition get-person-tracking`
- boto3: `get_person_tracking` (client `rekognition`)
- IAM actions: `rekognition:GetPersonTracking`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`GetPersonTrackingRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | The identifier for a job that tracks persons in a video. You get the `JobId` from a call to `StartPersonTracking`. |
| `MaxResults` | integer | no | range 1.. | Maximum number of results to return per paginated call. The largest value you can specify is 1000. If you specify a value greater than 1000, a maximum of 1000 results is returned. The default value is 1000. |
| `NextToken` | string | no | length 0..255 | If the previous response was incomplete (because there are more persons to retrieve), Amazon Rekognition Video returns a pagination token in the response. You can use this pagination token to retrieve the next set of persons. |
| `SortBy` | [PersonTrackingSortBy](shapes-1.md#persontrackingsortby) | no |  | Sort to use for elements in the `Persons` array. Use `TIMESTAMP` to sort array elements by the time persons are detected. Use `INDEX` to sort by the tracked persons. If you sort by `INDEX`, the array elements for each person are sorted by detection confidence. The default sort is by `TIMESTAMP`. |

Response (`GetPersonTrackingResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `JobStatus` | [VideoJobStatus](shapes-2.md#videojobstatus) |  | The current status of the person tracking job. |
| `StatusMessage` | string |  | If the job fails, `StatusMessage` provides a descriptive error message. |
| `VideoMetadata` | [VideoMetadata](shapes-2.md#videometadata) |  | Information about a video that Amazon Rekognition Video analyzed. `Videometadata` is returned in every page of paginated responses from a Amazon Rekognition Video operation. |
| `NextToken` | string | length 0..255 | If the response is truncated, Amazon Rekognition Video returns this token that you can use in the subsequent request to retrieve the next set of persons. |
| `Persons` | list<[PersonDetection](shapes-2.md#persondetection)> |  | An array of the persons detected in the video and the time(s) their path was tracked throughout the video. An array element will exist for each time a person's path is tracked. |
| `JobId` | string | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | Job identifier for the person tracking operation for which you want to obtain results. The job identifer is returned by an initial call to StartPersonTracking. |
| `Video` | [Video](shapes-2.md#video) |  |  |
| `JobTag` | string | length 1..1024; pattern `^[a-zA-Z0-9_.\-:+=\/]+$` | A job identifier specified in the call to StartCelebrityRecognition and returned in the job completion notification sent to your Amazon Simple Notification Service topic. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidPaginationTokenException`](shapes-1.md#invalidpaginationtokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `GetSegmentDetection`

- Gets the segment detection results of a Amazon Rekognition Video analysis started by StartSegmentDetection.<br>Segment detection with Amazon Rekognition Video is an asynchronous operation. You start segment detection by calling StartSegmentDetection which returns a job identifier (`JobId`). When the segment detection operation finishes, Amazon Rekognition publishes a completion status to the Amazon Simple Notification Service topic registered in the initial call to `StartSegmentDetection`. To get the results of the segment detection operation, first check that the status value published to the Amazon SNS topic is `SUCCEEDED`. if so, call `GetSegmentDetection` and pass the job identifier (`JobId`) from the initial call of `StartSegmentDetection`.<br>`GetSegmentDetection` returns detected segments in an array (`Segments`) of SegmentDetection objects. `Segments` is sorted by the segment types specified in the `SegmentTypes` input parameter of `StartSegmentDetection`. Each element of the array includes the detected segment, the precentage confidence in the acuracy of the detected segment, the type of the segment, and the frame in which the segment was detected.<br>Use `SelectedSegmentTypes` to find out the type of segment detection requested in the call to `StartSegmentDetection`.<br>Use the `MaxResults` parameter to limit the number of segment detections returned. If there are more results than specified in `MaxResults`, the value of `NextToken` in the operation response contains a pagination token for getting the next set of results. To get the next page of results, call `GetSegmentDetection` and populate the `NextToken` request parameter with the token value returned from the previous call to `GetSegmentDetection`.<br>For more information, see Detecting video segments in stored video in the Amazon Rekognition Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: RekognitionService.GetSegmentDetection`
- CLI: `aws rekognition get-segment-detection`
- boto3: `get_segment_detection` (client `rekognition`)
- IAM actions: `rekognition:GetSegmentDetection`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`GetSegmentDetectionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | Job identifier for the text detection operation for which you want results returned. You get the job identifer from an initial call to `StartSegmentDetection`. |
| `MaxResults` | integer | no | range 1.. | Maximum number of results to return per paginated call. The largest value you can specify is 1000. |
| `NextToken` | string | no | length 0..255 | If the response is truncated, Amazon Rekognition Video returns this token that you can use in the subsequent request to retrieve the next set of text. |

Response (`GetSegmentDetectionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `JobStatus` | [VideoJobStatus](shapes-2.md#videojobstatus) |  | Current status of the segment detection job. |
| `StatusMessage` | string |  | If the job fails, `StatusMessage` provides a descriptive error message. |
| `VideoMetadata` | list<[VideoMetadata](shapes-2.md#videometadata)> |  | Currently, Amazon Rekognition Video returns a single object in the `VideoMetadata` array. The object contains information about the video stream in the input file that Amazon Rekognition Video chose to analyze. The `VideoMetadata` object includes the video codec, video format and other information. Video metadata is returned in each page of information returned by `GetSegmentDetection`. |
| `AudioMetadata` | list<[AudioMetadata](shapes-1.md#audiometadata)> |  | An array of objects. There can be multiple audio streams. Each `AudioMetadata` object contains metadata for a single audio stream. Audio information in an `AudioMetadata` objects includes the audio codec, the number of audio channels, the duration of the audio stream, and the sample rate. Audio metadata is returned in each page of information returned by `GetSegmentDetection`. |
| `NextToken` | string | length 0..255 | If the previous response was incomplete (because there are more labels to retrieve), Amazon Rekognition Video returns a pagination token in the response. You can use this pagination token to retrieve the next set of text. |
| `Segments` | list<[SegmentDetection](shapes-2.md#segmentdetection)> |  | An array of segments detected in a video. The array is sorted by the segment types (TECHNICAL_CUE or SHOT) specified in the `SegmentTypes` input parameter of `StartSegmentDetection`. Within each segment type the array is sorted by timestamp values. |
| `SelectedSegmentTypes` | list<[SegmentTypeInfo](shapes-2.md#segmenttypeinfo)> |  | An array containing the segment types requested in the call to `StartSegmentDetection`. |
| `JobId` | string | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | Job identifier for the segment detection operation for which you want to obtain results. The job identifer is returned by an initial call to StartSegmentDetection. |
| `Video` | [Video](shapes-2.md#video) |  |  |
| `JobTag` | string | length 1..1024; pattern `^[a-zA-Z0-9_.\-:+=\/]+$` | A job identifier specified in the call to StartSegmentDetection and returned in the job completion notification sent to your Amazon Simple Notification Service topic. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidPaginationTokenException`](shapes-1.md#invalidpaginationtokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `GetTextDetection`

- Gets the text detection results of a Amazon Rekognition Video analysis started by StartTextDetection.<br>Text detection with Amazon Rekognition Video is an asynchronous operation. You start text detection by calling StartTextDetection which returns a job identifier (`JobId`) When the text detection operation finishes, Amazon Rekognition publishes a completion status to the Amazon Simple Notification Service topic registered in the initial call to `StartTextDetection`. To get the results of the text detection operation, first check that the status value published to the Amazon SNS topic is `SUCCEEDED`. if so, call `GetTextDetection` and pass the job identifier (`JobId`) from the initial call of `StartLabelDetection`.<br>`GetTextDetection` returns an array of detected text (`TextDetections`) sorted by the time the text was detected, up to 100 words per frame of video.<br>Each element of the array includes the detected text, the precentage confidence in the acuracy of the detected text, the time the text was detected, bounding box information for where the text was located, and unique identifiers for words and their lines.<br>Use MaxResults parameter to limit the number of text detections returned. If there are more results than specified in `MaxResults`, the value of `NextToken` in the operation response contains a pagination token for getting the next set of results. To get the next page of results, call `GetTextDetection` and populate the `NextToken` request parameter with the token value returned from the previous call to `GetTextDetection`.
- HTTP: `POST /` with `X-Amz-Target: RekognitionService.GetTextDetection`
- CLI: `aws rekognition get-text-detection`
- boto3: `get_text_detection` (client `rekognition`)
- IAM actions: `rekognition:GetTextDetection`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`GetTextDetectionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | Job identifier for the text detection operation for which you want results returned. You get the job identifer from an initial call to `StartTextDetection`. |
| `MaxResults` | integer | no | range 1.. | Maximum number of results to return per paginated call. The largest value you can specify is 1000. |
| `NextToken` | string | no | length 0..255 | If the previous response was incomplete (because there are more labels to retrieve), Amazon Rekognition Video returns a pagination token in the response. You can use this pagination token to retrieve the next set of text. |

Response (`GetTextDetectionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `JobStatus` | [VideoJobStatus](shapes-2.md#videojobstatus) |  | Current status of the text detection job. |
| `StatusMessage` | string |  | If the job fails, `StatusMessage` provides a descriptive error message. |
| `VideoMetadata` | [VideoMetadata](shapes-2.md#videometadata) |  |  |
| `TextDetections` | list<[TextDetectionResult](shapes-2.md#textdetectionresult)> |  | An array of text detected in the video. Each element contains the detected text, the time in milliseconds from the start of the video that the text was detected, and where it was detected on the screen. |
| `NextToken` | string | length 0..255 | If the response is truncated, Amazon Rekognition Video returns this token that you can use in the subsequent request to retrieve the next set of text. |
| `TextModelVersion` | string |  | Version number of the text detection model that was used to detect text. |
| `JobId` | string | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | Job identifier for the text detection operation for which you want to obtain results. The job identifer is returned by an initial call to StartTextDetection. |
| `Video` | [Video](shapes-2.md#video) |  |  |
| `JobTag` | string | length 1..1024; pattern `^[a-zA-Z0-9_.\-:+=\/]+$` | A job identifier specified in the call to StartTextDetection and returned in the job completion notification sent to your Amazon Simple Notification Service topic. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidPaginationTokenException`](shapes-1.md#invalidpaginationtokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `IndexFaces`

- Detects faces in the input image and adds them to the specified collection.<br>Amazon Rekognition doesn't save the actual faces that are detected. Instead, the underlying detection algorithm first detects the faces in the input image. For each face, the algorithm extracts facial features into a feature vector, and stores it in the backend database. Amazon Rekognition uses feature vectors when it performs face match and search operations using the SearchFaces and SearchFacesByImage operations.<br>For more information, see Adding faces to a collection in the Amazon Rekognition Developer Guide.<br>To get the number of faces in a collection, call DescribeCollection.<br>If you're using version 1.0 of the face detection model, `IndexFaces` indexes the 15 largest faces in the input image. Later versions of the face detection model index the 100 largest faces in the input image.<br>If you're using version 4 or later of the face model, image orientation information is not returned in the `OrientationCorrection` field.<br>To determine which version of the model you're using, call DescribeCollection and supply the collection ID. You can also get the model version from the value of `FaceModelVersion` in the response from `IndexFaces`<br>For more information, see Model Versioning in the Amazon Rekognition Developer Guide.<br>If you provide the optional `ExternalImageId` for the input image you provided, Amazon Rekognition associates this ID with all faces that it detects. When you call the ListFaces operation, the response returns the external ID. You can use this external image ID to create a client-side index to associate the faces with each image. You can then use the index to find all faces in an image.<br>You can specify the maximum number of faces to index with the `MaxFaces` input parameter. This is useful when you want to index the largest faces in an image and don't want to index smaller faces, such as those belonging to people standing in the background.<br>The `QualityFilter` input parameter allows you to filter out detected faces that don’t meet a required quality bar. The quality bar is based on a variety of common use cases. By default, `IndexFaces` chooses the quality bar that's used to filter faces. You can also explicitly choose the quality bar. Use `QualityFilter`, to set the quality bar by specifying `LOW`, `MEDIUM`, or `HIGH`. If you do not want to filter detected faces, specify `NONE`.<br>Note:<br>To use quality filtering, you need a collection associated with version 3 of the face model or higher. To get the version of the face model associated with a collection, call DescribeCollection.<br>Information about faces detected in an image, but not indexed, is returned in an array of UnindexedFace objects, `UnindexedFaces`. Faces aren't indexed for reasons such as:<br>- The number of faces detected exceeds the value of the `MaxFaces` request parameter.<br>- The face is too small compared to the image dimensions.<br>- The face is too blurry.<br>- The image is too dark.<br>- The face has an extreme pose.<br>- The face doesn’t have enough detail to be suitable for face search.<br>In response, the `IndexFaces` operation returns an array of metadata for all detected faces, `FaceRecords`. This includes:<br>- The bounding box, `BoundingBox`, of the detected face.<br>- A confidence value, `Confidence`, which indicates the confidence that the bounding box contains a face.<br>- A face ID, `FaceId`, assigned by the service for each face that's detected and stored.<br>- An image ID, `ImageId`, assigned by the service for the input image.<br>If you request `ALL` or specific facial attributes (e.g., `FACE_OCCLUDED`) by using the detectionAttributes parameter, Amazon Rekognition returns detailed facial attributes, such as facial landmarks (for example, location of eye and mouth), facial occlusion, and other facial attributes.<br>If you provide the same image, specify the same collection, and use the same external ID in the `IndexFaces` operation, Amazon Rekognition doesn't save duplicate face metadata.<br>The input image is passed either as base64-encoded image bytes, or as a reference to an image in an Amazon S3 bucket. If you use the AWS CLI to call Amazon Rekognition operations, passing image bytes isn't supported. The image must be formatted as a PNG or JPEG file.<br>This operation requires permissions to perform the `rekognition:IndexFaces` action.
- HTTP: `POST /` with `X-Amz-Target: RekognitionService.IndexFaces`
- CLI: `aws rekognition index-faces`
- boto3: `index_faces` (client `rekognition`)
- IAM actions: `rekognition:IndexFaces`

Request (`IndexFacesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CollectionId` | string | yes | length 1..255; pattern `^[a-zA-Z0-9_.\-]+$` | The ID of an existing collection to which you want to add the faces that are detected in the input images. |
| `Image` | [Image](shapes-2.md#image) | yes |  | The input image as base64-encoded bytes or an S3 object. If you use the AWS CLI to call Amazon Rekognition operations, passing base64-encoded image bytes isn't supported.<br>If you are using an AWS SDK to call Amazon Rekognition, you might not need to base64-encode image bytes passed using the `Bytes` field. For more information, see Images in the Amazon Rekognition developer guide. |
| `ExternalImageId` | string | no | length 1..255; pattern `^[a-zA-Z0-9_.\-:]+$` | The ID you want to assign to all the faces detected in the image. |
| `DetectionAttributes` | list<[Attribute](shapes-1.md#attribute)> | no |  | An array of facial attributes you want to be returned. A `DEFAULT` subset of facial attributes - `BoundingBox`, `Confidence`, `Pose`, `Quality`, and `Landmarks` - will always be returned. You can request for specific facial attributes (in addition to the default list) - by using `["DEFAULT", "FACE_OCCLUDED"]` or just `["FACE_OCCLUDED"]`. You can request for all facial attributes by using `["ALL"]`. Requesting more attributes may increase response time.<br>If you provide both, `["ALL", "DEFAULT"]`, the service uses a logical AND operator to determine which attributes to return (in this case, all attributes). |
| `MaxFaces` | integer | no | range 1.. | The maximum number of faces to index. The value of `MaxFaces` must be greater than or equal to 1. `IndexFaces` returns no more than 100 detected faces in an image, even if you specify a larger value for `MaxFaces`.<br>If `IndexFaces` detects more faces than the value of `MaxFaces`, the faces with the lowest quality are filtered out first. If there are still more faces than the value of `MaxFaces`, the faces with the smallest bounding boxes are filtered out (up to the number that's needed to satisfy the value of `MaxFaces`). Information about the unindexed faces is available in the `UnindexedFaces` array.<br>The faces that are returned by `IndexFaces` are sorted by the largest face bounding box size to the smallest size, in descending order.<br>`MaxFaces` can be used with a collection associated with any version of the face model. |
| `QualityFilter` | [QualityFilter](shapes-1.md#qualityfilter) | no |  | A filter that specifies a quality bar for how much filtering is done to identify faces. Filtered faces aren't indexed. If you specify `AUTO`, Amazon Rekognition chooses the quality bar. If you specify `LOW`, `MEDIUM`, or `HIGH`, filtering removes all faces that don’t meet the chosen quality bar. The default value is `AUTO`. The quality bar is based on a variety of common use cases. Low-quality detections can occur for a number of reasons. Some examples are an object that's misidentified as a face, a face that's too blurry, or a face with a pose that's too extreme to use. If you specify `NONE`, no filtering is performed.<br>To use quality filtering, the collection you are using must be associated with version 3 of the face model or higher. |

Response (`IndexFacesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FaceRecords` | list<[FaceRecord](shapes-2.md#facerecord)> |  | An array of faces detected and added to the collection. For more information, see Searching Faces in a Collection in the Amazon Rekognition Developer Guide. |
| `OrientationCorrection` | [OrientationCorrection](shapes-1.md#orientationcorrection) |  | If your collection is associated with a face detection model that's later than version 3.0, the value of `OrientationCorrection` is always null and no orientation information is returned.<br>If your collection is associated with a face detection model that's version 3.0 or earlier, the following applies:<br>- If the input image is in .jpeg format, it might contain exchangeable image file format (Exif) metadata that includes the image's orientation. Amazon Rekognition uses this orientation information to perform image correction - the bounding box coordinates are translated to represent object locations after the orientation information in the Exif metadata is used to correct the image orientation. Images in .png format don't contain Exif metadata. The value of `OrientationCorrection` is null.<br>- If the image doesn't contain orientation information in its Exif metadata, Amazon Rekognition returns an estimated orientation (ROTATE_0, ROTATE_90, ROTATE_180, ROTATE_270). Amazon Rekognition doesn’t perform image correction for images. The bounding box coordinates aren't translated and represent the object locations before the image is rotated.<br>Bounding box information is returned in the `FaceRecords` array. You can get the version of the face detection model by calling DescribeCollection. |
| `FaceModelVersion` | string |  | The version number of the face detection model that's associated with the input collection (`CollectionId`). |
| `UnindexedFaces` | list<[UnindexedFace](shapes-2.md#unindexedface)> |  | An array of faces that were detected in the image but weren't indexed. They weren't indexed because the quality filter identified them as low quality, or the `MaxFaces` request parameter filtered them out. To use the quality filter, you specify the `QualityFilter` request parameter. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ImageTooLargeException`](shapes-1.md#imagetoolargeexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidImageFormatException`](shapes-1.md#invalidimageformatexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidS3ObjectException`](shapes-1.md#invalids3objectexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

Example from the model (`smithy.api#examples` of `IndexFaces`, lines 7456-7591 of the model file, verbatim): To add a face to a collection

```json
          {
            "title": "To add a face to a collection",
            "documentation": "This operation detects faces in an image and adds them to the specified Rekognition collection.",
            "input": {
              "CollectionId": "myphotos",
              "Image": {
                "S3Object": {
                  "Bucket": "mybucket",
                  "Name": "myphoto"
                }
              },
              "ExternalImageId": "myphotoid",
              "DetectionAttributes": []
            },
            "output": {
              "FaceRecords": [
                {
                  "FaceDetail": {
                    "BoundingBox": {
                      "Width": 0.25,
                      "Top": 0.4933333396911621,
                      "Left": 0.31888890266418457,
                      "Height": 0.33481481671333313
                    },
                    "Landmarks": [
                      {
                        "Y": 0.6248345971107483,
                        "X": 0.3976764678955078,
                        "Type": "eyeLeft"
                      },
                      {
                        "Y": 0.6317117214202881,
                        "X": 0.4810936450958252,
                        "Type": "eyeRight"
                      },
                      {
                        "Y": 0.7111940383911133,
                        "X": 0.41986238956451416,
                        "Type": "noseLeft"
                      },
                      {
                        "Y": 0.7497701048851013,
                        "X": 0.40525302290916443,
                        "Type": "mouthDown"
                      },
                      {
                        "Y": 0.7558549642562866,
                        "X": 0.4753248989582062,
                        "Type": "mouthUp"
                      }
                    ],
                    "Pose": {
                      "Yaw": -24.438663482666016,
                      "Roll": 4.707281112670898,
                      "Pitch": -9.713645935058594
                    },
                    "Quality": {
                      "Sharpness": 80,
                      "Brightness": 29.23358917236328
                    },
                    "Confidence": 99.9991226196289
                  },
                  "Face": {
                    "BoundingBox": {
                      "Width": 0.25,
                      "Top": 0.4933333396911621,
                      "Left": 0.31888890266418457,
                      "Height": 0.33481481671333313
                    },
                    "FaceId": "ff43d742-0c13-5d16-a3e8-03d3f58e980b",
                    "Confidence": 99.9991226196289,
                    "ImageId": "465f4e93-763e-51d0-b030-b9667a2d94b1"
                  }
                },
                {
                  "FaceDetail": {
                    "BoundingBox": {
                      "Width": 0.24444444477558136,
                      "Top": 0.15111111104488373,
                      "Left": 0.5144444704055786,
                      "Height": 0.32592591643333435
                    },
                    "Landmarks": [
                      {
                        "Y": 0.290842205286026,
                        "X": 0.6006892323493958,
                        "Type": "eyeLeft"
                      },
                      {
                        "Y": 0.29609042406082153,
                        "X": 0.6808141469955444,
                        "Type": "eyeRight"
                      },
                      {
                        "Y": 0.3522595763206482,
                        "X": 0.6395332217216492,
                        "Type": "noseLeft"
                      },
                      {
                        "Y": 0.38689887523651123,
                        "X": 0.5892083048820496,
                        "Type": "mouthDown"
                      },
                      {
                        "Y": 0.394125759601593,
                        "X": 0.674560010433197,
                        "Type": "mouthUp"
                      }
                    ],
                    "Pose": {
                      "Yaw": 6.716655254364014,
                      "Roll": 2.1029529571533203,
                      "Pitch": -4.683138370513916
                    },
                    "Quality": {
                      "Sharpness": 160,
                      "Brightness": 34.951698303222656
                    },
                    "Confidence": 99.99950408935547
                  },
                  "Face": {
                    "BoundingBox": {
                      "Width": 0.24444444477558136,
                      "Top": 0.15111111104488373,
                      "Left": 0.5144444704055786,
                      "Height": 0.32592591643333435
                    },
                    "FaceId": "8be04dba-4e58-520d-850e-9eae4af70eb2",
                    "Confidence": 99.99950408935547,
                    "ImageId": "465f4e93-763e-51d0-b030-b9667a2d94b1"
                  }
                }
              ],
              "OrientationCorrection": "ROTATE_0"
            }
          }
```

### `ListCollections`

- Returns list of collection IDs in your account. If the result is truncated, the response also provides a `NextToken` that you can use in the subsequent request to fetch the next set of collection IDs.<br>For an example, see Listing collections in the Amazon Rekognition Developer Guide.<br>This operation requires permissions to perform the `rekognition:ListCollections` action.
- HTTP: `POST /` with `X-Amz-Target: RekognitionService.ListCollections`
- CLI: `aws rekognition list-collections`
- boto3: `list_collections` (client `rekognition`)
- IAM actions: `rekognition:ListCollections`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `CollectionIds`, pageSize `MaxResults`

Request (`ListCollectionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 0..255 | Pagination token from the previous response. |
| `MaxResults` | integer | no | range 0..4096 | Maximum number of collection IDs to return. |

Response (`ListCollectionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CollectionIds` | list<string> |  | An array of collection IDs. |
| `NextToken` | string | length 0..255 | If the result is truncated, the response provides a `NextToken` that you can use in the subsequent request to fetch the next set of collection IDs. |
| `FaceModelVersions` | list<string> |  | Version numbers of the face detection models associated with the collections in the array `CollectionIds`. For example, the value of `FaceModelVersions[2]` is the version number for the face detection model used by the collection in `CollectionId[2]`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidPaginationTokenException`](shapes-1.md#invalidpaginationtokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

Example from the model (`smithy.api#examples` of `ListCollections`, lines 8490-8498 of the model file, verbatim): To list the collections

```json
          {
            "title": "To list the collections",
            "documentation": "This operation returns a list of Rekognition collections.",
            "output": {
              "CollectionIds": [
                "myphotos"
              ]
            }
          }
```

### `ListDatasetEntries`

- Note:<br>This operation applies only to Amazon Rekognition Custom Labels.<br>Lists the entries (images) within a dataset. An entry is a JSON Line that contains the information for a single image, including the image location, assigned labels, and object location bounding boxes. For more information, see [Creating a manifest file](https://docs.aws.amazon.com/rekognition/latest/customlabels-dg/md-manifest-files.html).<br>JSON Lines in the response include information about non-terminal errors found in the dataset. Non terminal errors are reported in `errors` lists within each JSON Line. The same information is reported in the training and testing validation result manifests that Amazon Rekognition Custom Labels creates during model training.<br>You can filter the response in variety of ways, such as choosing which labels to return and returning JSON Lines created after a specific date.<br>This operation requires permissions to perform the `rekognition:ListDatasetEntries` action.
- HTTP: `POST /` with `X-Amz-Target: RekognitionService.ListDatasetEntries`
- CLI: `aws rekognition list-dataset-entries`
- boto3: `list_dataset_entries` (client `rekognition`)
- IAM actions: `rekognition:ListDatasetEntries`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `DatasetEntries`, pageSize `MaxResults`

Request (`ListDatasetEntriesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatasetArn` | string | yes | length 20..2048; pattern `^(^arn:[a-z\d-]+:rekognition:[a-z\d-]+:\d{12}:project\/[a-zA-Z0-9_.\-]{1,255}\/dataset\/(train\|test)\/[0-9]+$)$` | The Amazon Resource Name (ARN) for the dataset that you want to use. |
| `ContainsLabels` | list<string> | no | length 1..10 | Specifies a label filter for the response. The response includes an entry only if one or more of the labels in `ContainsLabels` exist in the entry. |
| `Labeled` | boolean | no |  | Specify `true` to get only the JSON Lines where the image is labeled. Specify `false` to get only the JSON Lines where the image isn't labeled. If you don't specify `Labeled`, `ListDatasetEntries` returns JSON Lines for labeled and unlabeled images. |
| `SourceRefContains` | string | no | length 1..2048; pattern `\S` | If specified, `ListDatasetEntries` only returns JSON Lines where the value of `SourceRefContains` is part of the `source-ref` field. The `source-ref` field contains the Amazon S3 location of the image. You can use `SouceRefContains` for tasks such as getting the JSON Line for a single image, or gettting JSON Lines for all images within a specific folder. |
| `HasErrors` | boolean | no |  | Specifies an error filter for the response. Specify `True` to only include entries that have errors. |
| `NextToken` | string | no | length 0..1024 | If the previous response was incomplete (because there is more results to retrieve), Amazon Rekognition Custom Labels returns a pagination token in the response. You can use this pagination token to retrieve the next set of results. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of results to return per paginated call. The largest value you can specify is 100. If you specify a value greater than 100, a ValidationException error occurs. The default value is 100. |

Response (`ListDatasetEntriesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DatasetEntries` | list<string> |  | A list of entries (images) in the dataset. |
| `NextToken` | string | length 0..1024 | If the previous response was incomplete (because there is more results to retrieve), Amazon Rekognition Custom Labels returns a pagination token in the response. You can use this pagination token to retrieve the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidPaginationTokenException`](shapes-1.md#invalidpaginationtokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ResourceInUseException`](shapes-2.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ResourceNotReadyException`](shapes-2.md#resourcenotreadyexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

Example from the model (`smithy.api#examples` of `ListDatasetEntries`, lines 8607-8627 of the model file, verbatim): To list the entries in an Amazon Rekognition Custom Labels dataset

```json
          {
            "title": "To list the entries in an Amazon Rekognition Custom Labels dataset",
            "documentation": "Lists the JSON line entries in an Amazon Rekognition Custom Labels dataset.",
            "input": {
              "DatasetArn": "arn:aws:rekognition:us-east-1:111122223333:project/my-proj-2/dataset/train/1690564858106",
              "ContainsLabels": [
                "camellia"
              ],
              "Labeled": true,
              "SourceRefContains": "camellia4.jpg",
              "HasErrors": true,
              "NextToken": "",
              "MaxResults": 100
            },
            "output": {
              "DatasetEntries": [
                "{\"source-ref\":\"s3://custom-labels-console-us-east-1-1111111111/assets/flowers_1_train_dataset/camellia4.jpg\",\"camellia\":1,\"camellia-metadata\":{\"confidence\":1,\"job-name\":\"labeling-job/camellia\",\"class-name\":\"camellia\",\"human-annotated\":\"yes\",\"creation-date\":\"2021-07-11T03:32:13.456Z\",\"type\":\"groundtruth/image-classification\"},\"with_leaves\":1,\"with_leaves-metadata\":{\"confidence\":1,\"job-name\":\"labeling-job/with_leaves\",\"class-name\":\"with_leaves\",\"human-annotated\":\"yes\",\"creation-date\":\"2021-07-11T03:32:13.456Z\",\"type\":\"groundtruth/image-classification\"},\"cl-metadata\":{\"is_labeled\":true}}"
              ],
              "NextToken": ""
            }
          }
```

### `ListDatasetLabels`

- Note:<br>This operation applies only to Amazon Rekognition Custom Labels.<br>Lists the labels in a dataset. Amazon Rekognition Custom Labels uses labels to describe images. For more information, see [Labeling images](https://docs.aws.amazon.com/rekognition/latest/customlabels-dg/md-labeling-images.html).<br>Lists the labels in a dataset. Amazon Rekognition Custom Labels uses labels to describe images. For more information, see Labeling images in the Amazon Rekognition Custom Labels Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: RekognitionService.ListDatasetLabels`
- CLI: `aws rekognition list-dataset-labels`
- boto3: `list_dataset_labels` (client `rekognition`)
- IAM actions: `rekognition:ListDatasetLabels`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `DatasetLabelDescriptions`, pageSize `MaxResults`

Request (`ListDatasetLabelsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatasetArn` | string | yes | length 20..2048; pattern `^(^arn:[a-z\d-]+:rekognition:[a-z\d-]+:\d{12}:project\/[a-zA-Z0-9_.\-]{1,255}\/dataset\/(train\|test)\/[0-9]+$)$` | The Amazon Resource Name (ARN) of the dataset that you want to use. |
| `NextToken` | string | no | length 0..1024 | If the previous response was incomplete (because there is more results to retrieve), Amazon Rekognition Custom Labels returns a pagination token in the response. You can use this pagination token to retrieve the next set of results. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of results to return per paginated call. The largest value you can specify is 100. If you specify a value greater than 100, a ValidationException error occurs. The default value is 100. |

Response (`ListDatasetLabelsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DatasetLabelDescriptions` | list<[DatasetLabelDescription](shapes-1.md#datasetlabeldescription)> |  | A list of the labels in the dataset. |
| `NextToken` | string | length 0..1024 | If the previous response was incomplete (because there is more results to retrieve), Amazon Rekognition Custom Labels returns a pagination token in the response. You can use this pagination token to retrieve the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidPaginationTokenException`](shapes-1.md#invalidpaginationtokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ResourceInUseException`](shapes-2.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ResourceNotReadyException`](shapes-2.md#resourcenotreadyexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

Example from the model (`smithy.api#examples` of `ListDatasetLabels`, lines 8757-8787 of the model file, verbatim): To list the entries in an Amazon Rekognition Custom Labels dataset

```json
          {
            "title": "To list the entries in an Amazon Rekognition Custom Labels dataset",
            "documentation": "Lists the JSON line entries in an Amazon Rekognition Custom Labels dataset.",
            "input": {
              "DatasetArn": "arn:aws:rekognition:us-east-1:111122223333:project/my-proj-2/dataset/train/1690564858106",
              "NextToken": "",
              "MaxResults": 100
            },
            "output": {
              "DatasetLabelDescriptions": [
                {
                  "LabelName": "camellia",
                  "LabelStats": {
                    "EntryCount": 1
                  }
                },
                {
                  "LabelName": "with_leaves",
                  "LabelStats": {
                    "EntryCount": 2
                  }
                },
                {
                  "LabelName": "mediterranean_spurge",
                  "LabelStats": {
                    "EntryCount": 1
                  }
                }
              ]
            }
          }
```

### `ListFaces`

- Returns metadata for faces in the specified collection. This metadata includes information such as the bounding box coordinates, the confidence (that the bounding box contains a face), and face ID. For an example, see Listing Faces in a Collection in the Amazon Rekognition Developer Guide.<br>This operation requires permissions to perform the `rekognition:ListFaces` action.
- HTTP: `POST /` with `X-Amz-Target: RekognitionService.ListFaces`
- CLI: `aws rekognition list-faces`
- boto3: `list_faces` (client `rekognition`)
- IAM actions: `rekognition:ListFaces`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Faces`, pageSize `MaxResults`

Request (`ListFacesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CollectionId` | string | yes | length 1..255; pattern `^[a-zA-Z0-9_.\-]+$` | ID of the collection from which to list the faces. |
| `NextToken` | string | no | length 0..255 | If the previous response was incomplete (because there is more data to retrieve), Amazon Rekognition returns a pagination token in the response. You can use this pagination token to retrieve the next set of faces. |
| `MaxResults` | integer | no | range 0..4096 | Maximum number of faces to return. |
| `UserId` | string | no | length 1..128; pattern `^[a-zA-Z0-9_.\-:]+$` | An array of user IDs to filter results with when listing faces in a collection. |
| `FaceIds` | list<string> | no | length 1..4096 | An array of face IDs to filter results with when listing faces in a collection. |

Response (`ListFacesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Faces` | list<[Face](shapes-1.md#face)> |  | An array of `Face` objects. |
| `NextToken` | string |  | If the response is truncated, Amazon Rekognition returns this token that you can use in the subsequent request to retrieve the next set of faces. |
| `FaceModelVersion` | string |  | Version number of the face detection model associated with the input collection (`CollectionId`). |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidPaginationTokenException`](shapes-1.md#invalidpaginationtokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

Example from the model (`smithy.api#examples` of `ListFaces`, lines 8887-8936 of the model file, verbatim): To list the faces in a collection

```json
          {
            "title": "To list the faces in a collection",
            "documentation": "This operation lists the faces in a Rekognition collection.",
            "input": {
              "CollectionId": "myphotos",
              "MaxResults": 20
            },
            "output": {
              "FaceModelVersion": "6.0",
              "Faces": [
                {
                  "Confidence": 99.76940155029297,
                  "IndexFacesModelVersion": "6.0",
                  "UserId": "demoUser2",
                  "ImageId": "56a0ca74-1c83-39dd-b363-051a64168a65",
                  "BoundingBox": {
                    "Width": 0.03177810087800026,
                    "Top": 0.36568498611450195,
                    "Left": 0.3453829884529114,
                    "Height": 0.056759100407361984
                  },
                  "FaceId": "c92265d4-5f9c-43af-a58e-12be0ce02bc3"
                },
                {
                  "BoundingBox": {
                    "Width": 0.03254450112581253,
                    "Top": 0.6080359816551208,
                    "Left": 0.5160620212554932,
                    "Height": 0.06347999721765518
                  },
                  "IndexFacesModelVersion": "6.0",
                  "FaceId": "851cb847-dccc-4fea-9309-9f4805967855",
                  "Confidence": 99.94369506835938,
                  "ImageId": "a8aed589-ceec-35f7-9c04-82e0b546b024"
                },
                {
                  "BoundingBox": {
                    "Width": 0.03094629943370819,
                    "Top": 0.4218429923057556,
                    "Left": 0.6513839960098267,
                    "Height": 0.05266290158033371
                  },
                  "IndexFacesModelVersion": "6.0",
                  "FaceId": "c0eb3b65-24a0-41e1-b23a-1908b1aaeac1",
                  "Confidence": 99.82969665527344,
                  "ImageId": "56a0ca74-1c83-39dd-b363-051a64168a65"
                }
              ]
            }
          }
```

### `ListMediaAnalysisJobs`

- Important:<br>Service availability notice: Streaming Video and Bulk Image Analysis is no longer available to new customers. For more information, see [Rekognition feature availability changes](https://docs.aws.amazon.com/rekognition/latest/dg/rekognition-availability-changes.html).<br>This change does not impact the availability of other Amazon Rekognition features.<br>Returns a list of media analysis jobs. Results are sorted by `CreationTimestamp` in descending order.
- HTTP: `POST /` with `X-Amz-Target: RekognitionService.ListMediaAnalysisJobs`
- CLI: `aws rekognition list-media-analysis-jobs`
- boto3: `list_media_analysis_jobs` (client `rekognition`)
- IAM actions: `rekognition:ListMediaAnalysisJobs`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListMediaAnalysisJobsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 0..1024 | Pagination token, if the previous response was incomplete. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of results to return per paginated call. The largest value user can specify is 100. If user specifies a value greater than 100, an `InvalidParameterException` error occurs. The default value is 100. |

Response (`ListMediaAnalysisJobsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string | length 0..1024 | Pagination token, if the previous response was incomplete. |
| `MediaAnalysisJobs` | list<[MediaAnalysisJobDescription](shapes-2.md#mediaanalysisjobdescription)> |  | Contains a list of all media analysis jobs. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidPaginationTokenException`](shapes-1.md#invalidpaginationtokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `ListProjectPolicies`

- Note:<br>This operation applies only to Amazon Rekognition Custom Labels.<br>Gets a list of the project policies attached to a project.<br>To attach a project policy to a project, call PutProjectPolicy. To remove a project policy from a project, call DeleteProjectPolicy.<br>This operation requires permissions to perform the `rekognition:ListProjectPolicies` action.
- HTTP: `POST /` with `X-Amz-Target: RekognitionService.ListProjectPolicies`
- CLI: `aws rekognition list-project-policies`
- boto3: `list_project_policies` (client `rekognition`)
- IAM actions: `rekognition:ListProjectPolicies`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ProjectPolicies`, pageSize `MaxResults`

Request (`ListProjectPoliciesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProjectArn` | string | yes | length 20..2048; pattern `^(^arn:[a-z\d-]+:rekognition:[a-z\d-]+:\d{12}:project\/[a-zA-Z0-9_.\-]{1,255}\/[0-9]+$)$` | The ARN of the project for which you want to list the project policies. |
| `NextToken` | string | no | length 0..1024 | If the previous response was incomplete (because there is more results to retrieve), Amazon Rekognition Custom Labels returns a pagination token in the response. You can use this pagination token to retrieve the next set of results. |
| `MaxResults` | integer | no | range 1..5 | The maximum number of results to return per paginated call. The largest value you can specify is 5. If you specify a value greater than 5, a ValidationException error occurs. The default value is 5. |

Response (`ListProjectPoliciesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ProjectPolicies` | list<[ProjectPolicy](shapes-1.md#projectpolicy)> |  | A list of project policies attached to the project. |
| `NextToken` | string | length 0..1024 | If the response is truncated, Amazon Rekognition returns this token that you can use in the subsequent request to retrieve the next set of project policies. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidPaginationTokenException`](shapes-1.md#invalidpaginationtokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `ListStreamProcessors`

- Important:<br>Service availability notice: Streaming Video and Bulk Image Analysis is no longer available to new customers. For more information, see [Rekognition feature availability changes](https://docs.aws.amazon.com/rekognition/latest/dg/rekognition-availability-changes.html).<br>This change does not impact the availability of other Amazon Rekognition features.<br>Gets a list of stream processors that you have created with CreateStreamProcessor.
- HTTP: `POST /` with `X-Amz-Target: RekognitionService.ListStreamProcessors`
- CLI: `aws rekognition list-stream-processors`
- boto3: `list_stream_processors` (client `rekognition`)
- IAM actions: `rekognition:ListStreamProcessors`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListStreamProcessorsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 0..255 | If the previous response was incomplete (because there are more stream processors to retrieve), Amazon Rekognition Video returns a pagination token in the response. You can use this pagination token to retrieve the next set of stream processors. |
| `MaxResults` | integer | no | range 1.. | Maximum number of stream processors you want Amazon Rekognition Video to return in the response. The default is 1000. |

Response (`ListStreamProcessorsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string | length 0..255 | If the response is truncated, Amazon Rekognition Video returns this token that you can use in the subsequent request to retrieve the next set of stream processors. |
| `StreamProcessors` | list<[StreamProcessor](shapes-2.md#streamprocessor)> |  | List of stream processors that you have created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidPaginationTokenException`](shapes-1.md#invalidpaginationtokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `ListTagsForResource`

- Returns a list of tags in an Amazon Rekognition collection, stream processor, or Custom Labels model.<br>This operation requires permissions to perform the `rekognition:ListTagsForResource` action.
- HTTP: `POST /` with `X-Amz-Target: RekognitionService.ListTagsForResource`
- CLI: `aws rekognition list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `rekognition`)
- IAM actions: `rekognition:ListTagsForResource`

Request (`ListTagsForResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 20..2048 | Amazon Resource Name (ARN) of the model, collection, or stream processor that contains the tags that you want a list of. |

Response (`ListTagsForResourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Tags` | map<string, string> | length 0..200 | A list of key-value tags assigned to the resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `ListUsers`

- Returns metadata of the User such as `UserID` in the specified collection. Anonymous User (to reserve faces without any identity) is not returned as part of this request. The results are sorted by system generated primary key ID. If the response is truncated, `NextToken` is returned in the response that can be used in the subsequent request to retrieve the next set of identities.
- HTTP: `POST /` with `X-Amz-Target: RekognitionService.ListUsers`
- CLI: `aws rekognition list-users`
- boto3: `list_users` (client `rekognition`)
- IAM actions: `rekognition:ListUsers`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Users`, pageSize `MaxResults`

Request (`ListUsersRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CollectionId` | string | yes | length 1..255; pattern `^[a-zA-Z0-9_.\-]+$` | The ID of an existing collection. |
| `MaxResults` | integer | no | range 1..500 | Maximum number of UsersID to return. |
| `NextToken` | string | no | length 0..255 | Pagingation token to receive the next set of UsersID. |

Response (`ListUsersResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Users` | list<[User](shapes-2.md#user)> | length 0..500 | List of UsersID associated with the specified collection. |
| `NextToken` | string | length 0..255 | A pagination token to be used with the subsequent request if the response is truncated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidPaginationTokenException`](shapes-1.md#invalidpaginationtokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `PutProjectPolicy`

- Note:<br>This operation applies only to Amazon Rekognition Custom Labels.<br>Attaches a project policy to a Amazon Rekognition Custom Labels project in a trusting AWS account. A project policy specifies that a trusted AWS account can copy a model version from a trusting AWS account to a project in the trusted AWS account. To copy a model version you use the CopyProjectVersion operation. Only applies to Custom Labels projects.<br>For more information about the format of a project policy document, see Attaching a project policy (SDK) in the Amazon Rekognition Custom Labels Developer Guide.<br>The response from `PutProjectPolicy` is a revision ID for the project policy. You can attach multiple project policies to a project. You can also update an existing project policy by specifying the policy revision ID of the existing policy.<br>To remove a project policy from a project, call DeleteProjectPolicy. To get a list of project policies attached to a project, call ListProjectPolicies.<br>You copy a model version by calling CopyProjectVersion.<br>This operation requires permissions to perform the `rekognition:PutProjectPolicy` action.
- HTTP: `POST /` with `X-Amz-Target: RekognitionService.PutProjectPolicy`
- CLI: `aws rekognition put-project-policy`
- boto3: `put_project_policy` (client `rekognition`)
- IAM actions: `rekognition:PutProjectPolicy`

Request (`PutProjectPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProjectArn` | string | yes | length 20..2048; pattern `^(^arn:[a-z\d-]+:rekognition:[a-z\d-]+:\d{12}:project\/[a-zA-Z0-9_.\-]{1,255}\/[0-9]+$)$` | The Amazon Resource Name (ARN) of the project that the project policy is attached to. |
| `PolicyName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.\-]+$` | A name for the policy. |
| `PolicyRevisionId` | string | no | length 0..64; pattern `^[0-9A-Fa-f]+$` | The revision ID for the Project Policy. Each time you modify a policy, Amazon Rekognition Custom Labels generates and assigns a new `PolicyRevisionId` and then deletes the previous version of the policy. |
| `PolicyDocument` | string | yes | length 1..2000; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]+$` | A resource policy to add to the model. The policy is a JSON structure that contains one or more statements that define the policy. The policy must follow the IAM syntax. For more information about the contents of a JSON policy document, see [IAM JSON policy reference](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies.html). |

Response (`PutProjectPolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PolicyRevisionId` | string | length 0..64; pattern `^[0-9A-Fa-f]+$` | The ID of the project policy. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidPolicyRevisionIdException`](shapes-1.md#invalidpolicyrevisionidexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`MalformedPolicyDocumentException`](shapes-1.md#malformedpolicydocumentexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ResourceAlreadyExistsException`](shapes-2.md#resourcealreadyexistsexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

Example from the model (`smithy.api#examples` of `PutProjectPolicy`, lines 11009-11021 of the model file, verbatim): PutProjectPolicy

```json
          {
            "title": "PutProjectPolicy",
            "documentation": "This operation attaches a project policy to a Amazon Rekognition Custom Labels project in a trusting AWS account.",
            "input": {
              "ProjectArn": "arn:aws:rekognition:us-east-1:111122223333:project/my-sdk-project/1656557051929",
              "PolicyName": "SamplePolicy",
              "PolicyRevisionId": "0123456789abcdef",
              "PolicyDocument": "'{\"Version\":\"2012-10-17\",\"Statement\":[{\"Effect\":\"ALLOW\",\"Principal\":{\"AWS\":\"principal\"},\"Action\":\"rekognition:CopyProjectVersion\",\"Resource\":\"arn:aws:rekognition:us-east-1:123456789012:project/my-sdk-project/version/DestinationVersionName/1627045542080\"}]}'"
            },
            "output": {
              "PolicyRevisionId": "0123456789abcdef"
            }
          }
```

### `RecognizeCelebrities`

- Returns an array of celebrities recognized in the input image. For more information, see Recognizing celebrities in the Amazon Rekognition Developer Guide.<br>`RecognizeCelebrities` returns the 64 largest faces in the image. It lists the recognized celebrities in the `CelebrityFaces` array and any unrecognized faces in the `UnrecognizedFaces` array. `RecognizeCelebrities` doesn't return celebrities whose faces aren't among the largest 64 faces in the image.<br>For each celebrity recognized, `RecognizeCelebrities` returns a `Celebrity` object. The `Celebrity` object contains the celebrity name, ID, URL links to additional information, match confidence, and a `ComparedFace` object that you can use to locate the celebrity's face on the image.<br>Amazon Rekognition doesn't retain information about which images a celebrity has been recognized in. Your application must store this information and use the `Celebrity` ID property as a unique identifier for the celebrity. If you don't store the celebrity name or additional information URLs returned by `RecognizeCelebrities`, you will need the ID to identify the celebrity in a call to the GetCelebrityInfo operation.<br>You pass the input image either as base64-encoded image bytes or as a reference to an image in an Amazon S3 bucket. If you use the AWS CLI to call Amazon Rekognition operations, passing image bytes is not supported. The image must be either a PNG or JPEG formatted file.<br>For an example, see Recognizing celebrities in an image in the Amazon Rekognition Developer Guide.<br>This operation requires permissions to perform the `rekognition:RecognizeCelebrities` operation.
- HTTP: `POST /` with `X-Amz-Target: RekognitionService.RecognizeCelebrities`
- CLI: `aws rekognition recognize-celebrities`
- boto3: `recognize_celebrities` (client `rekognition`)
- IAM actions: `rekognition:RecognizeCelebrities`

Request (`RecognizeCelebritiesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Image` | [Image](shapes-2.md#image) | yes |  | The input image as base64-encoded bytes or an S3 object. If you use the AWS CLI to call Amazon Rekognition operations, passing base64-encoded image bytes is not supported.<br>If you are using an AWS SDK to call Amazon Rekognition, you might not need to base64-encode image bytes passed using the `Bytes` field. For more information, see Images in the Amazon Rekognition developer guide. |

Response (`RecognizeCelebritiesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CelebrityFaces` | list<[Celebrity](shapes-2.md#celebrity)> |  | Details about each celebrity found in the image. Amazon Rekognition can detect a maximum of 64 celebrities in an image. Each celebrity object includes the following attributes: `Face`, `Confidence`, `Emotions`, `Landmarks`, `Pose`, `Quality`, `Smile`, `Id`, `KnownGender`, `MatchConfidence`, `Name`, `Urls`. |
| `UnrecognizedFaces` | list<[ComparedFace](shapes-2.md#comparedface)> |  | Details about each unrecognized face in the image. |
| `OrientationCorrection` | [OrientationCorrection](shapes-1.md#orientationcorrection) |  | Note:<br>Support for estimating image orientation using the the OrientationCorrection field has ceased as of August 2021. Any returned values for this field included in an API response will always be NULL.<br>The orientation of the input image (counterclockwise direction). If your application displays the image, you can use this value to correct the orientation. The bounding box coordinates returned in `CelebrityFaces` and `UnrecognizedFaces` represent face locations before the image orientation is corrected.<br>Note:<br>If the input image is in .jpeg format, it might contain exchangeable image (Exif) metadata that includes the image's orientation. If so, and the Exif metadata for the input image populates the orientation field, the value of `OrientationCorrection` is null. The `CelebrityFaces` and `UnrecognizedFaces` bounding box coordinates represent face locations after Exif metadata is used to correct the image orientation. Images in .png format don't contain Exif metadata. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ImageTooLargeException`](shapes-1.md#imagetoolargeexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidImageFormatException`](shapes-1.md#invalidimageformatexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidS3ObjectException`](shapes-1.md#invalids3objectexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `SearchFaces`

- For a given input face ID, searches for matching faces in the collection the face belongs to. You get a face ID when you add a face to the collection using the IndexFaces operation. The operation compares the features of the input face with faces in the specified collection.<br>Note:<br>You can also search faces without indexing faces by using the `SearchFacesByImage` operation.<br>The operation response returns an array of faces that match, ordered by similarity score with the highest similarity first. More specifically, it is an array of metadata for each face match that is found. Along with the metadata, the response also includes a `confidence` value for each face match, indicating the confidence that the specific face matches the input face.<br>For an example, see Searching for a face using its face ID in the Amazon Rekognition Developer Guide.<br>This operation requires permissions to perform the `rekognition:SearchFaces` action.
- HTTP: `POST /` with `X-Amz-Target: RekognitionService.SearchFaces`
- CLI: `aws rekognition search-faces`
- boto3: `search_faces` (client `rekognition`)
- IAM actions: `rekognition:SearchFaces`

Request (`SearchFacesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CollectionId` | string | yes | length 1..255; pattern `^[a-zA-Z0-9_.\-]+$` | ID of the collection the face belongs to. |
| `FaceId` | string | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | ID of a face to find matches for in the collection. |
| `MaxFaces` | integer | no | range 1..4096 | Maximum number of faces to return. The operation returns the maximum number of faces with the highest confidence in the match. |
| `FaceMatchThreshold` | float | no | range 0..100 | Optional value specifying the minimum confidence in the face match to return. For example, don't return any matches where confidence in matches is less than 70%. The default value is 80%. |

Response (`SearchFacesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SearchedFaceId` | string | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | ID of the face that was searched for matches in a collection. |
| `FaceMatches` | list<[FaceMatch](shapes-1.md#facematch)> |  | An array of faces that matched the input face, along with the confidence in the match. |
| `FaceModelVersion` | string |  | Version number of the face detection model associated with the input collection (`CollectionId`). |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

Example from the model (`smithy.api#examples` of `SearchFaces`, lines 12769-12825 of the model file, verbatim): To delete a face

```json
          {
            "title": "To delete a face",
            "documentation": "This operation searches for matching faces in the collection the supplied face belongs to.",
            "input": {
              "CollectionId": "myphotos",
              "FaceId": "70008e50-75e4-55d0-8e80-363fb73b3a14",
              "MaxFaces": 10,
              "FaceMatchThreshold": 90
            },
            "output": {
              "SearchedFaceId": "70008e50-75e4-55d0-8e80-363fb73b3a14",
              "FaceMatches": [
                {
                  "Face": {
                    "BoundingBox": {
                      "Width": 0.24444399774074554,
                      "Top": 0.15111100673675537,
                      "Left": 0.5144439935684204,
                      "Height": 0.3259260058403015
                    },
                    "FaceId": "8be04dba-4e58-520d-850e-9eae4af70eb2",
                    "Confidence": 99.99949645996094,
                    "ImageId": "465f4e93-763e-51d0-b030-b9667a2d94b1"
                  },
                  "Similarity": 99.97222137451172
                },
                {
                  "Face": {
                    "BoundingBox": {
                      "Width": 0.22074100375175476,
                      "Top": 0.7066670060157776,
                      "Left": 0.30963000655174255,
                      "Height": 0.16555599868297577
                    },
                    "FaceId": "29a75abe-397b-5101-ba4f-706783b2246c",
                    "Confidence": 100,
                    "ImageId": "147fdf82-7a71-52cf-819b-e786c7b9746e"
                  },
                  "Similarity": 97.04154968261719
                },
                {
                  "Face": {
                    "BoundingBox": {
                      "Width": 0.25222599506378174,
                      "Top": 0.2355560064315796,
                      "Left": 0.3783380091190338,
                      "Height": 0.18888899683952332
                    },
                    "FaceId": "908544ad-edc3-59df-8faf-6a87cc256cf5",
                    "Confidence": 99.9999008178711,
                    "ImageId": "3c731605-d772-541a-a5e7-0375dbc68a07"
                  },
                  "Similarity": 95.94520568847656
                }
              ]
            }
          }
```

### `SearchFacesByImage`

- For a given input image, first detects the largest face in the image, and then searches the specified collection for matching faces. The operation compares the features of the input face with faces in the specified collection.<br>Note:<br>To search for all faces in an input image, you might first call the IndexFaces operation, and then use the face IDs returned in subsequent calls to the SearchFaces operation.<br>You can also call the `DetectFaces` operation and use the bounding boxes in the response to make face crops, which then you can pass in to the `SearchFacesByImage` operation.<br>You pass the input image either as base64-encoded image bytes or as a reference to an image in an Amazon S3 bucket. If you use the AWS CLI to call Amazon Rekognition operations, passing image bytes is not supported. The image must be either a PNG or JPEG formatted file.<br>The response returns an array of faces that match, ordered by similarity score with the highest similarity first. More specifically, it is an array of metadata for each face match found. Along with the metadata, the response also includes a `similarity` indicating how similar the face is to the input face. In the response, the operation also returns the bounding box (and a confidence level that the bounding box contains a face) of the face that Amazon Rekognition used for the input image.<br>If no faces are detected in the input image, `SearchFacesByImage` returns an `InvalidParameterException` error.<br>For an example, Searching for a Face Using an Image in the Amazon Rekognition Developer Guide.<br>The `QualityFilter` input parameter allows you to filter out detected faces that don’t meet a required quality bar. The quality bar is based on a variety of common use cases. Use `QualityFilter` to set the quality bar for filtering by specifying `LOW`, `MEDIUM`, or `HIGH`. If you do not want to filter detected faces, specify `NONE`. The default value is `NONE`.<br>Note:<br>To use quality filtering, you need a collection associated with version 3 of the face model or higher. To get the version of the face model associated with a collection, call DescribeCollection.<br>This operation requires permissions to perform the `rekognition:SearchFacesByImage` action.
- HTTP: `POST /` with `X-Amz-Target: RekognitionService.SearchFacesByImage`
- CLI: `aws rekognition search-faces-by-image`
- boto3: `search_faces_by_image` (client `rekognition`)
- IAM actions: `rekognition:SearchFacesByImage`

Request (`SearchFacesByImageRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CollectionId` | string | yes | length 1..255; pattern `^[a-zA-Z0-9_.\-]+$` | ID of the collection to search. |
| `Image` | [Image](shapes-2.md#image) | yes |  | The input image as base64-encoded bytes or an S3 object. If you use the AWS CLI to call Amazon Rekognition operations, passing base64-encoded image bytes is not supported.<br>If you are using an AWS SDK to call Amazon Rekognition, you might not need to base64-encode image bytes passed using the `Bytes` field. For more information, see Images in the Amazon Rekognition developer guide. |
| `MaxFaces` | integer | no | range 1..4096 | Maximum number of faces to return. The operation returns the maximum number of faces with the highest confidence in the match. |
| `FaceMatchThreshold` | float | no | range 0..100 | (Optional) Specifies the minimum confidence in the face match to return. For example, don't return any matches where confidence in matches is less than 70%. The default value is 80%. |
| `QualityFilter` | [QualityFilter](shapes-1.md#qualityfilter) | no |  | A filter that specifies a quality bar for how much filtering is done to identify faces. Filtered faces aren't searched for in the collection. If you specify `AUTO`, Amazon Rekognition chooses the quality bar. If you specify `LOW`, `MEDIUM`, or `HIGH`, filtering removes all faces that don’t meet the chosen quality bar. The quality bar is based on a variety of common use cases. Low-quality detections can occur for a number of reasons. Some examples are an object that's misidentified as a face, a face that's too blurry, or a face with a pose that's too extreme to use. If you specify `NONE`, no filtering is performed. The default value is `NONE`.<br>To use quality filtering, the collection you are using must be associated with version 3 of the face model or higher. |

Response (`SearchFacesByImageResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SearchedFaceBoundingBox` | [BoundingBox](shapes-1.md#boundingbox) |  | The bounding box around the face in the input image that Amazon Rekognition used for the search. |
| `SearchedFaceConfidence` | float | range 0..100 | The level of confidence that the `searchedFaceBoundingBox`, contains a face. |
| `FaceMatches` | list<[FaceMatch](shapes-1.md#facematch)> |  | An array of faces that match the input face, along with the confidence in the match. |
| `FaceModelVersion` | string |  | Version number of the face detection model associated with the input collection (`CollectionId`). |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ImageTooLargeException`](shapes-1.md#imagetoolargeexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidImageFormatException`](shapes-1.md#invalidimageformatexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidS3ObjectException`](shapes-1.md#invalids3objectexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

Example from the model (`smithy.api#examples` of `SearchFacesByImage`, lines 12869-12908 of the model file, verbatim): To search for faces matching a supplied image

```json
          {
            "title": "To search for faces matching a supplied image",
            "documentation": "This operation searches for faces in a Rekognition collection that match the largest face in an S3 bucket stored image.",
            "input": {
              "CollectionId": "myphotos",
              "Image": {
                "S3Object": {
                  "Bucket": "mybucket",
                  "Name": "myphoto"
                }
              },
              "MaxFaces": 5,
              "FaceMatchThreshold": 95
            },
            "output": {
              "SearchedFaceBoundingBox": {
                "Width": 0.25,
                "Top": 0.4933333396911621,
                "Left": 0.31888890266418457,
                "Height": 0.33481481671333313
              },
              "SearchedFaceConfidence": 99.9991226196289,
              "FaceMatches": [
                {
                  "Face": {
                    "BoundingBox": {
                      "Width": 0.24222199618816376,
                      "Top": 0.5,
                      "Left": 0.3233329951763153,
                      "Height": 0.3234420120716095
                    },
                    "FaceId": "38271d79-7bc2-5efb-b752-398a8d575b85",
                    "Confidence": 99.99829864501953,
                    "ImageId": "d5631190-d039-54e4-b267-abd22c8647c5"
                  },
                  "Similarity": 99.97036743164062
                }
              ]
            }
          }
```

### `SearchUsers`

- Searches for UserIDs within a collection based on a `FaceId` or `UserId`. This API can be used to find the closest UserID (with a highest similarity) to associate a face. The request must be provided with either `FaceId` or `UserId`. The operation returns an array of UserID that match the `FaceId` or `UserId`, ordered by similarity score with the highest similarity first.
- HTTP: `POST /` with `X-Amz-Target: RekognitionService.SearchUsers`
- CLI: `aws rekognition search-users`
- boto3: `search_users` (client `rekognition`)
- IAM actions: `rekognition:SearchUsers`

Request (`SearchUsersRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CollectionId` | string | yes | length 1..255; pattern `^[a-zA-Z0-9_.\-]+$` | The ID of an existing collection containing the UserID, used with a UserId or FaceId. If a FaceId is provided, UserId isn’t required to be present in the Collection. |
| `UserId` | string | no | length 1..128; pattern `^[a-zA-Z0-9_.\-:]+$` | ID for the existing User. |
| `FaceId` | string | no | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | ID for the existing face. |
| `UserMatchThreshold` | float | no | range 0..100 | Optional value that specifies the minimum confidence in the matched UserID to return. Default value of 80. |
| `MaxUsers` | integer | no | range 1..500 | Maximum number of identities to return. |

Response (`SearchUsersResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `UserMatches` | list<[UserMatch](shapes-2.md#usermatch)> | length 0..500 | An array of UserMatch objects that matched the input face along with the confidence in the match. Array will be empty if there are no matches. |
| `FaceModelVersion` | string |  | Version number of the face detection model associated with the input CollectionId. |
| `SearchedFace` | [SearchedFace](shapes-2.md#searchedface) |  | Contains the ID of a face that was used to search for matches in a collection. |
| `SearchedUser` | [SearchedUser](shapes-2.md#searcheduser) |  | Contains the ID of the UserID that was used to search for matches in a collection. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

Example from the model (`smithy.api#examples` of `SearchUsers`, lines 13075-13099 of the model file, verbatim): SearchUsers

```json
          {
            "title": "SearchUsers",
            "documentation": "Searches for UserIDs within a collection based on a FaceId or UserId.",
            "input": {
              "CollectionId": "MyCollection",
              "UserId": "DemoUser",
              "MaxUsers": 2,
              "UserMatchThreshold": 70
            },
            "output": {
              "SearchedUser": {
                "UserId": "DemoUser"
              },
              "UserMatches": [
                {
                  "User": {
                    "UserId": "demoUser1",
                    "UserStatus": "ACTIVE"
                  },
                  "Similarity": 99.88186645507812
                }
              ],
              "FaceModelVersion": "6"
            }
          }
```

### `SearchUsersByImage`

- Searches for UserIDs using a supplied image. It first detects the largest face in the image, and then searches a specified collection for matching UserIDs.<br>The operation returns an array of UserIDs that match the face in the supplied image, ordered by similarity score with the highest similarity first. It also returns a bounding box for the face found in the input image.<br>Information about faces detected in the supplied image, but not used for the search, is returned in an array of `UnsearchedFace` objects. If no valid face is detected in the image, the response will contain an empty `UserMatches` list and no `SearchedFace` object.
- HTTP: `POST /` with `X-Amz-Target: RekognitionService.SearchUsersByImage`
- CLI: `aws rekognition search-users-by-image`
- boto3: `search_users_by_image` (client `rekognition`)
- IAM actions: `rekognition:SearchUsersByImage`

Request (`SearchUsersByImageRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CollectionId` | string | yes | length 1..255; pattern `^[a-zA-Z0-9_.\-]+$` | The ID of an existing collection containing the UserID. |
| `Image` | [Image](shapes-2.md#image) | yes |  |  |
| `UserMatchThreshold` | float | no | range 0..100 | Specifies the minimum confidence in the UserID match to return. Default value is 80. |
| `MaxUsers` | integer | no | range 1..500 | Maximum number of UserIDs to return. |
| `QualityFilter` | [QualityFilter](shapes-1.md#qualityfilter) | no |  | A filter that specifies a quality bar for how much filtering is done to identify faces. Filtered faces aren't searched for in the collection. The default value is NONE. |

Response (`SearchUsersByImageResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `UserMatches` | list<[UserMatch](shapes-2.md#usermatch)> | length 0..500 | An array of UserID objects that matched the input face, along with the confidence in the match. The returned structure will be empty if there are no matches. Returned if the SearchUsersByImageResponse action is successful. |
| `FaceModelVersion` | string |  | Version number of the face detection model associated with the input collection CollectionId. |
| `SearchedFace` | [SearchedFaceDetails](shapes-2.md#searchedfacedetails) |  | A list of FaceDetail objects containing the BoundingBox for the largest face in image, as well as the confidence in the bounding box, that was searched for matches. If no valid face is detected in the image the response will contain no SearchedFace object. |
| `UnsearchedFaces` | list<[UnsearchedFace](shapes-2.md#unsearchedface)> |  | List of UnsearchedFace objects. Contains the face details infered from the specified image but not used for search. Contains reasons that describe why a face wasn't used for Search. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ImageTooLargeException`](shapes-1.md#imagetoolargeexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidImageFormatException`](shapes-1.md#invalidimageformatexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidS3ObjectException`](shapes-1.md#invalids3objectexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

Example from the model (`smithy.api#examples` of `SearchUsersByImage`, lines 13143-13208 of the model file, verbatim): SearchUsersByImage

```json
          {
            "title": "SearchUsersByImage",
            "documentation": "Searches for UserIDs using a supplied image.",
            "input": {
              "CollectionId": "MyCollection",
              "Image": {
                "S3Object": {
                  "Bucket": "bucket",
                  "Name": "input.jpg"
                }
              },
              "MaxUsers": 2,
              "UserMatchThreshold": 70,
              "QualityFilter": "MEDIUM"
            },
            "output": {
              "SearchedFace": {
                "FaceDetail": {
                  "BoundingBox": {
                    "Width": 0.03692837432026863,
                    "Top": 0.5391526818275452,
                    "Left": 0.3598678708076477,
                    "Height": 0.07510016113519669
                  }
                }
              },
              "UserMatches": [
                {
                  "User": {
                    "UserId": "demoUser1",
                    "UserStatus": "ACTIVE"
                  },
                  "Similarity": 99.88186645507812
                }
              ],
              "FaceModelVersion": "6",
              "UnsearchedFaces": [
                {
                  "FaceDetails": {
                    "BoundingBox": {
                      "Width": 0.031677018851041794,
                      "Top": 0.5593535900115967,
                      "Left": 0.6102562546730042,
                      "Height": 0.0682177022099495
                    }
                  },
                  "Reasons": [
                    "FACE_NOT_LARGEST"
                  ]
                },
                {
                  "FaceDetails": {
                    "BoundingBox": {
                      "Width": 0.03254449740052223,
                      "Top": 0.6080358028411865,
                      "Left": 0.516062319278717,
                      "Height": 0.06347997486591339
                    }
                  },
                  "Reasons": [
                    "FACE_NOT_LARGEST"
                  ]
                }
              ]
            }
          }
```

### `StartCelebrityRecognition`

- Starts asynchronous recognition of celebrities in a stored video.<br>Amazon Rekognition Video can detect celebrities in a video must be stored in an Amazon S3 bucket. Use Video to specify the bucket name and the filename of the video. `StartCelebrityRecognition` returns a job identifier (`JobId`) which you use to get the results of the analysis. When celebrity recognition analysis is finished, Amazon Rekognition Video publishes a completion status to the Amazon Simple Notification Service topic that you specify in `NotificationChannel`. To get the results of the celebrity recognition analysis, first check that the status value published to the Amazon SNS topic is `SUCCEEDED`. If so, call GetCelebrityRecognition and pass the job identifier (`JobId`) from the initial call to `StartCelebrityRecognition`.<br>For more information, see Recognizing celebrities in the Amazon Rekognition Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: RekognitionService.StartCelebrityRecognition`
- CLI: `aws rekognition start-celebrity-recognition`
- boto3: `start_celebrity_recognition` (client `rekognition`)
- IAM actions: `rekognition:StartCelebrityRecognition`, `iam:PassRole`
- Idempotent

Request (`StartCelebrityRecognitionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Video` | [Video](shapes-2.md#video) | yes |  | The video in which you want to recognize celebrities. The video must be stored in an Amazon S3 bucket. |
| `ClientRequestToken` | string | no | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | Idempotent token used to identify the start request. If you use the same token with multiple `StartCelebrityRecognition` requests, the same `JobId` is returned. Use `ClientRequestToken` to prevent the same job from being accidently started more than once. |
| `NotificationChannel` | [NotificationChannel](shapes-1.md#notificationchannel) | no |  | The Amazon SNS topic ARN that you want Amazon Rekognition Video to publish the completion status of the celebrity recognition analysis to. The Amazon SNS topic must have a topic name that begins with AmazonRekognition if you are using the AmazonRekognitionServiceRole permissions policy. |
| `JobTag` | string | no | length 1..1024; pattern `^[a-zA-Z0-9_.\-:+=\/]+$` | An identifier you specify that's returned in the completion notification that's published to your Amazon Simple Notification Service topic. For example, you can use `JobTag` to group related jobs and identify them in the completion notification. |

Response (`StartCelebrityRecognitionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `JobId` | string | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | The identifier for the celebrity recognition analysis job. Use `JobId` to identify the job in a subsequent call to `GetCelebrityRecognition`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`IdempotentParameterMismatchException`](shapes-1.md#idempotentparametermismatchexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidS3ObjectException`](shapes-1.md#invalids3objectexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`VideoTooLargeException`](shapes-2.md#videotoolargeexception)

### `StartContentModeration`

- Starts asynchronous detection of inappropriate, unwanted, or offensive content in a stored video. For a list of moderation labels in Amazon Rekognition, see [Using the image and video moderation APIs](https://docs.aws.amazon.com/rekognition/latest/dg/moderation.html#moderation-api).<br>Amazon Rekognition Video can moderate content in a video stored in an Amazon S3 bucket. Use Video to specify the bucket name and the filename of the video. `StartContentModeration` returns a job identifier (`JobId`) which you use to get the results of the analysis. When content analysis is finished, Amazon Rekognition Video publishes a completion status to the Amazon Simple Notification Service topic that you specify in `NotificationChannel`.<br>To get the results of the content analysis, first check that the status value published to the Amazon SNS topic is `SUCCEEDED`. If so, call GetContentModeration and pass the job identifier (`JobId`) from the initial call to `StartContentModeration`.<br>For more information, see Moderating content in the Amazon Rekognition Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: RekognitionService.StartContentModeration`
- CLI: `aws rekognition start-content-moderation`
- boto3: `start_content_moderation` (client `rekognition`)
- IAM actions: `rekognition:StartContentModeration`, `iam:PassRole`
- Idempotent

Request (`StartContentModerationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Video` | [Video](shapes-2.md#video) | yes |  | The video in which you want to detect inappropriate, unwanted, or offensive content. The video must be stored in an Amazon S3 bucket. |
| `MinConfidence` | float | no | range 0..100 | Specifies the minimum confidence that Amazon Rekognition must have in order to return a moderated content label. Confidence represents how certain Amazon Rekognition is that the moderated content is correctly identified. 0 is the lowest confidence. 100 is the highest confidence. Amazon Rekognition doesn't return any moderated content labels with a confidence level lower than this specified value. If you don't specify `MinConfidence`, `GetContentModeration` returns labels with confidence values greater than or equal to 50 percent. |
| `ClientRequestToken` | string | no | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | Idempotent token used to identify the start request. If you use the same token with multiple `StartContentModeration` requests, the same `JobId` is returned. Use `ClientRequestToken` to prevent the same job from being accidently started more than once. |
| `NotificationChannel` | [NotificationChannel](shapes-1.md#notificationchannel) | no |  | The Amazon SNS topic ARN that you want Amazon Rekognition Video to publish the completion status of the content analysis to. The Amazon SNS topic must have a topic name that begins with AmazonRekognition if you are using the AmazonRekognitionServiceRole permissions policy to access the topic. |
| `JobTag` | string | no | length 1..1024; pattern `^[a-zA-Z0-9_.\-:+=\/]+$` | An identifier you specify that's returned in the completion notification that's published to your Amazon Simple Notification Service topic. For example, you can use `JobTag` to group related jobs and identify them in the completion notification. |

Response (`StartContentModerationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `JobId` | string | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | The identifier for the content analysis job. Use `JobId` to identify the job in a subsequent call to `GetContentModeration`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`IdempotentParameterMismatchException`](shapes-1.md#idempotentparametermismatchexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidS3ObjectException`](shapes-1.md#invalids3objectexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`VideoTooLargeException`](shapes-2.md#videotoolargeexception)

### `StartFaceDetection`

- Starts asynchronous detection of faces in a stored video.<br>Amazon Rekognition Video can detect faces in a video stored in an Amazon S3 bucket. Use Video to specify the bucket name and the filename of the video. `StartFaceDetection` returns a job identifier (`JobId`) that you use to get the results of the operation. When face detection is finished, Amazon Rekognition Video publishes a completion status to the Amazon Simple Notification Service topic that you specify in `NotificationChannel`. To get the results of the face detection operation, first check that the status value published to the Amazon SNS topic is `SUCCEEDED`. If so, call GetFaceDetection and pass the job identifier (`JobId`) from the initial call to `StartFaceDetection`.<br>For more information, see Detecting faces in a stored video in the Amazon Rekognition Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: RekognitionService.StartFaceDetection`
- CLI: `aws rekognition start-face-detection`
- boto3: `start_face_detection` (client `rekognition`)
- IAM actions: `rekognition:StartFaceDetection`, `iam:PassRole`
- Idempotent

Request (`StartFaceDetectionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Video` | [Video](shapes-2.md#video) | yes |  | The video in which you want to detect faces. The video must be stored in an Amazon S3 bucket. |
| `ClientRequestToken` | string | no | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | Idempotent token used to identify the start request. If you use the same token with multiple `StartFaceDetection` requests, the same `JobId` is returned. Use `ClientRequestToken` to prevent the same job from being accidently started more than once. |
| `NotificationChannel` | [NotificationChannel](shapes-1.md#notificationchannel) | no |  | The ARN of the Amazon SNS topic to which you want Amazon Rekognition Video to publish the completion status of the face detection operation. The Amazon SNS topic must have a topic name that begins with AmazonRekognition if you are using the AmazonRekognitionServiceRole permissions policy. |
| `FaceAttributes` | [FaceAttributes](shapes-1.md#faceattributes) | no |  | The face attributes you want returned.<br>`DEFAULT` - The following subset of facial attributes are returned: BoundingBox, Confidence, Pose, Quality and Landmarks.<br>`ALL` - All facial attributes are returned. |
| `JobTag` | string | no | length 1..1024; pattern `^[a-zA-Z0-9_.\-:+=\/]+$` | An identifier you specify that's returned in the completion notification that's published to your Amazon Simple Notification Service topic. For example, you can use `JobTag` to group related jobs and identify them in the completion notification. |

Response (`StartFaceDetectionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `JobId` | string | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | The identifier for the face detection job. Use `JobId` to identify the job in a subsequent call to `GetFaceDetection`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`IdempotentParameterMismatchException`](shapes-1.md#idempotentparametermismatchexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidS3ObjectException`](shapes-1.md#invalids3objectexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`VideoTooLargeException`](shapes-2.md#videotoolargeexception)

### `StartFaceSearch`

- Starts the asynchronous search for faces in a collection that match the faces of persons detected in a stored video.<br>The video must be stored in an Amazon S3 bucket. Use Video to specify the bucket name and the filename of the video. `StartFaceSearch` returns a job identifier (`JobId`) which you use to get the search results once the search has completed. When searching is finished, Amazon Rekognition Video publishes a completion status to the Amazon Simple Notification Service topic that you specify in `NotificationChannel`. To get the search results, first check that the status value published to the Amazon SNS topic is `SUCCEEDED`. If so, call GetFaceSearch and pass the job identifier (`JobId`) from the initial call to `StartFaceSearch`. For more information, see [Searching stored videos for faces](https://docs.aws.amazon.com/rekognition/latest/dg/procedure-person-search-videos.html).
- HTTP: `POST /` with `X-Amz-Target: RekognitionService.StartFaceSearch`
- CLI: `aws rekognition start-face-search`
- boto3: `start_face_search` (client `rekognition`)
- IAM actions: `rekognition:StartFaceSearch`, `iam:PassRole`
- Idempotent

Request (`StartFaceSearchRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Video` | [Video](shapes-2.md#video) | yes |  | The video you want to search. The video must be stored in an Amazon S3 bucket. |
| `ClientRequestToken` | string | no | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | Idempotent token used to identify the start request. If you use the same token with multiple `StartFaceSearch` requests, the same `JobId` is returned. Use `ClientRequestToken` to prevent the same job from being accidently started more than once. |
| `FaceMatchThreshold` | float | no | range 0..100 | The minimum confidence in the person match to return. For example, don't return any matches where confidence in matches is less than 70%. The default value is 80%. |
| `CollectionId` | string | yes | length 1..255; pattern `^[a-zA-Z0-9_.\-]+$` | ID of the collection that contains the faces you want to search for. |
| `NotificationChannel` | [NotificationChannel](shapes-1.md#notificationchannel) | no |  | The ARN of the Amazon SNS topic to which you want Amazon Rekognition Video to publish the completion status of the search. The Amazon SNS topic must have a topic name that begins with AmazonRekognition if you are using the AmazonRekognitionServiceRole permissions policy to access the topic. |
| `JobTag` | string | no | length 1..1024; pattern `^[a-zA-Z0-9_.\-:+=\/]+$` | An identifier you specify that's returned in the completion notification that's published to your Amazon Simple Notification Service topic. For example, you can use `JobTag` to group related jobs and identify them in the completion notification. |

Response (`StartFaceSearchResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `JobId` | string | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | The identifier for the search job. Use `JobId` to identify the job in a subsequent call to `GetFaceSearch`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`IdempotentParameterMismatchException`](shapes-1.md#idempotentparametermismatchexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidS3ObjectException`](shapes-1.md#invalids3objectexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`VideoTooLargeException`](shapes-2.md#videotoolargeexception)

### `StartLabelDetection`

- Starts asynchronous detection of labels in a stored video.<br>Amazon Rekognition Video can detect labels in a video. Labels are instances of real-world entities. This includes objects like flower, tree, and table; events like wedding, graduation, and birthday party; concepts like landscape, evening, and nature; and activities like a person getting out of a car or a person skiing.<br>The video must be stored in an Amazon S3 bucket. Use Video to specify the bucket name and the filename of the video. `StartLabelDetection` returns a job identifier (`JobId`) which you use to get the results of the operation. When label detection is finished, Amazon Rekognition Video publishes a completion status to the Amazon Simple Notification Service topic that you specify in `NotificationChannel`.<br>To get the results of the label detection operation, first check that the status value published to the Amazon SNS topic is `SUCCEEDED`. If so, call GetLabelDetection and pass the job identifier (`JobId`) from the initial call to `StartLabelDetection`.<br>Optional Parameters<br>`StartLabelDetection` has the `GENERAL_LABELS` Feature applied by default. This feature allows you to provide filtering criteria to the `Settings` parameter. You can filter with sets of individual labels or with label categories. You can specify inclusive filters, exclusive filters, or a combination of inclusive and exclusive filters. For more information on filtering, see [Detecting labels in a video](https://docs.aws.amazon.com/rekognition/latest/dg/labels-detecting-labels-video.html).<br>You can specify `MinConfidence` to control the confidence threshold for the labels returned. The default is 50.
- HTTP: `POST /` with `X-Amz-Target: RekognitionService.StartLabelDetection`
- CLI: `aws rekognition start-label-detection`
- boto3: `start_label_detection` (client `rekognition`)
- IAM actions: `rekognition:StartLabelDetection`, `iam:PassRole`
- Idempotent

Request (`StartLabelDetectionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Video` | [Video](shapes-2.md#video) | yes |  | The video in which you want to detect labels. The video must be stored in an Amazon S3 bucket. |
| `ClientRequestToken` | string | no | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | Idempotent token used to identify the start request. If you use the same token with multiple `StartLabelDetection` requests, the same `JobId` is returned. Use `ClientRequestToken` to prevent the same job from being accidently started more than once. |
| `MinConfidence` | float | no | range 0..100 | Specifies the minimum confidence that Amazon Rekognition Video must have in order to return a detected label. Confidence represents how certain Amazon Rekognition is that a label is correctly identified.0 is the lowest confidence. 100 is the highest confidence. Amazon Rekognition Video doesn't return any labels with a confidence level lower than this specified value.<br>If you don't specify `MinConfidence`, the operation returns labels and bounding boxes (if detected) with confidence values greater than or equal to 50 percent. |
| `NotificationChannel` | [NotificationChannel](shapes-1.md#notificationchannel) | no |  | The Amazon SNS topic ARN you want Amazon Rekognition Video to publish the completion status of the label detection operation to. The Amazon SNS topic must have a topic name that begins with AmazonRekognition if you are using the AmazonRekognitionServiceRole permissions policy. |
| `JobTag` | string | no | length 1..1024; pattern `^[a-zA-Z0-9_.\-:+=\/]+$` | An identifier you specify that's returned in the completion notification that's published to your Amazon Simple Notification Service topic. For example, you can use `JobTag` to group related jobs and identify them in the completion notification. |
| `Features` | list<[LabelDetectionFeatureName](shapes-1.md#labeldetectionfeaturename)> | no | length 0..1 | The features to return after video analysis. You can specify that GENERAL_LABELS are returned. |
| `Settings` | [LabelDetectionSettings](shapes-1.md#labeldetectionsettings) | no |  | The settings for a StartLabelDetection request.Contains the specified parameters for the label detection request of an asynchronous label analysis operation. Settings can include filters for GENERAL_LABELS. |

Response (`StartLabelDetectionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `JobId` | string | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | The identifier for the label detection job. Use `JobId` to identify the job in a subsequent call to `GetLabelDetection`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`IdempotentParameterMismatchException`](shapes-1.md#idempotentparametermismatchexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidS3ObjectException`](shapes-1.md#invalids3objectexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`VideoTooLargeException`](shapes-2.md#videotoolargeexception)

### `StartMediaAnalysisJob`

- Important:<br>Service availability notice: Streaming Video and Bulk Image Analysis is no longer available to new customers. For more information, see [Rekognition feature availability changes](https://docs.aws.amazon.com/rekognition/latest/dg/rekognition-availability-changes.html).<br>This change does not impact the availability of other Amazon Rekognition features.<br>Initiates a new media analysis job. Accepts a manifest file in an Amazon S3 bucket. The output is a manifest file and a summary of the manifest stored in the Amazon S3 bucket.
- HTTP: `POST /` with `X-Amz-Target: RekognitionService.StartMediaAnalysisJob`
- CLI: `aws rekognition start-media-analysis-job`
- boto3: `start_media_analysis_job` (client `rekognition`)
- IAM actions: `rekognition:StartMediaAnalysisJob`
- Idempotent

Request (`StartMediaAnalysisJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientRequestToken` | string | no | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | Idempotency token used to prevent the accidental creation of duplicate versions. If you use the same token with multiple `StartMediaAnalysisJobRequest` requests, the same response is returned. Use `ClientRequestToken` to prevent the same request from being processed more than once. |
| `JobName` | string | no | length 1..64; pattern `^[a-zA-Z0-9_.\-]+$` | The name of the job. Does not have to be unique. |
| `OperationsConfig` | [MediaAnalysisOperationsConfig](shapes-1.md#mediaanalysisoperationsconfig) | yes |  | Configuration options for the media analysis job to be created. |
| `Input` | [MediaAnalysisInput](shapes-2.md#mediaanalysisinput) | yes |  | Input data to be analyzed by the job. |
| `OutputConfig` | [MediaAnalysisOutputConfig](shapes-1.md#mediaanalysisoutputconfig) | yes |  | The Amazon S3 bucket location to store the results. |
| `KmsKeyId` | string | no | length 1..2048; pattern `^[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,2048}$` | The identifier of customer managed AWS KMS key (name or ARN). The key is used to encrypt images copied into the service. The key is also used to encrypt results and manifest files written to the output Amazon S3 bucket. |

Response (`StartMediaAnalysisJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `JobId` | string | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | Identifier for the created job. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`IdempotentParameterMismatchException`](shapes-1.md#idempotentparametermismatchexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidManifestException`](shapes-1.md#invalidmanifestexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidS3ObjectException`](shapes-1.md#invalids3objectexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ResourceNotReadyException`](shapes-2.md#resourcenotreadyexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

Example from the model (`smithy.api#examples` of `StartMediaAnalysisJob`, lines 14179-14204 of the model file, verbatim): StartMediaAnalysisJob

```json
          {
            "title": "StartMediaAnalysisJob",
            "documentation": "Initiates a new media analysis job.",
            "input": {
              "JobName": "job-name",
              "OperationsConfig": {
                "DetectModerationLabels": {
                  "MinConfidence": 50,
                  "ProjectVersion": "arn:aws:rekognition:us-east-1:111122223333:project/my-project/version/1/1690556751958"
                }
              },
              "Input": {
                "S3Object": {
                  "Bucket": "input-bucket",
                  "Name": "input-manifest.json"
                }
              },
              "OutputConfig": {
                "S3Bucket": "output-bucket",
                "S3KeyPrefix": "output-location"
              }
            },
            "output": {
              "JobId": "861a0645d98ef88efb75477628c011c04942d9d5f58faf2703c393c8cf8c1537"
            }
          }
```

### `StartPersonTracking`

- Note:<br>End of support notice: On October 31, 2025, AWS will discontinue support for Amazon Rekognition People Pathing. After October 31, 2025, you will no longer be able to use the Rekognition People Pathing capability. For more information, visit this [blog post](https://aws.amazon.com/blogs/machine-learning/transitioning-from-amazon-rekognition-people-pathing-exploring-other-alternatives/).<br>Starts the asynchronous tracking of a person's path in a stored video.<br>Amazon Rekognition Video can track the path of people in a video stored in an Amazon S3 bucket. Use Video to specify the bucket name and the filename of the video. `StartPersonTracking` returns a job identifier (`JobId`) which you use to get the results of the operation. When label detection is finished, Amazon Rekognition publishes a completion status to the Amazon Simple Notification Service topic that you specify in `NotificationChannel`.<br>To get the results of the person detection operation, first check that the status value published to the Amazon SNS topic is `SUCCEEDED`. If so, call GetPersonTracking and pass the job identifier (`JobId`) from the initial call to `StartPersonTracking`.
- HTTP: `POST /` with `X-Amz-Target: RekognitionService.StartPersonTracking`
- CLI: `aws rekognition start-person-tracking`
- boto3: `start_person_tracking` (client `rekognition`)
- IAM actions: `rekognition:StartPersonTracking`
- Idempotent

Request (`StartPersonTrackingRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Video` | [Video](shapes-2.md#video) | yes |  | The video in which you want to detect people. The video must be stored in an Amazon S3 bucket. |
| `ClientRequestToken` | string | no | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | Idempotent token used to identify the start request. If you use the same token with multiple `StartPersonTracking` requests, the same `JobId` is returned. Use `ClientRequestToken` to prevent the same job from being accidently started more than once. |
| `NotificationChannel` | [NotificationChannel](shapes-1.md#notificationchannel) | no |  | The Amazon SNS topic ARN you want Amazon Rekognition Video to publish the completion status of the people detection operation to. The Amazon SNS topic must have a topic name that begins with AmazonRekognition if you are using the AmazonRekognitionServiceRole permissions policy. |
| `JobTag` | string | no | length 1..1024; pattern `^[a-zA-Z0-9_.\-:+=\/]+$` | An identifier you specify that's returned in the completion notification that's published to your Amazon Simple Notification Service topic. For example, you can use `JobTag` to group related jobs and identify them in the completion notification. |

Response (`StartPersonTrackingResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `JobId` | string | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | The identifier for the person detection job. Use `JobId` to identify the job in a subsequent call to `GetPersonTracking`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`IdempotentParameterMismatchException`](shapes-1.md#idempotentparametermismatchexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidS3ObjectException`](shapes-1.md#invalids3objectexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`VideoTooLargeException`](shapes-2.md#videotoolargeexception)

### `StartProjectVersion`

- Note:<br>This operation applies only to Amazon Rekognition Custom Labels.<br>Starts the running of the version of a model. Starting a model takes a while to complete. To check the current state of the model, use DescribeProjectVersions.<br>Once the model is running, you can detect custom labels in new images by calling DetectCustomLabels.<br>Note:<br>You are charged for the amount of time that the model is running. To stop a running model, call StopProjectVersion.<br>This operation requires permissions to perform the `rekognition:StartProjectVersion` action.
- HTTP: `POST /` with `X-Amz-Target: RekognitionService.StartProjectVersion`
- CLI: `aws rekognition start-project-version`
- boto3: `start_project_version` (client `rekognition`)
- IAM actions: `rekognition:StartProjectVersion`

Request (`StartProjectVersionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProjectVersionArn` | string | yes | length 20..2048; pattern `^(^arn:[a-z\d-]+:rekognition:[a-z\d-]+:\d{12}:project\/[a-zA-Z0-9_.\-]{1,255}\/version\/[a-zA-Z0-9_.\-]{1,255}\/[0-9]+$)$` | The Amazon Resource Name(ARN) of the model version that you want to start. |
| `MinInferenceUnits` | integer | yes | range 1.. | The minimum number of inference units to use. A single inference unit represents 1 hour of processing.<br>Use a higher number to increase the TPS throughput of your model. You are charged for the number of inference units that you use. |
| `MaxInferenceUnits` | integer | no | range 1.. | The maximum number of inference units to use for auto-scaling the model. If you don't specify a value, Amazon Rekognition Custom Labels doesn't auto-scale the model. |

Response (`StartProjectVersionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Status` | [ProjectVersionStatus](shapes-1.md#projectversionstatus) |  | The current running status of the model. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ResourceInUseException`](shapes-2.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

Example from the model (`smithy.api#examples` of `StartProjectVersion`, lines 14398-14409 of the model file, verbatim): To start an Amazon Rekognition Custom Labels model

```json
          {
            "title": "To start an Amazon Rekognition Custom Labels model",
            "documentation": "Starts a version of an Amazon Rekognition Custom Labels model.",
            "input": {
              "ProjectVersionArn": "arn:aws:rekognition:us-east-1:111122223333:project/my-project/version/1/1690556751958",
              "MinInferenceUnits": 1,
              "MaxInferenceUnits": 1
            },
            "output": {
              "Status": "STARTING"
            }
          }
```

### `StartSegmentDetection`

- Starts asynchronous detection of segment detection in a stored video.<br>Amazon Rekognition Video can detect segments in a video stored in an Amazon S3 bucket. Use Video to specify the bucket name and the filename of the video. `StartSegmentDetection` returns a job identifier (`JobId`) which you use to get the results of the operation. When segment detection is finished, Amazon Rekognition Video publishes a completion status to the Amazon Simple Notification Service topic that you specify in `NotificationChannel`.<br>You can use the `Filters` (StartSegmentDetectionFilters) input parameter to specify the minimum detection confidence returned in the response. Within `Filters`, use `ShotFilter` (StartShotDetectionFilter) to filter detected shots. Use `TechnicalCueFilter` (StartTechnicalCueDetectionFilter) to filter technical cues.<br>To get the results of the segment detection operation, first check that the status value published to the Amazon SNS topic is `SUCCEEDED`. if so, call GetSegmentDetection and pass the job identifier (`JobId`) from the initial call to `StartSegmentDetection`.<br>For more information, see Detecting video segments in stored video in the Amazon Rekognition Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: RekognitionService.StartSegmentDetection`
- CLI: `aws rekognition start-segment-detection`
- boto3: `start_segment_detection` (client `rekognition`)
- IAM actions: `rekognition:StartSegmentDetection`, `iam:PassRole`
- Idempotent

Request (`StartSegmentDetectionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Video` | [Video](shapes-2.md#video) | yes |  |  |
| `ClientRequestToken` | string | no | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | Idempotent token used to identify the start request. If you use the same token with multiple `StartSegmentDetection` requests, the same `JobId` is returned. Use `ClientRequestToken` to prevent the same job from being accidently started more than once. |
| `NotificationChannel` | [NotificationChannel](shapes-1.md#notificationchannel) | no |  | The ARN of the Amazon SNS topic to which you want Amazon Rekognition Video to publish the completion status of the segment detection operation. Note that the Amazon SNS topic must have a topic name that begins with AmazonRekognition if you are using the AmazonRekognitionServiceRole permissions policy to access the topic. |
| `JobTag` | string | no | length 1..1024; pattern `^[a-zA-Z0-9_.\-:+=\/]+$` | An identifier you specify that's returned in the completion notification that's published to your Amazon Simple Notification Service topic. For example, you can use `JobTag` to group related jobs and identify them in the completion notification. |
| `Filters` | [StartSegmentDetectionFilters](shapes-2.md#startsegmentdetectionfilters) | no |  | Filters for technical cue or shot detection. |
| `SegmentTypes` | list<[SegmentType](shapes-2.md#segmenttype)> | yes | length 1.. | An array of segment types to detect in the video. Valid values are TECHNICAL_CUE and SHOT. |

Response (`StartSegmentDetectionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `JobId` | string | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | Unique identifier for the segment detection job. The `JobId` is returned from `StartSegmentDetection`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`IdempotentParameterMismatchException`](shapes-1.md#idempotentparametermismatchexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidS3ObjectException`](shapes-1.md#invalids3objectexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`VideoTooLargeException`](shapes-2.md#videotoolargeexception)

### `StartStreamProcessor`

- Important:<br>Service availability notice: Streaming Video and Bulk Image Analysis is no longer available to new customers. For more information, see [Rekognition feature availability changes](https://docs.aws.amazon.com/rekognition/latest/dg/rekognition-availability-changes.html).<br>This change does not impact the availability of other Amazon Rekognition features.<br>Starts processing a stream processor. You create a stream processor by calling CreateStreamProcessor. To tell `StartStreamProcessor` which stream processor to start, use the value of the `Name` field specified in the call to `CreateStreamProcessor`.<br>If you are using a label detection stream processor to detect labels, you need to provide a `Start selector` and a `Stop selector` to determine the length of the stream processing time.
- HTTP: `POST /` with `X-Amz-Target: RekognitionService.StartStreamProcessor`
- CLI: `aws rekognition start-stream-processor`
- boto3: `start_stream_processor` (client `rekognition`)
- IAM actions: `rekognition:StartStreamProcessor`

Request (`StartStreamProcessorRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.\-]+$` | The name of the stream processor to start processing. |
| `StartSelector` | [StreamProcessingStartSelector](shapes-2.md#streamprocessingstartselector) | no |  | Specifies the starting point in the Kinesis stream to start processing. You can use the producer timestamp or the fragment number. If you use the producer timestamp, you must put the time in milliseconds. For more information about fragment numbers, see [Fragment](https://docs.aws.amazon.com/kinesisvideostreams/latest/dg/API_reader_Fragment.html).<br>This is a required parameter for label detection stream processors and should not be used to start a face search stream processor. |
| `StopSelector` | [StreamProcessingStopSelector](shapes-2.md#streamprocessingstopselector) | no |  | Specifies when to stop processing the stream. You can specify a maximum amount of time to process the video.<br>This is a required parameter for label detection stream processors and should not be used to start a face search stream processor. |

Response (`StartStreamProcessorResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SessionId` | string |  | A unique identifier for the stream processing session. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ResourceInUseException`](shapes-2.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `StartTextDetection`

- Starts asynchronous detection of text in a stored video.<br>Amazon Rekognition Video can detect text in a video stored in an Amazon S3 bucket. Use Video to specify the bucket name and the filename of the video. `StartTextDetection` returns a job identifier (`JobId`) which you use to get the results of the operation. When text detection is finished, Amazon Rekognition Video publishes a completion status to the Amazon Simple Notification Service topic that you specify in `NotificationChannel`.<br>To get the results of the text detection operation, first check that the status value published to the Amazon SNS topic is `SUCCEEDED`. if so, call GetTextDetection and pass the job identifier (`JobId`) from the initial call to `StartTextDetection`.
- HTTP: `POST /` with `X-Amz-Target: RekognitionService.StartTextDetection`
- CLI: `aws rekognition start-text-detection`
- boto3: `start_text_detection` (client `rekognition`)
- IAM actions: `rekognition:StartTextDetection`, `iam:PassRole`
- Idempotent

Request (`StartTextDetectionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Video` | [Video](shapes-2.md#video) | yes |  |  |
| `ClientRequestToken` | string | no | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | Idempotent token used to identify the start request. If you use the same token with multiple `StartTextDetection` requests, the same `JobId` is returned. Use `ClientRequestToken` to prevent the same job from being accidentaly started more than once. |
| `NotificationChannel` | [NotificationChannel](shapes-1.md#notificationchannel) | no |  |  |
| `JobTag` | string | no | length 1..1024; pattern `^[a-zA-Z0-9_.\-:+=\/]+$` | An identifier returned in the completion status published by your Amazon Simple Notification Service topic. For example, you can use `JobTag` to group related jobs and identify them in the completion notification. |
| `Filters` | [StartTextDetectionFilters](shapes-2.md#starttextdetectionfilters) | no |  | Optional parameters that let you set criteria the text must meet to be included in your response. |

Response (`StartTextDetectionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `JobId` | string | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | Identifier for the text detection job. Use `JobId` to identify the job in a subsequent call to `GetTextDetection`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`IdempotentParameterMismatchException`](shapes-1.md#idempotentparametermismatchexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidS3ObjectException`](shapes-1.md#invalids3objectexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`VideoTooLargeException`](shapes-2.md#videotoolargeexception)

### `StopProjectVersion`

- Note:<br>This operation applies only to Amazon Rekognition Custom Labels.<br>Stops a running model. The operation might take a while to complete. To check the current status, call DescribeProjectVersions. Only applies to Custom Labels projects.<br>This operation requires permissions to perform the `rekognition:StopProjectVersion` action.
- HTTP: `POST /` with `X-Amz-Target: RekognitionService.StopProjectVersion`
- CLI: `aws rekognition stop-project-version`
- boto3: `stop_project_version` (client `rekognition`)
- IAM actions: `rekognition:StopProjectVersion`

Request (`StopProjectVersionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProjectVersionArn` | string | yes | length 20..2048; pattern `^(^arn:[a-z\d-]+:rekognition:[a-z\d-]+:\d{12}:project\/[a-zA-Z0-9_.\-]{1,255}\/version\/[a-zA-Z0-9_.\-]{1,255}\/[0-9]+$)$` | The Amazon Resource Name (ARN) of the model version that you want to stop.<br>This operation requires permissions to perform the `rekognition:StopProjectVersion` action. |

Response (`StopProjectVersionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Status` | [ProjectVersionStatus](shapes-1.md#projectversionstatus) |  | The current status of the stop operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ResourceInUseException`](shapes-2.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

Example from the model (`smithy.api#examples` of `StopProjectVersion`, lines 14837-14846 of the model file, verbatim): To stop an Amazon Rekognition Custom Labels model.

```json
          {
            "title": "To stop an Amazon Rekognition Custom Labels model.",
            "documentation": "Stops a version of an Amazon Rekognition Custom Labels model.",
            "input": {
              "ProjectVersionArn": "arn:aws:rekognition:us-east-1:111122223333:project/my-project/version/1/1690556751958"
            },
            "output": {
              "Status": "STOPPING"
            }
          }
```

### `StopStreamProcessor`

- Important:<br>Service availability notice: Streaming Video and Bulk Image Analysis is no longer available to new customers. For more information, see [Rekognition feature availability changes](https://docs.aws.amazon.com/rekognition/latest/dg/rekognition-availability-changes.html).<br>This change does not impact the availability of other Amazon Rekognition features.<br>Stops a running stream processor that was created by CreateStreamProcessor.
- HTTP: `POST /` with `X-Amz-Target: RekognitionService.StopStreamProcessor`
- CLI: `aws rekognition stop-stream-processor`
- boto3: `stop_stream_processor` (client `rekognition`)
- IAM actions: `rekognition:StopStreamProcessor`

Request (`StopStreamProcessorRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.\-]+$` | The name of a stream processor created by CreateStreamProcessor. |

Response (`StopStreamProcessorResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ResourceInUseException`](shapes-2.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `TagResource`

- Adds one or more key-value tags to an Amazon Rekognition collection, stream processor, or Custom Labels model. For more information, see [Tagging AWS Resources](https://docs.aws.amazon.com/general/latest/gr/aws_tagging.html).<br>This operation requires permissions to perform the `rekognition:TagResource` action.
- HTTP: `POST /` with `X-Amz-Target: RekognitionService.TagResource`
- CLI: `aws rekognition tag-resource`
- boto3: `tag_resource` (client `rekognition`)
- IAM actions: `rekognition:TagResource`

Request (`TagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 20..2048 | Amazon Resource Name (ARN) of the model, collection, or stream processor that you want to assign the tags to. |
| `Tags` | map<string, string> | yes | length 0..200 | The key-value tags to assign to the resource. |

Response (`TagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/rekognition/service/2016-06-27/rekognition-2016-06-27.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- End of support: the model description of the operation `GetPersonTracking` says "End of support notice: On October 31, 2025, AWS will discontinue support for Amazon Rekognition People Pathing. After October 31, 2025, you will no longer be able to use the Rekognition People Pathing capability. For more information, visit this blog post.".
- End of support: the model description of the operation `StartPersonTracking` says "End of support notice: On October 31, 2025, AWS will discontinue support for Amazon Rekognition People Pathing. After October 31, 2025, you will no longer be able to use the Rekognition People Pathing capability. For more information, visit this blog post.".
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_rekognition.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Added from the actions table of the Service Authorization Reference: the "API operations defined by" entry does not list these actions, but their own entries in the actions table link to the operation's API Reference page. `StartPersonTracking`: `rekognition:StartPersonTracking` (linked to https://docs.aws.amazon.com/rekognition/latest/APIReference/API_StartPersonTracking.html).
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/rekognition/2016-06-27/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- 1 official example(s) of the operations on this page are not shown: the secret-pattern gate matched a value that is neither one of the documented AWS example credentials on its allowlist nor a value containing the uppercase placeholder marker `EXAMPLE`.
- Source: https://docs.aws.amazon.com/cli/latest/reference/rekognition/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
