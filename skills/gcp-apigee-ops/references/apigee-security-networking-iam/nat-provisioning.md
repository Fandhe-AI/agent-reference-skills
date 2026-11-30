---
source: https://docs.cloud.google.com/apigee/docs/api-platform/security/nat-provisioning
---

# NAT IP provisioning for Apigee instances

Applies to **Apigee**, but not to **Apigee hybrid** (Apigee Edge is documented separately). Apigee provides ephemeral IPs and dedicated IPs for egress. If your backend does not require IP allow-listing, Apigee allocates ephemeral IPs automatically. If you need allow-listing, reserve and activate NAT IPs so that Apigee uses static IPs for egress traffic.

Data residency: send the Apigee API requests on this page to `https://REGIONAL_ENDPOINT/v1/...` instead of `https://apigee.googleapis.com/v1/...`, where `REGIONAL_ENDPOINT` is `CONTROL_PLANE_LOCATION-apigee.googleapis.com` (data residency at rest only) or `apigee.CONTROL_PLANE_LOCATION.rep.googleapis.com` (advanced data residency); see drz-concepts.md in the `apigee-provisioning` category.

## Signature / Usage

### Set up

Variables (example values: `apigee-saas-prod`, `prod-us-west1-instance1`, `nat-1`):

```bash
PROJECT_ID=YOUR_PROJECT_ID
ORG_ID=YOUR_ORG_ID
INSTANCE_NAME=YOUR_INSTANCE_NAME
NAT_ID=1st_NAT_IP_ID
```

Get a token:

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
TOKEN="$(gcloud auth print-access-token)"
```

Reserve a NAT IP (a long-running operation; the command can take several minutes):

```bash
operation_name=$(curl -H "Authorization: Bearer $TOKEN" \
  "https://apigee.googleapis.com/v1/organizations/${ORG_ID}/instances/${INSTANCE_NAME}/natAddresses" \
  -X POST -H "content-type:application/json" -d "{\"name\":\"${NAT_ID}\"}" | jq -r '.name')
```

Poll until the operation shows `done: true`:

```bash
curl -s -H "Authorization: Bearer $TOKEN" "https://apigee.googleapis.com/v1/$operation_name"
```

Activate the NAT IP (also a long-running operation):

```bash
operation_name=$(curl -H "Authorization: Bearer $TOKEN" \
  "https://apigee.googleapis.com/v1/organizations/${ORG_ID}/instances/${INSTANCE_NAME}/natAddresses/${NAT_ID}:activate" \
  -X POST -H "content-type:application/json" -d "{}" | jq -r '.name')
```

Repeat with a new NAT IP name for each NAT IP.

### Fetch NAT IPs

```bash
curl -H "Authorization: Bearer $TOKEN" \
  "https://apigee.googleapis.com/v1/organizations/${ORG_ID}/instances/${INSTANCE_NAME}/natAddresses"
```

```json
{
  "natAddresses": [
    {
      "name": "nat-1",
      "ipAddress": "35.203.160.18",
      "state": "ACTIVE"
    },
    {
      "name": "nat-2",
      "ipAddress": "35.230.14.174",
      "state": "RESERVED"
    },
    {
      "name": "nat-3",
      "state": "CREATING"
    }
  ]
}
```

### Delete a NAT IP

```bash
operation_name=$(curl -H "Authorization: Bearer $TOKEN" \
  "https://apigee.googleapis.com/v1/organizations/${ORG_ID}/instances/${INSTANCE_NAME}/natAddresses/${NAT_ID}" \
  -X DELETE | jq -r '.name')
```

Poll the operation until it shows `done: true`, with the same polling `curl` as above.

## Options / Props

### Variables

| Variable | Meaning |
|---|---|
| `PROJECT_ID` | Cloud project ID created as a prerequisite (`gcloud projects list` shows it) |
| `ORG_ID` | Apigee organization ID |
| `INSTANCE_NAME` | Name of the Apigee instance |
| `NAT_ID` | Name you assign to the NAT IP, for example `nat-1`; must not exceed 20 characters |

### NAT IP states

| State | Meaning |
|---|---|
| `CREATING` | Creation is pending; not ready to be used |
| `RESERVED` | Created but not used; lets you allow-list the IP before activating it |
| `ACTIVE` | Used to send egress traffic |
| `DELETING` | Being deleted |

## Notes

- Adapted from the official docs: the source shows only `apigee.googleapis.com`; organizations created with data residency use the regional endpoints given in https://docs.cloud.google.com/apigee/docs/api-platform/get-started/drz-concepts (retrieved 2026-11-30).
- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- Reserve and activate commands can take several minutes. Deleting an in-use (`ACTIVE`) NAT IP changes your egress IPs and can break backend allow-lists: try it in a disposable project first.
- Blocks left out: the `echo $TOKEN` check, and the example-variables block.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/security/nat-provisioning (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Cloud NAT in general is owned by `gcp-networking`.

## Related

- [northbound-networking-psc.md](./northbound-networking-psc.md)
- [shared-vpcs.md](./shared-vpcs.md)
