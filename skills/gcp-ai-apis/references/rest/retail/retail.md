---
source:
  - https://retail.googleapis.com/$discovery/rest?version=v2
  - https://retail.googleapis.com/$discovery/rest?version=v2beta
  - https://retail.googleapis.com/$discovery/rest?version=v2alpha
---

# AI Commerce Search API REST API (retail)

## Signature / Usage

Base URL: `https://retail.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v2). The URL and parameters shown for a method come from the first version on its `Versions` line, and a parameter or parameter enum value that not every listed version has is marked with its versions ("Only in ...", "Values only in some versions"; "No enum values in ..." means that the parameter lists no values in those versions); a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and the other parameter details of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `retail.projects.enrollSolution`

- Versions: v2alpha
- `POST https://retail.googleapis.com/v2alpha/{+project}:enrollSolution`
- The method enrolls a solution of type Retail Search into a project. The Recommendations AI solution type is enrolled by default when your project enables AI Commerce Search API, so you don't need to call the enrollSolution method for recommendations.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudRetailV2alphaEnrollSolutionRequest`; Response: `GoogleLongrunningOperation`

### `retail.projects.getAlertConfig`

- Versions: v2beta, v2alpha
- `GET https://retail.googleapis.com/v2beta/{+name}`
- Get the AlertConfig of the requested project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudRetailV2betaAlertConfig` (v2beta)](../../rest-schemas/retail/retail-3.md#googlecloudretailv2betaalertconfig), [`GoogleCloudRetailV2alphaAlertConfig` (v2alpha)](../../rest-schemas/retail/retail-2.md#googlecloudretailv2alphaalertconfig)

### `retail.projects.getLoggingConfig`

- Versions: v2alpha
- `GET https://retail.googleapis.com/v2alpha/{+name}`
- Gets the LoggingConfig of the requested project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudRetailV2alphaLoggingConfig`

### `retail.projects.getRetailProject`

- Versions: v2alpha
- `GET https://retail.googleapis.com/v2alpha/{+name}`
- Gets the project. Throws `NOT_FOUND` if the project wasn't initialized for the AI Commerce Search API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudRetailV2alphaProject`

### `retail.projects.listEnrolledSolutions`

- Versions: v2alpha
- `GET https://retail.googleapis.com/v2alpha/{+parent}:enrolledSolutions`
- Lists all the AI Commerce Search API solutions the project has enrolled.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudRetailV2alphaListEnrolledSolutionsResponse`

### `retail.projects.locations.catalogs.attributesConfig.addCatalogAttribute`

- Versions: v2, v2beta, v2alpha
- `POST https://retail.googleapis.com/v2/{+attributesConfig}:addCatalogAttribute`
- Adds the specified CatalogAttribute to the AttributesConfig. If the CatalogAttribute to add already exists, an ALREADY_EXISTS error is returned.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudRetailV2AddCatalogAttributeRequest` (v2)](../../rest-schemas/retail/retail-1.md#googlecloudretailv2addcatalogattributerequest), [`GoogleCloudRetailV2betaAddCatalogAttributeRequest` (v2beta)](../../rest-schemas/retail/retail-3.md#googlecloudretailv2betaaddcatalogattributerequest), [`GoogleCloudRetailV2alphaAddCatalogAttributeRequest` (v2alpha)](../../rest-schemas/retail/retail-2.md#googlecloudretailv2alphaaddcatalogattributerequest); Response: [`GoogleCloudRetailV2AttributesConfig` (v2)](../../rest-schemas/retail/retail-1.md#googlecloudretailv2attributesconfig), [`GoogleCloudRetailV2betaAttributesConfig` (v2beta)](../../rest-schemas/retail/retail-3.md#googlecloudretailv2betaattributesconfig), [`GoogleCloudRetailV2alphaAttributesConfig` (v2alpha)](../../rest-schemas/retail/retail-2.md#googlecloudretailv2alphaattributesconfig)

### `retail.projects.locations.catalogs.attributesConfig.batchRemoveCatalogAttributes`

- Versions: v2beta, v2alpha
- `POST https://retail.googleapis.com/v2beta/{+attributesConfig}:batchRemoveCatalogAttributes`
- Removes all specified CatalogAttributes from the AttributesConfig.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudRetailV2betaBatchRemoveCatalogAttributesRequest` (v2beta)](../../rest-schemas/retail/retail-3.md#googlecloudretailv2betabatchremovecatalogattributesrequest), [`GoogleCloudRetailV2alphaBatchRemoveCatalogAttributesRequest` (v2alpha)](../../rest-schemas/retail/retail-2.md#googlecloudretailv2alphabatchremovecatalogattributesrequest); Response: [`GoogleCloudRetailV2betaBatchRemoveCatalogAttributesResponse` (v2beta)](../../rest-schemas/retail/retail-3.md#googlecloudretailv2betabatchremovecatalogattributesresponse), [`GoogleCloudRetailV2alphaBatchRemoveCatalogAttributesResponse` (v2alpha)](../../rest-schemas/retail/retail-2.md#googlecloudretailv2alphabatchremovecatalogattributesresponse)

### `retail.projects.locations.catalogs.attributesConfig.removeCatalogAttribute`

- Versions: v2, v2beta, v2alpha
- `POST https://retail.googleapis.com/v2/{+attributesConfig}:removeCatalogAttribute`
- Removes the specified CatalogAttribute from the AttributesConfig. If the CatalogAttribute to remove does not exist, a NOT_FOUND error is returned.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudRetailV2RemoveCatalogAttributeRequest` (v2)](../../rest-schemas/retail/retail-1.md#googlecloudretailv2removecatalogattributerequest), [`GoogleCloudRetailV2betaRemoveCatalogAttributeRequest` (v2beta)](../../rest-schemas/retail/retail-4.md#googlecloudretailv2betaremovecatalogattributerequest), [`GoogleCloudRetailV2alphaRemoveCatalogAttributeRequest` (v2alpha)](../../rest-schemas/retail/retail-3.md#googlecloudretailv2alpharemovecatalogattributerequest); Response: [`GoogleCloudRetailV2AttributesConfig` (v2)](../../rest-schemas/retail/retail-1.md#googlecloudretailv2attributesconfig), [`GoogleCloudRetailV2betaAttributesConfig` (v2beta)](../../rest-schemas/retail/retail-3.md#googlecloudretailv2betaattributesconfig), [`GoogleCloudRetailV2alphaAttributesConfig` (v2alpha)](../../rest-schemas/retail/retail-2.md#googlecloudretailv2alphaattributesconfig)

### `retail.projects.locations.catalogs.attributesConfig.replaceCatalogAttribute`

- Versions: v2, v2beta, v2alpha
- `POST https://retail.googleapis.com/v2/{+attributesConfig}:replaceCatalogAttribute`
- Replaces the specified CatalogAttribute in the AttributesConfig by updating the catalog attribute with the same CatalogAttribute.key. If the CatalogAttribute to replace does not exist, a NOT_FOUND error is returned.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudRetailV2ReplaceCatalogAttributeRequest` (v2)](../../rest-schemas/retail/retail-1.md#googlecloudretailv2replacecatalogattributerequest), [`GoogleCloudRetailV2betaReplaceCatalogAttributeRequest` (v2beta)](../../rest-schemas/retail/retail-4.md#googlecloudretailv2betareplacecatalogattributerequest), [`GoogleCloudRetailV2alphaReplaceCatalogAttributeRequest` (v2alpha)](../../rest-schemas/retail/retail-3.md#googlecloudretailv2alphareplacecatalogattributerequest); Response: [`GoogleCloudRetailV2AttributesConfig` (v2)](../../rest-schemas/retail/retail-1.md#googlecloudretailv2attributesconfig), [`GoogleCloudRetailV2betaAttributesConfig` (v2beta)](../../rest-schemas/retail/retail-3.md#googlecloudretailv2betaattributesconfig), [`GoogleCloudRetailV2alphaAttributesConfig` (v2alpha)](../../rest-schemas/retail/retail-2.md#googlecloudretailv2alphaattributesconfig)

### `retail.projects.locations.catalogs.branches.get`

- Versions: v2alpha
- `GET https://retail.googleapis.com/v2alpha/{+name}`
- Retrieves a Branch.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudRetailV2alphaBranch`

### `retail.projects.locations.catalogs.branches.list`

- Versions: v2alpha
- `GET https://retail.googleapis.com/v2alpha/{+parent}/branches`
- Lists all instances of Branch under the specified parent Catalog.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudRetailV2alphaListBranchesResponse`

### `retail.projects.locations.catalogs.branches.operations.get`

- Versions: v2, v2beta, v2alpha
- `GET https://retail.googleapis.com/v2/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `retail.projects.locations.catalogs.branches.places.operations.get`

- Versions: v2alpha
- `GET https://retail.googleapis.com/v2alpha/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `retail.projects.locations.catalogs.branches.products.addFulfillmentPlaces`

- Versions: v2, v2beta, v2alpha
- `POST https://retail.googleapis.com/v2/{+product}:addFulfillmentPlaces`
- We recommend that you use the ProductService.AddLocalInventories method instead of the ProductService.AddFulfillmentPlaces method. ProductService.AddLocalInventories achieves the same results but provides more fine-grained control over ingesting local inventory data. Incrementally adds place IDs to Product.fulfillment_info.place_ids. This process is asynchronous and does not require the Product to exist before updating fulfillment information. If the request is valid, the update will be enqueued and processed downstream. As a consequence, when a response is returned, the added place IDs are not immediately manifested in the Product queried by ProductService.GetProduct or ProductService.ListProducts. The returned Operations will be obsolete after 1 day, and GetOperation API will return NOT_FOUND afterwards. If conflicting updates are issued, the Operations associated with the stale updates will not be marked as done until being obsolete.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudRetailV2AddFulfillmentPlacesRequest` (v2)](../../rest-schemas/retail/retail-1.md#googlecloudretailv2addfulfillmentplacesrequest), [`GoogleCloudRetailV2betaAddFulfillmentPlacesRequest` (v2beta)](../../rest-schemas/retail/retail-3.md#googlecloudretailv2betaaddfulfillmentplacesrequest), [`GoogleCloudRetailV2alphaAddFulfillmentPlacesRequest` (v2alpha)](../../rest-schemas/retail/retail-2.md#googlecloudretailv2alphaaddfulfillmentplacesrequest); Response: `GoogleLongrunningOperation`

### `retail.projects.locations.catalogs.branches.products.addLocalInventories`

- Versions: v2, v2beta, v2alpha
- `POST https://retail.googleapis.com/v2/{+product}:addLocalInventories`
- Updates local inventory information for a Product at a list of places, while respecting the last update timestamps of each inventory field. This process is asynchronous and does not require the Product to exist before updating inventory information. If the request is valid, the update will be enqueued and processed downstream. As a consequence, when a response is returned, updates are not immediately manifested in the Product queried by ProductService.GetProduct or ProductService.ListProducts. Local inventory information can only be modified using this method. ProductService.CreateProduct and ProductService.UpdateProduct has no effect on local inventories. The returned Operations will be obsolete after 1 day, and GetOperation API will return NOT_FOUND afterwards. If conflicting updates are issued, the Operations associated with the stale updates will not be marked as done until being obsolete.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudRetailV2AddLocalInventoriesRequest` (v2)](../../rest-schemas/retail/retail-1.md#googlecloudretailv2addlocalinventoriesrequest), [`GoogleCloudRetailV2betaAddLocalInventoriesRequest` (v2beta)](../../rest-schemas/retail/retail-3.md#googlecloudretailv2betaaddlocalinventoriesrequest), [`GoogleCloudRetailV2alphaAddLocalInventoriesRequest` (v2alpha)](../../rest-schemas/retail/retail-2.md#googlecloudretailv2alphaaddlocalinventoriesrequest); Response: `GoogleLongrunningOperation`

### `retail.projects.locations.catalogs.branches.products.create`

- Versions: v2, v2beta, v2alpha
- `POST https://retail.googleapis.com/v2/{+parent}/products`
- Creates a Product.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudRetailV2Product` (v2)](../../rest-schemas/retail/retail-1.md#googlecloudretailv2product), [`GoogleCloudRetailV2betaProduct` (v2beta)](../../rest-schemas/retail/retail-4.md#googlecloudretailv2betaproduct), [`GoogleCloudRetailV2alphaProduct` (v2alpha)](../../rest-schemas/retail/retail-3.md#googlecloudretailv2alphaproduct); Response: [`GoogleCloudRetailV2Product` (v2)](../../rest-schemas/retail/retail-1.md#googlecloudretailv2product), [`GoogleCloudRetailV2betaProduct` (v2beta)](../../rest-schemas/retail/retail-4.md#googlecloudretailv2betaproduct), [`GoogleCloudRetailV2alphaProduct` (v2alpha)](../../rest-schemas/retail/retail-3.md#googlecloudretailv2alphaproduct)

### `retail.projects.locations.catalogs.branches.products.delete`

- Versions: v2, v2beta, v2alpha
- `DELETE https://retail.googleapis.com/v2/{+name}`
- Deletes a Product.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `retail.projects.locations.catalogs.branches.products.export`

