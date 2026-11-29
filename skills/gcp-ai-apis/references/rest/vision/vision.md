---
source:
  - https://vision.googleapis.com/$discovery/rest?version=v1
  - https://vision.googleapis.com/$discovery/rest?version=v1p2beta1
  - https://vision.googleapis.com/$discovery/rest?version=v1p1beta1
---

# Cloud Vision API REST API (vision)

## Signature / Usage

Base URL: `https://vision.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `vision.files.annotate`

- Versions: v1, v1p2beta1, v1p1beta1
- `POST https://vision.googleapis.com/v1/files:annotate`
- Service that performs image detection and annotation for a batch of files. Now only "application/pdf", "image/tiff" and "image/gif" are supported. This service will extract at most 5 (customers can specify which 5 in AnnotateFileRequest.pages) frames (gif) or pages (pdf or tiff) from each file provided and perform detection and annotation for each image extracted.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-vision`
- Request: [`BatchAnnotateFilesRequest` (v1)](../../rest-schemas/vision/vision-1.md#batchannotatefilesrequest), [`GoogleCloudVisionV1p2beta1BatchAnnotateFilesRequest` (v1p2beta1)](../../rest-schemas/vision/vision-1.md#googlecloudvisionv1p2beta1batchannotatefilesrequest), [`GoogleCloudVisionV1p1beta1BatchAnnotateFilesRequest` (v1p1beta1)](../../rest-schemas/vision/vision-1.md#googlecloudvisionv1p1beta1batchannotatefilesrequest); Response: [`BatchAnnotateFilesResponse` (v1)](../../rest-schemas/vision/vision-1.md#batchannotatefilesresponse), [`GoogleCloudVisionV1p2beta1BatchAnnotateFilesResponse` (v1p2beta1)](../../rest-schemas/vision/vision-1.md#googlecloudvisionv1p2beta1batchannotatefilesresponse), [`GoogleCloudVisionV1p1beta1BatchAnnotateFilesResponse` (v1p1beta1)](../../rest-schemas/vision/vision-1.md#googlecloudvisionv1p1beta1batchannotatefilesresponse)

### `vision.files.asyncBatchAnnotate`

- Versions: v1, v1p2beta1, v1p1beta1
- `POST https://vision.googleapis.com/v1/files:asyncBatchAnnotate`
- Run asynchronous image detection and annotation for a list of generic files, such as PDF files, which may contain multiple pages and multiple images per page. Progress and results can be retrieved through the `google.longrunning.Operations` interface. `Operation.metadata` contains `OperationMetadata` (metadata). `Operation.response` contains `AsyncBatchAnnotateFilesResponse` (results).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-vision`
- Request: [`AsyncBatchAnnotateFilesRequest` (v1)](../../rest-schemas/vision/vision-1.md#asyncbatchannotatefilesrequest), [`GoogleCloudVisionV1p2beta1AsyncBatchAnnotateFilesRequest` (v1p2beta1)](../../rest-schemas/vision/vision-1.md#googlecloudvisionv1p2beta1asyncbatchannotatefilesrequest), [`GoogleCloudVisionV1p1beta1AsyncBatchAnnotateFilesRequest` (v1p1beta1)](../../rest-schemas/vision/vision-1.md#googlecloudvisionv1p1beta1asyncbatchannotatefilesrequest); Response: `Operation`

### `vision.images.annotate`

- Versions: v1, v1p2beta1, v1p1beta1
- `POST https://vision.googleapis.com/v1/images:annotate`
- Run image detection and annotation for a batch of images.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-vision`
- Request: [`BatchAnnotateImagesRequest` (v1)](../../rest-schemas/vision/vision-1.md#batchannotateimagesrequest), [`GoogleCloudVisionV1p2beta1BatchAnnotateImagesRequest` (v1p2beta1)](../../rest-schemas/vision/vision-1.md#googlecloudvisionv1p2beta1batchannotateimagesrequest), [`GoogleCloudVisionV1p1beta1BatchAnnotateImagesRequest` (v1p1beta1)](../../rest-schemas/vision/vision-1.md#googlecloudvisionv1p1beta1batchannotateimagesrequest); Response: [`BatchAnnotateImagesResponse` (v1)](../../rest-schemas/vision/vision-1.md#batchannotateimagesresponse), [`GoogleCloudVisionV1p2beta1BatchAnnotateImagesResponse` (v1p2beta1)](../../rest-schemas/vision/vision-1.md#googlecloudvisionv1p2beta1batchannotateimagesresponse), [`GoogleCloudVisionV1p1beta1BatchAnnotateImagesResponse` (v1p1beta1)](../../rest-schemas/vision/vision-1.md#googlecloudvisionv1p1beta1batchannotateimagesresponse)

### `vision.images.asyncBatchAnnotate`

- Versions: v1, v1p2beta1, v1p1beta1
- `POST https://vision.googleapis.com/v1/images:asyncBatchAnnotate`
- Run asynchronous image detection and annotation for a list of images. Progress and results can be retrieved through the `google.longrunning.Operations` interface. `Operation.metadata` contains `OperationMetadata` (metadata). `Operation.response` contains `AsyncBatchAnnotateImagesResponse` (results). This service will write image annotation outputs to json files in customer GCS bucket, each json file containing BatchAnnotateImagesResponse proto.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-vision`
- Request: [`AsyncBatchAnnotateImagesRequest` (v1)](../../rest-schemas/vision/vision-1.md#asyncbatchannotateimagesrequest), [`GoogleCloudVisionV1p2beta1AsyncBatchAnnotateImagesRequest` (v1p2beta1)](../../rest-schemas/vision/vision-1.md#googlecloudvisionv1p2beta1asyncbatchannotateimagesrequest), [`GoogleCloudVisionV1p1beta1AsyncBatchAnnotateImagesRequest` (v1p1beta1)](../../rest-schemas/vision/vision-1.md#googlecloudvisionv1p1beta1asyncbatchannotateimagesrequest); Response: `Operation`

### `vision.locations.operations.get`

- Versions: v1
- `GET https://vision.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-vision`
- Request: —; Response: `Operation`

