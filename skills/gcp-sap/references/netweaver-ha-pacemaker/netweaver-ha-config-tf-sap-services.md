---
source: https://docs.cloud.google.com/sap/docs/netweaver-ha-config-sles-tf
---

# SAP NetWeaver HA cluster: configure the SAP services and profiles

After installing ASCS and ERS, confirm the `sapstartsrv` service entries (systemV or systemd integration), stop the SAP services so Pacemaker can manage them, edit the ASCS and ERS profiles for the cluster, and add the `SID_LCadm` user to the `haclient` group (SLES; on RHEL this is part of the cluster connector setup).

## Signature / Usage

### Confirm the SAP service entries

On both servers, confirm `/usr/sap/sapservices` contains entries for both the ASCS and ERS services, using the `systemV` or `systemd` integration. Add missing entries with the `sapstartsrv` command using the `pf=PROFILE_OF_THE_SAP_INSTANCE` and `-reg` options.

systemV integration, example entries (both SLES and RHEL):

```text
# LD_LIBRARY_PATH=/usr/sap/hostctrl/exe:$LD_LIBRARY_PATH; export LD_LIBRARY_PATH
/usr/sap/hostctrl/exe/sapstartsrv \
pf=/usr/sap/SID/SYS/profile/SID_ERSERS_INSTANCE_NUMBER_ERS_VIRTUAL_HOST_NAME \
-D -u SID_LCadm
/usr/sap/hostctrl/exe/sapstartsrv \
pf=/usr/sap/SID/SYS/profile/SID_ASCSASCS_INSTANCE_NUMBER_ASCS_VIRTUAL_HOST_NAME \
-D -u SID_LCadm
```

systemd integration (both SLES and RHEL): verify `/usr/sap/sapservices` contains entries like these:

```text
systemctl --no-ask-password start SAPSID_ASCS_INSTANCE_NUMBER # sapstartsrv pf=/usr/sap/SID/SYS/profile/SID_ASCSASCS_INSTANCE_NUMBER_SID_LCascs
systemctl --no-ask-password start SAPSID_ERS_INSTANCE_NUMBER # sapstartsrv pf=/usr/sap/SID/SYS/profile/SID_ERSERS_INSTANCE_NUMBER_SID_LCers
```

Then disable the systemd integration on the ASCS and ERS instances. Caution from the source: disabling the systemd integration also stops the SAP instances.

```console
# systemctl disable SAPSID_ASCS_INSTANCE_NUMBER.service
# systemctl stop SAPSID_ASCS_INSTANCE_NUMBER.service
# systemctl disable SAPSID_ERS_INSTANCE_NUMBER.service
# systemctl stop SAPSID_ERS_INSTANCE_NUMBER.service
```

Verify the integration is disabled:

```console
# systemctl list-unit-files | grep sap
```

In the output, `SAPSID_ASCS_INSTANCE_NUMBER.service` and `SAPSID_ERS_INSTANCE_NUMBER.service` shown as `disabled` mean the integration is disabled (services such as `saphostagent` and `saptune` are enabled; `sapinit.service` is `generated`).

### Stop the SAP services

1. On the secondary server, stop the ERS service:

   ```console
   # su - SID_LCadm -c "sapcontrol -nr ERS_INSTANCE_NUMBER -function Stop"
   # su - SID_LCadm -c "sapcontrol -nr ERS_INSTANCE_NUMBER -function StopService"
   ```

2. On each server, validate that all services are stopped:

   ```console
   # su - SID_LCadm -c "sapcontrol -nr ASCS_INSTANCE_NUMBER -function GetSystemInstanceList"
   # su - SID_LCadm -c "sapcontrol -nr ERS_INSTANCE_NUMBER -function GetSystemInstanceList"
   ```

   Expected output:

   ```text
   GetSystemInstanceList
   FAIL: NIECONN_REFUSED (Connection refused), NiRawConnect failed in plugin_fopen()
   ```

### SLES: enable `sapping` and `sappong` (Simple Mount only)

If you are not using a Simple Mount setup, skip this section. Because Pacemaker manages start and stop, `sapstartsrv` must not start automatically at boot. During boot `sapping` runs before `sapinit` and hides the `sapservices` files; after `sapinit` completes, `sappong` unhides them. Enable the `systemd` services:

```console
# systemctl enable sapping sappong
# systemctl status sapping sappong
```

### RHEL: disable automatic service restart in SAP (systemV only)

Important from the source: this section is required ONLY for systemV. Because the cluster software manages the restart of SAP services during failover, disable automatic restart in the SAP software. On both nodes, edit `/usr/sap/sapservices` and add a comment character `#` at the beginning of the `sapstartsrv` command for both the ASCS and ERS components. Example:

```text
#!/bin/sh

 #LD_LIBRARY_PATH=/usr/sap/SID/ASCSASCS_INSTANCE_NUMBER/exe:$LD_LIBRARY_PATH; export LD_LIBRARY_PATH; /usr/sap/SID/ASCSASCS_INSTANCE_NUMBER/exe/sapstartsrv pf=/usr/sap/SID/SYS/profile/SID_ASCSASCS_INSTANCE_NUMBER_ASCS_VIRTUAL_HOST_NAME -D -u SID_LCadm
 #LD_LIBRARY_PATH=/usr/sap/SID/ERSERS_INSTANCE_NUMBER/exe:$LD_LIBRARY_PATH; export LD_LIBRARY_PATH; /usr/sap/SID/ERSERS_INSTANCE_NUMBER/exe/sapstartsrv pf=/usr/sap/SID/SYS/profile/SID_ERSERS_INSTANCE_NUMBER_ERS_VIRTUAL_HOST_NAME -D -u SID_LCadm
 
```

