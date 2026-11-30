---
source: https://docs.cloud.google.com/vmware-engine/docs/known-issues
---

# Known issues and private cloud configuration health

Known issues you might run into while using VMware Engine, plus the configuration health checks VMware Engine runs for configuration drift (logged in Cloud Logging, with critical issues in email summaries). Remediate drift immediately; failure to act can cause repetitive notifications and might leave your environment in an unsupported state.

## Signature / Usage

### Horizon resource name translation errors

If you run VMware Engine Horizon (VDI) and change your private cloud resource naming to meet Google Cloud CLI and VMware Engine API standards without editing the Horizon Desktop Pools, provisioning fails with errors such as:

```text
Error during Provisioning Cloning of VM Desktop-UK-005 has failed. No resource pool available for the pool: ic-pool-1
```

```text
Error during Provisioning Cloning of VM Desktop-UK-005 has failed. No datastores available for the pool: {}ic-pool-1
```

Before your scheduled name translation date, set **all** Horizon Desktop Pools (Full Clone and Instant Clone) to **Disable Provisioning**. After the name change, edit each pool's **vCenter Settings** tab to reconfigure the Resource Pool and Datastore for both pool types, set each pool back to **Enable Provisioning**, and test by adding or removing a desktop.

## Options / Props

### Known issues

| Issue | Detail and workaround |
|---|---|
| vCenter pNIC error alarms ("High pNIC error rate detected") trigger on transient network events | No action required; Google suppresses these alerts for targeted production environments and monitors the physical layer with a 30-minute rolling average, alerting support and you on persistent degradation |
| HCX Manager upgrade labeled as a vSphere version upgrade in the console | Check the HCX-specific notification emails (sent at least 14 days and 24 hours before); no action required |
| Provisioning time for vSphere 8.0 Update 3 private clouds | New private clouds deploy with vSphere 8.0 Update 3 and NSX-T 4.2.1.2; creation can take up to 140 minutes; plan extra time for creation and cluster expansion |
| Windows Server 2022 KB5022842 (OS Build 20348.1547) with secure boot does not boot (VMware KB 90947) | Skip KB5022842 and use KB5023705, or disable Secure Boot on affected VMs |
| 100 prefix limit for route advertisements from your private cloud to your VPC network | Prefixes beyond the limit may be dropped; aggregate on NSX-T Edge. Limited by Cloud Router's default unique prefixes per region and the maximum dynamic routes in a peering group |
| Operations attempted before the private cloud is fully deployed fail | Privilege escalation, private cloud expansion and node replacement fail before NSX-T and HCX are fully deployed; wait |
| VPC Service Controls not yet fully supported | An interim workaround lets you use VMware Engine from a project in a VPC Service Controls perimeter |
| Apigee interoperability with on-premises internet routing | With Apigee VPC peering on the same VPC network and internet traffic routed through an on-premises connection (VPC Service Controls on the `servicenetworking.googleapis.com` peering), Apigee outbound traffic might also use the on-premises connection and no longer its configured external IP address; update firewalls that depend on it |
| ESXi hosts might temporarily lose connectivity during diagnostic collection | With NVMe PCIe devices, `vm-support` or the vCenter UI fills the `ramdisk /tmp` directory; in **Export System Logs...** clear **NVMe** under **Select Logs > Storage** (see VMware ESXi 7.0 Update 3q) |
| Private cloud resource name translation error (Horizon) | See the section above; the VMware Engine team is working on an interoperability solution |

### Configuration health checks

| Check | Requirement | Impact | Remediation |
|---|---|---|---|
| NSX-T Tier-0 gateway name | Management Tier-0 gateway named exactly `Provider-LR` | Failed upgrades or delayed maintenance | NSX-T Manager, **Networking > Tier-0 Gateways**, edit the provider gateway name |
| NSX-T Edge high-availability mode | Tier-0 gateway uses **Active-Standby** | Traffic disruption during failovers or inconsistent performance with other modes such as Active-Active | Edit the gateway, set **High Availability Mode** to **Active-Standby** |
| Storage policy for VMs | VMs use a policy with Failures to Tolerate (FTT) of at least 1 | FTT 0 means no redundancy: permanent data loss or corruption if a host fails; longer maintenance | In vSphere Client, **Edit Settings**, change the disk's **VM storage policy** to FTT 1 or higher |
| Zerto version | Current Zerto plugin | Prevents DR failures and enables system-wide upgrades | vCenter **Administration > Solutions > Client Plug-ins** |
| HCX local version | Latest updates | Keeps infrastructure and migration compatibility | HCX Cloud Manager UI, **System Updates** |
| HCX remote version | On-premises HCX Connector upgraded | Prevents Network Extension failures during site pairing upgrades | Upgrade through its management UI |
| Remote vCenter version | Minimum required version | API compatibility and inventory discovery during migrations | Upgrade on-premises vCenter |

### Private cloud network monitoring (prober VMs)

| Item | Detail |
|---|---|
| Purpose | Monitor network reachability and latency, simulate data path traffic patterns, and validate traffic between NSX-T segments and the underlay |
| OS and footprint | Rocky Linux; 2 vCPU, 1 GB RAM |
| Deployment | In the management folder and resource pool; at most one prober VM per cluster |
| Restriction | Don't delete or power-cycle prober VMs |

## Notes

- Source: https://docs.cloud.google.com/vmware-engine/docs/known-issues (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/vmware-engine/docs/maintain-private-cloud-configuration-health (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0). Its prose is merged here because it has no code of its own.
- The `text` fences above are the two error messages from the known-issues page.
- Distance: Apigee is in `gcp-apigee` / `gcp-apigee-ops`; VPC Service Controls is in `gcp-security`; Cloud Router and VPC peering are in `gcp-networking`; Cloud Logging is in `gcp-observability`.

## Related

- [update-center.md](./update-center.md)
- [elevate-privilege.md](./elevate-privilege.md)
