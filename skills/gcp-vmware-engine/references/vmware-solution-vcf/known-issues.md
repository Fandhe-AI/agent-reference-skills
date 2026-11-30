---
source: https://docs.cloud.google.com/vmware-engine/docs/vmware-solution/known-issues
---

# Known issues for VMware solution

Known issues and workarounds for deploying and operating VMware Cloud Foundation (VCF) in VMware solution on Google Cloud: vSAN HCL check, vMotion and vSAN IP mismatch, NSX-TEP IP mismatch, MTU, NSX virtual switch mode, and DNS inbound forwarding on Layer 2 broadcast subnets.

## Signature / Usage

### vMotion and vSAN IP mismatch: pre-sort host specifications (management domain)

The VCF Installer sorts the vMotion and vSAN IP pool ascending and assigns addresses in `hostSpecs` order, so order `hostSpecs` by ascending Dynamic NIC IP (the toolkit does this automatically). Continuous IP ranges:

```json
"includeIpAddressRanges": [
  {
    "startIpAddress": "10.40.2.2",
    "endIpAddress": "10.40.2.5"
  }
]
```

```json
"hostSpecs": [
  {
    "hostname": "esxi-h0.40-vmware.gve"
  },
  {
    "hostname": "esxi-h2.40-vmware.gve"
  },
  {
    "hostname": "esxi-h3.40-vmware.gve"
  },
  {
    "hostname": "esxi-h1.40-vmware.gve"
  }
]
```

### Workload domain or cluster expansion: reconfigure Dynamic NICs

Retrieve the runtime IP addresses allocated by VCF (on the SDDC Manager appliance, or through the REST API):

```bash
psql -h localhost -U postgres -d platform -c "select * from host;"
```

```bash
curl -u ADMIN_USER:ADMIN_PASSWORD \
   -X GET https://SDDC_MANAGER_FQDN/v1/hosts
```

Delete the mismatched Dynamic NIC on all affected hosts first, then re-add it on each host with the VCF-assigned address:

```bash
gcloud compute instances network-interfaces delete HOST_INSTANCE_NAME \
   --zone=ZONE \
   --network-interface=nic0.VLAN_ID \
   --project=PROJECT_ID
```

```bash
gcloud compute instances network-interfaces add HOST_INSTANCE_NAME \
   --zone=ZONE \
   --parent-nic-name=nic0 \
   --vlan=VLAN_ID \
   --subnetwork=SUBNET_NAME \
   --no-address \
   --private-network-ip=VMWARE_ASSIGNED_IP \
   --project=PROJECT_ID
```

### NSX-TEP IP mismatch: update the NSX-TEP Dynamic NICs

Remove host instances from the NSX NEG, delete the `nic0.TEP_VLAN_ID` interface on all affected hosts, recreate it with the NSX-assigned TEP IP (same `network-interfaces add` form with `--vlan=TEP_VLAN_ID`, `--subnetwork=TEP_SUBNET_NAME`, `--private-network-ip=TEP_IP_ADDRESS`), then re-attach the hosts.

```bash
gcloud compute network-endpoint-groups update NSX_NEG_NAME \
    --zone=ZONE \
    --project=PROJECT_ID \
    --remove-endpoint="instance=HOST_INSTANCE_NAME"
```

```bash
gcloud compute network-endpoint-groups update NSX_NEG_NAME \
    --zone=ZONE \
    --project=PROJECT_ID \
    --add-endpoint="instance=HOST_INSTANCE_NAME"
```

### DNS inbound forwarding: dedicated standard subnet

```bash
gcloud compute networks subnets create DNS_SUBNET_NAME \
    --network=VPC_NAME \
    --region=REGION \
    --range=DNS_SUBNET_RANGE \
    --project=PROJECT_ID
```

```bash
gcloud compute addresses list \
    --filter="purpose=DNS_RESOLVER AND subnetwork:DNS_SUBNET_NAME" \
    --project=PROJECT_ID
```

## Options / Props

