---
source: https://docs.cloud.google.com/sap/docs/netweaver-deployment-linux-manual
---

# SAP NetWeaver manual VM deployment: gcloud environment, network, NAT and firewall

Manual deployment of a VM for SAP NetWeaver on Linux or on Microsoft Windows Server. Deploy manually only if you need more control than automated deployment provides; Terraform is recommended for Linux because it deploys SAP-certified VM configurations quickly, consistently and with fewer errors. The Linux guide deploys a VM for a 3-tier configuration (SAP NetWeaver on one VM, the database on another); the Windows guide sets up a 2-tier system (all SAP components and the database on one VM) and includes considerations for migrating an existing system and for a 3-tier scale-out system. For a 2-tier Linux configuration, deploy the database server first and create the VM and disks for both at that time; in a 2-tier configuration SAP NetWeaver and SAP HANA must use different SAP system IDs (SIDs).

## Signature / Usage

### Create a project

If the workload must meet data residency, access control, support personnel or regulatory requirements, create the required Assured Workloads folder first. The source's "Creating a project" section has no steps in the collected text.

### Configure the `gcloud` command environment

The instructions use Cloud Shell, which runs on a VM Google Cloud provisions each time it starts, with the latest Google Cloud CLI and a persistent `$HOME` directory. With a locally installed gcloud CLI, always make sure you use the latest version. Basic actions with a configuration:

Initialize a configuration:

```bash
gcloud init
```

Check the settings of the current configuration:

```bash
gcloud config list
```

Switch to the required project (replace `PROJECT_ID`):

```bash
gcloud config set project PROJECT_ID
```

Set a default region (replace `REGION`):

```bash
gcloud config set compute/region REGION
```

Set a default zone (replace `ZONE`):

```bash
gcloud config set compute/zone ZONE
```

Create a new configuration (replace `NAME`):

```bash
gcloud config configurations create NAME
```

### Create a network

Do not use a default VPC network; create your own so that only the firewall rules you create are in effect. In the Console choose **Create VPC network**, a **Name**, subnet creation mode **Custom**, and a new subnet with a name, region and IPv4 (single-stack) range in CIDR format such as `10.1.0.0/24`. With gcloud, create a custom subnetwork-mode network (replace `NETWORK_NAME`; `--subnet-mode custom` avoids the default auto mode, which creates a subnet in each Compute Engine region):

```bash
gcloud compute networks create NETWORK_NAME --subnet-mode custom
```

Create a subnetwork (replace `SUBNETWORK_NAME`, `NETWORK_NAME`, `REGION`, and `RANGE`, the IP range in CIDR format such as `10.1.0.0/24`; multiple subnetworks need non-overlapping ranges and each is mapped to a single region):

```bash
gcloud compute networks subnets create SUBNETWORK_NAME \
    --network NETWORK_NAME --region REGION --range RANGE
```

### Set up a NAT gateway

Instances without public IP addresses need NAT to access the internet. Use Cloud NAT (or a separate compute instance as a NAT gateway). When you configure Cloud NAT, specify at least 160 as the minimum number of ports per compute instance (Console field **Minimum ports per VM** under **Advanced configurations** on the Create a NAT gateway page): some OS updates run concurrent processes that can exceed the default and cause activation or download errors.

### Add firewall rules

Incoming connections from outside the Google Cloud network are blocked by default; firewall rules regulate only new incoming connections, and after a connection is established traffic is permitted in both directions. Create rules to allow access for the default SAP NetWeaver ports, connections from your computer or corporate network, communication between VMs of a 3-tier, scaleout or HA configuration (a rule allowing traffic that originates from the subnetwork), plus the access in the table below. In the Console VPC network **Firewall** page, click **Create firewall rule**, select the network, set **Targets** to **All instances in the network**, choose **IP ranges** or **Subnets** as the source filter, and under **Protocols and ports** choose **Specified protocols and ports** and specify `tcp:PORT_NUMBER;`.

## Options / Props

| Item | Linux | Windows |
| --- | --- | --- |
| Example system | 3-tier: NetWeaver on one VM, database on another | 2-tier: all SAP components and the database on one VM |
| Remote access port | SSH, port `22` (including SSH from the browser); third-party tools such as PuTTY need a rule | RDP, port `3389`; PowerShell, port `5986` |
| Database in the example | SAP HANA, SAP ASE or IBM Db2 for Linux, UNIX and Windows | Microsoft SQL Server, SAP ASE or IBM Db2 for Linux, UNIX, and Windows |

## Notes

- The Linux and Windows guides share this content; the differences are in the table above.
- To avoid exposing a VM to the internet: use a NAT gateway, create firewall rules that block all external access you don't require, specify a network tag for each VM for routing and firewall rules, and create the VMs without an external IP.
- Compute Engine networking, Cloud NAT and firewall rules are covered by the `gcp-networking` skill; `gcloud compute networks create` is covered by `gcp-compute`.
- The source also shows the Console steps for network creation and the firewall rule; they are summarized above.
- Source: https://docs.cloud.google.com/sap/docs/netweaver-deployment-linux-manual (Linux, retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sap/docs/netweaver-deployment-windows-manual (Windows, retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [netweaver-deployment-manual-vm.md](./netweaver-deployment-manual-vm.md)
- [netweaver-deployment-linux-tf.md](./netweaver-deployment-linux-tf.md)
