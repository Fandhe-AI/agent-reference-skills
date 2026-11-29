---
source: https://docs.cloud.google.com/vision/product-search/docs/csv-format
---

# Formatting a bulk import CSV

The `import` method (`productSets:import`) creates a product set and products with reference images all at the same time from a CSV file in Cloud Storage. This page describes the CSV columns, limits and reference image recommendations.

## Signature / Usage

### Bounding poly in pixel values

To define a bounding box with the actual pixel values of your image use non-negative integers. For 1000 pixel by 1000 pixel images:

Adapted (not in the official docs): in the first two rows, `apparel-v2` (`product-category`, column 5) is moved before the display name (`product-display-name`, column 6), following the column list.

```text
gs://example-reference-images/10001-001/10001-001_A.jpg,img001,sample-set-summer,sample-product-123,apparel-v2,tan summer bag,"style=womens,color=tan",100,150,450,150,450,550,100,550
gs://example-reference-images/10001-001/10001-001_A.jpg,img001,sample-set-summer,sample-product-456,apparel-v2,blue summer bag,"style=womens,color=blue",670,790,980,790,980,920,670,920
gs://example-reference-images/10002-002/10002-002_B.jpg,img002,sample-set-summer,sample-product-123,apparel-v2,,,
```

### Bounding poly in normalized values

Define a bounding box using normalized float values in [0, 1]. The same rows expressed with normalized values:

Adapted (not in the official docs): in the first two rows, `apparel-v2` (`product-category`, column 5) is moved before the display name (`product-display-name`, column 6), following the column list.

```text
gs://example-reference-images/10001-001/10001-001_A.jpg,img001,sample-set-summer,sample-product-123,apparel-v2,tan summer bag,"style=womens,color=tan",0.10,0.15,0.45,0.15,0.45,0.55,0.10,0.55
gs://example-reference-images/10001-001/10001-001_A.jpg,img001,sample-set-summer,sample-product-456,apparel-v2,blue summer bag,"style=womens,color=blue",0.67,0.79,0.98,0.79,0.98,0.92,0.67,0.92
gs://example-reference-images/10002-002/10002-002_B.jpg,img002,sample-set-summer,sample-product-123,apparel-v2,,,
```

## Notes

- Limits: both the CSV file and the images it points to must be in a Cloud Storage bucket. CSV files are limited to a maximum of 20,000 lines; each line is limited to a maximum of 2,048 characters. To import more images, split them into multiple CSV files.
- The CSV file must contain one image per line and contain the following columns:
  1. `image-uri`: the Cloud Storage URI of the reference image.
  2. `image-id`: optional. A unique value if you supply it; otherwise the system assigns a unique value.
  3. `product-set-id`: a unique identifier for the product set to import the images into.
  4. `product-id`: a user-defined ID for the product identified by the reference image. A `product-id` can be associated with multiple reference images.
  5. `product-category`: allowed values are `homegoods-v2`, `apparel-v2`, `toys-v2`, `packagedgoods-v1`, and `general-v1`; the category for the product identified by the reference image. Inferred by the system if not specified in the create request.
  6. `product-display-name`: optional. If you don't provide a name, the product `displayName` is set to " "; you can update this value later.
  7. `labels`: optional. A string (with quotation marks) of key-value pairs that describe the products in the reference image, for example `"category=shoes"` or `"color=black,style=formal"`. Multiple values for a single key are allowed, for example `"category=shoes,category=heels"` or `"color=black,style=formal,style=mens"`.
  8. `bounding-poly`: optional. The area of interest in the reference image: an even number of comma-separated numbers, with the format `p1_x,p1_y,p2_x,p2_y,...,pn_x,pn_y`, for example `0.1,0.1,0.9,0.1,0.9,0.9,0.1,0.9`.
- Reference images: keep each file within 20MB; consider viewpoints that logically highlight the product; supplement missing viewpoints (for example mirrored versions of a right shoe as the left shoe); upload the highest resolution image available; show the product against a white background; convert PNGs with transparent backgrounds to a solid background.
- Authentication and access: if you authenticate the image create call with an API key, the bucket must be public. If you authenticate with a service account, that service account must have read access on the bucket. A public bucket makes its objects readable by anyone.
- A single product may belong to several product sets. If a `product-id` already exists on bulk import, then `product-category`, `product-display`, and `labels` are ignored for that line entry.
- Legacy `productCategory` codes: legacy categories (`homegoods`, `apparel`, and `toys`) are still supported, but the updated `-v2` categories should be used for new products. Allowed values are also listed in the `productCategory` reference documentation.
- If a bounding box is not specified, bounding boxes for the image are inferred by the Cloud Vision API (multiple regions in a single image may be indexed if multiple products are detected) and the line must end with a comma.
- The Cloud Vision API Object Localizer feature can provide bounding box coordinates for generalized objects in images.
- Corrected from the official docs: the source's numbered column list puts `product-category` (5) before `product-display-name` (6), and the Discovery document `vision.v1.json` (`ImportProductSetsGcsSource.csvFileUri`) gives the same order ("5. product-category 6. product-display-name"), but the first two rows of both bounding-poly examples put the display name before the category (`sample-product-123,tan summer bag,apparel-v2,` and `sample-product-456,blue summer bag,apparel-v2,`); with that order `tan summer bag` would be read as the category. The rows above put `apparel-v2` first, as the third row and the tutorial CSV (https://docs.cloud.google.com/vision/product-search/docs/create-product-set-search-products, retrieved 2026-11-28) do. The same Discovery description lists `image-uri`, `product-set-id`, `product-id` and `product-category` as the required columns, while the source says `product-category` is inferred by the system if not specified.
- Bulk import creates a product set, products and reference images; try it in a disposable project first.
- Source: https://docs.cloud.google.com/vision/product-search/docs/csv-format (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [create-product-set-search-products.md](./create-product-set-search-products.md)
- [operation-status.md](./operation-status.md)
- [general-tips.md](./general-tips.md)
