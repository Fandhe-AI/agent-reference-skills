---
source: https://docs.cloud.google.com/distributed-cloud/connected/latest/docs/zones
---

# Distributed Cloud connected zones and availability

How to list zones, initialize the network configuration of a zone and get information about a zone in Google Distributed Cloud connected, plus the high availability guidance (maintenance windows, software updates, survivability mode, hardware repair). The availability page is merged here because it has no code of its own and is about running zones. Distributed Cloud connected zone resources are referred to as locations in the Distributed Cloud Edge Container API.

## Signature / Usage

The Google Cloud CLI instructions assume Cloud Shell or another environment with `bash` installed.

### List zones

Requires the **Edge Container Viewer** role (`roles/edgecontainer.viewer`).

```bash
gcloud edge-cloud container zones list \
    --project=PROJECT_ID
```

Replace `PROJECT_ID` with the target project ID. In the API, make a `GET` request to `projects.locations.list` (`FILTER`, `PAGE_SIZE` and `PAGE_TOKEN` as on [machines.md](./machines.md)):

Adapted (not in the official docs): the request path adds the `projects/` segment of the method's path, and `orderBy=SORT_BY` is removed because this method has no `orderBy` parameter.

```text
GET /v1/projects/PROJECT_ID/locations?filter=FILTER&pageSize=PAGE_SIZE&pageToken=PAGE_TOKEN
```

### Initialize the network configuration of a zone

Run this immediately after the hardware is installed and provisioned on your premises; it gives the deployment basic uplink connectivity to your local network. It is a run-once procedure: subsequent runs do not alter existing networking settings. First enable the Distributed Cloud Edge Network API. Requires the **Edge Network Admin** role (`roles/edgenetwork.admin`).

```bash
gcloud edge-cloud networking zones init ZONE_NAME \
    --project=PROJECT_ID \
    --location=REGION
```

`ZONE_NAME` is the zone name and `REGION` is the Google Cloud region in which the zone is created. In the API, make a `POST` request to `projects.locations.zones.initialize` of the Distributed Cloud Edge Network API:

Adapted (not in the official docs): the custom verb `:init` is written `:initialize`, the verb of the method's path.

```text
POST /v1/projects/PROJECT_ID/locations/REGION/zones/ZONE_NAME:initialize
```

### Get information about a zone

Requires the **Edge Container Viewer** role.

```bash
gcloud edge-cloud container zones describe ZONE_NAME \
    --project=PROJECT_ID
```

In the API, make a `GET` request to `projects.locations.get`:

Adapted (not in the official docs): the request path adds the `projects/` segment of the method's path.

```text
GET /v1/projects/PROJECT_ID/locations/REGION
```

## Options / Props

### Maintenance and availability rules

| Topic | Rule |
|---|---|
| SLA | Distributed Cloud connected does not offer a service level agreement (SLA); the page only provides guidance |
| Software updates | Mandatory; you cannot opt out. Updates to a cluster with a maintenance window happen 48 hours after the update is announced in the release notes |
| Maintenance window | One per cluster; configuring a new one overwrites the previous one. Minimum length five hours; minimum frequency once per week; weekly or daily windows, with days included or excluded |
| Maintenance exclusion window | Blocks maintenance and upgrades; requires a maintenance window first and takes precedence over it |
| Changing a window | Change or clear it at any time, except when a window is already scheduled or in progress, or during the 30 minutes before a window starts |
| Consecutive windows | Must be spaced more than 30 minutes apart, otherwise modifying or clearing them becomes impossible; to let Google update the cluster at any time, clear the maintenance window instead |
| Unfinished upgrade | Pauses at the end of the window and resumes in the next one; if an upgrade fails it halts and you must contact Google Support |
| Staggering | Worker nodes upgrade in stages and all nodes in a stage go down simultaneously; you can set your own stage size (Preview) |
| Reconnection | Must reconnect to Google Cloud every 7 days to refresh security tokens and encryption keys and synchronize logging and management data |
| Webhooks | At least two replicas, spread with `topologySpreadConstraints` across physical nodes, with CPU and memory limits set to avoid eviction under load |
| Time zones | `--maintenance-window` accepts no time zone; granular flags such as `--maintenance-window-start` accept one (local time zone if omitted; stored in UTC). CLI and API display UTC; the console displays local time; the `RRULE` is always UTC |

## Notes

