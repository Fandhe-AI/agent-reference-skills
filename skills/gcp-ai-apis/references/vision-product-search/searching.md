---
source: https://docs.cloud.google.com/vision/product-search/docs/searching
---

# Searching for products

Once the product set is created and indexed, query it with the Vision API (`images:annotate` with the `PRODUCT_SEARCH` feature). The image can be passed as a Cloud Storage URI, a web URL, or a base64 encoded string.

## Signature / Usage

### Search using a local image (REST)

The request includes the raw image bytes (base64 encoded) inline. Save the request body in `request.json`.

Adapted (not in the official docs): the unquoted `base64-encoded-image` placeholder is not valid JSON; it is quoted as `BASE64_ENCODED_IMAGE`, the placeholder name the source's replacement list uses.

```json
{
  "requests": [
    {
      "image": {
        "content": "BASE64_ENCODED_IMAGE"
      },
      "features": [
        {
          "type": "PRODUCT_SEARCH",
          "maxResults": 5
        }
      ],
      "imageContext": {
        "productSearchParams": {
          "productSet": "projects/project-id/locations/location-id/productSets/product-set-id",
          "productCategories": [
               "apparel"
          ],
          "filter": "style = womens"
        }
      }
    }
  ]
}
```

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "x-goog-user-project: project-id" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://vision.googleapis.com/v1/images:annotate"
```

### Search using a remote image (REST)

The remote-image body is the same as the local one except that it sets `image.source.gcsImageUri` to `"cloud-storage-image-uri"` instead of `image.content`. `CLOUD_STORAGE_IMAGE_URI` (written `cloud-storage-image-uri` in the body) is the path to a valid image file in a Cloud Storage bucket; you must at least have read privileges to the file, for example `gs://storage-bucket/filename.jpg`. Send it with the same `curl` command. The quickstart ([create-product-set-search-products.md](./create-product-set-search-products.md)) shows a complete remote-image search body.

### Python: local image

```python
from google.cloud import vision

def get_similar_products_file(
    project_id,
    location,
    product_set_id,
    product_category,
    file_path,
    filter,
    max_results,
):
    """Search similar products to image.
    Args:
        project_id: Id of the project.
        location: A compute region name.
        product_set_id: Id of the product set.
        product_category: Category of the product.
        file_path: Local file path of the image to be searched.
        filter: Condition to be applied on the labels.
                Example for filter: (color = red OR color = blue) AND style = kids
                It will search on all products with the following labels:
                color:red AND style:kids
                color:blue AND style:kids
        max_results: The maximum number of results (matches) to return. If omitted, all results are returned.
    """
    # product_search_client is needed only for its helper methods.
    product_search_client = vision.ProductSearchClient()
    image_annotator_client = vision.ImageAnnotatorClient()

    # Read the image as a stream of bytes.
    with open(file_path, "rb") as image_file:
        content = image_file.read()

    # Create annotate image request along with product search feature.
    image = vision.Image(content=content)

    # product search specific parameters
    product_set_path = product_search_client.product_set_path(
        project=project_id, location=location, product_set=product_set_id
    )
    product_search_params = vision.ProductSearchParams(
        product_set=product_set_path,
        product_categories=[product_category],
        filter=filter,
    )
    image_context = vision.ImageContext(product_search_params=product_search_params)

    # Search products similar to the image.
    response = image_annotator_client.product_search(
        image, image_context=image_context, max_results=max_results
    )

    index_time = response.product_search_results.index_time
    print("Product set index time: ")
    print(index_time)

    results = response.product_search_results.results

    print("Search results:")
    for result in results:
        product = result.product

        print(f"Score(Confidence): {result.score}")
        print(f"Image name: {result.image}")

        print(f"Product name: {product.name}")
        print("Product display name: {}".format(product.display_name))
        print(f"Product description: {product.description}\n")
        print(f"Product labels: {product.product_labels}\n")

```

## Notes

- Replacements: `BASE64_ENCODED_IMAGE` is the base64 representation (ASCII string) of your binary image data, for example `/9j/4QAYRXhpZgAA...9tAVx/zDQDlGxn//2Q==`; `PROJECT_ID` is your Google Cloud project ID; `LOCATION_ID` is a valid location identifier (`us-west1`, `us-east1`, `europe-west1`, and `asia-east1`); `PRODUCT_SET_ID` is the ID for the product set you want to run the operation on. The bodies write the project, location and product set in lower case (`project-id`, `location-id`, `product-set-id`).
- Field-specific considerations:
  - `features.maxResults`: the maximum number of results to be returned.
  - `imageContext.productSearchParams.productCategories`: the product category to search in. Currently you can only specify one product category (homegoods, apparel, toys, packaged goods, and general).
  - `imageContext.productSearchParams.filter`: (Optional) a key-value filtering expression (or multiple expressions) for product label. Format: `key=value`. Filtering key-value pairs can be linked with AND or OR expressions: `color=blue AND style=mens`, or `color=blue OR color=black`. If using the OR expression all keys in the expression must be the same.
- The response JSON includes two result types: `productSearchResults` (a list of matching products for the entire image) and `productGroupedResults` (bounding box coordinates and matching items for each product identified in the image).
- Refer to the Usage Limits page (https://docs.cloud.google.com/vision/quotas) for maximum request size and quota information.
- While there is overlap in the two result types, there may also be differences: in the source's local-image sample, `productSearchResults` lists product_id65, product_id35, product_id34, product_id62, product_id32 and `productGroupedResults` lists product_id65, product_id35, product_id34, product_id93, product_id62.
- Zero coordinate values omitted: when the API detects a coordinate (`x` or `y`) value of 0, that coordinate is omitted in the JSON response, so a bounding poly around the entire image would be `[{},{"x": 1},{"x": 1,"y": 1},{"y": 1}]`.
- Omitted: the long sample response bodies; the Python Cloud Storage sample `get_similar_products_uri` (the same as the local-image function except that it builds the image with `vision.ImageSource(image_uri=image_uri)` and `vision.Image(source=image_source)` and calls `product_search` without `max_results`); the remote-image REST body (a repeated variant of the local-image body); the Go, Java and Node.js samples and the PowerShell requests. C#, PHP and Ruby are only linked.
- The client library samples authenticate with Application Default Credentials; the REST samples pass a bearer token from `gcloud auth print-access-token` in the `Authorization` header and the project in `x-goog-user-project`.
- Corrected from the official docs: the field list names the fields `imageContext.productCategories` and `imageContext.filter`. In the Discovery document (`vision.v1.json`), `ImageContext` has no such fields (its fields are `cropHintsParams`, `languageHints`, `latLongRect`, `productSearchParams`, `textDetectionParams` and `webDetectionParams`); `productCategories` and `filter` are fields of `ProductSearchParams`, which the request body and the Python sample set through `imageContext.productSearchParams`.
- The Discovery document describes `ProductSearchParams.productCategories` as: 'Currently, we only consider the first category, and either "homegoods-v2", "apparel-v2", "toys-v2", "packagedgoods-v1", or "general-v1" should be specified. The legacy categories "homegoods", "apparel", and "toys" are still supported but will be deprecated.' The request body above uses the legacy `apparel`.
- Corrected from the official docs: the REST body `"content": base64-encoded-image` (unquoted) is written as `"content": "BASE64_ENCODED_IMAGE"` to be valid JSON.
- Source: https://docs.cloud.google.com/vision/product-search/docs/searching (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [create-product-set-search-products.md](./create-product-set-search-products.md)
- [csv-format.md](./csv-format.md)
- [general-tips.md](./general-tips.md)
- [auth.md](./auth.md)
