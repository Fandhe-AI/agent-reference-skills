---
source: https://docs.cloud.google.com/sap/docs/netweaver-ha-config-sles-tf
---

# SAP NetWeaver HA cluster: install ASCS and ERS

Covers only the requirements and recommendations specific to installing SAP NetWeaver ASCS and ERS on Google Cloud with the Terraform-deployed cluster. Before installing, take the cluster out of maintenance mode, define users, groups and permissions, and use cluster standby mode so that all cluster resources sit on one server while SWPM installs the other component. For complete installation instructions see the SAP NetWeaver documentation (https://help.sap.com/viewer/product/SAP_NETWEAVER/ALL/en-US).

## Signature / Usage

### Prepare for installation

1. Take the cluster out of maintenance mode.

   SLES:

   ```console
   # crm configure property maintenance-mode="false"
   ```

   RHEL:

   ```console
   # sudo pcs property set maintenance-mode="false"
   ```

2. On both servers as root, create the users and groups and set ownership, specifying user and group IDs appropriate for your environment. This block is for SLES without Simple Mount and for RHEL:

   ```console
   # groupadd -g GID_SAPINST sapinst
   # groupadd -g GID_SAPSYS sapsys
   # useradd -u UID_SIDADM SID_LCadm -g sapsys
   # usermod -a -G sapinst SID_LCadm
   # useradd -u UID_SAPADM sapadm -g sapinst

   # chown SID_LCadm:sapsys /usr/sap/SID/SYS
   # chown SID_LCadm:sapsys /sapmnt/SID -R
   # chown SID_LCadm:sapsys /usr/sap/trans -R
   # chown SID_LCadm:sapsys /usr/sap/SID/SYS -R
   # chown SID_LCadm:sapsys /usr/sap/SID -R
   ```

   SLES Simple Mount setup: run the following on both servers as root instead.

   ```console
   # groupadd -g GID_SAPINST sapinst
   # groupadd -g GID_SAPSYS sapsys
   # useradd -u UID_SIDADM SID_LCadm -g sapsys
   # usermod -a -G sapinst SID_LCadm
   # useradd -u UID_SAPADM sapadm -g sapinst

   # chown SID_LCadm:sapsys /usr/sap/SID
   # chown SID_LCadm:sapsys /sapmnt/SID -R
   # chown SID_LCadm:sapsys /usr/sap/trans -R
   # chown SID_LCadm:sapsys /usr/sap/SID -R
   # chown SID_LCadm:sapsys /usr/sap/SID/SYS
   ```

   The source's example numbering scheme: groups `sapinst` 1001, `sapsys` 1002, `dbhshm` 1003; users `en2adm` 2001, `sapadm` 2002, `dbhadm` 2003.

### Install the ASCS component

1. On the secondary server, put it in standby mode (this consolidates all cluster resources on the primary server).

   SLES:

   ```console
   # crm_standby -v on -N ${HOSTNAME};
   ```

   RHEL:

   ```console
   # pcs node standby
   ```

2. Confirm the secondary server is in standby mode with `# crm status` (SLES) or `# pcs status` (RHEL).

3. On the primary server as root, change to a temporary installation directory such as `/tmp` and install the ASCS instance with SAP Software Provisioning Manager (SWPM). To access the SWPM web interface you need the `root` password; if your IT policy does not allow the SAP administrator to have it, use `SAPINST_REMOTE_ACCESS_USER`. Start SWPM with `SAPINST_USE_HOSTNAME` set to the virtual hostname defined for the ASCS VIP address in `/etc/hosts`, and on the final SWPM confirmation page check that the virtual hostname is correct:

   ```bash
   cd /tmp; /mnt/nfs/install/SWPM/sapinst SAPINST_USE_HOSTNAME=pr1-scs-vip
   ```

4. After the configuration completes, take the secondary VM out of standby mode.

   SLES:

   ```console
   # crm_standby -v off -N ${HOSTNAME}; # On SECONDARY
   ```

   RHEL:

   ```console
   # pcs node unstandby
   ```

### Install the ERS component

Step 1: on the primary server as root or `SID_LCadm`, stop the ASCS service:

```console
# su - SID_LCadm -c "sapcontrol -nr ASCS_INSTANCE_NUMBER -function Stop"
# su - SID_LCadm -c "sapcontrol -nr ASCS_INSTANCE_NUMBER -function StopService"
```

2. On the primary server, put it in standby mode (this consolidates all cluster resources on the secondary server).

   SLES:

   ```console
   # crm_standby -v on -N ${HOSTNAME};
   ```

   RHEL:

   ```console
   # pcs node standby
   ```

3. Confirm the primary server is in standby mode with `crm status` (SLES) or `pcs status` (RHEL).

4. On the secondary server as root, change to a temporary directory such as `/tmp` and install the ERS instance with SWPM, using the same user and password to access SWPM as for ASCS. Use `SAPINST_USE_HOSTNAME` with the virtual hostname defined for the ERS VIP address in `/etc/hosts`, and check the virtual hostname on the final SWPM confirmation page:

   ```bash
   cd /tmp; /mnt/nfs/install/SWPM/sapinst SAPINST_USE_HOSTNAME=pr1-ers-vip
   ```

5. Take the primary VM out of standby to have both active.

   SLES:

   ```console
   # crm_standby -v off -N ${HOSTNAME};
   ```

   RHEL:

   ```console
   # pcs node unstandby
   ```

## Options / Props

| Placeholder | Meaning |
| --- | --- |
| `GID_SAPINST` | Linux group ID for the SAP provisioning tool. |
| `GID_SAPSYS` | Linux group ID for the SAPSYS user. |
| `UID_SIDADM` | Linux user ID for the administrator of the SAP system (SID). |
| `SID_LC` | System ID (SID); use lowercase for any letters. |
| `UID_SAPADM` | User ID for the SAP Host Agent. |
| `SID` | System ID (SID); use uppercase for any letters. |

## Notes

- Standby mode, `sapcontrol ... Stop` / `StopService` and SWPM installation change running cluster and SAP services. They run against a production SAP system if one exists; test them in a non-production cluster first.
- The source's example `crm status` / `pcs status` outputs after standby are omitted; they show the secondary node as standby with the cluster resources started on the primary node.
- The `# ` prefixes are the source's root shell prompts.
- Not collected: the Deployment Manager based guides https://docs.cloud.google.com/sap/docs/netweaver-ha-config-sles and https://docs.cloud.google.com/sap/docs/netweaver-ha-config-rhel; the shared-storage (NFS / Filestore) setup steps are only there.
- Source: https://docs.cloud.google.com/sap/docs/netweaver-ha-config-sles-tf (SLES, retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sap/docs/netweaver-ha-config-rhel-tf (RHEL, retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [netweaver-ha-config-tf-verify.md](./netweaver-ha-config-tf-verify.md)
- [netweaver-ha-config-tf-sap-services.md](./netweaver-ha-config-tf-sap-services.md)
