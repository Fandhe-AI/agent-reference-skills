---
source: https://docs.cloud.google.com/apigee/docs/api-platform/publish/publishing-overview
---

# Publishing overview

Publishing is the process of making your APIs available to app developers for consumption. This page applies to Apigee and Apigee hybrid (Apigee Edge is documented separately). Publishing involves four tasks: create API products that bundle your APIs, register app developers, register developer apps, and provide documentation and community support.

## Signature / Usage

### Task 1: Create an API product

An API product is a collection of API resources offered as a package to app developers. Create API products with the Apigee API or UI. For example, you might release a free read-only product, a low-price read/write product with a low access limit (such as 1000 requests per day), and a higher-price read/write product with a high access limit.

Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/apigee/products/create (gcloud 593.0.0 help)

```bash
gcloud apigee products create kitchen-sink --environments=prod \
  --all-proxies --public-access
```

### Task 2: Register an app developer

A developer creates the apps that consume your APIs and must register on Apigee before registering an app. You decide how to register developers, for example a manual process where the potential developer contacts your organization and supplies an email address, first name and last name, and you register them in the Apigee UI. Deleting an app developer invalidates all API keys associated with that developer.

### Task 3: Register a developer app

Only a registered developer can register an app. At registration the developer selects one or more API products, and Apigee assigns a unique API key to the app. The app must pass that key in every request to an API resource; you can revoke the key at any time. You can register apps manually (sending the key, possibly by email), through the Apigee API integrated into your website, or, for a paid Apigee account, through the Apigee Developer Services portal.

### Task 4: Document your APIs

Provide documentation and a developer feedback mechanism. You can build your own website or, with a paid Apigee account, use the Apigee Developer Services portal (documentation, blogs, forums). SmartDocs makes API documentation on the Developer Services portal interactive: read about the API, send a live request, and view the live response.

## Notes

- Applicability: Apigee and Apigee hybrid; Apigee Edge is documented separately.
- Apigee does not require that a developer can associate multiple API products with an app; the publishing plan can allow a single product or automatically assign a default product to all apps.
- A 1-1 correlation between the app registered on Apigee and the client app is a best practice but is not enforced; the developer is free to use the API key from any client app.
- The source video was recorded with a previous version of the Apigee UI; the concepts are still valid.
- Try the gcloud example in a disposable project first; it makes the product public.
- Scope of `--all-proxies`: the gcloud 593.0.0 help for `gcloud apigee products create` says "Expose all available API proxies and their resources.", so the product is not limited to particular API proxies. To limit the product, the help offers `--apis` ("Only those API proxies will be accessible through the new API product.") and `--resources` in place of `--all-proxies`.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/publish/publishing-overview (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/apigee/products/create (gcloud 593.0.0 help; the source page has no code of its own).
- The source links to the integrated portal page "Publishing your APIs" and the Drupal 10 "Document your APIs" page (Drupal documentation is external). The `gcp-apigee` machine-generated gcloud and REST pages cover the commands and API.

## Related

- [what-api-product.md](./what-api-product.md)
- [create-api-products.md](./create-api-products.md)
- [adding-developers-your-api-product.md](./adding-developers-your-api-product.md)
- [creating-apps-surface-your-api.md](./creating-apps-surface-your-api.md)
- [intro-portals.md](./intro-portals.md)
