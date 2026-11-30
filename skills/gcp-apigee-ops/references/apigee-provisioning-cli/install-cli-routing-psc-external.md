---
source: https://docs.cloud.google.com/apigee/docs/api-platform/get-started/install-cli
---

# Provision Apigee with the CLI: external routing with Private Service Connect

Step 8 (external access) of the command-line provisioning with VPC peering. You use Private Service Connect (PSC) to connect Apigee and VPCs you control, with a PSC network endpoint group (NEG) behind either a global external HTTP(S) load balancer (`EXTERNAL_MANAGED`) or a regional external HTTP(S) load balancer. This page applies to **Apigee**, but not to **Apigee hybrid**; Apigee Edge is documented separately. Data residency: replace `https://apigee.googleapis.com` with `https://REGIONAL_ENDPOINT`, the regional endpoint required to support data residency.

## Signature / Usage

`AUTH`, `PROJECT_ID` and `RUNTIME_LOCATION` are set in install-cli-prerequisites.md.

With data residency, send each Apigee API request on this page to `https://REGIONAL_ENDPOINT/v1/...` instead of `https://apigee.googleapis.com/v1/...`, the same regional endpoint you used to create the organization (`REGIONAL_ENDPOINT` is the regional endpoint required to support data residency; see the organization step).

### Get the service attachment (both variants)

Make sure the variables from the first provisioning step are set. Get the service attachment from the instance (the `serviceAttachment` value is in the response):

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
      "serviceAttachment": "projects/bfac7497a40c32a12p-tp/regions/us-west1/serviceAttachments/apigee-us-west1-crw7"
    }
  ]
}
```

### Global external load balancer

Create a PSC NEG that points to the service attachment:

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud compute network-endpoint-groups create NEG_NAME \
    --network-endpoint-type=private-service-connect \
    --psc-target-service=TARGET_SERVICE \
    --region="${RUNTIME_LOCATION}" \
    --network=NETWORK_NAME \
    --subnet=SUBNET_NAME \
    --project="${PROJECT_ID}"
```

Reserve a global external IPv4 address and view it:

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud compute addresses create ADDRESS_NAME \
    --ip-version=IPV4 --global --project="${PROJECT_ID}"
```

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud compute addresses describe ADDRESS_NAME \
    --format="get(address)" --global --project="${PROJECT_ID}"
```

Create the backend service, add the NEG, and create the URL map:

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud compute backend-services create BACKEND_SERVICE_NAME \
    --load-balancing-scheme=EXTERNAL_MANAGED \
    --protocol=HTTPS \
    --global --project="${PROJECT_ID}"
```

Adapted (not in the official docs): `--network-endpoint-group-region` takes `"${RUNTIME_LOCATION}"`, the region the NEG was created in, instead of a separate `REGION` placeholder. Also, shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud compute backend-services add-backend BACKEND_SERVICE_NAME \
    --network-endpoint-group=NEG_NAME \
    --network-endpoint-group-region="${RUNTIME_LOCATION}" \
    --global --project="${PROJECT_ID}"
```

Adapted (not in the official docs): the default service is `BACKEND_SERVICE_NAME`, the backend service created above. Also, shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud compute url-maps create URL_MAP_NAME \
    --default-service=BACKEND_SERVICE_NAME \
    --global --project="${PROJECT_ID}"
```

Create an SSL certificate resource (Google-managed, recommended, needs a domain; or self-managed with local PEM files). Use the environment group hostname (`ENV_GROUP_HOSTNAME`, set in install-cli-instance-environment.md) as `DOMAIN`, or use a self-managed certificate issued for that hostname: the domain list of an existing Google-managed certificate cannot be changed (google-managed-certs.md in `gcp-load-balancing`).

Adapted (not in the official docs): `--global` is added so the certificate is created as a global resource for the global load balancer (without `--global` or `--region`, gcloud may prompt for a region). Also, shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud compute ssl-certificates create CERTIFICATE \
    --domains DOMAIN --global --project="${PROJECT_ID}"
```

Adapted (not in the official docs): `--global` is added so the certificate is created as a global resource for the global load balancer (without `--global` or `--region`, gcloud may prompt for a region). Also, shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud compute ssl-certificates create CERTIFICATE \
    --certificate LB_CERT \
    --private-key LB_PRIVATE_KEY --global --project="${PROJECT_ID}"
