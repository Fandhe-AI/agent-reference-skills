---
source: https://docs.cloud.google.com/sap/docs/upgrade-suse-scale-up-to-angi
---

# Upgrade SAPHanaSR to SAPHanaSR-angi in a SLES scale-up HA cluster

Procedure to upgrade the `SAPHanaSR` resource agent to the `SAPHanaSR-angi` (Advanced Next Generation Interface) resource agent in a SLES based SAP HANA scale-up high-availability (HA) cluster on Google Cloud. `SAPHanaSR-angi` is the successor of `SAPHanaSR`; from SLES for SAP 15 SP6, Google Cloud recommends it. The example assumes an SAP HANA scale-up HA system on SLES for SAP 15 SP4 with SID `ABC`, derived from the SUSE blog "How to upgrade to `SAPHanaSR-angi`".

## Signature / Usage

Before you begin: use the latest patch of SLES 15 SP4 or later. Only the latest patch of these OS versions contains the SUSE-provided `SAPHanaSR-upgrade-to-angi-demo` script, in `/usr/share/SAPHanaSR/samples`. If you use an earlier OS version, update first.

### 1. Prepare the instances for upgrade

1. On the primary instance install the `ClusterTools2` package:

   ```bash
   zypper -y install ClusterTools2
   ```

   Verify the installation:

   ```bash
   zypper info ClusterTools2
   ```
2. Copy the SUSE demo script to `/root/bin`. It backs up configuration files and generates the commands for the upgrade:

   ```bash
   cp -p /usr/share/SAPHanaSR/samples/SAPHanaSR-upgrade-to-angi-demo /root/bin/
   cd /root/bin
   ls -lrt
   ```
3. On the secondary instance repeat steps 1-2.
4. From either instance run the demo script:

   ```bash
   ./SAPHanaSR-upgrade-to-angi-demo --upgrade > upgrade-to-angi.txt
   ```
5. Validate that the backup files are present:

   ```bash
   ls -l
   ```

### 2. Remove resource configurations from the cluster

1. From either instance, put the `SAPHana` and `SAPHanaTopology` cluster resources in maintenance mode:

   ```bash
   cs_wait_for_idle -s 3 >/dev/null
   crm resource maintenance msl_SAPHana_ABC_HDB00 on
   cs_wait_for_idle -s 3 >/dev/null
   crm resource maintenance cln_SAPHanaTopology_ABC_HDB00 on
   cs_wait_for_idle -s 3 >/dev/null
   echo "property cib-bootstrap-options: stop-orphan-resources=false" | crm configure load update -
   ```

   Verify with `crm status`: the output must show that the resources are `unmanaged`.
2. On the primary instance, remove the existing HA/DR provider hook configuration.
   Adapted (not in the official docs): the source edits `/etc/sudoers.d/20-saphana`, but the Google Cloud SLES HA guide keeps the `SAPHanaSR` sudoers entries in `/etc/sudoers.d/SAPHanaSR`; the fence below sets `SUDOERS_FILE` to that file. Set it to the file that actually holds your `crm_attribute` and `SAPHanaSR-hookHelper` entries (`ls /etc/sudoers.d`; use `/etc/sudoers.d/20-saphana` if that is where they are):

   ```bash
   SUDOERS_FILE=/etc/sudoers.d/SAPHanaSR
   grep "^\[ha_dr_provider_" /hana/shared/ABC/global/hdb/custom/config/global.ini
   su - abcadm -c "/usr/sbin/SAPHanaSR-manageProvider --sid=ABC --show --provider=SAPHanaSR" > /run/SAPHanaSR-upgrade-to-angi-demo.12915.global.ini.SAPHanaSR
   su - abcadm -c "/usr/sbin/SAPHanaSR-manageProvider --sid=ABC --reconfigure --remove /run/SAPHanaSR-upgrade-to-angi-demo.12915.global.ini.SAPHanaSR"
   rm /run/SAPHanaSR-upgrade-to-angi-demo.12915.global.ini.SAPHanaSR
   rm /run/SAPHanaSR-upgrade-to-angi-demo.12915.global.ini.suschksrv
   su - abcadm -c "hdbnsutil -reloadHADRProviders"
   grep "^\[ha_dr_provider_" /hana/shared/ABC/global/hdb/custom/config/global.ini
   cp "${SUDOERS_FILE}" /run/SAPHanaSR-upgrade-to-angi-demo.12915.sudoers.classic
   grep -v "abcadm.*ALL..NOPASSWD.*crm_attribute.*abc" /run/SAPHanaSR-upgrade-to-angi-demo.12915.sudoers.classic > "${SUDOERS_FILE}"
   cp "${SUDOERS_FILE}" /run/SAPHanaSR-upgrade-to-angi-demo.12915.sudoers.classic
   grep -v "abcadm.*ALL..NOPASSWD.*SAPHanaSR-hookHelper.*sid=ABC" /run/SAPHanaSR-upgrade-to-angi-demo.12915.sudoers.classic > "${SUDOERS_FILE}"
   rm /run/SAPHanaSR-upgrade-to-angi-demo.12915.sudoers.classic
   ```
