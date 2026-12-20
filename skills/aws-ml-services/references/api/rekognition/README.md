# Amazon Rekognition API (rekognition)

| Name | Description | Path |
|---|---|---|
| `AssociateFaces` | Associates one or more faces with an existing UserID. | [operations-1.md](operations-1.md#associatefaces) |
| `CompareFaces` | Compares a face in the source input image with each of the 100 largest faces detected in the target input image. | [operations-1.md](operations-1.md#comparefaces) |
| `CopyProjectVersion` | Copies a version of an Amazon Rekognition Custom Labels model from a source project to a destination project. | [operations-1.md](operations-1.md#copyprojectversion) |
| `CreateCollection` | Creates a collection in an AWS Region. | [operations-1.md](operations-1.md#createcollection) |
| `CreateDataset` | Creates a new Amazon Rekognition Custom Labels dataset. | [operations-1.md](operations-1.md#createdataset) |
| `CreateFaceLivenessSession` | This API operation initiates a Face Liveness session. | [operations-1.md](operations-1.md#createfacelivenesssession) |
| `CreateProject` | Creates a new Amazon Rekognition project. | [operations-1.md](operations-1.md#createproject) |
| `CreateProjectVersion` | Creates a new version of Amazon Rekognition project (like a Custom Labels model or a custom adapter) and begins ... | [operations-1.md](operations-1.md#createprojectversion) |
| `CreateStreamProcessor` | Creates an Amazon Rekognition stream processor that you can use to detect and recognize faces or to detect labels in a ... | [operations-1.md](operations-1.md#createstreamprocessor) |
| `CreateUser` | Creates a new User within a collection specified by `CollectionId`. | [operations-1.md](operations-1.md#createuser) |
| `DeleteCollection` | Deletes the specified collection. | [operations-1.md](operations-1.md#deletecollection) |
| `DeleteDataset` | Deletes an existing Amazon Rekognition Custom Labels dataset. | [operations-1.md](operations-1.md#deletedataset) |
| `DeleteFaces` | Deletes faces from a collection. | [operations-1.md](operations-1.md#deletefaces) |
| `DeleteProject` | Deletes a Amazon Rekognition project. | [operations-1.md](operations-1.md#deleteproject) |
| `DeleteProjectPolicy` | Deletes an existing project policy. | [operations-1.md](operations-1.md#deleteprojectpolicy) |
| `DeleteProjectVersion` | Deletes a Rekognition project model or project version, like a Amazon Rekognition Custom Labels model or a custom ... | [operations-1.md](operations-1.md#deleteprojectversion) |
| `DeleteStreamProcessor` | Deletes the stream processor identified by `Name`. | [operations-1.md](operations-1.md#deletestreamprocessor) |
| `DeleteUser` | Deletes the specified UserID within the collection. | [operations-1.md](operations-1.md#deleteuser) |
| `DescribeCollection` | Describes the specified collection. | [operations-1.md](operations-1.md#describecollection) |
| `DescribeDataset` | Describes an Amazon Rekognition Custom Labels dataset. | [operations-1.md](operations-1.md#describedataset) |
| `DescribeProjectVersions` | Lists and describes the versions of an Amazon Rekognition project. | [operations-1.md](operations-1.md#describeprojectversions) |
| `DescribeProjects` | Gets information about your Rekognition projects. | [operations-1.md](operations-1.md#describeprojects) |
| `DescribeStreamProcessor` | Provides information about a stream processor created by CreateStreamProcessor. | [operations-1.md](operations-1.md#describestreamprocessor) |
| `DetectCustomLabels` | Detects custom labels in a supplied image by using an Amazon Rekognition Custom Labels model. | [operations-1.md](operations-1.md#detectcustomlabels) |
| `DetectFaces` | Detects faces within an image that is provided as input. | [operations-1.md](operations-1.md#detectfaces) |
| `DetectLabels` | Detects instances of real-world entities within an image (JPEG or PNG) provided as input. | [operations-1.md](operations-1.md#detectlabels) |
| `DetectModerationLabels` | Detects unsafe content in a specified JPEG or PNG format image. | [operations-1.md](operations-1.md#detectmoderationlabels) |
| `DetectProtectiveEquipment` | Detects Personal Protective Equipment (PPE) worn by people detected in an image. | [operations-1.md](operations-1.md#detectprotectiveequipment) |
| `DetectText` | Detects text in the input image and converts it into machine-readable text. | [operations-1.md](operations-1.md#detecttext) |
| `DisassociateFaces` | Removes the association between a `Face` supplied in an array of `FaceIds` and the User. | [operations-1.md](operations-1.md#disassociatefaces) |
| `DistributeDatasetEntries` | Distributes the entries (images) in a training dataset across the training dataset and the test dataset for a project. | [operations-1.md](operations-1.md#distributedatasetentries) |
| `GetCelebrityInfo` | Gets the name and additional information about a celebrity based on their Amazon Rekognition ID. | [operations-1.md](operations-1.md#getcelebrityinfo) |
| `GetCelebrityRecognition` | Gets the celebrity recognition results for a Amazon Rekognition Video analysis started by StartCelebrityRecognition. | [operations-1.md](operations-1.md#getcelebrityrecognition) |
| `GetContentModeration` | Gets the inappropriate, unwanted, or offensive content analysis results for a Amazon Rekognition Video analysis started ... | [operations-1.md](operations-1.md#getcontentmoderation) |
| `GetFaceDetection` | Gets face detection results for a Amazon Rekognition Video analysis started by StartFaceDetection. | [operations-1.md](operations-1.md#getfacedetection) |
| `GetFaceLivenessSessionResults` | Retrieves the results of a specific Face Liveness session. | [operations-1.md](operations-1.md#getfacelivenesssessionresults) |
| `GetFaceSearch` | Gets the face search results for Amazon Rekognition Video face search started by StartFaceSearch. | [operations-1.md](operations-1.md#getfacesearch) |
| `GetLabelDetection` | Gets the label detection results of a Amazon Rekognition Video analysis started by StartLabelDetection. | [operations-1.md](operations-1.md#getlabeldetection) |
| `GetMediaAnalysisJob` | Retrieves the results for a given media analysis job. | [operations-1.md](operations-1.md#getmediaanalysisjob) |
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `rekognition`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `rekognition`. | [shapes-2.md](shapes-2.md) |
