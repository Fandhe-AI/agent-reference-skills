---
source: https://docs.cloud.google.com/sap/docs/sap-hana-scaleout-ha-manual-config-sles
---

# Set up the Pacemaker cluster: initialization, corosync settings, fencing

Create the Pacemaker cluster on all hosts (primary, secondary and majority maker), tune the `corosync.conf` `totem` parameters, define a `fence_gce` fencing device per host VM, and delay the Corosync restart after a fence. SLES uses `crm`; RHEL uses `pcs` and the packages installed first. SUSE documentation: https://documentation.suse.com/#sle-ha. RHEL procedure is based on https://access.redhat.com/articles/3479821 and https://access.redhat.com/solutions/4386601 (a Red Hat subscription is required). Names `primary-master-name`, `PRIMARY_HOST_NAME` etc. are placeholders; host names must equal the VM instance names.

## Signature / Usage

### SLES: initialize the cluster and set the properties

On the primary host as root (ignore the warnings about SBD and the default password; they are not used in this deployment):

```bash
crm cluster init -y
```

```bash
ha-cluster-init -y
```

The first command is for SLES 15, the second for SLES 12. Enable maintenance mode and set the general cluster properties:

```bash
crm configure property maintenance-mode="true"
```

```bash
crm configure property stonith-timeout="300s"
crm configure property stonith-action="reboot"
crm configure property stonith-enabled="true"
crm configure property cluster-infrastructure="corosync"
crm configure property cluster-name="hacluster"
crm configure property placement-strategy="balanced"
crm configure property no-quorum-policy="freeze"
crm configure property concurrent-fencing="true"

crm configure rsc_defaults migration-threshold="50"
crm configure rsc_defaults resource-stickiness="1000"

crm configure op_defaults timeout="600"
```

### RHEL: install packages and start pcsd (all hosts)

On the Google-provided RHEL-for-SAP image some packages are installed but modifications are needed. As root on all hosts: remove the scale-up resource agent, install Pacemaker and the scale-out resource agents, update packages, set the `hacluster` password, allow high-availability traffic in the OS firewall, and start `pcsd`:

```console
# yum -y remove resource-agents-sap-hana
```

```console
# yum -y install pcs pacemaker fence-agents-gce resource-agents-gcp resource-agents-sap-hana-scaleout
```

```console
# passwd hacluster
```

```console
# firewall-cmd --permanent --add-service=high-availability
```

```console
# firewall-cmd --reload
```