```

Create the target HTTPS proxy and the forwarding rule:

Adapted (not in the official docs): `--global` is added so the target HTTPS proxy is created as a global resource, like the other components of the global load balancer. Also, shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud compute target-https-proxies create PROXY_NAME \
    --url-map=URL_MAP_NAME \
    --ssl-certificates=CERTIFICATE --global --project="${PROJECT_ID}"
```

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud compute forwarding-rules create FWD_RULE \
    --load-balancing-scheme=EXTERNAL_MANAGED \
    --network-tier=PREMIUM \
    --address=ADDRESS_NAME \
    --target-https-proxy=PROXY_NAME \
    --ports=443 \
    --global --project="${PROJECT_ID}"
```

Point your domain at the load balancer. The source gives this as an "Important step" in the managed instance group option: "Go to the site, DNS host, or ISP where your DNS records are managed, and make sure your domain's DNS record resolves to the IP address of the Google Cloud load balancer." Here that is the address returned by `gcloud compute addresses describe ADDRESS_NAME` above, and the record is for `DOMAIN`, the environment group hostname used for the certificate, so that the certificate, the DNS A record and the environment group hostname match; the test call in install-cli-deploy-sample-proxy.md sends requests to `https://ENV_GROUP_HOSTNAME/...`. A Google-managed certificate becomes `ACTIVE` only after it is attached to the target HTTPS proxy and the domain's DNS points to the load balancer, so check its status after the DNS change:

Snippet taken from https://docs.cloud.google.com/apigee/docs/api-platform/get-started/install-cli (managed instance group option, Step 8d).

Adapted (not in the official docs): the certificate name is `CERTIFICATE`, the name used on this page, instead of `$CERTIFICATE_NAME`, and `--project="${PROJECT_ID}"` is added, as on the other commands on this page.

```bash
gcloud compute ssl-certificates describe CERTIFICATE \
 --global \
 --format="get(name,managed.status, managed.Status)" \
 --project="${PROJECT_ID}"
```

### Regional external load balancer

Create a proxy-only subnet (one time only per Google Cloud project for any Envoy-based regional load balancer):

Adapted (not in the official docs): the proxy-only subnet is named `PROXY_ONLY_SUBNET_NAME` instead of `SUBNET_NAME`, so that `SUBNET_NAME` names the NEG subnet in both variants. Also, shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud compute networks subnets create PROXY_ONLY_SUBNET_NAME \
      --purpose=REGIONAL_MANAGED_PROXY --role=ACTIVE \
      --region="${RUNTIME_LOCATION}" --network=NETWORK_NAME \
      --range=100.0.0.0/24 --project="${PROJECT_ID}"
```

Get the service attachment (same request as above), then create the NEG in the same network as the proxy-only subnet and the forwarding rule (`NETWORK_NAME`), with `SUBNET_NAME`, a subnet of that network in `RUNTIME_LOCATION` other than the proxy-only subnet:

Adapted (not in the official docs): `--network=NETWORK_NAME` and `--subnet=SUBNET_NAME` are added, as in the global variant's NEG command. Also, shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud compute network-endpoint-groups create NEG_NAME \
    --network-endpoint-type=private-service-connect \
    --psc-target-service=TARGET_SERVICE \
    --region="${RUNTIME_LOCATION}" \
    --network=NETWORK_NAME \
    --subnet=SUBNET_NAME \
    --project="${PROJECT_ID}"
```

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud compute backend-services create BACKEND_SERVICE_NAME \
  --load-balancing-scheme=EXTERNAL_MANAGED \
  --protocol=HTTPS \
  --region="${RUNTIME_LOCATION}"  \
  --project="${PROJECT_ID}"
```

Adapted (not in the official docs): `--network-endpoint-group-region="${RUNTIME_LOCATION}"` is added so gcloud does not prompt for the NEG region (it prompts only in interactive mode). Also, shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud compute backend-services add-backend BACKEND_SERVICE_NAME \
  --network-endpoint-group=NEG_NAME \
  --network-endpoint-group-region="${RUNTIME_LOCATION}" \
  --region="${RUNTIME_LOCATION}"  \
  --project="${PROJECT_ID}"
```

Adapted (not in the official docs): the default service is `BACKEND_SERVICE_NAME`, the backend service created above. Also, shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud compute url-maps create URL_MAP_NAME \
  --default-service=BACKEND_SERVICE_NAME \
  --region="${RUNTIME_LOCATION}"  \
  --project="${PROJECT_ID}"
```

Self-managed SSL certificate (Google-managed certificates are not supported here), target HTTPS proxy, address and forwarding rule (the network tier must be `STANDARD`). `LB_CERT` should be a certificate issued for the environment group hostname (`ENV_GROUP_HOSTNAME`):

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud compute ssl-certificates create CERTIFICATE \
  --certificate LB_CERT \
  --private-key LB_PRIVATE_KEY --region="${RUNTIME_LOCATION}" \
  --project="${PROJECT_ID}"
```

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud compute target-https-proxies create PROXY_NAME \
  --url-map=URL_MAP_NAME --region="${RUNTIME_LOCATION}" \
  --ssl-certificates=CERTIFICATE --project="${PROJECT_ID}"
