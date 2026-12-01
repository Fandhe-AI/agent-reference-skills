---
source: https://docs.cloud.google.com/sap/docs/sap-hana-operations-guide
---

# SAP HANA operations: SAProuter, network and security

How to set up an SAP support channel with SAProuter, how to configure the network for SAP HANA VMs, and the security operations the guide recommends: minimum privilege firewalls, configuration changes, disabling unneeded services, audit logging and securing a Cloud Storage bucket.

## Signature / Usage

### Setting up your SAP support channel with SAProuter

To allow an SAP support engineer to access your SAP HANA systems on Google Cloud (see also the "Getting Support" section in the SAP HANA Administration Guide):

1. Launch the Compute Engine VM that SAProuter will be installed on and assign an external IP address so the instance has internet access.
2. Create a new static external IP address and assign it to the instance.
3. Create and configure a specific SAProuter firewall rule in your network that allows only the required inbound and outbound access to the SAP support network for the SAProuter instance. Limit inbound and outbound access to the specific IP address that SAP provides for you to connect to, along with TCP port `3299`. Add a target tag to the rule and enter your instance name, so that the rule applies only to the new instance.
4. Install the SAProuter software following SAP Note 1628296 (`https://launchpad.support.sap.com/#/notes/1628296`) and create a `saprouttab` file that allows access from SAP to your SAP HANA systems on Google Cloud.
5. Set up the connection with SAP, using Secure Network Communication for your internet connection ("SAP Remote Support -- Help", `https://support.sap.com/en/tools/connectivity-tools/remote-support.html#section_736312205`).

Tip: for added security, shut down the Compute Engine instance hosting SAProuter when it is not needed for support.

The official guide does not show a command.

