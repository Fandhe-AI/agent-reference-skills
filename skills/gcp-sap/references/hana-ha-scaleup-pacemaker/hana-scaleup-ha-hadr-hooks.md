---
source: https://docs.cloud.google.com/sap/docs/sap-hana-scaleup-ha-manual-config-sles
---

# Enable the SAP HANA HA/DR provider hooks

SUSE and Red Hat recommend enabling the SAP HANA HA/DR provider hooks, which let SAP HANA send notifications for certain events and improve failure detection. Requirements: SAP HANA 2.0 SPS 03 or later for the `SAPHanaSR` hook; SAP HANA 2.0 SPS 05 or later for the `SAPHanaSR-angi` hook (SLES); on RHEL the `chksrv.py` hook needs RHEL 8 for SAP SP6 or later. Complete the steps on both the primary and the secondary site.

## Signature / Usage

SLES: install the `SAPHanaSR-angi` or `SAPHanaSR` package on both nodes first (the `zypper` commands at the top of hana-scaleup-ha-pacemaker-cluster.md, without initializing the cluster); the hook paths and `SAPHanaSR-hookHelper` below come from that package, and SAP HANA loads the hooks only when it starts.

1. As `SID_LCadm`, stop SAP HANA, then open `global.ini` for editing as root or `SID_LCadm`:

```console
> HDB stop
```

```console
> vi /hana/shared/SID/global/hdb/custom/config/global.ini
```

2. Add the definitions to `global.ini`.

### SLES: SLES for SAP 15 SP5 or earlier

```text
[ha_dr_provider_SAPHanaSR]
provider = SAPHanaSR
path = /usr/share/SAPHanaSR/
execution_order = 1

[ha_dr_provider_suschksrv]
provider = susChkSrv
path = /usr/share/SAPHanaSR/
execution_order = 3
action_on_lost = stop

[trace]
ha_dr_saphanasr = info
```

### SLES: SLES for SAP 15 SP6 or SP7, and SLES for SAP 16 or later

The two blocks in the source are identical.

```text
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

### RHEL

The `chksrv.py` hook (`[ha_dr_provider_chksrv]`) requires RHEL 8 for SAP SP6 or later; the `SAPHanaSR` hook requires SAP HANA 2.0 SPS 03 or later.

```text
[ha_dr_provider_SAPHanaSR]
provider = SAPHanaSR
path = /usr/share/SAPHanaSR/srHook
execution_order = 1


[ha_dr_provider_chksrv]
provider = ChkSrv
path = /usr/share/SAPHanaSR/srHook
execution_order = 2
action_on_lost = stop

[trace]
ha_dr_saphanasr = info
ha_dr_chksrv = info
```

3. As root, create a custom sudoers file so that `SID_LCadm` can access the cluster node attributes when `srConnectionChanged()` is called. SLES file `/etc/sudoers.d/SAPHanaSR`; RHEL file `/etc/sudoers.d/20-saphana`. Replace `SITE_A` / `SITE_B` with the site names of the primary and secondary SAP HANA server and `SID_LC` with the SID in lowercase. To view the site names run `crm_mon -A1 | grep site` as root on either server. That command shows them only once the cluster and `SAPHanaTopology` are running, which is later in this procedure; the site names are the `--name` values passed to `hdbnsutil -sr_enable` and `hdbnsutil -sr_register` on the system replication page (`PRIMARY_HOST_NAME` and `SECONDARY_HOST_NAME` there).

### SLES

```console
> visudo -f /etc/sudoers.d/SAPHanaSR
```

SLES for SAP 15 SP5 or earlier:

```text
Cmnd_Alias SOK_SITEA = /usr/sbin/crm_attribute -n hana_SID_LC_site_srHook_SITE_A -v SOK -t crm_config -s SAPHanaSR
Cmnd_Alias SFAIL_SITEA = /usr/sbin/crm_attribute -n hana_SID_LC_site_srHook_SITE_A -v SFAIL -t crm_config -s SAPHanaSR
Cmnd_Alias SOK_SITEB = /usr/sbin/crm_attribute -n hana_SID_LC_site_srHook_SITE_B -v SOK -t crm_config -s SAPHanaSR
Cmnd_Alias SFAIL_SITEB = /usr/sbin/crm_attribute -n hana_SID_LC_site_srHook_SITE_B -v SFAIL -t crm_config -s SAPHanaSR
SID_LCadm ALL=(ALL) NOPASSWD: SOK_SITEA, SFAIL_SITEA, SOK_SITEB, SFAIL_SITEB
```

SLES for SAP 15 SP6 or SP7, and SLES for SAP 16 or later (identical in the source):

```text
Cmnd_Alias SOK_SITEA = /usr/sbin/crm_attribute -n hana_SID_LC_site_srHook_SITE_A -v SOK -t crm_config -s SAPHanaSR
Cmnd_Alias SFAIL_SITEA = /usr/sbin/crm_attribute -n hana_SID_LC_site_srHook_SITE_A -v SFAIL -t crm_config -s SAPHanaSR
Cmnd_Alias SOK_SITEB = /usr/sbin/crm_attribute -n hana_SID_LC_site_srHook_SITE_B -v SOK -t crm_config -s SAPHanaSR
Cmnd_Alias SFAIL_SITEB = /usr/sbin/crm_attribute -n hana_SID_LC_site_srHook_SITE_B -v SFAIL -t crm_config -s SAPHanaSR
Cmnd_Alias HOOK_HELPER = /usr/bin/SAPHanaSR-hookHelper --sid=SID --case=*
SID_LCadm ALL=(ALL) NOPASSWD: SOK_SITEA, SFAIL_SITEA, SOK_SITEB, SFAIL_SITEB, HOOK_HELPER
```

In `/etc/sudoers`, make sure this line is included: for SLES for SAP 15 SP3 or later `@includedir /etc/sudoers.d`; for versions up to SLES for SAP 15 SP2 `#includedir /etc/sudoers.d` (the `#` is part of the syntax, not a comment):