### `vision.operations.cancel`

- Versions: v1
- `POST https://vision.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-vision`
- Request: `CancelOperationRequest`; Response: `Empty`

### `vision.operations.delete`

- Versions: v1
- `DELETE https://vision.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-vision`
- Request: —; Response: `Empty`

### `vision.operations.get`

- Versions: v1
- `GET https://vision.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-vision`
- Request: —; Response: `Operation`

### `vision.operations.list`

- Versions: v1
- `GET https://vision.googleapis.com/v1/{+name}`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-vision`
- Request: —; Response: `ListOperationsResponse`

### `vision.projects.files.annotate`

- Versions: v1, v1p2beta1, v1p1beta1
- `POST https://vision.googleapis.com/v1/{+parent}/files:annotate`
- Service that performs image detection and annotation for a batch of files. Now only "application/pdf", "image/tiff" and "image/gif" are supported. This service will extract at most 5 (customers can specify which 5 in AnnotateFileRequest.pages) frames (gif) or pages (pdf or tiff) from each file provided and perform detection and annotation for each image extracted.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-vision`
- Request: [`BatchAnnotateFilesRequest` (v1)](../../rest-schemas/vision/vision-1.md#batchannotatefilesrequest), [`GoogleCloudVisionV1p2beta1BatchAnnotateFilesRequest` (v1p2beta1)](../../rest-schemas/vision/vision-1.md#googlecloudvisionv1p2beta1batchannotatefilesrequest), [`GoogleCloudVisionV1p1beta1BatchAnnotateFilesRequest` (v1p1beta1)](../../rest-schemas/vision/vision-1.md#googlecloudvisionv1p1beta1batchannotatefilesrequest); Response: [`BatchAnnotateFilesResponse` (v1)](../../rest-schemas/vision/vision-1.md#batchannotatefilesresponse), [`GoogleCloudVisionV1p2beta1BatchAnnotateFilesResponse` (v1p2beta1)](../../rest-schemas/vision/vision-1.md#googlecloudvisionv1p2beta1batchannotatefilesresponse), [`GoogleCloudVisionV1p1beta1BatchAnnotateFilesResponse` (v1p1beta1)](../../rest-schemas/vision/vision-1.md#googlecloudvisionv1p1beta1batchannotatefilesresponse)

### `vision.projects.files.asyncBatchAnnotate`

- Versions: v1, v1p2beta1, v1p1beta1
- `POST https://vision.googleapis.com/v1/{+parent}/files:asyncBatchAnnotate`
- Run asynchronous image detection and annotation for a list of generic files, such as PDF files, which may contain multiple pages and multiple images per page. Progress and results can be retrieved through the `google.longrunning.Operations` interface. `Operation.metadata` contains `OperationMetadata` (metadata). `Operation.response` contains `AsyncBatchAnnotateFilesResponse` (results).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-vision`
- Request: [`AsyncBatchAnnotateFilesRequest` (v1)](../../rest-schemas/vision/vision-1.md#asyncbatchannotatefilesrequest), [`GoogleCloudVisionV1p2beta1AsyncBatchAnnotateFilesRequest` (v1p2beta1)](../../rest-schemas/vision/vision-1.md#googlecloudvisionv1p2beta1asyncbatchannotatefilesrequest), [`GoogleCloudVisionV1p1beta1AsyncBatchAnnotateFilesRequest` (v1p1beta1)](../../rest-schemas/vision/vision-1.md#googlecloudvisionv1p1beta1asyncbatchannotatefilesrequest); Response: `Operation`

### `vision.projects.images.annotate`

- Versions: v1, v1p2beta1, v1p1beta1
- `POST https://vision.googleapis.com/v1/{+parent}/images:annotate`
- Run image detection and annotation for a batch of images.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-vision`
- Request: [`BatchAnnotateImagesRequest` (v1)](../../rest-schemas/vision/vision-1.md#batchannotateimagesrequest), [`GoogleCloudVisionV1p2beta1BatchAnnotateImagesRequest` (v1p2beta1)](../../rest-schemas/vision/vision-1.md#googlecloudvisionv1p2beta1batchannotateimagesrequest), [`GoogleCloudVisionV1p1beta1BatchAnnotateImagesRequest` (v1p1beta1)](../../rest-schemas/vision/vision-1.md#googlecloudvisionv1p1beta1batchannotateimagesrequest); Response: [`BatchAnnotateImagesResponse` (v1)](../../rest-schemas/vision/vision-1.md#batchannotateimagesresponse), [`GoogleCloudVisionV1p2beta1BatchAnnotateImagesResponse` (v1p2beta1)](../../rest-schemas/vision/vision-1.md#googlecloudvisionv1p2beta1batchannotateimagesresponse), [`GoogleCloudVisionV1p1beta1BatchAnnotateImagesResponse` (v1p1beta1)](../../rest-schemas/vision/vision-1.md#googlecloudvisionv1p1beta1batchannotateimagesresponse)

### `vision.projects.images.asyncBatchAnnotate`

- Versions: v1, v1p2beta1, v1p1beta1
- `POST https://vision.googleapis.com/v1/{+parent}/images:asyncBatchAnnotate`
- Run asynchronous image detection and annotation for a list of images. Progress and results can be retrieved through the `google.longrunning.Operations` interface. `Operation.metadata` contains `OperationMetadata` (metadata). `Operation.response` contains `AsyncBatchAnnotateImagesResponse` (results). This service will write image annotation outputs to json files in customer GCS bucket, each json file containing BatchAnnotateImagesResponse proto.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-vision`
- Request: [`AsyncBatchAnnotateImagesRequest` (v1)](../../rest-schemas/vision/vision-1.md#asyncbatchannotateimagesrequest), [`GoogleCloudVisionV1p2beta1AsyncBatchAnnotateImagesRequest` (v1p2beta1)](../../rest-schemas/vision/vision-1.md#googlecloudvisionv1p2beta1asyncbatchannotateimagesrequest), [`GoogleCloudVisionV1p1beta1AsyncBatchAnnotateImagesRequest` (v1p1beta1)](../../rest-schemas/vision/vision-1.md#googlecloudvisionv1p1beta1asyncbatchannotateimagesrequest); Response: `Operation`

### `vision.projects.locations.files.annotate`

- Versions: v1, v1p2beta1, v1p1beta1
- `POST https://vision.googleapis.com/v1/{+parent}/files:annotate`
- Service that performs image detection and annotation for a batch of files. Now only "application/pdf", "image/tiff" and "image/gif" are supported. This service will extract at most 5 (customers can specify which 5 in AnnotateFileRequest.pages) frames (gif) or pages (pdf or tiff) from each file provided and perform detection and annotation for each image extracted.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-vision`
- Request: [`BatchAnnotateFilesRequest` (v1)](../../rest-schemas/vision/vision-1.md#batchannotatefilesrequest), [`GoogleCloudVisionV1p2beta1BatchAnnotateFilesRequest` (v1p2beta1)](../../rest-schemas/vision/vision-1.md#googlecloudvisionv1p2beta1batchannotatefilesrequest), [`GoogleCloudVisionV1p1beta1BatchAnnotateFilesRequest` (v1p1beta1)](../../rest-schemas/vision/vision-1.md#googlecloudvisionv1p1beta1batchannotatefilesrequest); Response: [`BatchAnnotateFilesResponse` (v1)](../../rest-schemas/vision/vision-1.md#batchannotatefilesresponse), [`GoogleCloudVisionV1p2beta1BatchAnnotateFilesResponse` (v1p2beta1)](../../rest-schemas/vision/vision-1.md#googlecloudvisionv1p2beta1batchannotatefilesresponse), [`GoogleCloudVisionV1p1beta1BatchAnnotateFilesResponse` (v1p1beta1)](../../rest-schemas/vision/vision-1.md#googlecloudvisionv1p1beta1batchannotatefilesresponse)

### `vision.projects.locations.files.asyncBatchAnnotate`

- Versions: v1, v1p2beta1, v1p1beta1
- `POST https://vision.googleapis.com/v1/{+parent}/files:asyncBatchAnnotate`
- Run asynchronous image detection and annotation for a list of generic files, such as PDF files, which may contain multiple pages and multiple images per page. Progress and results can be retrieved through the `google.longrunning.Operations` interface. `Operation.metadata` contains `OperationMetadata` (metadata). `Operation.response` contains `AsyncBatchAnnotateFilesResponse` (results).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-vision`
- Request: [`AsyncBatchAnnotateFilesRequest` (v1)](../../rest-schemas/vision/vision-1.md#asyncbatchannotatefilesrequest), [`GoogleCloudVisionV1p2beta1AsyncBatchAnnotateFilesRequest` (v1p2beta1)](../../rest-schemas/vision/vision-1.md#googlecloudvisionv1p2beta1asyncbatchannotatefilesrequest), [`GoogleCloudVisionV1p1beta1AsyncBatchAnnotateFilesRequest` (v1p1beta1)](../../rest-schemas/vision/vision-1.md#googlecloudvisionv1p1beta1asyncbatchannotatefilesrequest); Response: `Operation`

### `vision.projects.locations.images.annotate`

- Versions: v1, v1p2beta1, v1p1beta1
- `POST https://vision.googleapis.com/v1/{+parent}/images:annotate`
- Run image detection and annotation for a batch of images.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-vision`
- Request: [`BatchAnnotateImagesRequest` (v1)](../../rest-schemas/vision/vision-1.md#batchannotateimagesrequest), [`GoogleCloudVisionV1p2beta1BatchAnnotateImagesRequest` (v1p2beta1)](../../rest-schemas/vision/vision-1.md#googlecloudvisionv1p2beta1batchannotateimagesrequest), [`GoogleCloudVisionV1p1beta1BatchAnnotateImagesRequest` (v1p1beta1)](../../rest-schemas/vision/vision-1.md#googlecloudvisionv1p1beta1batchannotateimagesrequest); Response: [`BatchAnnotateImagesResponse` (v1)](../../rest-schemas/vision/vision-1.md#batchannotateimagesresponse), [`GoogleCloudVisionV1p2beta1BatchAnnotateImagesResponse` (v1p2beta1)](../../rest-schemas/vision/vision-1.md#googlecloudvisionv1p2beta1batchannotateimagesresponse), [`GoogleCloudVisionV1p1beta1BatchAnnotateImagesResponse` (v1p1beta1)](../../rest-schemas/vision/vision-1.md#googlecloudvisionv1p1beta1batchannotateimagesresponse)

### `vision.projects.locations.images.asyncBatchAnnotate`

- Versions: v1, v1p2beta1, v1p1beta1
- `POST https://vision.googleapis.com/v1/{+parent}/images:asyncBatchAnnotate`
- Run asynchronous image detection and annotation for a list of images. Progress and results can be retrieved through the `google.longrunning.Operations` interface. `Operation.metadata` contains `OperationMetadata` (metadata). `Operation.response` contains `AsyncBatchAnnotateImagesResponse` (results). This service will write image annotation outputs to json files in customer GCS bucket, each json file containing BatchAnnotateImagesResponse proto.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-vision`
- Request: [`AsyncBatchAnnotateImagesRequest` (v1)](../../rest-schemas/vision/vision-1.md#asyncbatchannotateimagesrequest), [`GoogleCloudVisionV1p2beta1AsyncBatchAnnotateImagesRequest` (v1p2beta1)](../../rest-schemas/vision/vision-1.md#googlecloudvisionv1p2beta1asyncbatchannotateimagesrequest), [`GoogleCloudVisionV1p1beta1AsyncBatchAnnotateImagesRequest` (v1p1beta1)](../../rest-schemas/vision/vision-1.md#googlecloudvisionv1p1beta1asyncbatchannotateimagesrequest); Response: `Operation`

### `vision.projects.locations.operations.get`

- Versions: v1
- `GET https://vision.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-vision`
- Request: —; Response: `Operation`