- Versions: v2beta, v2alpha
- `POST https://retail.googleapis.com/v2beta/{+parent}/products:export`
- Exports multiple Products.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudRetailV2betaExportProductsRequest` (v2beta)](../../rest-schemas/retail/retail-4.md#googlecloudretailv2betaexportproductsrequest), [`GoogleCloudRetailV2alphaExportProductsRequest` (v2alpha)](../../rest-schemas/retail/retail-2.md#googlecloudretailv2alphaexportproductsrequest); Response: `GoogleLongrunningOperation`

### `retail.projects.locations.catalogs.branches.products.get`

- Versions: v2, v2beta, v2alpha
- `GET https://retail.googleapis.com/v2/{+name}`
- Gets a Product.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudRetailV2Product` (v2)](../../rest-schemas/retail/retail-1.md#googlecloudretailv2product), [`GoogleCloudRetailV2betaProduct` (v2beta)](../../rest-schemas/retail/retail-4.md#googlecloudretailv2betaproduct), [`GoogleCloudRetailV2alphaProduct` (v2alpha)](../../rest-schemas/retail/retail-3.md#googlecloudretailv2alphaproduct)

### `retail.projects.locations.catalogs.branches.products.import`

- Versions: v2, v2beta, v2alpha
- `POST https://retail.googleapis.com/v2/{+parent}/products:import`
- Bulk import of multiple Products. Request processing may be synchronous. Non-existing items are created. Note that it is possible for a subset of the Products to be successfully updated.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudRetailV2ImportProductsRequest` (v2)](../../rest-schemas/retail/retail-1.md#googlecloudretailv2importproductsrequest), [`GoogleCloudRetailV2betaImportProductsRequest` (v2beta)](../../rest-schemas/retail/retail-4.md#googlecloudretailv2betaimportproductsrequest), [`GoogleCloudRetailV2alphaImportProductsRequest` (v2alpha)](../../rest-schemas/retail/retail-2.md#googlecloudretailv2alphaimportproductsrequest); Response: `GoogleLongrunningOperation`
- Request body fields that not every version has (Discovery documents): `skipDefaultBranchProtection` (v2alpha only). Send only the fields of the version you call.

### `retail.projects.locations.catalogs.branches.products.list`

- Versions: v2, v2beta, v2alpha
- `GET https://retail.googleapis.com/v2/{+parent}/products`
- Gets a list of Products.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudRetailV2ListProductsResponse` (v2)](../../rest-schemas/retail/retail-1.md#googlecloudretailv2listproductsresponse), [`GoogleCloudRetailV2betaListProductsResponse` (v2beta)](../../rest-schemas/retail/retail-4.md#googlecloudretailv2betalistproductsresponse), [`GoogleCloudRetailV2alphaListProductsResponse` (v2alpha)](../../rest-schemas/retail/retail-2.md#googlecloudretailv2alphalistproductsresponse)

### `retail.projects.locations.catalogs.branches.products.patch`

- Versions: v2, v2beta, v2alpha
- `PATCH https://retail.googleapis.com/v2/{+name}`
- Updates a Product.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudRetailV2Product` (v2)](../../rest-schemas/retail/retail-1.md#googlecloudretailv2product), [`GoogleCloudRetailV2betaProduct` (v2beta)](../../rest-schemas/retail/retail-4.md#googlecloudretailv2betaproduct), [`GoogleCloudRetailV2alphaProduct` (v2alpha)](../../rest-schemas/retail/retail-3.md#googlecloudretailv2alphaproduct); Response: [`GoogleCloudRetailV2Product` (v2)](../../rest-schemas/retail/retail-1.md#googlecloudretailv2product), [`GoogleCloudRetailV2betaProduct` (v2beta)](../../rest-schemas/retail/retail-4.md#googlecloudretailv2betaproduct), [`GoogleCloudRetailV2alphaProduct` (v2alpha)](../../rest-schemas/retail/retail-3.md#googlecloudretailv2alphaproduct)

### `retail.projects.locations.catalogs.branches.products.purge`

- Versions: v2, v2beta, v2alpha
- `POST https://retail.googleapis.com/v2/{+parent}/products:purge`
- Permanently deletes all selected Products under a branch. This process is asynchronous. If the request is valid, the removal will be enqueued and processed offline. Depending on the number of Products, this operation could take hours to complete. Before the operation completes, some Products may still be returned by ProductService.GetProduct or ProductService.ListProducts. Depending on the number of Products, this operation could take hours to complete. To get a sample of Products that would be deleted, set PurgeProductsRequest.force to false.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudRetailV2PurgeProductsRequest` (v2)](../../rest-schemas/retail/retail-1.md#googlecloudretailv2purgeproductsrequest), [`GoogleCloudRetailV2betaPurgeProductsRequest` (v2beta)](../../rest-schemas/retail/retail-4.md#googlecloudretailv2betapurgeproductsrequest), [`GoogleCloudRetailV2alphaPurgeProductsRequest` (v2alpha)](../../rest-schemas/retail/retail-3.md#googlecloudretailv2alphapurgeproductsrequest); Response: `GoogleLongrunningOperation`

### `retail.projects.locations.catalogs.branches.products.removeFulfillmentPlaces`

- Versions: v2, v2beta, v2alpha
- `POST https://retail.googleapis.com/v2/{+product}:removeFulfillmentPlaces`
- We recommend that you use the ProductService.RemoveLocalInventories method instead of the ProductService.RemoveFulfillmentPlaces method. ProductService.RemoveLocalInventories achieves the same results but provides more fine-grained control over ingesting local inventory data. Incrementally removes place IDs from a Product.fulfillment_info.place_ids. This process is asynchronous and does not require the Product to exist before updating fulfillment information. If the request is valid, the update will be enqueued and processed downstream. As a consequence, when a response is returned, the removed place IDs are not immediately manifested in the Product queried by ProductService.GetProduct or ProductService.ListProducts. The returned Operations will be obsolete after 1 day, and GetOperation API will return NOT_FOUND afterwards. If conflicting updates are issued, the Operations associated with the stale updates will not be marked as done until being obsolete.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudRetailV2RemoveFulfillmentPlacesRequest` (v2)](../../rest-schemas/retail/retail-1.md#googlecloudretailv2removefulfillmentplacesrequest), [`GoogleCloudRetailV2betaRemoveFulfillmentPlacesRequest` (v2beta)](../../rest-schemas/retail/retail-4.md#googlecloudretailv2betaremovefulfillmentplacesrequest), [`GoogleCloudRetailV2alphaRemoveFulfillmentPlacesRequest` (v2alpha)](../../rest-schemas/retail/retail-3.md#googlecloudretailv2alpharemovefulfillmentplacesrequest); Response: `GoogleLongrunningOperation`

### `retail.projects.locations.catalogs.branches.products.removeLocalInventories`

- Versions: v2, v2beta, v2alpha
- `POST https://retail.googleapis.com/v2/{+product}:removeLocalInventories`
- Remove local inventory information for a Product at a list of places at a removal timestamp. This process is asynchronous. If the request is valid, the removal will be enqueued and processed downstream. As a consequence, when a response is returned, removals are not immediately manifested in the Product queried by ProductService.GetProduct or ProductService.ListProducts. Local inventory information can only be removed using this method. ProductService.CreateProduct and ProductService.UpdateProduct has no effect on local inventories. The returned Operations will be obsolete after 1 day, and GetOperation API will return NOT_FOUND afterwards. If conflicting updates are issued, the Operations associated with the stale updates will not be marked as done until being obsolete.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudRetailV2RemoveLocalInventoriesRequest` (v2)](../../rest-schemas/retail/retail-1.md#googlecloudretailv2removelocalinventoriesrequest), [`GoogleCloudRetailV2betaRemoveLocalInventoriesRequest` (v2beta)](../../rest-schemas/retail/retail-4.md#googlecloudretailv2betaremovelocalinventoriesrequest), [`GoogleCloudRetailV2alphaRemoveLocalInventoriesRequest` (v2alpha)](../../rest-schemas/retail/retail-3.md#googlecloudretailv2alpharemovelocalinventoriesrequest); Response: `GoogleLongrunningOperation`

### `retail.projects.locations.catalogs.branches.products.setInventory`

- Versions: v2, v2beta, v2alpha
- `POST https://retail.googleapis.com/v2/{+name}:setInventory`
- Updates inventory information for a Product while respecting the last update timestamps of each inventory field. This process is asynchronous and does not require the Product to exist before updating fulfillment information. If the request is valid, the update is enqueued and processed downstream. As a consequence, when a response is returned, updates are not immediately manifested in the Product queried by ProductService.GetProduct or ProductService.ListProducts. When inventory is updated with ProductService.CreateProduct and ProductService.UpdateProduct, the specified inventory field value(s) overwrite any existing value(s) while ignoring the last update time for this field. Furthermore, the last update times for the specified inventory fields are overwritten by the times of the ProductService.CreateProduct or ProductService.UpdateProduct request. If no inventory fields are set in CreateProductRequest.product, then any pre-existing inventory information for this product is used. If no inventory fields are set in SetInventoryRequest.set_mask, then any existing inventory information is preserved. Pre-existing inventory information can only be updated with ProductService.SetInventory, ProductService.AddFulfillmentPlaces, and ProductService.RemoveFulfillmentPlaces. The returned Operations is obsolete after one day, and the GetOperation API returns `NOT_FOUND` afterwards. If conflicting updates are issued, the Operations associated with the stale updates are not marked as done until they are obsolete.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudRetailV2SetInventoryRequest` (v2)](../../rest-schemas/retail/retail-2.md#googlecloudretailv2setinventoryrequest), [`GoogleCloudRetailV2betaSetInventoryRequest` (v2beta)](../../rest-schemas/retail/retail-4.md#googlecloudretailv2betasetinventoryrequest), [`GoogleCloudRetailV2alphaSetInventoryRequest` (v2alpha)](../../rest-schemas/retail/retail-3.md#googlecloudretailv2alphasetinventoryrequest); Response: `GoogleLongrunningOperation`

### `retail.projects.locations.catalogs.completeQuery`

- Versions: v2, v2beta, v2alpha
- `GET https://retail.googleapis.com/v2/{+catalog}:completeQuery`
- Completes the specified prefix with keyword suggestions. This feature is only available for users who have Retail Search enabled. Enable Retail Search on Cloud Console before using this feature.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudRetailV2CompleteQueryResponse` (v2)](../../rest-schemas/retail/retail-1.md#googlecloudretailv2completequeryresponse), [`GoogleCloudRetailV2betaCompleteQueryResponse` (v2beta)](../../rest-schemas/retail/retail-3.md#googlecloudretailv2betacompletequeryresponse), [`GoogleCloudRetailV2alphaCompleteQueryResponse` (v2alpha)](../../rest-schemas/retail/retail-2.md#googlecloudretailv2alphacompletequeryresponse)

### `retail.projects.locations.catalogs.completionData.import`

- Versions: v2, v2beta, v2alpha
- `POST https://retail.googleapis.com/v2/{+parent}/completionData:import`
- Bulk import of processed completion dataset. Request processing is asynchronous. Partial updating is not supported. The operation is successfully finished only after the imported suggestions are indexed successfully and ready for serving. The process takes hours. This feature is only available for users who have Retail Search enabled. Enable Retail Search on Cloud Console before using this feature.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudRetailV2ImportCompletionDataRequest` (v2)](../../rest-schemas/retail/retail-1.md#googlecloudretailv2importcompletiondatarequest), [`GoogleCloudRetailV2betaImportCompletionDataRequest` (v2beta)](../../rest-schemas/retail/retail-4.md#googlecloudretailv2betaimportcompletiondatarequest), [`GoogleCloudRetailV2alphaImportCompletionDataRequest` (v2alpha)](../../rest-schemas/retail/retail-2.md#googlecloudretailv2alphaimportcompletiondatarequest); Response: `GoogleLongrunningOperation`

### `retail.projects.locations.catalogs.controls.create`

- Versions: v2, v2beta, v2alpha
- `POST https://retail.googleapis.com/v2/{+parent}/controls`
- Creates a Control. If the Control to create already exists, an ALREADY_EXISTS error is returned.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudRetailV2Control` (v2)](../../rest-schemas/retail/retail-1.md#googlecloudretailv2control), [`GoogleCloudRetailV2betaControl` (v2beta)](../../rest-schemas/retail/retail-3.md#googlecloudretailv2betacontrol), [`GoogleCloudRetailV2alphaControl` (v2alpha)](../../rest-schemas/retail/retail-2.md#googlecloudretailv2alphacontrol); Response: [`GoogleCloudRetailV2Control` (v2)](../../rest-schemas/retail/retail-1.md#googlecloudretailv2control), [`GoogleCloudRetailV2betaControl` (v2beta)](../../rest-schemas/retail/retail-3.md#googlecloudretailv2betacontrol), [`GoogleCloudRetailV2alphaControl` (v2alpha)](../../rest-schemas/retail/retail-2.md#googlecloudretailv2alphacontrol)

### `retail.projects.locations.catalogs.controls.delete`

- Versions: v2, v2beta, v2alpha
- `DELETE https://retail.googleapis.com/v2/{+name}`
- Deletes a Control. If the Control to delete does not exist, a NOT_FOUND error is returned.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `retail.projects.locations.catalogs.controls.get`

