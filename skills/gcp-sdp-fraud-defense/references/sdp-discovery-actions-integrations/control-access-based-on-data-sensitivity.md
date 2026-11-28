---
source: https://docs.cloud.google.com/sensitive-data-protection/docs/control-access-based-on-data-sensitivity
---

# Control IAM Access Based on Data Sensitivity

Configure the Sensitive Data Protection discovery service to attach a sensitivity level tag to resources, then use IAM conditions (or deny policies) that grant or deny access based on the presence or value of that tag. Supported resources: BigQuery tables, Cloud SQL instances, Cloud Storage buckets.

## Signature / Usage

Workflow (can be done by different people): create a sensitivity level tag; grant conditional access based on its value; enable automatic tagging in the discovery configuration (**Tag resources**); grant the service agent permission to attach the tag.

Tag setup in the source: tag key `sensitivity-level` with values `low`, `moderate`, `high` (optionally one for unknown). Note the tag key ID (for example `tagKeys/281478077849901`), tag value IDs (for example `tagValues/281479490918432`) and tag value paths (for example `example-project/tag-key/tag-value1`). If you use the tag for organization-level or folder-level discovery, create it at the organization level.

### Error: maximum number of tags exceeded

Each resource can have a maximum of 50 key-value pairs attached; tagging a resource at the maximum causes profile generation to fail with:

```text
The resource RESOURCE_NAME cannot be tagged because there are
too many existing tags bound to the resource. You can either disable automatic
tagging or delete at least one tag binding from the resource.
```

### Error: tag value deleted or renamed

```text
Tag value TAG_VALUE not found, it has possibly been either deleted or renamed.
```

Recreate the deleted tag value (matching the one in the scan configuration) or update the scan configuration to the new name.

### Error: service agent is missing permissions

```text
The DLP service account SERVICE_AGENT_NAME is missing
permissions needed for attaching tags to resources. Check that the role
'resourcemanager.tagUser' is granted to the DLP service account.
```

Copy the **Service agent** value from the scan configuration details and grant it `roles/resourcemanager.tagUser` on the sensitivity level tag.

### IAM condition expressions (CEL, condition editor)

Grant principals access to only low-sensitivity data (this also restricts all access to the resource until sensitive data discovery has run on it):

```text
resource.matchTagId("tagKeys/SENSITIVITY_LEVEL_TAG_KEY",
"tagValues/TAG_VALUE_FOR_LOW_SENSITIVITY")
```

Grant principals access to only moderate-sensitivity and low-sensitivity data (note the `OR` operator between the two conditions):

```text
resource.matchTagId("tagKeys/SENSITIVITY_LEVEL_TAG_KEY", "tagValues/TAG_VALUE_FOR_LOW_SENSITIVITY") ||
resource.matchTagId("tagKeys/SENSITIVITY_LEVEL_TAG_KEY", "tagValues/TAG_VALUE_FOR_MODERATE_SENSITIVITY")
```

Grant principals access only if the sensitivity level tag is present (for example for an organization policy that requires all IAM access to be conditional on it):

```text
resource.hasTagKeyId("tagKeys/SENSITIVITY_LEVEL_TAG_KEY")
```

`SENSITIVITY_LEVEL_TAG_KEY` is the numeric ID of the sensitivity level tag key; `TAG_VALUE_FOR_LOW_SENSITIVITY` and `TAG_VALUE_FOR_MODERATE_SENSITIVITY` are the numeric IDs of the tag values created for low-sensitivity and moderate-sensitivity data.

## Notes

- Sensitive Data Protection was formerly Cloud Data Loss Prevention (Cloud DLP). The API stays `dlp.googleapis.com`.
- Deny policy examples in the source: both deny `bigquery.googleapis.com/tables.get` to `principalSet://goog/group/data-team@example.com`. The `denialCondition` titled "Resource has no key" uses `!resource.hasTagKeyId("tagKeys/SENSITIVITY_LEVEL_TAG_KEY")`; the one titled "Resource has moderate or high data sensitivity" uses `resource.matchTagId("tagKeys/SENSITIVITY_LEVEL_TAG_KEY", "tagValues/TAG_VALUE_FOR_MODERATE_SENSITIVITY") || resource.matchTagId("tagKeys/SENSITIVITY_LEVEL_TAG_KEY", "tagValues/TAG_VALUE_FOR_HIGH_SENSITIVITY")`.
- The source's deny policy excerpts write the inner quotes of the `expression` strings unescaped (`"!resource.hasTagKeyId("tagKeys/...")"`), which is not valid JSON, so the excerpts are left out and only their expressions are given above. Form a deny policy per the IAM deny policy structure.
- **Tag resources** options: for each sensitivity level (high, moderate, low, and unknown), enter the path of the tag value created for that level; if you skip a level, no tag is attached for it. **When a tag is applied to a resource, lower the data risk of its profile to LOW** overrides the calculated data risk level of the profiled resource. Select one or both of **Tag a resource when it is profiled for the first time** and **Tag a resource when its profile is updated**; the latter overwrites the tag value on succeeding discovery runs, so don't select it if you plan to update the tag values manually.
- Custom role alternative to `roles/resourcemanager.tagUser` on the tag: it must have `resourcemanager.tagValues.get` and the resource-specific `createTagBinding`, `deleteTagBinding` and `listEffectiveTags` permissions; for BigQuery tables: `resourcemanager.tagValues.get`, `bigquery.tables.createTagBinding`, `bigquery.tables.deleteTagBinding`, `bigquery.tables.listEffectiveTags`.
- To resolve the maximum-tags error, detach a tag from the resource (BigQuery, Cloud SQL for MySQL, Cloud SQL for PostgreSQL and Cloud Storage each have their own detach steps), or disable the **Tag resources** action.
- If project-level discovery must not overwrite tag values set by organization-level discovery, make sure only the service agent of the organization-level configuration can attach the tag (grant at the tag level).
- Granting access only when a tag is present keeps resources inaccessible until discovery has profiled them (secure by default).
- Permissions needed: administer tags (Resource Manager), grant conditional access (IAM conditional role bindings), configure discovery (data profile roles).
- Distance: IAM, conditions and tags in general are covered by `gcp-foundation`; BigQuery, Cloud Storage by `gcp-bigquery` and `gcp-storage`.
- The source also shows Console click-paths, which are omitted.
- Source: https://docs.cloud.google.com/sensitive-data-protection/docs/control-access-based-on-data-sensitivity (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [enable-discovery-actions.md](./enable-discovery-actions.md)