```

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud compute addresses create ADDRESS_NAME \
      --region="${RUNTIME_LOCATION}" --network-tier=STANDARD \
      --project="${PROJECT_ID}"
```

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud compute addresses describe ADDRESS_NAME \
      --format="get(address)" --region="${RUNTIME_LOCATION}" \
      --project="${PROJECT_ID}"
```

Adapted (not in the official docs): `--network=NETWORK_NAME` is added: for a regional `EXTERNAL_MANAGED` forwarding rule gcloud uses the `default` network when it is omitted, while the proxy-only subnet was created in `NETWORK_NAME`. Also, shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud compute forwarding-rules create FWD_RULE \
  --load-balancing-scheme=EXTERNAL_MANAGED \
  --network=NETWORK_NAME \
  --network-tier=STANDARD \
  --address=ADDRESS_NAME \
  --target-https-proxy=PROXY_NAME \
  --ports=443  --region="${RUNTIME_LOCATION}" \
  --target-https-proxy-region="${RUNTIME_LOCATION}" --project="${PROJECT_ID}"
```

Point your domain at the load balancer, as in the global variant: make sure the DNS record of the environment group hostname (`ENV_GROUP_HOSTNAME`) resolves to the regional address returned by `gcloud compute addresses describe ADDRESS_NAME` above. With `LB_CERT` issued for that hostname, clients calling `https://ENV_GROUP_HOSTNAME/...` can verify the certificate.

## Options / Props

