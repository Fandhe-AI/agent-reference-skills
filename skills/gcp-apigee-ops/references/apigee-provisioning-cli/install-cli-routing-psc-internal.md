---
source: https://docs.cloud.google.com/apigee/docs/api-platform/get-started/install-cli
---

# Provision Apigee with the CLI: internal routing with Private Service Connect

Step 8 (internal access) of the command-line provisioning with VPC peering. Only internal access to your API proxies is allowed, from any of your Google Cloud projects, through Private Service Connect (PSC). Two options: a service endpoint that points to the Apigee service attachment, or a regional internal HTTP(S) load balancer with a PSC network endpoint group (NEG). This page applies to **Apigee**, but not to **Apigee hybrid**; Apigee Edge is documented separately. Data residency: replace `https://apigee.googleapis.com` with `https://REGIONAL_ENDPOINT`, the regional endpoint required to support data residency.

## Signature / Usage

`AUTH` and `RUNTIME_LOCATION` are set in install-cli-prerequisites.md.

With data residency, send each Apigee API request on this page to `https://REGIONAL_ENDPOINT/v1/...` instead of `https://apigee.googleapis.com/v1/...`, the same regional endpoint you used to create the organization (`REGIONAL_ENDPOINT` is the regional endpoint required to support data residency; see the organization step).

### Option 1: service endpoint

Get the service attachment from the instance you created previously (the `serviceAttachment` value is in the response):

```bash
curl -i -X GET -H "Authorization: Bearer $AUTH" \
"https://apigee.googleapis.com/v1/organizations/$PROJECT_ID/instances"
```

```json
{
  "instances": [
    {
      "name": "us-west1",
      "location": "us-west1",
      "host": "10.82.192.2",
      "port": "443",
      "createdAt": "1645731488019",
      "lastModifiedAt": "1646504754219",
      "diskEncryptionKeyName": "projects/my-project/locations/us-west1/keyRings/us-west1/cryptoKeys/dek",
      "state": "ACTIVE",
      "peeringCidrRange": "SLASH_22",
      "runtimeVersion": "1-7-0-20220228-190814",
      "ipRange": "10.82.192.0/22,10.82.196.0/28",
      "consumerAcceptList": [
        "875609189304"
      ],
      "serviceAttachment": "projects/bfac74a67a320c43a12p-tp/regions/us-west1/serviceAttachments/apigee-us-west1-crw1"
    }
  ]
}
```

Create a Private Service Connect service endpoint that points to that service attachment, as explained in "Create a Private Service Connect endpoint" (no command is shown in the source). Test with "Calling an API proxy with internal-only access".

### Option 2: internal regional load balancer

Step 7a (label in the source): set environment variables, in addition to those from the first provisioning step:

```bash
NEG_NAME=YOUR_NEG_NAME
NETWORK_NAME=YOUR_NETWORK_NAME
SUBNET_NAME=YOUR_SUBNET_NAME
TARGET_SERVICE=TARGET_SERVICE_ATTACHMENT
```

Step 7b: create a proxy-only subnet (one time only for any Envoy-based regional load balancer).

Adapted (not in the official docs): `$RUNTIME_REGION` changed to `$RUNTIME_LOCATION`, the variable defined in the first provisioning step (`RUNTIME_REGION` is never assigned). Also, shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud compute networks subnets create testproxyonlysubnet \
--purpose=REGIONAL_MANAGED_PROXY --role=ACTIVE --region="${RUNTIME_LOCATION}" --network="${NETWORK_NAME}" \
--range=100.0.0.0/24 --project="${PROJECT_ID}"
```

Step 7c: get the service attachment (same request as in option 1), then create the PSC NEG.

Adapted (not in the official docs): added the missing `\` line continuations after `--project=$PROJECT_ID` and `--network=$NETWORK_NAME`, because the source's last two flags would otherwise run as separate commands. Also, shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud compute network-endpoint-groups create "${NEG_NAME}" \
--network-endpoint-type=private-service-connect \
--psc-target-service="${TARGET_SERVICE}" \
--region="${RUNTIME_LOCATION}" \
--project="${PROJECT_ID}" \
--network="${NETWORK_NAME}" \
--subnet="${SUBNET_NAME}"
```