### `vision.projects.locations.productSets.addProduct`

- Versions: v1
- `POST https://vision.googleapis.com/v1/{+name}:addProduct`
- Adds a Product to the specified ProductSet. If the Product is already present, no change is made. One Product can be added to at most 100 ProductSets. Possible errors: \* Returns NOT_FOUND if the Product or the ProductSet doesn't exist.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-vision`
- Request: `AddProductToProductSetRequest`; Response: `Empty`

### `vision.projects.locations.productSets.create`

- Versions: v1
- `POST https://vision.googleapis.com/v1/{+parent}/productSets`
- Creates and returns a new ProductSet resource. Possible errors: \* Returns INVALID_ARGUMENT if display_name is missing, or is longer than 4096 characters.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-vision`
- Request: `ProductSet`; Response: `ProductSet`

### `vision.projects.locations.productSets.delete`

- Versions: v1
- `DELETE https://vision.googleapis.com/v1/{+name}`
- Permanently deletes a ProductSet. Products and ReferenceImages in the ProductSet are not deleted. The actual image files are not deleted from Google Cloud Storage.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-vision`
- Request: —; Response: `Empty`

### `vision.projects.locations.productSets.get`

- Versions: v1
- `GET https://vision.googleapis.com/v1/{+name}`
- Gets information associated with a ProductSet. Possible errors: \* Returns NOT_FOUND if the ProductSet does not exist.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-vision`
- Request: —; Response: `ProductSet`

### `vision.projects.locations.productSets.import`

- Versions: v1
- `POST https://vision.googleapis.com/v1/{+parent}/productSets:import`
- Asynchronous API that imports a list of reference images to specified product sets based on a list of image information. The google.longrunning.Operation API can be used to keep track of the progress and results of the request. `Operation.metadata` contains `BatchOperationMetadata`. (progress) `Operation.response` contains `ImportProductSetsResponse`. (results) The input source of this method is a csv file on Google Cloud Storage. For the format of the csv file please see ImportProductSetsGcsSource.csv_file_uri.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-vision`
- Request: `ImportProductSetsRequest`; Response: `Operation`

### `vision.projects.locations.productSets.list`

- Versions: v1
- `GET https://vision.googleapis.com/v1/{+parent}/productSets`
- Lists ProductSets in an unspecified order. Possible errors: \* Returns INVALID_ARGUMENT if page_size is greater than 100, or less than 1.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-vision`
- Request: —; Response: `ListProductSetsResponse`

### `vision.projects.locations.productSets.patch`

- Versions: v1
- `PATCH https://vision.googleapis.com/v1/{+name}`
- Makes changes to a ProductSet resource. Only display_name can be updated currently. Possible errors: \* Returns NOT_FOUND if the ProductSet does not exist. \* Returns INVALID_ARGUMENT if display_name is present in update_mask but missing from the request or longer than 4096 characters.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-vision`
- Request: `ProductSet`; Response: `ProductSet`

### `vision.projects.locations.productSets.products.list`

- Versions: v1
- `GET https://vision.googleapis.com/v1/{+name}/products`
- Lists the Products in a ProductSet, in an unspecified order. If the ProductSet does not exist, the products field of the response will be empty. Possible errors: \* Returns INVALID_ARGUMENT if page_size is greater than 100 or less than 1.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-vision`
- Request: —; Response: `ListProductsInProductSetResponse`

### `vision.projects.locations.productSets.removeProduct`

- Versions: v1
- `POST https://vision.googleapis.com/v1/{+name}:removeProduct`
- Removes a Product from the specified ProductSet.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-vision`
- Request: `RemoveProductFromProductSetRequest`; Response: `Empty`

### `vision.projects.locations.products.create`

- Versions: v1
- `POST https://vision.googleapis.com/v1/{+parent}/products`
- Creates and returns a new product resource. Possible errors: \* Returns INVALID_ARGUMENT if display_name is missing or longer than 4096 characters. \* Returns INVALID_ARGUMENT if description is longer than 4096 characters. \* Returns INVALID_ARGUMENT if product_category is missing or invalid.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-vision`
- Request: `Product`; Response: `Product`

### `vision.projects.locations.products.delete`

- Versions: v1
- `DELETE https://vision.googleapis.com/v1/{+name}`
- Permanently deletes a product and its reference images. Metadata of the product and all its images will be deleted right away, but search queries against ProductSets containing the product may still work until all related caches are refreshed.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-vision`
- Request: —; Response: `Empty`

### `vision.projects.locations.products.get`

- Versions: v1
- `GET https://vision.googleapis.com/v1/{+name}`
- Gets information associated with a Product. Possible errors: \* Returns NOT_FOUND if the Product does not exist.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-vision`
- Request: —; Response: `Product`

### `vision.projects.locations.products.list`

- Versions: v1
- `GET https://vision.googleapis.com/v1/{+parent}/products`
- Lists products in an unspecified order. Possible errors: \* Returns INVALID_ARGUMENT if page_size is greater than 100 or less than 1.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-vision`
- Request: —; Response: `ListProductsResponse`

### `vision.projects.locations.products.patch`

- Versions: v1
- `PATCH https://vision.googleapis.com/v1/{+name}`
- Makes changes to a Product resource. Only the `display_name`, `description`, and `labels` fields can be updated right now. If labels are updated, the change will not be reflected in queries until the next index time. Possible errors: \* Returns NOT_FOUND if the Product does not exist. \* Returns INVALID_ARGUMENT if display_name is present in update_mask but is missing from the request or longer than 4096 characters. \* Returns INVALID_ARGUMENT if description is present in update_mask but is longer than 4096 characters. \* Returns INVALID_ARGUMENT if product_category is present in update_mask.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-vision`
- Request: `Product`; Response: `Product`

### `vision.projects.locations.products.purge`

- Versions: v1
- `POST https://vision.googleapis.com/v1/{+parent}/products:purge`
- Asynchronous API to delete all Products in a ProductSet or all Products that are in no ProductSet. If a Product is a member of the specified ProductSet in addition to other ProductSets, the Product will still be deleted. It is recommended to not delete the specified ProductSet until after this operation has completed. It is also recommended to not add any of the Products involved in the batch delete to a new ProductSet while this operation is running because those Products may still end up deleted. It's not possible to undo the PurgeProducts operation. Therefore, it is recommended to keep the csv files used in ImportProductSets (if that was how you originally built the Product Set) before starting PurgeProducts, in case you need to re-import the data after deletion. If the plan is to purge all of the Products from a ProductSet and then re-use the empty ProductSet to re-import new Products into the empty ProductSet, you must wait until the PurgeProducts operation has finished for that ProductSet. The google.longrunning.Operation API can be used to keep track of the progress and results of the request. `Operation.metadata` contains `BatchOperationMetadata`. (progress)
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-vision`
- Request: `PurgeProductsRequest`; Response: `Operation`

### `vision.projects.locations.products.referenceImages.create`

- Versions: v1
- `POST https://vision.googleapis.com/v1/{+parent}/referenceImages`
- Creates and returns a new ReferenceImage resource. The `bounding_poly` field is optional. If `bounding_poly` is not specified, the system will try to detect regions of interest in the image that are compatible with the product_category on the parent product. If it is specified, detection is ALWAYS skipped. The system converts polygons into non-rotated rectangles. Note that the pipeline will resize the image if the image resolution is too large to process (above 50MP). Possible errors: \* Returns INVALID_ARGUMENT if the image_uri is missing or longer than 4096 characters. \* Returns INVALID_ARGUMENT if the product does not exist. \* Returns INVALID_ARGUMENT if bounding_poly is not provided, and nothing compatible with the parent product's product_category is detected. \* Returns INVALID_ARGUMENT if bounding_poly contains more than 10 polygons.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-vision`
- Request: `ReferenceImage`; Response: `ReferenceImage`