The `high-availability` service covers only the cluster's own traffic. SAP HANA SQL clients, system replication between the sites and the health check port (see the load balancer page) need their own firewalld rules; the system replication ports must already be allowed before system replication is enabled (see the system replication and hooks page), and the health check port is allowed on the load balancer page. Take any further ports for your instance number and tenant databases, such as those for client networks, from SAP's [TCP/IP Ports of All SAP Products](https://help.sap.com/viewer/575a9f0e56f34c6e8138439eefc32b16/2.0/en-US/616a3c0b1cc748238de9c0341b15c63c.html) and allow them only from the networks that need them, with the same kind of firewalld rich rule as on the system replication and hooks page.

```console
# systemctl start pcsd.service
# systemctl enable pcsd.service
```

```console
# systemctl status pcsd.service
```

Update the packages with `yum update -y`. Automated for all hosts in `nodes.txt` (set the `hacluster` password separately):

Adapted (not in the official docs): the source reads the password with `read -r HA_PASSWD` and runs `yes $HA_PASSWD | sudo passwd hacluster` inside the remote command string, which exposes the password in process arguments and lets the remote shell interpret its characters; the `passwd` part is removed, so set the password on each host with `passwd hacluster` as in the manual step above. The source also reads each `nodes.txt` line into one variable `HOST` and relies on word splitting of the unquoted `--zone $HOST`; the loop reads `ZONE` and `HOST` separately with `read -r` and quotes them.

```bash
while read -r -u10 ZONE HOST ;  do gcloud compute ssh --tunnel-through-iap --quiet --zone "${ZONE}" "${HOST}" -- "sudo yum -y remove resource-agents-sap-hana; sudo yum -y install pcs pacemaker fence-agents-gce resource-agents-sap-hana-scaleout resource-agents-gcp; sudo yum update -y; sudo firewall-cmd --permanent --add-service=high-availability; sudo firewall-cmd --reload; sudo systemctl start pcsd.service; sudo systemctl enable pcsd.service"; done 10< nodes.txt
```

RHEL: the `/etc/hosts` of all hosts (built from `hosts.txt` on the host preparation page) lists the host names and internal IPs of all cluster instances, for example:

```text
127.0.0.1 localhost localhost.localdomain localhost4 localhost4.localdomain4
::1                localhost localhost.localdomain localhost6 localhost6.localdomain6
10.138.0.1 rhel-hana-primary.us-west1-a.c.project-name.internal rhel-hana-primary # Added by Google
169.254.169.254 metadata.google.internal # Added by Google
10.138.0.1 rhel-hana-primary
10.138.0.2 rhel-hana-primaryw1
10.138.0.3 rhel-hana-secondary
10.138.0.4 rhel-hana-secondaryw1
10.138.0.5 rhel-sap-mm
```

### RHEL: create the cluster

As root on the primary master host, authorize `hacluster` for every host that is part of the cluster (enter the user name and password set above), generate and synchronize the corosync configuration:

#### RHEL 8.0 and later

```bash
pcs host auth primary-master-name primary-worker-name(s) secondary-master-name secondary-worker-name(s) majority-maker-name
```

```bash
pcs cluster setup scale_out_hsr primary-master-name primary-worker-name(s) secondary-master-name secondary-worker-name(s) majority-maker-name
```

#### RHEL 7.6 and later

```bash
pcs cluster auth primary-master-name primary-worker-name(s) secondary-master-name secondary-worker-name(s) majority-maker-name
```

```bash
pcs cluster setup --start --name hanascaleoutsr primary-master-name primary-worker-name(s) secondary-master-name secondary-worker-name(s) majority-maker-name
```

### Edit the corosync.conf default settings (SLES and RHEL)

Open `/etc/corosync/corosync.conf`, remove the `consensus` parameter, and set the other `totem` parameters to the values in the table below. RHEL then syncs the configuration across the cluster, starts the cluster automatically and checks the active settings:

```console
# pcs cluster sync corosync
```

```console
# pcs cluster sync
```

```console
# pcs cluster enable --all
# pcs cluster start --all
```

Adapted (not in the official docs): the source sets maintenance mode right after `pcs host auth` / `pcs cluster auth`, before `pcs cluster setup` creates the cluster; it is set here once the cluster is running and before any resource is added.

```bash
pcs property set maintenance-mode=true
```

```console
# corosync-cmapctl
```

The first sync command is for RHEL 8 and later, the second for RHEL 7.

### SLES: join all hosts to the cluster

Run the join command as root on each host other than the primary host, including the majority maker; `-c PRIMARY_HOST_NAME` joins the local host to the cluster that the primary host initialized (SLES 15 first, SLES 12 second). Running it on the primary host itself only fails with the error noted below:

```bash
crm cluster join -y -c PRIMARY_HOST_NAME
```

```bash
ha-cluster-join -y -c PRIMARY_HOST_NAME
```

Automated from one host over SSH for all hosts in `nodes.txt`, so each join runs on the host being joined (ignore `ERROR: cluster.join: Abort: Cluster is currently active`, raised when joining the primary node to itself):

Adapted (not in the official docs): the source reads each `nodes.txt` line (`ZONE HOST`) into one variable `HOST` and relies on word splitting of the unquoted `--zone $HOST`; the loop reads `ZONE` and `HOST` separately with `read -r` and quotes them.

```bash
while read -r -u10 ZONE HOST ;  do echo "Joining ${HOST} to Pacemaker cluster";
gcloud compute ssh --tunnel-through-iap --quiet --zone "${ZONE}" "${HOST}" -- sudo ha-cluster-join -y -c PRIMARY_HOST_NAME;
done 10< nodes.txt
```

From any host as root, confirm that the cluster shows all nodes (expected `CLUSTER OK: 5 nodes online, 0 resources configured` for the example):

```console
# crm_mon -s
```

Set up the `fence_gce` fencing devices, the Corosync restart delay after a fence and (RHEL) the cluster defaults on the fencing page. Order: SLES sets up fencing first and then the Corosync delay; RHEL does the Corosync delay first and then fencing.

## Options / Props

### Recommended `totem` parameters in `corosync.conf`

| Parameter | Recommended value | Impact of changing the value |
|---|---|---|
| `join` | 60 (ms) | Increases how long the node waits for `join` messages in the membership protocol. |
| `max_messages` | 20 | Increases the maximum number of messages that might be sent by the node after receiving the token. |
| `token` | 20000 (ms) | Increases how long the node waits for a `totem` token before declaring token loss, assuming a node failure and acting. More tolerant of momentary infrastructure events such as a live migration, but the cluster takes longer to detect and recover from a node failure. It also determines the default of `consensus`. |
| `consensus` | N/A | Omit it. When unspecified, Corosync sets it to 1.2 times `token` (`24000` for `token` `20000`). If you specify it explicitly, use `24000` or `1.2*token`, whichever is greater. |
| `token_retransmits_before_loss_const` | 10 | Increases the number of token retransmits before the node concludes the recipient failed and acts. |
| `transport` | For SLES: `udpu`; for RHEL 8 or later: `knet`; for RHEL 7: `udpu` | Specifies the transport mechanism used by corosync. |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-hana-scaleout-ha-manual-config-sles and https://docs.cloud.google.com/sap/docs/sap-hana-ha-scaleout-config-rhel, retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0.
- These commands run as root and change a production cluster: maintenance mode, `stonith` properties, `corosync` and `pcs` / `crm configure` changes. Test in a non-production cluster first.
- Credentials: the `hacluster` password is typed at the `passwd` prompt; Adapted from the official docs: the source's automated RHEL script reads it with `read -r HA_PASSWD` and pipes it with `yes $HA_PASSWD | sudo passwd hacluster` inside the SSH command string; that part is removed and the password is set with `passwd hacluster` on each host.
- The source also shows the example outputs of `systemctl status pcsd.service` and `crm_mon -s`; not repeated here.
- OS differences:

| Item | SLES | RHEL |
|---|---|---|
| Cluster tool | `crm` (`crm cluster init` / `join`, SLES 12: `ha-cluster-init` / `ha-cluster-join`) | `pcs` (`pcs host auth`, `pcs cluster setup`) |
| Cluster name | `hacluster` (property `cluster-name`) | `scale_out_hsr` (RHEL 8.0 and later), `hanascaleoutsr` (RHEL 7.6 and later) |

- Adapted from the official docs: the paragraph after `firewall-cmd --reload` on what the `high-availability` service does not cover. It builds on the source step "In the RHEL-for-SAP images provided by Google Cloud, the OS firewall service is active by default. Configure the firewall service to allow high-availability traffic", which allows only that service; the system replication ports are allowed on the system replication and hooks page and the health check port on the load balancer page, and SAP's port list is linked from the Google Cloud SAP deployment guides.
- Boundary: gcloud `compute` ssh by `gcp-compute`; IAP TCP forwarding (`--tunnel-through-iap`) by `gcp-security`.
- Adapted from the official docs: the `nodes.txt` loops read `ZONE` and `HOST` with `read -r`, quote them, and no longer rely on word splitting of one variable.
- Adapted from the official docs: the source's `totem` table also lists `secauth` with the value `off`, which disables authentication and encryption of all `totem` messages; that row is not reproduced as a setting here. Keep cluster message authentication as your OS vendor's documentation describes.

## Related

- [hana-scaleout-ha-pacemaker-fencing.md](./hana-scaleout-ha-pacemaker-fencing.md)
- [hana-scaleout-ha-load-balancer.md](./hana-scaleout-ha-load-balancer.md)
- [hana-scaleout-ha-resources-sles.md](./hana-scaleout-ha-resources-sles.md)
- [hana-scaleout-ha-resources-rhel.md](./hana-scaleout-ha-resources-rhel.md)
