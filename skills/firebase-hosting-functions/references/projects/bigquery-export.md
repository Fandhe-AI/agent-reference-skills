---
source: https://firebase.google.com/docs/projects/bigquery-export
---

# Export project data to BigQuery

Export data of Google Analytics, Cloud Messaging, Crashlytics, Performance Monitoring, A/B Testing, and Remote Config personalization to BigQuery to run your own queries.

## Signature / Usage

### Set up the export

1. In the Firebase console, open **Settings** > **Integrations**.
2. On the **BigQuery** card, click **Link**.
3. Follow the instructions, and select the dataset location. It cannot be changed later.

### Stop the export

On the **BigQuery** card, click **Manage**, and unlink one product, some apps of a product, or the whole project (button at the bottom).

> [!CAUTION]
> Unlinking the project stops the export of **all** products, including Analytics.

### Move an export to another location

A dataset cannot change its location, so you copy it, delete it, and create it again. Before you start, check that you have the right project and dataset.

1. On the **BigQuery** card, click **Manage**, and turn off the product.
2. Create a temporary dataset with a different name, and copy the original dataset into it.
3. **Check that the copy is complete**: the transfer run succeeded, and the tables and row counts are the same.
4. Delete the original dataset.
5. Create a dataset with the original name in the new region, and copy the data back from the temporary dataset. Check the copy again before you delete the temporary dataset.
6. On the **BigQuery** card, turn the product on, and select the apps.
7. Except for Analytics, check in the [transfers of BigQuery](https://console.cloud.google.com/bigquery/transfers) that a transfer configuration exists in the new region.

Adapted (not in the official docs): the checks in steps 3 and 5 are added, because deleting a dataset before the copy is complete loses data.

Create a dataset and copy another dataset into it:

Snippet taken from https://docs.cloud.google.com/bigquery/docs/managing-datasets

```bash
bq mk \
  --dataset \
  --location=LOCATION \
  PROJECT:DATASET
```

Snippet taken from https://docs.cloud.google.com/bigquery/docs/managing-datasets

```bash
bq mk \
  --transfer_config \
  --project_id=myproject \
  --data_source=cross_region_copy \
  --target_dataset=mydataset \
  --display_name='My Transfer' \
  --params='{
      "source_dataset_id":"123_demo_eu",
      "source_project_id":"mysourceproject",
      "overwrite_destination_table":"true"
      }'
```

`"overwrite_destination_table":"true"` replaces tables in the target dataset. Use an empty target dataset.

## Options / Props

### Permissions

| Action | Permission | Roles that include it |
| --- | --- | --- |
| Link the project to BigQuery | `firebase.links.create` | Owner, Firebase Admin |
| Unlink the project | `firebase.links.delete` | Owner, Firebase Admin |
| View links | `firebase.links.list` | Basic roles, roles for all products, product category roles |
| Turn the export of a product or an app on or off | `firebase.links.update` | Owner, Firebase Admin |
| Turn on the export of Analytics | `firebase.links.update`, `serviceusage.services.enable`, `resourcemanager.projects.getIamPolicy`, `resourcemanager.projects.setIamPolicy` | Owner; or Firebase Admin with Service Usage Admin and Project IAM Admin |

### Dataset names

| Product | Dataset |
| --- | --- |
| Google Analytics | `analytics_ANALYTICS_PROPERTY_ID` |
| Cloud Messaging | `firebase_messaging` |
| Crashlytics | `firebase_crashlytics` |
| Performance Monitoring | `firebase_performance` |

## Notes

- To change the export of Analytics, you also need the Administrator or Editor role of the linked Analytics property.
- All apps of the project, also apps that you add later, are linked by default.
- The first export can take up to 48 hours. After that, the data is synced once per day. The time of the sync can change, so do not schedule jobs that depend on it.
- The export of Analytics is limited to 1 million events per day. Google Analytics 360 has no limit.
- After unlinking, exported data stays until its retention ends and can still cost money. Delete the dataset only if you no longer need the data.
- The dataset location applies only to the data in BigQuery, not to the data for the Firebase console.
- On the Spark plan, you can use the [BigQuery sandbox](https://cloud.google.com/bigquery/docs/sandbox) and its limits. On the Blaze plan, [BigQuery pricing](https://cloud.google.com/bigquery/pricing) applies.
- Source: https://firebase.google.com/docs/projects/bigquery-export (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Import segments](./import-segments.md)
- [Export to Cloud Logging](./cloud-logging-export.md)
- [Pricing plans](./billing-firebase-pricing-plans.md)
