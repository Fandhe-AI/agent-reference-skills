---
source: https://docs.cloud.google.com/apigee/docs/api-platform/get-started/accessing-internal-proxies
---

# Call API proxies from your internal network

How to call API proxies from clients on your internal network, useful for testing when Apigee is provisioned with internal network routing. It applies to **Apigee**, but not to **Apigee hybrid**. Apigee Edge is documented separately.

Data residency: send the Apigee API requests on this page to `https://REGIONAL_ENDPOINT/v1/...` instead of `https://apigee.googleapis.com/v1/...`, where `REGIONAL_ENDPOINT` is `CONTROL_PLANE_LOCATION-apigee.googleapis.com` (data residency at rest only) or `apigee.CONTROL_PLANE_LOCATION.rep.googleapis.com` (advanced data residency); see drz-concepts.md.

## Signature / Usage

### Define variables

Adapted (not in the official docs): `AUTH` holds only the access token, as on the CLI provisioning pages (requests send `-H "Authorization: Bearer $AUTH"`), and the VM name variable is `VM_NAME` instead of `INSTANCE_NAME`, which the CLI provisioning pages use for the Apigee runtime instance. Also, shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
export PROJECT_ID=YOUR_PROJECT_ID
export AUTH="$(gcloud auth print-access-token)"
export SUBNET=NETWORK_NAME
export VM_NAME=VM_NAME
export PROJECT_NUMBER=$(gcloud projects describe "${PROJECT_ID}" --format="value(projectNumber)")
```

The VM name must match this regular expression:

```text
^[a-z][a-z\-\d]{0,30}[a-z\d]$
```

Get the `location` property (the region, such as `us-west1`) of your Apigee instance, then pick a zone within that region:

Adapted (not in the official docs): the header is sent as `-H "Authorization: Bearer $AUTH"` because `AUTH` holds only the token. Also, shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
curl -H "Authorization: Bearer $AUTH" "https://apigee.googleapis.com/v1/organizations/${PROJECT_ID}/instances"
```

```bash
export VM_ZONE="us-west1-b"
```

### Create a VM and connect

Adapted (not in the official docs): the VM name variable is `VM_NAME` instead of `INSTANCE_NAME`. Also, shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud beta compute --project="${PROJECT_ID}" \
  instances create "${VM_NAME}" \
  --zone="${VM_ZONE}" \
  --machine-type=e2-micro \
  --subnet="${SUBNET}" \
  --network-tier=PREMIUM \
  --no-restart-on-failure \
  --maintenance-policy=TERMINATE \
  --preemptible \
  --service-account="${PROJECT_NUMBER}-compute@developer.gserviceaccount.com" \
  --scopes=https://www.googleapis.com/auth/cloud-platform \
  --tags=http-server,https-server \
  --image=debian-12-bookworm-v20240701 \
  --image-project=debian-cloud \
  --boot-disk-size=10GB \
  --boot-disk-type=pd-standard \
  --boot-disk-device-name="${VM_NAME}" \
  --no-shielded-secure-boot \
  --shielded-vtpm \
  --shielded-integrity-monitoring \
  --reservation-affinity=any
```

Adapted (not in the official docs): the VM name variable is `VM_NAME` instead of `INSTANCE_NAME`. Also, shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud compute ssh "${VM_NAME}" --zone="${VM_ZONE}" --project="${PROJECT_ID}"
```

If `ssh` fails or hangs, create a firewall rule that allows SSH only from the IAP TCP forwarding range `35.235.240.0/20` on the VM's network (`VPC_NETWORK_NAME` is the VPC network that contains `SUBNET`), then repeat the command through IAP:

Adapted (not in the official docs): the rule allows TCP port 22 only from the IAP TCP forwarding range `35.235.240.0/20` instead of `0.0.0.0/0`, on the VM's network (`VPC_NETWORK_NAME`) instead of `default`. Also, shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud compute --project="${PROJECT_ID}" firewall-rules create allow-ssh \
        --direction=INGRESS --priority=1000 --network=VPC_NETWORK_NAME --action=ALLOW --rules=tcp:22 \
        --source-ranges=35.235.240.0/20
