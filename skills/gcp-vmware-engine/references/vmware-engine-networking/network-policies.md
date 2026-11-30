---
source: https://docs.cloud.google.com/vmware-engine/docs/networking/network-policies
---

# Create and manage network policies

Network policies control whether VMware workloads can access or be accessed from the internet. A policy is associated with one VMware Engine network and applies to all private clouds associated with that network.

## Signature / Usage

### Create

Adapted (not in the official docs): removed the `[` `]` that mark optional flags; in bash they are glob characters, not syntax.

```bash
gcloud vmware network-policies create NETWORK_POLICY_ID \
  --location LOCATION --vmware-engine-network NETWORK_ID \
  --edge-services-cidr=EDGE_SERVICES_CIDR --external-ip-access \
  --internet-access
```

Adapted (not in the official docs): added the comma missing after the `vmwareEngineNetwork` line; `internetAccess` and `externalIp` are `NetworkService` objects (`{"enabled": ...}`), not booleans; the standard (global) network is referenced as `locations/global` while the policy path keeps the region.

```text
POST https://vmwareengine.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/networkPolicies?networkPolicyId=NETWORK_POLICY_ID

'{
  "internetAccess": {"enabled": INTERNET_ACCESS},
  "externalIp": {"enabled": EXTERNAL_IP},
  "vmwareEngineNetwork": "projects/PROJECT_ID/locations/global/vmwareEngineNetworks/NETWORK_ID",
  "edgeServicesCidr": "EDGE_SERVICES_CIDR"
}'
```

### Edit

Adapted (not in the official docs): removed the `[` `]` optional-flag markers.

```bash
gcloud vmware network-policies update NETWORK_POLICY_ID \
  --location LOCATION \
  --edge-services-cidr=EDGE_SERVICES_CIDR --external-ip-access \
  --internet-access
```

### Delete

Adapted (not in the official docs): `--location=LOCATION` is added; without it the gcloud 593.0.0 help reads the location from the property `compute/region`.

```bash
gcloud vmware network-policies delete NETWORK_POLICY_ID \
  --location=LOCATION
```

```text
DELETE https://vmwareengine.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/networkPolicies/NETWORK_POLICY_ID
```

## Options / Props

| Name | Description |
| --- | --- |
| Network policy name / description | Identify the policy |
| VMware Engine network | The network the policy is associated with |
| Region (`LOCATION`) | Region of the network policy (Discovery `networkPolicies.create`: `parent` is "the location (region) to create the new network policy in"); a standard VMware Engine network is global and is referenced as `projects/PROJECT_ID/locations/global/vmwareEngineNetworks/NETWORK_ID`, a legacy network is in the policy's region |
| Internet access service (`--internet-access`, `internetAccess`) | Allows outbound traffic from internal IP addresses to the internet |
| External IP address service (`--external-ip-access`, `externalIp`) | Lets you reserve external IP addresses for internal IP addresses, giving inbound access from the internet; can only be enabled when internet access is also enabled |
| Edge services address range (`--edge-services-cidr`, `edgeServicesCidr`) | Range used to address the VMware Engine public IP gateway (`/26` address range) |

## Notes

- Standard VMware Engine networks are global resources; Legacy VMware Engine networks are regional. For legacy networks with private clouds in more than one region, create a network policy in each region to enable internet access or the external IP address service.
- If you enable internet access and leave the external IP address service disabled, you cannot reserve external IP addresses for internal IP addresses covered by the policy.
- Permissive: enabling internet access and the external IP address service opens outbound internet access and allows inbound access to reserved external IPs (subject to external access rules).
- Deleting a policy: try it in a disposable project first.
- Corrected from the official docs: the source wrote `[--external-ip-access] \` / `[--internet-access]` with brackets and omitted the comma after the `vmwareEngineNetwork` value; the REST create body was `"internetAccess": INTERNET_ACCESS,` / `"externalIp": EXTERNAL_IP,` / `"vmwareEngineNetwork": "projects/PROJECT_ID/locations/LOCATION/vmwareEngineNetworks/NETWORK_ID"`.
- Source inconsistency: the source says "`INTERNET_ACCESS`: whether VMWare workloads can access the internet; set this to `true` or `false`" (and the same for `EXTERNAL_IP`); in the Discovery document (`vmwareengine` v1) `NetworkPolicy.internetAccess` and `NetworkPolicy.externalIp` are `NetworkService` objects whose `enabled` field is the boolean ("True if the service is enabled; false otherwise."), so the body above wraps the placeholders as `{"enabled": INTERNET_ACCESS}` / `{"enabled": EXTERNAL_IP}`, as in `workload-internet-access.md` (vmware-engine-dns-internet-nfs category); the placeholders are still set to `true` or `false`.
- Source inconsistency: the source uses one `LOCATION` for the policy path and the network path and says "`LOCATION`: the location of this network policy; this must match the VMware Engine network". The Discovery document (`vmwareengine` v1, `networkPolicies.create`) describes `parent` as "The resource name of the location (region) to create the new network policy in", the gcloud help (`gcloud vmware network-policies create`, gcloud 593.0.0) says "Only one network policy applies to a VMware Engine network per region", and the create-network page (https://docs.cloud.google.com/vmware-engine/docs/networking/howto-create-vmware-engine-network, retrieved 2026-11-30) says the network location is "either `global` for standard networks or the region for legacy networks". The REST body above therefore references the standard network as `projects/PROJECT_ID/locations/global/vmwareEngineNetworks/NETWORK_ID` and keeps `LOCATION` (a region) for the policy. For a legacy network, the network path is `projects/PROJECT_ID/locations/LOCATION/vmwareEngineNetworks/LOCATION-default` (the form given for legacy networks by `PrivateConnection.vmwareEngineNetwork` in the same Discovery document).
- Adapted from the official docs: the delete example was `gcloud vmware network-policies delete NETWORK_POLICY_ID`; the gcloud 593.0.0 help takes the policy as `(NETWORK_POLICY : --location=LOCATION)` and otherwise reads the location from the property `compute/region`, so `--location=LOCATION` (the policy's region, as in the create and update examples) is added.
- Left out: the API edit block, which the source labels "make a `PATCH` request" but shows as `POST ...networkPolicies?networkPolicyId=NETWORK_POLICY_ID`; it cannot be repaired from the twin itself. The Console steps are omitted.
- Source: https://docs.cloud.google.com/vmware-engine/docs/networking/network-policies (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [external-access-rules.md](./external-access-rules.md)
- [allocate-external-ip.md](./allocate-external-ip.md)
- [vmware-engine-network.md](./vmware-engine-network.md)
