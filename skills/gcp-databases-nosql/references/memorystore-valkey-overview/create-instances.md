---
source: https://docs.cloud.google.com/memorystore/docs/valkey/create-instances
---

# Create instances

Create multi-zone (default) and single-zone Memorystore for Valkey instances with `gcloud memorystore instances create`.

## Signature / Usage

### Before you begin

- Use a project with billing enabled; install and initialize the gcloud CLI (version `489.0.0` or later is required for the Memorystore for Valkey commands; `593.0.0` or later for IPv6 endpoints (Preview); update with `gcloud components update`).
- Enable the Memorystore for Valkey API (`memorystore.googleapis.com`), the Network Connectivity API (`networkconnectivity.googleapis.com`) and the Service Consumer Management API (`serviceconsumermanagement.googleapis.com`).
- Required IAM role in the project: `roles/memorystore.admin`, `roles/owner` or `roles/editor`.
- Networking: check the Networking page and create a service connection policy for the network if none exists.

### Create a multi-zone instance

```bash
gcloud memorystore instances create INSTANCE \
--location=REGION_ID \
--endpoints='[{"connections": [{"pscAutoConnection": {"network": "projects/PROJECT_ID/global/networks/NETWORK_ID", "projectId": "PROJECT_ID"}}]}]' \
--replica-count=REPLICA_COUNT \
--node-type=NODE_TYPE \
--engine-version=ENGINE_VERSION \
--shard-count=SHARD_COUNT \
--acl-policy=ACL_POLICY_NAME \
--mode=MODE
```

Cluster Mode Enabled example:

```bash
gcloud memorystore instances create my-instance \
--location=us-central1 \
--endpoints='[{"connections": [{"pscAutoConnection": {"network": "projects/my-project/global/networks/default", "projectId": "my-project"}}]}]' \
--replica-count=2 \
--node-type=highmem-medium \
--shard-count=8 \
--acl-policy=my-acl-policy \
--mode=cluster
```

Cluster Mode Disabled example:

```bash
gcloud memorystore instances create my-instance \
--location=us-central1 \
--endpoints='[{"connections": [{"pscAutoConnection": {"network": "projects/my-project/global/networks/default", "projectId": "my-project"}}]}]' \
--shard-count=1 \
--replica-count=2 \
--node-type=highmem-medium \
--acl-policy=my-acl-policy \
--mode=cluster-disabled
```

### Create an IPv6 instance (Preview)

To specify the IP version of a multi-zone or single-zone instance's endpoint (`ipVersion` is `IPV4` or `IPV6`; default `IPV4`; it can't be changed after creation), use `gcloud beta memorystore instances create`. Requires internal IPv6 on the VPC network and a service connection policy with `IPV4_IPV6` or `IPV6_ONLY` subnetworks (see [networking](../memorystore-valkey-security/networking.md)).

```bash
gcloud beta memorystore instances create my-instance \
--location=us-central1 \
--endpoints='[{"connections": [{"pscAutoConnection": {"network": "projects/my-project/global/networks/my-ipv6-network", "projectId": "my-project", "ipVersion": "IPV6"}}]}]' \
--replica-count=2 \
--node-type=highmem-medium \
--shard-count=3 \
--acl-policy=my-acl-policy \
--mode=cluster
```

### Opt out of the two-zone deployment