Step 7d: configure the regional internal load balancer. Reserve an internal IPv4 address and view it:

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud compute addresses create ADDRESS_NAME \
--ip-version=IPV4 --subnet="${SUBNET_NAME}" \
--region="${RUNTIME_LOCATION}" --project="${PROJECT_ID}"
```

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud compute addresses describe ADDRESS_NAME \
--format="get(address)" --region="${RUNTIME_LOCATION}" --project="${PROJECT_ID}"
```

Create the backend service and add the NEG:

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud compute backend-services create BACKEND_SERVICE_NAME \
--load-balancing-scheme=INTERNAL_MANAGED \
--protocol=HTTPS \
--region="${RUNTIME_LOCATION}" \
--project="${PROJECT_ID}"
```

Adapted (not in the official docs): `--network-endpoint-group-region="${RUNTIME_LOCATION}"` is added so gcloud does not prompt for the NEG region (it prompts only in interactive mode). Also, shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud compute backend-services add-backend BACKEND_SERVICE_NAME \
--network-endpoint-group="${NEG_NAME}" \
--network-endpoint-group-region="${RUNTIME_LOCATION}" \
--region="${RUNTIME_LOCATION}" \
--project="${PROJECT_ID}"
```

Create a self-managed SSL certificate resource (needs local PEM certificate and private key files).

Adapted (not in the official docs): added the missing `\` line continuation after `--private-key LB_PRIVATE_KEY`. Also, shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud compute ssl-certificates create CERTIFICATE \
--certificate LB_CERT \
--private-key LB_PRIVATE_KEY \
--region="${RUNTIME_LOCATION}" --project="${PROJECT_ID}"
```

Adapted (not in the official docs): `$RUNTIME_REGION` changed to `$RUNTIME_LOCATION` (the variable the first provisioning step defines), and the default service is `BACKEND_SERVICE_NAME`, the backend service created above. Also, shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud compute url-maps create URL_MAP_NAME \
--default-service=BACKEND_SERVICE_NAME \
--region="${RUNTIME_LOCATION}" \
--project="${PROJECT_ID}"
```

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud compute target-https-proxies create PROXY_NAME \
--url-map=URL_MAP_NAME \
--ssl-certificates=CERTIFICATE \
--region="${RUNTIME_LOCATION}" --project="${PROJECT_ID}"
```

