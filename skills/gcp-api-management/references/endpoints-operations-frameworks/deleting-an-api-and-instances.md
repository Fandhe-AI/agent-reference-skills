---
source: https://docs.cloud.google.com/endpoints/docs/openapi/deleting-an-api-and-instances
---

# Deleting an Endpoints API and its instances

To delete an API that uses Cloud Endpoints you delete the instance that ESP and your API backend run on, and the managed service that Service Management created for your API when you deployed the OpenAPI document with `gcloud endpoints services deploy`. The easiest way to do both is to delete the Google Cloud project that your API is in.

## Signature / Usage

### Delete a Compute Engine instance

Adapted (not in the official docs): removed the spaces around `=` in `--zone = [ZONE]` so gcloud reads the flag value.

```bash
gcloud compute instances delete [INSTANCE_NAME] --zone=[ZONE]
```

### Delete a GKE cluster

```bash
gcloud container clusters delete [NAME] --zone [ZONE]
```

Replace `[NAME]` with the name of your cluster and `[ZONE]` with the compute zone that the cluster is in.

### Delete the managed service

```bash
gcloud auth login
```

```bash
gcloud projects list
```

```bash
gcloud config set project [YOUR_PROJECT_ID]
```

```bash
gcloud endpoints services list
```

```bash
gcloud endpoints services delete SERVICE_NAME
```

## Options / Props

| Platform | How to delete the instance |
|---|---|
| App Engine flexible | Disable the application on the **App Engine Settings** page in the Google Cloud console, or delete the Google Cloud project. |
| Compute Engine | `gcloud compute instances delete`. The instance shuts down and is removed from the list, and attached resources such as persistent disks and any static IP addresses are released. |
| GKE | `gcloud container clusters delete`. |

## Notes

- Corrected from the official docs: the source writes `gcloud compute instances delete [INSTANCE_NAME] --zone = [ZONE]`.
- Irreversible with a window: "Running `gcloud endpoints services delete` doesn't immediately delete the managed service. Service Management disables the managed service for 30 days, which allows you time to restore it if you need to. After 30 days, Service Management permanently deletes the managed service."
- Deleting the managed service removes the data from the **Endpoints Services** page and the **Produced API** log in the Logs Explorer. Deleting a project deletes everything in it. Try these steps in a disposable project first.
- If you encounter issues with Google Cloud project deletion, see the project deletion troubleshooting page of Resource Manager.
- Help for `gcloud endpoints services delete` (gcloud 593.0.0) also offers `--async`.
- Distance line: Compute Engine, GKE and project deletion are covered by `gcp-compute`, `gcp-gke` and `gcp-foundation`.
- Source: https://docs.cloud.google.com/endpoints/docs/openapi/deleting-an-api-and-instances (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [restore-managed-service.md](./restore-managed-service.md)