### `vision.projects.locations.products.referenceImages.delete`

- Versions: v1
- `DELETE https://vision.googleapis.com/v1/{+name}`
- Permanently deletes a reference image. The image metadata will be deleted right away, but search queries against ProductSets containing the image may still work until all related caches are refreshed. The actual image files are not deleted from Google Cloud Storage.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-vision`
- Request: —; Response: `Empty`

### `vision.projects.locations.products.referenceImages.get`

- Versions: v1
- `GET https://vision.googleapis.com/v1/{+name}`
- Gets information associated with a ReferenceImage. Possible errors: \* Returns NOT_FOUND if the specified image does not exist.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-vision`
- Request: —; Response: `ReferenceImage`

### `vision.projects.locations.products.referenceImages.list`

- Versions: v1
- `GET https://vision.googleapis.com/v1/{+parent}/referenceImages`
- Lists reference images. Possible errors: \* Returns NOT_FOUND if the parent product does not exist. \* Returns INVALID_ARGUMENT if the page_size is greater than 100, or less than 1.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-vision`
- Request: —; Response: `ListReferenceImagesResponse`

### `vision.projects.operations.get`

- Versions: v1
- `GET https://vision.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-vision`
- Request: —; Response: `Operation`

### Example request

Generated from the Discovery entry of `vision.locations.operations.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/locations/LOCATION/operations/OPERATION HTTP/1.1
Host: vision.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `vision.locations.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `locations/{locationsId}/operations/{operationsId}`. |

