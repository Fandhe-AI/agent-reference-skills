---
source: https://docs.cloud.google.com/sql/docs/sqlserver/about-msdtc
---

# Distributed transactions with MSDTC

Microsoft Distributed Transaction Coordinator (MSDTC) coordinates transactions that span more than one SQL Server instance or resource manager: every participant either commits or rolls back. Cloud SQL for SQL Server supports it (GA) for linked server, client-coordinated (`System.Transactions`, ODBC) and Java XA transactions. It is off by default and enabled on each participating instance.

**Security warning:** Cloud SQL supports only the `TURN_OFF_RPC_SECURITY` RPC authentication mode, so MSDTC does not authenticate RPC callers. Any client that can reach the instance on TCP port `135` or `51999` can send MSDTC RPC calls to it. Enable MSDTC only on instances in a trusted network and limit who can reach these ports.

## Signature / Usage

Snippets taken from https://docs.cloud.google.com/sql/docs/sqlserver/configure-msdtc.

Enable MSDTC on an existing instance. This restarts SQL Server, which causes a short period of downtime:

```bash
gcloud sql instances patch INSTANCE_NAME \
    --msdtc-enabled \
    --msdtc-rpc-auth-mode=turn-off-rpc-security
```

Disable it (also restarts SQL Server):

```bash
gcloud sql instances patch INSTANCE_NAME \
    --no-msdtc-enabled
```

Check the settings:

```bash
gcloud sql instances describe INSTANCE_NAME \
    --format="json(settings.msdtcEnabled,settings.msdtcRpcAuthMode)"
```

Restrict the ports with VPC firewall rules. These rules apply to your VMs, not to the Cloud SQL instances or to traffic between two Cloud SQL instances. First deny outbound MSDTC traffic from all VMs to the private services access allocated range, then allow only the client VMs that run distributed transactions:

```bash
gcloud compute firewall-rules create deny-msdtc-egress-to-cloudsql \
    --network=NETWORK \
    --direction=EGRESS \
    --action=DENY \
    --rules=tcp:135,tcp:51999 \
    --destination-ranges=ALLOCATED_RANGE \
    --priority=1100
```

```bash
gcloud compute firewall-rules create allow-msdtc-egress-to-cloudsql \
    --network=NETWORK \
    --direction=EGRESS \
    --action=ALLOW \
    --rules=tcp:135,tcp:51999 \
    --source-ranges=CLIENT_IP_ADDRESSES \
    --destination-ranges=INSTANCE_IP_ADDRESSES \
    --priority=1000
```

If Cloud SQL instances need to connect back to your client computers (client-coordinated transactions), deny inbound MSDTC traffic to the clients from all sources and allow it only from the allocated range:

```bash
gcloud compute firewall-rules create deny-msdtc-ingress \
    --network=NETWORK \
    --direction=INGRESS \
    --action=DENY \
    --rules=tcp:135,tcp:51999 \
    --source-ranges=0.0.0.0/0 \
    --destination-ranges=CLIENT_IP_ADDRESSES \
    --priority=1100

gcloud compute firewall-rules create allow-msdtc-ingress-from-cloudsql \
    --network=NETWORK \
    --direction=INGRESS \
    --action=ALLOW \
    --rules=tcp:135,tcp:51999 \
    --source-ranges=ALLOCATED_RANGE \
    --destination-ranges=CLIENT_IP_ADDRESSES \
    --priority=1000
```

## Options / Props

| Item | Detail |
|------|--------|
| What enabling does | Uses TCP `135` (RPC endpoint mapper) and `51999` (MSDTC traffic), not changeable; opens both to the same sources that can connect on `1433`; creates DNS records for the machine name; restarts SQL Server |
| Supported configuration | Private services access; public IP disabled; Private Service Connect disabled; primary instance with no read replicas or read pools |
| Participants | All in the same region and the same VPC network |
| High availability | The configuration is applied to primary and standby, so MSDTC keeps working after a failover |
| Machine name | Participants are identified by `SELECT SERVERPROPERTY('MachineName');`, not by the instance name or IP address |
| RPC auth mode | `msdtcRpcAuthMode` must be set explicitly to `TURN_OFF_RPC_SECURITY` (gcloud `turn-off-rpc-security`); any other mode fails |

## Notes

- You can't create a read replica or a read pool for an instance that has MSDTC enabled.
- On-premises SQL Server and SQL Server on Compute Engine can't be resource managers in the same distributed transaction as a Cloud SQL instance.
- Client-coordinated transactions need a client that uses MSDTC on Windows; .NET (formerly .NET Core) on Linux doesn't support MSDTC. The client machine name must be 15 characters or fewer and must not end with a hyphen.
- With Managed Microsoft AD, instances use the AD domain controllers for DNS; create a `REGION.msdtc-vpc-psa.goog` zone in Active Directory DNS with records for each participant.
- If the private IP address changes, the DNS records aren't updated automatically; run `gcloud sql instances patch` with `--reconcile-psa-networking` (no SQL Server restart).
- Known issue: a clone, restore or point-in-time recovery copy inherits the source's MSDTC identity if the source had MSDTC enabled and had run at least one distributed transaction before the clone or backup; the same applies when you restore a backup onto an existing instance. Linked server distributed transactions between two instances sharing an identity fail with error `7391`; don't run them between an instance and its copy. Client-coordinated transactions aren't affected.
- Because `1000` is the default firewall rule priority, if the network has allow rules at `1000` or lower, use lower numbers (for example `800` for allow and `850` for deny). Never use `0.0.0.0/0` as an allowed source range for ports `135` and `51999`.
- Organizations that don't allow unauthenticated MSDTC can block it with a custom organization policy constraint.
- There's no additional charge for enabling MSDTC.
- Source: https://docs.cloud.google.com/sql/docs/sqlserver/about-msdtc (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sql/docs/sqlserver/configure-msdtc (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0; the gcloud commands)
- Source: https://docs.cloud.google.com/sql/docs/release-notes (retrieved 2026-12-24; CC BY 4.0; the December 15, 2026 GA entry)

## Related

- [features.md](./features.md)
- [high-availability.md](./high-availability.md)
- [replication.md](./replication.md)
- [ad.md](./ad.md)
