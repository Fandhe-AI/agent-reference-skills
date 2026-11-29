---
source: https://docs.cloud.google.com/gemini-enterprise-cx/ai-commerce-search/setting-up
---

# Setting Up AI Commerce Search

Before using AI Commerce Search in a project you create or set up a Google Cloud project (billing enabled), enable AI Commerce Search, accept the data use terms, and import your product catalog and user events. The console then offers Catalog, Events and Serving configs panels for the initial configuration.

## Signature / Usage

### Set the product level before the first import (borrowed example)

```bash
curl -X PATCH \
-H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
-H "Content-Type: application/json; charset=utf-8" \
 --data '{
   "productLevelConfig": {
     "ingestionProductType": "PRODUCT_TYPE",
     "merchantCenterProductIdField": "PRODUCT_ID_FIELD"
   }
 }' \
"https://retail.googleapis.com/v2/projects/PROJECT_ID/locations/global/catalogs/default_catalog"
```

## Notes

- Setup, new project (console): open the AI Commerce Search page (`https://console.cloud.google.com/ai/retail`), click **Turn on API**; when AI Commerce Search and Recommendations AI display as On, click **Continue**; accept the Agent Search for Industry terms for data use; click **Get Started** for recommendations only, or **Continue** and **Turn on** at "Turn on search (Optional)" for search too. Existing project: accept the Discovery Solutions data use terms on the **Data use terms** page, then **Get Started** (recommendations only) or **Continue** and turn on search.
- "Ensure you have the Retail Admin or Owner role for your project before accepting the data use terms" (Retail Admin `roles/retail.admin`, Owner `roles/owner`). On the IAM page, Retail Admin is full control for all AI Commerce Search resources, and Owner is a basic role with full access and control for all Google Cloud resources in the project. You must accept the Agent Search for Industry terms for every project that you want to use AI Commerce Search with.
- Initial console panels: **Data** > **Catalog** (product catalog and a link to import it), **Data** > **Events** (user events and a link to import historical user events), **Serving configs** (serving config details and a link to create a new one).
- Catalog import sources in the console: Merchant Center Sync (deprecated; account, optional feeds filter — all feeds including future feeds if not specified — optional countries of sale and languages, target branch), Cloud Storage (Retail Product Catalogs Schema), BigQuery (Retail Product Catalogs Schema or Merchant Center schema; optional Cloud Storage temporary location, which must be in the same region as BigQuery if specified).
- Historical user event sources: Cloud Storage (Retail User Events Schema) and BigQuery (Google Analytics 4; Google Analytics 360, except when importing only home-page-views from Google Analytics 360; Retail User Events Schema for sources other than Google Analytics and for home-page-views from Google Analytics 360).
- Serving config: the name must be 1024 characters or less and can contain only alphanumeric characters, underscores, hyphens and spaces; the ID is generated from the name, must be unique across the project, 50 characters or less, and cannot contain spaces.
- Support ticket to turn off search: Category Machine Learning, Component "AI Commerce Search: search & browse", Subcomponent "Account Administration & Billing".
- Costs: if you enable AI Commerce Search and use recommendations, costs are based on the number of queries; see https://cloud.google.com/retail/pricing.
- Deprecated: "The Merchant Center connector is deprecated and only available to current users. New users must use the Catalog API or BigQuery to import catalogs."
- You must select the product levels the first time you import a catalog or when re-importing after purging it. Changing product levels after importing any data requires a significant effort. You can't turn on search for projects with a product catalog that has been ingested as variants.
- AI Commerce Search creates a default serving config, so creating a custom one is optional. Search can be turned off only by submitting a support ticket; disabling the AI Commerce Search API (`retail.googleapis.com`) turns off both recommendations and search, and it takes several hours for the data use terms to be disabled for the project.
- API key: an API key is required only if you use a JavaScript pixel or a Tag Manager tag to capture user events from browsers; it authenticates only `userEvents.Collect` (other methods require OAuth 2.0 via a service account or user account). The source says not to add website application restrictions (some privacy settings do not pass the referrer URL), so the key is protected only by an API restriction to `https://retail.googleapis.com/*`; add that restriction.
- Distance: API keys, service accounts and ADC in general are covered by the `gcp-foundation` skill; Agent Search for Industry terms and Discovery Engine by `gcp-agent-search`.
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-cx/ai-commerce-search/upload-catalog (the twin for this page has no code block).
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/ai-commerce-search/setting-up (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [upload-catalog.md](./upload-catalog.md)
- [iam.md](./iam.md)
- [manage-catalog.md](./manage-catalog.md)
