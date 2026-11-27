---
source: https://docs.cloud.google.com/data-fusion/docs/create-data-pipeline
---

# Create a data pipeline (Cloud Data Fusion quickstart)

Quickstart that creates a Cloud Data Fusion instance, deploys the sample "Cloud Data Fusion Quickstart" pipeline from the Hub, runs it, and checks the result in BigQuery. The sample pipeline reads a JSON file with NYT bestseller data from Cloud Storage, parses and cleans it, and loads the top-rated books added in the last week that cost less than $25 into BigQuery.

## Signature / Usage

### Required roles

- You: Cloud Data Fusion Admin (`roles/datafusion.admin`) on the project, to create a Cloud Data Fusion instance and manage pipelines.
- The Compute Engine default service account (not your user account), on your project, to run the Managed Service for Apache Spark job: Dataproc Worker (`roles/dataproc.worker`) and Cloud Data Fusion Runner (`roles/datafusion.runner`). Granting the roles to the wrong principal might result in permission errors.

### Create an instance

1. In the Google Cloud console, click **Create an instance**.
2. Enter an **Instance name** and a **Description**.
3. Enter the **Region** in which to create the instance.
4. Choose the Cloud Data Fusion **Version** and **Edition**.
5. For Cloud Data Fusion versions 6.2.3 and later, in the **Authorization** field, choose the Managed Service for Apache Spark service account used to run the pipeline. The default value, Compute Engine account, is pre-selected.
6. Click **Create**. Instance creation takes up to 30 minutes.

### Deploy the sample pipeline

1. In the Cloud Data Fusion web interface, click **Hub**, then **Pipelines** in the left panel.
2. Click the **Cloud Data Fusion Quickstart** pipeline, then **Create**, then **Finish** in the configuration panel.
3. Click **Customize Pipeline** to open the pipeline in **Studio**.
4. In the top-right menu, click **Deploy**. This submits the pipeline to Cloud Data Fusion.

### Run the pipeline and view the results

In the pipeline details view, click **Run**. Cloud Data Fusion provisions an ephemeral Managed Service for Apache Spark cluster, executes the pipeline on it with Apache Spark, and deletes the cluster. After a few minutes the status changes to **Succeeded**. Then query the result in BigQuery:

```sql
SELECT * FROM PROJECT_ID.GCPQuickStart.top_rated_inexpensive LIMIT 10
```

Replace `PROJECT_ID` with your project ID.

## Notes

- Source: https://docs.cloud.google.com/data-fusion/docs/create-data-pipeline (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Managed Service for Apache Spark was formerly named Dataproc; the gcloud group, API and `roles/dataproc.*` roles keep the `dataproc` name.
- You use both the Google Cloud console (create projects, create and delete instances, view instance details) and the separate Cloud Data Fusion web interface (**Studio**, **Wrangler**, and so on). In the console, open **Instances** and click **View Instance** in the **Actions** column to reach the web interface.
- While the pipeline is in the Running state, the ephemeral cluster exists only for the duration of the run and can be monitored on the Managed Service for Apache Spark **Clusters** page.
- Source inconsistency: the text says to open the `DataFusionQuickstart` dataset, while the query reads `PROJECT_ID.GCPQuickStart.top_rated_inexpensive`; the query is kept as written.
- Clean up: delete the BigQuery dataset written by the pipeline and delete the Cloud Data Fusion instance (deleting the instance does not delete data in the project). Try it in a disposable project first; deleting a project deletes everything in it and loses custom project IDs.
- The source also shows Console click-paths and screenshots that are omitted here.

## Related

- [studio-overview.md](./studio-overview.md)
- [deploy-and-run-pipelines.md](./deploy-and-run-pipelines.md)
