---
source: https://docs.cloud.google.com/apigee/docs/api-platform/system-administration/multi-region
---

# Using multiple regions

This page applies to Apigee, but not to Apigee hybrid. An Apigee organization can be expanded across multiple regions for high availability (traffic is still served by the remaining regions if one fails), high capacity and low latency. You can have one runtime instance per region, so adding a region means creating a new instance in that region, attaching existing environments to it, and configuring routing (Private Service Connect NEG or managed instance group).

Data residency: send the Apigee API requests on this page to `https://REGIONAL_ENDPOINT/v1/...` instead of `https://apigee.googleapis.com/v1/...`, where `REGIONAL_ENDPOINT` is `CONTROL_PLANE_LOCATION-apigee.googleapis.com` (data residency at rest only) or `apigee.CONTROL_PLANE_LOCATION.rep.googleapis.com` (advanced data residency); see drz-concepts.md in the `apigee-provisioning` category.

## Signature / Usage

`AUTH` on this page holds the whole header, not only the token: the multi-region source page sets it with `export AUTH="Authorization: Bearer $(gcloud auth print-access-token)"`. The CLI installation pages in the `apigee-provisioning-cli` category set `AUTH` to the token alone, so set it again in this form before running these commands.

Steps: check prerequisites and limits, define environment variables (`NEW_REGION_LOCATION`, `NEW_INSTANCE_NAME`, `NETWORK_NAME`, `DISK_KEY_RING_NAME`, `DISK_KEY_NAME`, `PROJECT_ID`, `AUTH`, `PROJECT_NUMBER`; also `NEW_RANGE_NAME_22` and `NEW_RANGE_NAME_28`, the names of the /22 and /28 ranges you create, and `MIG_NAME` for MIG routing), create a key ring and key, reserve address ranges, create the instance, attach environments, configure routing.

### Create a disk key ring, key and grant the Apigee Service Agent

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud kms keyrings create "${DISK_KEY_RING_NAME}" \
  --location "${NEW_REGION_LOCATION}" \
  --project "${PROJECT_ID}"
```

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud kms keys create "${DISK_KEY_NAME}" --keyring "${DISK_KEY_RING_NAME}" \
  --location "${NEW_REGION_LOCATION}" --purpose "encryption" --project "${PROJECT_ID}"
```

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud kms keys add-iam-policy-binding "${DISK_KEY_NAME}" \
  --location "${NEW_REGION_LOCATION}" \
  --keyring "${DISK_KEY_RING_NAME}" \
  --member "serviceAccount:service-${PROJECT_NUMBER}@gcp-sa-apigee.iam.gserviceaccount.com" \
  --role roles/cloudkms.cryptoKeyEncrypterDecrypter \
  --project "${PROJECT_ID}"
```

### Reserve the /22 peering range

The /28 range is created the same way with `--prefix-length=28` (used by Apigee for troubleshooting; cannot be customized or changed). Then list the peering ranges and update the peering with the new ranges plus the original ones.

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud compute addresses create "${NEW_RANGE_NAME_22}" \
  --global \
  --prefix-length=22 \
  --description="Peering range for Apigee services" \
  --network="${NETWORK_NAME}" \
  --purpose=VPC_PEERING \
  --project="${PROJECT_ID}"
```

### Create the instance (with VPC peering)

Adapted (not in the official docs): removed the trailing `# OPTIONAL` text after `ipRange`, because a `#` comment inside the JSON body is invalid JSON.

```bash
curl -X POST -H "$AUTH" \
  -H "Content-Type: application/json" \
  "https://apigee.googleapis.com/v1/organizations/$PROJECT_ID/instances" \
  -d '{
    "name":"'"$NEW_INSTANCE_NAME"'",
    "location":"'"$NEW_REGION_LOCATION"'",
    "diskEncryptionKeyName":"KEY_PATH",
    "ipRange":"IP_ADDRESS_1/28, IP_ADDRESS_2/22"
  }'
```

Check the status; when the state is **ACTIVE**, go on to the next step:

```bash
curl -i -X GET -H "$AUTH" \
  "https://apigee.googleapis.com/v1/organizations/$PROJECT_ID/instances/$NEW_INSTANCE_NAME"
```

### Attach environments

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
curl -X POST -H "$AUTH" \
  -H "Content-Type: application/json" \
  "https://apigee.googleapis.com/v1/organizations/${PROJECT_ID}/instances/${NEW_INSTANCE_NAME}/attachments" \
  -d '{
    "environment":"ENVIRONMENT_NAME"
  }'
