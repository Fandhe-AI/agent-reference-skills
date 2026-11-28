---
source: https://docs.cloud.google.com/colab/docs/create-runtime-template
---

# Create a runtime template in Colab Enterprise

A runtime template configures the VM of a runtime (machine type, accelerators, data disk, idle shutdown, environment, network, security). The source shows the Console, gcloud, REST, and Terraform; this page keeps gcloud and REST.

## Signature / Usage

### Create a runtime template (gcloud, Linux, macOS, or Cloud Shell)

```bash
gcloud colab runtime-templates create --display-name="DISPLAY_NAME" \
    --project=PROJECT_ID \
    --region=REGION \
    --machine-type=MACHINE_TYPE \
    --accelerator-type=ACCELERATOR_TYPE \
    --accelerator-count=ACCELERATOR_COUNT
```

Replacements: `DISPLAY_NAME`, the display name of your runtime template; `PROJECT_ID`, your project ID; `REGION`, the region where you want your runtime template; `MACHINE_TYPE`, the machine type to use for your runtime; `ACCELERATOR_TYPE`, the type of hardware accelerator to use for your runtime; `ACCELERATOR_COUNT`, the number of accelerators to use for your runtime.

### Create a runtime template (REST)

HTTP method and URL:

```text
POST https://REGION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/REGION/notebookRuntimeTemplates
```

Request JSON body (`ACCELERATOR_COUNT` is a number, so the body is shown as text with that placeholder unquoted):

Adapted (not in the official docs): the extra pair of braces inside `machineSpec` and the trailing commas are removed, the missing comma after `"machineType"` is added, and the string placeholders are quoted.

```text
{
  "displayName": "DISPLAY_NAME",
  "machineSpec": {
    "machineType": "MACHINE_TYPE",
    "acceleratorType": "ACCELERATOR_TYPE",
    "acceleratorCount": ACCELERATOR_COUNT
  }
}
```

Save the body in `request.json`, then run:

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://REGION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/REGION/notebookRuntimeTemplates"
```

If successful, the response body contains an instance of Operation.

## Notes

- Corrected from the official docs: the REST body was `{ "displayName": "DISPLAY_NAME", "machineSpec": { { "machineType": MACHINE_TYPE "acceleratorType": ACCELERATOR_TYPE, "acceleratorCount": ACCELERATOR_COUNT, } }, }`, which is not valid JSON (an object with no key inside `machineSpec`, a missing comma, trailing commas). In the `aiplatform.v1` Discovery document, `GoogleCloudAiplatformV1NotebookRuntimeTemplate.machineSpec` is a `GoogleCloudAiplatformV1MachineSpec` object whose fields include `machineType`, `acceleratorType` and `acceleratorCount` (int32), so the three fields belong directly inside `machineSpec`. Replace `ACCELERATOR_COUNT` with a number before sending.
- Required role: Colab Enterprise Admin (`roles/aiplatform.colabEnterpriseAdmin`) IAM role on the project.
- gcloud flags were checked against gcloud 593.0.0 help (`gcloud colab runtime-templates create`): `--accelerator-type` requires `--accelerator-count`; accepted types are `NVIDIA_TESLA_V100`, `NVIDIA_TESLA_T4`, `NVIDIA_TESLA_A100`, `NVIDIA_A100_80GB`, `NVIDIA_L4`; `--machine-type` defaults to `e2-standard-4`; `--idle-shutdown-timeout` defaults to `3h` with a valid range of 10m to 24h. The help also lists `--enable-euc` / `--no-enable-euc`, `--no-enable-internet-access`, `--network`, `--subnetwork`, `--disk-size-gb`, `--disk-type`, `--kms-key`, and `--runtime-template-id`. The gcloud 593.0.0 parser rejects the literal placeholder `ACCELERATOR_TYPE` (not one of the accepted choices) until it is replaced.
- Console settings, as listed in the source: **Runtime basics** (display name, region, optional description and labels); **Configure compute** (machine type; accelerator type and count for a machine type that has GPUs; data disk type and size in GB; idle shutdown, any integer from 10 to 1440 minutes, or clear **Enable idle shutdown**); **Environment** (default **Latest**; optional post-startup script URI and behavior, default **Run once**; optional environment variables); **Networking and security** (network, the default network if none is selected; subnetwork; **Enable public internet access**; **Enable end-user credentials**).
- Source inconsistency: this page says the Console default Environment is "Latest (currently Python 3.12)", while the runtimes and idle shutdown pages say "currently Python 3.13". Both are kept as written.
- If you're unable to select the number of GPUs that you want, you might need to increase your quota; Colab Enterprise uses Compute Engine quota for GPUs.
- After you create a runtime template, you must grant access to it for a principal to be able to use it. A principal can create a runtime from a runtime template only when they have access to the runtime template and the required permissions for creating runtimes.
- Shared VPC: when you create a runtime template or runtime in a service project of a Shared VPC network, grant Compute Network User (`roles/compute.networkUser`) on the host project to the Gemini Enterprise Agent Platform service agent (`service-SERVICE_PROJECT_NUMBER@gcp-sa-aiplatform.iam.gserviceaccount.com`); it is used to validate the existence and accessibility of the network and subnetwork when you create the template and to provision the underlying Compute Engine VM instance when you create a runtime. To use the notebook scheduler in a Shared VPC network, also grant `roles/compute.networkUser` on the host project to the Colab Enterprise service agent (`service-SERVICE_PROJECT_NUMBER@gcp-sa-vertex-nb.iam.gserviceaccount.com`), which creates the underlying Compute Engine VM. The source: "You must grant this role to the ... service agent, *not* to your user account."
- Public internet access and end-user credentials: with public internet access turned off, notebooks that use runtimes created from the template won't have access to the public internet; with end-user credentials enabled, the notebook uses the credentials of whoever runs it (runtimes page).
- Deleting a runtime template: the source deletes it from the Console **Runtime templates** page; try it in a disposable project first.
- The source also shows the Console steps, the Windows PowerShell and cmd.exe variants, and a Terraform sample (`google_colab_runtime_template`) that is left out because its text contains template placeholders (`{{index $.Vars ...}}`).
- Former name: Vertex AI Colab Enterprise.
- Source: https://docs.cloud.google.com/colab/docs/create-runtime-template (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [runtimes.md](./runtimes.md)
- [create-runtime.md](./create-runtime.md)
- [idle-shutdown.md](./idle-shutdown.md)
- [access-control.md](./access-control.md)
