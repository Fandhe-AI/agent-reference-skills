---
source: https://docs.cloud.google.com/migration-center/docs/view-assets
---

# View assets, labels, scope and groups

After assets reach Migration Center (through the discovery client, `mcdc` CLI, or manual import), you can review them in aggregate on the **Summary** page and individually on the **Assets** page, label them, mark them out of scope, and organize them into groups (sets of servers and databases, for example everything that belongs to one application). An asset can be in one or more groups.

## Signature / Usage

Collected data reaches Migration Center, for example, with the `mcdc` CLI export (Linux form):

```bash
./mcdc export mc --project PROJECT_ID
```

### Filter assets

On the **Assets** page, click an asset type (for example **Servers** or **S3**) and use the `Filter` field: choose a property name (for example `Groups`) and enter or select a value. To filter on the `Attributes` property use key-value pairs: key only `Attributes:"key123":""`, key and value `Attributes:"key1":"value1"`, value only `Attributes:"":"value123"`.

### Bulk group assignments

Use **Groups** > **Import groups from file** > **Export Template** to get a CSV (or Google Sheets) with the current assignments, edit the **Groups** column, then import it with **File format** set to **Asset group data (CSV)**.

## Options / Props

### Details tabs

| Asset | Tabs and contents |
|-------|-------------------|
| Server | **Insights** (Google Cloud products to migrate to and fit score); **Details** (CPU, disks, network, vCenter); **Metadata** (contributing sources, full asset name, creation date, last update); **Performance** (daily IOPS, memory, CPU; network bytes received and sent per second; from the discovery client, manual file import and the `mcdc` CLI). |
| Database | **Insights** (fit score; click it for the detailed fit assessment); **Details** (name, CPU, memory, storage of the host server); **Metadata**; **Performance** (daily IOPS, memory, CPU, from the database collection scripts); **Databases** (databases in the instance, number of schemas, tables and other configuration). |
| AWS assets (S3, EKS, ELB, ECS, Lambda) | Name, original ID, location; **Metadata** (labels, attributes, groups, data sources, full asset name, created, updated); **Details** (for S3: versioning, total objects, storage class); structured attributes such as `cluster_endpoint_access`, `cluster_vpc_id`, `endpoint`, `kubernetes_version`, `logging`, `platform_version`, `role_arn`, `status` for an EKS cluster. |

### Group name requirements

| Rule | Value |
|------|-------|
| Length | 3 to 63 characters |
| First and last character | A lowercase letter (`a-z`) |
| Characters between | Lowercase letters (`a-z`), numbers (`0-9`) or dashes (`-`) |

### Group CSV import

| Item | Value |
|------|-------|
| File size | One CSV file of up to 100 MB per import job; split larger files into separate import jobs |
| Multiple groups per asset | List the asset on multiple rows with the same asset name, or list multiple groups in one cell, each on a separate line |

## Notes

- Labels: assign them on the asset details page (**Labels** pane, key and value). They must meet the Resource Manager label requirements (https://docs.cloud.google.com/resource-manager/docs/labels-overview#requirements) and can then be used to filter assets.
- Out of scope: marking assets out of scope (**Assets** page, select assets, **Out of scope**, enter a reason) removes them from the list of in-scope assets, excludes them from the TCO reports and the **Summary** page, and hides them from the groups they were in. Existing labels stay, and asset data continues to be updated. **Put back in scope** restores the asset with its metadata and group memberships. The **Out of scope** tab lists them.
- Create a group: **Groups** > **Create group**, enter a **Name** (an ID is generated and can be edited) and an optional **Description**, select the assets (the **Filter** tab helps, and **Select all** selects more than the displayed page), then **Create**. Add assets with **Add assets**, remove with **Remove from group** > **Confirm**.
- Keep the page open while a group file upload is in progress to make sure it does not fail. After validation, **Import data** > **Confirm**; check the job status on the **Data import** page. File import errors: https://docs.cloud.google.com/migration-center/docs/troubleshooting/file-import-errors
- Snippet taken from https://docs.cloud.google.com/migration-center/docs/export-collected-data (the `mcdc` CLI export; that page lists viewing assets and creating groups of assets as what you can do after exporting).
- The source also shows the Console click-paths for the Summary dashboard and each group operation.
- Source: https://docs.cloud.google.com/migration-center/docs/view-assets (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/migration-center/docs/create-groups (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [export-collected-data.md](./export-collected-data.md)
- [import-data-tables.md](./import-data-tables.md)
- [add-servers.md](./add-servers.md)
