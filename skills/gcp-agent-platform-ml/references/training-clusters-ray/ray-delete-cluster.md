---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/delete-cluster
---

# Delete a Ray cluster

Delete a Ray cluster on Gemini Enterprise Agent Platform when you finish developing, to avoid unnecessary billing. Use the console or the SDK.

## Signature / Usage

From the Python environment where you connected to the cluster:

```python
# Shut down the Ray on Agent Platform if currently connected
ray.shutdown()

# Delete cluster
vertex_ray.delete_ray_cluster(CLUSTER_RESOURCE_NAME)
```

## Notes

- `CLUSTER_RESOURCE_NAME` is `'projects/{}/locations/{}/persistentResources/{}'.format(PROJECT_ID, LOCATION, CLUSTER_NAME)`.
- Previously Ray on Vertex AI. You can't reuse the cluster name for up to two hours after deleting the cluster.
- Deleting a cluster is destructive; try the flow in a disposable project first. Per the create-cluster page's lifecycle table, clusters are billed in the `RUNNING` and `UPDATING` states and not in `STOPPING`.
- The source also shows the Console steps (select the cluster on the Ray on Agent Platform page, click **Delete**).
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/delete-cluster (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [ray-create-cluster.md](./ray-create-cluster.md)
- [ray-view-logs.md](./ray-view-logs.md)
