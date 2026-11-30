---
source: https://docs.cloud.google.com/vmware-engine/docs/networking/howto-allocate-external-ip
---

# Reserve an external IP address

External IP addresses allow inbound connections from the internet to a workload VM, appliance or load balancer in your private cloud. Traffic to and from them follows your external access firewall rules.

## Signature / Usage

Before you begin: create a network policy in the region that applies to your private cloud and enable the internet access service and the external IP address service.

### Reserve

```bash
gcloud vmware private-clouds external-addresses create EXTERNAL_ADDRESS_NAME \
  --internal-ip=IP_ADDRESS \
  --private-cloud=PRIVATE_CLOUD_ID \
  --location=ZONE
```

Adapted (not in the official docs): the query parameter `EXTERNAL_ADDRESS_NAME=EXTERNAL_ADDRESS_NAME` set to `externalAddressId=EXTERNAL_ADDRESS_NAME` (the Discovery document names the parameter `externalAddressId`).

```text
POST "https://vmwareengine.googleapis.com/v1/projects/PROJECT_ID/locations/ZONE/privateClouds/PRIVATE_CLOUD_ID/externalAddresses?externalAddressId=EXTERNAL_ADDRESS_NAME"

'{
     "internal_ip": "IP_ADDRESS"
  }'
```

### List, edit, delete

```bash
gcloud vmware private-clouds external-addresses list \
  --private-cloud=PRIVATE_CLOUD_ID \
  --location=ZONE
```

Adapted (not in the official docs): added `--private-cloud` and `--location`, which identify the parent private cloud as in the create, list and delete examples.

```bash
gcloud vmware private-clouds external-addresses update EXTERNAL_ADDRESS_NAME \
  --internal-ip=IP_ADDRESS \
  --private-cloud=PRIVATE_CLOUD_ID \
  --location=ZONE
```

```bash
gcloud vmware private-clouds external-addresses delete EXTERNAL_ADDRESS_NAME \
  --private-cloud=PRIVATE_CLOUD_ID \
  --location=ZONE
```

## Options / Props

| Item | Value |
| --- | --- |
| External IPs per primary VPC network connected to VMware Engine | Up to 100 |
| Mapping | One external IP to one internal IP, dedicated until unassigned |
| Default inbound | Denied; only outbound internet access is allowed until an external access rule opens a port |
| Editable fields | Description and the internal IP attached |
| vCenter / NSX external IP | Rules can only be assigned to port 443 |
| HCX external IP | Opening port 443 is not required but strongly recommended |

## Notes

- Source inconsistency: the source says "You can reserve up to 100 external IP addresses for the primary VPC network connected to VMware Engine."; the workload internet access page (https://docs.cloud.google.com/vmware-engine/docs/networking/workload-internet-access) says "Up to 100 public IP addresses for each region". See `workload-internet-access.md` in the vmware-engine-dns-internet-nfs category.
- Two VMs with external IPs in a single private cloud, or in a single region of the same VMware Engine network, communicate over private IP addresses.
- Benefits: DDoS attack prevention (automatically enabled for the external IP), always-on traffic monitoring and real-time mitigation of common network-level attacks, and mitigation across the global network.
- VMware Engine doesn't support external IP addresses imported by Bring your own IP (BYOIP).
- The external IP address doesn't need to exist when allocated, but the subnet it belongs to must exist on the selected private cloud.
- Outbound traffic from the external IP is allowed; set up rules to control it in NSX Manager.
- Permissive: assigning an external IP to a VM or management appliance makes it reachable from the internet once an external access rule allows it.
- Corrected from the official docs: the source wrote `?EXTERNAL_ADDRESS_NAME=EXTERNAL_ADDRESS_NAME`; replaced with the Discovery query parameter `externalAddressId`. The source also shows Console steps and the API list, edit (`PATCH ... ?update_mask=internal_ip`) and delete requests; omitted. Deleting: try it in a disposable project first.
- Adapted from the official docs: the update example was `gcloud vmware private-clouds external-addresses update EXTERNAL_ADDRESS_NAME --internal-ip=IP_ADDRESS`; the gcloud 593.0.0 help takes the parent as `(EXTERNAL_ADDRESS : --location=LOCATION --private-cloud=PRIVATE_CLOUD)` and otherwise reads it from gcloud properties, so `--private-cloud` and `--location` are added to name the target explicitly.
- Source: https://docs.cloud.google.com/vmware-engine/docs/networking/howto-allocate-external-ip (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [network-policies.md](./network-policies.md)
- [external-access-rules.md](./external-access-rules.md)