```text
@includedir /etc/sudoers.d
```

```text
#includedir /etc/sudoers.d
```

### RHEL

```console
> visudo -f /etc/sudoers.d/20-saphana
```

```text
Cmnd_Alias SITEA_SOK = /usr/sbin/crm_attribute -n hana_SID_LC_site_srHook_SITE_A -v SOK -t crm_config -s SAPHanaSR
Cmnd_Alias SITEA_SFAIL = /usr/sbin/crm_attribute -n hana_SID_LC_site_srHook_SITE_A -v SFAIL -t crm_config -s SAPHanaSR
Cmnd_Alias SITEB_SOK = /usr/sbin/crm_attribute -n hana_SID_LC_site_srHook_SITE_B -v SOK -t crm_config -s SAPHanaSR
Cmnd_Alias SITEB_SFAIL = /usr/sbin/crm_attribute -n hana_SID_LC_site_srHook_SITE_B -v SFAIL -t crm_config -s SAPHanaSR
SID_LCadm ALL=(ALL) NOPASSWD: SITEA_SOK, SITEA_SFAIL, SITEB_SOK, SITEB_SFAIL
Defaults!SITEA_SOK, SITEA_SFAIL, SITEB_SOK, SITEB_SFAIL !requiretty
```

In `/etc/sudoers` make sure this line is included (the `#` is part of the syntax):

```text
#includedir /etc/sudoers.d
```

4. As `SID_LCadm`, start SAP HANA:

```console
> HDB start
```

On RHEL, on the primary host as `SID_LCadm`, test the status reported by the hook script:

```console
> cdtrace
> awk '/ha_dr_SAPHanaSR.*crm_attribute/ { printf "%s %s %s %s\n",$2,$3,$5,$16 }' nameserver_*
```

## Options / Props

### `action_on_lost` values (SLES hook `susChkSrv`)

| Value | Action when the hook identifies a lost `indexserver` |
| --- | --- |
| `ignore` | The hook does nothing and writes to trace files |
| `stop` | The hook triggers `sapcontrol ... StopSystem` |
| `kill` | The hook triggers `HDB kill-<signal>` |
| `fence` | The hook triggers `crm node fence <host>` |

The RHEL guide does not list the values; its example uses `stop`.

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-hana-scaleup-ha-manual-config-sles and https://docs.cloud.google.com/sap/docs/sap-hana-scaleup-ha-manual-config-rhel, retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0.
- Merged SLES / RHEL page. SLES for SAP 15 SP6 or later uses the `susHanaSR` / `susTkOver` hooks of `SAPHanaSR-angi`; earlier SLES uses `SAPHanaSR` with `susChkSrv`. Details of `action_on_lost`: https://github.com/SUSE/SAPHanaSR/blob/main/man/susChkSrv.py.7 (the source calls it the `susCheckSrv.py` man page).
- To implement the HA/DR provider hooks on a pre-existing SAP HANA system with near-zero downtime, see the SAP HANA operations guide: https://docs.cloud.google.com/sap/docs/sap-hana-operations-guide.
- The sudoers procedure is the vendor-recommended approach; instead of a drop-in file you can add the required access directly to `/etc/sudoers`.
- On SLES, after cluster configuration, verify the hook during a failover test as in Troubleshooting the SAPHanaSR python hook (https://www.suse.com/support/kb/doc/?id=000019865) and HA cluster takeover takes too long on HANA indexserver failure (https://www.suse.com/support/kb/doc/?id=000020845).
- Order differs by OS: on SLES the hooks are enabled before the load balancer and Pacemaker; on RHEL after the cluster and fencing exist and before the cluster defaults.
- `sudoers` changes grant `SID_LCadm` passwordless access to the listed commands only; the drop-in file is edited as root against a production SAP system, so test the setup in a non-production cluster first.

## Related

- [hana-scaleup-ha-system-replication.md](./hana-scaleup-ha-system-replication.md)
- [hana-scaleup-ha-pacemaker-cluster.md](./hana-scaleup-ha-pacemaker-cluster.md)
- [hana-scaleup-ha-failover-test.md](./hana-scaleup-ha-failover-test.md)