3. On the secondary instance, repeat step 2.
4. From either instance, remove the configuration of the `SAPHana` resource agent:

   ```bash
   cibadmin --delete --xpath "//rsc_colocation[@id='col_saphana_ip_ABC_HDB00']"
   cibadmin --delete --xpath "//rsc_order[@id='ord_SAPHana_ABC_HDB00']"
   cibadmin --delete --xpath "//master[@id='msl_SAPHana_ABC_HDB00']"
   cs_wait_for_idle -s 3 >/dev/null
   crm resource refresh rsc_SAPHana_ABC_HDB00
   ```

   Verify with `crm status`: the `SAPHana` resource configuration is removed.
5. From either instance, remove the configuration of the `SAPHanaTopology` resource agent:

   ```bash
   cs_wait_for_idle -s 3 >/dev/null
   cibadmin --delete --xpath "//rsc_order[@id='ord_SAPHana_ABC_HDB00']"
   cibadmin --delete --xpath "//clone[@id='cln_SAPHanaTopology_ABC_HDB00']"
   cs_wait_for_idle -s 3 >/dev/null
   crm resource refresh rsc_SAPHanaTopology_ABC_HDB00
   ```
6. On the primary instance, remove the other cluster properties:

   ```bash
   cs_wait_for_idle -s 3 >/dev/null
   crm_attribute --delete --type crm_config --name hana_abc_site_srHook_sles-sp4-angi-vm2
   crm_attribute --delete --type crm_config --name hana_abc_site_srHook_sles-sp4-angi-vm1
   cs_wait_for_idle -s 3 >/dev/null
   crm_attribute --node sles-sp4-angi-vm1 --name hana_abc_op_mode --delete
   crm_attribute --node sles-sp4-angi-vm1 --name lpa_abc_lpt --delete
   crm_attribute --node sles-sp4-angi-vm1 --name hana_abc_srmode --delete
   crm_attribute --node sles-sp4-angi-vm1 --name hana_abc_vhost --delete
   crm_attribute --node sles-sp4-angi-vm1 --name hana_abc_remoteHost --delete
   crm_attribute --node sles-sp4-angi-vm1 --name hana_abc_site --delete
   crm_attribute --node sles-sp4-angi-vm1 --name hana_abc_sync_state --lifetime reboot --delete
   crm_attribute --node sles-sp4-angi-vm1 --name master-rsc_SAPHana_ABC_HDB00 --lifetime reboot --delete
   crm_attribute --node sles-sp4-angi-vm2 --name lpa_abc_lpt --delete
   crm_attribute --node sles-sp4-angi-vm2 --name hana_abc_op_mode --delete
   crm_attribute --node sles-sp4-angi-vm2 --name hana_abc_vhost --delete
   crm_attribute --node sles-sp4-angi-vm2 --name hana_abc_site --delete
   crm_attribute --node sles-sp4-angi-vm2 --name hana_abc_srmode --delete
   crm_attribute --node sles-sp4-angi-vm2 --name hana_abc_remoteHost --delete
   crm_attribute --node sles-sp4-angi-vm2 --name hana_abc_sync_state --lifetime reboot --delete
   crm_attribute --node sles-sp4-angi-vm2 --name master-rsc_SAPHana_ABC_HDB00 --lifetime reboot --delete
   ```
7. On the primary instance, remove the `SAPHanaSR` package, then check the cluster with `crm status`:

   ```bash
   cs_wait_for_idle -s 3 >/dev/null
   crm cluster run "rpm -e --nodeps 'SAPHanaSR'"
   ```
8. On the primary instance, remove the `SAPHanaSR-doc` package:

   ```bash
   zypper remove SAPHanaSR-doc
   ```
9. On the secondary instance, remove the `SAPHanaSR-doc` package.

### 3. Add resource configurations to the cluster

1. From either instance, install the `SAPHanaSR-angi` resource package:

   ```bash
   cs_wait_for_idle -s 3 >/dev/null
   crm cluster run "zypper --non-interactive in -l -f -y 'SAPHanaSR-angi'"
   crm cluster run "rpm -q 'SAPHanaSR-angi' --queryformat %{NAME}"
   hash -r
   ```
