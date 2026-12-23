---
source: https://docs.cloud.google.com/gemini/enterprise/docs/connectors/connect-bigquery
---

# Connect to BigQuery

Creates a Gemini Enterprise (formerly Agentspace) data store that connects to BigQuery data, so that the agents of an app can analyze the data. Two connector modes: federated query (recommended, Preview) and data ingestion. The source creates the data store with Console steps only and adds a cost-monitoring SQL query for federated query mode.

## Signature / Usage

### Connector modes

- **Federated query (recommended)** (Preview): connect to BigQuery data in place without incurring egress costs for copying and moving the data. Federated query sends your query directly to BigQuery across all datasets and tables that your identity has IAM permission to access, which is more efficient for analytical queries. Because queries run using your credentials, BigQuery IAM permissions, including row-level security, remain intact. In this mode Knowledge Catalog is automatically enabled on the **Assistant** tab of the app to give the agent tools to search for data that the user has access to and look up context. This mode uses the BigQuery MCP server.
- **Data ingestion**: copy data from a specific BigQuery table to the Gemini Enterprise data store. Data must be refreshed to reflect changes in the BigQuery table. This mode incurs egress costs for moving data to a new location, and existing IAM permissions aren't replicated into the data store.

### A query run through the federated BigQuery connector

Snippet taken from https://docs.cloud.google.com/gemini/enterprise/docs/connectors/connect-knowledge-catalog: in its example workflow, after looking up table metadata in Knowledge Catalog, the agent formulates and executes a read-only SQL query through the federated BigQuery connector:

Adapted (not in the official docs): `COUNT(DISTINCT order_id)` replaces the source's `COUNT(order_id)`, so that an order with several rows in `my-project.ecomm.orders` (for example one per product) is counted once: the query counts orders that contain a product in these categories, not units sold. `ORDER_DATE_COLUMN` is a placeholder for the order-date column (a `DATE`) of your table; the source query has no date filter, so it counted orders of all periods. The two conditions keep orders from the first day of the current month up to, not including, the first day of the next month (`DATE_TRUNC`, `DATE_ADD` in the GoogleSQL date functions).

```sql
-- Execute BigQuery read-only SQL
SELECT COUNT(DISTINCT order_id) FROM `my-project.ecomm.orders`
WHERE product_id IN (
  SELECT id FROM `my-project.ecomm.products`
  WHERE category IN ('Sweaters', 'Coats & Jackets')
)
AND ORDER_DATE_COLUMN >= DATE_TRUNC(CURRENT_DATE(), MONTH)
AND ORDER_DATE_COLUMN < DATE_ADD(DATE_TRUNC(CURRENT_DATE(), MONTH), INTERVAL 1 MONTH);
```

### Monitor and control costs (federated query mode)