- Versions: v2, v2beta, v2alpha
- `GET https://retail.googleapis.com/v2/{+name}`
- Gets a Control.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudRetailV2Control` (v2)](../../rest-schemas/retail/retail-1.md#googlecloudretailv2control), [`GoogleCloudRetailV2betaControl` (v2beta)](../../rest-schemas/retail/retail-3.md#googlecloudretailv2betacontrol), [`GoogleCloudRetailV2alphaControl` (v2alpha)](../../rest-schemas/retail/retail-2.md#googlecloudretailv2alphacontrol)

### `retail.projects.locations.catalogs.controls.list`

- Versions: v2, v2beta, v2alpha
- `GET https://retail.googleapis.com/v2/{+parent}/controls`
- Lists all Controls by their parent Catalog.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudRetailV2ListControlsResponse` (v2)](../../rest-schemas/retail/retail-1.md#googlecloudretailv2listcontrolsresponse), [`GoogleCloudRetailV2betaListControlsResponse` (v2beta)](../../rest-schemas/retail/retail-4.md#googlecloudretailv2betalistcontrolsresponse), [`GoogleCloudRetailV2alphaListControlsResponse` (v2alpha)](../../rest-schemas/retail/retail-2.md#googlecloudretailv2alphalistcontrolsresponse)

### `retail.projects.locations.catalogs.controls.patch`

- Versions: v2, v2beta, v2alpha
- `PATCH https://retail.googleapis.com/v2/{+name}`
- Updates a Control. Control cannot be set to a different oneof field, if so an INVALID_ARGUMENT is returned. If the Control to update does not exist, a NOT_FOUND error is returned.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudRetailV2Control` (v2)](../../rest-schemas/retail/retail-1.md#googlecloudretailv2control), [`GoogleCloudRetailV2betaControl` (v2beta)](../../rest-schemas/retail/retail-3.md#googlecloudretailv2betacontrol), [`GoogleCloudRetailV2alphaControl` (v2alpha)](../../rest-schemas/retail/retail-2.md#googlecloudretailv2alphacontrol); Response: [`GoogleCloudRetailV2Control` (v2)](../../rest-schemas/retail/retail-1.md#googlecloudretailv2control), [`GoogleCloudRetailV2betaControl` (v2beta)](../../rest-schemas/retail/retail-3.md#googlecloudretailv2betacontrol), [`GoogleCloudRetailV2alphaControl` (v2alpha)](../../rest-schemas/retail/retail-2.md#googlecloudretailv2alphacontrol)

### `retail.projects.locations.catalogs.exportAnalyticsMetrics`

- Versions: v2, v2beta, v2alpha
- `POST https://retail.googleapis.com/v2/{+catalog}:exportAnalyticsMetrics`
- Exports analytics metrics. `Operation.response` is of type `ExportAnalyticsMetricsResponse`. `Operation.metadata` is of type `ExportMetadata`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudRetailV2ExportAnalyticsMetricsRequest` (v2)](../../rest-schemas/retail/retail-1.md#googlecloudretailv2exportanalyticsmetricsrequest), [`GoogleCloudRetailV2betaExportAnalyticsMetricsRequest` (v2beta)](../../rest-schemas/retail/retail-4.md#googlecloudretailv2betaexportanalyticsmetricsrequest), [`GoogleCloudRetailV2alphaExportAnalyticsMetricsRequest` (v2alpha)](../../rest-schemas/retail/retail-2.md#googlecloudretailv2alphaexportanalyticsmetricsrequest); Response: `GoogleLongrunningOperation`

### `retail.projects.locations.catalogs.generativeQuestion.batchUpdate`

- Versions: v2, v2beta, v2alpha
- `POST https://retail.googleapis.com/v2/{+parent}/generativeQuestion:batchUpdate`
- Allows management of multiple questions.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudRetailV2BatchUpdateGenerativeQuestionConfigsRequest` (v2)](../../rest-schemas/retail/retail-1.md#googlecloudretailv2batchupdategenerativequestionconfigsrequest), [`GoogleCloudRetailV2betaBatchUpdateGenerativeQuestionConfigsRequest` (v2beta)](../../rest-schemas/retail/retail-3.md#googlecloudretailv2betabatchupdategenerativequestionconfigsrequest), [`GoogleCloudRetailV2alphaBatchUpdateGenerativeQuestionConfigsRequest` (v2alpha)](../../rest-schemas/retail/retail-2.md#googlecloudretailv2alphabatchupdategenerativequestionconfigsrequest); Response: [`GoogleCloudRetailV2BatchUpdateGenerativeQuestionConfigsResponse` (v2)](../../rest-schemas/retail/retail-1.md#googlecloudretailv2batchupdategenerativequestionconfigsresponse), [`GoogleCloudRetailV2betaBatchUpdateGenerativeQuestionConfigsResponse` (v2beta)](../../rest-schemas/retail/retail-3.md#googlecloudretailv2betabatchupdategenerativequestionconfigsresponse), [`GoogleCloudRetailV2alphaBatchUpdateGenerativeQuestionConfigsResponse` (v2alpha)](../../rest-schemas/retail/retail-2.md#googlecloudretailv2alphabatchupdategenerativequestionconfigsresponse)

### `retail.projects.locations.catalogs.generativeQuestions.list`

- Versions: v2, v2beta, v2alpha
- `GET https://retail.googleapis.com/v2/{+parent}/generativeQuestions`
- Returns all questions for a given catalog.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudRetailV2ListGenerativeQuestionConfigsResponse` (v2)](../../rest-schemas/retail/retail-1.md#googlecloudretailv2listgenerativequestionconfigsresponse), [`GoogleCloudRetailV2betaListGenerativeQuestionConfigsResponse` (v2beta)](../../rest-schemas/retail/retail-4.md#googlecloudretailv2betalistgenerativequestionconfigsresponse), [`GoogleCloudRetailV2alphaListGenerativeQuestionConfigsResponse` (v2alpha)](../../rest-schemas/retail/retail-2.md#googlecloudretailv2alphalistgenerativequestionconfigsresponse)

### `retail.projects.locations.catalogs.getAttributesConfig`

- Versions: v2, v2beta, v2alpha
- `GET https://retail.googleapis.com/v2/{+name}`
- Gets an AttributesConfig.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudRetailV2AttributesConfig` (v2)](../../rest-schemas/retail/retail-1.md#googlecloudretailv2attributesconfig), [`GoogleCloudRetailV2betaAttributesConfig` (v2beta)](../../rest-schemas/retail/retail-3.md#googlecloudretailv2betaattributesconfig), [`GoogleCloudRetailV2alphaAttributesConfig` (v2alpha)](../../rest-schemas/retail/retail-2.md#googlecloudretailv2alphaattributesconfig)

### `retail.projects.locations.catalogs.getCompletionConfig`

- Versions: v2, v2beta, v2alpha
- `GET https://retail.googleapis.com/v2/{+name}`
- Gets a CompletionConfig.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudRetailV2CompletionConfig` (v2)](../../rest-schemas/retail/retail-1.md#googlecloudretailv2completionconfig), [`GoogleCloudRetailV2betaCompletionConfig` (v2beta)](../../rest-schemas/retail/retail-3.md#googlecloudretailv2betacompletionconfig), [`GoogleCloudRetailV2alphaCompletionConfig` (v2alpha)](../../rest-schemas/retail/retail-2.md#googlecloudretailv2alphacompletionconfig)

### `retail.projects.locations.catalogs.getConversationalSearchCustomizationConfig`

- Versions: v2, v2beta, v2alpha
- `GET https://retail.googleapis.com/v2/{+name}/conversationalSearchCustomizationConfig`
- Returns the conversational search customization config for a given catalog.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudRetailV2ConversationalSearchCustomizationConfig` (v2)](../../rest-schemas/retail/retail-1.md#googlecloudretailv2conversationalsearchcustomizationconfig), [`GoogleCloudRetailV2betaConversationalSearchCustomizationConfig` (v2beta)](../../rest-schemas/retail/retail-3.md#googlecloudretailv2betaconversationalsearchcustomizationconfig), [`GoogleCloudRetailV2alphaConversationalSearchCustomizationConfig` (v2alpha)](../../rest-schemas/retail/retail-2.md#googlecloudretailv2alphaconversationalsearchcustomizationconfig)

### `retail.projects.locations.catalogs.getDefaultBranch`

- Versions: v2, v2beta, v2alpha
- `GET https://retail.googleapis.com/v2/{+catalog}:getDefaultBranch`
- Get which branch is currently default branch set by CatalogService.SetDefaultBranch method under a specified parent catalog.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudRetailV2GetDefaultBranchResponse` (v2)](../../rest-schemas/retail/retail-1.md#googlecloudretailv2getdefaultbranchresponse), [`GoogleCloudRetailV2betaGetDefaultBranchResponse` (v2beta)](../../rest-schemas/retail/retail-4.md#googlecloudretailv2betagetdefaultbranchresponse), [`GoogleCloudRetailV2alphaGetDefaultBranchResponse` (v2alpha)](../../rest-schemas/retail/retail-2.md#googlecloudretailv2alphagetdefaultbranchresponse)

### `retail.projects.locations.catalogs.getGenerativeQuestionFeature`

- Versions: v2, v2beta, v2alpha
- `GET https://retail.googleapis.com/v2/{+catalog}/generativeQuestionFeature`
- Manages overal generative question feature state -- enables toggling feature on and off.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudRetailV2GenerativeQuestionsFeatureConfig` (v2)](../../rest-schemas/retail/retail-1.md#googlecloudretailv2generativequestionsfeatureconfig), [`GoogleCloudRetailV2betaGenerativeQuestionsFeatureConfig` (v2beta)](../../rest-schemas/retail/retail-4.md#googlecloudretailv2betagenerativequestionsfeatureconfig), [`GoogleCloudRetailV2alphaGenerativeQuestionsFeatureConfig` (v2alpha)](../../rest-schemas/retail/retail-2.md#googlecloudretailv2alphagenerativequestionsfeatureconfig)

### `retail.projects.locations.catalogs.list`

- Versions: v2, v2beta, v2alpha
- `GET https://retail.googleapis.com/v2/{+parent}/catalogs`
- Lists all the Catalogs associated with the project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudRetailV2ListCatalogsResponse` (v2)](../../rest-schemas/retail/retail-1.md#googlecloudretailv2listcatalogsresponse), [`GoogleCloudRetailV2betaListCatalogsResponse` (v2beta)](../../rest-schemas/retail/retail-4.md#googlecloudretailv2betalistcatalogsresponse), [`GoogleCloudRetailV2alphaListCatalogsResponse` (v2alpha)](../../rest-schemas/retail/retail-2.md#googlecloudretailv2alphalistcatalogsresponse)

### `retail.projects.locations.catalogs.merchantCenterAccountLinks.create`

- Versions: v2alpha
- `POST https://retail.googleapis.com/v2alpha/{+parent}/merchantCenterAccountLinks`
- Creates a MerchantCenterAccountLink.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudRetailV2alphaMerchantCenterAccountLink`; Response: `GoogleLongrunningOperation`

### `retail.projects.locations.catalogs.merchantCenterAccountLinks.delete`

- Versions: v2alpha
- `DELETE https://retail.googleapis.com/v2alpha/{+name}`
- Deletes a MerchantCenterAccountLink. If the MerchantCenterAccountLink to delete does not exist, a NOT_FOUND error is returned.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `retail.projects.locations.catalogs.merchantCenterAccountLinks.list`

- Versions: v2alpha
- `GET https://retail.googleapis.com/v2alpha/{+parent}/merchantCenterAccountLinks`
- Lists all MerchantCenterAccountLinks under the specified parent Catalog.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudRetailV2alphaListMerchantCenterAccountLinksResponse`

### `retail.projects.locations.catalogs.models.create`

- Versions: v2, v2beta, v2alpha
- `POST https://retail.googleapis.com/v2/{+parent}/models`
- Creates a new model.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudRetailV2Model` (v2)](../../rest-schemas/retail/retail-1.md#googlecloudretailv2model), [`GoogleCloudRetailV2betaModel` (v2beta)](../../rest-schemas/retail/retail-4.md#googlecloudretailv2betamodel), [`GoogleCloudRetailV2alphaModel` (v2alpha)](../../rest-schemas/retail/retail-2.md#googlecloudretailv2alphamodel); Response: `GoogleLongrunningOperation`
- Request body fields that not every version has (Discovery documents): `pageOptimizationConfig` (v2alpha only). Send only the fields of the version you call.

### `retail.projects.locations.catalogs.models.delete`

- Versions: v2, v2beta, v2alpha
- `DELETE https://retail.googleapis.com/v2/{+name}`
- Deletes an existing model.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `retail.projects.locations.catalogs.models.get`

- Versions: v2, v2beta, v2alpha
- `GET https://retail.googleapis.com/v2/{+name}`
- Gets a model.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudRetailV2Model` (v2)](../../rest-schemas/retail/retail-1.md#googlecloudretailv2model), [`GoogleCloudRetailV2betaModel` (v2beta)](../../rest-schemas/retail/retail-4.md#googlecloudretailv2betamodel), [`GoogleCloudRetailV2alphaModel` (v2alpha)](../../rest-schemas/retail/retail-2.md#googlecloudretailv2alphamodel)

### `retail.projects.locations.catalogs.models.list`

- Versions: v2, v2beta, v2alpha
- `GET https://retail.googleapis.com/v2/{+parent}/models`
- Lists all the models linked to this event store.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudRetailV2ListModelsResponse` (v2)](../../rest-schemas/retail/retail-1.md#googlecloudretailv2listmodelsresponse), [`GoogleCloudRetailV2betaListModelsResponse` (v2beta)](../../rest-schemas/retail/retail-4.md#googlecloudretailv2betalistmodelsresponse), [`GoogleCloudRetailV2alphaListModelsResponse` (v2alpha)](../../rest-schemas/retail/retail-2.md#googlecloudretailv2alphalistmodelsresponse)

### `retail.projects.locations.catalogs.models.patch`

- Versions: v2, v2beta, v2alpha
- `PATCH https://retail.googleapis.com/v2/{+name}`
- Update of model metadata. Only fields that currently can be updated are: `filtering_option` and `periodic_tuning_state`. If other values are provided, this API method ignores them.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudRetailV2Model` (v2)](../../rest-schemas/retail/retail-1.md#googlecloudretailv2model), [`GoogleCloudRetailV2betaModel` (v2beta)](../../rest-schemas/retail/retail-4.md#googlecloudretailv2betamodel), [`GoogleCloudRetailV2alphaModel` (v2alpha)](../../rest-schemas/retail/retail-2.md#googlecloudretailv2alphamodel); Response: [`GoogleCloudRetailV2Model` (v2)](../../rest-schemas/retail/retail-1.md#googlecloudretailv2model), [`GoogleCloudRetailV2betaModel` (v2beta)](../../rest-schemas/retail/retail-4.md#googlecloudretailv2betamodel), [`GoogleCloudRetailV2alphaModel` (v2alpha)](../../rest-schemas/retail/retail-2.md#googlecloudretailv2alphamodel)
- Request body fields that not every version has (Discovery documents): `pageOptimizationConfig` (v2alpha only). Send only the fields of the version you call.

### `retail.projects.locations.catalogs.models.pause`

- Versions: v2, v2beta, v2alpha
- `POST https://retail.googleapis.com/v2/{+name}:pause`
- Pauses the training of an existing model.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudRetailV2PauseModelRequest` (v2)](../../rest-schemas/retail/retail-1.md#googlecloudretailv2pausemodelrequest), [`GoogleCloudRetailV2betaPauseModelRequest` (v2beta)](../../rest-schemas/retail/retail-4.md#googlecloudretailv2betapausemodelrequest), [`GoogleCloudRetailV2alphaPauseModelRequest` (v2alpha)](../../rest-schemas/retail/retail-3.md#googlecloudretailv2alphapausemodelrequest); Response: [`GoogleCloudRetailV2Model` (v2)](../../rest-schemas/retail/retail-1.md#googlecloudretailv2model), [`GoogleCloudRetailV2betaModel` (v2beta)](../../rest-schemas/retail/retail-4.md#googlecloudretailv2betamodel), [`GoogleCloudRetailV2alphaModel` (v2alpha)](../../rest-schemas/retail/retail-2.md#googlecloudretailv2alphamodel)

### `retail.projects.locations.catalogs.models.resume`

- Versions: v2, v2beta, v2alpha
- `POST https://retail.googleapis.com/v2/{+name}:resume`
- Resumes the training of an existing model.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudRetailV2ResumeModelRequest` (v2)](../../rest-schemas/retail/retail-1.md#googlecloudretailv2resumemodelrequest), [`GoogleCloudRetailV2betaResumeModelRequest` (v2beta)](../../rest-schemas/retail/retail-4.md#googlecloudretailv2betaresumemodelrequest), [`GoogleCloudRetailV2alphaResumeModelRequest` (v2alpha)](../../rest-schemas/retail/retail-3.md#googlecloudretailv2alpharesumemodelrequest); Response: [`GoogleCloudRetailV2Model` (v2)](../../rest-schemas/retail/retail-1.md#googlecloudretailv2model), [`GoogleCloudRetailV2betaModel` (v2beta)](../../rest-schemas/retail/retail-4.md#googlecloudretailv2betamodel), [`GoogleCloudRetailV2alphaModel` (v2alpha)](../../rest-schemas/retail/retail-2.md#googlecloudretailv2alphamodel)

### `retail.projects.locations.catalogs.models.tune`

- Versions: v2, v2beta, v2alpha
- `POST https://retail.googleapis.com/v2/{+name}:tune`
- Tunes an existing model.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudRetailV2TuneModelRequest` (v2)](../../rest-schemas/retail/retail-2.md#googlecloudretailv2tunemodelrequest), [`GoogleCloudRetailV2betaTuneModelRequest` (v2beta)](../../rest-schemas/retail/retail-4.md#googlecloudretailv2betatunemodelrequest), [`GoogleCloudRetailV2alphaTuneModelRequest` (v2alpha)](../../rest-schemas/retail/retail-3.md#googlecloudretailv2alphatunemodelrequest); Response: `GoogleLongrunningOperation`

### `retail.projects.locations.catalogs.operations.get`

- Versions: v2, v2beta, v2alpha
- `GET https://retail.googleapis.com/v2/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `retail.projects.locations.catalogs.operations.list`