2. On the primary instance, add the HA/DR provider hook configuration.
   Adapted (not in the official docs): the `echo` lines append to `${SUDOERS_FILE}` instead of the source's `/etc/sudoers.d/20-saphana`; use the same file as in Remove step 2:

   ```bash
   SUDOERS_FILE=/etc/sudoers.d/SAPHanaSR
   su - abcadm -c "/usr/bin/SAPHanaSR-manageProvider --sid=ABC --reconfigure --add /usr/share/SAPHanaSR-angi/samples/global.ini_susHanaSR"
   su - abcadm -c "/usr/bin/SAPHanaSR-manageProvider --sid=ABC --reconfigure --add /usr/share/SAPHanaSR-angi/samples/global.ini_susTkOver"
   su - abcadm -c "/usr/bin/SAPHanaSR-manageProvider --sid=ABC --reconfigure --add /usr/share/SAPHanaSR-angi/samples/global.ini_susChkSrv"
   su - abcadm -c "hdbnsutil -reloadHADRProviders"
   grep -A2 "^\[ha_dr_provider_" /hana/shared/ABC/global/hdb/custom/config/global.ini
   su - abcadm -c "/usr/bin/SAPHanaSR-manageProvider --sid=ABC --show --provider=SAPHanaSR"
   su - abcadm -c "/usr/bin/SAPHanaSR-manageProvider --sid=ABC --show --provider=suschksrv"
   echo "abcadm ALL=(ALL) NOPASSWD: /usr/bin/SAPHanaSR-hookHelper --sid=ABC *" >> "${SUDOERS_FILE}"
   echo "abcadm ALL=(ALL) NOPASSWD: /usr/sbin/crm_attribute -n hana_abc_*" >> "${SUDOERS_FILE}"
   sudo -l -U abcadm | grep -e crm_attribute -e SAPHanaSR-hookHelper
   ```
3. On the secondary instance, repeat step 2.
4. From either instance, add the `SAPHanaTopology` resource agent configuration:

   ```bash
   cs_wait_for_idle -s 3 >/dev/null
   echo "
   #
   primitive rsc_SAPHanaTop_ABC_HDB00 ocf:suse:SAPHanaTopology op start interval=0 timeout=600 op stop interval=0 timeout=600 op monitor interval=50 timeout=600 params SID=ABC InstanceNumber=00
   #
   clone cln_SAPHanaTopology_ABC_HDB00 rsc_SAPHanaTop_ABC_HDB00 meta clone-node-max=1 interleave=true
   #
   " | crm configure load update -
   crm configure show cln_SAPHanaTopology_ABC_HDB00
   ```
5. From either instance, add `SAPHanaCon` as an unmanaged cluster resource:

   ```bash
   cs_wait_for_idle -s 3 >/dev/null
   echo "
   #
   primitive rsc_SAPHanaCon_ABC_HDB00 ocf:suse:SAPHanaController op start interval=0 timeout=3600 op stop interval=0 timeout=3600 op promote interval=0 timeout=900 op demote interval=0 timeout=320 op monitor interval=60 role=Promoted timeout=700 op monitor interval=61 role=Unpromoted timeout=700 params SID=ABC InstanceNumber=00 PREFER_SITE_TAKEOVER=true DUPLICATE_PRIMARY_TIMEOUT=7200 AUTOMATED_REGISTER=true meta maintenance=true
   #
   clone mst_SAPHanaCon_ABC_HDB00 rsc_SAPHanaCon_ABC_HDB00 meta clone-node-max=1 promotable=true interleave=true maintenance=true
   #
   order ord_SAPHanaTop_first Optional: cln_SAPHanaTopology_ABC_HDB00 mst_SAPHanaCon_ABC_HDB00
   #
   colocation col_SAPHanaCon_ip_ABC_HDB00 2000: g-primary:Started mst_SAPHanaCon_ABC_HDB00:Promoted
   #
   " | crm configure load update -
   crm configure show mst_SAPHanaCon_ABC_HDB00
   ```
6. From either instance, add the HANA file system cluster resource:

   Adapted (not in the official docs): the source's parameter `InstansceNumber=00` is misspelled; the resource agent's parameter is `InstanceNumber`.

   ```bash
   cs_wait_for_idle -s 3 >/dev/null
   echo "
   #
   primitive rsc_SAPHanaFil_ABC_HDB00 ocf:suse:SAPHanaFilesystem op start interval=0 timeout=10 op stop interval=0 timeout=20 on-fail=fence op monitor interval=120 timeout=120 params SID=ABC InstanceNumber=00
   #
   clone cln_SAPHanaFil_ABC_HDB00 rsc_SAPHanaFil_ABC_HDB00 meta clone-node-max=1 interleave=true
   #
   " | crm configure load update -
   crm configure show cln_SAPHanaFil_ABC_HDB00
   ```
