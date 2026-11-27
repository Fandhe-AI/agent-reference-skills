---
source: https://docs.cloud.google.com/dataflow/docs/concepts/dataflow-templates
---

# Dataflow templates

Dataflow templates package a Dataflow pipeline for deployment so that anyone with the correct permissions can deploy it. You can create custom templates, and Google provides pre-built templates for common scenarios. Dataflow supports two template types: Flex templates (recommended for new templates) and classic templates.

## Signature / Usage

### Inspect template details of a job (gcloud)

The default job view is `JOB_VIEW_SUMMARY`, which omits pipeline execution details, template metadata and SDK pipeline options. Request the full view to see template details.

```bash
gcloud dataflow jobs describe JOB_ID --full --region=REGION
```

Example response:

```text
environment:
  sdkPipelineOptions:
    options:
      templateLocation: gs://BUCKET_NAME/templates/TEMPLATE_NAME
id: JOB_ID
name: JOB_NAME
type: JOB_TYPE_BATCH
```

### Inspect template details of a job (REST)

Send a `GET` request to `projects.locations.jobs.get` with `view=JOB_VIEW_ALL`.

```text
GET https://dataflow.googleapis.com/v1b3/projects/PROJECT_ID/locations/REGION/jobs/JOB_ID?view=JOB_VIEW_ALL
```

```bash
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://dataflow.googleapis.com/v1b3/projects/PROJECT_ID/locations/REGION/jobs/JOB_ID?view=JOB_VIEW_ALL"
```

```json
{
  "id": "JOB_ID",
  "name": "JOB_NAME",
  "type": "JOB_TYPE_BATCH",
  "environment": {
    "sdkPipelineOptions": {
      "options": {
        "templateLocation": "gs://BUCKET_NAME/templates/TEMPLATE_NAME"
      }
    }
  }
}
```

## Notes

- Flex templates compared with classic templates:
  - Packaging — Flex template: Docker image in Artifact Registry plus a template specification file in Cloud Storage (pointer to the image); Classic template: JSON serialization of a Dataflow job graph, staged to Cloud Storage
  - Runtime parameters — Flex template: No `ValueProvider` interface required; not all sources and sinks support `ValueProvider`; Classic template: Pipeline code must wrap runtime parameters in the `ValueProvider` interface
  - Job graph — Flex template: Built dynamically from runtime parameters (for example, select a different I/O connector); Classic template: Static job graph
  - Preprocessing — Flex template: Can run on a VM during pipeline construction (for example, validate input parameters)
  - Launch API — Flex template: `projects.locations.flexTemplates.launch`; Classic template: `projects.locations.templates`
  - Execution — Flex template: Dataflow starts a launcher VM, pulls the Docker image and runs the pipeline; Classic template: Dataflow creates a pipeline from the template file
- Labels on jobs from Google-provided templates:
  - `goog-dataflow-provided-template-name`: Name of the template
  - `goog-dataflow-provided-template-type`: `flex` or `legacy` (classic)
  - `goog-dataflow-provided-template-version`: Release version of the template
- Apache Beam SDK and gcloud version requirements:
  - Create templates with Apache Beam SDK 2.x for Java: 2.0.0-beta3 or higher
  - Create templates with Apache Beam SDK 2.x for Python: 2.0.0 or higher
  - Run templates with Google Cloud CLI: 138.0.0 or higher
- Starting August 4, 2025, Google-managed template jobs run on Dataflow Prime by default. To run on standard Dataflow, set the `enable_prime` Dataflow service option to `false` (`enable_prime=false`) when you run the template.
- A pipeline created from a template can take as much as five to seven minutes to start running.
- Custom template jobs do not have the `goog-dataflow-provided-*` labels. Both Flex and classic template jobs populate `templateLocation` in `environment.sdkPipelineOptions`. For classic templates it points to the staged template JSON file and there is no launcher image configuration; Flex template jobs carry launcher container specifications and parameters (such as `flexResourceLimits`) under `environment`.
- Best practice from the source: attach user labels such as `template-type: flex` or `template-type: classic` when launching jobs. User labels are returned in the summary view and in job list operations. For Flex templates use `--additional-user-labels` with `gcloud dataflow flex-template run`; for classic templates the source says to use `--labels` with `gcloud dataflow jobs run`; with REST include the `labels` key-value map in the launch request body.
- Source inconsistency: the source says to use `--labels` with `gcloud dataflow jobs run`, but the gcloud 593.0.0 help for `gcloud dataflow jobs run` has no `--labels` flag; it lists `--additional-user-labels=[ADDITIONAL_USER_LABELS,...]` ("Additional user labels to pass to the job. Example: --additional-user-labels='key1=value1,key2=value2'"), the same flag as `gcloud dataflow flex-template run`.
- `gcloud dataflow jobs describe` defaults `--region` to `us-central1` (gcloud 593.0.0 help); the example passes it explicitly.
- Two service accounts are involved: the Dataflow service account (manipulates Google Cloud resources such as VMs) and the worker service account (needs access to every resource the job references, including the template's source and sink). If principal access boundary (PAB) policies are in use, principals might be blocked from viewing and running Google-provided templates.
- Extending open source templates: for example, a template with a fixed window duration might discard late data; use the template code as a base and invoke `.withAllowedLateness`.
- The source also shows Windows PowerShell and cmd.exe variants of the commands.
- Source: https://docs.cloud.google.com/dataflow/docs/concepts/dataflow-templates (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [provided-templates.md](./provided-templates.md)
- [configuring-flex-templates.md](./configuring-flex-templates.md)
- [run-flex-templates.md](./run-flex-templates.md)
- [running-templates.md](./running-templates.md)