- Warning: "A Distributed Cloud connected cluster does not have a default maintenance window. This means that a software update can potentially bring down a critical workload. To ensure high availability, we strongly recommend that you configure staggered maintenance windows and configure maintenance exclusion windows for your clusters."
- Software update staggering is Preview: "This feature is subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the Service Specific Terms. Pre-GA features are available "as is" and might have limited support."
- Google reserves the right to roll out unplanned emergency upgrades, and mandatory upgrades from deprecated or outdated software, outside maintenance windows. Manually initiated cluster upgrades begin immediately and ignore maintenance windows.
- Just-in-time full cluster repair (Preview). Prerequisites: servers G1 hardware (Dell XR11 platform); a cluster on Distributed Cloud connected 1.14.0 or later; an on-premises DHCP pool large enough to bootstrap three replacement machines simultaneously; and, if you use the automated cluster provisioner, fleet-level cluster version defaults configured so replacement clusters use the target release version. If a whole cluster goes offline because its machines are damaged or destroyed, Google (alerted by its monitoring or by your disaster report to Google Cloud Support) asks you for a basic environmental check, confirms a complete hardware failure and contacts the zone's site contact. To proceed, within two hours of being contacted you must delete the damaged cluster from the zone (contact Google Support if you can't) and confirm that the site is accessible for immediate hardware delivery and installation. After Google receives confirmation of the deletion, your SI ships replacement machines and prepared USB drives, a technician installs them, and the cluster is rebuilt from its last known configuration (cluster creation, fleet registration, initial Config Sync setup). Workloads, virtual machines and application data aren't restored; redeploying workloads is your responsibility.
- Recommended: distribute your zones across several neighboring regions to minimize management plane faults; reserve spare compute and memory on nodes (use resource quotas) so surviving nodes have headroom; clusters use a local control plane so workloads keep running when the connection to Google Cloud is lost (survivability mode).
- Hardware repair: when a machine fails, you replace the complete machine under your warranty or SI maintenance contract; Google alerts you through Cloud Monitoring and attempts to securely erase the drives before the machine leaves your premises, and you are responsible for additional disk sanitization per your SI agreement. Warning: "Neither Google nor the Google-certified SI can recover the data that you choose to store on Distributed Cloud connected hardware in the event of a hardware failure. You are responsible for maintaining functioning redundant backups of all the data that you choose to store on Distributed Cloud connected hardware."
- You are also responsible for electrical power, ambient temperature, humidity and cooling, physical hardware security, local network security and connectivity, and for exporting your data before returning the hardware.
- The cluster-level commands for maintenance windows and upgrades are in the clusters guide, covered by `gcp-networking`.
- The init command is run once and changes the zone network; try it in a disposable project first. Zone networks, subnetworks and clusters are covered by `gcp-networking`; GKE and fleet by `gcp-gke`.
- The `edge-cloud container zones` and `edge-cloud networking zones init` commands carry no deprecation note in the gcloud 593.0.0 machine-generated pages.
- Corrected from the official docs: the list and get request paths are written `GET /v1/PROJECT_ID/locations?filter=FILTER&pageSize=PAGE_SIZE&orderBy=SORT_BY&pageToken=PAGE_TOKEN` and `GET /v1/PROJECT_ID/locations/REGION`, and the init request `POST /v1/projects/PROJECT_ID/locations/REGION/zones/ZONE_NAME:init`. In the `edgecontainer` v1 client generated into Google Cloud CLI 593.0.0 (`generated_clients/apis/edgecontainer/v1/edgecontainer_v1_client.py`) `projects.locations.list` is `v1/projects/{projectsId}/locations` (query parameters `extraLocationTypes`, `filter`, `pageSize`, `pageToken`; no `orderBy`) and `projects.locations.get` is `v1/projects/{projectsId}/locations/{locationsId}`; in the `edgenetwork` v1 client of the same release (`generated_clients/apis/edgenetwork/v1/edgenetwork_v1_client.py`) `edgenetwork.projects.locations.zones.initialize` is `POST v1/projects/{projectsId}/locations/{locationsId}/zones/{zonesId}:initialize`. The requests above follow them (the same correction is on [machines.md](./machines.md) and [nodepools.md](./nodepools.md)).
- The source also shows the Console steps for listing and getting zones (**Edge Zones** page).
- Source: https://docs.cloud.google.com/distributed-cloud/connected/latest/docs/zones (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/distributed-cloud/connected/latest/docs/availability (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [machines.md](./machines.md)
- [nodepools.md](./nodepools.md)
- [deploy.md](./deploy.md)
- [order.md](./order.md)
