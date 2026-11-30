---
source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/manage-environments
---

# Manage Environments in Apigee Hybrid

Applies to **Apigee hybrid** v1.17. You manage environments with a combination of the Google Cloud console and the hybrid runtime configuration file: create, edit or delete the environment in the UI, then update `overrides.yaml` on the runtime plane to complete the change. Do not create new environments until the hybrid runtime is installed on your cluster.

## Signature / Usage

Run the `helm` commands on this page from your Helm charts directory (`APIGEE_HELM_CHARTS_HOME`, set when you downloaded the charts; see [install-download-charts.md](./install-download-charts.md)), because the chart paths such as `apigee-env/` are relative to it.

### Create a new environment

Do these in order: create the environment in the Google Cloud console, then provision it in your overrides file. After creating it in the UI there can be a delay of several minutes before the environment is provisioned and before you can provision it in the runtime. The runtime step is the `apigee-env` chart install:

Snippet taken from https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/environment-create

```bash
helm upgrade ENV_RELEASE_NAME apigee-env/ \
  --install \
  --namespace APIGEE_NAMESPACE \
  --atomic \
  --set env=ENV_NAME \
  -f OVERRIDES_FILE
```

### Edit an existing environment

In the UI you can change the display name and the description.

### Delete an existing environment

Do these in order: delete the environment in the Apigee UI (its card shows a "Pending Deletion" label while Apigee deletes it, which can take several minutes), then delete the environment from the runtime's `overrides.yaml` file.

## Options / Props

| Limit | Value |
|---|---|
| Environments per organization | Up to 75 on this page; the Apigee limits page lists 85 for Apigee hybrid (see Notes) |

## Notes

- Applies to Apigee hybrid v1.17. The source lists v1.14 to v1.17 as supported versions and v1.13 and earlier as unsupported.
- The source has no code of its own; the snippet above is borrowed from the `environment-create` page of the same category. The source also shows Console steps (create, edit, delete) that link to the Apigee environment management pages.
- Deleting an environment is destructive: try it in a disposable project first. After deleting it in the UI you must still delete the environment from the runtime's `overrides.yaml` ("Deleting environments" in the source).
- Distance line: the management plane (UI, REST) side of environments is covered by `gcp-apigee`.
- Source inconsistency: this page says "Up to 75" environments per organization, while the Apigee limits page lists "Apigee hybrid: 85" for environments per organization (https://docs.cloud.google.com/apigee/docs/api-platform/reference/limits; `gcp-apigee` covers the limits page). Both values are shown in the table because no other source settles which one applies.
- Source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/manage-environments (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [environment-create.md](./environment-create.md)
- [environments-about.md](./environments-about.md)
