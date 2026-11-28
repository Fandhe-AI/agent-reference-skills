---
source: https://docs.cloud.google.com/livestream/docs/how-to/vpc/configure-private-pool
---

# Configure a private pool

The Live Stream API manages ingestion, transcoding and multiplexing internally using pools. A pool is a processing unit allocated for each Google Cloud project per region and shared between all channels in that region. By default an `Input` gets an endpoint URI with a public IP address, so input streams traverse the public internet. With private services access, an internal IP address from your VPC network is reserved as the input endpoint (improved security and performance). You can pair it with Cloud Interconnect or Cloud VPN for an end-to-end private connection from on-premises.

## Signature / Usage

Replace `PROJECT_NUMBER` (your Google Cloud project number), `LOCATION` (a supported region in which you have already created an input) and `NETWORK` (the user-defined identifier for the network in the current project to peer with the service).

### 1. Check that the default pool exists

The default pool for a location is created when you create the first `Input` resource.

```bash
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://livestream.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION/pools/default"
```

### 2. Update the pool with the peered network

Request body:

```bash
cat > request.json << 'EOF'
{
  "networkConfig": {
    "peeredNetwork": "projects/PROJECT_NUMBER/global/networks/NETWORK"
  }
}
EOF
```

```bash
curl -X PATCH \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://livestream.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION/pools/default?updateMask=networkConfig"
```

The request returns a long-running operation; copy the returned `OPERATION_ID`.

### 3. Check that the update completed

Repeat until the response contains `"done: true"` (updating the pool might take up to 30 minutes).

```bash
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://livestream.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION/operations/OPERATION_ID"
```

### Switch back to the public pool

Provide an empty string as the peered network name:

```bash
cat > request.json << 'EOF'
{
  "networkConfig": {
    "peeredNetwork": ""
  }
}
EOF
```

```bash
curl -X PATCH \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://livestream.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION/pools/default?updateMask=networkConfig"
```

## Options / Props

### Prerequisites

| Requirement | Detail |
|-------------|--------|
| VPC network | An existing VPC network that you can use to connect to the service producer's network; VM instances must use this VPC network to connect to services over a private connection |
| Private services access | Configured on the VPC network (see [configure-private-services-access.md](./configure-private-services-access.md)) |
| Channels | All channels in the region must be stopped, otherwise the Live Stream API rejects the request to update the pool's peered network |
| Channels during update | All channels in the region cannot be started while the pool is being updated |

## Notes

- After the update, all URIs for existing and future input endpoints in the region are internal IP addresses reserved from the VPC network provided. List the input endpoints (https://docs.cloud.google.com/livestream/docs/how-to/create-input-endpoints#list_input_endpoints) to see the updated URIs.
- After an update, starting the first channel in a region takes longer than usual.
- The update requires all channels in the region to be stopped and changes the URIs of all input endpoints in the region; try it in a disposable project first.
- The pool update request returns an LRO; repeat the `operations.get` request until the response contains `"done: true"` (up to 30 minutes).
- The source also shows PowerShell variants and example responses (which contain unquoted placeholders and, for the completed operation, a truncated JSON example); they are omitted.
- Live Stream has no local Discovery document; `Pool` / `networkConfig` fields are copied from the twin only.
- Source: https://docs.cloud.google.com/livestream/docs/how-to/vpc/configure-private-pool (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [configure-private-services-access.md](./configure-private-services-access.md)
- [preview-input-streams.md](./preview-input-streams.md)