### `vision.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `operations/{operationsId}`. |

### `vision.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `operations/{operationsId}`. |

### `vision.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `operations/{operationsId}`. |

### `vision.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`ListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `vision.projects.files.annotate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}`. The Discovery description reads "Required in the URL (corrected from the Discovery document, which begins with "Optional."; see Notes). Target project and location to make a call. Format: `projects/{project-id}/locations/{location-id}`. If no parent is specified, a region will be chosen automatically. Supported location-ids: `us`: USA country only, `asia`: East asia areas, like Japan, Taiwan, `eu`: The European Union. Example: `projects/project-A/locations/eu`."; in it, `projects/{project-id}/locations/{location-id}` (route of `vision.projects.locations.files.annotate`), `projects/project-A/locations/eu` (route of `vision.projects.locations.files.annotate`) name other routes, not this method (see Notes). |

### `vision.projects.files.asyncBatchAnnotate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}`. The Discovery description reads "Required in the URL (corrected from the Discovery document, which begins with "Optional."; see Notes). Target project and location to make a call. Format: `projects/{project-id}/locations/{location-id}`. If no parent is specified, a region will be chosen automatically. Supported location-ids: `us`: USA country only, `asia`: East asia areas, like Japan, Taiwan, `eu`: The European Union. Example: `projects/project-A/locations/eu`."; in it, `projects/{project-id}/locations/{location-id}` (route of `vision.projects.locations.files.asyncBatchAnnotate`), `projects/project-A/locations/eu` (route of `vision.projects.locations.files.asyncBatchAnnotate`) name other routes, not this method (see Notes). |