| Issue | Cause | Workaround |
|---|---|---|
| ESX host vSAN HCL compatibility during VCF deployment | VCF 9.x known issue: the HCL check fails for the node running the VCF Installer when it is part of the management domain. | Enable **Allow auto claim of HCL incompatible disks** (VCF Installer: **Deploy VMware Cloud Foundation** > **Plan** > **Storage** > **vSAN architecture**); the Terraform and toolkit flow sets `skipHclAutoDiskClaim` to `true` automatically. |
| vMotion and vSAN IP mismatch | VPC enforces strict source and destination IP checks on Dynamic NICs; VCF-assigned `vmk1` / `vmk2` addresses must match the `nic0.VLAN_ID` IPs. SDDC Manager doesn't preserve `hostSpecs` order for VI workload domains or cluster expansion. | Pre-sort `hostSpecs` (management domain) or reconfigure Dynamic NICs (workload domain / expansion). |
| NSX-TEP IP mismatch | NSX Manager allocates TEP IPs (`vmk10` or `vmk3`) randomly from the NSX IP pool (DHCP isn't supported on Dynamic NIC subnets). | Update `NSX-TEP` Dynamic NICs to the NSX-assigned IPs. |
| VDS MTU mismatch | VCF defaults VDS, VMkernel adapters, and NSX Transport Node Profiles to MTU `9000`; the VPC supports up to `8896` and drops larger frames (vSAN replication errors, vMotion timeouts, NSX fragmentation). | Set MTU `8896` in the VCF deployment spec before bring-up, or in vSphere Client (VDS **Advanced** > **MTU (Bytes)**, `vmk1` and `vmk2`) and NSX Manager (Uplink Profiles and Global Fabric Settings). |
| NSX virtual switch mode | VCF 9.x default is **Enhanced Datapath Standard**, unsupported on VMware solution hosts. | In the VCF Installer **NSX** section, clear **Apply the default virtual switch mode configured in NSX Manager** and set **Operational Mode** to **Standard**. |
| DNS resolution failure on Layer 2 broadcast subnets | Cloud DNS reserves a `DNS_RESOLVER` IP in each regional subnet; it is a proxy, not a Layer 2 endpoint, so it doesn't answer ARP (`esxcli network ip neighbor list` stays incomplete, `nslookup` times out). Same for Private Service Connect `GCE_ENDPOINT` endpoints such as the offline depot. | Use a standard (non-VLAN, non-Layer 2 broadcast) subnet for the `DNS_RESOLVER` IP and the PSC endpoint, and point hosts, appliances, and the toolkit `dns_server` (`config.json`) at it. |

## Notes

- Delete the mismatched Dynamic NIC on all affected hosts before re-adding any; otherwise Compute Engine rejects the addition with an IP address conflict. `--private-network-ip` accepts an IPv4 address or the name of a reserved internal IP address resource; with reserved addresses, use the existing reservation that matches the VCF- or NSX-assigned IP and don't delete or recreate reserved IP resources. These steps disrupt host connectivity; try them in a disposable project first.
- The `curl -u ADMIN_USER:ADMIN_PASSWORD` form puts the SDDC Manager password on the command line (replace `SDDC_MANAGER_FQDN` with the FQDN or IP of the appliance).
- For the NSX-TEP workaround, the source gives a `network-interfaces delete` command with `--network-interface=nic0.TEP_VLAN_ID` (same shape as the delete block above) that is not repeated here; the source also shows the vSphere Client and NSX Manager UI steps for the MTU issue, the non-continuous `includeIpAddress` form, and the screenshot for NSX virtual switch mode.
- When the standard subnet already exists in the region, Cloud DNS has already allocated a `DNS_RESOLVER` IP there; create the dedicated subnet without `--resolve-subnet-mask` and don't attach it to node primary interfaces or VLAN-tagged Dynamic NICs. Example sizes: `10.0.100.0/28`.
- Source: https://docs.cloud.google.com/vmware-engine/docs/vmware-solution/known-issues (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Distance: `gcp-compute` holds the machine-generated `gcloud compute` pages; `gcp-networking` holds Cloud DNS and Private Service Connect.

## Related

- [node-networking.md](./node-networking.md)
- [deploy-terraform.md](./deploy-terraform.md)
- [deploy.md](./deploy.md)
