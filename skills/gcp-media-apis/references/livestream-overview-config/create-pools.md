---
source: https://docs.cloud.google.com/livestream/docs/how-to/create-pools
---

# Live Stream API Pools

A pool is a processing unit allocated for each Google Cloud project per region and shared between all channels in a given region. Pools are used to protect input endpoints within a VPC Service Controls perimeter. The default pool for a location is created automatically the first time you create an input endpoint in that location; you can then get and update it.

## Signature / Usage

### Get pool details

Use `projects.locations.pools.get` (https://docs.cloud.google.com/livestream/docs/reference/rest/v1/projects.locations.pools/get). Replace `PROJECT_NUMBER` (the **Project number** field on the IAM Settings page) and `LOCATION` (a supported region in which you already created an input).

```bash
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://livestream.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION/pools/default"
```

Python client library:

```python
import argparse

from google.cloud.video import live_stream_v1
from google.cloud.video.live_stream_v1.services.livestream_service import (
    LivestreamServiceClient,
)


def get_pool(project_id: str, location: str, pool_id: str) -> live_stream_v1.types.Pool:
    """Gets a pool.
    Args:
        project_id: The GCP project ID.
        location: The location of the pool.
        pool_id: The user-defined pool ID."""

    client = LivestreamServiceClient()

    name = f"projects/{project_id}/locations/{location}/pools/{pool_id}"
    response = client.get_pool(name=name)
    print(f"Pool: {response.name}")

    return response
```

### Update a pool

Use `projects.locations.pools.patch` (https://docs.cloud.google.com/livestream/docs/reference/rest/v1/projects.locations.pools/patch). `NETWORK` is the user-defined identifier for the network in the current project to peer with the service. Save the request body:

```bash
cat > request.json << 'EOF'
{
  "networkConfig": {
    "peeredNetwork": "projects/PROJECT_NUMBER/global/networks/NETWORK"
  }
}
EOF
```

Then send the request:

```bash
curl -X PATCH \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://livestream.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION/pools/default?updateMask=networkConfig"
```

Python client library (waits for the long-running operation with `operation.result()`):

```python
import argparse

from google.cloud.video import live_stream_v1
from google.cloud.video.live_stream_v1.services.livestream_service import (
    LivestreamServiceClient,
)
from google.protobuf import field_mask_pb2 as field_mask


def update_pool(
    project_id: str, location: str, pool_id: str, peered_network: str
) -> live_stream_v1.types.Pool:
    """Updates an pool.
    Args:
        project_id: The GCP project ID.
        location: The location of the pool.
        pool_id: The user-defined pool ID.
        peered_network: The updated peer network (e.g.,
        'projects/my-network-project-number/global/networks/my-network-name')."""

    client = LivestreamServiceClient()

    name = f"projects/{project_id}/locations/{location}/pools/{pool_id}"

    pool = live_stream_v1.types.Pool(
        name=name,
        network_config=live_stream_v1.types.Pool.NetworkConfig(
            peered_network=peered_network,
        ),
    )
    update_mask = field_mask.FieldMask(paths=["network_config"])

    operation = client.update_pool(pool=pool, update_mask=update_mask)
    response = operation.result()
    print(f"Updated pool: {response.name}")

    return response
```

## Notes

- The update creates a long-running operation (LRO); see https://docs.cloud.google.com/livestream/docs/how-to/manage-long-running-operations. The Java sample comments that "Update pool can take 20+ minutes" and waits up to 20 minutes, and notes "only 1 pool supported per location" (`default`).
- The source's text for the update section says "To update an input endpoint, use the `projects.locations.pools.patch` method"; the method updates a pool.
- Supported regions for `LOCATION` (the get request uses one in which you have already created an input; the update request uses the location of the default pool): `us-central1`, `us-east1`, `us-east4`, `us-west1`, `us-west2`, `northamerica-northeast1`, `southamerica-east1`, `asia-east1`, `asia-east2`, `asia-south1`, `asia-northeast1`, `asia-southeast1`, `australia-southeast1`, `europe-north1`, `europe-west1`, `europe-west2`, `europe-west3`, `europe-west4` (see https://docs.cloud.google.com/livestream/docs/locations).
- The REST response examples (the pool resource for get, a long-running operation with `"verb": "update"` for patch) are omitted.
- Pools protect input endpoints inside a VPC Service Controls perimeter (https://docs.cloud.google.com/livestream/docs/how-to/vpc/secure-pipeline); VPC Service Controls itself is covered by the `gcp-security` skill.
- The update request uses `updateMask=networkConfig` (REST) or `network_config` (Python field mask). The source also shows PowerShell, C#, Go, Java, Node.js, PHP and Ruby forms.
- Source: https://docs.cloud.google.com/livestream/docs/how-to/create-pools (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [before-you-begin.md](./before-you-begin.md)
- [access-control.md](./access-control.md)