7. From either instance, remove the HA cluster from maintenance mode:

   ```bash
   cs_wait_for_idle -s 3 >/dev/null
   crm resource refresh cln_SAPHanaTopology_ABC_HDB00
   cs_wait_for_idle -s 3 >/dev/null
   crm resource maintenance cln_SAPHanaTopology_ABC_HDB00 off
   cs_wait_for_idle -s 3 >/dev/null
   crm resource refresh mst_SAPHanaCon_ABC_HDB00
   cs_wait_for_idle -s 3 >/dev/null
   crm resource maintenance mst_SAPHanaCon_ABC_HDB00 off
   cs_wait_for_idle -s 3 >/dev/null
   crm resource refresh cln_SAPHanaFil_ABC_HDB00
   cs_wait_for_idle -s 3 >/dev/null
   crm resource maintenance cln_SAPHanaFil_ABC_HDB00 off
   cs_wait_for_idle -s 3 >/dev/null
   echo "property cib-bootstrap-options: stop-orphan-resources=true" | crm configure load update -
   ```
8. Check the status of your HA cluster:

   ```bash
   cs_wait_for_idle -s 3 >/dev/null
   crm_mon -1r --include=failcounts,fencing-pending;echo;SAPHanaSR-showAttr;cs_clusterstate -i|grep -v "#"
   ```

### 4. Verify the HANA cluster attributes

From either instance, view the HANA cluster attributes:

```bash
SAPHanaSR-showAttr
```

## Notes

- Source: https://docs.cloud.google.com/sap/docs/upgrade-suse-scale-up-to-angi (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Omitted: the source block that adds the HANA file system resource ends with the `clone cln_SAPHanaFil_ABC_HDB00 ...` definition after `crm configure show cln_SAPHanaFil_ABC_HDB00`, outside the `echo`; it is not a shell command (it looks like the output of that `show` command, but the source does not say so).
- The `SAPHanaSR-angi` resource agent is a SUSE product: for assistance with it, contact SUSE. If you purchased a PAYG license from Compute Engine for a SLES for SAP image, Cloud Customer Care can help you reach out to SUSE ("How is support offered for Pay-As-You-Go (PAYG) SLES licenses on Compute Engine?", `https://docs.cloud.google.com/compute/docs/images/premium/sles-faq#how_is_support_offered_for_pay-as-you-go_payg_sles_licenses_on`); for Google Cloud support see `https://docs.cloud.google.com/sap/docs/getting-support`. Applies to SLES for SAP 15 SP4 or later scale-up HA clusters only (the source describes a scale-up cluster; scale-out is not covered).
- Corrected from the official docs: the `SAPHanaFilesystem` primitive in the source writes `InstansceNumber=00`; the other primitives of the page and the `ocf_suse_SAPHanaFilesystem(7)` man page (https://github.com/SUSE/SAPHanaSR/blob/main/man/ocf_suse_SAPHanaFilesystem.7) use `InstanceNumber`, so the fence uses `InstanceNumber=00`. The source's example uses `12915` in the `/run/SAPHanaSR-upgrade-to-angi-demo.12915.*` file names and a timestamped backup directory; these come from a sample run and differ on your system.
- This procedure removes and re-creates cluster resources, puts resources in maintenance mode, deletes packages and edits the sudoers file (`/etc/sudoers.d/SAPHanaSR` or `/etc/sudoers.d/20-saphana`) as root on a production SAP HANA cluster. Test it in a non-production cluster first and keep the backups the demo script creates. Do not change the order of the steps. Source inconsistency: the source edits `/etc/sudoers.d/20-saphana`, while the Google Cloud SLES HA guide creates `/etc/sudoers.d/SAPHanaSR` for the SLES hook entries (RHEL uses `/etc/sudoers.d/20-saphana`). No primary source settles which file your cluster uses, so the fences use a `SUDOERS_FILE` variable (Adapted); check `ls /etc/sudoers.d` first. The source also shows example outputs after most steps (package info, `ls`, `crm status`, final `crm_mon` and `SAPHanaSR-showAttr` listings); they are omitted. The source's `crm status` checks after Add steps 4-6 are omitted too: the checks after step 5 (`SAPHanaCon` unmanaged) and step 6 (`SAPHanaFil` started) are not reproduced; run `crm status` after each of steps 4-6 to confirm.

## Related

- [hana-fast-restart-config.md](./hana-fast-restart-config.md)
- [hana-operations-admin.md](./hana-operations-admin.md)
