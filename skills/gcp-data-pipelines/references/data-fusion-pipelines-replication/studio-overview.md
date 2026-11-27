---
source: https://docs.cloud.google.com/data-fusion/docs/concepts/studio-overview
---

# Cloud Data Fusion Studio and Wrangler overview

Studio lets you visually build, configure, and run data pipelines using a click-and-drag interface of prebuilt plugins. After deployment it supports the pipeline lifecycle through iterative editing, Git source control, and reusable runtime parameters and preferences, plus compute profiles and resource allocation. Wrangler, the data preparation tool inside Studio, applies transformations on a sample of your data (a Preview) before running the logic on the entire dataset, so you can clean and transform data for Extract, Transform, Load (ETL) pipelines.

## Signature / Usage

Set executor memory for a run with a runtime argument (example from the configure-clusters page; the **Resources** configuration sets memory and CPUs for the Spark driver and executor):

```text
"task.executor.system.resources.memory": 4096
```

### Administration

- **System Admin** module: create new namespaces and define the central compute profile configurations at the system level, which apply to each namespace in that instance.
- **Namespace Admin** module: manage the configurations of a specific namespace; for each namespace you can define compute profiles, runtime preferences, drivers, service accounts and git configurations.

### Pipeline design and execution steps

- **Connect to a source**: default system plugins are pre-installed; download more from the plugin repository, the Hub.
- **Data preparation**: Wrangler lets you view, explore, and transform a small sample of data, and collect transformations in a recipe (see Wrangler below).
- **Transform**: transform plugins change data after it is loaded from a source (clone a record, change the file format to JSON, or use the JavaScript plugin for a custom transformation).
- **Connect to a destination**: Cloud Data Fusion supports connections to multiple destinations.
- **Preview**: run a Preview job to debug before deploying; fix errors in Draft mode. Preview uses the first 100 rows of the source dataset; you can stop the job at any time and monitor log events while it runs.
- **Manage pipeline configurations**: after preview, deploy the pipeline and manage:
  - Compute configuration: change the compute profile that runs the pipeline, for example a customized Managed Service for Apache Spark cluster instead of the default one.
  - Pipeline configuration: enable or disable instrumentation, such as timing metrics (enabled by default).
  - Engine configuration: Spark is the default execution engine; you can pass custom parameters for Spark.
  - Resources: memory and number of CPUs for the Spark driver (orchestrates the Spark job) and executor (handles data processing).
  - Pipeline alert: send alerts and start post-processing tasks after the run finishes; created at design time, viewable after deployment, changed by editing the pipeline.
  - Transformation pushdown: execute certain transformations in BigQuery.
- **Reuse pipelines**: use macros, preferences and runtime arguments to set most configuration at execution time instead of design time.
- **Execute**: status changes through phases such as provisioning, starting, running, and success.
- **Schedule and orchestrate**: schedule batch pipelines, or create a trigger on a downstream pipeline that runs when one or more upstream pipelines complete.
- **Edit pipelines**: editing a deployed pipeline creates a new version with the same name, marked as the latest version.
- **Source Control Management**: manage pipelines between development and production using GitHub.
- **Logging and monitoring**: the source recommends enabling the Stackdriver logging service to use Cloud Logging with your pipeline.

### Wrangler

- Open the workspace: in Studio click **Wrangler**. To configure Wrangler properties: **Studio > Transformations > Wrangler**; from the plugin palette, open the Wrangler plugin properties and click **Wrangle**.
- Connect to a data source: Wrangler supports BigQuery, Cloud Storage and external databases (with additional configuration); create a connection with the source and select it in the **Connections** list.
- Explore and preview the sample (typically 1000 rows), its schema, data types and basic statistics.
- Apply built-in directives by dragging one onto a column or the data preview window; each directive has configuration options. The preview updates dynamically; refine and iterate.
- Add the transformations to a pipeline: click **Create pipeline** > **Batch pipeline** from the workspace, or click **Apply** when using the Wrangler plugin on the **Studio** page.
- Edit a recipe in a pipeline: go to the Wrangler node, click **Properties**, click **Wrangle**, edit or add a recipe, and click **Apply**.

Wrangler concepts and components:

- **Directive**: a single instruction that specifies how to manipulate data, such as transforming, filtering, or pivoting individual records. **Recipe**: a set of one or more directives. **Transformation step**: an implementation of a directive on a single record or set of records; it can generate zero or more records, and steps are applied in the order listed in the recipe.
- **Wrangler workspace**: parse, blend, cleanse and transform datasets; add steps through the column drop-down menus, view or delete steps in the **Transformation steps** tab, check the **Data quality** bar, view the schema with **More**, and create a pipeline with a source plugin and the Wrangler transformation. You can work on multiple datasets from the same or different connections; each appears on a separate tab.
- **Power Mode (CLI)**: enter directives in declarative syntax in the black bar at the bottom of the **Data** tab; useful for directives not available in the Studio interface, user-defined directives, and applying a directive to multiple columns.
- **Insights** tab: data discovery on a dataset.

## Notes

- Wrangler limitations: only supported for batch ETL pipelines; transformations apply only to the sample data, limited to the first 1000 records; requires connections to be created with the source; always requires at least one Wrangler workspace to be open; clicking the Wrangle button in the Wrangler transformation isn't supported.
- Wrangler is not a persistent storage solution; for complex transformations requiring persistent storage, create custom User Defined Directives (UDDs) in Python or Scala, which can be saved and reused across Wrangler sessions.
- If you manually edit a recipe or add steps in the Wrangler transformation and the output schema changes, update the output schema in the transformation manually. Only recipes created or edited in the Wrangler workspace auto-create and auto-update the output schema.
- Recommended for orchestration: Composer (now Managed Service for Apache Airflow) can orchestrate Cloud Data Fusion pipelines.
- Prerequisites listed by the source: enable the Cloud Data Fusion API, create an instance, understand access control and key concepts.
- Neither source page has a code block. The borrowed runtime argument is the configure-clusters page's fix for executor memory pressure (`Container exited with a non-zero exit code 3`), which sets the executor memory to 4096 MB.
- Source: https://docs.cloud.google.com/data-fusion/docs/concepts/studio-overview (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/data-fusion/docs/concepts/wrangler-overview (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/data-fusion/docs/concepts/configure-clusters

## Related

- [macros.md](./macros.md)
- [manage-macros-prefs-and-runtime-args.md](./manage-macros-prefs-and-runtime-args.md)
- [plugins.md](./plugins.md)
- [manage-compute-profiles.md](./manage-compute-profiles.md)
- [transformation-pushdown.md](./transformation-pushdown.md)
- [orchestrate-pipelines.md](./orchestrate-pipelines.md)
