---
source: https://docs.cloud.google.com/vmware-engine/docs/networking/workload-internet-access
---

# Configure internet access for workload VMs

Internet access for VMware workloads in Google Cloud VMware Engine is configured per region, through a network policy. Internet-bound traffic from workload VMs can leave through Google Cloud's internet edge (the VMware Engine internet access service), through an on-premises connection, or through a consumer VPC network. The internet access service is disabled by default.

## Signature / Usage

### Enable the internet access service in a region

Requires admin access to VMware Engine and an edge services CIDR range (RFC 1918, `/26`, no overlap with other VMware Engine, VPC or on-premises ranges). The source also shows the Console steps and the Python sample (`google-cloud-vmwareengine`).

Adapted (not in the official docs): the source writes `locations/LOCATIONS/` in the network path, which is not a placeholder defined on the page; a standard VMware Engine network is global, so the network path is `locations/global/` while `--location` stays the policy's region.

```bash
gcloud vmware network-policies create NETWORK_POLICY_NAME \
    --vmware-engine-network projects/PROJECT_ID/locations/global/vmwareEngineNetworks/NETWORK_ID \
    --edge-services-cidr=IP_RANGE \
    --location=LOCATION \
    --internet-access
```

Adapted (not in the official docs): added the missing `-d` option and quoted the URL so the shell does not treat `?` as a glob; the field `edgeServiceCidr` is `edgeServicesCidr` in the VMware Engine v1 API; the standard (global) network is referenced as `locations/global` while the policy path keeps the region.

```bash
curl -X POST -H "Authorization: Bearer TOKEN" -H "Content-Type: application/json; charset=utf-8" "https://vmwareengine.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/networkPolicies?networkPolicyId=NETWORK_POLICY_NAME" -d '{
  "vmwareEngineNetwork":"projects/PROJECT_ID/locations/global/vmwareEngineNetworks/NETWORK_ID",
  "edgeServicesCidr":"IP_RANGE",
  "internetAccess": {
    "enabled": true
   },
   "externalIp": {
     "enabled": true
   }
}'
```

### Disable the internet access service in a region

Disable the public IP service first, and delete allocated public IP addresses and point-to-site VPN gateways before that.

```bash
gcloud vmware network-policies update NETWORK_POLICY_NAME \
  --no-internet-access \
  --location LOCATION
```

Adapted (not in the official docs): the `-d` body used nested unescaped double quotes inside a double-quoted string; it is now single-quoted, and the URL is quoted.

```bash
curl -X PATCH -H "Authorization: Bearer TOKEN" -H "Content-Type: application/json; charset=utf-8" "https://vmwareengine.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/networkPolicies/NETWORK_POLICY_NAME?updateMask=internetAccess.enabled,externalIp.enabled" -d '{
  "internetAccess": {
    "enabled": false
 },
  "externalIp": {
    "enabled": false
   }
}'
```

### Use a VPC in your project for workload internet access

Only for standard VMware Engine networks peered with your VPC network. With Cloud NAT no `0.0.0.0/0` route is needed. Without Cloud NAT, the VPC needs a `0.0.0.0/0` route to a next hop with internet access (for example an instance-based firewall or proxy) and VPC Network Peering must exchange custom routes (export from your VPC, import into it). Then disable internet access and public IP service as above. Details: https://docs.cloud.google.com/vmware-engine/docs/networking/howto-configure-internet-access-vpc

### Use an on-premises connection for workload internet access

Advertise the default route `0.0.0.0/0` from on-premises over Cloud VPN or Cloud Interconnect, then disable internet access and public IP service:

Adapted (not in the official docs): `--no-external-ip-address` is not a flag of `gcloud vmware network-policies update` in gcloud 593.0.0; the flag is `--no-external-ip-access`.

```bash
gcloud vmware network-policies update NETWORK_POLICY_NAME \
  --no-internet-access \
  --no-external-ip-access \
  --location LOCATION
```

Adapted (not in the official docs): added `-d` and fixed the unterminated quotes (`"internetAccess: {`) and the unquoted outer string of the request body.

```bash
curl -X PATCH -H "Authorization: Bearer TOKEN" -H "Content-Type: application/json; charset=utf-8" "https://vmwareengine.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/networkPolicies/NETWORK_POLICY_NAME?updateMask=internetAccess.enabled,externalIp.enabled" -d '{
  "internetAccess": {
    "enabled": false
   },
  "externalIp": {
    "enabled": false
   }
}'
```

For a legacy VMware Engine network only, enable VPC Service Controls on the VPC peering connection:

```bash
gcloud services vpc-peerings enable-vpc-service-controls \
   --network=VPC_NETWORK \
   --service=servicenetworking.googleapis.com
```

To stop routing through the on-premises connection, stop advertising `0.0.0.0/0` and (legacy networks) disable VPC Service Controls:

```bash
gcloud services vpc-peerings disable-vpc-service-controls \
    --network=VPC_NETWORK_NAME \
    --service=servicenetworking.googleapis.com
```

## Options / Props

### Internet access network service limits

