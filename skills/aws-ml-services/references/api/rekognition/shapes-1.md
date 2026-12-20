---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/rekognition/service/2016-06-27/rekognition-2016-06-27.json
---

# Amazon Rekognition data types (rekognition) (part 1/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `rekognition`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/rekognition/service/2016-06-27/rekognition-2016-06-27.json#L8167-L8177 (shape `LabelDetectionFeatureName`, lines 8167-8177 of the model file, verbatim):

```json
    "com.amazonaws.rekognition#LabelDetectionFeatureName": {
      "type": "enum",
      "members": {
        "GENERAL_LABELS": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "GENERAL_LABELS"
          }
        }
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client)
- You are not authorized to perform the action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `Code` | string | no |  |  |
| `Logref` | string | no |  | A universally unique identifier (UUID) for the request. |

### AgeRange

- Kind: structure
- Structure containing the estimated age range, in years, for a face.<br>Amazon Rekognition estimates an age range for faces detected in the input image. Estimated age ranges can overlap. A face of a 5-year-old might have an estimated range of 4-6, while the face of a 6-year-old might have an estimated range of 4-8.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Low` | integer | no | range 0.. | The lowest estimated age. |
| `High` | integer | no | range 0.. | The highest estimated age. |

### AssociatedFace

- Kind: structure
- Provides face metadata for the faces that are associated to a specific UserID.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FaceId` | string | no | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | Unique identifier assigned to the face. |

### Attribute

- Kind: enum

| Value | Description |
|---|---|
| `DEFAULT` |  |
| `ALL` |  |
| `AGE_RANGE` |  |
| `BEARD` |  |
| `EMOTIONS` |  |
| `EYE_DIRECTION` |  |
| `EYEGLASSES` |  |
| `EYES_OPEN` |  |
| `GENDER` |  |
| `MOUTH_OPEN` |  |
| `MUSTACHE` |  |
| `FACE_OCCLUDED` |  |
| `SMILE` |  |
| `SUNGLASSES` |  |

### AudioMetadata

- Kind: structure
- Metadata information about an audio stream. An array of `AudioMetadata` objects for the audio streams found in a stored video is returned by GetSegmentDetection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Codec` | string | no |  | The audio codec used to encode or decode the audio stream. |
| `DurationMillis` | long | no | range 0.. | The duration of the audio stream in milliseconds. |
| `SampleRate` | long | no | range 0.. | The sample rate for the audio stream. |
| `NumberOfChannels` | long | no | range 0.. | The number of audio channels in the segment. |

### Beard

- Kind: structure
- Indicates whether or not the face has a beard, and the confidence level in the determination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | boolean | no | model default `false` | Boolean value that indicates whether the face has beard or not. |
| `Confidence` | float | no | range 0..100 | Level of confidence in the determination. |

### BlackFrame

- Kind: structure
- A filter that allows you to control the black frame detection by specifying the black levels and pixel coverage of black pixels in a frame. As videos can come from multiple sources, formats, and time periods, they may contain different standards and varying noise levels for black frames that need to be accounted for. For more information, see StartSegmentDetection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxPixelThreshold` | float | no | range 0..1 | A threshold used to determine the maximum luminance value for a pixel to be considered black. In a full color range video, luminance values range from 0-255. A pixel value of 0 is pure black, and the most strict filter. The maximum black pixel value is computed as follows: max_black_pixel_value = minimum_luminance + MaxPixelThreshold \*luminance_range.<br>For example, for a full range video with BlackPixelThreshold = 0.1, max_black_pixel_value is 0 + 0.1 \* (255-0) = 25.5.<br>The default value of MaxPixelThreshold is 0.2, which maps to a max_black_pixel_value of 51 for a full range video. You can lower this threshold to be more strict on black levels. |
| `MinCoveragePercentage` | float | no | range 0..100 | The minimum percentage of pixels in a frame that need to have a luminance below the max_black_pixel_value for a frame to be considered a black frame. Luminance is calculated using the BT.709 matrix.<br>The default value is 99, which means at least 99% of all pixels in the frame are black pixels as per the `MaxPixelThreshold` set. You can reduce this value to allow more noise on the black frame. |

### BodyPart

- Kind: enum

| Value | Description |
|---|---|
| `FACE` |  |
| `HEAD` |  |
| `LEFT_HAND` |  |
| `RIGHT_HAND` |  |

### BoundingBox

- Kind: structure
- Identifies the bounding box around the label, face, text, object of interest, or personal protective equipment. The `left` (x-coordinate) and `top` (y-coordinate) are coordinates representing the top and left sides of the bounding box. Note that the upper-left corner of the image is the origin (0,0).<br>The `top` and `left` values returned are ratios of the overall image size. For example, if the input image is 700x200 pixels, and the top-left coordinate of the bounding box is 350x50 pixels, the API returns a `left` value of 0.5 (350/700) and a `top` value of 0.25 (50/200).<br>The `width` and `height` values represent the dimensions of the bounding box as a ratio of the overall image dimension. For example, if the input image is 700x200 pixels, and the bounding box width is 70 pixels, the width returned is 0.1.<br>Note:<br>The bounding box coordinates can have negative values. For example, if Amazon Rekognition is able to detect a face that is at the image edge and is only partially visible, the service can return coordinates that are outside the image bounds and, depending on the image edge, you might get negative values or values greater than 1 for the `left` or `top` values.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Width` | float | no |  | Width of the bounding box as a ratio of the overall image width. |
| `Height` | float | no |  | Height of the bounding box as a ratio of the overall image height. |
| `Left` | float | no |  | Left coordinate of the bounding box as a ratio of overall image width. |
| `Top` | float | no |  | Top coordinate of the bounding box as a ratio of overall image height. |

### CelebrityRecognitionSortBy

- Kind: enum

| Value | Description |
|---|---|
| `ID` |  |
| `TIMESTAMP` |  |

### Challenge

