---
source: https://docs.cloud.google.com/apigee/docs/api-platform/get-started/install-cli
---

# Provision Apigee with the CLI: routing with internal VPC and external MIG

Step 8 of the command-line provisioning with VPC peering. Step 8 configures northbound (client to Apigee) traffic. This page covers the access type overview, internal routing with VPC peering, and external routing with a managed instance group (MIG) behind a global load balancer (steps 8a to 8f). Private Service Connect routing is on a separate page. This page applies to **Apigee**, but not to **Apigee hybrid**; Apigee Edge is documented separately.

## Signature / Usage

`AUTH` and `PROJECT_ID` are set in install-cli-prerequisites.md.

With data residency, send each Apigee API request on this page to `https://REGIONAL_ENDPOINT/v1/...` instead of `https://apigee.googleapis.com/v1/...`, the same regional endpoint you used to create the organization (`REGIONAL_ENDPOINT` is the regional endpoint required to support data residency; see the organization step).

### Internal routing (VPC)

For internal clients you can choose TLS termination or not:

- TLS option 1: create a MIG (steps 8a, 8b and 8c of the external MIG section below), then create and configure an internal HTTP(S) load balancer (ILB) and attach the MIG to the ILB backend service, as explained in "Set up Internal HTTP(S) Load Balancing with VM instance group backends". Specify `HTTPS` as the protocol and provide an SSL certificate so the load balancer can communicate with the Apigee backend. You have full control over the CA certificates used with the ILB.
- TLS option 2: use the internal default fully qualified domain name and the internal load balancer IP of the Apigee instance. Recommended only for testing, not production; Apigee-created self-signed certificates are used and you cannot change them.
- Non-TLS option: invoke API proxies by bypassing TLS certificate validation, for example with the `curl` option `-k`; TLS remains active during the connection. Accessing the Apigee ingress over plain HTTP on port 80 is not supported, similar to Apigee hybrid.

