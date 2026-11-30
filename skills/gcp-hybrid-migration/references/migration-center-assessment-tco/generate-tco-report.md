---
source: https://docs.cloud.google.com/migration-center/docs/generate-tco-report
---

# Generate TCO Reports and Migration Preferences

The TCO report describes your options for migrating groups of assets to Google Cloud and the associated costs, based on the migration preferences you specify. You choose groups of assets and multiple preference sets to compare migration scenarios. Migration preferences are sets of parameters applied to asset groups to evaluate cloud configurations and costs; the preferences are defined per asset type (servers, Microsoft SQL Server, MySQL, PostgreSQL).

## Signature / Usage

### Generate a report

In the console go to **Create reports**, click **TCO and detailed pricing reports**, enter a name (and optionally a description) on **Basic information**, select up to five groups on **Select groups**, then on **Assign migration preferences** expand each group to assign up to four preference sets (**Apply to all groups** uses the same sets for all groups), and click **Generate report**. For large groups it can take a few minutes.

### Export a report

On the **Reports** page open the report and use **Export report > Export TCO report to Google Slides**, **Export report > Export detailed pricing report to CSV/Google Sheets**, or **Export report > Export detailed pricing report to Microsoft Excel**. Don't navigate away while the report is generated; then click **Open report**, **Download**, or **Export to Google Sheets** and **Open in Google Sheets**.

### Offline cost analysis from the CLI

The offline HTML assessment report from the `mcdc` CLI also has a cost analysis section for modernized workloads (a different feature from the console TCO report).

```bash
./mcdc report --format html --file REPORT_NAME.html
```

### Create and edit migration preferences

On the **Migration preferences** page click **Create migration preferences**, fill in the sections and click **Create**. To copy an existing set, use **Actions** next to a set or the action bar of its details page. To edit, open a set, click **Edit**, change values and click **Save**.

## Options / Props

### Report formats

| Format | Content |
|---|---|
| Google Slides | Summary of the infrastructure for executive-level decisions; aggregates cost items into a total cost, with proposed configurations and target VM series per asset group |
| Google Sheets | Two sheets (servers, databases): discovered assets, recommended target VMs, per-asset costs |
| CSV | Two CSV files (servers, databases): discovered assets, recommended target product, per-asset costs |
| Microsoft Excel | Same as CSV, in a single file for servers and databases |

### Limits

| Item | Limit |
|---|---|
| Groups per report | Up to five |
| Preference sets per group | Up to four |
| Microsoft Excel report | No more than 100,000 rows per sheet |
| Google Sheets report | No more than 10 million cells |

### Migration preference sections

| Section | Description |
|---|---|
| Name and description | Identify each set; not editable for the default set |
| Location | Google Cloud region where the migrated VM instances will run |
| Server | See [server-preferences.md](./server-preferences.md) |
| Microsoft SQL Server | Preferences for SQL Server deployments (separate documentation page) |
| MySQL | Preferences for MySQL deployments (separate documentation page) |
| PostgreSQL | Preferences for PostgreSQL deployments (separate documentation page) |

## Notes

- Out of scope assets are never included in a TCO report. If assets lack performance data, sizing uses the target sizing strategy in the preferences, and the report states how many assets were sized from estimates.
- A group with a database deployment and its underlying server gets separate estimates: for `server_1` hosting `database_1` you get costs for `server_1` as a standalone Compute Engine VM and for `database_1` in Cloud SQL.
- After you change software assets, the **Summary** page (updated asynchronously) can differ from the software list in the TCO report.
- Server preferences don't apply to databases, and preferences for one database type don't apply to other databases or servers. Without your own preferences Migration Center uses defaults; a default set is created when you activate Migration Center.
- Snippet taken from https://docs.cloud.google.com/migration-center/docs/run-offline-assessment (summary HTML report); that report "includes a cost analysis section" that estimates the cost of running modernized workloads in Google Cloud, the offline counterpart of the TCO report's cost figures.
- The source links to separate pages for the SQL Server, MySQL and PostgreSQL preferences (https://docs.cloud.google.com/migration-center/docs/ms-sql-server-preferences, https://docs.cloud.google.com/migration-center/docs/mysql-preferences, https://docs.cloud.google.com/migration-center/docs/postgresql-preferences); they are outside this category's scope.
- Cloud SQL is covered by `gcp-databases-relational`.
- Source: https://docs.cloud.google.com/migration-center/docs/generate-tco-report (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/migration-center/docs/migration-preferences (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [server-preferences.md](./server-preferences.md)
- [quick-tco-estimator.md](./quick-tco-estimator.md)
- [run-offline-assessment.md](./run-offline-assessment.md)