```

### Private Service Connect routing: NEG and backend service

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud compute network-endpoint-groups create NEG_NAME \
  --network-endpoint-type=private-service-connect \
  --psc-target-service=TARGET_SERVICE \
  --region="${NEW_REGION_LOCATION}" \
  --network=NETWORK_NAME \
  --subnet=SUBNET_NAME \
  --project=PROJECT_ID
```

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud compute backend-services add-backend BACKEND_SERVICE_NAME \
  --network-endpoint-group=NEG_NAME \
  --network-endpoint-group-region="${NEW_REGION_LOCATION}" \
  --global --project="${PROJECT_ID}"
```

### MIG routing: instance group and backend service

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud compute instance-groups managed create "${MIG_NAME}" \
  --project "${PROJECT_ID}" --base-instance-name apigee-mig \
  --size 2 --template "${MIG_NAME}" --region "${NEW_REGION_LOCATION}"
```

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud compute backend-services add-backend BACKEND_SERVICE_NAME \
  --project "${PROJECT_ID}" --instance-group "${MIG_NAME}" \
  --instance-group-region "${NEW_REGION_LOCATION}" \
  --balancing-mode UTILIZATION --max-utilization 0.8 --global
```

## Options / Props

| Item | Value |
|---|---|
| Prerequisite ranges | Non-overlapping /22 and /28 IP ranges, in addition to the ranges used by other regions |
| Maximum regions | No organization can have more than 10 (11 for hybrid) regions |
| Eval accounts | Limited to one region; cannot be expanded to a second |
| Subscription pricing | May need additional Org units to expand to multiple regions |
| Pay-as-you-go pricing | Additional regions incur additional costs |
| Instance creation time | Up to 20 minutes (the status text on the page also says approximately 30 minutes) |
| `NEW_REGION_LOCATION` | Any Compute Engine region, for example `us-west1` |
| `consumerAcceptList` (no VPC peering) | Project IDs that can privately connect to the service attachment; defaults to the Cloud project associated with the Apigee organization |
| MIG template | `e2-medium`, Debian 12, 20GB disk; a regional MIG with `e2-medium` supports a maximum of 6 Gbps |
| MIG autoscaling | `--max-num-replicas 3 --target-cpu-utilization 0.75 --cool-down-period 90`; named port `https:443` |

## Notes

- Adapted from the official docs: the source shows only `apigee.googleapis.com`; organizations created with data residency use the regional endpoints given in https://docs.cloud.google.com/apigee/docs/api-platform/get-started/drz-concepts (retrieved 2026-11-30).
- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- Each region requires its own disk encryption key and, recommended, its own key ring. No new database encryption key is needed: all instances in an organization share it.
- Attach existing environments to the new instance; do not define a new environment serving the same basepaths for the same hosts, or runtime calls may return `HTTP 503`. Attach one environment per call. Environments are already attached to their environment groups.
- Do not use the `default` network except for testing; do not use an organization with a default network in production.
- Removing a region: enable connection draining on the backend service, remove any Cloud DNS weighted round-robin routing for the region, detach the MIG backend, then delete the Apigee instance and its MIG. Deleting the instance without draining may fail in-flight traffic. This is destructive: try it in a disposable project first.
- Pay-as-you-go: the minimum number of gateway nodes is set per environment but enforced per region (for example a minimum of 8 with 2 regions costs at least 16 nodes). See the Pay-as-you-go page for the node model.
- Corrected from the official docs: the instance-creation body in the source reads `"ipRange":"IP_ADDRESS_1/28, IP_ADDRESS_2/22"  # OPTIONAL`; the `# OPTIONAL` marker was removed (`ipRange` is optional: if omitted, Apigee requests an available /22 and /28 block from Service Networking).
- Left out of this page: the variable block (the source writes `export NETWORK_NAME"=NETWORK_NAME"` with a misplaced quote), the `ORIGINAL_RANGE_NAME_*n*` peering update, the "without VPC peering" request (it uses `$INSTANCE_NAME` / `$RUNTIME_LOCATION`, which the page never defines), the /28 address, MIG template, autoscaling and named-port blocks are left out; see the source for them.
- Distance: VPC peering, Private Service Connect and Cloud DNS belong to `gcp-networking`; Cloud Load Balancing, NEGs and backend services to `gcp-load-balancing`; Cloud KMS to `gcp-security`; Compute Engine MIGs to `gcp-compute`.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/system-administration/multi-region (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [instances.md](./instances.md)
- [maintenance.md](./maintenance.md)
