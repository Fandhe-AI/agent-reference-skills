---
source: https://docs.cloud.google.com/managed-spark/docs/guides/create-serverless-sessions-templates
---

# Create interactive sessions and runtime profiles

Create Managed Service for Apache Spark interactive sessions and runtime profiles (called session templates in the gcloud CLI and the Dataproc API). A runtime profile is a reusable set of serverless Spark runtime settings, such as compute tier and executor configuration, for interactive notebooks and sessions.

## Signature / Usage

### Create a session with gcloud (beta)

Use `gcloud beta dataproc sessions create spark SESSION_ID` (https://docs.cloud.google.com/sdk/gcloud/reference/beta/dataproc/sessions/create).

Adapted (not in the official docs): removed the `optional flags ...` elision line and the trailing `\` before it; add the optional flags described in Notes as needed.

```bash
gcloud beta dataproc sessions create spark SESSION_ID \
    --location=REGION
```

### Create a runtime profile

In the gcloud CLI, runtime profiles are session templates. There is no `create` command; use `gcloud beta dataproc session-templates import` to create or update a runtime profile from a YAML file, and `gcloud beta dataproc session-templates export` to export one. In the REST API a runtime profile is a `SessionTemplate` created with `sessionTemplates.create`.

## Notes

- Source: https://docs.cloud.google.com/managed-spark/docs/guides/create-serverless-sessions-templates (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- The source also shows Console steps (Serverless Runtime Profiles page). The console form writes settings as Spark properties such as `spark.dataproc.executor.compute.tier` ("Supported in 3.0 and earlier runtimes only" on the Spark properties page; in 4.0+ use `dataproc.tier`), `spark.executor.cores`, `spark.executor.memory`, `spark.dataproc.executor.resource.accelerator.type` and `spark.dataproc.executor.disk.size`. Properties controlled by dedicated form fields are hidden from the free-form Spark properties list; do not include the `spark:` prefix in the console.
- Adapted from the official docs: the session example ends with `--location=REGION \` followed by the line `optional flags ...`.
- `gcloud beta dataproc sessions create spark` arguments: `SESSION_ID` (required), an ID for the session; `--location` (required), an available Compute Engine region for the session; `--version` (optional), a supported Spark runtime version (default runtime version if omitted); `--container-image` (optional), a custom container image; `--property` (optional), one or more comma-separated Spark properties; `--service-account` (optional), the session service account (the source: "If not specified, the Compute Engine default service account is used"; this is the pre-`3.0` behavior, see the runtime line below); `--subnet` (optional), a subnet in the session region (default: the `default` subnet; Private Google Access (PGA) is enabled on the subnet).
- REST `sessions.create` fields: `name` (required), the session name; `version` (optional, `RuntimeConfig.version`; default version if omitted); `containerImage` (optional); `properties` (optional), a mapping of session property names to values; `serviceAccount` (optional; the source gives the same Compute Engine default service account default; see the runtime line below); `subnetworkUri` (optional; default: the `default` subnet, PGA enabled).
- REST `sessionTemplates.create` (runtime profile, `SessionTemplate`) fields: `name` (required), the resource name of the runtime profile; `version` (optional); `sessionConfig`, either `jupyterSession` or `sparkConnectSession` (with `jupyterSession`, also set `JupyterConfig.displayName` and `JupyterConfig.kernel`); `containerImage` (optional); `properties` (optional), Spark properties including tier, engine, machine shape, disk and autoscaling properties; `serviceAccount` (optional); `subnetworkUri` (optional).
- Console runtime profile, primary settings: **Display name** (required; at least one letter or number; the **Runtime profile name** resource ID is derived from it); **Region** (required; default `us-east4`, previously `us-central1`); **Tier**: **Premium** (default; the **Enable Lightning Engine to accelerate performance** checkbox is selected by default and sets `spark.dataproc.engine=lightningEngine`) or **Standard** (interactive sessions always run on the premium tier, so Standard affects only batch execution; Standard turns Lightning Engine off, restricts shapes to `standard-4`, `standard-8` or `standard-16` and requires `HDD (standard)` disks; switching from Premium to Standard resets high-memory or GPU shapes to `standard-4` and SSD disks to a `200 GiB` HDD).
- Executor shapes: **General** (default) High memory `highmem-4` (default; 4 vCPUs, 32 GB), `highmem-8` (8 vCPUs, 64 GB), `highmem-16` (16 vCPUs, 128 GB), available only on the Premium tier, or Standard `standard-4` (4 vCPUs, 16 GB), `standard-8` (8 vCPUs, 32 GB), `standard-16` (16 vCPUs, 64 GB); **Accelerated** GPU shapes switch the tier to Premium and the disk tier to `SSD (premium)` (default `375 GiB`): L4 with 4, 8, 12, 16, 24, 48 or 96 vCPUs, or A100 such as `A100 40GB (12 vCPU)` or `A100 80GB (12 vCPU)`.
- Runtime configuration: **Runtime profile name** (required; 4 to 63 characters, only lowercase letters, numbers and hyphens, starting and ending with a lowercase letter or number, can't be changed after creation); **Spark runtime version** (required); **Custom Spark image** (optional; Artifact Registry or Container Registry URI); **Staging bucket** (optional; if empty, managed automatically, shown as `Auto`); **Python package repository** (optional, for example `https://pypi.org/simple`; if empty, the Google-managed PyPI pull-through cache is used).
- Disks: `HDD (standard)` is the default for CPU shapes and required on the Standard tier, `200 GiB` to `1500 GiB` in 100 GiB increments (default `200 GiB`); `SSD (premium)` is available on the Premium tier and required for Accelerated GPU shapes, `375 GiB`, `750 GiB` or `1500 GiB` (default `375 GiB`). By default the driver uses the executor's shape and disk; **Use different configuration for driver** customizes it.
- Autoscaling: **Enabled** by default (`spark.dynamicAllocation.enabled`); **Initial executors** (`spark.dynamicAllocation.initialExecutors`) default `5`, valid `2` to `2000` for runtime `2.3` and earlier or `0` to `2000` for `3.0` and later; **Minimum executors** (`spark.dynamicAllocation.minExecutors`) default `2` for `2.3` and earlier or `0` for `3.0` and later, upper limit `2000`; **Maximum executors** (`spark.dynamicAllocation.maxExecutors`) default `1000`, maximum `2000`.
- Metastore: **Lakehouse runtime catalog** (default; Iceberg REST Endpoint enabled by default), **Dataproc Metastore** (attaches a Hive Metastore instance) or **None**.
- Network and security: **Execute notebooks with** **User Account** (default) or **Service Account** (a service account is then required); **Encryption** Google-owned and Google-managed encryption key (default) or **Cloud KMS key** (CMEK). Session lifecycle: **Max idle time** and **Max session time** are optional, from 10 minutes to 330 hours.
- Runtime differences for the session identity: pre-`3.0` runtimes with service account credentials use the Compute Engine default service account or a user-specified custom service account; `3.0` and later runtimes run with End User Credentials (EUC) by default, and with service account credentials use a user-specified custom service account ("Spark runtime versions `3.0` and later with service account credentials use a user-specified custom service account", https://docs.cloud.google.com/managed-spark/docs/concepts/service-accounts-serverless; "If you select Service Account credentials instead of accepting the default `3.0`+ runtime End User Credentials (EUC)", https://docs.cloud.google.com/managed-spark/docs/concepts/iam-serverless; both retrieved 2026-11-28). The console's **Execute notebooks with** default, **User Account** ("to execute notebooks using end-user credentials"), matches the `3.0`+ default. See [service-accounts-serverless.md](./service-accounts-serverless.md).
- Source inconsistency: for `--service-account` and `serviceAccount` this page says "If not specified, the Compute Engine default service account is used" without a runtime condition, while its console steps make **User Account** (end-user credentials) the default and the service account pages limit the Compute Engine default service account to pre-`3.0` runtimes; the CLI and REST text is kept as the source writes it.
- The selected subnetwork in a runtime profile must have PGA enabled; Shared VPC subnetworks can be selected from a host project.
- The session creation command is in the beta track (`gcloud beta dataproc sessions create spark`).
- Formerly Dataproc Serverless; gcloud group, API and property names keep `dataproc`.
- The source lists Artifact Registry or Container Registry URIs for a custom Spark image. Container Registry is shut down: "Effective March 18, 2025, Container Registry is shut down and writing images to Container Registry is unavailable." "`gcr.io` URLs hosted on Artifact Registry, including Google-owned images with `gcr.io` URLs, are not affected by the shutdown." (https://docs.cloud.google.com/artifact-registry/docs/transition/transition-from-gcr, retrieved 2026-11-19, as recorded in the gcp-devops skill, which covers Artifact Registry and the transition). Push new custom images to Artifact Registry.

## Related

- [spark-connect-client.md](./spark-connect-client.md)
- [spark-properties-serverless.md](./spark-properties-serverless.md)
- [tiers.md](./tiers.md)
- [service-accounts-serverless.md](./service-accounts-serverless.md)