| Item | Value |
|------|-------|
| Public IP addresses | Up to 100 per region |
| External access rules | Up to 100 per network policy |
| Throughput | Up to 2 Gbps per region |
| Protocols | TCP, UDP, ICMP |
| ALG (Application Level Gateway) | Not supported |

### Edge services CIDR requirements

| Requirement |
|-------------|
| RFC 1918 private range |
| No overlap with other VMware Engine ranges (management appliances, NSX segments) |
| No overlap with ranges advertised to VMware Engine (VPC subnets, on-premises) |
| Dedicated `/26` range |

### gcloud network-policies flags used (gcloud 593.0.0)

| Flag | Description |
|------|-------------|
| `--edge-services-cidr` | Required on create; RFC 1918 `/26` range for internet access and external IP gateways |
| `--vmware-engine-network` | Required on create; network the policy attaches to |
| `--internet-access` / `--no-internet-access` | Enable or disable the service; disabled if not provided on create |
| `--external-ip-access` / `--no-external-ip-access` | Public IP service; requires internet access enabled |

## Notes

- Source: https://docs.cloud.google.com/vmware-engine/docs/networking/workload-internet-access (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Workload VMs with internet access can reach Google Cloud services through Private Google Access, which stays inside Google Cloud networks.
- HCX Mobility Optimized Networking (MON): with MON on Layer 2 Extension segments, VMware Engine does not advertise routes of migrated VMs to its internet service; enable static route redistribution to BGP at the Tier-1 router, otherwise those VMs cannot reach the internet.
- Legacy networks only: enabling VPC Service Controls removes the IPv4 default route (`0.0.0.0/0`, next hop default internet gateway) in the service producer VPC and forwards internet traffic over the VPC peering default route. Run the command from the project that owns the network and the `servicenetworking.googleapis.com` peering (the Shared VPC host project if Shared VPC is used). Disabling it makes on-premises internet access fail even if the default route is advertised.
- When `0.0.0.0/0` is advertised from on-premises, VMware Engine forwards internet traffic through the on-premises connection whether Internet access is enabled or not. If Apigee uses VPC peering on the same VPC network, its outbound traffic then also goes through on-premises, and firewall rules relying on Apigee's external IP address must be updated.
- Permissive: enabling internet access and public IP service opens outbound internet egress (and inbound reachability through public IPs) for workload VMs; control it with external access rules (https://docs.cloud.google.com/vmware-engine/docs/networking/external-access-rules).
- Corrected from the official docs: the source writes `"edgeServiceCidr":"IP_RANGE"` (field is `edgeServicesCidr`), `--no-external-ip-address` (flag is `--no-external-ip-access`), `--vmware-engine-network projects/PROJECT_ID/locations/LOCATIONS/vmwareEngineNetworks/NETWORK_ID` and `"vmwareEngineNetwork":"projects/PROJECT_ID/locations/LOCATION/vmwareEngineNetworks/NETWORK_ID"` (the standard network is in `locations/global`), and the curl examples had no `-d` / broken quoting.
- Source inconsistency: the source's examples use one `LOCATION` for the policy path and the network path, and the source says "`LOCATION`: `global` for legacy networks or the region of a standard network". The create-network page (https://docs.cloud.google.com/vmware-engine/docs/networking/howto-create-vmware-engine-network, retrieved 2026-11-30) says the network location is "either `global` for standard networks or the region for legacy networks", the Discovery document (`vmwareengine` v1, `networkPolicies.create`) describes `parent` as "The resource name of the location (region) to create the new network policy in", and the gcloud help (`gcloud vmware network-policies create`, gcloud 593.0.0) says "Only one network policy applies to a VMware Engine network per region". The examples above therefore reference the standard network as `projects/PROJECT_ID/locations/global/vmwareEngineNetworks/NETWORK_ID` and keep `LOCATION` (a region) for the policy. For a legacy network, the network path is `projects/PROJECT_ID/locations/LOCATION/vmwareEngineNetworks/LOCATION-default` (the legacy form given by `PrivateConnection.vmwareEngineNetwork` in the same Discovery document).
- Source inconsistency: the source says "Up to 100 public IP addresses for each region"; the external IP page (https://docs.cloud.google.com/vmware-engine/docs/networking/howto-allocate-external-ip) says "You can reserve up to 100 external IP addresses for the primary VPC network connected to VMware Engine." See `allocate-external-ip.md` in the vmware-engine-networking category.
- The REST create example under "Enable the internet access service in a region" also sets `"externalIp": {"enabled": true}`, so it enables the public IP (external IP) service as well; the gcloud example passes only `--internet-access`, which leaves `--external-ip-access` disabled (the gcloud help for `network-policies create` says "If the --external-ip-access flag is not specified, it is taken as False"). Both examples are as in the source.
- Try network policy changes in a disposable project first; disabling services affects running workloads.
- The Cloud NAT, VPC routes, Cloud VPN and Cloud Interconnect content is in `gcp-networking`; public IP and external access rule details are in the `vmware-engine-networking` category.

## Related

- [dns-on-premises.md](./dns-on-premises.md)
