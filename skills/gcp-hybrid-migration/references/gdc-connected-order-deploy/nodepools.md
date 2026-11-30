---
source: https://docs.cloud.google.com/distributed-cloud/connected/latest/docs/nodepools
---

# Distributed Cloud connected node pools

How to create, list, describe, modify and delete node pools in a Google Distributed Cloud connected zone. Node pools are created and populated automatically when you create a cluster; you can configure additional node pools afterwards.

## Signature / Usage

The Google Cloud CLI instructions assume Cloud Shell or another environment with `bash` installed.

### Create a node pool

Requires the **Edge Container Admin** role (`roles/edgecontainer.admin`) and the **Edge Container Machine User** role (`roles/edgecontainer.machineUser`); you also need the machine user role on the project containing the machines if it differs from the project in which you create the node pool. In the Google Cloud console you can only create a node pool when you create a cluster; a standalone node pool needs the Google Cloud CLI or the Distributed Cloud Edge Container API.

```bash
gcloud edge-cloud container clusters node-pools create POOL_NAME \
    --project=PROJECT_ID \
    --location=REGION \
    --cluster=CLUSTER_NAME \
    --node-location=ZONE_NAME \
    --node-count=NODE_COUNT \
    --node-labels=NODE_LABELS \
    --machine-filter=MACHINE_FILTER \
    --local-disk-kms-key=POOL_KMS_KEY \
    --node-storage-schema=WORKER_NODE_STORAGE_SCHEMA
```

In the API, make a `POST` request to `projects.locations.clusters.nodePools.create`.

Adapted (not in the official docs): the placeholders in the request body are quoted so the body is valid JSON, the trailing comma after `LABELS` is removed and `LABELS` is written as a key-value object; the node labels are sent as a key-value object in `nodeConfig.labels` instead of the string field `nodeLabels`; the request path adds the `projects/` and `/nodePools` segments of the method's path.

```text
POST /v1/projects/PROJECT_ID/locations/REGION/clusters/CLUSTER_NAME/nodePools?nodePoolId=NODEPOOL_ID&requestId=REQUEST_ID
{
 "name": "POOL_NAME",
 "labels": { "LABEL_KEY": "LABEL_VALUE" },
 "nodeLocation": "ZONE_NAME",
 "nodeCount": NODE_COUNT,
 "nodeConfig": {
   "labels": { "NODE_LABEL_KEY": "NODE_LABEL_VALUE" }
  },
 "machineFilter": "MACHINE_FILTER",
 "localDiskEncryption": {
   "kmsKey": "POOL_KMS_KEY"
  }
}
```

### List node pools

Requires the **Edge Container Viewer** role (`roles/edgecontainer.viewer`).

```bash
gcloud edge-cloud container clusters node-pools list \
    --project=PROJECT_ID \
    --location=REGION \
    --cluster=CLUSTER_NAME
```

API: `GET` request to `projects.locations.clusters.nodePools.list`:

Adapted (not in the official docs): the request path adds the `projects/` segment of the method's path.

```text
GET /v1/projects/PROJECT_ID/locations/REGION/clusters/CLUSTER_NAME/nodePools?filter=FILTER&pageSize=PAGE_SIZE&orderBy=SORT_BY&pageToken=PAGE_TOKEN
```

### Get information about a node pool

Requires the **Edge Container Viewer** role.

```bash
gcloud edge-cloud container clusters node-pools describe POOL_NAME \
    --project=PROJECT_ID \
    --location=REGION \
    --cluster=CLUSTER_NAME
```

API: `GET` request to `projects.locations.clusters.nodePools.get`:

Adapted (not in the official docs): the request path adds the `projects/` segment of the method's path.

```text
GET /v1/projects/PROJECT_ID/locations/REGION/clusters/CLUSTER_NAME/nodePools/POOL_NAME
```

### Modify a node pool

Requires the **Edge Container Admin** role.

```bash
gcloud edge-cloud container clusters node-pools update POOL_NAME \
    --project=PROJECT_ID \
    --location=REGION \
    --cluster=CLUSTER_NAME \
    --node-count=NODE_COUNT \
    --machine-filter=MACHINE_FILTER \
    --local-disk-kms-key=POOL_KMS_KEY
```

To revert a node pool to a Google-owned and Google-managed encryption key, use the `--use-google-managed-key` flag. API: `PATCH` request to `projects.locations.clusters.nodePools.patch` on `/v1/projects/PROJECT_ID/locations/REGION/clusters/CLUSTER_NAME/nodePools/POOL_NAME` (query parameters `updateMask` and `requestId`; same body shape as create, with `kmsKey` as `KMS_KEY`).

### Delete a node pool

Requires the **Edge Container Admin** role.

```bash
gcloud edge-cloud container clusters node-pools delete POOL_NAME \
    --project=PROJECT_ID \
    --location=REGION \
    --cluster=CLUSTER_NAME
```

API: `DELETE` request to `projects.locations.clusters.nodePools.delete`:

Adapted (not in the official docs): the request path adds the `projects/` segment of the method's path.

```text
DELETE /v1/projects/PROJECT_ID/locations/REGION/clusters/CLUSTER_NAME/nodePools/POOL_NAME?requestId=REQUEST_ID
```

## Options / Props

### Placeholders