### `vision.projects.images.annotate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}`. The Discovery description reads "Required in the URL (corrected from the Discovery document, which begins with "Optional."; see Notes). Target project and location to make a call. Format: `projects/{project-id}/locations/{location-id}`. If no parent is specified, a region will be chosen automatically. Supported location-ids: `us`: USA country only, `asia`: East asia areas, like Japan, Taiwan, `eu`: The European Union. Example: `projects/project-A/locations/eu`."; in it, `projects/{project-id}/locations/{location-id}` (route of `vision.projects.locations.images.annotate`), `projects/project-A/locations/eu` (route of `vision.projects.locations.images.annotate`) name other routes, not this method (see Notes). |

### `vision.projects.images.asyncBatchAnnotate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}`. The Discovery description reads "Required in the URL (corrected from the Discovery document, which begins with "Optional."; see Notes). Target project and location to make a call. Format: `projects/{project-id}/locations/{location-id}`. If no parent is specified, a region will be chosen automatically. Supported location-ids: `us`: USA country only, `asia`: East asia areas, like Japan, Taiwan, `eu`: The European Union. Example: `projects/project-A/locations/eu`."; in it, `projects/{project-id}/locations/{location-id}` (route of `vision.projects.locations.images.asyncBatchAnnotate`), `projects/project-A/locations/eu` (route of `vision.projects.locations.images.asyncBatchAnnotate`) name other routes, not this method (see Notes). |

### `vision.projects.locations.files.annotate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required in the URL (corrected from the Discovery document, which begins with "Optional."; see Notes). Target project and location to make a call. Format: `projects/{project-id}/locations/{location-id}`. If no parent is specified, a region will be chosen automatically. Supported location-ids: `us`: USA country only, `asia`: East asia areas, like Japan, Taiwan, `eu`: The European Union. Example: `projects/project-A/locations/eu`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `vision.projects.locations.files.asyncBatchAnnotate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required in the URL (corrected from the Discovery document, which begins with "Optional."; see Notes). Target project and location to make a call. Format: `projects/{project-id}/locations/{location-id}`. If no parent is specified, a region will be chosen automatically. Supported location-ids: `us`: USA country only, `asia`: East asia areas, like Japan, Taiwan, `eu`: The European Union. Example: `projects/project-A/locations/eu`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `vision.projects.locations.images.annotate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required in the URL (corrected from the Discovery document, which begins with "Optional."; see Notes). Target project and location to make a call. Format: `projects/{project-id}/locations/{location-id}`. If no parent is specified, a region will be chosen automatically. Supported location-ids: `us`: USA country only, `asia`: East asia areas, like Japan, Taiwan, `eu`: The European Union. Example: `projects/project-A/locations/eu`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `vision.projects.locations.images.asyncBatchAnnotate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required in the URL (corrected from the Discovery document, which begins with "Optional."; see Notes). Target project and location to make a call. Format: `projects/{project-id}/locations/{location-id}`. If no parent is specified, a region will be chosen automatically. Supported location-ids: `us`: USA country only, `asia`: East asia areas, like Japan, Taiwan, `eu`: The European Union. Example: `projects/project-A/locations/eu`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `vision.projects.locations.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `vision.projects.locations.productSets.addProduct` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name for the ProductSet to modify. Format is: `projects/PROJECT_ID/locations/LOC_ID/productSets/PRODUCT_SET_ID` |