Gemini Enterprise automatically labels every BigQuery query it runs through the `execute_sql` and `execute_sql_readonly` MCP tools, with no setup: `goog-mcp-client=gemini-enterprise` (added only by Gemini Enterprise; filter on it) and `goog-mcp-server=true` (added by the BigQuery MCP server for any MCP client, so on its own it doesn't identify Gemini Enterprise queries). To return the queries of the past 7 days that Gemini Enterprise generated, query `INFORMATION_SCHEMA.JOBS_BY_PROJECT` in the billing project (replace `REGION` with the BigQuery location, such as `us` or `eu`; the result includes `user_email`):

```sql
SELECT
  job_id,
  user_email,
  creation_time,
  statement_type,
  reservation_id,
  total_bytes_processed,
  total_bytes_billed,
  total_slot_ms
FROM
  `region-REGION`.INFORMATION_SCHEMA.JOBS_BY_PROJECT
WHERE
  creation_time > TIMESTAMP_SUB(CURRENT_TIMESTAMP(), INTERVAL 7 DAY)
  AND EXISTS (
    SELECT 1 FROM UNNEST(labels) AS l
    WHERE l.key = 'goog-mcp-client' AND l.value = 'gemini-enterprise'
  )
ORDER BY
  creation_time DESC;
```

A reservation assignment that matches the `goog-mcp-client=gemini-enterprise` job label sends only these queries to a dedicated BigQuery reservation.

### Before you begin

- Admin role to create the data store: Gemini Enterprise Admin (`roles/discoveryengine.agentspaceAdmin`) or Discovery Engine Admin (`roles/discoveryengine.admin`).
- If the project is protected by a VPC Service Controls perimeter or has organization policy enforcement enabled, add `bigquery_mcp` to the `allowedDataSources` parameter in the `discoveryengine.managed.allowedDataSources` managed constraint (**Restrict allowed data sources for data connectors**).
- Federated query: the required IAM permissions depend on which BigQuery MCP tools (actions) you use. The most commonly applied roles for users who query or perform actions through the connector are BigQuery Job User (`roles/bigquery.jobUser`) on the project where the query executes (compute or billing project), and BigQuery Data Viewer (`roles/bigquery.dataViewer`) on the project where the data is stored (storage project), to access data in a query or through BigQuery metadata tools such as `get_table_info`. If write actions are enabled, grant BigQuery Data Editor (`roles/bigquery.dataEditor`) instead. Not in the official docs: BigQuery Job User is the project-level role for running query jobs (IAM roles reference for BigQuery: "This role can only be granted on Resource Manager resources (projects, folders, and organizations)."), while Data Viewer and Data Editor give data access and can be granted on a dataset instead of the storage project (for both: "Lowest-level resources where you can grant this role: - Dataset - These resources within a dataset: - Table - View - Routine This role can also be granted on Resource Manager resources (projects, folders, and organizations)."). Granting them only on the datasets that the connector's users need limits what they can query or change; the official page names the storage project, and this connector's behavior with dataset-level grants is not confirmed in the official docs.
- Data ingestion from a source project that's different from the project that contains the data store: the source says "To ingest data from a source Google Cloud project that's different from the Google Cloud project that contains the Gemini Enterprise data store that you're creating, grant the following IAM roles on the source BigQuery project to the `service-PROJECT_NUMBER@gcp-sa-discoveryengine.iam.gserviceaccount.com` service account (where `PROJECT_NUMBER` is the project number of the Google Cloud project that contains the Gemini Enterprise data store)": BigQuery Job User (`roles/bigquery.jobUser`) and BigQuery Data Editor (`roles/bigquery.dataEditor`). Not in the official docs: granted on the project, BigQuery Data Editor applies to every dataset in it (on a dataset it lets the principal "Create, update, get, list, and delete the dataset's tables and views."), so the service account can change or delete data well beyond the table you import. If the project-wide grant is needed, use a source project that holds only the data to import (or copy the table into such a project) rather than a shared project. BigQuery Data Editor can also be granted on a dataset ("Lowest-level resources where you can grant this role: - Dataset - These resources within a dataset: - Table - View - Routine This role can also be granted on Resource Manager resources (projects, folders, and organizations)."), while BigQuery Job User "can only be granted on Resource Manager resources (projects, folders, and organizations)"; whether ingestion works with BigQuery Data Editor granted only on the source dataset is not confirmed in the official docs.

### Create a BigQuery data store (Console)

On the **Data stores** page, click **Create data store**, select BigQuery (search for "BigQuery" or find it under **First-party data sources**) and click **Add data source**. On the **Data** page select the connector mode. Before you choose **Data ingestion**: "existing IAM permissions aren't replicated into the data store" (the source), so after import users who cannot view the table in BigQuery can still see its data in the app, and BigQuery row-level security does not apply to the ingested copy. If the BigQuery IAM permissions or row-level security must still apply, choose **Federated query (recommended)**, for which the source says: "Because queries run using your credentials, BigQuery IAM permissions, including row-level security, remain intact."

- Federated query: select **Federated query (recommended)**; optionally, under **Advanced options**, enter the **Billing Project ID** for query execution (if empty, queries prompt the user for a billing project or rely on custom instructions); click **Continue**; on the **Actions** page select the BigQuery actions to enable (editable later).
- Data ingestion: select **Data ingestion**; for structured data choose **BigQuery table with your own schema** (auto-detected during import) or **BigQuery table with metadata** (you must define a Google-specified schema during import), or an option under **Specialized Data Import**; under **Synchronization frequency** choose **One time** or **Periodic** (cannot be changed after the data store is created); select the table in the **BigQuery path** field; click **Continue**.

On the **Configuration** page, configure your data store settings (see Configuration page fields under Options / Props).

Click **Create**.

### Attach the data store to an app

The data store is used only after you attach it to a Gemini Enterprise app. The source: "Now you're ready to attach your data store to a Gemini Enterprise app." and "To attach your data store to an app, create an app and select your data store following the steps on Create a Gemini Enterprise app."

In this skill, creating an app with its data stores (console steps, and REST `engines.create` with `dataStoreIds`) is described in `references/gemini-enterprise-overview-apps/create-app.md`, and how an app relates to its data stores in `references/gemini-enterprise-overview-apps/apps-data-stores.md`.

In federated query mode, attaching the data store also turns on Knowledge Catalog for the app: "When you attach a BigQuery, Spanner, Cloud SQL, or AlloyDB for PostgreSQL data store in **federated query mode** to a Gemini Enterprise app, Knowledge Catalog and its built-in agent skills are automatically enabled for the app." (see [connect-knowledge-catalog.md](./connect-knowledge-catalog.md)). Otherwise the source has it enabled "manually on the **Assistant** tab".

## Options / Props

### Configuration page fields

| Name | Description |
|---|---|
| **Location of your data connector** | Choose a region for where to store the metadata of your data store. You cannot change the location after the data store is created. For important information about multi-regions, see Gemini Enterprise locations. |
| **Your data connector name** | In the **Data connector name** field, enter a name for your data connector. You cannot change the name after the data connector is created. Entering a name generates a unique ID for your data connector. |
| **Tag (optional)** | Optionally, in the **Tag (optional)** field, enter a tag for your data connector, which serves as a stable identifier for the connector across all versions. |
| **Sensitive data protection policy** | Select a sensitive data protection policy for your data store. The format should follow: `projects/{project}/locations/{location}/contentPolicies/{policy}`. You can edit this setting later. |

## Notes

- Federated query is Preview: subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the Service Specific Terms; Pre-GA products and features are available "as is" and might have limited support.
- Discovery Engine Admin (`roles/discoveryengine.admin`) "Grants full access to all discoveryengine resources" (IAM role description), well beyond creating this data store; the source lists it as an alternative to Gemini Enterprise Admin.
- Users aren't required to have the MCP Tool User (`roles/mcp.toolUser`) role, even if the connector is configured to use actions that require that role.
- Caution: when ingesting from BigQuery, BigQuery permissions aren't imported with the data. After import, any user with sufficient Gemini Enterprise permissions can view the data, even without permission to view it in BigQuery.
- Ingestion status: on the data store's **Data** page, the **Activity** tab status changes from **In progress** to **Import completed**; ingestion can take several minutes to several hours.
- Pricing: in federated query mode, queries incur BigQuery compute costs when users run queries through the attached app; in data ingestion mode, importing data incurs BigQuery and Gemini Enterprise indexing costs even before the data store is attached to an app. See Gemini Enterprise pricing.
- The source shows only Console steps to create the data store (no REST, gcloud or client code); its only code is the cost-monitoring SQL. The federated query SQL block above comes from the Knowledge Catalog page, which describes the same federated connector.
- Snippet taken from https://docs.cloud.google.com/gemini/enterprise/docs/connectors/connect-knowledge-catalog
- Corrected from the official docs: the question asks for "this month", but the source query has no date filter; the source names no date column of `my-project.ecomm.orders`, so the filter uses the placeholder `ORDER_DATE_COLUMN` with a lower bound `DATE_TRUNC(CURRENT_DATE(), MONTH)` and an exclusive upper bound `DATE_ADD(..., INTERVAL 1 MONTH)`.
- Not in the official docs: in "Before you begin", the federated query item quotes the lowest-level resources that the IAM roles and permissions page for BigQuery (Source line below) gives for both BigQuery Data Viewer and BigQuery Data Editor (a dataset, or tables, views and routines in it), and the cross-project ingestion item quotes it for BigQuery Data Editor together with the project-only scope of BigQuery Job User; the official connector page grants all roles at project level and does not discuss dataset-level grants.
- Adapted from the official docs: the Configuration page fields are the source's step 6 bullets, moved into a table; the **Tag (optional)** sentence, which the source gives inside the data connector name bullet, has its own row, and the links in the location and policy rows are left out.
- Corrected from the official docs: the source's query is ``SELECT COUNT(order_id) FROM `my-project.ecomm.orders` WHERE product_id IN ( SELECT id FROM `my-project.ecomm.products` WHERE category IN ('Sweaters', 'Coats & Jackets') );``. `COUNT(order_id)` counts the non-NULL `order_id` values of the matching rows, which equals the number of orders only if each order has one row; since the table has a `product_id` per row, the example uses `COUNT(DISTINCT order_id)`.
- Adapted from the official docs: the attach step after **Create** joins the source's closing sentence and its "Next steps" item on attaching the data store, names this skill's create-app and apps-data-stores pages instead of the source's link, and adds the Knowledge Catalog page's sentence on automatic enabling in federated query mode.
- Not in the official docs: the example question is the source's ("How many sales did we have this month for all cold weather products?"); the query answers it as the number of orders that contain at least one product in these categories, so an order with several such products or several units counts once. Counting units or revenue needs a different query on columns that the source does not show.
- Not in the official docs: the warning before the connector mode choice moves the IAM consequence of data ingestion ahead of the steps and points to federated query mode for keeping BigQuery IAM and row-level security; the Caution line in Notes keeps the source's wording.
- Not in the official docs: the cross-project ingestion item keeps the source's role requirement as a quote and adds that a project-level BigQuery Data Editor reaches every dataset in the project, so the grant belongs on a project that holds only the data to import; it no longer suggests keeping the project-level grant when a narrower one fails.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/bigquery (retrieved 2026-11-22; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/gemini/enterprise/docs/connectors/connect-bigquery (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/gemini/enterprise/docs/connectors/connect-knowledge-catalog (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)

## Related

- [connect-knowledge-catalog.md](./connect-knowledge-catalog.md)
- [prepare-data.md](./prepare-data.md)
- [create-data-store.md](./create-data-store.md)