- Kind: structure
- Describes the type and version of the challenge being used for the Face Liveness session.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [ChallengeType](shapes-1.md#challengetype) | yes |  | The type of the challenge being used for the Face Liveness session. |
| `Version` | string | yes | length 5..11; pattern `^(0\|[1-9]\d{0,2})\.(0\|[1-9]\d{0,2})\.(0\|[1-9]\d{0,2})$` | The version of the challenge being used for the Face Liveness session. |

### ChallengeType

- Kind: enum

| Value | Description |
|---|---|
| `FaceMovementAndLightChallenge` |  |
| `FaceMovementChallenge` |  |

### ComparedSourceImageFace

- Kind: structure
- Type that describes the face Amazon Rekognition chose to compare with the faces in the target. This contains a bounding box for the selected face and confidence level that the bounding box contains a face. Note that Amazon Rekognition selects the largest face in the source image for this comparison.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BoundingBox` | [BoundingBox](shapes-1.md#boundingbox) | no |  | Bounding box of the face. |
| `Confidence` | float | no | range 0..100 | Confidence level that the selected bounding box contains a face. |

### ConflictException

- Kind: structure (error, client)
- A User with the same Id already exists within the collection, or the update or deletion of the User caused an inconsistent state. \*\*

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `Code` | string | no |  |  |
| `Logref` | string | no |  | A universally unique identifier (UUID) for the request. |

### ConnectedHomeSettings

- Kind: structure
- Label detection settings to use on a streaming video. Defining the settings is required in the request parameter for CreateStreamProcessor. Including this setting in the `CreateStreamProcessor` request enables you to use the stream processor for label detection. You can then select what you want the stream processor to detect, such as people or pets. When the stream processor has started, one notification is sent for each object class specified. For example, if packages and pets are selected, one SNS notification is published the first time a package is detected and one SNS notification is published the first time a pet is detected, as well as an end-of-session summary.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Labels` | list<string> | yes | length 1..128 | Specifies what you want to detect in the video, such as people, packages, or pets. The current valid labels you can include in this list are: "PERSON", "PET", "PACKAGE", and "ALL". |
| `MinConfidence` | float | no | range 0..100 | The minimum confidence required to label an object in the video. |

### ConnectedHomeSettingsForUpdate

- Kind: structure
- The label detection settings you want to use in your stream processor. This includes the labels you want the stream processor to detect and the minimum confidence level allowed to label objects.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Labels` | list<string> | no | length 1..128 | Specifies what you want to detect in the video, such as people, packages, or pets. The current valid labels you can include in this list are: "PERSON", "PET", "PACKAGE", and "ALL". |
| `MinConfidence` | float | no | range 0..100 | The minimum confidence required to label an object in the video. |

### ContentClassifier

- Kind: enum

| Value | Description |
|---|---|
| `FreeOfPersonallyIdentifiableInformation` |  |
| `FreeOfAdultContent` |  |

### ContentModerationAggregateBy

- Kind: enum

| Value | Description |
|---|---|
| `TIMESTAMPS` |  |
| `SEGMENTS` |  |

### ContentModerationDetection

- Kind: structure
- Information about an inappropriate, unwanted, or offensive content label detection in a stored video.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Timestamp` | long | no | model default `0` | Time, in milliseconds from the beginning of the video, that the content moderation label was detected. Note that `Timestamp` is not guaranteed to be accurate to the individual frame where the moderated content first appears. |
| `ModerationLabel` | [ModerationLabel](shapes-1.md#moderationlabel) | no |  | The content moderation label detected by in the stored video. |
| `StartTimestampMillis` | long | no | range 0.. | The time in milliseconds defining the start of the timeline segment containing a continuously detected moderation label. |
| `EndTimestampMillis` | long | no | range 0.. | The time in milliseconds defining the end of the timeline segment containing a continuously detected moderation label. |
| `DurationMillis` | long | no | range 0.. | The time duration of a segment in milliseconds, I.e. time elapsed from StartTimestampMillis to EndTimestampMillis. |
| `ContentTypes` | list<[ContentType](shapes-1.md#contenttype)> | no | length 0..50 | A list of predicted results for the type of content an image contains. For example, the image content might be from animation, sports, or a video game. |

### ContentModerationSortBy

- Kind: enum

| Value | Description |
|---|---|
| `NAME` |  |
| `TIMESTAMP` |  |

### ContentType

- Kind: structure
- Contains information regarding the confidence and name of a detected content type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Confidence` | float | no | range 0..100 | The confidence level of the label given |
| `Name` | string | no |  | The name of the label |

### CoversBodyPart

- Kind: structure
- Information about an item of Personal Protective Equipment covering a corresponding body part. For more information, see DetectProtectiveEquipment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Confidence` | float | no | range 0..100 | The confidence that Amazon Rekognition has in the value of `Value`. |
| `Value` | boolean | no | model default `false` | True if the PPE covers the corresponding body part, otherwise false. |

### CustomLabel

- Kind: structure
- A custom label detected in an image by a call to DetectCustomLabels.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of the custom label. |
| `Confidence` | float | no | range 0..100 | The confidence that the model has in the detection of the custom label. The range is 0-100. A higher value indicates a higher confidence. |
| `Geometry` | [Geometry](shapes-1.md#geometry) | no |  | The location of the detected object on the image that corresponds to the custom label. Includes an axis aligned coarse bounding box surrounding the object and a finer grain polygon for more accurate spatial information. |

### CustomizationFeature

- Kind: enum

| Value | Description |
|---|---|
| `CONTENT_MODERATION` |  |
| `CUSTOM_LABELS` |  |

### CustomizationFeatureConfig

- Kind: structure
- Feature specific configuration for the training job. Configuration provided for the job must match the feature type parameter associated with project. If configuration and feature type do not match an InvalidParameterException is returned.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ContentModeration` | [CustomizationFeatureContentModerationConfig](shapes-1.md#customizationfeaturecontentmoderationconfig) | no |  | Configuration options for Custom Moderation training. |

### CustomizationFeatureContentModerationConfig

- Kind: structure
- Configuration options for Content Moderation training.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfidenceThreshold` | float | no | range 0..100 | The confidence level you plan to use to identify if unsafe content is present during inference. |

### DatasetChanges

- Kind: structure
- Describes updates or additions to a dataset. A Single update or addition is an entry (JSON Line) that provides information about a single image. To update an existing entry, you match the `source-ref` field of the update entry with the `source-ref` filed of the entry that you want to update. If the `source-ref` field doesn't match an existing entry, the entry is added to dataset as a new entry.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GroundTruth` | blob | yes | length 1..5242880 | A Base64-encoded binary data object containing one or JSON lines that either update the dataset or are additions to the dataset. You change a dataset by calling UpdateDatasetEntries. If you are using an AWS SDK to call `UpdateDatasetEntries`, you don't need to encode `Changes` as the SDK encodes the data for you.<br>For example JSON lines, see Image-Level labels in manifest files and and Object localization in manifest files in the Amazon Rekognition Custom Labels Developer Guide. |

### DatasetDescription

- Kind: structure
- A description for a dataset. For more information, see DescribeDataset.<br>The status fields `Status`, `StatusMessage`, and `StatusMessageCode` reflect the last operation on the dataset.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreationTimestamp` | timestamp | no |  | The Unix timestamp for the time and date that the dataset was created. |
| `LastUpdatedTimestamp` | timestamp | no |  | The Unix timestamp for the date and time that the dataset was last updated. |
| `Status` | [DatasetStatus](shapes-1.md#datasetstatus) | no |  | The status of the dataset. |
| `StatusMessage` | string | no |  | The status message for the dataset. |
| `StatusMessageCode` | [DatasetStatusMessageCode](shapes-1.md#datasetstatusmessagecode) | no |  | The status message code for the dataset operation. If a service error occurs, try the API call again later. If a client error occurs, check the input parameters to the dataset API call that failed. |
| `DatasetStats` | [DatasetStats](shapes-1.md#datasetstats) | no |  | The status message code for the dataset. |

### DatasetLabelDescription

- Kind: structure
- Describes a dataset label. For more information, see ListDatasetLabels.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LabelName` | string | no | length 1..255; pattern `^.{1,}$` | The name of the label. |
| `LabelStats` | [DatasetLabelStats](shapes-1.md#datasetlabelstats) | no |  | Statistics about the label. |

### DatasetLabelStats

- Kind: structure
- Statistics about a label used in a dataset. For more information, see DatasetLabelDescription.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EntryCount` | integer | no | range 0.. | The total number of images that use the label. |
| `BoundingBoxCount` | integer | no | range 0.. | The total number of images that have the label assigned to a bounding box. |

### DatasetMetadata

- Kind: structure
- Summary information for an Amazon Rekognition Custom Labels dataset. For more information, see ProjectDescription.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreationTimestamp` | timestamp | no |  | The Unix timestamp for the date and time that the dataset was created. |
| `DatasetType` | [DatasetType](shapes-1.md#datasettype) | no |  | The type of the dataset. |
| `DatasetArn` | string | no | length 20..2048; pattern `^(^arn:[a-z\d-]+:rekognition:[a-z\d-]+:\d{12}:project\/[a-zA-Z0-9_.\-]{1,255}\/dataset\/(train\|test)\/[0-9]+$)$` | The Amazon Resource Name (ARN) for the dataset. |
| `Status` | [DatasetStatus](shapes-1.md#datasetstatus) | no |  | The status for the dataset. |
| `StatusMessage` | string | no |  | The status message for the dataset. |
| `StatusMessageCode` | [DatasetStatusMessageCode](shapes-1.md#datasetstatusmessagecode) | no |  | The status message code for the dataset operation. If a service error occurs, try the API call again later. If a client error occurs, check the input parameters to the dataset API call that failed. |

### DatasetStats

- Kind: structure
- Provides statistics about a dataset. For more information, see DescribeDataset.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LabeledEntries` | integer | no | range 0.. | The total number of images in the dataset that have labels. |
| `TotalEntries` | integer | no | range 0.. | The total number of images in the dataset. |
| `TotalLabels` | integer | no | range 0.. | The total number of labels declared in the dataset. |
| `ErrorEntries` | integer | no | range 0.. | The total number of entries that contain at least one error. |

### DatasetStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATE_IN_PROGRESS` |  |
| `CREATE_COMPLETE` |  |
| `CREATE_FAILED` |  |
| `UPDATE_IN_PROGRESS` |  |
| `UPDATE_COMPLETE` |  |
| `UPDATE_FAILED` |  |
| `DELETE_IN_PROGRESS` |  |

### DatasetStatusMessageCode

- Kind: enum

| Value | Description |
|---|---|
| `SUCCESS` |  |
| `SERVICE_ERROR` |  |
| `CLIENT_ERROR` |  |

### DatasetType

- Kind: enum

| Value | Description |
|---|---|
| `TRAIN` |  |
| `TEST` |  |

### DetectLabelsFeatureName

- Kind: enum

| Value | Description |
|---|---|
| `GENERAL_LABELS` |  |
| `IMAGE_PROPERTIES` |  |

### DetectLabelsImageBackground

- Kind: structure
- The background of the image with regard to image quality and dominant colors.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Quality` | [DetectLabelsImageQuality](shapes-1.md#detectlabelsimagequality) | no |  | The quality of the image background as defined by brightness and sharpness. |
| `DominantColors` | list<[DominantColor](shapes-1.md#dominantcolor)> | no |  | The dominant colors found in the background of an image, defined with RGB values, CSS color name, simplified color name, and PixelPercentage (the percentage of image pixels that have a particular color). |

### DetectLabelsImageForeground

- Kind: structure
- The foreground of the image with regard to image quality and dominant colors.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Quality` | [DetectLabelsImageQuality](shapes-1.md#detectlabelsimagequality) | no |  | The quality of the image foreground as defined by brightness and sharpness. |
| `DominantColors` | list<[DominantColor](shapes-1.md#dominantcolor)> | no |  | The dominant colors found in the foreground of an image, defined with RGB values, CSS color name, simplified color name, and PixelPercentage (the percentage of image pixels that have a particular color). |

### DetectLabelsImageProperties

- Kind: structure
- Information about the quality and dominant colors of an input image. Quality and color information is returned for the entire image, foreground, and background.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Quality` | [DetectLabelsImageQuality](shapes-1.md#detectlabelsimagequality) | no |  | Information about the quality of the image foreground as defined by brightness, sharpness, and contrast. The higher the value the greater the brightness, sharpness, and contrast respectively. |
| `DominantColors` | list<[DominantColor](shapes-1.md#dominantcolor)> | no |  | Information about the dominant colors found in an image, described with RGB values, CSS color name, simplified color name, and PixelPercentage (the percentage of image pixels that have a particular color). |
| `Foreground` | [DetectLabelsImageForeground](shapes-1.md#detectlabelsimageforeground) | no |  | Information about the properties of an image’s foreground, including the foreground’s quality and dominant colors, including the quality and dominant colors of the image. |
| `Background` | [DetectLabelsImageBackground](shapes-1.md#detectlabelsimagebackground) | no |  | Information about the properties of an image’s background, including the background’s quality and dominant colors, including the quality and dominant colors of the image. |

### DetectLabelsImagePropertiesSettings

- Kind: structure
- Settings for the IMAGE_PROPERTIES feature type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxDominantColors` | integer | no | range 0..20; model default `0` | The maximum number of dominant colors to return when detecting labels in an image. The default value is 10. |

### DetectLabelsImageQuality

- Kind: structure
- The quality of an image provided for label detection, with regard to brightness, sharpness, and contrast.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Brightness` | float | no |  | The brightness of an image provided for label detection. |
| `Sharpness` | float | no |  | The sharpness of an image provided for label detection. |
| `Contrast` | float | no |  | The contrast of an image provided for label detection. |

### DetectLabelsSettings

- Kind: structure
- Settings for the DetectLabels request. Settings can include filters for both GENERAL_LABELS and IMAGE_PROPERTIES. GENERAL_LABELS filters can be inclusive or exclusive and applied to individual labels or label categories. IMAGE_PROPERTIES filters allow specification of a maximum number of dominant colors.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GeneralLabels` | [GeneralLabelsSettings](shapes-1.md#generallabelssettings) | no |  | Contains the specified filters for GENERAL_LABELS. |
| `ImageProperties` | [DetectLabelsImagePropertiesSettings](shapes-1.md#detectlabelsimagepropertiessettings) | no |  | Contains the chosen number of maximum dominant colors in an image. |

### DetectionFilter

- Kind: structure
- A set of parameters that allow you to filter out certain results from your returned results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MinConfidence` | float | no | range 0..100 | Sets the confidence of word detection. Words with detection confidence below this will be excluded from the result. Values should be between 0 and 100. The default MinConfidence is 80. |
| `MinBoundingBoxHeight` | float | no | range 0..1 | Sets the minimum height of the word bounding box. Words with bounding box heights lesser than this value will be excluded from the result. Value is relative to the video frame height. |
| `MinBoundingBoxWidth` | float | no | range 0..1 | Sets the minimum width of the word bounding box. Words with bounding boxes widths lesser than this value will be excluded from the result. Value is relative to the video frame width. |

### DisassociatedFace

- Kind: structure
- Provides face metadata for the faces that are disassociated from a specific UserID.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FaceId` | string | no | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | Unique identifier assigned to the face. |

### DistributeDataset

- Kind: structure
- A training dataset or a test dataset used in a dataset distribution operation. For more information, see DistributeDatasetEntries.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes | length 20..2048; pattern `^(^arn:[a-z\d-]+:rekognition:[a-z\d-]+:\d{12}:project\/[a-zA-Z0-9_.\-]{1,255}\/dataset\/(train\|test)\/[0-9]+$)$` | The Amazon Resource Name (ARN) of the dataset that you want to use. |

### DominantColor

- Kind: structure
- A description of the dominant colors in an image.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Red` | integer | no | range 0.. | The Red RGB value for a dominant color. |
| `Blue` | integer | no | range 0.. | The Blue RGB value for a dominant color. |
| `Green` | integer | no | range 0.. | The Green RGB value for a dominant color. |
| `HexCode` | string | no |  | The Hex code equivalent of the RGB values for a dominant color. |
| `CSSColor` | string | no |  | The CSS color name of a dominant color. |
| `SimplifiedColor` | string | no |  | One of 12 simplified color names applied to a dominant color. |
| `PixelPercent` | float | no | range 0..100 | The percentage of image pixels that have a given dominant color. |

### Emotion

- Kind: structure
- The API returns a prediction of an emotion based on a person's facial expressions, along with the confidence level for the predicted emotion. It is not a determination of the person’s internal emotional state and should not be used in such a way. For example, a person pretending to have a sad face might not be sad emotionally. The API is not intended to be used, and you may not use it, in a manner that violates the EU Artificial Intelligence Act or any other applicable law.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [EmotionName](shapes-1.md#emotionname) | no |  | Type of emotion detected. |
| `Confidence` | float | no | range 0..100 | Level of confidence in the determination. |

### EmotionName

- Kind: enum

| Value | Description |
|---|---|
| `HAPPY` |  |
| `SAD` |  |
| `ANGRY` |  |
| `CONFUSED` |  |
| `DISGUSTED` |  |
| `SURPRISED` |  |
| `CALM` |  |
| `UNKNOWN` |  |
| `FEAR` |  |

### EquipmentDetection

- Kind: structure
- Information about an item of Personal Protective Equipment (PPE) detected by DetectProtectiveEquipment. For more information, see DetectProtectiveEquipment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BoundingBox` | [BoundingBox](shapes-1.md#boundingbox) | no |  | A bounding box surrounding the item of detected PPE. |
| `Confidence` | float | no | range 0..100 | The confidence that Amazon Rekognition has that the bounding box (`BoundingBox`) contains an item of PPE. |
| `Type` | [ProtectiveEquipmentType](shapes-1.md#protectiveequipmenttype) | no |  | The type of detected PPE. |
| `CoversBodyPart` | [CoversBodyPart](shapes-1.md#coversbodypart) | no |  | Information about the body part covered by the detected PPE. |

### EyeDirection

- Kind: structure
- Indicates the direction the eyes are gazing in (independent of the head pose) as determined by its pitch and yaw.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Yaw` | float | no | range -180..180 | Value representing eye direction on the yaw axis. |
| `Pitch` | float | no | range -180..180 | Value representing eye direction on the pitch axis. |
| `Confidence` | float | no | range 0..100 | The confidence that the service has in its predicted eye direction. |

### EyeOpen

- Kind: structure
- Indicates whether or not the eyes on the face are open, and the confidence level in the determination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | boolean | no | model default `false` | Boolean value that indicates whether the eyes on the face are open. |
| `Confidence` | float | no | range 0..100 | Level of confidence in the determination. |

### Eyeglasses

- Kind: structure
- Indicates whether or not the face is wearing eye glasses, and the confidence level in the determination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | boolean | no | model default `false` | Boolean value that indicates whether the face is wearing eye glasses or not. |
| `Confidence` | float | no | range 0..100 | Level of confidence in the determination. |

### Face

- Kind: structure
- Describes the face properties such as the bounding box, face ID, image ID of the input image, and external image ID that you assigned.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FaceId` | string | no | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | Unique identifier that Amazon Rekognition assigns to the face. |
| `BoundingBox` | [BoundingBox](shapes-1.md#boundingbox) | no |  | Bounding box of the face. |
| `ImageId` | string | no | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | Unique identifier that Amazon Rekognition assigns to the input image. |
| `ExternalImageId` | string | no | length 1..255; pattern `^[a-zA-Z0-9_.\-:]+$` | Identifier that you assign to all the faces in the input image. |
| `Confidence` | float | no | range 0..100 | Confidence level that the bounding box contains a face (and not a different object such as a tree). |
| `IndexFacesModelVersion` | string | no | pattern `^[0-9\.]+$` | The version of the face detect and storage model that was used when indexing the face vector. |
| `UserId` | string | no | length 1..128; pattern `^[a-zA-Z0-9_.\-:]+$` | Unique identifier assigned to the user. |

### FaceAttributes

- Kind: enum

| Value | Description |
|---|---|
| `DEFAULT` |  |
| `ALL` |  |

### FaceMatch

- Kind: structure
- Provides face metadata. In addition, it also provides the confidence in the match of this face with the input face.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Similarity` | float | no | range 0..100 | Confidence in the match of this face with the input face. |
| `Face` | [Face](shapes-1.md#face) | no |  | Describes the face properties such as the bounding box, face ID, image ID of the source image, and external image ID that you assigned. |

### FaceOccluded

- Kind: structure
- `FaceOccluded` should return "true" with a high confidence score if a detected face’s eyes, nose, and mouth are partially captured or if they are covered by masks, dark sunglasses, cell phones, hands, or other objects. `FaceOccluded` should return "false" with a high confidence score if common occurrences that do not impact face verification are detected, such as eye glasses, lightly tinted sunglasses, strands of hair, and others.<br>You can use `FaceOccluded` to determine if an obstruction on a face negatively impacts using the image for face matching.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | boolean | no | model default `false` | True if a detected face’s eyes, nose, and mouth are partially captured or if they are covered by masks, dark sunglasses, cell phones, hands, or other objects. False if common occurrences that do not impact face verification are detected, such as eye glasses, lightly tinted sunglasses, strands of hair, and others. |
| `Confidence` | float | no | range 0..100 | The confidence that the service has detected the presence of a face occlusion. |

### FaceSearchSettings

- Kind: structure
- Input face recognition parameters for an Amazon Rekognition stream processor. Includes the collection to use for face recognition and the face attributes to detect. Defining the settings is required in the request parameter for CreateStreamProcessor.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CollectionId` | string | no | length 1..255; pattern `^[a-zA-Z0-9_.\-]+$` | The ID of a collection that contains faces that you want to search for. |
| `FaceMatchThreshold` | float | no | range 0..100 | Minimum face match confidence score that must be met to return a result for a recognized face. The default is 80. 0 is the lowest confidence. 100 is the highest confidence. Values between 0 and 100 are accepted, and values lower than 80 are set to 80. |

### FaceSearchSortBy

- Kind: enum

| Value | Description |
|---|---|
| `INDEX` |  |
| `TIMESTAMP` |  |

### FeedbackCode

- Kind: enum

| Value | Description |
|---|---|
| `FACE_NOT_VISIBLE` |  |
| `FACE_OBSTRUCTION_DETECTED` |  |
| `LOW_VIDEO_QUALITY_DETECTED` |  |
| `FACE_NOT_ALIGNED` |  |
| `EYES_CLOSED_DETECTED` |  |
| `LOW_LIGHTING_DETECTED` |  |
| `HIGH_LIGHTING_DETECTED` |  |

### FeedbackItem

- Kind: structure
- Describes a condition that was detected in the Face Liveness video and that contributed to the confidence score returned for the session.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | [FeedbackCode](shapes-1.md#feedbackcode) | yes |  | A code identifying the condition that was detected during the Face Liveness session. |
| `Message` | string | yes | length 1..512 | A human-readable description of the detected condition, suitable for displaying to an end user before they retry a Face Liveness check. Use `Code` rather than this message for programmatic decisions, because the message text can change. |

### Gender

- Kind: structure
- The predicted gender of a detected face.<br>Amazon Rekognition makes gender binary (male/female) predictions based on the physical appearance of a face in a particular image. This kind of prediction is not designed to categorize a person’s gender identity, and you shouldn't use Amazon Rekognition to make such a determination. For example, a male actor wearing a long-haired wig and earrings for a role might be predicted as female.<br>Using Amazon Rekognition to make gender binary predictions is best suited for use cases where aggregate gender distribution statistics need to be analyzed without identifying specific users. For example, the percentage of female users compared to male users on a social media platform.<br>We don't recommend using gender binary predictions to make decisions that impact an individual's rights, privacy, or access to services.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | [GenderType](shapes-1.md#gendertype) | no |  | The predicted gender of the face. |
| `Confidence` | float | no | range 0..100 | Level of confidence in the prediction. |

### GenderType

- Kind: enum

| Value | Description |
|---|---|
| `Male` |  |
| `Female` |  |

### GeneralLabelsSettings

- Kind: structure
- Contains filters for the object labels returned by DetectLabels. Filters can be inclusive, exclusive, or a combination of both and can be applied to individual labels or entire label categories. To see a list of label categories, see [Detecting Labels](https://docs.aws.amazon.com/rekognition/latest/dg/labels.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LabelInclusionFilters` | list<string> | no | length 0..100 | The labels that should be included in the return from DetectLabels. |
| `LabelExclusionFilters` | list<string> | no | length 0..100 | The labels that should be excluded from the return from DetectLabels. |
| `LabelCategoryInclusionFilters` | list<string> | no | length 0..100 | The label categories that should be included in the return from DetectLabels. |
| `LabelCategoryExclusionFilters` | list<string> | no | length 0..100 | The label categories that should be excluded from the return from DetectLabels. |

### Geometry

- Kind: structure
- Information about where an object (DetectCustomLabels) or text (DetectText) is located on an image.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BoundingBox` | [BoundingBox](shapes-1.md#boundingbox) | no |  | An axis-aligned coarse representation of the detected item's location on the image. |
| `Polygon` | list<[Point](shapes-1.md#point)> | no |  | Within the bounding box, a fine-grained polygon around the detected item. |

### GetContentModerationRequestMetadata

- Kind: structure
- Contains metadata about a content moderation request, including the SortBy and AggregateBy options.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SortBy` | [ContentModerationSortBy](shapes-1.md#contentmoderationsortby) | no |  | The sorting method chosen for a GetContentModeration request. |
| `AggregateBy` | [ContentModerationAggregateBy](shapes-1.md#contentmoderationaggregateby) | no |  | The aggregation method chosen for a GetContentModeration request. |

### GetLabelDetectionRequestMetadata

- Kind: structure
- Contains metadata about a label detection request, including the SortBy and AggregateBy options.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SortBy` | [LabelDetectionSortBy](shapes-1.md#labeldetectionsortby) | no |  | The sorting method chosen for a GetLabelDetection request. |
| `AggregateBy` | [LabelDetectionAggregateBy](shapes-1.md#labeldetectionaggregateby) | no |  | The aggregation method chosen for a GetLabelDetection request. |

### HumanLoopActivationOutput

- Kind: structure
- Shows the results of the human in the loop evaluation. If there is no HumanLoopArn, the input did not trigger human review.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HumanLoopArn` | string | no | length 0..256 | The Amazon Resource Name (ARN) of the HumanLoop created. |
| `HumanLoopActivationReasons` | list<string> | no | length 1.. | Shows if and why human review was needed. |
| `HumanLoopActivationConditionsEvaluationResults` | string | no | length 0..10240 | Shows the result of condition evaluations, including those conditions which activated a human review. |

### HumanLoopConfig

- Kind: structure
- Sets up the flow definition the image will be sent to if one of the conditions is met. You can also set certain attributes of the image before review.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HumanLoopName` | string | yes | length 1..63; pattern `^[a-z0-9](-*[a-z0-9])*$` | The name of the human review used for this image. This should be kept unique within a region. |
| `FlowDefinitionArn` | string | yes | length 0..256 | The Amazon Resource Name (ARN) of the flow definition. You can create a flow definition by using the Amazon Sagemaker [CreateFlowDefinition](https://docs.aws.amazon.com/sagemaker/latest/dg/API_CreateFlowDefinition.html) Operation. |
| `DataAttributes` | [HumanLoopDataAttributes](shapes-1.md#humanloopdataattributes) | no |  | Sets attributes of the input data. |

### HumanLoopDataAttributes

- Kind: structure
- Allows you to set attributes of the image. Currently, you can declare an image as free of personally identifiable information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ContentClassifiers` | list<[ContentClassifier](shapes-1.md#contentclassifier)> | no | length 0..256 | Sets whether the input image is free of personally identifiable information. |

### HumanLoopQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- The number of in-progress human reviews you have has exceeded the number allowed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceType` | string | no |  | The resource type. |
| `QuotaCode` | string | no |  | The quota code. |
| `ServiceCode` | string | no |  | The service code. |
| `Message` | string | no |  |  |
| `Code` | string | no |  |  |
| `Logref` | string | no |  | A universally unique identifier (UUID) for the request. |

### IdempotentParameterMismatchException

- Kind: structure (error, client)
- A `ClientRequestToken` input parameter was reused with an operation, but at least one of the other input parameters is different from the previous call to the operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `Code` | string | no |  |  |
| `Logref` | string | no |  | A universally unique identifier (UUID) for the request. |

### ImageQuality

- Kind: structure
- Identifies face image brightness and sharpness.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Brightness` | float | no |  | Value representing brightness of the face. The service returns a value between 0 and 100 (inclusive). A higher value indicates a brighter face image. |
| `Sharpness` | float | no |  | Value representing sharpness of the face. The service returns a value between 0 and 100 (inclusive). A higher value indicates a sharper face image. |

### ImageTooLargeException

- Kind: structure (error, client)
- The input image size exceeds the allowed limit. If you are calling DetectProtectiveEquipment, the image size or resolution exceeds the allowed limit. For more information, see Guidelines and quotas in Amazon Rekognition in the Amazon Rekognition Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `Code` | string | no |  |  |
| `Logref` | string | no |  | A universally unique identifier (UUID) for the request. |

### Instance

- Kind: structure
- An instance of a label returned by Amazon Rekognition Image (DetectLabels) or by Amazon Rekognition Video (GetLabelDetection).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BoundingBox` | [BoundingBox](shapes-1.md#boundingbox) | no |  | The position of the label instance on the image. |
| `Confidence` | float | no | range 0..100 | The confidence that Amazon Rekognition has in the accuracy of the bounding box. |
| `DominantColors` | list<[DominantColor](shapes-1.md#dominantcolor)> | no |  | The dominant colors found in an individual instance of a label. |

### InternalServerError

- Kind: structure (error, server)
- Amazon Rekognition experienced a service issue. Try your call again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `Code` | string | no |  |  |
| `Logref` | string | no |  | A universally unique identifier (UUID) for the request. |

### InvalidImageFormatException

- Kind: structure (error, client)
- The provided image format is not supported.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `Code` | string | no |  |  |
| `Logref` | string | no |  | A universally unique identifier (UUID) for the request. |

### InvalidManifestException

- Kind: structure (error, client)
- Indicates that a provided manifest file is empty or larger than the allowed limit.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `Code` | string | no |  |  |
| `Logref` | string | no |  | A universally unique identifier (UUID) for the request. |

### InvalidPaginationTokenException

- Kind: structure (error, client)
- Pagination token in the request is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `Code` | string | no |  |  |
| `Logref` | string | no |  | A universally unique identifier (UUID) for the request. |

### InvalidParameterException

- Kind: structure (error, client)
- Input parameter violated a constraint. Validate your parameter before calling the API operation again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `Code` | string | no |  |  |
| `Logref` | string | no |  | A universally unique identifier (UUID) for the request. |

### InvalidPolicyRevisionIdException

- Kind: structure (error, client)
- The supplied revision id for the project policy is invalid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `Code` | string | no |  |  |
| `Logref` | string | no |  | A universally unique identifier (UUID) for the request. |

### InvalidS3ObjectException

- Kind: structure (error, client)
- Amazon Rekognition is unable to access the S3 object specified in the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `Code` | string | no |  |  |
| `Logref` | string | no |  | A universally unique identifier (UUID) for the request. |

### KinesisDataStream

- Kind: structure
- The Kinesis data stream Amazon Rekognition to which the analysis results of a Amazon Rekognition stream processor are streamed. For more information, see CreateStreamProcessor in the Amazon Rekognition Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | pattern `^(^arn:([a-z\d-]+):kinesis:([a-z\d-]+):\d{12}:.+$)$` | ARN of the output Amazon Kinesis Data Streams stream. |

### KinesisVideoStream

- Kind: structure
- Kinesis video stream stream that provides the source streaming video for a Amazon Rekognition Video stream processor. For more information, see CreateStreamProcessor in the Amazon Rekognition Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | pattern `^(^arn:([a-z\d-]+):kinesisvideo:([a-z\d-]+):\d{12}:.+$)$` | ARN of the Kinesis video stream stream that streams the source video. |

### KinesisVideoStreamStartSelector

- Kind: structure
- Specifies the starting point in a Kinesis stream to start processing. You can use the producer timestamp or the fragment number. One of either producer timestamp or fragment number is required. If you use the producer timestamp, you must put the time in milliseconds. For more information about fragment numbers, see [Fragment](https://docs.aws.amazon.com/kinesisvideostreams/latest/dg/API_reader_Fragment.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProducerTimestamp` | long | no | range 0.. | The timestamp from the producer corresponding to the fragment, in milliseconds, expressed in unix time format. |
| `FragmentNumber` | string | no | length 1..128; pattern `^[0-9]+$` | The unique identifier of the fragment. This value monotonically increases based on the ingestion order. |

### KnownGender

- Kind: structure
- The known gender identity for the celebrity that matches the provided ID. The known gender identity can be Male, Female, Nonbinary, or Unlisted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [KnownGenderType](shapes-1.md#knowngendertype) | no |  | A string value of the KnownGender info about the Celebrity. |

### KnownGenderType

- Kind: enum
- A list of enum string of possible gender values that Celebrity returns.

| Value | Description |
|---|---|
| `Male` |  |
| `Female` |  |
| `Nonbinary` |  |
| `Unlisted` |  |

### Label

- Kind: structure
- Structure containing details about the detected label, including the name, detected instances, parent labels, and level of confidence.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name (label) of the object or scene. |
| `Confidence` | float | no | range 0..100 | Level of confidence. |
| `Instances` | list<[Instance](shapes-1.md#instance)> | no |  | If `Label` represents an object, `Instances` contains the bounding boxes for each instance of the detected object. Bounding boxes are returned for common object labels such as people, cars, furniture, apparel or pets. |
| `Parents` | list<[Parent](shapes-1.md#parent)> | no |  | The parent labels for a label. The response includes all ancestor labels. |
| `Aliases` | list<[LabelAlias](shapes-1.md#labelalias)> | no |  | A list of potential aliases for a given label. |
| `Categories` | list<[LabelCategory](shapes-1.md#labelcategory)> | no |  | A list of the categories associated with a given label. |

### LabelAlias

- Kind: structure
- A potential alias of for a given label.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of an alias for a given label. |

### LabelCategory

- Kind: structure
- The category that applies to a given label.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of a category that applies to a given label. |

### LabelDetection

- Kind: structure
- Information about a label detected in a video analysis request and the time the label was detected in the video.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Timestamp` | long | no | model default `0` | Time, in milliseconds from the start of the video, that the label was detected. Note that `Timestamp` is not guaranteed to be accurate to the individual frame where the label first appears. |
| `Label` | [Label](shapes-1.md#label) | no |  | Details about the detected label. |
| `StartTimestampMillis` | long | no | range 0.. | The time in milliseconds defining the start of the timeline segment containing a continuously detected label. |
| `EndTimestampMillis` | long | no | range 0.. | The time in milliseconds defining the end of the timeline segment containing a continuously detected label. |
| `DurationMillis` | long | no | range 0.. | The time duration of a segment in milliseconds, I.e. time elapsed from StartTimestampMillis to EndTimestampMillis. |

### LabelDetectionAggregateBy

- Kind: enum

| Value | Description |
|---|---|
| `TIMESTAMPS` |  |
| `SEGMENTS` |  |

### LabelDetectionFeatureName

- Kind: enum

| Value | Description |
|---|---|
| `GENERAL_LABELS` |  |

### LabelDetectionSettings

- Kind: structure
- Contains the specified filters that should be applied to a list of returned GENERAL_LABELS.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GeneralLabels` | [GeneralLabelsSettings](shapes-1.md#generallabelssettings) | no |  |  |

### LabelDetectionSortBy

- Kind: enum

| Value | Description |
|---|---|
| `NAME` |  |
| `TIMESTAMP` |  |

### Landmark

- Kind: structure
- Indicates the location of the landmark on the face.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [LandmarkType](shapes-1.md#landmarktype) | no |  | Type of landmark. |
| `X` | float | no |  | The x-coordinate of the landmark expressed as a ratio of the width of the image. The x-coordinate is measured from the left-side of the image. For example, if the image is 700 pixels wide and the x-coordinate of the landmark is at 350 pixels, this value is 0.5. |
| `Y` | float | no |  | The y-coordinate of the landmark expressed as a ratio of the height of the image. The y-coordinate is measured from the top of the image. For example, if the image height is 200 pixels and the y-coordinate of the landmark is at 50 pixels, this value is 0.25. |

### LandmarkType

- Kind: enum

| Value | Description |
|---|---|
| `eyeLeft` |  |
| `eyeRight` |  |
| `nose` |  |
| `mouthLeft` |  |
| `mouthRight` |  |
| `leftEyeBrowLeft` |  |
| `leftEyeBrowRight` |  |
| `leftEyeBrowUp` |  |
| `rightEyeBrowLeft` |  |
| `rightEyeBrowRight` |  |
| `rightEyeBrowUp` |  |
| `leftEyeLeft` |  |
| `leftEyeRight` |  |
| `leftEyeUp` |  |
| `leftEyeDown` |  |
| `rightEyeLeft` |  |
| `rightEyeRight` |  |
| `rightEyeUp` |  |
| `rightEyeDown` |  |
| `noseLeft` |  |
| `noseRight` |  |
| `mouthUp` |  |
| `mouthDown` |  |
| `leftPupil` |  |
| `rightPupil` |  |
| `upperJawlineLeft` |  |
| `midJawlineLeft` |  |
| `chinBottom` |  |
| `midJawlineRight` |  |
| `upperJawlineRight` |  |

### LimitExceededException

- Kind: structure (error, client)
- An Amazon Rekognition service limit was exceeded. For example, if you start too many jobs concurrently, subsequent calls to start operations (ex: `StartLabelDetection`) will raise a `LimitExceededException` exception (HTTP status code: 400) until the number of concurrently running jobs is below the Amazon Rekognition service limit.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `Code` | string | no |  |  |
| `Logref` | string | no |  | A universally unique identifier (UUID) for the request. |

### LivenessOutputConfig

- Kind: structure
- Contains settings that specify the location of an Amazon S3 bucket used to store the output of a Face Liveness session. Note that the S3 bucket must be located in the caller's AWS account and in the same region as the Face Liveness end-point. Additionally, the Amazon S3 object keys are auto-generated by the Face Liveness system.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Bucket` | string | yes | length 3..255; pattern `^[0-9A-Za-z\.\-_]*$` | The path to an AWS Amazon S3 bucket used to store Face Liveness session results. |
| `S3KeyPrefix` | string | no | length 0..950; pattern `^\S*$` | The prefix prepended to the output files for the Face Liveness session results. |

### LivenessSessionStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATED` |  |
| `IN_PROGRESS` |  |
| `SUCCEEDED` |  |
| `FAILED` |  |
| `EXPIRED` |  |

### MalformedPolicyDocumentException

- Kind: structure (error, client)
- The format of the project policy document that you supplied to `PutProjectPolicy` is incorrect.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `Code` | string | no |  |  |
| `Logref` | string | no |  | A universally unique identifier (UUID) for the request. |

### MediaAnalysisDetectModerationLabelsConfig

- Kind: structure
- Configuration for Moderation Labels Detection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MinConfidence` | float | no | range 0..100 | Specifies the minimum confidence level for the moderation labels to return. Amazon Rekognition doesn't return any labels with a confidence level lower than this specified value. |
| `ProjectVersion` | string | no | length 20..2048; pattern `^(^arn:[a-z\d-]+:rekognition:[a-z\d-]+:\d{12}:project\/[a-zA-Z0-9_.\-]{1,255}\/version\/[a-zA-Z0-9_.\-]{1,255}\/[0-9]+$)$` | Specifies the custom moderation model to be used during the label detection job. If not provided the pre-trained model is used. |

### MediaAnalysisJobFailureCode

- Kind: enum

| Value | Description |
|---|---|
| `INTERNAL_ERROR` |  |
| `INVALID_S3_OBJECT` |  |
| `INVALID_MANIFEST` |  |
| `INVALID_OUTPUT_CONFIG` |  |
| `INVALID_KMS_KEY` |  |
| `ACCESS_DENIED` |  |
| `RESOURCE_NOT_FOUND` |  |
| `RESOURCE_NOT_READY` |  |
| `THROTTLED` |  |

### MediaAnalysisJobFailureDetails

- Kind: structure
- Details about the error that resulted in failure of the job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | [MediaAnalysisJobFailureCode](shapes-1.md#mediaanalysisjobfailurecode) | no |  | Error code for the failed job. |
| `Message` | string | no |  | Human readable error message. |

### MediaAnalysisJobStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATED` |  |
| `QUEUED` |  |
| `IN_PROGRESS` |  |
| `SUCCEEDED` |  |
| `FAILED` |  |

### MediaAnalysisModelVersions

- Kind: structure
- Object containing information about the model versions of selected features in a given job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Moderation` | string | no |  | The Moderation base model version. |

### MediaAnalysisOperationsConfig

- Kind: structure
- Configuration options for a media analysis job. Configuration is operation-specific.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DetectModerationLabels` | [MediaAnalysisDetectModerationLabelsConfig](shapes-1.md#mediaanalysisdetectmoderationlabelsconfig) | no |  | Contains configuration options for a DetectModerationLabels job. |

### MediaAnalysisOutputConfig

- Kind: structure
- Output configuration provided in the job creation request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Bucket` | string | yes | length 3..255; pattern `^[0-9A-Za-z\.\-_]*$` | Specifies the Amazon S3 bucket to contain the output of the media analysis job. |
| `S3KeyPrefix` | string | no | length 0..800; pattern `^\S*$` | Specifies the Amazon S3 key prefix that comes after the name of the bucket you have designated for storage. |

### ModerationLabel

- Kind: structure
- Provides information about a single type of inappropriate, unwanted, or offensive content found in an image or video. Each type of moderated content has a label within a hierarchical taxonomy. For more information, see Content moderation in the Amazon Rekognition Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Confidence` | float | no | range 0..100 | Specifies the confidence that Amazon Rekognition has that the label has been correctly identified.<br>If you don't specify the `MinConfidence` parameter in the call to `DetectModerationLabels`, the operation returns labels with a confidence value greater than or equal to 50 percent. |
| `Name` | string | no |  | The label name for the type of unsafe content detected in the image. |
| `ParentName` | string | no |  | The name for the parent label. Labels at the top level of the hierarchy have the parent label `""`. |
| `TaxonomyLevel` | integer | no | range 0.. | The level of the moderation label with regard to its taxonomy, from 1 to 3. |

### MouthOpen

- Kind: structure
- Indicates whether or not the mouth on the face is open, and the confidence level in the determination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | boolean | no | model default `false` | Boolean value that indicates whether the mouth on the face is open or not. |
| `Confidence` | float | no | range 0..100 | Level of confidence in the determination. |

### Mustache

- Kind: structure
- Indicates whether or not the face has a mustache, and the confidence level in the determination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | boolean | no | model default `false` | Boolean value that indicates whether the face has mustache or not. |
| `Confidence` | float | no | range 0..100 | Level of confidence in the determination. |

### NotificationChannel

- Kind: structure
- The Amazon Simple Notification Service topic to which Amazon Rekognition publishes the completion status of a video analysis operation. For more information, see [Calling Amazon Rekognition Video operations](https://docs.aws.amazon.com/rekognition/latest/dg/api-video.html). Note that the Amazon SNS topic must have a topic name that begins with AmazonRekognition if you are using the AmazonRekognitionServiceRole permissions policy to access the topic. For more information, see [Giving access to multiple Amazon SNS topics](https://docs.aws.amazon.com/rekognition/latest/dg/api-video-roles.html#api-video-roles-all-topics).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SNSTopicArn` | string | yes | pattern `^(^arn:aws:sns:.*:\w{12}:.+$)$` | The Amazon SNS topic to which Amazon Rekognition posts the completion status. |
| `RoleArn` | string | yes | pattern `^arn:aws:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The ARN of an IAM role that gives Amazon Rekognition publishing permissions to the Amazon SNS topic. |

### OrientationCorrection

- Kind: enum

| Value | Description |
|---|---|
| `ROTATE_0` |  |
| `ROTATE_90` |  |
| `ROTATE_180` |  |
| `ROTATE_270` |  |

### OutputConfig

- Kind: structure
- The S3 bucket and folder location where training output is placed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Bucket` | string | no | length 3..255; pattern `^[0-9A-Za-z\.\-_]*$` | The S3 bucket where training output is placed. |
| `S3KeyPrefix` | string | no | length 0..1024 | The prefix applied to the training output files. |

### Parent

- Kind: structure
- A parent label for a label. A label can have 0, 1, or more parents.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of the parent label. |

### PersonTrackingSortBy

- Kind: enum

| Value | Description |
|---|---|
| `INDEX` |  |
| `TIMESTAMP` |  |

### Point

- Kind: structure
- The X and Y coordinates of a point on an image or video frame. The X and Y values are ratios of the overall image size or video resolution. For example, if an input image is 700x200 and the values are X=0.5 and Y=0.25, then the point is at the (350,50) pixel coordinate on the image.<br>An array of `Point` objects makes up a `Polygon`. A `Polygon` is returned by DetectText and by DetectCustomLabels `Polygon` represents a fine-grained polygon around a detected item. For more information, see Geometry in the Amazon Rekognition Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `X` | float | no |  | The value of the X coordinate for a point on a `Polygon`. |
| `Y` | float | no |  | The value of the Y coordinate for a point on a `Polygon`. |

### Pose

- Kind: structure
- Indicates the pose of the face as determined by its pitch, roll, and yaw.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Roll` | float | no | range -180..180 | Value representing the face rotation on the roll axis. |
| `Yaw` | float | no | range -180..180 | Value representing the face rotation on the yaw axis. |
| `Pitch` | float | no | range -180..180 | Value representing the face rotation on the pitch axis. |

### ProjectAutoUpdate

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### ProjectDescription

- Kind: structure
- A description of an Amazon Rekognition Custom Labels project. For more information, see DescribeProjects.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProjectArn` | string | no | length 20..2048; pattern `^(^arn:[a-z\d-]+:rekognition:[a-z\d-]+:\d{12}:project\/[a-zA-Z0-9_.\-]{1,255}\/[0-9]+$)$` | The Amazon Resource Name (ARN) of the project. |
| `CreationTimestamp` | timestamp | no |  | The Unix timestamp for the date and time that the project was created. |
| `Status` | [ProjectStatus](shapes-1.md#projectstatus) | no |  | The current status of the project. |
| `Datasets` | list<[DatasetMetadata](shapes-1.md#datasetmetadata)> | no |  | Information about the training and test datasets in the project. |
| `Feature` | [CustomizationFeature](shapes-1.md#customizationfeature) | no |  | Specifies the project that is being customized. |
| `AutoUpdate` | [ProjectAutoUpdate](shapes-1.md#projectautoupdate) | no |  | Indicates whether automatic retraining will be attempted for the versions of the project. Applies only to adapters. |

### ProjectPolicy

- Kind: structure
- Describes a project policy in the response from ListProjectPolicies.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProjectArn` | string | no | length 20..2048; pattern `^(^arn:[a-z\d-]+:rekognition:[a-z\d-]+:\d{12}:project\/[a-zA-Z0-9_.\-]{1,255}\/[0-9]+$)$` | The Amazon Resource Name (ARN) of the project to which the project policy is attached. |
| `PolicyName` | string | no | length 1..128; pattern `^[a-zA-Z0-9_.\-]+$` | The name of the project policy. |
| `PolicyRevisionId` | string | no | length 0..64; pattern `^[0-9A-Fa-f]+$` | The revision ID of the project policy. |
| `PolicyDocument` | string | no | length 1..2000; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]+$` | The JSON document for the project policy. |
| `CreationTimestamp` | timestamp | no |  | The Unix datetime for the creation of the project policy. |
| `LastUpdatedTimestamp` | timestamp | no |  | The Unix datetime for when the project policy was last updated. |

### ProjectStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `CREATED` |  |
| `DELETING` |  |

### ProjectVersionStatus

- Kind: enum

| Value | Description |
|---|---|
| `TRAINING_IN_PROGRESS` |  |
| `TRAINING_COMPLETED` |  |
| `TRAINING_FAILED` |  |
| `STARTING` |  |
| `RUNNING` |  |
| `FAILED` |  |
| `STOPPING` |  |
| `STOPPED` |  |
| `DELETING` |  |
| `COPYING_IN_PROGRESS` |  |
| `COPYING_COMPLETED` |  |
| `COPYING_FAILED` |  |
| `DEPRECATED` |  |
| `EXPIRED` |  |

### ProtectiveEquipmentBodyPart

- Kind: structure
- Information about a body part detected by DetectProtectiveEquipment that contains PPE. An array of `ProtectiveEquipmentBodyPart` objects is returned for each person detected by `DetectProtectiveEquipment`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | [BodyPart](shapes-1.md#bodypart) | no |  | The detected body part. |
| `Confidence` | float | no | range 0..100 | The confidence that Amazon Rekognition has in the detection accuracy of the detected body part. |
| `EquipmentDetections` | list<[EquipmentDetection](shapes-1.md#equipmentdetection)> | no |  | An array of Personal Protective Equipment items detected around a body part. |

### ProtectiveEquipmentPerson

- Kind: structure
- A person detected by a call to DetectProtectiveEquipment. The API returns all persons detected in the input image in an array of `ProtectiveEquipmentPerson` objects.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BodyParts` | list<[ProtectiveEquipmentBodyPart](shapes-1.md#protectiveequipmentbodypart)> | no |  | An array of body parts detected on a person's body (including body parts without PPE). |
| `BoundingBox` | [BoundingBox](shapes-1.md#boundingbox) | no |  | A bounding box around the detected person. |
| `Confidence` | float | no | range 0..100 | The confidence that Amazon Rekognition has that the bounding box contains a person. |
| `Id` | integer | no | range 0.. | The identifier for the detected person. The identifier is only unique for a single call to `DetectProtectiveEquipment`. |

### ProtectiveEquipmentSummarizationAttributes

- Kind: structure
- Specifies summary attributes to return from a call to DetectProtectiveEquipment. You can specify which types of PPE to summarize. You can also specify a minimum confidence value for detections. Summary information is returned in the `Summary` (ProtectiveEquipmentSummary) field of the response from `DetectProtectiveEquipment`. The summary includes which persons in an image were detected wearing the requested types of person protective equipment (PPE), which persons were detected as not wearing PPE, and the persons in which a determination could not be made. For more information, see ProtectiveEquipmentSummary.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MinConfidence` | float | yes | range 0..100 | The minimum confidence level for which you want summary information. The confidence level applies to person detection, body part detection, equipment detection, and body part coverage. Amazon Rekognition doesn't return summary information with a confidence than this specified value. There isn't a default value.<br>Specify a `MinConfidence` value that is between 50-100% as `DetectProtectiveEquipment` returns predictions only where the detection confidence is between 50% - 100%. If you specify a value that is less than 50%, the results are the same specifying a value of 50%. |
| `RequiredEquipmentTypes` | list<[ProtectiveEquipmentType](shapes-1.md#protectiveequipmenttype)> | yes |  | An array of personal protective equipment types for which you want summary information. If a person is detected wearing a required requipment type, the person's ID is added to the `PersonsWithRequiredEquipment` array field returned in ProtectiveEquipmentSummary by `DetectProtectiveEquipment`. |

### ProtectiveEquipmentSummary

- Kind: structure
- Summary information for required items of personal protective equipment (PPE) detected on persons by a call to DetectProtectiveEquipment. You specify the required type of PPE in the `SummarizationAttributes` (ProtectiveEquipmentSummarizationAttributes) input parameter. The summary includes which persons were detected wearing the required personal protective equipment (`PersonsWithRequiredEquipment`), which persons were detected as not wearing the required PPE (`PersonsWithoutRequiredEquipment`), and the persons in which a determination could not be made (`PersonsIndeterminate`).<br>To get a total for each category, use the size of the field array. For example, to find out how many people were detected as wearing the specified PPE, use the size of the `PersonsWithRequiredEquipment` array. If you want to find out more about a person, such as the location (BoundingBox) of the person on the image, use the person ID in each array element. Each person ID matches the ID field of a ProtectiveEquipmentPerson object returned in the `Persons` array by `DetectProtectiveEquipment`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PersonsWithRequiredEquipment` | list<integer> | no |  | An array of IDs for persons who are wearing detected personal protective equipment. |
| `PersonsWithoutRequiredEquipment` | list<integer> | no |  | An array of IDs for persons who are not wearing all of the types of PPE specified in the `RequiredEquipmentTypes` field of the detected personal protective equipment. |
| `PersonsIndeterminate` | list<integer> | no |  | An array of IDs for persons where it was not possible to determine if they are wearing personal protective equipment. |

### ProtectiveEquipmentType

- Kind: enum

| Value | Description |
|---|---|
| `FACE_COVER` |  |
| `HAND_COVER` |  |
| `HEAD_COVER` |  |

### ProvisionedThroughputExceededException

- Kind: structure (error, client)
- The number of requests exceeded your throughput limit. If you want to increase this limit, contact Amazon Rekognition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `Code` | string | no |  |  |
| `Logref` | string | no |  | A universally unique identifier (UUID) for the request. |

### QualityFilter

- Kind: enum

| Value | Description |
|---|---|
| `NONE` |  |
| `AUTO` |  |
| `LOW` |  |
| `MEDIUM` |  |
| `HIGH` |  |

### Reason

- Kind: enum

| Value | Description |
|---|---|
| `EXCEEDS_MAX_FACES` |  |
| `EXTREME_POSE` |  |
| `LOW_BRIGHTNESS` |  |
| `LOW_SHARPNESS` |  |
| `LOW_CONFIDENCE` |  |
| `SMALL_BOUNDING_BOX` |  |
| `LOW_FACE_QUALITY` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/rekognition/service/2016-06-27/rekognition-2016-06-27.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
