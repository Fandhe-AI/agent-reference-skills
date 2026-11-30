---
source: https://docs.cloud.google.com/apigee/docs/api-platform/get-started/install-cli
---

# Provision Apigee with the CLI: service networking

Step 4 of the command-line provisioning with VPC peering. You allocate a /22 and a /28 IP address range to Apigee and peer your VPC network with Apigee's network through Service Networking. This page applies to **Apigee**, but not to **Apigee hybrid**; Apigee Edge is documented separately.

## Signature / Usage

`PROJECT_ID` is set in install-cli-prerequisites.md.

Create the variables:

```bash
RANGE_NAME=YOUR_RANGE_NAME
NETWORK_NAME=YOUR_NETWORK_NAME
```

Create a network IP range with a CIDR length of /22 (gcloud selects an available range; to choose it, add `--addresses=START_ADDRESS`):

Adapted (not in the official docs): the `--addresses=OPTIONAL_ADDRESSES` line is removed, so gcloud selects an available range; to choose the range yourself, add `--addresses=START_ADDRESS` (see the `--addresses` row below). Also, shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud compute addresses create "${RANGE_NAME}" \
  --global \
  --prefix-length=22 \
  --description="Peering range for Apigee services" \
  --network="${NETWORK_NAME}" \
  --purpose=VPC_PEERING \
  --project="${PROJECT_ID}"
```

On success, `gcloud` responds with:

```text
Created [https://www.googleapis.com/compute/v1/projects/PROJECT_NAME/global/addresses/google-svcs].
```

Verify the /22 range:

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud compute addresses list --global --project="${PROJECT_ID}"
gcloud compute addresses describe "${RANGE_NAME}" --global --project="${PROJECT_ID}"
```

Create the /28 range (required, used by Apigee for troubleshooting):

Adapted (not in the official docs): the `--addresses=OPTIONAL_ADDRESSES` line is removed, so gcloud selects an available range; to choose the range yourself, add `--addresses=START_ADDRESS` (see the `--addresses` row below). Also, shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud compute addresses create google-managed-services-support-1 \
  --global \
  --prefix-length=28 \
  --description="Peering range for supporting Apigee services" \
  --network="${NETWORK_NAME}" \
  --purpose=VPC_PEERING \
  --project="${PROJECT_ID}"
```

Verify the /28 range:

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud compute addresses list --global --project="${PROJECT_ID}"
gcloud compute addresses describe google-managed-services-support-1 --global \
  --project="${PROJECT_ID}"
```

Connect your services to the network (this can take several minutes):

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud services vpc-peerings connect \
  --service=servicenetworking.googleapis.com \
  --network="${NETWORK_NAME}" \
  --ranges="${RANGE_NAME},google-managed-services-support-1" \
  --project="${PROJECT_ID}"
```

On success, `gcloud` responds with the following, where `OPERATION_ID` is the UUID of the operation:

```text
Operation "operations/OPERATION_ID" finished successfully.
```

After a few minutes, verify that VPC peering succeeded:

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud services vpc-peerings list \
  --network="${NETWORK_NAME}" \
  --service=servicenetworking.googleapis.com \
  --project="${PROJECT_ID}"
```

## Options / Props

| Name | Description |
|------|-------------|
| `RANGE_NAME` | Name of the IP address range you create; any name, for example `google-svcs`. |
| `NETWORK_NAME` | Name of the network resource in which the addresses are reserved. |
| `--addresses` | Optional. Specify the start address of a range; for example, for the CIDR block `192.168.0.0/22` use `192.168.0.0` as the address and `22` as the prefix length (and `192.168.0.0/28` with `28` for the /28 range). If omitted, gcloud selects an available range. |
| `--prefix-length` | `22` for the Apigee runtime range; `28` for `google-managed-services-support-1`. |

## Notes

- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/get-started/install-cli (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Each Apigee instance requires a non-overlapping CIDR range of /22 and /28. The Apigee runtime plane is assigned IP addresses from within this range, so reserve it for Apigee and do not use it for other applications in your VPC network. The /28 range "is required and is used by Apigee for troubleshooting purposes and cannot be customized or changed."
- This step creates enough range for one Apigee instance. For additional instances, repeat the step for each; the ranges cannot be shared between instances. See "Understanding peering ranges" and "Expanding Apigee to multiple regions" in the source.
- Skip condition from the source: if you already have a peering range and private connection with `servicenetworking.googleapis.com` and the range is big enough for another `/22` and `/28`, you can skip this step; Apigee creates the needed CIDR blocks. The step is required if there is no space for a `/22` and `/28` block or you want specific blocks not currently present.
- Google creates a `default` network in each new project, but "Google does not recommend using `default` unless you are testing this setup process. You should not use an organization with a default network in production."
- After you create a range of IP addresses, the addresses stay associated with the project until you release them. The peering connects your project to the Service Networking API and associates IP addresses with your project.
- Corrected from the official docs: the source's commands include `--addresses=OPTIONAL_ADDRESSES`, a placeholder that is not a valid address if pasted as written, although the parameter is optional: "If you do not provide the `--addresses` parameter, then gcloud selects an available address range for you." The line is removed; add `--addresses=START_ADDRESS` to choose the range.
- Required permissions: Apigee predefined roles and the "Service networking permissions" section of the permissions page.
- Flags checked against the gcloud 593.0.0 help for `gcloud compute addresses create`, `gcloud compute addresses list`, `gcloud compute addresses describe`, `gcloud services vpc-peerings connect` and `gcloud services vpc-peerings list`.
- Distance lines: VPC, private services access and peering in general are covered by `gcp-networking`; Compute Engine address commands by `gcp-compute`.

## Related

- [install-cli-prerequisites.md](./install-cli-prerequisites.md)
- [install-cli-organization.md](./install-cli-organization.md)
