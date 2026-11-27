---
source: https://docs.cloud.google.com/managed-spark/docs/guides/manage-cluster
---

# Update and delete a cluster

Update an existing cluster (workers, labels, graceful decommissioning) with `clusters.patch`, `gcloud dataproc clusters update` or the console, and delete a cluster permanently.

## Signature / Usage

### Delete a cluster (gcloud)

```bash
gcloud dataproc clusters delete cluster-name \
    --region=region
```

Delete via REST with the `clusters.delete` API; the console has a Delete button on the Clusters page.

## Notes

- Update with a `clusters.patch` request, `gcloud dataproc clusters update` or the Configuration tab of the Cluster details page. Updatable parameters: the number of standard worker nodes (see the scaling clusters page), the number of secondary worker nodes (see the secondary workers page), whether to use graceful decommissioning to control shutting down a worker after its jobs are completed, and adding or deleting cluster labels.
- `ERROR_DUE_TO_UPDATE`: a failed update puts the cluster in a fail-safe state to avoid data loss. Jobs can still be submitted and the cluster can be deleted, but further updates are not permitted. Recommendation: recreate the cluster by exporting its configuration to create a new cluster, then delete the failed one; if recreation fails, contact Cloud Customer Care to restore it to `RUNNING`. A cluster can enter this state if you update its resources through Compute Engine API operations; use the service's update operations instead.
- Deletion is permanent: once deleted, clusters cannot be restored (new clusters can be created quickly). Try deletes in a disposable project first.
- Naming: formerly Dataproc.
- Source: https://docs.cloud.google.com/managed-spark/docs/guides/manage-cluster (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [create-cluster.md](./create-cluster.md)
- [scheduled-deletion.md](./scheduled-deletion.md)
- [start-stop.md](./start-stop.md)
