---
source: https://docs.cloud.google.com/vision/product-search/docs/create-product-set-search-products
---

# Create a product set and search for products (quickstart)

Quickstart for the three Vision API Product Search resource types: a product set containing products, and reference images associated with those products. A CSV bulk import creates all three in one step; after the product set is indexed, an `images:annotate` request with the `PRODUCT_SEARCH` feature queries it.

## Signature / Usage

### Dataset and CSV format

The quickstart uses a dataset of ~100 `apparel-v2` product category entries in a public Cloud Storage bucket: `gs://cloud-samples-data/vision/product_search/product_catalog.csv`. The CSV format is as follows (the sample omits the optional `product-display` and `bounding-poly` columns):

```text
gs://cloud-ai-vision-data/product-search-tutorial/images/filename1.jpg,image0,product_set0,product_id0,apparel-v2,,"style=women,category=shoe",
gs://cloud-ai-vision-data/product-search-tutorial/images/filename2.jpg,image1,product_set0,product_id1,apparel-v2,,"style=men,category=shoe",
gs://cloud-ai-vision-data/product-search-tutorial/images/filename3.jpg,image2,product_set0,product_id2,apparel-v2,,"style=women,category=dress",
```

### Bulk import

Create a request JSON file called `import_request.json` in the current working directory:

```json
{
  "inputConfig": {
    "gcsSource": {
      "csvFileUri": "gs://cloud-samples-data/vision/product_search/product_catalog.csv"
    }
  }
}
```

Send the request (creates the product set `product_set0`, a value declared in the import CSV):

```bash
curl -X POST \
    -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    -H "x-goog-user-project: PROJECT_ID" \
    -H "Content-Type: application/json; charset=utf-8" \
    -d @import_request.json \
    https://vision.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/productSets:import
```

A successful response contains a long-running operation object; its relative operation ID (for example `0a0aec86192599fa`) is used to get the status:

```json
{
  "name": "locations/LOCATION_ID/operations/0a0aec86192599fa"
}
```

### Get import operation status

```bash
curl -X GET \
    -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    -H "x-goog-user-project: PROJECT_ID" \
    -H "Content-Type: application/json" \
    https://vision.googleapis.com/v1/locations/LOCATION_ID/operations/OPERATION_ID
```

A completed import returns `"done": true`, `metadata.state` of `SUCCESSFUL` (type `type.googleapis.com/google.cloud.vision.v1.BatchOperationMetadata`) and a `response` of type `type.googleapis.com/google.cloud.vision.v1.ImportProductSetsResponse` listing `referenceImages` and `statuses`.

### List product sets and check indexing

```bash
curl -X GET \
    -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    -H "x-goog-user-project: PROJECT_ID" \
    -H "Content-Type: application/json" \
    https://vision.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/productSets
```

The response lists product sets with an `indexTime` field:

```json
{
  "productSets": [
    {
      "name": "projects/PROJECT_ID/locations/LOCATION_ID/productSets/product_set0",
      "displayName": " ",
      "indexTime": "2019-11-30T18:33:40.093508652Z",
      "indexError": {}
    }
  ]
}
```

### List products

```bash
curl -X GET \
    -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    -H "x-goog-user-project: PROJECT_ID" \
    -H "Content-Type: application/json" \
    https://vision.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/productSets/PRODUCT_SET_ID/products?pageSize=15
```

### Search with a remote image

Create `search_request.json` and change `PROJECT_ID`, `LOCATION_ID` and `PRODUCT_SET_ID` to match your project:

```json
{
  "requests": [
    {
      "image": {
        "source": {
          "gcsImageUri": "gs://cloud-ai-vision-data/product-search-tutorial/images/468f782e70ba11e8941fd20059124800.jpg"
        }
      },
      "features": [
        {
          "type": "PRODUCT_SEARCH"
        }
      ],
      "imageContext": {
        "productSearchParams": {
          "productSet": "projects/PROJECT_ID/locations/LOCATION_ID/productSets/PRODUCT_SET_ID",
          "productCategories": [
            "apparel-v2"
          ],
          "filter": "style=womens OR style=women"
        }
      }
    }
  ]
}
```

```bash
curl -X POST \
    -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    -H "x-goog-user-project: PROJECT_ID" \
    -H "Content-Type: application/json; charset=utf-8" \
    -d @search_request.json \
    https://vision.googleapis.com/v1/images:annotate
```

### Clean up

```bash
gcloud auth revoke
```

```bash
gcloud projects delete PROJECT_ID
```

## Notes

- `LOCATION_ID`: the location that will run your tutorial, for example `us-east1`. Valid location identifiers are `us-west1`, `us-east1`, `europe-west1`, and `asia-east1`.
- List products: the optional query parameter `pageSize` sets the result list to 15 products; the `nextPageToken` in the response indicates there are more products to list, and you can use the token to retrieve further results.
- Search response: `productSearchResults` holds `indexTime`, `results` (each with `product`, `score` and `image`) and `productGroupedResults` (each with `boundingPoly`, `results` and `objectAnnotations`). The `score` field indicates the confidence at which the service feels the product matches the supplied image, on a scale of 0 (no confidence) to 1 (full confidence). The `indexTime` field shows which version of the index is being searched; image changes made after this time are not reflected in the results.
- Indexing: the Product Search index of products is updated approximately every day. When images are added or deleted, the change is not reflected in Product Search responses until the index is next updated. Check the `indexTime` field of a product set to confirm indexing completed.
- Search results are broken down by individual products identified by bounding boxes if there are multiple products in a single image (multi-detection).
- A local image can also be searched as a base64-encoded string; see `searching.md`.
- The long import-status, list-products and search response bodies (they contain `...` / `[...]` elisions in the source) are described above and not copied. The source also links Client Library, How-To and Tutorial pages.
- Caution from the source: deleting a project deletes everything in it, and custom project IDs are lost. Run the quickstart and clean-up in a disposable project.
- Distance: this is Vision API Product Search (`vision.googleapis.com`), not AI Commerce Search (Retail API); the latter is a different product in the same skill.
- Source: https://docs.cloud.google.com/vision/product-search/docs/create-product-set-search-products (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [csv-format.md](./csv-format.md)
- [searching.md](./searching.md)
- [operation-status.md](./operation-status.md)
- [general-tips.md](./general-tips.md)
- [auth.md](./auth.md)
