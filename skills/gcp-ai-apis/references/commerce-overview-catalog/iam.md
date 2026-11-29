---
source: https://docs.cloud.google.com/gemini-enterprise-cx/ai-commerce-search/iam
---

# AI Commerce Search IAM Roles and Permissions

AI Commerce Search uses Identity and Access Management (IAM) predefined roles (permission prefix `retail.`) plus the basic roles. Broader roles include narrower ones: Retail Editor includes Retail Viewer, and Retail Admin includes Retail Editor.

## Signature / Usage

### Operation that needs Retail Admin (borrowed example)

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

## Options / Props

### Predefined and basic roles

| Name | AI Commerce Search permissions | Description |
|------|--------------------------------|-------------|
| Project > Owner | All `retail` permissions | Full access and control for all Google Cloud resources; manage user access and set up billing for a project. |
| Project > Editor | All `retail` permissions except the permissions in the Retail Admin role. | Read-write access to all Google Cloud and AI Commerce Search resources (except the ability to modify permissions and billing). |
| Project > Viewer | `retail.*.get` `retail.*.list` | Read-only access to all Google Cloud resources, including AI Commerce Search resources. |
| Retail Admin | `retail.retailProjects.acceptDataTerms` `retail.solutions.enroll` `retail.products.purge` `retail.places.purge` `retail.places.purgeInventoryActivities` `retail.places.purgeProductPrices` `retail.places.purgeProductSettings` `retail.orders.purge` `retail.products.setSponsorship` `retail.userEvents.purge` `retail.userEvents.rejoin` `retail.attributesConfigs.removeCatalogAttribute` `retail.attributesConfigs.batchRemoveCatalogAttributes` `retail.merchantConfigs.get` `retail.merchantConfigs.update` `retail.merchantControls.approverDelete` `retail.merchantControls.approverGet` `retail.merchantControls.approverList` `retail.merchantControls.approverUpdate` `retail.merchantControls.creatorCreate` `retail.merchantControls.creatorDelete` `retail.merchantControls.creatorGet` `retail.merchantControls.creatorList` `retail.merchantControls.creatorSubmit` `retail.merchantControls.creatorUpdate` `automlrecommendations.events.purge` `automlrecommendations.events.rejoin` This role also includes all permissions in the Retail Editor and Retail Viewer roles. | Full control for all AI Commerce Search resources. |
| Retail Editor | `retail.catalogs.import` `retail.catalogs.update` `retail.products.create` `retail.products.delete` `retail.products.update` `retail.products.import` `retail.userEvents.create` `retail.userEvents.import` `retail.servingConfigs.create` `retail.servingConfigs.update` `retail.servingConfigs.delete` `retail.controls.create` `retail.controls.update` `retail.controls.delete` `retail.controls.import` `retail.controls.export` `retail.attributesConfigs.update` `retail.attributesConfigs.addCatalogAttribute` `retail.attributesConfigs.importCatalogAttributes` `retail.attributesConfigs.exportCatalogAttributes` `retail.attributesConfigs.replaceCatalogAttribute` `retail.completionConfigs.update` `retail.models.create` `retail.models.delete` `retail.models.update` `retail.models.pause` `retail.models.resume` `retail.loggingConfigs.update` `retail.alertConfigs.update` `retail.merchantCenterAccountLinks.create` `retail.merchantCenterAccountLinks.delete` `retail.metrics.writeMetricValue` `retail.merchantConfigs.get` `retail.merchantConfigs.update` `retail.merchantControls.approverDelete` `retail.merchantControls.approverGet` `retail.merchantControls.approverList` `retail.merchantControls.approverUpdate` `retail.merchantControls.creatorCreate` `retail.merchantControls.creatorDelete` `retail.merchantControls.creatorGet` `retail.merchantControls.creatorList` `retail.merchantControls.creatorSubmit` `retail.merchantControls.creatorUpdate` `automlrecommendations.apiKeys.create` `automlrecommendations.apiKeys.delete` `automlrecommendations.catalogItems.create` `automlrecommendations.catalogItems.delete` `automlrecommendations.catalogItems.update` `automlrecommendations.catalogs.update` `automlrecommendations.events.create` `automlrecommendations.placements.create` `automlrecommendations.placements.delete` `automlrecommendations.recommendations.create` `automlrecommendations.recommendations.delete` `automlrecommendations.recommendations.pause` `automlrecommendations.recommendations.resume` `automlrecommendations.recommendations.update` This role also includes all permissions in the Retail Viewer role. | Can read all AI Commerce Search resources and write `products`, `events`, and other resources. |
| Retail Viewer | `retail.retailProjects.get` `retail.attributesConfigs.exportCatalogAttributes` `retail.catalogs.completeQuery` `retail.catalogs.listProductAttributes` `retail.controls.export` `retail.merchantConfigs.get` `retail.placements.search` `retail.placements.predict` `retail.products.export` `retail.userEvents.export` `retail.*.get` `retail.*.list` | Read-only access to all AI Commerce Search resources. |
| Retail Merchant Approver | `retail.attributesConfigs.get` `retail.controls.get` `retail.controls.list` `retail.merchantConfigs.get` `retail.merchantConfigs.update` `retail.merchantControls.approverDelete` `retail.merchantControls.approverGet` `retail.merchantControls.approverList` `retail.merchantControls.approverUpdate` `retail.merchantControls.creatorCreate` `retail.merchantControls.creatorDelete` `retail.merchantControls.creatorGet` `retail.merchantControls.creatorList` `retail.merchantControls.creatorSubmit` `retail.merchantControls.creatorUpdate` `retail.products.get` `retail.servingConfigs.list` `retail.servingConfigs.search` | Can approve content in the Merchandising console. |
| Retail Merchant Creator | `retail.attributesConfigs.get` `retail.controls.get` `retail.controls.list` `retail.merchantConfigs.get` `retail.merchantControls.creatorCreate` `retail.merchantControls.creatorDelete` `retail.merchantControls.creatorGet` `retail.merchantControls.creatorList` `retail.merchantControls.creatorSubmit` `retail.merchantControls.creatorUpdate` `retail.products.get` `retail.servingConfigs.list` `retail.servingConfigs.search` | Can create content in the Merchandising console. |