### `vision.projects.locations.productSets.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The project in which the ProductSet should be created. Format is `projects/PROJECT_ID/locations/LOC_ID`. |
| `productSetId` | query | string | no | A user-supplied resource id for this ProductSet. If set, the server will attempt to use this value as the resource id. If it is already in use, an error is returned with code ALREADY_EXISTS. Must be at most 128 characters long. It cannot contain the character `/`. |

### `vision.projects.locations.productSets.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name of the ProductSet to delete. Format is: `projects/PROJECT_ID/locations/LOC_ID/productSets/PRODUCT_SET_ID` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/productSets/{productSetsId}`. |

### `vision.projects.locations.productSets.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name of the ProductSet to get. Format is: `projects/PROJECT_ID/locations/LOC_ID/productSets/PRODUCT_SET_ID` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/productSets/{productSetsId}`. |

### `vision.projects.locations.productSets.import` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The project in which the ProductSets should be imported. Format is `projects/PROJECT_ID/locations/LOC_ID`. |

### `vision.projects.locations.productSets.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The project from which ProductSets should be listed. Format is `projects/PROJECT_ID/locations/LOC_ID`. |
| `pageSize` | query | integer (int32) | no | The maximum number of items to return. Default 10, maximum 100. |
| `pageToken` | query | string | no | The next_page_token returned from a previous List request, if any. In the REST JSON response the field is `nextPageToken` (`ListProductSetsResponse`); pass its value as `pageToken`. |

### `vision.projects.locations.productSets.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource name of the ProductSet. Format is: `projects/PROJECT_ID/locations/LOC_ID/productSets/PRODUCT_SET_ID`. This field is ignored when creating a ProductSet. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/productSets/{productSetsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | The FieldMask that specifies which fields to update. If update_mask isn't specified, all mutable fields are to be updated. Valid mask path is `display_name`. In the REST URL, send each path in lowerCamelCase: `displayName` (see Notes). |

### `vision.projects.locations.productSets.products.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The ProductSet resource for which to retrieve Products. Format is: `projects/PROJECT_ID/locations/LOC_ID/productSets/PRODUCT_SET_ID` |
| `pageSize` | query | integer (int32) | no | The maximum number of items to return. Default 10, maximum 100. |
| `pageToken` | query | string | no | The next_page_token returned from a previous List request, if any. In the REST JSON response the field is `nextPageToken` (`ListProductsInProductSetResponse`); pass its value as `pageToken`. |

### `vision.projects.locations.productSets.removeProduct` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name for the ProductSet to modify. Format is: `projects/PROJECT_ID/locations/LOC_ID/productSets/PRODUCT_SET_ID` |

### `vision.projects.locations.products.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The project in which the Product should be created. Format is `projects/PROJECT_ID/locations/LOC_ID`. |
| `productId` | query | string | no | A user-supplied resource id for this Product. If set, the server will attempt to use this value as the resource id. If it is already in use, an error is returned with code ALREADY_EXISTS. Must be at most 128 characters long. It cannot contain the character `/`. |

### `vision.projects.locations.products.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name of product to delete. Format is: `projects/PROJECT_ID/locations/LOC_ID/products/PRODUCT_ID` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/products/{productsId}`. |

### `vision.projects.locations.products.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name of the Product to get. Format is: `projects/PROJECT_ID/locations/LOC_ID/products/PRODUCT_ID` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/products/{productsId}`. |

### `vision.projects.locations.products.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The project OR ProductSet from which Products should be listed. Format: `projects/PROJECT_ID/locations/LOC_ID` |
| `pageSize` | query | integer (int32) | no | The maximum number of items to return. Default 10, maximum 100. |
| `pageToken` | query | string | no | The next_page_token returned from a previous List request, if any. In the REST JSON response the field is `nextPageToken` (`ListProductsResponse`); pass its value as `pageToken`. |

### `vision.projects.locations.products.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource name of the product. Format is: `projects/PROJECT_ID/locations/LOC_ID/products/PRODUCT_ID`. This field is ignored when creating a product. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/products/{productsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | The FieldMask that specifies which fields to update. If update_mask isn't specified, all mutable fields are to be updated. Valid mask paths include `product_labels`, `display_name`, and `description`. In the REST URL, send each path in lowerCamelCase: `productLabels`, `displayName` (see Notes). |

### `vision.projects.locations.products.purge` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The project and location in which the Products should be deleted. Format is `projects/PROJECT_ID/locations/LOC_ID`. |

