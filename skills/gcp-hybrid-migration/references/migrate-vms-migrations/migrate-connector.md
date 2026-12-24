---
source: https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/migrate/migrate-connector
---

# Migrate Connector for vSphere (Migrate to Virtual Machines 5.0)

To migrate VMs from an on-premises vSphere data center, install and configure the Migrate Connector, which defines the migration source. Once installed, the connector establishes a secure datapath to Google Cloud APIs over port 443 (over public internet, VPN, Private Google Access or Dedicated Interconnect), performs storage operations against VM disks using the vSphere APIs, queries the VM inventory for the console, and stops and monitors source VMs during cut-over. The Migrate Connector does not support vCenter linked mode, so install it separately on each vCenter.

## Signature / Usage

### Create the SSH key pair

The public key is passed to the Migrate Connector VM during registration and used to authenticate remote SSH connections. On Linux (the source also shows PuTTY on Windows):

```bash
ssh-keygen -t rsa
```

### Install with the VMware OVF Tool

The source also shows the vSphere UI steps and a parameter template with empty values; the example below deploys the Migrate Connector OVA to the vCenter `172.23.0.10/Manual/host/esx-qa-03.gvelos.lab`, creating a VM named `m2vm`. The network values are the source's lab values; replace them, `CONNECTOR_HOSTNAME` (a valid hostname) and `SSH_PUBLIC_KEY` (the public key generated above, at least 20 characters).

Adapted (not in the official docs): `migrate-connector-2-3-2077.ova` is changed to the downloadable `migrate-connector-2-8-2977.ova`, and the sample values `--prop:hostname="host name"` and `--prop:public-keys="public keys1212121211"` are replaced by the placeholders `CONNECTOR_HOSTNAME` and `SSH_PUBLIC_KEY`.

```bash
ovftool.exe -ds=ds.23.0.33 -n=m2vm  --net:"VM Network=Lab" --prop:ip0="172.23.0.243" --prop:gateway="172.23.255.253" --prop:DNS="172.23.0.1" --prop:route0="10.0.0.0/16 172.23.0.1" --prop:netmask0="255.255.0.0" --prop:hostname="CONNECTOR_HOSTNAME" --prop:public-keys="SSH_PUBLIC_KEY" --prop:connectiontype="Public" --acceptAllEulas migrate-connector-2-8-2977.ova vi://user%40gvelos.lab@172.23.0.10/Manual/host/esx-qa-03.gvelos.lab
```

### Register the connector (`m2vm` CLI on the connector VM)

```bash
ssh -i path-to-private-key admin@connector-ip-or-hostname
```

```bash
m2vm --help
```

```bash
m2vm status
```

```bash
m2vm register
```

`m2vm register` prompts for the vCenter host IP, vSphere thumbprint, vCenter username and password, a Google Cloud access token, the host project, region, source name (new or existing to overwrite), service account and an optional CMEK. The service account must belong to the host project, and the user account registering the connector must have `iam.serviceAccounts.actAs` on it (included in `roles/iam.serviceAccountUser`); you can select an existing account or let the Migrate Connector create one. The token prompt reads:

```text
Please provide your Google Cloud User Account access token to register Migrate Connector (Note: The token is valid for 60 minutes) Enter access token:
```

Obtain the token in Cloud Shell:

```bash
gcloud auth print-access-token
```

### Throttling

```bash
m2vm upload-max-rate set MBPS
```

```bash
m2vm upload-max-rate show
```

```bash
m2vm upload-max-rate unset
```

### Add a second NIC (netplan on the connector VM)

Adapted (not in the official docs): `sudo` is removed; `/sys/class/net/` can be listed without root.

```bash
ls /sys/class/net/ | grep ens
```

```yaml
network:
  version: 2
  renderer: networkd
  ethernets:
    ens224:
     dhcp4: yes
     link-local: []
```

For a static IP:

Adapted (not in the official docs): `addresses` (interface) and `nameservers.addresses` are written as YAML lists, as the Netplan reference defines them; the source writes both as plain scalars.

```yaml
network:
  version: 2
  renderer: networkd
  ethernets:
    ens224:
     dhcp4: no
     addresses: [IP/CIDR]
     gateway4: GW address
     link-local: []
     nameservers:
       addresses: [DNS servers]
```

`IP/CIDR`, `GW address` and `DNS servers` are the source's placeholders; the two `addresses` values are YAML lists, one item per address. `gateway4` is kept as the source writes it, but the Netplan 1.2.2 reference marks it deprecated and points to default routes (`routes` with `to: default`); see Notes.

```bash
sudo netplan apply
```

## Options / Props

### Requirements

| Item | Value |
|---|---|
| Hardware | 4 CPUs with ISA compatibility to Sandy Bridge CPU or higher; 16 GB of RAM; 30 GB of datastore space |
| vSphere | A supported vSphere version (see "Create a VMware source") |
| Throttling | Disabled by default; lower limit 5 MBps (megabytes per second, not Mbps); upper limit up to the supported bandwidth of the outbound links. From version 2.7 a second NIC is supported and the same rate is applied to every NIC. |
| Source name / region | Chosen at registration |

### OVF Tool `--prop` parameters

