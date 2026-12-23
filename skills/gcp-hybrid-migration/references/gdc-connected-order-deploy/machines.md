---
source: https://docs.cloud.google.com/distributed-cloud/connected/latest/docs/machines
---

# Distributed Cloud connected machines and hardware lifecycle

How to list and describe Google Distributed Cloud connected machines in a zone, plus the end-to-end lifecycle of the hardware: ordering, delivery and physical installation, and bring-up and configuration. The lifecycle overview page is merged here because it has no code of its own and its verification step uses the machine commands below.

## Signature / Usage

The Google Cloud CLI instructions assume Cloud Shell or another environment with `bash` installed. Listing and describing machines needs the **Edge Container Viewer** role (`roles/edgecontainer.viewer`) in your project.

### List machines in a zone

```bash
gcloud edge-cloud container machines list \
    --project=PROJECT_ID \
    --location=REGION
```

Replace `PROJECT_ID` with the target project ID and `REGION` with the Google Cloud region in which the zone has been created. In the API, make a `GET` request to `projects.locations.machines.list`:

Adapted (not in the official docs): the request path adds the `projects/` segment and the `/machines` collection of the method's path.

```text
GET /v1/projects/PROJECT_ID/locations/REGION/machines?filter=FILTER&pageSize=PAGE_SIZE&orderBy=SORT_BY&pageToken=PAGE_TOKEN
```

| Placeholder | Description |
|---|---|
| `FILTER` | An expression that constrains the returned results to specific values |
| `PAGE_SIZE` | The number of results to return per page |
| `SORT_BY` | Comma-delimited field names for sorting; ascending by default, prefix a field with `~` for descending |
| `PAGE_TOKEN` | The `nextPageToken` from the last list response, to receive the next page |

### Get information about a machine

```bash
gcloud edge-cloud container machines describe MACHINE_ID \
    --location=REGION \
    --project=PROJECT_ID
```

`MACHINE_ID` is the ID of the target machine resource. In the API, make a `GET` request to `projects.locations.machines.get` (`MACHINE_NAME` is the name of the target machine resource):

Adapted (not in the official docs): the request path adds the `projects/` segment of the method's path.

```text
GET /v1/projects/PROJECT_ID/locations/REGION/machines/MACHINE_NAME
```

## Options / Props

### Hardware lifecycle phases

| Phase | Steps | Order state |
|---|---|---|
| Ordering | Plan your configuration (space, power, cooling, certified hardware, IP address blocks that cannot be changed after deployment); validate connectivity with the network connectivity validation tool (DNS, NTP, firewalls, bandwidth); place the order in the Google Cloud console or with the GDC Hardware Management API; order review and contract | `ACCEPTED` after the order is accepted |
| Delivery and physical installation | Your Google-certified SI builds and preconfigures the machines; the hardware is shipped; a field technician mounts it, connects power and the top-of-rack switches with your network administrator, and activates it; machines boot and establish a secure VPN connection to Google Cloud | `BUILDING`, `SHIPPING`, `INSTALLING`, then `COMPLETED` after verification |
| Bring-up and configuration | Set up the project (enable APIs such as `edgecontainer.googleapis.com`, `edgenetwork.googleapis.com`, `gkehub.googleapis.com`; create service accounts for functions such as image pulling and external secrets); create a cluster with `gcloud edge-cloud container clusters create` (can take an hour or more); configure networking; configure access; configure storage | The platform is then ready for containers and virtual machines |

### Summary of responsibilities

| Action | Primary responsibility | Collaborators |
|---|---|---|
| Planning and ordering | Customer network administrator | Google sales and engineering |
| Hardware provisioning | Google-certified systems integrator | None |
| Delivery and physical installation | Field technician | Customer network administrator and site contact |
| Google Cloud project configuration | Customer cluster administrator | None |
| Cluster creation and bring-up | Customer cluster administrator | None |
| Workload deployment | Customer application owner | Customer cluster administrator |

## Notes

- Verify the installation: machines should be registered and visible in the **Edge Zones** menu in the Google Cloud console, or use `gcloud edge-cloud container machines list` (above) to check their status.
- Ensure upstream BGP sessions and firewalls are configured before the technician starts activation, or the process will fail to complete.
- Distributed Cloud connected restricts direct access to the pod network. To communicate with your local network, attach workloads, especially virtual machines, to L2 VLAN subnetworks created in the zone network configuration.
- Access: Google recommends Connect gateway as the primary cluster access method (it uses IAM); local credentials can be configured for local administration. Configure Kubernetes RBAC to grant access to other administrators or developers.
- Storage: to enable persistent storage, configure Distributed Cloud connected storage (Symcloud Storage is integrated since release 1.14; see [storage.md](../gdc-connected-vms-storage/storage.md)); Google manages the storage operator and pools. Warning: "Do not manually upgrade or modify the Google-managed operator for Symcloud Storage. Doing so renders Symcloud Storage inoperable."
- The `edge-cloud container machines` commands carry no deprecation note in the gcloud 593.0.0 machine-generated pages. For legacy rack hardware (end of sale), see the note on [order.md](./order.md).
- Corrected from the official docs: the source writes the request paths as `GET /v1/PROJECT_ID/locations/REGION?filter=...` (list, also without the `/machines` collection) and `GET /v1/PROJECT_ID/locations/REGION/machines/MACHINE_NAME` (get). In the `edgecontainer` v1 client generated into Google Cloud CLI 593.0.0 (`generated_clients/apis/edgecontainer/v1/edgecontainer_v1_client.py`) the paths are `v1/projects/{projectsId}/locations/{locationsId}/machines` (list, query parameters `filter`, `orderBy`, `pageSize`, `pageToken`) and `v1/projects/{projectsId}/locations/{locationsId}/machines/{machinesId}` (get); the requests above follow them (the same correction is on [nodepools.md](./nodepools.md) and [zones.md](./zones.md)).
- The source also shows the Console steps (**Edge Zones** page, then click the zone and the machine).
- Clusters, networks and subnetworks of Distributed Cloud connected are covered by `gcp-networking`, including the `gcloud edge-cloud container clusters create` reference; GKE and fleet by `gcp-gke`.
- Source: https://docs.cloud.google.com/distributed-cloud/connected/latest/docs/machines (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/distributed-cloud/connected/latest/docs/lifecycle-overview (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [order.md](./order.md)
- [zones.md](./zones.md)
- [nodepools.md](./nodepools.md)
- [deploy.md](./deploy.md)