### `vision.projects.locations.products.referenceImages.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Resource name of the product in which to create the reference image. Format is `projects/PROJECT_ID/locations/LOC_ID/products/PRODUCT_ID`. |
| `referenceImageId` | query | string | no | A user-supplied resource id for the ReferenceImage to be added. If set, the server will attempt to use this value as the resource id. If it is already in use, an error is returned with code ALREADY_EXISTS. Must be at most 128 characters long. It cannot contain the character `/`. |

### `vision.projects.locations.products.referenceImages.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the reference image to delete. Format is: `projects/PROJECT_ID/locations/LOC_ID/products/PRODUCT_ID/referenceImages/IMAGE_ID` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/products/{productsId}/referenceImages/{referenceImagesId}`. |

### `vision.projects.locations.products.referenceImages.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the ReferenceImage to get. Format is: `projects/PROJECT_ID/locations/LOC_ID/products/PRODUCT_ID/referenceImages/IMAGE_ID`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/products/{productsId}/referenceImages/{referenceImagesId}`. |

### `vision.projects.locations.products.referenceImages.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Resource name of the product containing the reference images. Format is `projects/PROJECT_ID/locations/LOC_ID/products/PRODUCT_ID`. |
| `pageSize` | query | integer (int32) | no | The maximum number of items to return. Default 10, maximum 100. |
| `pageToken` | query | string | no | A token identifying a page of results to be returned. This is the value of `nextPageToken` returned in a previous reference image list request. Defaults to the first page if not specified. |

### `vision.projects.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/operations/{operationsId}`. |

## Notes

- Generated from the Discovery document(s) v1, v1p2beta1, v1p1beta1 of `vision` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/vision.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20261016) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/vision.v1.json, v1p2beta1 (revision 20261016) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/vision.v1p2beta1.json, v1p1beta1 (revision 20261016) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/vision.v1p1beta1.json). Resources on this page: files, images, locations, operations, projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/vision/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Path variables described as "Optional" in the Discovery document are still required by the route shown, so they are `yes` in the Required column: `parent` in `vision.projects.files.annotate`, `parent` in `vision.projects.files.asyncBatchAnnotate`, `parent` in `vision.projects.images.annotate`, `parent` in `vision.projects.images.asyncBatchAnnotate`, `parent` in `vision.projects.locations.files.annotate`, `parent` in `vision.projects.locations.files.asyncBatchAnnotate`, `parent` in `vision.projects.locations.images.annotate`, `parent` in `vision.projects.locations.images.asyncBatchAnnotate`. Their "Optional" disagrees with the URL template, and the Discovery document defines no URL without that segment; their descriptions in the table are corrected to say that they are required. Where a sibling method covers an alternative parent (another resource's method listed separately), call that method's route instead.
- Corrected from the Discovery document: the description of `parent` in `vision.projects.files.annotate` gives the resource name format `projects/{project-id}/locations/{location-id}`, but the path pattern of `parent` is `^projects/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `parent` in `vision.projects.files.asyncBatchAnnotate` gives the resource name format `projects/{project-id}/locations/{location-id}`, but the path pattern of `parent` is `^projects/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `parent` in `vision.projects.images.annotate` gives the resource name format `projects/{project-id}/locations/{location-id}`, but the path pattern of `parent` is `^projects/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `parent` in `vision.projects.images.asyncBatchAnnotate` gives the resource name format `projects/{project-id}/locations/{location-id}`, but the path pattern of `parent` is `^projects/[^/]+$`; a value must match the pattern to reach the route.
- Shortened from the Discovery document: the `returnPartialSuccess` description of the `operations.list` methods marked "The generic example `projects/example/locations/-` of the text is omitted" is the common `google.longrunning` text, which says "This can only be `true` when reading across collections. For example, when `parent` is set to `"projects/example/locations/-"`." On those routes the example value does not match the method's `flatPath` (the form of `name` in the table), so it does not fit the route, and neither the Discovery document nor the official docs used here say whether these routes support reading across collections; leave `returnPartialSuccess` unset there unless the product documentation says otherwise (the text itself says the field "will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise").
- Clarified from the Discovery document: where a path variable's description lists resource-name forms of several routes, the sentence "In the text, `X` names another route, not this method" names the forms whose collections differ from the method's `flatPath`; where every form in the description belongs to another route, the cell starts with the format for this method and quotes the Discovery description after it ("The Discovery description reads ..."); substituting such a form into this method's URL sends the request to the other route. The method ID in parentheses is the one method of this Discovery document whose `flatPath` has those collections and that has the same resource and verb (or the same verb, or for a single resource such as `cmekConfig` the matching `get...` / `update...` method); without one, use only the format for this method.
- Field masks in a REST URL: the descriptions list proto field names in snake_case. In a REST URL the field mask is the JSON form, and the protobuf `field_mask.proto` (tag v33.1, https://github.com/protocolbuffers/protobuf/blob/v33.1/src/google/protobuf/field_mask.proto) says under "JSON Encoding of Field Masks": "In JSON, a field mask is encoded as a single string where paths are separated by a comma. Fields name in each path are converted to/from lower-camel naming conventions.".
- Source: https://vision.googleapis.com/$discovery/rest?version=v1, https://vision.googleapis.com/$discovery/rest?version=v1p2beta1, https://vision.googleapis.com/$discovery/rest?version=v1p1beta1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
