# QApps API (qapps)

| Name | Description | Path |
|---|---|---|
| `AssociateLibraryItemReview` | Associates a rating or review for a library item with the user submitting the request. | [operations-1.md](operations-1.md#associatelibraryitemreview) |
| `AssociateQAppWithUser` | This operation creates a link between the user's identity calling the operation and a specific Q App. | [operations-1.md](operations-1.md#associateqappwithuser) |
| `BatchCreateCategory` | Creates Categories for the Amazon Q Business application environment instance. | [operations-1.md](operations-1.md#batchcreatecategory) |
| `BatchDeleteCategory` | Deletes Categories for the Amazon Q Business application environment instance. | [operations-1.md](operations-1.md#batchdeletecategory) |
| `BatchUpdateCategory` | Updates Categories for the Amazon Q Business application environment instance. | [operations-1.md](operations-1.md#batchupdatecategory) |
| `CreateLibraryItem` | Creates a new library item for an Amazon Q App, allowing it to be discovered and used by other allowed users. | [operations-1.md](operations-1.md#createlibraryitem) |
| `CreatePresignedUrl` | Creates a presigned URL for an S3 POST operation to upload a file. | [operations-1.md](operations-1.md#createpresignedurl) |
| `CreateQApp` | Creates a new Amazon Q App based on the provided definition. | [operations-1.md](operations-1.md#createqapp) |
| `DeleteLibraryItem` | Deletes a library item for an Amazon Q App, removing it from the library so it can no longer be discovered or used by ... | [operations-1.md](operations-1.md#deletelibraryitem) |
| `DeleteQApp` | Deletes an Amazon Q App owned by the user. | [operations-1.md](operations-1.md#deleteqapp) |
| `DescribeQAppPermissions` | Describes read permissions for a Amazon Q App in Amazon Q Business application environment instance. | [operations-1.md](operations-1.md#describeqapppermissions) |
| `DisassociateLibraryItemReview` | Removes a rating or review previously submitted by the user for a library item. | [operations-1.md](operations-1.md#disassociatelibraryitemreview) |
| `DisassociateQAppFromUser` | Disassociates a Q App from a user removing the user's access to run the Q App. | [operations-1.md](operations-1.md#disassociateqappfromuser) |
| `ExportQAppSessionData` | Exports the collected data of a Q App data collection session. | [operations-1.md](operations-1.md#exportqappsessiondata) |
| `GetLibraryItem` | Retrieves details about a library item for an Amazon Q App, including its metadata, categories, ratings, and usage ... | [operations-1.md](operations-1.md#getlibraryitem) |
| `GetQApp` | Retrieves the full details of an Q App, including its definition specifying the cards and flow. | [operations-1.md](operations-1.md#getqapp) |
| `GetQAppSession` | Retrieves the current state and results for an active session of an Amazon Q App. | [operations-1.md](operations-1.md#getqappsession) |
| `GetQAppSessionMetadata` | Retrieves the current configuration of a Q App session. | [operations-1.md](operations-1.md#getqappsessionmetadata) |
| `ImportDocument` | Uploads a file that can then be used either as a default in a `FileUploadCard` from Q App definition or as a file that ... | [operations-1.md](operations-1.md#importdocument) |
| `ListCategories` | Lists the categories of a Amazon Q Business application environment instance. | [operations-1.md](operations-1.md#listcategories) |
| `ListLibraryItems` | Lists the library items for Amazon Q Apps that are published and available for users in your Amazon Web Services ... | [operations-1.md](operations-1.md#listlibraryitems) |
| `ListQAppSessionData` | Lists the collected data of a Q App data collection session. | [operations-1.md](operations-1.md#listqappsessiondata) |
| `ListQApps` | Lists the Amazon Q Apps owned by or associated with the user either because they created it or because they used it ... | [operations-1.md](operations-1.md#listqapps) |
| `ListTagsForResource` | Lists the tags associated with an Amazon Q Apps resource. | [operations-1.md](operations-1.md#listtagsforresource) |
| `PredictQApp` | Generates an Amazon Q App definition based on either a conversation or a problem statement provided as input.The ... | [operations-1.md](operations-1.md#predictqapp) |
| `StartQAppSession` | Starts a new session for an Amazon Q App, allowing inputs to be provided and the app to be run. | [operations-1.md](operations-1.md#startqappsession) |
| `StopQAppSession` | Stops an active session for an Amazon Q App.This deletes all data related to the session and makes it invalid for ... | [operations-1.md](operations-1.md#stopqappsession) |
| `TagResource` | Associates tags with an Amazon Q Apps resource. | [operations-1.md](operations-1.md#tagresource) |
| `UntagResource` | Disassociates tags from an Amazon Q Apps resource. | [operations-1.md](operations-1.md#untagresource) |
| `UpdateLibraryItem` | Updates the library item for an Amazon Q App. | [operations-1.md](operations-1.md#updatelibraryitem) |
| `UpdateLibraryItemMetadata` | Updates the verification status of a library item for an Amazon Q App. | [operations-1.md](operations-1.md#updatelibraryitemmetadata) |
| `UpdateQApp` | Updates an existing Amazon Q App, allowing modifications to its title, description, and definition. | [operations-2.md](operations-2.md#updateqapp) |
| `UpdateQAppPermissions` | Updates read permissions for a Amazon Q App in Amazon Q Business application environment instance. | [operations-2.md](operations-2.md#updateqapppermissions) |
| `UpdateQAppSession` | Updates the session for a given Q App `sessionId`. | [operations-2.md](operations-2.md#updateqappsession) |
| `UpdateQAppSessionMetadata` | Updates the configuration metadata of a session for a given Q App `sessionId`. | [operations-2.md](operations-2.md#updateqappsessionmetadata) |
| Data types | Structures, unions, enums and errors referenced by the operations of `qapps`. | [shapes-1.md](shapes-1.md) |