Adapted (not in the official docs): `$RUNTIME_REGION` changed to `$RUNTIME_LOCATION` (both occurrences of the region flags). Also, shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud compute forwarding-rules create FWD_RULE \
--load-balancing-scheme=INTERNAL_MANAGED \
--address=ADDRESS_NAME \
--target-https-proxy=PROXY_NAME \
--ports=443 \
--target-https-proxy-region="${RUNTIME_LOCATION}" \
--region="${RUNTIME_LOCATION}" \
--project="${PROJECT_ID}" \
--network="${NETWORK_NAME}" \
--subnet="${SUBNET_NAME}"
```

The source gives no DNS step for internal routing. Clients inside your VPC network can call the internal load balancer IP (`gcloud compute addresses describe ADDRESS_NAME` above) with the environment group hostname in the `Host` header, in the same way as TLS option #1 on accessing-internal-proxies.md in the `apigee-provisioning` category. For a certificate issued for the environment group hostname rather than the IP, that page uses curl's `--resolve` form with the hostname and the load balancer IP.

## Options / Props

| Name | Description |
|------|-------------|
| `NEG_NAME` | Name for the network endpoint group. |
| `NETWORK_NAME` | Optional. Network in which the NEG is created; if omitted, the `default` project network is used. If you specify `--network` you must also specify `--subnet`. |
| `SUBNET_NAME` | Subnet used for private connectivity to the producer. The subnet can be small: the PSC NEG needs only one IP from it, and only one PSC NEG is needed per region for Apigee. The subnet can be shared with VMs or other entities. If not specified, network endpoints may belong to any subnetwork in the NEG's region. |
| `TARGET_SERVICE` | The service attachment to connect to, for example `projects/bfac7497a40c32a12p-tp/regions/us-west1/serviceAttachments/apigee-us-west1-crw7`. Taken from the `serviceAttachment` field of the instance response. |
| `PROJECT_ID` (NEG) | The project already associated with your Apigee organization, or a project included in the `consumerAcceptList` when the runtime instance was created. |
| `CERTIFICATE` / `LB_CERT` / `LB_PRIVATE_KEY` | Certificate resource name; path to the PEM certificate file; path to the PEM private key file. |

## Notes

- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/get-started/install-cli (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Restrictions from the source: the global external HTTP(S) load balancer (classic) is not supported for this configuration; limits apply to the number of Google Cloud projects that can connect to an Apigee instance through PSC and to the number of PSC NEG connections per project (see Private Service Connect Limits in the source); if a project is removed from `consumerAcceptList`, its existing PSC NEGs keep working but new NEGs are rejected, so delete existing NEGs when removing a project, or recreate the Apigee instance (which recreates the service attachment).
- The project ID used to create the Apigee organization always appears in `consumerAcceptList`.
- Google-managed certificates are not supported by the internal regional load balancer.
- Source inconsistency: this section's headings are labelled "Step 7a" to "Step 7d" although the page's routing step is Step 8, and the source's `TARGET_SERVICE` note links to the NEG step as "this step". Labels are copied as written.
- Corrected from the official docs: `$RUNTIME_REGION` is used in the proxy-only subnet, URL map and forwarding rule commands but only `RUNTIME_LOCATION` is defined; changed to `$RUNTIME_LOCATION`.
- Corrected from the official docs: the NEG command in the source lacks `\` continuations after `--project=$PROJECT_ID` and `--network=$NETWORK_NAME`; the SSL certificate command lacks one after `--private-key LB_PRIVATE_KEY`; the continuations are added.
- The source's proxy-only subnet range `100.0.0.0/24` and the name `testproxyonlysubnet` are copied as written.
- Omitted from the source: the two repeated instance responses (same as option 1) and Console steps; the no data residency requests are shown, data residency differs only by host (`https://REGIONAL_ENDPOINT`).
- Flags checked against the gcloud 593.0.0 help for `gcloud compute networks subnets create`, `gcloud compute network-endpoint-groups create`, `gcloud compute addresses create`, `gcloud compute addresses describe`, `gcloud compute backend-services create`, `gcloud compute backend-services add-backend`, `gcloud compute ssl-certificates create`, `gcloud compute url-maps create`, `gcloud compute target-https-proxies create` and `gcloud compute forwarding-rules create`.
- Corrected from the official docs: the `add-backend` command passes no `--network-endpoint-group-region`. The gcloud 593.0.0 help says of that flag: "Region of the network endpoint group to add to the backend service. If not specified, you might be prompted to select a region (interactive mode only)." `--network-endpoint-group-region="${RUNTIME_LOCATION}"`, the region the NEG is created in, is added.
- Corrected from the official docs: the URL map command uses `--default-service=DEFAULT_BACKEND_SERVICE_NAME`, a name never created on the page, although the source says "A URL map must reference a default backend service. Set the backend service you just created as the default."; `BACKEND_SERVICE_NAME` is used.
- Distance lines: Private Service Connect and proxy-only subnets are covered by `gcp-networking`; load balancers and certificates by `gcp-load-balancing`; Compute Engine commands by `gcp-compute`.

## Related

- [install-cli-routing-psc-external.md](./install-cli-routing-psc-external.md)
- [install-cli-routing-mig.md](./install-cli-routing-mig.md)
- [install-cli-deploy-sample-proxy.md](./install-cli-deploy-sample-proxy.md)