| Name | Description |
|------|-------------|
| `NEG_NAME` | Name for the network endpoint group. |
| `TARGET_SERVICE` | The service attachment to connect to; use the `serviceAttachment` value returned by the instance request, for example `projects/bfac7497a40c32a12p-tp/regions/us-west1/serviceAttachments/apigee-us-west1-crw7`. |
| `NETWORK_NAME` | Optional. Network in which the NEG or proxy-only subnet is created; if omitted, the `default` project network is used. If you specify `--network` for the NEG you must also specify `--subnet`. In the regional variant the NEG, the proxy-only subnet and the forwarding rule use the same network. |
| `SUBNET_NAME` | NEG subnet (both variants): subnet for private connectivity to the producer; it needs only one IP and only one PSC NEG is needed per region for Apigee. In the regional variant it is a subnet of `NETWORK_NAME` in `RUNTIME_LOCATION`, not the proxy-only subnet (whose addresses are reserved for the load balancer's Envoy proxies). |
| `PROXY_ONLY_SUBNET_NAME` | Regional variant: the name of the proxy-only subnet (`SUBNET_NAME` in the source). |
| `PROJECT_ID` | The project already associated with your Apigee organization, or a project in the `consumerAcceptList` given when the runtime instance was created. |
| `DOMAIN` | Domain name of your load balancer (Google-managed certificate). Use the environment group hostname (`ENV_GROUP_HOSTNAME`) and point its DNS A record at the load balancer address. |
| `LB_CERT` / `LB_PRIVATE_KEY` | Paths to the PEM certificate and private key files of a self-managed certificate. |
| `FWD_RULE` / `PROXY_NAME` / `URL_MAP_NAME` | Names of the forwarding rule, target HTTPS proxy and URL map. The URL map's default service (used when no host rule matches the requested hostname) is `BACKEND_SERVICE_NAME`. |

## Notes

- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/get-started/install-cli (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Exposure: these configurations make the Apigee ingress reachable from external clients through a public load balancer address ("send API proxy requests from any network-enabled machine").
- Recommended for data residency: PSC "with a **regional external load balancer** and a **self-managed SSL certificate**".
- Restrictions: the global external HTTP(S) load balancer (classic) is not supported for this configuration; limits apply to the number of projects that can connect to an Apigee instance through PSC and to PSC NEG connections per project; if a project is removed from `consumerAcceptList`, existing PSC NEGs in it keep working but new NEGs are rejected, so delete existing NEGs or recreate the Apigee instance (which recreates the service attachment).
- In the global variant the PSC NEG is regional while all other load balancing components are global. Using Google-managed certificates is recommended because Google Cloud obtains, manages and renews them.
- Source inconsistency: the regional external LB self-managed certificate note reads "Google-managed certificates are not supported by the internal regional load balancer", copied from the internal section; it appears in the regional external section of the source.
- Adapted from the official docs: the source's global NEG command passes `--network=NETWORK_NAME` / `--subnet=SUBNET_NAME`, while its regional NEG command passes neither, although its regional proxy-only subnet and (on this page) forwarding rule use `NETWORK_NAME`. The regional NEG command adds both flags so the NEG is in the load balancer's network. The source's global-variant `NETWORK_NAME` description says: "(Optional) Name of the network in which the NEG is created. If you omit this parameter, the `default` project network is used." The gcloud 593.0.0 help for `gcloud compute network-endpoint-groups create` says of both flags: "For Private Service Connect NEGs, you can optionally specify --network and --subnet if --psc-target-service points to a published service." (the first paragraph of the same `--network` help also says the field "cannot be set for NEGs with networkEndpointType set to SERVERLESS or PRIVATE_SERVICE_CONNECT"; the source's global variant and the later paragraph both pass it for a PSC NEG, and gcloud 593.0.0 parses the command). `SUBNET_NAME` is not the proxy-only subnet: the proxy-only subnets page (https://docs.cloud.google.com/load-balancing/docs/proxy-only-subnets, retrieved 2026-11-17; see `gcp-load-balancing`) describes a proxy-only subnet as a pool of IP addresses reserved exclusively for the Envoy proxies of Envoy-based load balancers. The source's regional proxy-only subnet placeholder `SUBNET_NAME` is renamed `PROXY_ONLY_SUBNET_NAME`, so that `SUBNET_NAME` is the NEG subnet in both variants.
- Omitted from the source: repeated instance responses, the data residency variants of the instance request (differ only by host: `https://REGIONAL_ENDPOINT`) and Console steps. Flags checked against the gcloud 593.0.0 help for `gcloud compute network-endpoint-groups create`, `gcloud compute networks subnets create`, `gcloud compute addresses create`, `gcloud compute addresses describe`, `gcloud compute backend-services create`, `gcloud compute backend-services add-backend`, `gcloud compute url-maps create`, `gcloud compute ssl-certificates create`, `gcloud compute target-https-proxies create` and `gcloud compute forwarding-rules create`.
- Corrected from the official docs: the regional variant's `add-backend` command passes no `--network-endpoint-group-region`, and the global variant passes `--network-endpoint-group-region=REGION`. The gcloud 593.0.0 help says of that flag: "Region of the network endpoint group to add to the backend service. If not specified, you might be prompted to select a region (interactive mode only)." Both commands pass `"${RUNTIME_LOCATION}"`, the region the NEG is created in.
- Corrected from the official docs: in the global variant, `gcloud compute ssl-certificates create` (both forms) and `gcloud compute target-https-proxies create` have neither `--global` nor `--region`; the gcloud 593.0.0 help says of `--region` for both commands "If not specified, you might be prompted to select a region (interactive mode only)." `--global` is added.
- Corrected from the official docs: the regional `EXTERNAL_MANAGED` forwarding rule has no `--network`; the gcloud 593.0.0 help for `gcloud compute forwarding-rules create` says of `--network` (for `--load-balancing-scheme=EXTERNAL_MANAGED (regional)`) "If this field is not specified, the default network is used." `--network=NETWORK_NAME`, the network of the proxy-only subnet, is added.
- Corrected from the official docs: the URL map commands use `--default-service=DEFAULT_BACKEND_SERVICE_NAME`, a name never created on the page, although the source says "A URL map must reference a default backend service. Set the backend service you just created as the default."; `BACKEND_SERVICE_NAME` is used.
- Adapted from the official docs: the source's PSC external options reserve a public address but give no DNS step; the step is taken from the source's managed instance group option ("**Important step:** Go to the site, DNS host, or ISP where your DNS records are managed, and make sure your domain's DNS record resolves to the IP address of the Google Cloud load balancer.", linking https://cloud.google.com/load-balancing/docs/ssl-certificates/google-managed-certs#update-dns) and added to both variants. The same option notes "You can create multiple DNS A records for your environment group hostnames that all point to the same load balancer IP address." The `ACTIVE` condition for a Google-managed certificate (attached to a target proxy and DNS pointing to the load balancer) is from https://docs.cloud.google.com/load-balancing/docs/ssl-certificates/google-managed-certs (retrieved 2026-11-17; google-managed-certs.md in `gcp-load-balancing`).
- Distance lines: PSC and proxy-only subnets by `gcp-networking`; load balancers and certificates by `gcp-load-balancing`; Compute Engine commands by `gcp-compute`.

## Related

- [install-cli-routing-psc-internal.md](./install-cli-routing-psc-internal.md)
- [install-cli-routing-mig.md](./install-cli-routing-mig.md)
- [install-cli-deploy-sample-proxy.md](./install-cli-deploy-sample-proxy.md)
