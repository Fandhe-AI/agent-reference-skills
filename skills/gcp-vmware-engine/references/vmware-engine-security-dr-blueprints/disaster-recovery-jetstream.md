---
source: https://docs.cloud.google.com/vmware-engine/docs/vmware-ecosystem/howto-disaster-recovery-jetstream
---

# Configure disaster recovery using JetStream

Preview. Deploy and configure JetStream disaster recovery (DR) on VMware Engine: continuous replication of VMs from on-premises VMware environments (or between private clouds) to a private cloud and to Cloud Storage. Requires JetStream version 5.0.8 or newer and private clouds that run vSphere 8.0. You install, configure and license JetStream, and provide your own VCF licenses for the VMware Engine nodes.

> Preview: this product or feature is subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the Service Specific Terms. Pre-GA products and features are available "as is" and might have limited support. Only regional Cloud Storage buckets are supported during preview.

## Signature / Usage

### Configure the JetStream service account

Sign in to the MSA appliance as `admin` (VM console or SSH), using the elevated privilege solution user as the vCenter service account, then run:

```bash
cd /opt/fio/vme2/python/
pwsh ./manage_iofrest_user.ps1
```

Then perform the IO Filter Package Installation (signed in to vCenter with a solution user account for elevated privileges).

### Set the Cloud Storage region

The source asks you to replace `<cloud-storage-region>` with your Cloud Storage region (for example `us-central1`).

Adapted (not in the official docs): replaced the `<cloud-storage-region>` angle-bracket placeholder with an upper-case placeholder because a pasted `<x>` is read by the shell as a redirection.

```bash
sudo echo "jss.dr.rs.cloudian.region=CLOUD_STORAGE_REGION" | \
sudo tee -a /var/lib/vme2/conf/server.properties
```

Restart the MSA service:

```bash
sudo systemctl restart msa-tomcat
```

Resulting file:

```text
cat /var/lib/vme2/conf/server.properties
# Properties file for the VME2 server configuration
jss.dr.rs.cloudian.region=<cloud-storage-region>
```

### Deployment and storage site

1. Download the JetStream MSA OVA ZIP archive and deploy the Management Server Appliance (set the `admin` password during OVA deployment).
2. Install the vCenter plugin using the elevated privilege solution user as service account.
3. In vCenter go to the data center, **Configure > JetStream DR > Storage Sites > + Add Storage Site**, with Storage site type **Region-based S3**, a name, S3 storage endpoint `storage.googleapis.com`, and the Cloud Storage HMAC access key and secret key.
4. Configure VM protection: deploy the Disaster Recovery Virtual Appliance (DRVA), create a Replication Log Volume, create a Protected Domain, select VMs for protection.

## Options / Props

### Prerequisites

| # | Prerequisite |
|---|---|
| 1 | Connect your on-premises network to your VMware Engine private cloud. |
| 2 | Configure DNS for management access: forwarding zone entry for `gve.goog` on the on-premises DNS server to the private Cloud DNS servers. |
| 3 | Forward DNS lookup for on-premises vCenter components to on-premises DNS servers reachable from the private cloud. |
| 4-5 | Configure DNS for the JetStream network; create a DNS A record for the JetStream Management Server Appliance (MSA). |
| 6 | Create a Service Subnet (or NSX Segment) for the JetStream deployment. |
| 7 | MSA and your workstation must resolve FQDNs for `gve.goog` and the MSA. |
| 8-9 | Configure internet access for VMs on VMware Engine; configure DHCP for the JetStream network (static IP is also supported). |
| 10 | Configure Cloud Storage service accounts with HMAC keys. |
| 11 | Decide the Cloud Storage bucket region (regional buckets only during preview). |
| 12 | Identify a solution user account for the MSA with a strong password. |

Optional on the private cloud: target resource pools and folders in vCenter for VMs from on-premises, and subnets plus firewall rules for the failover network.

## Notes

- Source: https://docs.cloud.google.com/vmware-engine/docs/vmware-ecosystem/howto-disaster-recovery-jetstream (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the original line was `echo "jss.dr.rs.cloudian.region=<cloud-storage-region>" | sudo tee -a ...` with the placeholder in angle brackets; the resulting-file `text` block is kept as the source writes it.
- Omitted: the long "Example execution" console transcript of `manage_iofrest_user.ps1` (it prompts for the vCenter address, solution user such as `solution-user-0x@gve.local`, MSA address and `admin` password, then reports success and the MSA plugin version 5.0.8.665).
- The HMAC access key and secret key are credentials: keep them out of shell history and shared files (the source enters them only in the JetStream UI).
- Use the elevated-privilege solution user only for installation; see "solution user accounts" in the private clouds documentation.
- Deploying a long-running DR environment incurs billing for the private cloud and storage; try it in a disposable project first.
- Distance: Cloud Storage HMAC keys and interoperability are in `gcp-storage`; Cloud DNS in `gcp-networking`.

## Related

- [disaster-recovery-srm.md](./disaster-recovery-srm.md)
- [best-practices-security.md](./best-practices-security.md)