| Parameter | Description |
|---|---|
| public-keys | Public key that grants SSH login access for the administrator. Minimum length is 20 characters. |
| hostname | Hostname of the appliance, between 0-255 characters long. |
| connectiontype | Google API addresses to use: Public (default), Private, Restricted. |
| Ip0 | IP address of the appliance. `0.0.0.0` for DHCP (default when no value is supplied). |
| netmask0 | Netmask or prefix for the network interface. Ignore if DHCP is used. |
| gateway | Default gateway address. Ignore if DHCP is used. |
| DNS | DNS (comma separated). Specify the DNS service of the Google Cloud VMware Engine management plane. Ignore if DHCP is used. |
| route0 | A static network route. Format: `&ltNetwork>/&ltBits> &ltGateway>` |
| proxy | HTTP proxy address. Format: `&ltIP address>:&ltPort>` |

## Notes

- Download the Migrate Connector OVA from https://storage.googleapis.com/vmmigration-public-artifacts/migrate-connector-2-8-2977.ova (checksum: https://storage.googleapis.com/vmmigration-public-artifacts/migrate-connector-2-8-2977.sha256). Verify the checksum before deploying.
- Adapted from the official docs: the source's OVF Tool example deploys `migrate-connector-2-3-2077.ova` with `--prop:hostname="host name"` (a hostname with a space) and `--prop:public-keys="public keys1212121211"`, while its download link is `migrate-connector-2-8-2977.ova`; the example uses the downloadable file name and the placeholders `CONNECTOR_HOSTNAME` and `SSH_PUBLIC_KEY`. The `&lt` in the `route0` / `proxy` formats is kept as written.
- Adapted from the official docs: the source lists the interfaces with `sudo ls /sys/class/net/ | grep ens`; `sudo` is removed because the directory is readable without root.
- Corrected from the official docs: the source's static-IP example writes `addresses: IP/CIDR` and, under `nameservers`, `addresses: DNS servers` as plain scalars. The Netplan 1.2.2 reference (https://github.com/canonical/netplan/blob/e9dd90a96727bc6b7264c36526b39d1dacccc00f/doc/netplan-yaml.md, retrieved 2026-11-30) defines "**`addresses`** (sequence of scalars and mappings)" with the example "Simple: `addresses: [192.168.14.2/24, "2001:1::1/64"]`", and for `nameservers` says "`addresses:` is a list of IPv4 or IPv6 addresses", so the example writes them as lists (`addresses: [IP/CIDR]`, `addresses: [DNS servers]`).
- Deprecated: `gateway4: GW address` is kept as the source writes it, but the same Netplan 1.2.2 reference lists "**`gateway4`**, **`gateway6`** (scalar)" as deprecated (`Deprecated, see [Default routes](#default-routes).`); its "Default routes" section uses `routes` entries with `to: default`.
- vSphere UI install: Google API Address defaults to Public; choose Private or Restricted for Private Google Access and specify the VMware Engine management-plane DNS. HTTP Proxy: the Migrate Connector does not support proxy authentication, so don't specify credentials. The VM uses DHCP if networking properties are not set.
- Private Google Access: on-premises hosts reach Google Cloud APIs through Cloud VPN or Cloud Interconnect using Private Google Access-specific domains and VIPs; configure DNS accordingly. VPC, VPN and Interconnect are covered by `gcp-networking`.
- Registration: the connector VM contains the `m2vm` CLI. The access token is valid for 60 minutes. It can take several minutes for the connector to show as registered and for the new source to appear under the **Sources** tab. Registration applies the necessary roles to the service account automatically. CMEK: if omitted, Google-managed keys are used (key management is covered by `gcp-security`).
- Modify: connector VM properties (such as the static network route) are changed by stopping the VM and editing its OVA parameters in vSphere. To modify registration properties, run `m2vm register` again; all existing registration properties are deleted when you start, and if you cancel before completing it the connector won't work.
- Update: when an update is available the **Sources** tab shows a message and the **Update** button (in-place). If the message says a new version is available instead, redeploy: install the new OVA, register it with the same region and source (the earlier connector becomes idle), then stop and delete the previous connector VM.
- Second NIC: optional; do not change `/etc/netplan/config.yaml` (it is created automatically on every boot); create a new file such as `/etc/netplan/config2.yaml`. The source writes this as `sudo vi /etc/netplan/config2.yaml`.
- Delete a Migrate Connector: delete all source VM migrations of the source, delete the connector under **Data center connectors** in **Source Details**, **Delete Source**, then stop and delete the connector VM in vSphere. Try this in a disposable project first.
- The `m2vm` and `ovftool.exe` commands are not in gcloud help; they are copied as the twin writes them. The access token is a credential: do not share or log it.
- The source also shows the vSphere UI deployment steps, PuTTY key generation and connection steps and the Console steps.
- The requirements on the connector service account (it belongs to the host project, and the registering user has `iam.serviceAccounts.actAs` on it) are taken from the HTML version of the source page; the `.md.txt` twin retrieved 2026-12-24 does not contain them.
- Source: https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/migrate/migrate-connector (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [create-a-gcve-source.md](./create-a-gcve-source.md)
- [migrating-vms.md](./migrating-vms.md)