```

Adapted (not in the official docs): the repeated `gcloud compute ssh` adds `--tunnel-through-iap`, so the connection comes from the IAP range that the rule allows.

```bash
gcloud compute ssh "${VM_NAME}" --zone="${VM_ZONE}" --project="${PROJECT_ID}" --tunnel-through-iap
```

In the VM shell install `jq`, then define the variables used to call the proxy:

```bash
sudo apt-get update -y
sudo apt-get install -y jq
```

Adapted (not in the official docs): `AUTH` holds only the access token and is sent as `-H "Authorization: Bearer $AUTH"`. Also, shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
export AUTH="$(gcloud auth print-access-token)"
export PROJECT_ID=YOUR_PROJECT_ID
export ENV_GROUP_HOSTNAME=$(curl -H "Authorization: Bearer $AUTH" "https://apigee.googleapis.com/v1/organizations/${PROJECT_ID}/envgroups" -s | jq -r '.environmentGroups[0].hostnames[0]')
```

### Call a proxy (installations that use VPC peering)

TLS option #1: call the proxy using the IP of the internal load balancer (ILB) you configured; the CA certs are under your control. This form puts the IP in the URL and the hostname only in the `Host` header, so curl checks the server certificate against the IP address; it succeeds only if your certificate covers that IP. For a certificate issued for the environment group hostname, use the `--resolve` form shown in TLS option #2 with your hostname and load balancer IP.

```bash
curl -H "Host: $ENV_GROUP_HOSTNAME" \
  https://INTERNAL_LOAD_BALANCER_IP/PROXY_BASEPATH
```

TLS option #2: use the default fully qualified domain name that resolves to the internal load balancer in the Apigee project; TLS uses Apigee self-signed certs that you do not control.

Adapted (not in the official docs): the header is sent as `-H "Authorization: Bearer $AUTH"` because `AUTH` holds only the token. Also, shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
export INTERNAL_LOAD_BALANCER_IP=$(curl -H "Authorization: Bearer $AUTH" "https://apigee.googleapis.com/v1/organizations/${PROJECT_ID}/instances" -s | jq -r '.instances[0].host')
```

Adapted (not in the official docs): the header is sent as `-H "Authorization: Bearer $AUTH"` because `AUTH` holds only the token. Also, shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
curl -H "Authorization: Bearer $AUTH" "https://apigee.googleapis.com/v1/organizations/${PROJECT_ID}" | jq -r .caCertificate | base64 -d > cacert.crt
```

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
curl -is -H "Host: $ENV_GROUP_HOSTNAME" \
  "https://example.${PROJECT_ID}.apigee.internal/PROXY_BASEPATH" \
  --cacert cacert.crt \
  --resolve "example.${PROJECT_ID}.apigee.internal:443:${INTERNAL_LOAD_BALANCER_IP}"
```

Service endpoint option (paid or evaluation organization with Private Service Connect and the service endpoint routing option). The source's example passes `-k`, which skips verification of the server certificate; use it for testing only:

```bash
curl -i -k \
   -H "Host: $ENV_GROUP_HOSTNAME" \
   https://SERVICE_ENDPOINT_IP/PROXY_BASEPATH
