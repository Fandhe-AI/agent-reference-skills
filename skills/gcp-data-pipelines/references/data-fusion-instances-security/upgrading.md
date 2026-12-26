---
source: https://docs.cloud.google.com/data-fusion/docs/how-to/upgrading
---

# Upgrade Cloud Data Fusion instances and batch pipelines

Upgrade instances and batch pipelines to the latest platform and plugin versions. Before you upgrade, stop all running pipelines, suspend all pipeline schedules and disable all upstream triggers, such as Managed Service for Apache Airflow triggers; upgrading an instance with running pipelines can have unpredictable results and affect instance availability. Plan a scheduled downtime: the process takes up to an hour.

## Signature / Usage

### RBAC on upgrade (6.11.2 or later)

Upgrading to version 6.11.2 or later enables role-based access control (RBAC), even if it was disabled before, and you can't disable it afterward. After the upgrade, principals can perform only the actions allowed by their RBAC roles and permissions, so grant the required roles **before** upgrading. If RBAC is disabled on the instance before the upgrade, the instance doesn't appear on the **Permissions** page in the Google Cloud console; grant the roles with the Google Cloud CLI or the REST API. See https://docs.cloud.google.com/data-fusion/docs/how-to/create-role-based-access-control for the grant commands.

### Upgrade an instance (gcloud)

```bash
gcloud beta data-fusion instances update INSTANCE_ID \
  --project=PROJECT_ID \
  --location=LOCATION_NAME \
  --version=AVAILABLE_INSTANCE_VERSION
```

Optionally add `--enable_stackdriver_logging`, `--enable_stackdriver_monitoring` and `--labels`, and pass CDAP properties such as `enable.unrecoverable.reset` with `--options`. Then verify: **View instance** > **System Admin**; the new version number appears at the top of the page. The console path is **Upgrade** on the **Instance details** page.

### Upgrade batch pipelines

Set the CDAP environment variables, then (recommended) back up all pipelines. Print the export URL and open it in a browser to download a zip file (pipelines are organized by namespace), or use Source Control Management (SCM, version 6.9 and later; GitHub integration).

Adapted (not in the official docs): the variable is quoted (see Notes).

```bash
echo "${CDAP_ENDPOINT}/v3/export/apps"
```

Save the list of pipelines to upgrade:

```bash
export PIPELINE_LIST=PATH/pipeline_upgrade.json
```

Replace `PATH` with the path to the file. List all pipelines of an instance and namespace (stored in `$PIPELINE_LIST` in JSON format); replace `NAMESPACE_ID` with the namespace where the upgrade happens:

Adapted (not in the official docs): the URL and the output file are quoted (see Notes).

```bash
curl -H "Authorization: Bearer $(gcloud auth print-access-token)" -H "Content-Type: application/json" "${CDAP_ENDPOINT}/v3/namespaces/NAMESPACE_ID/apps" -o "${PIPELINE_LIST}"
```

Edit the JSON list to remove pipelines that don't need upgrades, then upgrade the pipelines listed in `pipeline_upgrade.json` (the command displays upgraded pipelines with their upgrade status; `NAMESPACE_ID` is the namespace of the pipelines being upgraded):

Adapted (not in the official docs): the URL and the `--data` file reference are quoted (see Notes).

```bash
curl -N -H "Authorization: Bearer $(gcloud auth print-access-token)" -H "Content-Type: application/json" "${CDAP_ENDPOINT}/v3/namespaces/NAMESPACE_ID/upgrade" --data "@${PIPELINE_LIST}"
```

### Upgrade real-time pipelines

Not supported, except pipelines created in version 6.8.0 with a Kafka real-time source. Otherwise: stop and export the pipelines, upgrade the instance, then import the pipelines into the upgraded instance.

### Grant roles for upgraded instances

After the upgrade completes, grant the Cloud Data Fusion Runner role (`roles/datafusion.runner`) and the Cloud Storage Admin role (`roles/storage.admin`) to the Managed Service for Apache Spark service account in your project, to prevent pipelines from getting stuck when you run them in the new version. Do this after an upgrade from the console, from gcloud and after upgrading batch pipelines.

## Notes

- You cannot change the instance edition, even through an upgrade.
- Don't trigger an upgrade with Terraform: it deletes and recreates the instance instead of upgrading in place, losing existing data.
- Cloud Data Fusion doesn't restart pipelines that stop as a result of the upgrade.
- Upgrading from versions prior to 6.11.0 means greater downtime, especially for instances handling a lot of data.
- Replication can be enabled in versions 6.3.0 or later; from 6.2.3 upgrade to 6.3.0, then to the latest version, before enabling Replication.
- Cloud Data Fusion 6.11.2 (generally available 2026-12-23) fixes critical security vulnerabilities. Before upgrading to it, stop all running pipelines, suspend schedules and disable upstream triggers: pipelines left running during the upgrade can remain stuck in the `RUNNING` state and leave Managed Service for Apache Spark clusters running.
- Breaking changes in 6.11.2: RBAC is mandatory on Basic, Developer and Enterprise instances; an approved Java class allowlist applies to JEXL expressions in Wrangler (Wrangler Studio and newly created pipelines enforce it immediately after the instance upgrade, existing deployed pipelines not until you upgrade them individually; custom classes, methods and properties can be added); support for the Amazon EMR and Remote Hadoop provisioners is removed (migrate to the Managed Service for Apache Spark provisioner or existing clusters); support for deploying custom dataset modules is removed; custom Managed Service for Apache Spark images and existing customer-managed clusters on version 2.0 and earlier (including 1.5) remain unsupported, as since 6.11.1.
- Also in 6.11.2: namespace service accounts and the Wrangler JEXL allowlist are supported in all editions.
- Try the upgrade on a disposable instance first; the source warns that upgrading an instance with running pipelines can have unpredictable results and affect instance availability.
- `gcloud beta data-fusion` is available only in the beta track. The flags `--enable_stackdriver_logging`, `--enable_stackdriver_monitoring`, `--labels`, `--options` and `--version` are written with these names in the gcloud 593.0.0 help for `gcloud beta data-fusion instances update`, which also has `--patch_revision=PATCH_REVISION` for patch revisions.
- `roles/storage.admin` grants full control of objects and buckets (IAM role description); the source presents it as a required grant after the upgrade.
- Managed Service for Apache Spark is the name used in the source for what was formerly called Dataproc; Managed Service for Apache Airflow was formerly Cloud Composer.
- The source also shows Console steps.
- Source: https://docs.cloud.google.com/data-fusion/docs/how-to/upgrading (retrieved 2026-12-26; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/data-fusion/docs/release-notes (6.11.2, 2026-12-23; retrieved 2026-12-26)
- Adapted from the official docs: the source writes `echo $CDAP_ENDPOINT/v3/export/apps`, `${CDAP_ENDPOINT}/v3/namespaces/NAMESPACE_ID/apps -o $PIPELINE_LIST` and `${CDAP_ENDPOINT}/v3/namespaces/NAMESPACE_ID/upgrade --data @$PIPELINE_LIST` without quotes; the URLs, `"${PIPELINE_LIST}"` and `"@${PIPELINE_LIST}"` are quoted so that a path with spaces or glob characters stays one argument.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/data-fusion/instances/update (gcloud 593.0.0 help)

## Related

- [versioning.md](./versioning.md)
- [version-support-policy.md](./version-support-policy.md)
- [granting-service-account-permission.md](./granting-service-account-permission.md)
