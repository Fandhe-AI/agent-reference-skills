---
source: https://docs.cloud.google.com/gemini-enterprise-cx/ai-commerce-search/manage-catalog
---

# Manage the Product Catalog

After a catalog is imported you can create, read, update and delete products with the Retail API v2 `products` methods. To keep the catalog current, import it the same way as the first time.

## Signature / Usage

### Create a product

Adapted (not in the official docs): `categories` is a repeated string field in the Retail v2 Discovery document, so the value is a JSON array (the source passes a bare string).

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     --data '{
      "title": "PRODUCT_TITLE",
      "categories": ["CATEGORY"]
    }' \
    "https://retail.googleapis.com/v2/projects/PROJECT_NUMBER/locations/global/catalogs/default_catalog/branches/0/products?productId=PRODUCT_ID"
```

### Update a product

Adapted (not in the official docs): the `--data` body is wrapped in single quotes; in the source it is in double quotes that also surround the JSON keys, which the shell strips.

```bash
curl -X PATCH \
    -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
    -H "Content-Type: application/json; charset=utf-8" \
    --data '{
       "title": "new-title-value"
    }' \
    "https://retail.googleapis.com/v2/projects/PROJECT_NUMBER/locations/global/catalogs/default_catalog/branches/0/products/PRODUCT_ID?updateMask=title"
```

### Retrieve a product

```bash
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth application-default print-access-token)"  \
    "https://retail.googleapis.com/v2/projects/PROJECT_NUMBER/locations/global/catalogs/default_catalog/branches/0/products/PRODUCT_ID"
```

### Delete a product

```bash
curl -X DELETE \
     -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
    "https://retail.googleapis.com/v2/projects/PROJECT_NUMBER/locations/global/catalogs/default_catalog/branches/0/products/PRODUCT_ID"
```

## Notes

- Corrected from the official docs: the create body has `"categories": "CATEGORY"` (a string); Discovery defines `Product.categories` as an array of strings.
- Corrected from the official docs: the update call writes the body as `--data "{` ... `}" \` around `"title": "new-title-value"`, so the shell removes the inner double quotes and the body is not JSON; it is quoted with single quotes above.
- Update: you can upload only added or changed products in real time; you do not need to reload the entire catalog.
- Delete: if you record a user event that relates to a deleted product, the API cannot process the event properly and it might be deleted. Historical catalog data also improves model quality. Set the `availability` of obsolete products to `OUT_OF_STOCK` rather than deleting them. Try deletes in a disposable project first.
- Product types: a product's type can be set to `TYPE_UNSPECIFIED`, `PRIMARY`, `VARIANT` or `COLLECTION`. If a product's type changes or was specified incorrectly, delete the product and create it again with the updated type.
- Deprecated: "The Merchant Center connector is deprecated and only available to current users. New users must use the Catalog API or BigQuery to import catalogs."
- Change product level configuration (Merchant Center import): you need the Retail Admin IAM role (`roles/retail.admin`), which the IAM page describes as full control for all AI Commerce Search resources. Steps in the source: (1) make sure no imports occur while you reconfigure the product levels; (2) delete all product items (`products.delete`); the catalog must be completely empty before the next step; (3) re-import your data with the new product level configuration; (4) finish importing the new catalog; (5) tune all existing models (Models page, open the model, **Manual Tune**).
- The source shows the create, update and get responses; they are omitted here.
- Console: the Catalog tab of the Data page shows aggregated catalog information and a product preview; the Data quality page assesses whether catalog data needs updates to unlock search performance tiers (see https://docs.cloud.google.com/gemini-enterprise-cx/ai-commerce-search/data-quality).
- The source also shows Java snippets and Cloud Shell "Guide me" tutorials for each method; they are omitted.
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/ai-commerce-search/manage-catalog (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [upload-catalog.md](./upload-catalog.md)
- [setting-up.md](./setting-up.md)
- [iam.md](./iam.md)