To test, see "Calling an API proxy with internal-only access" (https://docs.cloud.google.com/apigee/docs/api-platform/get-started/accessing-internal-proxies).

### External routing (MIG): step 8a

Enable Private Google Access for a subnet of your VPC network (see "Enabling Private Google Access"). For multi-region, do this once for each region.

### Step 8b: Set up environment variables

```bash
MIG_NAME=apigee-mig-MIG_NAME   # You can choose a different name if you like
VPC_NAME=default       # If you are using a shared VPC, use the shared VPC name
VPC_SUBNET=default     # Private Google Access must be enabled for this subnet
REGION=RUNTIME_REGION        # The same region as your Apigee runtime instance
APIGEE_ENDPOINT=APIGEE_INSTANCE_IP     # See the tip below for details on getting this IP address value
```

Get the Apigee instance IP address with the Instances API (the instance IP is the value of the `host` field):

```bash
curl -i -X GET -H "Authorization: Bearer $AUTH" \
  "https://apigee.googleapis.com/v1/organizations/$PROJECT_ID/instances"
```

```text
{
"instances": [
  {
    "name": "my-runtime-instance",
    "location": "us-west1",
    "host": "10.16.0.2",
    "port": "443"
  },
  ...
]
}
```

### Step 8c: Create a managed instance group

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud compute instance-templates create "${MIG_NAME}" \
--project "${PROJECT_ID}" \
--region "${REGION}" \
--network "${VPC_NAME}" \
--subnet "${VPC_SUBNET}" \
--tags=https-server,apigee-mig-proxy,gke-apigee-proxy \
--machine-type e2-medium --image-family debian-12 \
--image-project debian-cloud --boot-disk-size 20GB \
--no-address \
--metadata ENDPOINT="${APIGEE_ENDPOINT},startup-script-url=gs://apigee-5g-saas/apigee-envoy-proxy-release/latest/conf/startup-script.sh"
```

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud compute instance-groups managed create "${MIG_NAME}" \
--project "${PROJECT_ID}" --base-instance-name apigee-mig \
--size 2 --template "${MIG_NAME}" --region "${REGION}"
```

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud compute instance-groups managed set-autoscaling "${MIG_NAME}" \
--project "${PROJECT_ID}" --region "${REGION}" --max-num-replicas 3 \
--target-cpu-utilization 0.75 --cool-down-period 90
```

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud compute instance-groups managed set-named-ports "${MIG_NAME}" \
--project "${PROJECT_ID}" --region "${REGION}" --named-ports https:443
```

### Step 8d: Create an SSL certificate and key for the load balancer

Create the credentials once (single or multi region). The example creates a Google-managed SSL certificate:

```bash
CERTIFICATE_NAME=YOUR_CERT_NAME
DOMAIN_HOSTNAME=YOUR_DOMAIN_HOSTNAME
```

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud compute ssl-certificates create "${CERTIFICATE_NAME}" \
  --domains="${DOMAIN_HOSTNAME}" \
  --project "${PROJECT_ID}" \
  --global
```

Check the provisioning status (it can take up to an hour). A Google-managed certificate stays `PROVISIONING` until it is attached to the target HTTPS proxy (step 8e) and the DNS record for the domain points to the load balancer IP (step 8f), so check again after step 8f:

Adapted (not in the official docs): `--project "${PROJECT_ID}"` is added, as on the `create` command. Also, shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud compute ssl-certificates describe "${CERTIFICATE_NAME}" \
 --project "${PROJECT_ID}" \
 --global \
 --format="get(name,managed.status, managed.Status)"
```

### Step 8e: Create a global load balancer

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud compute health-checks create https HEALTH_CHECK_NAME \
--project "${PROJECT_ID}" --port 443 --global \
--request-path /healthz/ingress
```

Optional auto-healing for the MIG:

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud compute instance-groups managed update "${MIG_NAME}" \
--health-check HEALTH_CHECK_NAME \
--initial-delay 300 \
--region "${REGION}" \
--project "${PROJECT_ID}"
```

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud compute backend-services create PROXY_BACKEND_NAME \
--project "${PROJECT_ID}" \
--protocol HTTPS \
--health-checks HEALTH_CHECK_NAME \
--port-name https \
--timeout 302s \
--connection-draining-timeout 300s \
--global
```

Add the MIG to the backend service (for multi-region, repeat for each region's MIG with the matching `REGION` and `MIG_NAME`):

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud compute backend-services add-backend PROXY_BACKEND_NAME \
--project "${PROJECT_ID}" --instance-group "${MIG_NAME}" \
--instance-group-region "${REGION}" \
--balancing-mode UTILIZATION --max-utilization 0.8 --global
```

Adapted (not in the official docs): `--global` is added so the URL map is created as a global resource for the global load balancer (without `--global` or `--region`, gcloud may prompt for a region). Also, shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud compute url-maps create MIG_PROXY_MAP_NAME \
--project "${PROJECT_ID}" --default-service PROXY_BACKEND_NAME --global
```

Adapted (not in the official docs): `--global` is added so the target HTTPS proxy is created as a global resource for the global load balancer (without `--global` or `--region`, gcloud may prompt for a region). Also, shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud compute target-https-proxies create MIG_HTTPS_PROXY_NAME \
--project "${PROJECT_ID}" --url-map MIG_PROXY_MAP_NAME \
--ssl-certificates "${CERTIFICATE_NAME}" --global
```

### Step 8f: Get a reserved IP address and create firewall rules

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud compute addresses create ADDRESSES_NAME \
--project "${PROJECT_ID}" \
--ip-version=IPV4 \
--global
```

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud compute forwarding-rules create FORWARDING_RULE_NAME \
--project "${PROJECT_ID}" --address ADDRESSES_NAME --global \
--target-https-proxy MIG_HTTPS_PROXY_NAME --ports 443
```

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud compute addresses describe ADDRESSES_NAME \
--project "${PROJECT_ID}" --format="get(address)" --global
```

Point your domain's DNS record at the returned IP address (the source marks this an important step). Then create the firewall rule:

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud compute firewall-rules create FIREWALL_RULE_NAME \
--description "Allow incoming from GLB on TCP port 443 to Apigee Proxy" \
--project "${PROJECT_ID}" --network "${VPC_NAME}" --allow=tcp:443 \
--source-ranges=130.211.0.0/22,35.191.0.0/16 --target-tags=gke-apigee-proxy
```

## Options / Props

### Northbound access types (Step 8)

| Access type | Description |
|-------------|-------------|
| Internal with VPC peering | Allow only internal access to your API proxies. Create a new VM inside the network and send requests to an API proxy from it. |
| External with MIG | Allow external access using a MIG that sends API traffic from a global load balancer's backend service to Apigee. Apigee is only able to connect to the peered VPC. Requests can come from any network-enabled machine. |
| Internal with Private Service Connect | Internal access from any of your Google Cloud projects through a service endpoint or a regional internal load balancer to a service attachment. |
| External with Private Service Connect | External access through a global or regional external load balancer to a service attachment. Recommended for data residency: PSC with a regional external load balancer and a self-managed SSL certificate. |

### MIG variables

| Name | Description |
|------|-------------|
| `MIG_NAME` | Name of the MIG (the source uses `apigee-mig-MIG_NAME`). |
| `VPC_NAME` | VPC name (`default`); for a shared VPC use the shared VPC name. |
| `VPC_SUBNET` | Subnet (`default`); Private Google Access must be enabled for it. |
| `REGION` | The same region as your Apigee runtime instance. |
| `APIGEE_ENDPOINT` | Apigee instance IP address (the `host` field of the instance). |
| `DOMAIN_HOSTNAME` | A valid registered domain hostname, for example `foo.example.com`; later update the DNS A record to the load balancer's IP. |

## Notes

- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/get-started/install-cli (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- External MIG routing exposes the Apigee ingress to external clients through a public global load balancer and a firewall rule that allows TCP 443 from the Google Load Balancing ranges `130.211.0.0/22` and `35.191.0.0/16` (the health check source ranges) to the MIG tag `gke-apigee-proxy`. The instance template uses `--no-address` (no external IP on the VMs).
- Internal VPC routing: `curl -k` disables certificate verification (the source says TLS remains active). Option 2 uses Apigee-created self-signed certificates and is for testing only.
- Multi-region: the provisioning UI allows only one MIG on the global load balancer. For multi-region you must use these command line steps and create one MIG per region (repeat steps 8b and 8c, and 8a for each region), and add each MIG to the backend service.
- These VMs are managed by you, not by Apigee: "You are responsible for scaling, patching, and maintaining these VMs. Apigee only provides the startup script used to configure the VMs to route traffic." A regional MIG with e2-medium instances can support a maximum of 6 Gbps; consider upsizing the VM or increasing replicas for more throughput.
- The backend service `--timeout 302s`: Apigee's ingress (internal load balancer) has a default 300 seconds timeout, so 302 seconds lets long-running transactions complete; a lower value such as 60 seconds may cause 502 responses.
- Certificate options: your own CA certificate, a Google-managed certificate, or a self-signed certificate (not recommended for production). One DNS A record per hostname is fine; you can create multiple A records for the environment group hostnames pointing to the same load balancer IP. If `--global` is rejected on `health-checks create` with `ERROR: unrecognized arguments: --global,`, the source says to run `gcloud components update`.
- Source inconsistency: `REGION=RUNTIME_REGION` is a placeholder for the region name; the install steps elsewhere use `RUNTIME_LOCATION` for the same region.
- Omitted from the source: the Private Service Connect sections (see the PSC pages), the data residency variant of the Step 8b instances request (differs only by host: `https://REGIONAL_ENDPOINT`) and Console steps. Flags checked against the gcloud 593.0.0 help for `gcloud compute instance-templates create`, `gcloud compute instance-groups managed create`, `set-autoscaling`, `set-named-ports` and `update`, `gcloud compute ssl-certificates create` and `describe`, `gcloud compute health-checks create https`, `gcloud compute backend-services create` and `add-backend`, `gcloud compute url-maps create`, `gcloud compute target-https-proxies create`, `gcloud compute addresses create` and `describe`, `gcloud compute forwarding-rules create` and `gcloud compute firewall-rules create`.
- Corrected from the official docs: `gcloud compute url-maps create` and `gcloud compute target-https-proxies create` have neither `--global` nor `--region`; the gcloud 593.0.0 help says of `--region` for both commands "If not specified, you might be prompted to select a region (interactive mode only)." `--global` is added, as on the other global load balancer commands. The certificate `describe` command also gets `--project "${PROJECT_ID}"`.
- Adapted from the official docs: the source says only that the certificate can take up to an hour to provision. A Google-managed certificate becomes `ACTIVE` once it is attached to a target proxy and the domain's DNS points to the load balancer (https://docs.cloud.google.com/load-balancing/docs/ssl-certificates/google-managed-certs; covered by `gcp-load-balancing`), so the status check is meaningful after step 8f.
- Provisioning is complete after step 8f; continue with deploying the sample proxy.
- Distance lines: Cloud Load Balancing, SSL certificates and health checks are covered by `gcp-load-balancing`; Compute Engine MIG commands by `gcp-compute`; VPC and Private Google Access by `gcp-networking`; calling proxies by `gcp-apigee`.

## Related

- [install-cli-instance-environment.md](./install-cli-instance-environment.md)
- [install-cli-routing-psc-internal.md](./install-cli-routing-psc-internal.md)
- [install-cli-routing-psc-external.md](./install-cli-routing-psc-external.md)
- [install-cli-deploy-sample-proxy.md](./install-cli-deploy-sample-proxy.md)
