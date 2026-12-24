---
source: https://docs.cloud.google.com/sap/docs/sap-hana-scaleout-ha-manual-config-sles
---

# Back up the databases, enable SAP HANA system replication and the HA/DR provider hooks

Back up the SAP HANA databases to start logging for system replication, enable system replication between the primary and secondary sites (copying the SSFS data and key files), and enable the SAP HANA HA/DR provider hooks that SUSE or Red Hat recommend to improve failure detection. The SAP documentation is definitive for system replication; the copy method here is one possible method. Applies to SLES and RHEL; the hook configuration differs.

## Signature / Usage

### Back up the databases

On the primary host switch to `SID_LCadm` (the command can differ with your OS image), back up each database (with multiple tenant databases in an MDC configuration, back up each tenant too) and confirm that the logging mode is `normal`:

```bash
sudo -i -u SID_LCadm
```

```console
> hdbsql -t -u system -p SYSTEM_PASSWORD -i INST_NUM \
  "backup data using file ('full')"
```

```console
> hdbsql -t -d SYSTEMDB -u system -p SYSTEM_PASSWORD -i INST_NUM \
  "backup data using file ('full')"
```

```console
> hdbsql -t -d SID -u system -p SYSTEM_PASSWORD -i INST_NUM \
  "backup data using file ('full')"
```

```console
> hdbsql -u system -p SYSTEM_PASSWORD -i INST_NUM \
  "select value from "SYS"."M_INIFILE_CONTENTS" where key='log_mode'"
```

The first command is for a single-database-container system; the next two are for MDC (system database and tenant). The log mode query returns `VALUE "normal"`.

### Enable SAP HANA system replication

