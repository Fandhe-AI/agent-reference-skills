---
source: https://docs.cloud.google.com/apigee/docs/api-platform/get-started/install-cli
---

# Provision Apigee with the CLI: runtime instance, environment and environment group

Steps 6 and 7 of the command-line provisioning with VPC peering. You create a disk encryption key, create a runtime instance with the Instances API, then create an environment, attach it to the instance, create an environment group with hostnames and attach the environment to the group. This page applies to **Apigee**, but not to **Apigee hybrid**; Apigee Edge is documented separately. Data residency: replace `https://apigee.googleapis.com` with `https://REGIONAL_ENDPOINT` in every request on this page, where `REGIONAL_ENDPOINT` is the regional endpoint required to support data residency (the source shows the same requests with that host).

## Signature / Usage

`AUTH`, `PROJECT_ID`, `PROJECT_NUMBER` and `RUNTIME_LOCATION` are set in install-cli-prerequisites.md.

With data residency, send each Apigee API request on this page to `https://REGIONAL_ENDPOINT/v1/...` instead of `https://apigee.googleapis.com/v1/...`, the same regional endpoint you used to create the organization (`REGIONAL_ENDPOINT` is the regional endpoint required to support data residency; see the organization step).

### Step 6: Create a runtime instance

Check that the organization exists (if Apigee responds with an error, wait a couple of minutes and send the request again):

```bash
curl -i -H "Authorization: Bearer $AUTH" \
    "https://apigee.googleapis.com/v1/organizations/$PROJECT_ID"
```

Define the variables:

```bash
INSTANCE_NAME=YOUR_INSTANCE_NAME
RUNTIME_LOCATION=YOUR_RUNTIME_LOCATION
DISK_KEY_RING_NAME=YOUR_DISK_KEY_RING_NAME
DISK_KEY_NAME=YOUR_DISK_KEY_NAME
```

The instance name must match this regular expression:

```text
^[a-z][a-z\-\d]{0,30}[a-z\d]$
```

Create the disk encryption key ring and key (the key ring must be in the same location as the instance):

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud kms keyrings create "${DISK_KEY_RING_NAME}" \
  --location "${RUNTIME_LOCATION}" \
  --project "${PROJECT_ID}"
```

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud kms keys create "${DISK_KEY_NAME}" \
  --keyring "${DISK_KEY_RING_NAME}" \
  --location "${RUNTIME_LOCATION}" \
  --purpose "encryption" \
  --project "${PROJECT_ID}"
```

Get the key path and put it in a variable:

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud kms keys list \
  --location="${RUNTIME_LOCATION}" \
  --keyring="${DISK_KEY_RING_NAME}" \
  --project="${PROJECT_ID}"
```

```text
projects/PROJECT_ID/locations/RUNTIME_LOCATION/keyRings/my-disk-key-ring/cryptoKeys/my-disk-key
```

```bash
DISK_KEY_ID=YOUR_DISK_KEY_ID
```

Grant the Apigee Service Agent access to the key:

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud kms keys add-iam-policy-binding "${DISK_KEY_NAME}" \
  --location "${RUNTIME_LOCATION}" \
  --keyring "${DISK_KEY_RING_NAME}" \
  --member "serviceAccount:service-${PROJECT_NUMBER}@gcp-sa-apigee.iam.gserviceaccount.com" \
  --role roles/cloudkms.cryptoKeyEncrypterDecrypter \
  --project "${PROJECT_ID}"
```

Create the runtime instance:

```bash
curl "https://apigee.googleapis.com/v1/organizations/$PROJECT_ID/instances" \
  -X POST -H "Authorization: Bearer $AUTH" \
  -H "Content-Type:application/json" \
  -d '{
    "name":"'"$INSTANCE_NAME"'",
    "location":"'"$RUNTIME_LOCATION"'",
    "diskEncryptionKeyName":"'"$DISK_KEY_ID"'",
    "consumerAcceptList":["'"$PROJECT_ID"'"]
  }'
```

Optional custom IP range (advanced use). Set the ranges in CIDR format:

```bash
MY_IP_RANGES=CIDR_RANGES
```