To require three zones, specify them when you create the instance (can't be changed afterwards):

```bash
gcloud memorystore instances create INSTANCE_ID \
  --project=PROJECT_ID \
  --location=REGION_ID \
  --endpoints='[{"connections": [{"pscAutoConnection": {"network": "projects/PROJECT_ID/global/networks/NETWORK_ID", "projectId": "PROJECT_ID"}}]}]' \
  --replica-count=REPLICA_COUNT \
  --node-type=NODE_TYPE \
  --shard-count=SHARD_COUNT \
  --zone-distribution-config-mode=multi-zone \
  --zone-distribution-config-zones=ZONE_1,ZONE_2,ZONE_3
```

### Create a single-zone instance

```bash
gcloud memorystore instances create INSTANCE \
--location=REGION_ID \
--endpoints='[{"connections": [{"pscAutoConnection": {"network": "projects/PROJECT_ID/global/networks/NETWORK_ID", "projectId": "PROJECT_ID"}}]}]' \
--replica-count=REPLICA_COUNT \
--node-type=NODE_TYPE \
--engine-version=ENGINE_VERSION \
--shard-count=SHARD_COUNT \
--zone-distribution-config-mode=ZONE_DISTRIBUTION_CONFIG_MODE \
--zone-distribution-config=ZONE \
--acl-policy=ACL_POLICY_NAME \
--mode=MODE
```

## Options / Props

| Flag / value | Description |
|---|---|
| `INSTANCE` | Instance ID, 1 to 63 characters; lowercase letters, numbers or hyphens; starts with a lowercase letter and ends with a lowercase letter or number. |
| `--location` (`REGION_ID`) | Region; only supported regions are allowed. |
| `--endpoints` | PSC auto connection JSON with `network` (`projects/PROJECT_ID/global/networks/NETWORK_ID`) and `projectId`. |
| `--replica-count` | Replicas per shard, `0`-`5`. |
| `--node-type` | Node type. `shared-core-nano` is for development or testing only (no SLA). |
| `--engine-version` | `VALKEY_7_2`, `VALKEY_8_0`, `VALKEY_9_0`, `VALKEY_9_1`; default `VALKEY_9_1`. No downgrade after setting. |
| `--shard-count` | Number of shards; Cluster Mode Disabled supports only one. |
| `--acl-policy` | ACL policy name; the policy must be in the same region as the instance and its region cannot be changed. |
| `--mode` | `cluster` or `cluster-disabled`; defaults to Cluster Mode Enabled when omitted; cannot be changed later. |
| `--zone-distribution-config-mode` | `single-zone` or `multi-zone` (default `multi-zone`). |
| `--zone-distribution-config` (`ZONE`) | Zone for the nodes; applies only with `single-zone`. |
| `--zone-distribution-config-zones` (`ZONE_1,ZONE_2,ZONE_3`) | Zones of a `multi-zone` instance; specify three to require three zones; not applicable to single-zone instances; can't be changed after creation. |

Console options (same for both zone types): replicas default 1 (0-5); Security: IAM Auth, Token Auth or Disabled (IAM/Token Auth turns on in-transit encryption TLS automatically); CA mode: Per-instance CA, Customer-managed CA (requires a CA pool) or Shared CA; Encryption: Google-managed key or Cloud KMS CMEK; data persistence: No persistence, AOF or Memory Snapshot; automated daily backups retained `1` to `365` days (default `35`); maintenance Default or Custom; version default 9.1.

## Notes

- By default in-transit encryption is disabled and the authorized network is `default`. Keep TLS and IAM / token authentication enabled for production where the source offers it.
- Two-zone deployment: if a zone of the region is unavailable or resource-constrained when you create a multi-zone instance (with or without replicas), Memorystore creates it in two zones. When the third zone is available again, instances with replicas redistribute their replica nodes across all three zones; instances without replicas stay in two zones until you scale out.
- Cluster mode cannot be changed after creation ("you can't change the instance to the other mode"); Google recommends Cluster Mode Enabled. The Valkey version can be upgraded after creation but not downgraded (see `memorystore-valkey-operations/upgrade-valkey-version.md`).
- The source also shows Console steps (summarized above).
- Memorystore for Valkey is managed Valkey / Redis / Memcached on Google Cloud, distinct from Upstash Redis (`upstash`) and Cloudflare Workers KV (`cloudflare-storage`). IAM and service accounts: `gcp-foundation`.
- Source: https://docs.cloud.google.com/memorystore/docs/valkey/create-instances (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0; the IPv6 (Preview) section and the `593.0.0` requirement are in the HTML version of the page, not in its `.md.txt` twin)

## Related

- [instance-node-specification.md](./instance-node-specification.md)
- [cluster-mode-enabled-and-disabled.md](./cluster-mode-enabled-and-disabled.md)
- [deletion-protection.md](./deletion-protection.md)
- [configure-instances.md](./configure-instances.md)
- [connect-instance.md](./connect-instance.md)