On RHEL the OS firewall service (firewalld) is active by default in the RHEL-for-SAP images provided by Google Cloud, so system replication between the sites is blocked until its ports are allowed. Before you enable system replication, allow the SAP HANA ports for your instance number on all SAP HANA hosts of both sites from the other hosts' addresses (SAP's [TCP/IP Ports of All SAP Products](https://help.sap.com/viewer/575a9f0e56f34c6e8138439eefc32b16/2.0/en-US/616a3c0b1cc748238de9c0341b15c63c.html)); the Pacemaker cluster page refers back to this step.

Adapted (not in the official docs): an example firewalld rich rule that allows one SAP HANA port range from one source range, run as root on every RHEL SAP HANA host; repeat it per source range and port range.

```console
# firewall-cmd --permanent --add-rich-rule='rule family="ipv4" source address="SOURCE_CIDR" port port="HANA_PORT_RANGE" protocol="tcp" accept'
# firewall-cmd --reload
```

On the primary host as `SID_LCadm`, run `> hdbnsutil -sr_enable --name=PRIMARY_HOST_NAME`. On the secondary host: as `SID_LCadm` stop SAP HANA with `> sapcontrol -nr INST_NUM -function StopSystem`; as root archive the existing SSFS data and key files, copy them from the primary host, then set ownership and permissions; as `SID_LCadm` register the secondary and start SAP HANA with `> sapcontrol -nr INST_NUM -function StartSystem`.

```console
# cd /usr/sap/SID/SYS/global/security/rsecssfs/
# mv data/SSFS_SID.DAT data/SSFS_SID.DAT-ARC
# mv key/SSFS_SID.KEY key/SSFS_SID.KEY-ARC
```

Adapted (not in the official docs): the source passes `-o StrictHostKeyChecking=no`, which accepts any host key while copying the secure store data and key; the option is removed, so check the primary host's key fingerprint through a trusted channel before you accept it on the first connection.

```console
# scp \
PRIMARY_HOST_NAME:/usr/sap/SID/SYS/global/security/rsecssfs/data/SSFS_SID.DAT \
/usr/sap/SID/SYS/global/security/rsecssfs/data/SSFS_SID.DAT
```

Adapted (not in the official docs): `-o StrictHostKeyChecking=no` removed, as above.

```console
# scp \
PRIMARY_HOST_NAME:/usr/sap/SID/SYS/global/security/rsecssfs/key/SSFS_SID.KEY \
/usr/sap/SID/SYS/global/security/rsecssfs/key/SSFS_SID.KEY
```

```console
# chown SID_LCadm:sapsys /usr/sap/SID/SYS/global/security/rsecssfs/data/SSFS_SID.DAT
# chown SID_LCadm:sapsys /usr/sap/SID/SYS/global/security/rsecssfs/key/SSFS_SID.KEY
```

```console
# chmod 644 /usr/sap/SID/SYS/global/security/rsecssfs/data/SSFS_SID.DAT
# chmod 640 /usr/sap/SID/SYS/global/security/rsecssfs/key/SSFS_SID.KEY
```

```console
> hdbnsutil -sr_register --remoteHost=PRIMARY_HOST_NAME --remoteInstance=INST_NUM \
--replicationMode=syncmem --operationMode=logreplay --name=SECONDARY_HOST_NAME
```

Validate on the primary host as `SID_LCadm`: for the `xsengine`, `nameserver` and `indexserver` services the `Secondary Active Status` is `YES` and the `Replication Status` is `ACTIVE`; the `overall system replication status` shows `ACTIVE`.

Adapted (not in the official docs): `$DIR_INSTANCE` is quoted (`"${DIR_INSTANCE}"`).

```console
$ python "${DIR_INSTANCE}"/exe/python_support/systemReplicationStatus.py
```

### Enable the SAP HANA HA/DR provider hooks

The hooks let SAP HANA send notifications for certain events and improve failure detection. Requirements: SAP HANA 2.0 SPS 03 or later for the `SAPHanaSR` hook and SAP HANA 2.0 SPS 05 or later for the `SAPHanaSR-angi` hook (SLES); SAP HANA 2.0 SPS 03 or later (RHEL). On both the primary and secondary site, as `SID_LCadm` stop SAP HANA with `> sapcontrol -nr INST_NUM -function StopSystem`, then (as root or `SID_LCadm`) edit `global.ini` with `> vi /hana/shared/SID/global/hdb/custom/config/global.ini`:

#### SLES for SAP 15 SP5 or earlier

```bash
[ha_dr_provider_saphanasrmultitarget]
provider = SAPHanaSrMultiTarget
path = /usr/share/SAPHanaSR-ScaleOut/
execution_order = 1

[ha_dr_provider_sustkover]
provider = susTkOver
path = /usr/share/SAPHanaSR-ScaleOut/
execution_order = 2
sustkover_timeout = 30

[ha_dr_provider_suschksrv]
provider = susChkSrv
path = /usr/share/SAPHanaSR-ScaleOut/
execution_order = 3
action_on_lost = stop

[trace]
ha_dr_saphanasrmultitarget = info
ha_dr_sustkover = info
```

#### SLES for SAP 15 SP6 or SP7, and SLES for SAP 16 or later (identical blocks)

```bash
[ha_dr_provider_susHanaSR]
provider = susHanaSR
path = /usr/share/SAPHanaSR-angi
execution_order = 1

[ha_dr_provider_suschksrv]
provider = susChkSrv
path = /usr/share/SAPHanaSR-angi
execution_order = 3
action_on_lost = kill

[ha_dr_provider_susTkOver]
provider = susTkOver
path = /usr/share/SAPHanaSR-angi
execution_order = 2
sustkover_timeout = 30

[trace]
ha_dr_sushanasr = info
ha_dr_suschksrv = info
ha_dr_sustkover = info
```

#### RHEL

The source's note: "To implement the `chksrv.py` hook, you require RHEL 8 for SAP SP6 or later." The `/usr/share/SAPHanaSR-ScaleOut/` path exists only after the RHEL resource agent package is installed, which the source does on the Pacemaker cluster page (after this step); install it first if `global.ini` is edited now.

```bash
[ha_dr_provider_SAPHanaSR]
provider = SAPHanaSR
path = /usr/share/SAPHanaSR-ScaleOut/
execution_order = 1

[ha_dr_provider_chksrv]
provider = ChkSrv
path = /usr/share/SAPHanaSR-ScaleOut/
execution_order = 2
action_on_lost = stop

[trace]
ha_dr_saphanasr = info
ha_dr_chksrv = info
```

As root create a custom sudoers file with `> visudo -f /etc/sudoers.d/SAPHanaSR` (RHEL: `> visudo -f /etc/sudoers.d/20-saphana`) so `SID_LCadm` can access the cluster node attributes when the `srConnectionChanged()` hook method is called. Replace `SID_LC` with the SID in lowercase letters; for SLES 15 SP6 / 16 or later also replace `SITE_A` / `SITE_B` with the site names of the primary and secondary SAP HANA servers (view them with `crm_mon -A1 | grep site` as root on either server; this needs a running cluster, which the source creates only later, on the Pacemaker cluster page). The site names are the `--name` values passed to `hdbnsutil -sr_enable` and `hdbnsutil -sr_register` above (`PRIMARY_HOST_NAME` and `SECONDARY_HOST_NAME`).

#### SLES for SAP 15 SP5 or earlier

```bash
SID_LCadm ALL=(ALL) NOPASSWD: /usr/sbin/crm_attribute -n hana_SID_LC_site_srHook_*
SID_LCadm ALL=(ALL) NOPASSWD: /usr/sbin/crm_attribute -n hana_SID_LC_gsh *
SID_LCadm ALL=(ALL) NOPASSWD: /usr/sbin/SAPHanaSR-hookHelper --sid=SID_LC *
```

#### SLES for SAP 15 SP6 or SP7, and 16 or later (identical blocks)

In `/etc/sudoers.d/SAPHanaSR`:

```bash
Cmnd_Alias SOK_SITEA = /usr/sbin/crm_attribute -n hana_SID_LC_site_srHook_SITE_A -v SOK -t crm_config -s SAPHanaSR
Cmnd_Alias SFAIL_SITEA = /usr/sbin/crm_attribute -n hana_SID_LC_site_srHook_SITE_A -v SFAIL -t crm_config -s SAPHanaSR
Cmnd_Alias SOK_SITEB = /usr/sbin/crm_attribute -n hana_SID_LC_site_srHook_SITE_B -v SOK -t crm_config -s SAPHanaSR
Cmnd_Alias SFAIL_SITEB = /usr/sbin/crm_attribute -n hana_SID_LC_site_srHook_SITE_B -v SFAIL -t crm_config -s SAPHanaSR
SID_LCadm ALL=(ALL) NOPASSWD: /usr/bin/SAPHanaSR-hookHelper --sid=SID --case=*
SID_LCadm ALL=(ALL) NOPASSWD: SOK_SITEA, SFAIL_SITEA, SOK_SITEB, SFAIL_SITEB
```

#### RHEL

In `/etc/sudoers.d/20-saphana`:

```bash
Cmnd_Alias SOK = /usr/sbin/crm_attribute -n hana_SID_LC_glob_srHook -v SOK -t crm_config -s SAPHanaSR
Cmnd_Alias SFAIL = /usr/sbin/crm_attribute -n hana_SID_LC_glob_srHook -v SFAIL -t crm_config -s SAPHanaSR
SID_LCadm ALL=(ALL) NOPASSWD: SOK, SFAIL
Defaults!SOK, SFAIL !requiretty
```

#### All versions

Make sure `/etc/sudoers` includes the drop-in directory: for SLES for SAP 15 SP3 or later `@includedir /etc/sudoers.d`; for versions up to SLES for SAP 15 SP2 and for RHEL `#includedir /etc/sudoers.d` (the `#` is part of the syntax, not a comment). Then as `SID_LCadm` start SAP HANA with `> sapcontrol -nr INST_NUM -function StartSystem`.

RHEL only: on the primary host as `SID_LCadm`, test the status the hook script reports:

```console
> cdtrace
> awk '/ha_dr_SAPHanaSR.*crm_attribute/ { printf "%s %s %s %s\n",$2,$3,$5,$16 }' nameserver_*
```

## Options / Props

### `action_on_lost` values (SLES hook `susChkSrv`)

| Value | Effect |
|---|---|
| `ignore` | The hook does nothing and writes to trace files. |
| `stop` | The hook triggers `sapcontrol ... StopSystem`. |
| `kill` | The hook triggers `HDB kill-<signal>`. |
| `fence` | The hook triggers `crm node fence <host>`. |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-hana-scaleout-ha-manual-config-sles and https://docs.cloud.google.com/sap/docs/sap-hana-ha-scaleout-config-rhel, retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0.
- These commands run as root or `SID_LCadm` against a production SAP system (`sr_enable`, `sapcontrol StopSystem`, `sudoers` changes); test them in a non-production cluster first. Credentials: `-p SYSTEM_PASSWORD` puts the database password on the command line (shell history); the source shows only this form for `hdbsql`.
- `action_on_lost` meanings and the `susChkSrv` man page: https://github.com/SUSE/SAPHanaSR/blob/main/man/susChkSrv.py.7. The value in the source's `global.ini` example differs by OS: `stop` (SLES 15 SP5 or earlier, RHEL) and `kill` (SLES 15 SP6 / 16 or later). RHEL: to implement the `chksrv.py` hook you need RHEL 8 for SAP SP6 or later.
- Adapted from the official docs: these remarks are not in the source: the RHEL hook path exists only after the resource agent package is installed, `crm_mon` needs a running cluster, and the site names are the `--name` values passed to `hdbnsutil`.
- Hooks on a pre-existing SAP HANA system with near-zero downtime: see the SAP HANA operations guide, https://docs.cloud.google.com/sap/docs/sap-hana-operations-guide. After the cluster is configured, verify the SLES hook during a failover test: https://www.suse.com/support/kb/doc/?id=000019865 and https://www.suse.com/support/kb/doc/?id=000020845. The procedure is the one SUSE / Red Hat recommend; instead of a drop-in file you can add the access directly to `/etc/sudoers`. The source also shows the output of the backup commands (for example `0 rows affected (overall time 18.416058 sec; ...)`), and the SLES 16 or later variants of the hook and sudoers blocks, which are identical to 15 SP6 / SP7.
- Adapted from the official docs: the hook steps in the source stop and start SAP HANA with `sapcontrol -nr 00` (instance number `00`) while the replication steps use `INST_NUM`; this page uses `INST_NUM` for both. Shell variables in the commands (`$DIR_INSTANCE` and others) are quoted. The source copies the SSFS files with `scp -o StrictHostKeyChecking=no`; the option is removed so the host key is verified.
- Adapted from the official docs: the RHEL firewalld rich rule before `hdbnsutil -sr_enable`. The RHEL guide says "In the RHEL-for-SAP images provided by Google Cloud, the OS firewall service is active by default" and allows only the `high-availability` service later, on the Pacemaker cluster page; without the SAP HANA ports, replication cannot reach `ACTIVE`. The VPC firewall rules of the deployment do not open the host firewall. The same step is on the scale-up system replication page (`hana-scaleup-ha-system-replication.md` in the `hana-ha-scaleup-pacemaker` category).
- OS differences:

| Item | SLES | RHEL |
|---|---|---|
| Hook sudoers file | `/etc/sudoers.d/SAPHanaSR` | `/etc/sudoers.d/20-saphana` |
| Include directive | `@includedir` (15 SP3 or later) / `#includedir` (up to 15 SP2) | `#includedir` |
| Hook providers | `SAPHanaSrMultiTarget`, `susTkOver`, `susChkSrv` (15 SP5 or earlier); `susHanaSR`, `susChkSrv`, `susTkOver` (15 SP6 or later) | `SAPHanaSR`, `ChkSrv` |

## Related

- [hana-scaleout-ha-host-preparation.md](./hana-scaleout-ha-host-preparation.md)
- [hana-scaleout-ha-load-balancer.md](./hana-scaleout-ha-load-balancer.md)