### Edit the ASCS and ERS profiles

1. On either server, switch to the profile directory with either command:

   ```console
   # cd /usr/sap/SID/SYS/profile
   ```

   ```console
   # cd /sapmnt/SID/profile
   ```

2. Find the profile file names by listing the directory or use the formats `SID_ASCSASCS_INSTANCE_NUMBER_ASCS_VIRTUAL_HOST_NAME` and `SID_ERSERS_INSTANCE_NUMBER_ERS_VIRTUAL_HOST_NAME`.

3. SLES only: enable the package `sap-suse-cluster-connector` by adding these lines to both the ASCS and ERS instance profiles:

   ```text
   #---
   # SUSE HA library
   #---
   service/halib = $(DIR_CT_RUN)/saphascriptco.so
   service/halib_cluster_connector = /usr/bin/sap_suse_cluster_connector
   ```

4. If you are using ENSA1, enable the keepalive function by setting this in the ASCS profile (SAP Note 1410736 - TCP/IP: setting keepalive interval, https://launchpad.support.sap.com/#/notes/1410736):

   ```text
   enque/encni/set_so_keepalive = true
   ```

5. If necessary, edit the profiles to change the startup behavior of the Enqueue Server and the Enqueue Replication Server. In the "Start SAP enqueue server" section of the ASCS profile, if you see `Restart_Program_NN`, change "Restart" to "Start"; do the same in the "Start enqueue replication server" (ENSA1) or "Start enqueue replicator" (ENSA2) section of the ERS profile.

   ENSA1, ASCS profile:

   ```text
   Start_Program_01 = local $(_EN) pf=$(_PF)
   ```

   ENSA1, ERS profile:

   ```text
   Start_Program_00 = local $(_ER) pf=$(_PFL) NR=$(SCSID)
   ```

   ENSA2, ASCS profile:

   ```text
   Start_Program_01 = local $(_ENQ) pf=$(_PF)
   ```

   ENSA2, ERS profile:

   ```text
   Start_Program_00 = local $(_ENQR) pf=$(_PF) ...
   ```

### SLES: add the `SID_LCadm` user to the `haclient` group

Installing `sap-suse-cluster-connector` created an `haclient` user group. To let the `SID_LCadm` user work with the cluster, on both servers run:

```console
# usermod -aG haclient SID_LCadm
```

## Notes

- Stopping instances and disabling the systemd integration change running SAP services. These run against a production SAP system if one exists; test them in a non-production cluster first.
- SAP Notes for the systemd integration: 3139184 - Linux: `systemd` integration for `sapstartsrv` and SAP Host Agent (https://me.sap.com/notes/3139184); 3115048 - `sapstartsrv` with native Linux `systemd` support (https://me.sap.com/notes/3115048). SLES: see the SUSE document "Disabling `systemd` services of the ASCS and the ERS SAP instances" (https://documentation.suse.com/sbp/sap-15/html/SAP-S4HA10-setupguide-sle15/index.html#id-disabling-systemd-services-of-the-ascs-and-the-ers-sap-instance).
- RHEL systemV: the example above shows the source's `sapservices` line format (`#` before each `LD_LIBRARY_PATH=...; /usr/sap/.../sapstartsrv ...` line), which differs from the systemV entries earlier on this page (separate `/usr/sap/hostctrl/exe/sapstartsrv \` lines). Put the `#` at the start of whatever `sapstartsrv` lines your `/usr/sap/sapservices` contains for ASCS and ERS.
- The literal `...` at the end of the ENSA2 ERS profile line `Start_Program_00 = local $(_ENQR) pf=$(_PF) ...` is in the source. It stands for the remaining arguments of the existing profile line, which are kept as they are; do not type `...` into the profile.
- Placeholders such as `SID_ASCSASCS_INSTANCE_NUMBER_ASCS_VIRTUAL_HOST_NAME` combine the SID, `ASCS`, the instance number and the virtual host name; the source's concrete example is the profile `PR1_ERS10_pr1-ers-vip` (see the lock test in the validation page).
- SLES uses `sap-suse-cluster-connector` (profile lines above) and `sapping` / `sappong` (Simple Mount only); RHEL uses the Red Hat cluster connector (constraints page) and disables automatic restart in `/usr/sap/sapservices` (systemV only).
- Source inconsistency: in the RHEL guide's cluster connector step the profiles are said to be in the `/sapmnt/SID/profiles` directory, while the profile directory used elsewhere in the same guide is `/sapmnt/SID/profile`.
- The `# ` prefixes are the source's root shell prompts.
- Not collected: the Deployment Manager based guides https://docs.cloud.google.com/sap/docs/netweaver-ha-config-sles and https://docs.cloud.google.com/sap/docs/netweaver-ha-config-rhel; the shared-storage (NFS / Filestore) setup steps are only there.
- Source: https://docs.cloud.google.com/sap/docs/netweaver-ha-config-sles-tf (SLES, retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sap/docs/netweaver-ha-config-rhel-tf (RHEL, retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [netweaver-ha-config-tf-install-ascs-ers.md](./netweaver-ha-config-tf-install-ascs-ers.md)
- [netweaver-ha-config-tf-cluster-resources.md](./netweaver-ha-config-tf-cluster-resources.md)
