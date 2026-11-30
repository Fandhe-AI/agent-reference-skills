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

Deleting the instance does not by itself remove everything you created for it. A persistent disk is deleted with the instance only when its auto-delete setting is on (or when you pass `--delete-disks`), and a reserved static IP address stays in the project until you release it. Check for what remains and delete it:

Adapted (not in the official docs): list the disks and the reserved IP addresses left in the project; the source does not show this step.

```bash
gcloud compute disks list
gcloud compute addresses list
```

Adapted (not in the official docs): delete a remaining disk and release a remaining static IP address; the source does not show this step. Use `--global` instead of `--region` for a global address.

```bash
gcloud compute disks delete DISK_NAME --zone=ZONE
gcloud compute addresses delete ADDRESS_NAME --region=REGION
```

### Delete a GKE cluster

```bash
gcloud container clusters delete [NAME] --zone [ZONE]
```

Replace `[NAME]` with the name of your cluster and `[ZONE]` with the compute zone that the cluster is in.

Cluster deletion does not remove everything either: persistent disk volumes are retained, and GKE only attempts to delete load balancer resources. Delete `type: LoadBalancer` Services (such as the ESP Service) before you delete the cluster, and afterwards check for remaining disks and static IP addresses with the commands in the Compute Engine section above.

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
| Compute Engine | `gcloud compute instances delete`. The instance shuts down and is removed from the list. Attached persistent disks are deleted only if their auto-delete setting is on (or with `--delete-disks`); a reserved static IP address is not released. |
| GKE | `gcloud container clusters delete`. Persistent disk volumes are retained; GKE attempts to delete load balancer resources, but some may remain (delete `type: LoadBalancer` Services first). |

## Notes

- Corrected from the official docs: the source writes `gcloud compute instances delete [INSTANCE_NAME] --zone = [ZONE]`.
- Adapted from the official docs: the GKE retention behaviour is from the GKE page "Delete a cluster" (https://docs.cloud.google.com/kubernetes-engine/docs/how-to/deleting-a-cluster, retrieved 2026-11-16, as summarized in the `gcp-gke` skill), which lists "Persistent disk volumes | Retained" and says of load balancer resources "GKE attempts to delete them; for clusters with hundreds of Services or more, some may remain", and recommends deleting `type: LoadBalancer` Services before deleting the cluster.
- Corrected from the official docs: the source says that with `gcloud compute instances delete` "all resources attached to the instance are released, such as persistent disks and any static IP addresses". The help for `gcloud compute instances delete` (gcloud 593.0.0) describes `--delete-disks` and `--keep-disks` as acting "regardless of the disks' auto-delete configuration", so without them each disk follows its auto-delete setting; the help for `gcloud compute addresses create` says a reserved address "will be associated with the project until it is released using 'gcloud compute addresses delete'"; and the IP addresses page (https://docs.cloud.google.com/vpc/docs/ip-addresses, retrieved 2026-11-17) says "A static address stays assigned to your project until you release it." The Compute Engine disks page (https://docs.cloud.google.com/compute/docs/disks, retrieved 2026-11-17, as summarized in the `gcp-compute` skill) says disks are "Billed for provisioned capacity from creation until deletion" and that charges continue for "unattached durable volumes". See `gcp-compute` and `gcp-networking`.
- Irreversible with a window: "Running `gcloud endpoints services delete` doesn't immediately delete the managed service. Service Management disables the managed service for 30 days, which allows you time to restore it if you need to. After 30 days, Service Management permanently deletes the managed service."
- Deleting the managed service removes the data from the **Endpoints Services** page and the **Produced API** log in the Logs Explorer. Deleting a project deletes everything in it. Try these steps in a disposable project first.
- If you encounter issues with Google Cloud project deletion, see the project deletion troubleshooting page of Resource Manager.
- Help for `gcloud endpoints services delete` (gcloud 593.0.0) also offers `--async`.
- Distance line: Compute Engine, GKE and project deletion are covered by `gcp-compute`, `gcp-gke` and `gcp-foundation`.
- Source: https://docs.cloud.google.com/endpoints/docs/openapi/deleting-an-api-and-instances (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [restore-managed-service.md](./restore-managed-service.md)
