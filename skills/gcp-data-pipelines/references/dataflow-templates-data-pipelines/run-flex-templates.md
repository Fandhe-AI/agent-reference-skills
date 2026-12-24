---
source: https://docs.cloud.google.com/dataflow/docs/guides/templates/run-flex-templates
---

# Run a Flex Template

Run a Dataflow job from a Flex Template with `gcloud dataflow flex-template run` or the `projects.locations.flexTemplates.launch` REST method. Flex Templates let you run a pipeline without an Apache Beam development environment.

## Signature / Usage

### Run a Flex Template

Adapted (not in the official docs): removed the trailing `\` after the last flag, which would otherwise continue the command onto the next line.

```bash
gcloud dataflow flex-template run JOB_ID \
  --template-file-gcs-location gs://TEMPLATE_FILE_LOCATION \
  --region REGION \
  --staging-location STAGING_LOCATION \
  --temp-location TEMP_LOCATION \
  --parameters  PARAMETERS \
  --additional-user-labels LABELS
```

### Pipeline options in a REST request body

The source shows this example request body for including pipeline options, experiments and additional options with the `projects.locations.flexTemplates.launch` method; it gives no request line for this body.

Adapted (not in the official docs): wrapped the body in the required `launchParameter` object (`LaunchFlexTemplateRequest.launchParameter`), as the update example on the same page does, and sent `additionalPipelineOptions` as an array of `NAME=VALUE` strings instead of an object (see Notes).

```json
{
  "launchParameter": {
    "jobName": "my-flex-template-job",
    "parameters": {
      "option_defined_in_metadata": "value"
    },
    "environment": {
      "additionalExperiments": [
        "use_runner_v2"
      ],
      "additionalPipelineOptions": [
        "common_pipeline_option=value"
      ]
    }
  }
}
```

### Block project SSH keys

```text
--additional-experiments=block_project_ssh_keys
```

### Update a Flex Template streaming job

```text
POST https://dataflow.googleapis.com/v1b3/projects/PROJECT_ID/locations/REGION/flexTemplates:launch
```

Adapted (not in the official docs): fixed invalid JSON (missing comma after `"update": true`, trailing commas) in the request body.

```json
{
  "launchParameter": {
    "update": true,
    "jobName": "JOB_NAME",
    "parameters": {
      "input_subscription": "projects/PROJECT_ID/subscriptions/SUBSCRIPTION_NAME",
      "output_table": "PROJECT_ID:DATASET.TABLE_NAME"
    },
    "containerSpecGcsPath": "STORAGE_PATH"
  }
}
```

Save the request body to a JSON file and send it with curl:

```bash
curl -X POST -d "@FILE_PATH" -H "Content-Type: application/json" -H "Authorization: Bearer $(gcloud auth print-access-token)"  https://dataflow.googleapis.com/v1b3/projects/PROJECT_ID/locations/REGION/flexTemplates:launch
```

## Notes

- `gcloud dataflow flex-template run` placeholders:
  - `JOB_ID`: The ID for your job
  - `TEMPLATE_FILE_LOCATION`: The Cloud Storage location of the template file
  - `REGION`: The region in which to run the Dataflow job
  - `STAGING_LOCATION`: The Cloud Storage location to stage local files
  - `TEMP_LOCATION`: The Cloud Storage location to write temporary files. If not set, defaults to the staging location.
  - `PARAMETERS`: Pipeline parameters for the job
  - `LABELS`: Optional. Labels attached to your job, format `KEY_1=VALUE_1,KEY_2=VALUE_2,...`
- Where to set pipeline options (gcloud flag / REST field):
  - `--parameters` / `parameters`: pipeline options supported by Flex Templates and pipeline options declared in template metadata.
  - `--additional-pipeline-options` / `additionalPipelineOptions` (in `environment`): other Apache Beam pipeline options that are not directly supported by Flex Templates.
  - `--additional-experiments` / `additionalExperiments` (in `environment`): experimental pipeline options (equivalent to the `experiments` option).
- Pipeline options not to change during pipeline initialization:
  - Java: `runner`, `project`, `jobName`, `templateLocation`, `region`
  - Python: `runner`, `project`, `job_name`, `template_location`, `region`
  - Go: `runner`, `project`, `job_name`, `template_location`, `region`
- Required roles and abilities:
  - Dataflow service account: `dataflow.serviceAgent` (assigned automatically when you first use Dataflow). If the staging, temporary or template bucket is in a different project than the job, also grant the service agent `service-PROJECT_NUMBER@dataflow-service-producer-prod.iam.gserviceaccount.com` Storage Object User (`roles/storage.objectUser`) on the staging and temporary buckets and Storage Object Viewer (`roles/storage.objectViewer`) on the template bucket.
  - Compute Engine service account (used by default for launcher VMs and worker VMs): Storage Object Admin (`roles/storage.objectAdmin`), Viewer (`roles/viewer`), Dataflow Worker (`roles/dataflow.worker`), read and write access to the staging bucket (for example Storage Object Admin), and read access to the Flex Template image (for example Storage Object Viewer, `roles/storage.objectViewer`).
- During staging Dataflow writes files to the staging location and reads them to create the job graph; during execution it writes files to the temporary location.
- For parameters containing commas, or parameters of `List` or `Map` type, use `gcloud topic escaping` syntax to change delimiters, define parameters in a YAML file with the `flags-file` flag, or supply multiple `--additional-pipeline-options` / `--additional-experiments` flags (for example resource hints).
- If the command line arguments required by the Flex Template are overwritten, the job might ignore, override, or discard the pipeline options passed by the template launcher; the job might fail to launch or a job that doesn't use the Flex Template might launch.
- For Beam SDK versions 2.74 and later, use `"additionalExperiments": [ "enable_portable_runner" ]` in the `environment` object (instead of `use_runner_v2` in the example above).
- Updating a job: the job name must match the running job exactly; use the Dataflow monitoring interface to verify a new job with the same name was created with status **Updated**. To update a classic template use `projects.locations.templates.launch`; for the gcloud CLI see "Update an existing pipeline". Corrected from the official docs: the source body omitted a comma after `"update": true` and had trailing commas after `"parameters"` and after the `launchParameter` object, which is invalid JSON.
- Corrected from the official docs: the source's first REST example body placed `jobName`, `parameters` and `environment` at the top level; the Discovery document for `dataflow.v1b3` defines them inside `launchParameter` of `LaunchFlexTemplateRequest`.
- Corrected from the official docs: the source ended the `gcloud dataflow flex-template run` example with `--additional-user-labels LABELS \` (trailing backslash).
- Source: https://docs.cloud.google.com/dataflow/docs/guides/templates/run-flex-templates (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the source's body sends `"additionalPipelineOptions": { "common_pipeline_option": "value" }`. In the `dataflow` v1b3 Discovery document, `FlexTemplateRuntimeEnvironment.additionalPipelineOptions` is `"type": "array"` with string items ("Optional. Additional pipeline option flags for the job."), and the gcloud 593.0.0 help for `gcloud dataflow flex-template run --additional-pipeline-options` gives the form `option1=value1,option2=value2`; the body sends `["common_pipeline_option=value"]`.

### Launcher VM placement

- Since December 15, 2026, Dataflow selects zones and machine types flexibly for the Flex Template launcher VM. If you don't set the zone, the launcher VM can be placed in any available zone in the region; if you don't set `launcherMachineType` (`launcher_machine_type`), Dataflow falls back across compatible 2nd and 4th generation machine types, including for jobs with the `enable_confidential_compute` experiment. A value that you set is used as is.
- The pipeline options reference still says the default is typically `e2-standard-2` (retrieved 2026-12-24).
- Source: https://docs.cloud.google.com/dataflow/docs/release-notes (retrieved 2026-12-24; December 15, 2026 entry)

## Related

- [configuring-flex-templates.md](./configuring-flex-templates.md)
- [dataflow-templates.md](./dataflow-templates.md)
- [running-templates.md](./running-templates.md)
