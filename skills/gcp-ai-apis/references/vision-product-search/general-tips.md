---
source: https://docs.cloud.google.com/vision/product-search/docs/general-tips
---

# Vision API Product Search general tips

Troubleshooting questions and answers for Vision API Product Search: search results, reference images and data management.

## Signature / Usage

The source page has no code block. The search request below is borrowed from the Product Search quickstart: a request with the `PRODUCT_SEARCH` feature, which returns `productSearchResults` and `productGroupedResults`:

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

## Notes

- Maximum results: the maximum number of results returned varies from query to query due to implementation details. The maximum guaranteed amount of results returned is 500. If more are requested, the requested number may not be met.
- Score threshold: the search result scores are not calibrated. Result scores for a given query are comparable (this is how results are ranked), but the result scores for query A and query B are not necessarily comparable, so there is no one fixed threshold suitable for a given use case. You can set a threshold based on your own experiments, on a per item label basis (for example a threshold for "Shoes" independently of "Bags").
- Ranking: currently Product Search does not support any features that explain why a particular result was returned.
- Cropping the query image: in general you should not crop the image before sending it to the API; the API uses both the query bounding box to return targeted results and the overall image context.
- Good reference images show the product clearly and do not have any other objects in the image, for example "packshot" images typically taken in front of a white background. Images of the product in other environments also make good reference images provided there are not any other products in the image.
- Image size: the apparent size of the product in the image matters more than specific image size. As a general recommendation, use images with 600 pixels or more on the largest side for reference and search images.
- Number of reference images: Product Search can work well even with only one reference image of a product. Typically 3 to 8 images provide necessary information to get proper results, especially with variations (different orientations, lighting, or background). Additional reference images should not generally decrease accuracy.
- Data augmentation (for example left-right flips, jittered contrast) is sensible, but typically does little to increase the accuracy.
- `productGroupedResults` returns detected items, their predicted label and score, bounding boxes, and a ranked list of product search results for each item. It is equivalent to sending the query image to the Vision API Object Localizer and then sending the image with each product item bounding box (filtered to relevant labels) to Product Search. It needs a single API call; use the two-step method if custom application logic is needed between detection and search (for example adding Product Search filters based on object labels).
- To improve accuracy, add more good reference images. Existing images with distracting objects (a model wearing a shirt and pants) are not good references alone, but become good with a bounding box around the shirt or a crop; the Object Localizer can propose boxes alongside or instead of human-provided ones.
- Updating a product set in production: add or delete products as the inventory changes for small changes; for significant changes create a new product set and test the search quality before switching over. Save the batch import CSV file for reference or rollback.
- Snippet taken from https://docs.cloud.google.com/vision/product-search/docs/create-product-set-search-products
- Source: https://docs.cloud.google.com/vision/product-search/docs/general-tips (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [searching.md](./searching.md)
- [csv-format.md](./csv-format.md)
- [create-product-set-search-products.md](./create-product-set-search-products.md)