## Notes

- Role IDs (from the IAM roles and permissions reference, https://docs.cloud.google.com/iam/docs/roles-permissions/retail, retrieved 2026-11-14): Retail Admin `roles/retail.admin`, Retail Editor `roles/retail.editor`, Retail Viewer `roles/retail.viewer`, Retail Merchant Approver `roles/retail.merchantApprover` (Beta there), Retail Merchant Creator `roles/retail.merchantCreator` (Beta there); the basic roles Owner, Editor and Viewer are `roles/owner`, `roles/editor` and `roles/viewer` (listed there as Owner (Legacy), Editor (Legacy) and Viewer (Legacy)).
- The basic roles (Editor, Viewer and Owner) are still available, although they don't provide the same fine-grained control as the AI Commerce Search roles; in particular, they provide access to resources across Google Cloud rather than just for AI Commerce Search.
- The Owner cell is written ``` ``All `retail` permissions`` ``` in the source (a twin artifact) and shown as plain text above.
- Corrected from the official docs: the Retail Editor row writes `rretail.merchantCenterAccountLinks.create` (double `r`); the table above uses the `retail.` service prefix that every other permission in the table uses, including `retail.merchantCenterAccountLinks.delete` in the same row. Neither permission is listed in the roles-permissions page for `retail` retrieved 2026-11-14, so check the current list before using it in a custom role.
- Source inconsistency: these permissions in the table are not listed in the roles-permissions page for `retail` retrieved 2026-11-14 (linked in the first Notes item): `retail.solutions.enroll`, `retail.places.purge`, `retail.places.purgeInventoryActivities`, `retail.places.purgeProductPrices`, `retail.places.purgeProductSettings`, `retail.orders.purge`, `retail.completionConfigs.update`, `retail.loggingConfigs.update`, `retail.merchantCenterAccountLinks.delete`, `retail.metrics.writeMetricValue`, `retail.catalogs.listProductAttributes` and `retail.userEvents.export`. That roles-permissions page names no replacement for them, so the table is kept as written in the source. Check the current roles-permissions page before you add these permissions to a custom role.
- The roles specific to AI Commerce Search provide only AI Commerce Search permissions, except the Google Cloud permissions `resourcemanager.projects.get`, `resourcemanager.projects.list`, `serviceusage.services.list` and `serviceusage.services.get`, which are needed for general Google Cloud usage. You can grant multiple roles to the same principal (individuals, groups or service accounts) and create custom roles if the predefined ones do not fit.
- Migrating from the Recommendations Engine API: Retail Admin includes all the permissions of Recommendations Admin, except for `apiKeys` permissions; Retail Editor includes all the permissions of Recommendations Editor, as well as `catalog.update`, and excluding `apiKeys` permissions; Retail Viewer includes all the permissions of Recommendations Viewer.
- Policies and roles can be managed in the Google Cloud console, with the IAM methods of the API, or from AI Commerce Search.
- Distance: IAM in general, custom roles and service accounts are covered by the `gcp-foundation` skill.
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-cx/ai-commerce-search/upload-catalog (the twin for this page has no code block).
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/ai-commerce-search/iam (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [setting-up.md](./setting-up.md)
- [upload-catalog.md](./upload-catalog.md)
- [manage-catalog.md](./manage-catalog.md)