- Versions: v2, v2beta, v2alpha
- `GET https://retail.googleapis.com/v2/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `retail.projects.locations.catalogs.patch`

- Versions: v2, v2beta, v2alpha
- `PATCH https://retail.googleapis.com/v2/{+name}`
- Updates the Catalogs.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudRetailV2Catalog` (v2)](../../rest-schemas/retail/retail-1.md#googlecloudretailv2catalog), [`GoogleCloudRetailV2betaCatalog` (v2beta)](../../rest-schemas/retail/retail-3.md#googlecloudretailv2betacatalog), [`GoogleCloudRetailV2alphaCatalog` (v2alpha)](../../rest-schemas/retail/retail-2.md#googlecloudretailv2alphacatalog); Response: [`GoogleCloudRetailV2Catalog` (v2)](../../rest-schemas/retail/retail-1.md#googlecloudretailv2catalog), [`GoogleCloudRetailV2betaCatalog` (v2beta)](../../rest-schemas/retail/retail-3.md#googlecloudretailv2betacatalog), [`GoogleCloudRetailV2alphaCatalog` (v2alpha)](../../rest-schemas/retail/retail-2.md#googlecloudretailv2alphacatalog)
- Request body fields that not every version has (Discovery documents): `merchantCenterLinkingConfig` (v2beta, v2alpha only). Send only the fields of the version you call.

### `retail.projects.locations.catalogs.placements.conversationalSearch`

- Versions: v2, v2beta, v2alpha
- `POST https://retail.googleapis.com/v2/{+placement}:conversationalSearch`
- Performs a conversational search. This feature is only available for users who have Conversational Search enabled.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudRetailV2ConversationalSearchRequest` (v2)](../../rest-schemas/retail/retail-1.md#googlecloudretailv2conversationalsearchrequest), [`GoogleCloudRetailV2betaConversationalSearchRequest` (v2beta)](../../rest-schemas/retail/retail-3.md#googlecloudretailv2betaconversationalsearchrequest), [`GoogleCloudRetailV2alphaConversationalSearchRequest` (v2alpha)](../../rest-schemas/retail/retail-2.md#googlecloudretailv2alphaconversationalsearchrequest); Response: [`GoogleCloudRetailV2ConversationalSearchResponse` (v2)](../../rest-schemas/retail/retail-1.md#googlecloudretailv2conversationalsearchresponse), [`GoogleCloudRetailV2betaConversationalSearchResponse` (v2beta)](../../rest-schemas/retail/retail-3.md#googlecloudretailv2betaconversationalsearchresponse), [`GoogleCloudRetailV2alphaConversationalSearchResponse` (v2alpha)](../../rest-schemas/retail/retail-2.md#googlecloudretailv2alphaconversationalsearchresponse)

### `retail.projects.locations.catalogs.placements.predict`

- Versions: v2, v2beta, v2alpha
- `POST https://retail.googleapis.com/v2/{+placement}:predict`
- Makes a recommendation prediction.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudRetailV2PredictRequest` (v2)](../../rest-schemas/retail/retail-1.md#googlecloudretailv2predictrequest), [`GoogleCloudRetailV2betaPredictRequest` (v2beta)](../../rest-schemas/retail/retail-4.md#googlecloudretailv2betapredictrequest), [`GoogleCloudRetailV2alphaPredictRequest` (v2alpha)](../../rest-schemas/retail/retail-3.md#googlecloudretailv2alphapredictrequest); Response: [`GoogleCloudRetailV2PredictResponse` (v2)](../../rest-schemas/retail/retail-1.md#googlecloudretailv2predictresponse), [`GoogleCloudRetailV2betaPredictResponse` (v2beta)](../../rest-schemas/retail/retail-4.md#googlecloudretailv2betapredictresponse), [`GoogleCloudRetailV2alphaPredictResponse` (v2alpha)](../../rest-schemas/retail/retail-3.md#googlecloudretailv2alphapredictresponse)

### `retail.projects.locations.catalogs.placements.search`

- Versions: v2, v2beta, v2alpha
- `POST https://retail.googleapis.com/v2/{+placement}:search`
- Performs a search. This feature is only available for users who have Retail Search enabled. Enable Retail Search on Cloud Console before using this feature.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudRetailV2SearchRequest` (v2)](../../rest-schemas/retail/retail-1.md#googlecloudretailv2searchrequest), [`GoogleCloudRetailV2betaSearchRequest` (v2beta)](../../rest-schemas/retail/retail-4.md#googlecloudretailv2betasearchrequest), [`GoogleCloudRetailV2alphaSearchRequest` (v2alpha)](../../rest-schemas/retail/retail-3.md#googlecloudretailv2alphasearchrequest); Response: [`GoogleCloudRetailV2SearchResponse` (v2)](../../rest-schemas/retail/retail-2.md#googlecloudretailv2searchresponse), [`GoogleCloudRetailV2betaSearchResponse` (v2beta)](../../rest-schemas/retail/retail-4.md#googlecloudretailv2betasearchresponse), [`GoogleCloudRetailV2alphaSearchResponse` (v2alpha)](../../rest-schemas/retail/retail-3.md#googlecloudretailv2alphasearchresponse)
- Request body fields that not every version has (Discovery documents): `dynamicControls`, `experimentId`, `ignoredControlIds`, `relevanceThreshold` (v2alpha only). Send only the fields of the version you call.

### `retail.projects.locations.catalogs.servingConfigs.addControl`

- Versions: v2, v2beta, v2alpha
- `POST https://retail.googleapis.com/v2/{+servingConfig}:addControl`
- Enables a Control on the specified ServingConfig. The control is added in the last position of the list of controls it belongs to (e.g. if it's a facet spec control it will be applied in the last position of servingConfig.facetSpecIds) Returns a ALREADY_EXISTS error if the control has already been applied. Returns a FAILED_PRECONDITION error if the addition could exceed maximum number of control allowed for that type of control.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudRetailV2AddControlRequest` (v2)](../../rest-schemas/retail/retail-1.md#googlecloudretailv2addcontrolrequest), [`GoogleCloudRetailV2betaAddControlRequest` (v2beta)](../../rest-schemas/retail/retail-3.md#googlecloudretailv2betaaddcontrolrequest), [`GoogleCloudRetailV2alphaAddControlRequest` (v2alpha)](../../rest-schemas/retail/retail-2.md#googlecloudretailv2alphaaddcontrolrequest); Response: [`GoogleCloudRetailV2ServingConfig` (v2)](../../rest-schemas/retail/retail-2.md#googlecloudretailv2servingconfig), [`GoogleCloudRetailV2betaServingConfig` (v2beta)](../../rest-schemas/retail/retail-4.md#googlecloudretailv2betaservingconfig), [`GoogleCloudRetailV2alphaServingConfig` (v2alpha)](../../rest-schemas/retail/retail-3.md#googlecloudretailv2alphaservingconfig)

### `retail.projects.locations.catalogs.servingConfigs.conversationalSearch`

- Versions: v2, v2beta, v2alpha
- `POST https://retail.googleapis.com/v2/{+placement}:conversationalSearch`
- Performs a conversational search. This feature is only available for users who have Conversational Search enabled.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudRetailV2ConversationalSearchRequest` (v2)](../../rest-schemas/retail/retail-1.md#googlecloudretailv2conversationalsearchrequest), [`GoogleCloudRetailV2betaConversationalSearchRequest` (v2beta)](../../rest-schemas/retail/retail-3.md#googlecloudretailv2betaconversationalsearchrequest), [`GoogleCloudRetailV2alphaConversationalSearchRequest` (v2alpha)](../../rest-schemas/retail/retail-2.md#googlecloudretailv2alphaconversationalsearchrequest); Response: [`GoogleCloudRetailV2ConversationalSearchResponse` (v2)](../../rest-schemas/retail/retail-1.md#googlecloudretailv2conversationalsearchresponse), [`GoogleCloudRetailV2betaConversationalSearchResponse` (v2beta)](../../rest-schemas/retail/retail-3.md#googlecloudretailv2betaconversationalsearchresponse), [`GoogleCloudRetailV2alphaConversationalSearchResponse` (v2alpha)](../../rest-schemas/retail/retail-2.md#googlecloudretailv2alphaconversationalsearchresponse)

### `retail.projects.locations.catalogs.servingConfigs.create`

- Versions: v2, v2beta, v2alpha
- `POST https://retail.googleapis.com/v2/{+parent}/servingConfigs`
- Creates a ServingConfig. A maximum of 100 ServingConfigs are allowed in a Catalog, otherwise a FAILED_PRECONDITION error is returned.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudRetailV2ServingConfig` (v2)](../../rest-schemas/retail/retail-2.md#googlecloudretailv2servingconfig), [`GoogleCloudRetailV2betaServingConfig` (v2beta)](../../rest-schemas/retail/retail-4.md#googlecloudretailv2betaservingconfig), [`GoogleCloudRetailV2alphaServingConfig` (v2alpha)](../../rest-schemas/retail/retail-3.md#googlecloudretailv2alphaservingconfig); Response: [`GoogleCloudRetailV2ServingConfig` (v2)](../../rest-schemas/retail/retail-2.md#googlecloudretailv2servingconfig), [`GoogleCloudRetailV2betaServingConfig` (v2beta)](../../rest-schemas/retail/retail-4.md#googlecloudretailv2betaservingconfig), [`GoogleCloudRetailV2alphaServingConfig` (v2alpha)](../../rest-schemas/retail/retail-3.md#googlecloudretailv2alphaservingconfig)

### `retail.projects.locations.catalogs.servingConfigs.delete`

- Versions: v2, v2beta, v2alpha
- `DELETE https://retail.googleapis.com/v2/{+name}`
- Deletes a ServingConfig. Returns a NotFound error if the ServingConfig does not exist.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `retail.projects.locations.catalogs.servingConfigs.get`

- Versions: v2, v2beta, v2alpha
- `GET https://retail.googleapis.com/v2/{+name}`
- Gets a ServingConfig. Returns a NotFound error if the ServingConfig does not exist.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudRetailV2ServingConfig` (v2)](../../rest-schemas/retail/retail-2.md#googlecloudretailv2servingconfig), [`GoogleCloudRetailV2betaServingConfig` (v2beta)](../../rest-schemas/retail/retail-4.md#googlecloudretailv2betaservingconfig), [`GoogleCloudRetailV2alphaServingConfig` (v2alpha)](../../rest-schemas/retail/retail-3.md#googlecloudretailv2alphaservingconfig)

### `retail.projects.locations.catalogs.servingConfigs.list`

- Versions: v2, v2beta, v2alpha
- `GET https://retail.googleapis.com/v2/{+parent}/servingConfigs`
- Lists all ServingConfigs linked to this catalog.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudRetailV2ListServingConfigsResponse` (v2)](../../rest-schemas/retail/retail-1.md#googlecloudretailv2listservingconfigsresponse), [`GoogleCloudRetailV2betaListServingConfigsResponse` (v2beta)](../../rest-schemas/retail/retail-4.md#googlecloudretailv2betalistservingconfigsresponse), [`GoogleCloudRetailV2alphaListServingConfigsResponse` (v2alpha)](../../rest-schemas/retail/retail-2.md#googlecloudretailv2alphalistservingconfigsresponse)

### `retail.projects.locations.catalogs.servingConfigs.patch`

- Versions: v2, v2beta, v2alpha
- `PATCH https://retail.googleapis.com/v2/{+name}`
- Updates a ServingConfig.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudRetailV2ServingConfig` (v2)](../../rest-schemas/retail/retail-2.md#googlecloudretailv2servingconfig), [`GoogleCloudRetailV2betaServingConfig` (v2beta)](../../rest-schemas/retail/retail-4.md#googlecloudretailv2betaservingconfig), [`GoogleCloudRetailV2alphaServingConfig` (v2alpha)](../../rest-schemas/retail/retail-3.md#googlecloudretailv2alphaservingconfig); Response: [`GoogleCloudRetailV2ServingConfig` (v2)](../../rest-schemas/retail/retail-2.md#googlecloudretailv2servingconfig), [`GoogleCloudRetailV2betaServingConfig` (v2beta)](../../rest-schemas/retail/retail-4.md#googlecloudretailv2betaservingconfig), [`GoogleCloudRetailV2alphaServingConfig` (v2alpha)](../../rest-schemas/retail/retail-3.md#googlecloudretailv2alphaservingconfig)

### `retail.projects.locations.catalogs.servingConfigs.predict`

- Versions: v2, v2beta, v2alpha
- `POST https://retail.googleapis.com/v2/{+placement}:predict`
- Makes a recommendation prediction.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudRetailV2PredictRequest` (v2)](../../rest-schemas/retail/retail-1.md#googlecloudretailv2predictrequest), [`GoogleCloudRetailV2betaPredictRequest` (v2beta)](../../rest-schemas/retail/retail-4.md#googlecloudretailv2betapredictrequest), [`GoogleCloudRetailV2alphaPredictRequest` (v2alpha)](../../rest-schemas/retail/retail-3.md#googlecloudretailv2alphapredictrequest); Response: [`GoogleCloudRetailV2PredictResponse` (v2)](../../rest-schemas/retail/retail-1.md#googlecloudretailv2predictresponse), [`GoogleCloudRetailV2betaPredictResponse` (v2beta)](../../rest-schemas/retail/retail-4.md#googlecloudretailv2betapredictresponse), [`GoogleCloudRetailV2alphaPredictResponse` (v2alpha)](../../rest-schemas/retail/retail-3.md#googlecloudretailv2alphapredictresponse)

### `retail.projects.locations.catalogs.servingConfigs.removeControl`

- Versions: v2, v2beta, v2alpha
- `POST https://retail.googleapis.com/v2/{+servingConfig}:removeControl`
- Disables a Control on the specified ServingConfig. The control is removed from the ServingConfig. Returns a NOT_FOUND error if the Control is not enabled for the ServingConfig.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudRetailV2RemoveControlRequest` (v2)](../../rest-schemas/retail/retail-1.md#googlecloudretailv2removecontrolrequest), [`GoogleCloudRetailV2betaRemoveControlRequest` (v2beta)](../../rest-schemas/retail/retail-4.md#googlecloudretailv2betaremovecontrolrequest), [`GoogleCloudRetailV2alphaRemoveControlRequest` (v2alpha)](../../rest-schemas/retail/retail-3.md#googlecloudretailv2alpharemovecontrolrequest); Response: [`GoogleCloudRetailV2ServingConfig` (v2)](../../rest-schemas/retail/retail-2.md#googlecloudretailv2servingconfig), [`GoogleCloudRetailV2betaServingConfig` (v2beta)](../../rest-schemas/retail/retail-4.md#googlecloudretailv2betaservingconfig), [`GoogleCloudRetailV2alphaServingConfig` (v2alpha)](../../rest-schemas/retail/retail-3.md#googlecloudretailv2alphaservingconfig)

### `retail.projects.locations.catalogs.servingConfigs.search`

- Versions: v2, v2beta, v2alpha
- `POST https://retail.googleapis.com/v2/{+placement}:search`
- Performs a search. This feature is only available for users who have Retail Search enabled. Enable Retail Search on Cloud Console before using this feature.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudRetailV2SearchRequest` (v2)](../../rest-schemas/retail/retail-1.md#googlecloudretailv2searchrequest), [`GoogleCloudRetailV2betaSearchRequest` (v2beta)](../../rest-schemas/retail/retail-4.md#googlecloudretailv2betasearchrequest), [`GoogleCloudRetailV2alphaSearchRequest` (v2alpha)](../../rest-schemas/retail/retail-3.md#googlecloudretailv2alphasearchrequest); Response: [`GoogleCloudRetailV2SearchResponse` (v2)](../../rest-schemas/retail/retail-2.md#googlecloudretailv2searchresponse), [`GoogleCloudRetailV2betaSearchResponse` (v2beta)](../../rest-schemas/retail/retail-4.md#googlecloudretailv2betasearchresponse), [`GoogleCloudRetailV2alphaSearchResponse` (v2alpha)](../../rest-schemas/retail/retail-3.md#googlecloudretailv2alphasearchresponse)
- Request body fields that not every version has (Discovery documents): `dynamicControls`, `experimentId`, `ignoredControlIds`, `relevanceThreshold` (v2alpha only). Send only the fields of the version you call.

### `retail.projects.locations.catalogs.setDefaultBranch`

- Versions: v2, v2beta, v2alpha
- `POST https://retail.googleapis.com/v2/{+catalog}:setDefaultBranch`
- Set a specified branch id as default branch. API methods such as SearchService.Search, ProductService.GetProduct, ProductService.ListProducts will treat requests using "default_branch" to the actual branch id set as default. For example, if `projects/*/locations/*/catalogs/*/branches/1` is set as default, setting SearchRequest.branch to `projects/*/locations/*/catalogs/*/branches/default_branch` is equivalent to setting SearchRequest.branch to `projects/*/locations/*/catalogs/*/branches/1`. Using multiple branches can be useful when developers would like to have a staging branch to test and verify for future usage. When it becomes ready, developers switch on the staging branch using this API while keeping using `projects/*/locations/*/catalogs/*/branches/default_branch` as SearchRequest.branch to route the traffic to this staging branch. CAUTION: If you have live predict/search traffic, switching the default branch could potentially cause outages if the ID space of the new branch is very different from the old one. More specifically: \* PredictionService will only return product IDs from branch {newBranch}. \* SearchService will only return product IDs from branch {newBranch} (if branch is not explicitly set). \* UserEventService will only join events with products from branch {newBranch}.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudRetailV2SetDefaultBranchRequest` (v2)](../../rest-schemas/retail/retail-2.md#googlecloudretailv2setdefaultbranchrequest), [`GoogleCloudRetailV2betaSetDefaultBranchRequest` (v2beta)](../../rest-schemas/retail/retail-4.md#googlecloudretailv2betasetdefaultbranchrequest), [`GoogleCloudRetailV2alphaSetDefaultBranchRequest` (v2alpha)](../../rest-schemas/retail/retail-3.md#googlecloudretailv2alphasetdefaultbranchrequest); Response: `GoogleProtobufEmpty`

### `retail.projects.locations.catalogs.updateAttributesConfig`

- Versions: v2, v2beta, v2alpha
- `PATCH https://retail.googleapis.com/v2/{+name}`
- Updates the AttributesConfig. The catalog attributes in the request will be updated in the catalog, or inserted if they do not exist. Existing catalog attributes not included in the request will remain unchanged. Attributes that are assigned to products, but do not exist at the catalog level, are always included in the response. The product attribute is assigned default values for missing catalog attribute fields, e.g., searchable and dynamic facetable options.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudRetailV2AttributesConfig` (v2)](../../rest-schemas/retail/retail-1.md#googlecloudretailv2attributesconfig), [`GoogleCloudRetailV2betaAttributesConfig` (v2beta)](../../rest-schemas/retail/retail-3.md#googlecloudretailv2betaattributesconfig), [`GoogleCloudRetailV2alphaAttributesConfig` (v2alpha)](../../rest-schemas/retail/retail-2.md#googlecloudretailv2alphaattributesconfig); Response: [`GoogleCloudRetailV2AttributesConfig` (v2)](../../rest-schemas/retail/retail-1.md#googlecloudretailv2attributesconfig), [`GoogleCloudRetailV2betaAttributesConfig` (v2beta)](../../rest-schemas/retail/retail-3.md#googlecloudretailv2betaattributesconfig), [`GoogleCloudRetailV2alphaAttributesConfig` (v2alpha)](../../rest-schemas/retail/retail-2.md#googlecloudretailv2alphaattributesconfig)

### `retail.projects.locations.catalogs.updateCompletionConfig`

- Versions: v2, v2beta, v2alpha
- `PATCH https://retail.googleapis.com/v2/{+name}`
- Updates the CompletionConfigs.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudRetailV2CompletionConfig` (v2)](../../rest-schemas/retail/retail-1.md#googlecloudretailv2completionconfig), [`GoogleCloudRetailV2betaCompletionConfig` (v2beta)](../../rest-schemas/retail/retail-3.md#googlecloudretailv2betacompletionconfig), [`GoogleCloudRetailV2alphaCompletionConfig` (v2alpha)](../../rest-schemas/retail/retail-2.md#googlecloudretailv2alphacompletionconfig); Response: [`GoogleCloudRetailV2CompletionConfig` (v2)](../../rest-schemas/retail/retail-1.md#googlecloudretailv2completionconfig), [`GoogleCloudRetailV2betaCompletionConfig` (v2beta)](../../rest-schemas/retail/retail-3.md#googlecloudretailv2betacompletionconfig), [`GoogleCloudRetailV2alphaCompletionConfig` (v2alpha)](../../rest-schemas/retail/retail-2.md#googlecloudretailv2alphacompletionconfig)
- Request body fields that not every version has (Discovery documents): `enableAgentPrompts` (v2alpha only). Send only the fields of the version you call.

### `retail.projects.locations.catalogs.updateConversationalSearchCustomizationConfig`

- Versions: v2, v2beta, v2alpha
- `PATCH https://retail.googleapis.com/v2/{+catalog}/conversationalSearchCustomizationConfig`
- Updates the conversational search customization config for a given catalog.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudRetailV2ConversationalSearchCustomizationConfig` (v2)](../../rest-schemas/retail/retail-1.md#googlecloudretailv2conversationalsearchcustomizationconfig), [`GoogleCloudRetailV2betaConversationalSearchCustomizationConfig` (v2beta)](../../rest-schemas/retail/retail-3.md#googlecloudretailv2betaconversationalsearchcustomizationconfig), [`GoogleCloudRetailV2alphaConversationalSearchCustomizationConfig` (v2alpha)](../../rest-schemas/retail/retail-2.md#googlecloudretailv2alphaconversationalsearchcustomizationconfig); Response: [`GoogleCloudRetailV2ConversationalSearchCustomizationConfig` (v2)](../../rest-schemas/retail/retail-1.md#googlecloudretailv2conversationalsearchcustomizationconfig), [`GoogleCloudRetailV2betaConversationalSearchCustomizationConfig` (v2beta)](../../rest-schemas/retail/retail-3.md#googlecloudretailv2betaconversationalsearchcustomizationconfig), [`GoogleCloudRetailV2alphaConversationalSearchCustomizationConfig` (v2alpha)](../../rest-schemas/retail/retail-2.md#googlecloudretailv2alphaconversationalsearchcustomizationconfig)

### `retail.projects.locations.catalogs.updateGenerativeQuestion`

- Versions: v2, v2beta, v2alpha
- `PATCH https://retail.googleapis.com/v2/{+catalog}/generativeQuestion`
- Allows management of individual questions.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudRetailV2GenerativeQuestionConfig` (v2)](../../rest-schemas/retail/retail-1.md#googlecloudretailv2generativequestionconfig), [`GoogleCloudRetailV2betaGenerativeQuestionConfig` (v2beta)](../../rest-schemas/retail/retail-4.md#googlecloudretailv2betagenerativequestionconfig), [`GoogleCloudRetailV2alphaGenerativeQuestionConfig` (v2alpha)](../../rest-schemas/retail/retail-2.md#googlecloudretailv2alphagenerativequestionconfig); Response: [`GoogleCloudRetailV2GenerativeQuestionConfig` (v2)](../../rest-schemas/retail/retail-1.md#googlecloudretailv2generativequestionconfig), [`GoogleCloudRetailV2betaGenerativeQuestionConfig` (v2beta)](../../rest-schemas/retail/retail-4.md#googlecloudretailv2betagenerativequestionconfig), [`GoogleCloudRetailV2alphaGenerativeQuestionConfig` (v2alpha)](../../rest-schemas/retail/retail-2.md#googlecloudretailv2alphagenerativequestionconfig)

### `retail.projects.locations.catalogs.updateGenerativeQuestionFeature`

- Versions: v2, v2beta, v2alpha
- `PATCH https://retail.googleapis.com/v2/{+catalog}/generativeQuestionFeature`
- Manages overal generative question feature state -- enables toggling feature on and off.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudRetailV2GenerativeQuestionsFeatureConfig` (v2)](../../rest-schemas/retail/retail-1.md#googlecloudretailv2generativequestionsfeatureconfig), [`GoogleCloudRetailV2betaGenerativeQuestionsFeatureConfig` (v2beta)](../../rest-schemas/retail/retail-4.md#googlecloudretailv2betagenerativequestionsfeatureconfig), [`GoogleCloudRetailV2alphaGenerativeQuestionsFeatureConfig` (v2alpha)](../../rest-schemas/retail/retail-2.md#googlecloudretailv2alphagenerativequestionsfeatureconfig); Response: [`GoogleCloudRetailV2GenerativeQuestionsFeatureConfig` (v2)](../../rest-schemas/retail/retail-1.md#googlecloudretailv2generativequestionsfeatureconfig), [`GoogleCloudRetailV2betaGenerativeQuestionsFeatureConfig` (v2beta)](../../rest-schemas/retail/retail-4.md#googlecloudretailv2betagenerativequestionsfeatureconfig), [`GoogleCloudRetailV2alphaGenerativeQuestionsFeatureConfig` (v2alpha)](../../rest-schemas/retail/retail-2.md#googlecloudretailv2alphagenerativequestionsfeatureconfig)

### `retail.projects.locations.catalogs.userEvents.collect`

- Versions: v2, v2beta, v2alpha
- `POST https://retail.googleapis.com/v2/{+parent}/userEvents:collect`
- Writes a single user event from the browser. For larger user event payload over 16 KB, the POST method should be used instead, otherwise a 400 Bad Request error is returned. This method is used only by the AI Commerce Search API JavaScript pixel and Google Tag Manager. Users should not call this method directly.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudRetailV2CollectUserEventRequest` (v2)](../../rest-schemas/retail/retail-1.md#googlecloudretailv2collectusereventrequest), [`GoogleCloudRetailV2betaCollectUserEventRequest` (v2beta)](../../rest-schemas/retail/retail-3.md#googlecloudretailv2betacollectusereventrequest), [`GoogleCloudRetailV2alphaCollectUserEventRequest` (v2alpha)](../../rest-schemas/retail/retail-2.md#googlecloudretailv2alphacollectusereventrequest); Response: `GoogleApiHttpBody`

### `retail.projects.locations.catalogs.userEvents.export`

- Versions: v2beta, v2alpha
- `POST https://retail.googleapis.com/v2beta/{+parent}/userEvents:export`
- Exports user events. `Operation.response` is of type `ExportResponse`. `Operation.metadata` is of type `ExportMetadata`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudRetailV2betaExportUserEventsRequest` (v2beta)](../../rest-schemas/retail/retail-4.md#googlecloudretailv2betaexportusereventsrequest), [`GoogleCloudRetailV2alphaExportUserEventsRequest` (v2alpha)](../../rest-schemas/retail/retail-2.md#googlecloudretailv2alphaexportusereventsrequest); Response: `GoogleLongrunningOperation`

### `retail.projects.locations.catalogs.userEvents.import`

- Versions: v2, v2beta, v2alpha
- `POST https://retail.googleapis.com/v2/{+parent}/userEvents:import`
- Bulk import of User events. Request processing might be synchronous. Events that already exist are skipped. Use this method for backfilling historical user events. `Operation.response` is of type `ImportResponse`. Note that it is possible for a subset of the items to be successfully inserted. `Operation.metadata` is of type `ImportMetadata`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudRetailV2ImportUserEventsRequest` (v2)](../../rest-schemas/retail/retail-1.md#googlecloudretailv2importusereventsrequest), [`GoogleCloudRetailV2betaImportUserEventsRequest` (v2beta)](../../rest-schemas/retail/retail-4.md#googlecloudretailv2betaimportusereventsrequest), [`GoogleCloudRetailV2alphaImportUserEventsRequest` (v2alpha)](../../rest-schemas/retail/retail-2.md#googlecloudretailv2alphaimportusereventsrequest); Response: `GoogleLongrunningOperation`

### `retail.projects.locations.catalogs.userEvents.purge`

- Versions: v2, v2beta, v2alpha
- `POST https://retail.googleapis.com/v2/{+parent}/userEvents:purge`
- Deletes permanently all user events specified by the filter provided. Depending on the number of events specified by the filter, this operation could take hours or days to complete. To test a filter, use the list command first.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudRetailV2PurgeUserEventsRequest` (v2)](../../rest-schemas/retail/retail-1.md#googlecloudretailv2purgeusereventsrequest), [`GoogleCloudRetailV2betaPurgeUserEventsRequest` (v2beta)](../../rest-schemas/retail/retail-4.md#googlecloudretailv2betapurgeusereventsrequest), [`GoogleCloudRetailV2alphaPurgeUserEventsRequest` (v2alpha)](../../rest-schemas/retail/retail-3.md#googlecloudretailv2alphapurgeusereventsrequest); Response: `GoogleLongrunningOperation`

### `retail.projects.locations.catalogs.userEvents.rejoin`

- Versions: v2, v2beta, v2alpha
- `POST https://retail.googleapis.com/v2/{+parent}/userEvents:rejoin`
- Starts a user-event rejoin operation with latest product catalog. Events are not annotated with detailed product information for products that are missing from the catalog when the user event is ingested. These events are stored as unjoined events with limited usage on training and serving. You can use this method to start a join operation on specified events with the latest version of product catalog. You can also use this method to correct events joined with the wrong product catalog. A rejoin operation can take hours or days to complete.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudRetailV2RejoinUserEventsRequest` (v2)](../../rest-schemas/retail/retail-1.md#googlecloudretailv2rejoinusereventsrequest), [`GoogleCloudRetailV2betaRejoinUserEventsRequest` (v2beta)](../../rest-schemas/retail/retail-4.md#googlecloudretailv2betarejoinusereventsrequest), [`GoogleCloudRetailV2alphaRejoinUserEventsRequest` (v2alpha)](../../rest-schemas/retail/retail-3.md#googlecloudretailv2alpharejoinusereventsrequest); Response: `GoogleLongrunningOperation`

### `retail.projects.locations.catalogs.userEvents.write`

- Versions: v2, v2beta, v2alpha
- `POST https://retail.googleapis.com/v2/{+parent}/userEvents:write`
- Writes a single user event.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudRetailV2UserEvent` (v2)](../../rest-schemas/retail/retail-2.md#googlecloudretailv2userevent), [`GoogleCloudRetailV2betaUserEvent` (v2beta)](../../rest-schemas/retail/retail-4.md#googlecloudretailv2betauserevent), [`GoogleCloudRetailV2alphaUserEvent` (v2alpha)](../../rest-schemas/retail/retail-3.md#googlecloudretailv2alphauserevent); Response: [`GoogleCloudRetailV2UserEvent` (v2)](../../rest-schemas/retail/retail-2.md#googlecloudretailv2userevent), [`GoogleCloudRetailV2betaUserEvent` (v2beta)](../../rest-schemas/retail/retail-4.md#googlecloudretailv2betauserevent), [`GoogleCloudRetailV2alphaUserEvent` (v2alpha)](../../rest-schemas/retail/retail-3.md#googlecloudretailv2alphauserevent)

### `retail.projects.locations.operations.get`

- Versions: v2, v2beta, v2alpha
- `GET https://retail.googleapis.com/v2/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `retail.projects.locations.operations.list`

- Versions: v2, v2beta, v2alpha
- `GET https://retail.googleapis.com/v2/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `retail.projects.operations.get`

- Versions: v2, v2beta, v2alpha
- `GET https://retail.googleapis.com/v2/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `retail.projects.operations.list`

- Versions: v2, v2beta, v2alpha
- `GET https://retail.googleapis.com/v2/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `retail.projects.retailProject.acceptTerms`

- Versions: v2alpha
- `POST https://retail.googleapis.com/v2alpha/{+project}:acceptTerms`
- Accepts service terms for this project. By making requests to this API, you agree to the terms of service linked below. https://cloud.google.com/retail/data-use-terms
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudRetailV2alphaAcceptTermsRequest`; Response: `GoogleCloudRetailV2alphaProject`

### `retail.projects.updateAlertConfig`

- Versions: v2beta, v2alpha
- `PATCH https://retail.googleapis.com/v2beta/{+name}`
- Update the alert config of the requested project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudRetailV2betaAlertConfig` (v2beta)](../../rest-schemas/retail/retail-3.md#googlecloudretailv2betaalertconfig), [`GoogleCloudRetailV2alphaAlertConfig` (v2alpha)](../../rest-schemas/retail/retail-2.md#googlecloudretailv2alphaalertconfig); Response: [`GoogleCloudRetailV2betaAlertConfig` (v2beta)](../../rest-schemas/retail/retail-3.md#googlecloudretailv2betaalertconfig), [`GoogleCloudRetailV2alphaAlertConfig` (v2alpha)](../../rest-schemas/retail/retail-2.md#googlecloudretailv2alphaalertconfig)

### `retail.projects.updateLoggingConfig`

- Versions: v2alpha
- `PATCH https://retail.googleapis.com/v2alpha/{+name}`
- Updates the LoggingConfig of the requested project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudRetailV2alphaLoggingConfig`; Response: `GoogleCloudRetailV2alphaLoggingConfig`

### Example request

Generated from the Discovery entry of `retail.projects.locations.catalogs.branches.operations.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v2/projects/PROJECT/locations/LOCATION/catalogs/CATALOG/branches/BRANCH/operations/OPERATION HTTP/1.1
Host: retail.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `retail.projects.enrollSolution` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `project` | path | string | yes | Required. Full resource name of parent. Format: `projects/{project_number_or_id}` |

### `retail.projects.getAlertConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Full AlertConfig resource name./alertConfig. Format for this method (from its `flatPath`): `projects/{projectsId}/alertConfig`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `retail.projects.getLoggingConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Full LoggingConfig resource name./loggingConfig. Format for this method (from its `flatPath`): `projects/{projectsId}/loggingConfig`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `retail.projects.getRetailProject` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Full resource name of the project. Format: `projects/{project_number_or_id}/retailProject` Format for this method (from its `flatPath`): `projects/{projectsId}/retailProject`. |

### `retail.projects.listEnrolledSolutions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Full resource name of parent. Format: `projects/{project_number_or_id}` |

### `retail.projects.locations.catalogs.attributesConfig.addCatalogAttribute` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `attributesConfig` | path | string | yes | Required. Full AttributesConfig resource name. Format: `projects/{project_number}/locations/{location_id}/catalogs/{catalog_id}/attributesConfig` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/catalogs/{catalogsId}/attributesConfig`. |

### `retail.projects.locations.catalogs.attributesConfig.batchRemoveCatalogAttributes` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `attributesConfig` | path | string | yes | Required. The attributes config resource shared by all catalog attributes being deleted. Format: `projects/{project_number}/locations/{location_id}/catalogs/{catalog_id}/attributesConfig` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/catalogs/{catalogsId}/attributesConfig`. |

### `retail.projects.locations.catalogs.attributesConfig.removeCatalogAttribute` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `attributesConfig` | path | string | yes | Required. Full AttributesConfig resource name. Format: `projects/{project_number}/locations/{location_id}/catalogs/{catalog_id}/attributesConfig` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/catalogs/{catalogsId}/attributesConfig`. |

### `retail.projects.locations.catalogs.attributesConfig.replaceCatalogAttribute` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `attributesConfig` | path | string | yes | Required. Full AttributesConfig resource name. Format: `projects/{project_number}/locations/{location_id}/catalogs/{catalog_id}/attributesConfig` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/catalogs/{catalogsId}/attributesConfig`. |

### `retail.projects.locations.catalogs.branches.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the branch to retrieve. Format: `projects/*/locations/global/catalogs/default_catalog/branches/some_branch_id`. "default_branch" can be used as a special branch_id, it returns the default branch that has been set for the catalog. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/catalogs/{catalogsId}/branches/{branchesId}`. |
| `view` | query | string enum | no | The view to apply to the returned Branch. Defaults to \[Branch.BranchView.BASIC\] if unspecified. See documentation of fields of Branch to find what fields are excluded from BASIC view. Values: `BRANCH_VIEW_UNSPECIFIED`, `BRANCH_VIEW_BASIC`, `BRANCH_VIEW_FULL`. |

### `retail.projects.locations.catalogs.branches.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent catalog resource name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/catalogs/{catalogsId}`. |
| `view` | query | string enum | no | The view to apply to the returned Branch. Defaults to \[Branch.BranchView.BASIC\] if unspecified. See documentation of fields of Branch to find what fields are excluded from BASIC view. Values: `BRANCH_VIEW_UNSPECIFIED`, `BRANCH_VIEW_BASIC`, `BRANCH_VIEW_FULL`. |

### `retail.projects.locations.catalogs.branches.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/catalogs/{catalogsId}/branches/{branchesId}/operations/{operationsId}`. |

### `retail.projects.locations.catalogs.branches.places.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/catalogs/{catalogsId}/branches/{branchesId}/places/{placesId}/operations/{operationsId}`. |

### `retail.projects.locations.catalogs.branches.products.addFulfillmentPlaces` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `product` | path | string | yes | Required. Full resource name of Product, such as `projects/*/locations/global/catalogs/default_catalog/branches/default_branch/products/some_product_id`. If the caller does not have permission to access the Product, regardless of whether or not it exists, a PERMISSION_DENIED error is returned. |

### `retail.projects.locations.catalogs.branches.products.addLocalInventories` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `product` | path | string | yes | Required. Full resource name of Product, such as `projects/*/locations/global/catalogs/default_catalog/branches/default_branch/products/some_product_id`. If the caller does not have permission to access the Product, regardless of whether or not it exists, a PERMISSION_DENIED error is returned. |

### `retail.projects.locations.catalogs.branches.products.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent catalog resource name, such as `projects/*/locations/global/catalogs/default_catalog/branches/default_branch`. |
| `productId` | query | string | yes | Required. The ID to use for the Product, which will become the final component of the Product.name. If the caller does not have permission to create the Product, regardless of whether or not it exists, a PERMISSION_DENIED error is returned. This field must be unique among all Products with the same parent. Otherwise, an ALREADY_EXISTS error is returned. This field must be a UTF-8 encoded string with a length limit of 128 characters. Otherwise, an INVALID_ARGUMENT error is returned. |

### `retail.projects.locations.catalogs.branches.products.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Full resource name of Product, such as `projects/*/locations/global/catalogs/default_catalog/branches/default_branch/products/some_product_id`. If the caller does not have permission to delete the Product, regardless of whether or not it exists, a PERMISSION_DENIED error is returned. If the Product to delete does not exist, a NOT_FOUND error is returned. The Product to delete can neither be a Product.Type.COLLECTION Product member nor a Product.Type.PRIMARY Product with more than one variants. Otherwise, an INVALID_ARGUMENT error is returned. All inventory information for the named Product will be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/catalogs/{catalogsId}/branches/{branchesId}/products/{productsId}`. |
| `force` | query | boolean | no | This value only applies to the case when the target product is of type PRIMARY. When deleting a product of VARIANT/COLLECTION type, this value will be ignored. When set to true, the subsequent variant products will be deleted. When set to false, if the primary product has active variant products, an error will be returned. Only in v2alpha (not in v2, v2beta). |

### `retail.projects.locations.catalogs.branches.products.export` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Resource name of a Branch, and `default_branch` for branch_id component is supported. For example `projects/1234/locations/global/catalogs/default_catalog/branches/default_branch` |

### `retail.projects.locations.catalogs.branches.products.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Full resource name of Product, such as `projects/*/locations/global/catalogs/default_catalog/branches/default_branch/products/some_product_id`. If the caller does not have permission to access the Product, regardless of whether or not it exists, a PERMISSION_DENIED error is returned. If the requested Product does not exist, a NOT_FOUND error is returned. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/catalogs/{catalogsId}/branches/{branchesId}/products/{productsId}`. |

### `retail.projects.locations.catalogs.branches.products.import` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. `projects/1234/locations/global/catalogs/default_catalog/branches/default_branch` If no updateMask is specified, requires products.create permission. If updateMask is specified, requires products.update permission. |

### `retail.projects.locations.catalogs.branches.products.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent branch resource name, such as `projects/*/locations/global/catalogs/default_catalog/branches/0`. Use `default_branch` as the branch ID, to list products under the default branch. If the caller does not have permission to list Products under this branch, regardless of whether or not this branch exists, a PERMISSION_DENIED error is returned. |
| `filter` | query | string | no | A filter to apply on the list results. Supported features: \* List all the products under the parent branch if filter is unset. \* List Product.Type.VARIANT Products sharing the same Product.Type.PRIMARY Product. For example: `primary_product_id = "some_product_id"` \* List Products bundled in a Product.Type.COLLECTION Product. For example: `collection_product_id = "some_product_id"` \* List Products with a partibular type. For example: `type = "PRIMARY"` `type = "VARIANT"` `type = "COLLECTION"` If the field is unrecognizable, an INVALID_ARGUMENT error is returned. If the specified Product.Type.PRIMARY Product or Product.Type.COLLECTION Product does not exist, a NOT_FOUND error is returned. |
| `pageSize` | query | integer (int32) | no | Maximum number of Products to return. If unspecified, defaults to 100. The maximum allowed value is 1000. Values above 1000 will be coerced to 1000. If this field is negative, an INVALID_ARGUMENT error is returned. |
| `pageToken` | query | string | no | A page token ListProductsResponse.next_page_token, received from a previous ProductService.ListProducts call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to ProductService.ListProducts must match the call that provided the page token. Otherwise, an INVALID_ARGUMENT error is returned. In the REST JSON response the field is `nextPageToken` (`GoogleCloudRetailV2ListProductsResponse`); pass its value as `pageToken`. |
| `readMask` | query | string (google-fieldmask) | no | The fields of Product to return in the responses. If not set or empty, the following fields are returned: \* Product.name \* Product.id \* Product.title \* Product.uri \* Product.images \* Product.price_info \* Product.brands If "\*" is provided, all fields are returned. Product.name is always returned no matter what mask is set. If an unsupported or unknown field is provided, an INVALID_ARGUMENT error is returned. |
| `requireTotalSize` | query | boolean | no | If true and page_token is empty, ListProductsResponse.total_size is set to the total count of matched items irrespective of pagination. Notice that setting this field to true affects the performance. Only in v2alpha (not in v2, v2beta). |

### `retail.projects.locations.catalogs.branches.products.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. Full resource name of the product, such as `projects/*/locations/global/catalogs/default_catalog/branches/default_branch/products/product_id`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/catalogs/{catalogsId}/branches/{branchesId}/products/{productsId}`. |
| `allowMissing` | query | boolean | no | If set to true, and the Product is not found, a new Product will be created. In this situation, `update_mask` is ignored. |
| `updateMask` | query | string (google-fieldmask) | no | Indicates which fields in the provided Product to update. The immutable and output only fields are NOT supported. If not set, all supported fields (the fields that are neither immutable nor output only) are updated. If an unsupported or unknown field is provided, an INVALID_ARGUMENT error is returned. The attribute key can be updated by setting the mask path as "attributes.${key_name}". If a key name is present in the mask but not in the patching product from the request, this key will be deleted after the update. |

### `retail.projects.locations.catalogs.branches.products.purge` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the branch under which the products are created. The format is `projects/${projectId}/locations/global/catalogs/${catalogId}/branches/${branchId}` |

### `retail.projects.locations.catalogs.branches.products.removeFulfillmentPlaces` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `product` | path | string | yes | Required. Full resource name of Product, such as `projects/*/locations/global/catalogs/default_catalog/branches/default_branch/products/some_product_id`. If the caller does not have permission to access the Product, regardless of whether or not it exists, a PERMISSION_DENIED error is returned. |

### `retail.projects.locations.catalogs.branches.products.removeLocalInventories` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `product` | path | string | yes | Required. Full resource name of Product, such as `projects/*/locations/global/catalogs/default_catalog/branches/default_branch/products/some_product_id`. If the caller does not have permission to access the Product, regardless of whether or not it exists, a PERMISSION_DENIED error is returned. |

### `retail.projects.locations.catalogs.branches.products.setInventory` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. Full resource name of the product, such as `projects/*/locations/global/catalogs/default_catalog/branches/default_branch/products/product_id`. |

### `retail.projects.locations.catalogs.completeQuery` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `catalog` | path | string | yes | Required. Catalog for which the completion is performed. Full resource name of catalog, such as `projects/*/locations/global/catalogs/default_catalog`. |
| `dataset` | query | string | no | Determines which dataset to use for fetching completion. "user-data" will use the dataset imported through CompletionService.ImportCompletionData. `cloud-retail` will use the dataset generated by Cloud Retail based on user events. If left empty, completions will be fetched from the `user-data` dataset. Current supported values: \* user-data \* cloud-retail: This option requires enabling auto-learning function first. See guidelines (https://cloud.google.com/retail/docs/completion-overview#generated-completion-dataset). |
| `deviceType` | query | string | no | The device type context for completion suggestions. We recommend that you leave this field empty. It can apply different suggestions on different device types, e.g. `DESKTOP`, `MOBILE`. If it is empty, the suggestions are across all device types. Supported formats: \* `UNKNOWN_DEVICE_TYPE` \* `DESKTOP` \* `MOBILE` \* A customized string starts with `OTHER_`, e.g. `OTHER_IPHONE`. |
| `enableAttributeSuggestions` | query | boolean | no | If true, attribute suggestions are enabled and provided in the response. This field is only available for the `cloud-retail` dataset. |
| `entity` | query | string | no | The entity for customers who run multiple entities, domains, sites, or regions, for example, `Google US`, `Google Ads`, `Waymo`, `google.com`, `youtube.com`, etc. If this is set, it must be an exact match with UserEvent.entity to get per-entity autocomplete results. This field will be applied to `completion_results` only. It has no effect on the `attribute_results`. Also, this entity should be limited to 256 characters, if too long, it will be truncated to 256 characters in both generation and serving time, and may lead to mis-match. To ensure it works, please set the entity with string within 256 characters. |
| `languageCodes` | query | repeated string | no | Note that this field applies for `user-data` dataset only. For requests with `cloud-retail` dataset, setting this field has no effect. The language filters applied to the output suggestions. If set, it should contain the language of the query. If not set, suggestions are returned without considering language restrictions. This is the BCP-47 language code, such as "en-US" or "sr-Latn". For more information, see Tags for Identifying Languages (https://tools.ietf.org/html/bcp47). The maximum number of language codes is 3. |
| `maxSuggestions` | query | integer (int32) | no | Completion max suggestions. If left unset or set to 0, then will fallback to the configured value CompletionConfig.max_suggestions. The maximum allowed max suggestions is 20. If it is set higher, it will be capped by 20. |
| `query` | query | string | yes | Required. The query used to generate suggestions. The maximum number of allowed characters is 255. |
| `visitorId` | query | string | no | Recommended field. A unique identifier for tracking visitors. For example, this could be implemented with an HTTP cookie, which should be able to uniquely identify a visitor on a single device. This unique identifier should not change if the visitor logs in or out of the website. The field must be a UTF-8 encoded string with a length limit of 128 characters. Otherwise, an INVALID_ARGUMENT error is returned. |

### `retail.projects.locations.catalogs.completionData.import` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The catalog which the suggestions dataset belongs to. Format: `projects/1234/locations/global/catalogs/default_catalog`. |

### `retail.projects.locations.catalogs.controls.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Full resource name of parent catalog. Format: `projects/{project_number}/locations/{location_id}/catalogs/{catalog_id}` |
| `controlId` | query | string | yes | Required. The ID to use for the Control, which will become the final component of the Control's resource name. This value should be 4-63 characters, and valid characters are /a-z-\_/. |

### `retail.projects.locations.catalogs.controls.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the Control to delete. Format: `projects/{project_number}/locations/{location_id}/catalogs/{catalog_id}/controls/{control_id}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/catalogs/{catalogsId}/controls/{controlsId}`. |

### `retail.projects.locations.catalogs.controls.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the Control to get. Format: `projects/{project_number}/locations/{location_id}/catalogs/{catalog_id}/controls/{control_id}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/catalogs/{catalogsId}/controls/{controlsId}`. |

### `retail.projects.locations.catalogs.controls.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The catalog resource name. Format: `projects/{project_number}/locations/{location_id}/catalogs/{catalog_id}` |
| `filter` | query | string | no | Optional. A filter to apply on the list results. Supported features: \* List all the products under the parent branch if filter is unset. \* List controls that are used in a single ServingConfig: 'serving_config = "boosted_home_page_cvr"' |
| `pageSize` | query | integer (int32) | no | Optional. Maximum number of results to return. If unspecified, defaults to 50. Max allowed value is 1000. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListControls` call. Provide this to retrieve the subsequent page. In the REST JSON response the field is `nextPageToken` (`GoogleCloudRetailV2ListControlsResponse`); pass its value as `pageToken`. |

### `retail.projects.locations.catalogs.controls.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. Fully qualified name `projects/*/locations/global/catalogs/*/controls/*` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/catalogs/{catalogsId}/controls/{controlsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Indicates which fields in the provided Control to update. The following are NOT supported: \* Control.name If not set or empty, all supported fields are updated. |

### `retail.projects.locations.catalogs.exportAnalyticsMetrics` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `catalog` | path | string | yes | Required. Full resource name of the parent catalog. Expected format: `projects/*/locations/*/catalogs/*` |

### `retail.projects.locations.catalogs.generativeQuestion.batchUpdate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required in the URL (corrected from the Discovery document, which begins with "Optional."; see Notes). Resource name of the parent catalog. Format: projects/{project}/locations/{location}/catalogs/{catalog} |

### `retail.projects.locations.catalogs.generativeQuestions.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Resource name of the parent catalog. Format: projects/{project}/locations/{location}/catalogs/{catalog} |

### `retail.projects.locations.catalogs.getAttributesConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Full AttributesConfig resource name. Format: `projects/{project_number}/locations/{location_id}/catalogs/{catalog_id}/attributesConfig` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/catalogs/{catalogsId}/attributesConfig`. |

### `retail.projects.locations.catalogs.getCompletionConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Full CompletionConfig resource name. Format: `projects/{project_number}/locations/{location_id}/catalogs/{catalog_id}/completionConfig` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/catalogs/{catalogsId}/completionConfig`. |

### `retail.projects.locations.catalogs.getConversationalSearchCustomizationConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name of the parent catalog. Format: projects/{project}/locations/{location}/catalogs/{catalog} |

### `retail.projects.locations.catalogs.getDefaultBranch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `catalog` | path | string | yes | The parent catalog resource name, such as `projects/*/locations/global/catalogs/default_catalog`. |

### `retail.projects.locations.catalogs.getGenerativeQuestionFeature` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `catalog` | path | string | yes | Required. Resource name of the parent catalog. Format: projects/{project}/locations/{location}/catalogs/{catalog} |

### `retail.projects.locations.catalogs.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The account resource name with an associated location. If the caller does not have permission to list Catalogs under this location, regardless of whether or not this location exists, a PERMISSION_DENIED error is returned. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `pageSize` | query | integer (int32) | no | Maximum number of Catalogs to return. If unspecified, defaults to 50. The maximum allowed value is 1000. Values above 1000 will be coerced to 1000. If this field is negative, an INVALID_ARGUMENT is returned. |
| `pageToken` | query | string | no | A page token ListCatalogsResponse.next_page_token, received from a previous CatalogService.ListCatalogs call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to CatalogService.ListCatalogs must match the call that provided the page token. Otherwise, an INVALID_ARGUMENT error is returned. In the REST JSON response the field is `nextPageToken` (`GoogleCloudRetailV2ListCatalogsResponse`); pass its value as `pageToken`. |

### `retail.projects.locations.catalogs.merchantCenterAccountLinks.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The branch resource where this MerchantCenterAccountLink will be created. Format: `projects/{PROJECT_NUMBER}/locations/global/catalogs/{CATALOG_ID}` |

### `retail.projects.locations.catalogs.merchantCenterAccountLinks.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Full resource name. Format: `projects/{project_number}/locations/{location_id}/catalogs/{catalog_id}/merchantCenterAccountLinks/{merchant_center_account_link_id}` |

### `retail.projects.locations.catalogs.merchantCenterAccountLinks.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent Catalog of the resource. It must match this format: `projects/{PROJECT_NUMBER}/locations/global/catalogs/{CATALOG_ID}` |

### `retail.projects.locations.catalogs.models.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource under which to create the model. Format: `projects/{project_number}/locations/{location_id}/catalogs/{catalog_id}` |
| `dryRun` | query | boolean | no | Optional. Whether to run a dry run to validate the request (without actually creating the model). |

### `retail.projects.locations.catalogs.models.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the Model to delete. Format: `projects/{project_number}/locations/{location_id}/catalogs/{catalog_id}/models/{model_id}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/catalogs/{catalogsId}/models/{modelsId}`. |

### `retail.projects.locations.catalogs.models.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the Model to get. Format: `projects/{project_number}/locations/{location_id}/catalogs/{catalog}/models/{model_id}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/catalogs/{catalogsId}/models/{modelsId}`. |

### `retail.projects.locations.catalogs.models.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent for which to list models. Format: `projects/{project_number}/locations/{location_id}/catalogs/{catalog_id}` |
| `pageSize` | query | integer (int32) | no | Optional. Maximum number of results to return. If unspecified, defaults to 50. Max allowed value is 1000. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListModels` call. Provide this to retrieve the subsequent page. In the REST JSON response the field is `nextPageToken` (`GoogleCloudRetailV2ListModelsResponse`); pass its value as `pageToken`. |

### `retail.projects.locations.catalogs.models.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The fully qualified resource name of the model. Format: `projects/{project_number}/locations/{location_id}/catalogs/{catalog_id}/models/{model_id}` catalog_id has char limit of 50. recommendation_model_id has char limit of 40. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/catalogs/{catalogsId}/models/{modelsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Indicates which fields in the provided 'model' to update. If not set, by default updates all fields. |

### `retail.projects.locations.catalogs.models.pause` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the model to pause. Format: `projects/{project_number}/locations/{location_id}/catalogs/{catalog_id}/models/{model_id}` |

### `retail.projects.locations.catalogs.models.resume` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the model to resume. Format: `projects/{project_number}/locations/{location_id}/catalogs/{catalog_id}/models/{model_id}` |

### `retail.projects.locations.catalogs.models.tune` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the model to tune. Format: `projects/{project_number}/locations/{location_id}/catalogs/{catalog_id}/models/{model_id}` |

### `retail.projects.locations.catalogs.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/catalogs/{catalogsId}/operations/{operationsId}`. |

### `retail.projects.locations.catalogs.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/catalogs/{catalogsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `retail.projects.locations.catalogs.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Immutable. The fully qualified resource name of the catalog. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/catalogs/{catalogsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Indicates which fields in the provided Catalog to update. If an unsupported or unknown field is provided, an INVALID_ARGUMENT error is returned. |

### `retail.projects.locations.catalogs.placements.conversationalSearch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `placement` | path | string | yes | Required. The resource name of the search engine placement, such as `projects/*/locations/global/catalogs/default_catalog/placements/default_search` or `projects/*/locations/global/catalogs/default_catalog/servingConfigs/default_serving_config` This field is used to identify the serving config name and the set of models that will be used to make the search. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/catalogs/{catalogsId}/placements/{placementsId}`. In the text, `projects/*/locations/global/catalogs/default_catalog/servingConfigs/default_serving_config` (route of `retail.projects.locations.catalogs.servingConfigs.conversationalSearch`) names another route, not this method (see Notes). |

### `retail.projects.locations.catalogs.placements.predict` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `placement` | path | string | yes | Required. Full resource name of the format: `{placement=projects/*/locations/global/catalogs/default_catalog/servingConfigs/*}` or `{placement=projects/*/locations/global/catalogs/default_catalog/placements/*}`. We recommend using the `servingConfigs` resource. `placements` is a legacy resource. The ID of the Recommendations AI serving config or placement. Before you can request predictions from your model, you must create at least one serving config or placement for it. For more information, see Manage serving configs (https://cloud.google.com/retail/docs/manage-configs). The full list of available serving configs can be seen at https://console.cloud.google.com/ai/retail/catalogs/default_catalog/configs Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/catalogs/{catalogsId}/placements/{placementsId}`. |

### `retail.projects.locations.catalogs.placements.search` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `placement` | path | string | yes | Required. The resource name of the Retail Search serving config, such as `projects/*/locations/global/catalogs/default_catalog/servingConfigs/default_serving_config` or the name of the legacy placement resource, such as `projects/*/locations/global/catalogs/default_catalog/placements/default_search`. This field is used to identify the serving config name and the set of models that are used to make the search. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/catalogs/{catalogsId}/placements/{placementsId}`. In the text, `projects/*/locations/global/catalogs/default_catalog/servingConfigs/default_serving_config` (route of `retail.projects.locations.catalogs.servingConfigs.search`) names another route, not this method (see Notes). |

### `retail.projects.locations.catalogs.servingConfigs.addControl` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `servingConfig` | path | string | yes | Required. The source ServingConfig resource name . Format: `projects/{project_number}/locations/{location_id}/catalogs/{catalog_id}/servingConfigs/{serving_config_id}` |

### `retail.projects.locations.catalogs.servingConfigs.conversationalSearch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `placement` | path | string | yes | Required. The resource name of the search engine placement, such as `projects/*/locations/global/catalogs/default_catalog/placements/default_search` or `projects/*/locations/global/catalogs/default_catalog/servingConfigs/default_serving_config` This field is used to identify the serving config name and the set of models that will be used to make the search. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/catalogs/{catalogsId}/servingConfigs/{servingConfigsId}`. In the text, `projects/*/locations/global/catalogs/default_catalog/placements/default_search` (route of `retail.projects.locations.catalogs.placements.conversationalSearch`) names another route, not this method (see Notes). |

### `retail.projects.locations.catalogs.servingConfigs.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Full resource name of parent. Format: `projects/{project_number}/locations/{location_id}/catalogs/{catalog_id}` |
| `servingConfigId` | query | string | yes | Required. The ID to use for the ServingConfig, which will become the final component of the ServingConfig's resource name. This value should be 4-63 characters, and valid characters are /a-z-\_/. |

### `retail.projects.locations.catalogs.servingConfigs.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the ServingConfig to delete. Format: `projects/{project_number}/locations/{location_id}/catalogs/{catalog_id}/servingConfigs/{serving_config_id}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/catalogs/{catalogsId}/servingConfigs/{servingConfigsId}`. |

### `retail.projects.locations.catalogs.servingConfigs.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the ServingConfig to get. Format: `projects/{project_number}/locations/{location_id}/catalogs/{catalog_id}/servingConfigs/{serving_config_id}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/catalogs/{catalogsId}/servingConfigs/{servingConfigsId}`. |

### `retail.projects.locations.catalogs.servingConfigs.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The catalog resource name. Format: `projects/{project_number}/locations/{location_id}/catalogs/{catalog_id}` |
| `pageSize` | query | integer (int32) | no | Optional. Maximum number of results to return. If unspecified, defaults to 100. If a value greater than 100 is provided, at most 100 results are returned. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListServingConfigs` call. Provide this to retrieve the subsequent page. In the REST JSON response the field is `nextPageToken` (`GoogleCloudRetailV2ListServingConfigsResponse`); pass its value as `pageToken`. |

### `retail.projects.locations.catalogs.servingConfigs.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. Fully qualified name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/catalogs/{catalogsId}/servingConfigs/{servingConfigsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `updateMask` | query | string (google-fieldmask) | no | Indicates which fields in the provided ServingConfig to update. The following are NOT supported: \* ServingConfig.name If not set, all supported fields are updated. |

### `retail.projects.locations.catalogs.servingConfigs.predict` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `placement` | path | string | yes | Required. Full resource name of the format: `{placement=projects/*/locations/global/catalogs/default_catalog/servingConfigs/*}` or `{placement=projects/*/locations/global/catalogs/default_catalog/placements/*}`. We recommend using the `servingConfigs` resource. `placements` is a legacy resource. The ID of the Recommendations AI serving config or placement. Before you can request predictions from your model, you must create at least one serving config or placement for it. For more information, see Manage serving configs (https://cloud.google.com/retail/docs/manage-configs). The full list of available serving configs can be seen at https://console.cloud.google.com/ai/retail/catalogs/default_catalog/configs Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/catalogs/{catalogsId}/servingConfigs/{servingConfigsId}`. |

### `retail.projects.locations.catalogs.servingConfigs.removeControl` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `servingConfig` | path | string | yes | Required. The source ServingConfig resource name . Format: `projects/{project_number}/locations/{location_id}/catalogs/{catalog_id}/servingConfigs/{serving_config_id}` |

### `retail.projects.locations.catalogs.servingConfigs.search` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `placement` | path | string | yes | Required. The resource name of the Retail Search serving config, such as `projects/*/locations/global/catalogs/default_catalog/servingConfigs/default_serving_config` or the name of the legacy placement resource, such as `projects/*/locations/global/catalogs/default_catalog/placements/default_search`. This field is used to identify the serving config name and the set of models that are used to make the search. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/catalogs/{catalogsId}/servingConfigs/{servingConfigsId}`. In the text, `projects/*/locations/global/catalogs/default_catalog/placements/default_search` (route of `retail.projects.locations.catalogs.placements.search`) names another route, not this method (see Notes). |

### `retail.projects.locations.catalogs.setDefaultBranch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `catalog` | path | string | yes | Full resource name of the catalog, such as `projects/*/locations/global/catalogs/default_catalog`. |

### `retail.projects.locations.catalogs.updateAttributesConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Immutable. The fully qualified resource name of the attribute config. Format: `projects/*/locations/*/catalogs/*/attributesConfig` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/catalogs/{catalogsId}/attributesConfig`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Indicates which fields in the provided AttributesConfig to update. The following is the only supported field: \* AttributesConfig.catalog_attributes If not set, all supported fields are updated. |

### `retail.projects.locations.catalogs.updateCompletionConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Immutable. Fully qualified name `projects/*/locations/*/catalogs/*/completionConfig` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/catalogs/{catalogsId}/completionConfig`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Indicates which fields in the provided CompletionConfig to update. The following are the only supported fields: \* CompletionConfig.matching_order \* CompletionConfig.max_suggestions \* CompletionConfig.min_prefix_length \* CompletionConfig.auto_learning If not set, all supported fields are updated. |

### `retail.projects.locations.catalogs.updateConversationalSearchCustomizationConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `catalog` | path | string | yes | Required. Resource name of the catalog. Format: projects/{project}/locations/{location}/catalogs/{catalog} |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Indicates which fields in the provided ConversationalSearchCustomizationConfig to update. If not set or empty, all supported fields are updated. |

### `retail.projects.locations.catalogs.updateGenerativeQuestion` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `catalog` | path | string | yes | Required. Resource name of the catalog. Format: projects/{project}/locations/{location}/catalogs/{catalog} |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Indicates which fields in the provided GenerativeQuestionConfig to update. The following are NOT supported: \* GenerativeQuestionConfig.frequency If not set or empty, all supported fields are updated. |

### `retail.projects.locations.catalogs.updateGenerativeQuestionFeature` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `catalog` | path | string | yes | Required. Resource name of the affected catalog. Format: projects/{project}/locations/{location}/catalogs/{catalog} |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Indicates which fields in the provided GenerativeQuestionsFeatureConfig to update. If not set or empty, all supported fields are updated. |

### `retail.projects.locations.catalogs.userEvents.collect` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent catalog name, such as `projects/1234/locations/global/catalogs/default_catalog`. |

### `retail.projects.locations.catalogs.userEvents.export` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Resource name of a Catalog. For example `projects/1234/locations/global/catalogs/default_catalog` |

### `retail.projects.locations.catalogs.userEvents.import` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. `projects/1234/locations/global/catalogs/default_catalog` |

### `retail.projects.locations.catalogs.userEvents.purge` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the catalog under which the events are created. The format is `projects/${projectId}/locations/global/catalogs/${catalogId}` |

### `retail.projects.locations.catalogs.userEvents.rejoin` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent catalog resource name, such as `projects/1234/locations/global/catalogs/default_catalog`. |

### `retail.projects.locations.catalogs.userEvents.write` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent catalog resource name, such as `projects/1234/locations/global/catalogs/default_catalog`. |
| `writeAsync` | query | boolean | no | If set to true, the user event will be written asynchronously after validation, and the API will respond without waiting for the write. Therefore, silent failures can occur even if the API returns success. In case of silent failures, error messages can be found in Stackdriver logs. |

### `retail.projects.locations.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `retail.projects.locations.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. For example, when `name` is set to `"projects/example/locations/-"`. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`.) The example `projects/example/locations/-` is the common `google.longrunning` text; whether this API supports `-` (reading across locations) is not documented, see Notes. |

### `retail.projects.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/operations/{operationsId}`. |

### `retail.projects.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `retail.projects.retailProject.acceptTerms` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `project` | path | string | yes | Required. Full resource name of the project. Format: `projects/{project_number_or_id}/retailProject` Format for this method (from its `flatPath`): `projects/{projectsId}/retailProject`. |

### `retail.projects.updateAlertConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Immutable. The name of the AlertConfig singleton resource. Format: projects/\*/alertConfig Format for this method (from its `flatPath`): `projects/{projectsId}/alertConfig`. |
| `updateMask` | query | string (google-fieldmask) | no | Indicates which fields in the provided AlertConfig to update. If not set, all supported fields are updated. |

### `retail.projects.updateLoggingConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Immutable. The name of the LoggingConfig singleton resource. Format: projects/\*/loggingConfig Format for this method (from its `flatPath`): `projects/{projectsId}/loggingConfig`. |
| `updateMask` | query | string (google-fieldmask) | no | Indicates which fields in the provided LoggingConfig to update. The following are the only supported fields: \* LoggingConfig.default_log_generation_rule \* LoggingConfig.service_log_generation_rules If not set, all supported fields are updated. |

## Notes

- Generated from the Discovery document(s) v2, v2beta, v2alpha of `retail` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/retail.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v2 (revision 20261011) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/retail.v2.json, v2beta (revision 20261011) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/retail.v2beta.json, v2alpha (revision 20261011) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/retail.v2alpha.json). Resources on this page: projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/retail/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Path variables described as "Optional" in the Discovery document are still required by the route shown, so they are `yes` in the Required column: `parent` in `retail.projects.locations.catalogs.generativeQuestion.batchUpdate`. Their "Optional" disagrees with the URL template, and the Discovery document defines no URL without that segment; their descriptions in the table are corrected to say that they are required. Where a sibling method covers an alternative parent (another resource's method listed separately), call that method's route instead.
- Shortened from the Discovery document: the `returnPartialSuccess` description of the `operations.list` methods marked "The generic example `projects/example/locations/-` of the text is omitted" is the common `google.longrunning` text, which says "This can only be `true` when reading across collections. For example, when `parent` is set to `"projects/example/locations/-"`." On those routes the example value does not match the method's `flatPath` (the form of `name` in the table), so it does not fit the route, and neither the Discovery document nor the official docs used here say whether these routes support reading across collections; leave `returnPartialSuccess` unset there unless the product documentation says otherwise (the text itself says the field "will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise").
- Not confirmed: the `returnPartialSuccess` description of the `operations.list` methods marked "is the common `google.longrunning` text" keeps the example `projects/example/locations/-` because it matches the method's `flatPath`, but the example comes from the common `google.longrunning` text, and neither the Discovery document nor the official docs used here say whether this API supports `-` in place of a location; the text itself says the field "will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise".
- Shortened from the Discovery document: the path variables marked "Shortened from the Discovery description, which gives the resource-name format of another route" have a description whose resource-name format is that of another route of the API; the table omits that format and shows the format from the method's `flatPath`, which is the route that the method's URL takes. The original descriptions are in the Discovery documents under Source.
- Clarified from the Discovery document: where a path variable's description lists resource-name forms of several routes, the sentence "In the text, `X` names another route, not this method" names the forms whose collections differ from the method's `flatPath`; where every form in the description belongs to another route, the cell starts with the format for this method and quotes the Discovery description after it ("The Discovery description reads ..."); substituting such a form into this method's URL sends the request to the other route. The method ID in parentheses is the one method of this Discovery document whose `flatPath` has those collections and that has the same resource and verb (or the same verb, or for a single resource such as `cmekConfig` the matching `get...` / `update...` method); without one, use only the format for this method.
- Source: https://retail.googleapis.com/$discovery/rest?version=v2, https://retail.googleapis.com/$discovery/rest?version=v2beta, https://retail.googleapis.com/$discovery/rest?version=v2alpha (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