| Name | Description |
|---|---|
| `POOL_NAME` | Descriptive name that uniquely identifies the node pool; RFC 1213-compliant, only lowercase alphanumeric characters and hyphens (`-`), beginning and ending with an alphanumeric character |
| `REGION` | Google Cloud region in which the target cluster for this node pool is hosted |
| `ZONE_NAME` | The target Distributed Cloud connected zone; must be in the region specified in `REGION` |
| `NODE_COUNT` | Number of nodes in the node pool |
| `NODE_LABELS` (CLI) | Comma-delimited list of key-value pairs that are labels for the individual nodes (`KEY=VALUE,...` for `--node-labels`) |
| `NODE_LABEL_KEY`, `NODE_LABEL_VALUE` (API) | Key and value of a Kubernetes node label in the `nodeConfig.labels` object; add one entry per label |
| `MACHINE_FILTER` (optional) | Filtering criteria (https://google.aip.dev/160) for machine selection; only matching machines may join the pool. For multi-rack clusters, selects the racks whose nodes make up the pool. If omitted in the API create request, all available nodes in the zone are added |
| `POOL_KMS_KEY` (optional) | Full path of the Cloud KMS key, for example `projects/myProject/locations/KMS_LOCATION/keyRings/myKeyRing/cryptoKeys/myGDCE-Key`, where `KMS_LOCATION` is the Cloud KMS location of the key ring; applies only if Distributed Cloud connected is integrated with Cloud KMS for CMEK of local storage |
| `WORKER_NODE_STORAGE_SCHEMA` (optional) | Local storage schema for the worker nodes in the pool |
| `NODEPOOL_ID` (API) | Unique programmatic ID of the node pool resource |
| `REQUEST_ID` (API) | Unique programmatic ID of the request |
| `LABELS` (API) | Labels to apply to the node pool resource |

## Notes

- Deleting a node pool is destructive: try it in a disposable project first. Distributed Cloud connected hardware cannot be added or removed from a zone once deployed (see [requirements.md](./requirements.md)).
- The `node-pools` commands carry no deprecation note in the gcloud 593.0.0 machine-generated pages; the gcloud help lists `--node-count` and `--node-location` as required for `create`, and `--use-google-managed-key` for `update`.
- Corrected from the official docs: the request body shown for create and patch was `"name": POOL_NAME,` with unquoted placeholders and `"labels": { LABELS,\n  },` (invalid JSON, trailing comma); the create body here quotes the placeholders and uses a key-value object for `labels`.
- Corrected from the official docs: the `POOL_KMS_KEY` example was `/projects/myProject/locations/us-west1-a/keyRings/myKeyRing/cryptoKeys/myGDCE-Key`; the Cloud KMS API defines a CryptoKey name without a leading slash (`^projects/[^/]+/locations/[^/]+/keyRings/[^/]+/cryptoKeys/[^/]+$`), so the leading slash is removed, as `gcp-networking` (Distributed Cloud connected clusters) does. The location segment `us-west1-a` is a Compute Engine zone, not a Cloud KMS location, so it is replaced with the placeholder `KMS_LOCATION` (the Cloud KMS location of the key ring).
- Corrected from the official docs: every request path on the source page starts `/v1/PROJECT_ID/locations/...` without `projects/`, and the create and patch requests are `POST|PATCH /v1/PROJECT_ID/locations/REGION/clusters/CLUSTER_NAME?nodePoolId=NODEPOOL_ID&requestId=REQUEST_ID` (no `/nodePools` segment; patch has no `nodePoolId`). In the `edgecontainer` v1 client generated into Google Cloud CLI 593.0.0 (`generated_clients/apis/edgecontainer/v1/edgecontainer_v1_client.py`) the paths are `v1/projects/{projectsId}/locations/{locationsId}/clusters/{clustersId}/nodePools` (create with `nodePoolId` and `requestId`, list with `filter`, `orderBy`, `pageSize`, `pageToken`) and `.../nodePools/{nodePoolsId}` (get; delete with `requestId`; patch with `requestId` and `updateMask`); the requests above follow them (see also [machines.md](./machines.md) and [zones.md](./zones.md)).
- Corrected from the official docs: the source's request body has `"nodeLabels": NODE_LABELS,` and describes `NODE_LABELS` as a comma-delimited list of key-value pairs. In the `edgecontainer` v1 messages generated into Google Cloud CLI 593.0.0 (`edgecontainer_v1_messages.py`), `NodePool` has no `nodeLabels` field; the Kubernetes node labels are `NodePool.nodeConfig.labels` (`NodeConfig.LabelsValue`, a map of string keys to string values), and the CLI's `node-pools create` sets `--node-labels` into `nodePool.nodeConfig.labels`. The body above uses that object.
- The source also shows the PATCH request body, omitted here. The Console cannot create a standalone node pool.
- Local storage schemas and CMEK integration are described on pages outside this category (Symcloud Storage, security). Clusters, networks and subnetworks are covered by `gcp-networking`; GKE and fleet by `gcp-gke`; KMS and CMEK by `gcp-security`.
- Source: https://docs.cloud.google.com/distributed-cloud/connected/latest/docs/nodepools (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [zones.md](./zones.md)
- [machines.md](./machines.md)
- [deploy.md](./deploy.md)