Examples (each range is a CIDR block starting at its network address, inside the range allocated to the Service Networking peering; the values are those of the source's instance response):

Adapted (not in the official docs): the example ranges are replaced with the network-address CIDR values from the source's own instance response (`"ipRange": "10.82.192.0/22,10.82.196.0/28"`); the source writes `10.0.0.1/22` and `10.0.0.2/28`, which are host addresses, not range starts.

```text
MY_IP_RANGES=10.82.192.0/22                // To specify only /22 range.
MY_IP_RANGES=10.82.192.0/22,10.82.196.0/28 // To specify both /22 and /28 ranges.
```

Create the instance with the `ipRange` parameter:

Adapted (not in the official docs): `consumerAcceptList` is written `["'"$PROJECT_ID"'"]`, as in the source's default instance request, instead of the `[ARRAY_OF_PROJECT_IDS]` placeholder, which is not valid JSON; add more quoted project IDs to the array as needed.

```bash
curl "https://apigee.googleapis.com/v1/organizations/$PROJECT_ID/instances" \
  -X POST -H "Authorization: Bearer $AUTH" \
  -H "Content-Type:application/json" \
  -d '{
    "name":"'"$INSTANCE_NAME"'",
    "location":"'"$RUNTIME_LOCATION"'",
    "diskEncryptionKeyName":"'"$DISK_KEY_ID"'",
    "ipRange":"'"$MY_IP_RANGES"'",
    "consumerAcceptList":["'"$PROJECT_ID"'"]
  }'
```

Check the instance status; when the state is `ACTIVE` go to the next step:

```bash
curl -i -X GET -H "Authorization: Bearer $AUTH" \
    "https://apigee.googleapis.com/v1/organizations/$PROJECT_ID/instances/$INSTANCE_NAME"
```

### Step 7: Create an environment and an environment group

Variables (for a subscription environment):

```bash
ENVIRONMENT_NAME="YOUR_ENV_NAME"
ENV_GROUP_NAME="YOUR_ENV_GROUP_NAME"
ENV_GROUP_HOSTNAME="YOUR_ENV_GROUP_HOSTNAME"
```

Create the environment, then list environments:

```bash
curl "https://apigee.googleapis.com/v1/organizations/$PROJECT_ID/environments" \
    -H "Authorization: Bearer $AUTH" \
    -X POST \
    -H "Content-Type:application/json" \
    -d '{
      "name":"'"$ENVIRONMENT_NAME"'"
  }'
```

```bash
curl -i -H "Authorization: Bearer $AUTH" \
    "https://apigee.googleapis.com/v1/organizations/$PROJECT_ID/environments"
```

Example response for an environment named `test`:

```json
[
  "test"
]
```

Status of one environment:

```bash
curl -i -X GET -H "Authorization: Bearer $AUTH" \
  "https://apigee.googleapis.com/v1/organizations/$PROJECT_ID/environments/$ENVIRONMENT_NAME"
```

Attach the environment to the runtime instance, then check the attachment:

```bash
curl "https://apigee.googleapis.com/v1/organizations/$PROJECT_ID/instances/$INSTANCE_NAME/attachments" \
    -X POST -H "Authorization: Bearer $AUTH" \
    -H "content-type:application/json" \
    -d '{
      "environment":"'"$ENVIRONMENT_NAME"'"
    }'
```

```bash
curl -i -H "Authorization: Bearer $AUTH" \
  "https://apigee.googleapis.com/v1/organizations/$PROJECT_ID/instances/$INSTANCE_NAME/attachments"
```

When you see output like this you can go to the next step:

```json
{
  "attachments": [
    {
      "name": "ed628782-c893-4095-b71c-f4731805290a",
      "environment": "test",
      "createdAt": "1641604447542"
    }
  ]
}
```

Create the environment group, check it, attach the environment to the group, and check the attachment:

```bash
curl "https://apigee.googleapis.com/v1/organizations/$PROJECT_ID/envgroups" \
    -H "Authorization: Bearer $AUTH" \
    -X POST \
    -H "Content-Type:application/json" \
    -d '{
      "name": "'"$ENV_GROUP_NAME"'",
      "hostnames":["'"$ENV_GROUP_HOSTNAME"'"]
  }'
```

```bash
curl -i -H "Authorization: Bearer $AUTH" \
    "https://apigee.googleapis.com/v1/organizations/$PROJECT_ID/envgroups/$ENV_GROUP_NAME"
```

```bash
curl "https://apigee.googleapis.com/v1/organizations/$PROJECT_ID/envgroups/$ENV_GROUP_NAME/attachments" \
    -X POST \
    -H "Authorization: Bearer $AUTH" \
    -H "content-type:application/json" \
    -d '{
      "environment":"'"$ENVIRONMENT_NAME"'"
  }'
```

```bash
curl -H "Authorization: Bearer $AUTH" \
    "https://apigee.googleapis.com/v1/organizations/$PROJECT_ID/envgroups/$ENV_GROUP_NAME/attachments"
```

## Options / Props

| Name | Description |
|------|-------------|
| `INSTANCE_NAME` | New instance name, for example `my-runtime-instance`. Must start with a lowercase letter, be up to 32 characters long (at least two characters), contain only lowercase letters, numbers and hyphens, and not start or end with a hyphen. |
| `RUNTIME_LOCATION` | Physical place in which your cluster is hosted: any location allowed by Compute Engine. The source example uses `us-west1`. |
| `DISK_KEY_RING_NAME` / `DISK_KEY_NAME` | Disk encryption key ring and key names. |
| `consumerAcceptList` | Optional. Google Cloud project IDs that can privately connect to the Apigee VPC's service attachment (Private Service Connect). By default the project already associated with the organization is used. Example: `"consumerAcceptList": ["project1", "project2", "project3"]`. It can also be changed in the Instance UI. |
| `ipRange` | Optional custom IP range with a prefix of /22 or /28 or both; ranges must be available as part of a private connection between your project and Apigee. If you provide only one, Apigee allocates the other from the range reserved in the service networking step. |
| `ENVIRONMENT_NAME` | String name, for example `test`. |
| `ENV_GROUP_NAME` | String name, for example `test-group`. |
| `ENV_GROUP_HOSTNAME` | A valid domain host name, for example `foo.example.com`. |

## Notes

- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/get-started/install-cli (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Instance creation "can take up to 20 minutes to complete because Apigee must create and launch a new Kubernetes cluster, install the Apigee resources on that cluster, and set up load balancing." It has billing consequences for a paid organization; try it in a disposable project first.
- By default Apigee allocates the existing /22 and /28 ranges reserved in the service networking step to the instance. "Note that once created, you cannot change the IP range later. If you ever need to change the range, you will have to create a new instance." The /22 range runs Apigee core workloads; the /28 range is used by Apigee to access the instance for troubleshooting.
- Each instance and key ring should have its own location; the disk key ring must be in the same location as the instance.
- Attaching an environment to the group "just makes the proxies in that environment routable via the hostnames in the group."
- Omitted from the source: the data residency variants, which differ only by host (`https://REGIONAL_ENDPOINT`), the data residency `ipRange` request body (it uses `$MY_22_RANGE,$MY_28_RANGE`, which the source never defines), the single-environment status response and Console steps.
- The `MY_IP_RANGES` examples are shown in a `text` fence because the source's `//` comments are not valid in a shell assignment.
- Corrected from the official docs: the source's `MY_IP_RANGES` examples are `10.0.0.1/22` and `10.0.0.1/22,10.0.0.2/28`, which are not range starts; the Apigee API reference describes `ipRange` as "Input formats: `a.b.c.d/22` or `e.f.g.h/28` or `a.b.c.d/22,e.f.g.h/28`" taken from "a larger named range you have allocated to the Service Networking peering" (https://docs.cloud.google.com/apigee/docs/reference/apis/apigee/rest/v1/organizations.instances). The examples use the source's own response values `10.82.192.0/22,10.82.196.0/28`.
- Corrected from the official docs: the `ipRange` request body has `"consumerAcceptList":[ARRAY_OF_PROJECT_IDS]`, which is not valid JSON; the source's default instance request uses `"consumerAcceptList":["'"$PROJECT_ID"'"]`, and the source's example list is `["project1", "project2", "project3"]`.
- Flags checked against the gcloud 593.0.0 help for `gcloud kms keyrings create`, `gcloud kms keys create`, `gcloud kms keys list` and `gcloud kms keys add-iam-policy-binding`.
- Required permissions: predefined roles, "Runtime instance permissions" (step 6) and "Provisioning wizard permissions" (step 7). If Apigee returns an error creating the instance, see "Creating a new instance" in the installation troubleshooting page.
- Distance lines: environments and environment groups concepts and proxy deployment are covered by `gcp-apigee`; Cloud KMS by `gcp-security`; Private Service Connect by `gcp-networking`.

## Related

- [install-cli-organization.md](./install-cli-organization.md)
- [install-cli-routing-mig.md](./install-cli-routing-mig.md)
- [install-cli-routing-psc-internal.md](./install-cli-routing-psc-internal.md)
- [install-cli-routing-psc-external.md](./install-cli-routing-psc-external.md)