```

## Options / Props

### Provisioning options this page applies to

| Provisioning option | Networking option | Provisioning steps (CLI installation guides) |
|---|---|---|
| Paid subscription | With VPC peering | Internal routing (VPC); Internal routing (Private Service Connect) |
| Pay-as-you-go | With VPC peering | Internal routing (VPC); Internal routing (Private Service Connect) |
| Evaluation | With VPC peering | Configure routing (internal) |
| Evaluation | Without VPC peering | Internal routing (Private Service Connect) |

### Variables

| Variable | Description |
|---|---|
| `PROJECT_ID` | The Cloud project ID created in the prerequisites. |
| `AUTH` | The access token printed by `gcloud auth print-access-token`, sent as `Authorization: Bearer $AUTH`; the token expires after a period of time and can be regenerated with the same command. |
| `SUBNET` | The subnet specified during provisioning. For example: `default`. |
| `VM_NAME` | The new VM instance name, for example `my-runtime-instance`: starts with a lowercase letter, up to 32 characters, only lowercase letters, numbers and hyphens, cannot start or end with a hyphen, at least two characters. |
| `PROJECT_NUMBER` | The Cloud project number, obtained by the `gcloud projects describe` command. |
| `VPC_NETWORK_NAME` | The VPC network that contains `SUBNET` (used by the SSH firewall rule). |

## Notes

- Adapted from the official docs: the source shows only `apigee.googleapis.com`; organizations created with data residency use the regional endpoints given in https://docs.cloud.google.com/apigee/docs/api-platform/get-started/drz-concepts (retrieved 2026-11-30).
- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- Limitation: because of a limitation on the Google Cloud internal Application Load Balancer, the Apigee internal routing option does not support HTTP 1.0 requests; requests specifying HTTP 1.0 fail. Later HTTP versions are supported.
- Corrected from the official docs: the source's `allow-ssh` rule uses `--network=default --source-ranges=0.0.0.0/0`, which opens TCP port 22 to every address, on `default` rather than the network the VM is created in (`--subnet=$SUBNET`). The rule here allows only the IAP TCP forwarding range `35.235.240.0/20` on the VM's network, and the SSH retry uses `--tunnel-through-iap` (`gcloud compute ssh` help: `[--internal-ip | --tunnel-through-iap]`). The IAP TCP forwarding page (https://docs.cloud.google.com/iap/docs/using-tcp-forwarding) gives that range and the `roles/iap.tunnelResourceAccessor` role your user needs; IAP is covered by `gcp-security`.
- Adapted from the official docs: `AUTH` holds the bare token and requests send `-H "Authorization: Bearer $AUTH"` (the source stores the whole header in `AUTH`), matching the CLI provisioning pages so the variable can be shared in one shell. The VM variable is `VM_NAME` instead of the source's `INSTANCE_NAME`, which the CLI provisioning pages use for the Apigee runtime instance.
- Permissive: the VM command gives the VM the `cloud-platform` scope and the default Compute Engine service account. Use a disposable project.
- The service endpoint example uses `-k`, which skips certificate validation; the source says that with `-k` "communication remains encrypted" but "server authenticity isn't verified". The source also shows a "Non-TLS option" with `-k` for ILB certificate validation problems, omitted here.
- Deprecated: the Apigee v1 Discovery document marks `caCertificate` as deprecated: "Deprecated: Use `ca_certificates` instead." The source's TLS option #2 command still uses `.caCertificate`; kept as the source writes it.
- Flags checked against the gcloud 593.0.0 help for `gcloud compute firewall-rules create`, `gcloud compute ssh` and `gcloud projects describe`. Not verified: the flags of `gcloud beta compute instances create` (its gcloud 593.0.0 help was not available to check). The source's image `debian-12-bookworm-v20240701` is copied as written.
- Omitted blocks: the zone lookup (`gcloud compute zones list`), the `echo` checks, a duplicate ILB export, the `-k` non-TLS call, and duplicated service endpoint examples (including `curl -H "Host: $ENV_GROUP_HOSTNAME" https://10.138.0.2/helloworld -k`). The page also covers installations without VPC peering, which use the same service endpoint call.
- Cleanup of the test VM is not described in the source; delete the VM yourself to avoid charges.
- Follow-up in the source: create a proxy or take the tutorials; optionally configure VPC Service Controls (covered by `gcp-security`). Private Service Connect and VPC are covered by `gcp-networking`.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/get-started/accessing-internal-proxies (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [configure-routing.md](./configure-routing.md)
- [troubleshooting-install.md](./troubleshooting-install.md)