Adapted (not in the official docs): based on the help example that allows inbound TCP traffic only from listed address blocks (`gcloud compute firewall-rules create tcp-rule --allow=tcp:80 --source-ranges=...`, https://docs.cloud.google.com/sdk/gcloud/reference/compute/firewall-rules/create, gcloud 593.0.0 help); the port and source range are replaced with the SAProuter values from step 3 (TCP `3299`, the IP address that SAP provides), and `--network` and `--target-tags` (flags of the same command) limit the rule to the SAProuter instance:

```bash
gcloud compute firewall-rules create SAPROUTER_RULE --allow=tcp:3299 \
    --source-ranges="SAP_PROVIDED_IP" \
    --network=NETWORK --target-tags=SAPROUTER_TAG \
    --description="Allow SAP support connections to SAProuter"
```

Step 3 also limits outbound access to the same address; the source gives no command for it (an egress rule uses `--direction=EGRESS` and `--destination-ranges`, see the gcp-networking skill).

### Configuring your network

- Create a non-default subnet network with non-overlapping CIDR ranges for each subnetwork; each subnetwork and its internal IP ranges map to a single region. For lower latency, connect application servers to SAP HANA in the same region as the subnetwork where SAP HANA is hosted.
- A subnetwork spans all zones of its region; when you create a VM you specify a zone and a subnetwork.
- A new network has no firewall rules and hence no network access. Create firewall rules based on the minimum privilege model; rules apply to the entire network and can target specific instances by tags.
- Routes are global resources attached to a single network; user-created routes apply to all instances in the network, so you can forward traffic from instance to instance, even across subnetworks, without external IP addresses.
- Launch the SAP HANA instance with no external IP address and configure another VM as a NAT gateway for external access, adding the NAT gateway as a route for the SAP HANA instance (described in the deployment guide, `https://docs.cloud.google.com/sap/docs/sap-hana-deployment-guide`).

### Security

- Minimum privilege model: restrict who can reach the instance with firewalls, to the specific IP addresses, protocols and ports that need access. For example, always set up a bastion host and allow SSH into your SAP HANA system only from that host.
- Configuration changes: configure SAP HANA and the OS with recommended security settings (only relevant network ports open, OS hardening). SAP notes (SAP user account required): 1944799 (Guidelines for SLES SAP HANA installation, `https://launchpad.support.sap.com/#/notes/1944799`), 1730999 (Recommended configuration changes, `https://launchpad.support.sap.com/#/notes/1730999`), 1731000 (Unrecommended configuration changes, `https://launchpad.support.sap.com/#/notes/1731000`).
- Disabling unneeded SAP HANA services: if you do not need SAP HANA Extended Application Services (SAP HANA XS), disable it (SAP note 1697613: Removing the SAP HANA XS Classic Engine service from the topology, `https://launchpad.support.sap.com/#/notes/1697613`), then remove the TCP ports that were opened for the service by editing your firewall rules.
- Audit logging: Cloud Audit Logs has two log streams generated automatically. Admin activity logs record API calls or administrative actions that modify the configuration or metadata of a service or project; always enabled, visible to all project members. Data Access logs record API calls that create, modify or read user-provided data and are accessible through Cloud Logging or your activity feed; they are disabled by default for most services (BigQuery is the exception), so enable them explicitly for the services involved (for example Compute Engine, Cloud Storage and Secret Manager) in the project, folder or organization audit configuration.
- Securing a Cloud Storage bucket for backups: use TLS (HTTPS) when sending data to Cloud Storage; Cloud Storage automatically encrypts data at rest, and you can specify your own encryption keys if you have your own key-management system.
- Related security documents: Security center (`https://cloud.google.com/security`), Compliance resource center (`https://cloud.google.com/compliance`), Google security overview (`https://docs.cloud.google.com/docs/security/overview/whitepaper`), Google Infrastructure security design overview.

### High availability and disaster recovery pointers

Compute Engine live migration and automatic restart, together with the high monthly uptime percentage of Compute Engine VMs, might make paying for and maintaining standby systems unnecessary. If required, deploy a multi-host scale-out system with standby hosts for host auto-failover, or a scale-up system with a standby SAP HANA instance in a Linux HA cluster (SAP HANA high-availability planning guide: `https://docs.cloud.google.com/sap/docs/sap-hana-ha-planning-guide`). SAP HANA system replication and SAP HANA backups are the DR features supported (SAP HANA disaster recovery planning guide: `https://docs.cloud.google.com/sap/docs/sap-hana-dr-planning-guide`).

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-hana-operations-guide (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the source says of Data Access logs that "This type of logging is enabled by default in your project". The Cloud Audit Logs documentation (https://docs.cloud.google.com/logging/docs/audit/configure-data-access, retrieved 2026-12-01) states that Data Access audit logs are disabled by default for most services (except some BigQuery services) and must be enabled per project, folder or organization (`gcp-observability`, `references/audit-logs/configure-data-access.md`); the Audit logging bullet above follows that page.
- Adapted from the official docs: the guide shows no command for the SAProuter rule; the snippet adapts the help example of https://docs.cloud.google.com/sdk/gcloud/reference/compute/firewall-rules/create (gcloud 593.0.0 help), replacing `tcp-rule`, `tcp:80` and the sample ranges with placeholders and the SAProuter port, and adding `--network` and `--target-tags` from the same help.
- Source inconsistency: the source says "A new network has no firewall rules and hence no network access" (https://docs.cloud.google.com/sap/docs/sap-hana-operations-guide, retrieved 2026-12-02). The Cloud NGFW documentation (https://docs.cloud.google.com/firewall/docs/firewalls, retrieved 2026-12-02) states that when no VPC firewall rule applies, an implied action is used: "the implied deny ingress rule" blocks incoming traffic, while "the implied allow egress rules ... allow egress to (and established inbound responses from) any IP address". A VM in a new custom network can therefore reach destinations outside the network if it has a route and an external IP address or Cloud NAT; to restrict outbound traffic, create egress deny firewall rules. VPC firewall rules belong to the gcp-networking skill.
- The SAProuter instance has an external IP address and is reachable from the internet; the source restricts the firewall rule to the SAP-provided IP address and port `3299` for that reason.
- The source also shows Console steps for IAM and the HA/DR provider hook (tabs without content); they are omitted.
- Firewall rules, routes, NAT, static IP addresses and Cloud Audit Logs belong to `gcp-networking` / `gcp-compute` / `gcp-observability`; Cloud Storage security belongs to `gcp-storage`.

## Related

- [hana-operations-admin.md](./hana-operations-admin.md)
- [hana-operations-backup-recovery.md](./hana-operations-backup-recovery.md)
