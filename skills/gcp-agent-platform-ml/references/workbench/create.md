---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create
---

# Create a Workbench instance

Create a Gemini Enterprise Agent Platform Workbench instance with the Google Cloud console, the gcloud CLI, or Terraform, configuring hardware, encryption, network, access and system health. The Notebooks API manages Workbench resources; the Agent Platform API manages Agent Platform resources. Requires Notebooks Admin (`roles/notebooks.admin`) on the project.

## Signature / Usage

### Create with gcloud

```bash
gcloud workbench instances create INSTANCE_NAME \
    --project=PROJECT_ID \
    --location=LOCATION \
    --vm-image-project=VM_IMAGE_PROJECT \
    --vm-image-name=VM_IMAGE_NAME \
    --machine-type=MACHINE_TYPE \
    --metadata=METADATA
```

- `INSTANCE_NAME`: must start with a letter followed by up to 62 lowercase letters, numbers, or hyphens (-), and cannot end with a hyphen.
- `PROJECT_ID`: your project ID.
- `LOCATION`: the zone where you want your instance to be located.
- `VM_IMAGE_PROJECT`: the ID of the Google Cloud project that the VM image belongs to; the default Google Cloud project ID for supported images is `cloud-notebooks-managed`.
- `VM_IMAGE_NAME`: the image name; to find the image name of a specific version, see "Find the specific version" on https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create-specific-version.
- `MACHINE_TYPE`: the machine type of your instance's VM.
- `METADATA`: custom metadata to apply to this instance, for example `--metadata=post-startup-script=gs://BUCKET_NAME/hello.sh`; to enable the JupyterLab 4 preview use `--metadata=enable-jupyterlab4-preview=true`.

Workbench creates the instance and starts it automatically; when it is ready, an **Open JupyterLab** link is activated in the Google Cloud console.

### Change the JupyterLab version of an existing instance

```bash
gcloud workbench instances update INSTANCE_NAME \
    --project="PROJECT_ID" \
    --location="LOCATION" \
    --metadata=enable-jupyterlab4=ENABLEMENT_BOOLEAN
```

`ENABLEMENT_BOOLEAN`: `false` changes to JupyterLab 3; `true` changes to JupyterLab 4. JupyterLab 4 is enabled by default. In the Console flow the source shuts the instance down first, clears or keeps **Enable JupyterLab 4** on the **System** tab, and then starts the instance again.

## Notes

- Console settings (**Create new > Advanced options**), as listed in the source:
  - Details: name (same rule as `INSTANCE_NAME`); region and zone (the region geographically closest to you gives the best network performance); optional labels and network tags.
  - Environment: JupyterLab version; version (latest or a previous version of Workbench instances); optional post-startup script that runs one time after creation (a URL or Cloud Storage path such as `gs://PATH_TO_FILE/FILE_NAME`); optional custom metadata.
  - Machine type: machine type and optional GPUs (the accelerator type must be available in the instance's zone; machine type and GPU configuration can be changed after creation); Shielded VM options Secure Boot, vTPM and Integrity monitoring ("Secure Boot is compatible with GPUs on the latest releases of `workbench-instances-YYMM` VM images and `workbench-container-YYMM` custom containers."); idle shutdown (an integer from 10 through 1440 minutes, or clear **Enable Idle Shutdown**).
  - Disks: optional data disk type and size in GB; optional **Delete to trash** (files deleted in JupyterLab are recoverable but still use disk space); encryption with a Google-managed encryption key or CMEK.
  - Networking: a network in the current project or a Shared VPC network from a host project (then grant `roles/compute.networkUser` to the Notebooks Service Agent from the service project); the network needs Private Google Access enabled or internet access; **Assign external IP address** and **Allow proxy access** checkboxes.
  - IAM and security: **Service account** or **Single user** access to JupyterLab (an individual's user account email is required; group access is not supported; for a single user who is not the creator, grant `roles/iam.serviceAccountUser` on the instance's service account); security options **Root access to the instance**, **nbconvert**, **File downloading**, **Terminal access**.
  - System health: **Environment auto-upgrade** with an upgrade schedule; reporting of system health, custom metrics to Cloud Monitoring, Cloud Monitoring installation and DNS status for required Google domains.
- Caution from the source: "After you create the instance, you can't change the specified service account, either directly or by modifying the underlying Compute Engine VM. To use a different service account, you must create a new instance specifying the service account that you want."
- Permissive options: an external IP address is assigned by default when you create a new instance; root access, file downloading and terminal access are Security options checkboxes. If you turn off the external IP address, add the DNS entries below; if you turn off proxy access, you must use SSH to connect to the JupyterLab interface.
- Network access: the instance must reach service endpoints outside your VPC network, either through an external IP address or a subnet where Private Google Access is enabled. With the `private.googleapis.com` or `restricted.googleapis.com` VIP, add DNS entries for `notebooks.cloud.google.com`, `notebooks.googleapis.com`, `*.notebooks.byoid.googleusercontent.com`, `*.notebooks.cloud.google.com`, `*.notebooks.googleusercontent.com` and `*.kernels.googleusercontent.com`.
- With Private Service Connect, create private DNS zones for these domains (for example `kernels.googleusercontent.com`) and map the domains and wildcards to the internal IP address of your Private Service Connect endpoint. With third party credentials you must use `restricted.googleapis.com` and add the DNS entry `*.byoid.googleusercontent.com`.
- VPC Service Controls: include the project hosting the Private Service Connect endpoint (Shared VPC host project or global transit hub project) in the same service perimeter as your service projects; otherwise the Kernels Mixer reverse proxy used by the JupyterLab UI triggers a `NETWORK_NOT_IN_SAME_SERVICE_PERIMETER` violation and connections to domains such as `*.kernels.googleusercontent.com` are blocked.
- With Private Google Access, instances must be configured to bypass web proxies and other traffic inspection or filtering devices for the hostnames in the Private Google Access domains.
- Network tags: a new instance automatically has the `deeplearning-vm` and `notebook-instance` network tags, which you can reference in VPC firewall rules.
- Limitation of JupyterLab 4: when scheduling a notebook run, Workbench stores a copy of the notebook in its current state in Cloud Storage and runs that copy; if you edit the original notebook you must create a new schedule.
- `METADATA` in the command above is a placeholder; the gcloud 593.0.0 parser rejects it as written (`Bad syntax for dict arg`) until it is replaced with `KEY=VALUE` pairs.
- Troubleshooting: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/troubleshooting-workbench#instances
- The source also shows the Console flow, Windows PowerShell / cmd.exe variants of the command and a Terraform `google_workbench_instance` sample.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- gcloud reference: https://docs.cloud.google.com/sdk/gcloud/reference/workbench/instances/create

## Related

- [iam.md](./iam.md)
- [manage-access.md](./manage-access.md)
- [idle-shutdown.md](./idle-shutdown.md)
- [upgrade.md](./upgrade.md)
- [image-versioning.md](./image-versioning.md)
