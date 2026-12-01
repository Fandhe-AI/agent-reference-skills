---
source: https://docs.cloud.google.com/sap/docs/sap-hana-scaleup-ha-manual-config-sles
---

# Enable SAP HANA system replication

Enable system replication on the primary, copy the SAP HANA secure store on the file system (SSFS) data and key files from the primary to the secondary host, register the secondary with `hdbnsutil -sr_register` (`replicationMode=syncmem`, `operationMode=logreplay`), and validate. The file copy method is just one possible method.

## Signature / Usage

On RHEL the OS firewall service (firewalld) is active by default in the images provided by Google Cloud, so system replication between the two hosts is blocked until its ports are allowed. Before you enable system replication, allow the SAP HANA ports for your instance number on both hosts from the other host's address (SAP's [TCP/IP Ports of All SAP Products](https://help.sap.com/viewer/575a9f0e56f34c6e8138439eefc32b16/2.0/en-US/616a3c0b1cc748238de9c0341b15c63c.html)); the Pacemaker cluster page refers back to this step.

Adapted (not in the official docs): an example firewalld rich rule that allows one SAP HANA port range from one source range, run as root on both RHEL hosts; repeat it per source range and port range.

```console
# firewall-cmd --permanent --add-rich-rule='rule family="ipv4" source address="SOURCE_CIDR" port port="HANA_PORT_RANGE" protocol="tcp" accept'
# firewall-cmd --reload
```

On the primary host as `SID_LCadm`:

```console
> hdbnsutil -sr_enable --name=PRIMARY_HOST_NAME
```

### SLES

On the secondary host, as `SID_LCadm` stop SAP HANA, then as root archive the existing SSFS files and copy them from the primary:

```console
> HDB stop
```

```console
# cd /usr/sap/SID/SYS/global/security/rsecssfs/
# mv data/SSFS_SID.DAT data/SSFS_SID.DAT-ARC
# mv key/SSFS_SID.KEY key/SSFS_SID.KEY-ARC
```

Adapted (not in the official docs): the SLES source passes `-o StrictHostKeyChecking=no`, which accepts any host key while copying the secure store data and key; the option is removed, so check the primary host's key fingerprint through a trusted channel before you accept it on the first connection.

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

Update ownership and permissions:

```console
# chown SID_LCadm:sapsys /usr/sap/SID/SYS/global/security/rsecssfs/data/SSFS_SID.DAT
# chown SID_LCadm:sapsys /usr/sap/SID/SYS/global/security/rsecssfs/key/SSFS_SID.KEY
```

```console
# chmod 644 /usr/sap/SID/SYS/global/security/rsecssfs/data/SSFS_SID.DAT
# chmod 640 /usr/sap/SID/SYS/global/security/rsecssfs/key/SSFS_SID.KEY
```

As `SID_LCadm` register the secondary, then start SAP HANA:

```console
> hdbnsutil -sr_register --remoteHost=PRIMARY_HOST_NAME --remoteInstance=INST_NUM \
--replicationMode=syncmem --operationMode=logreplay --name=SECONDARY_HOST_NAME
```

```console
> HDB start
```

### RHEL

On the secondary host as `SID_LCadm`, stop SAP HANA:

```console
> HDB stop
```

On the primary host, using the same user account that you used to set up SSH between the host VMs, copy the key files to the secondary host (the commands also define an environment variable for your user account ID):

Adapted (not in the official docs): the source writes `/home/"${myid}"/rsecssfs`, but `~/rsecssfs` is in the user's home directory, which is `/root` when SSH is set up for root as in the SAP HANA setup page; `"${HOME}"/rsecssfs` is used instead, also as the `scp` source (the source copies `rsecssfs` from the current directory), and the local copy is removed only after `scp` succeeds; `${myid}` is quoted.

```console
$ sudo cp /usr/sap/SID/SYS/global/security/rsecssfs ~/rsecssfs -r
$ myid=$(whoami)
$ sudo chown "${myid}" -R "${HOME}"/rsecssfs
$ scp -r "${HOME}"/rsecssfs "$(whoami)"@secondary-host-name:rsecssfs && rm -r "${HOME}"/rsecssfs
```

On the secondary host, as the same user, replace the existing key files with the files from the primary and limit access. Continue past `ls -l` only if it lists both copied files:

Adapted (not in the official docs): `"${HOME}"/rsecssfs` replaces `/home/"${myid}"/rsecssfs`, as above, and `ls -l` checks the copied files before the existing ones are removed.

```console
$ SAPSID=SID
$ ls -l "${HOME}"/rsecssfs/data/SSFS_"${SAPSID}".DAT "${HOME}"/rsecssfs/key/SSFS_"${SAPSID}".KEY
$ sudo rm /usr/sap/"${SAPSID}"/SYS/global/security/rsecssfs/data/SSFS_"${SAPSID}".DAT
$ sudo rm /usr/sap/"${SAPSID}"/SYS/global/security/rsecssfs/key/SSFS_"${SAPSID}".KEY
$ sudo cp "${HOME}"/rsecssfs/data/SSFS_"${SAPSID}".DAT \
  /usr/sap/"${SAPSID}"/SYS/global/security/rsecssfs/data/SSFS_"${SAPSID}".DAT
$ sudo cp "${HOME}"/rsecssfs/key/SSFS_"${SAPSID}".KEY \
  /usr/sap/"${SAPSID}"/SYS/global/security/rsecssfs/key/SSFS_"${SAPSID}".KEY
$ sudo chown "${SAPSID,,}"adm:sapsys \
  /usr/sap/"${SAPSID}"/SYS/global/security/rsecssfs/data/SSFS_"${SAPSID}".DAT
$ sudo chown "${SAPSID,,}"adm:sapsys \
  /usr/sap/"${SAPSID}"/SYS/global/security/rsecssfs/key/SSFS_"${SAPSID}".KEY
$ sudo chmod 644 \
  /usr/sap/"${SAPSID}"/SYS/global/security/rsecssfs/data/SSFS_"${SAPSID}".DAT
$ sudo chmod 640 \
  /usr/sap/"${SAPSID}"/SYS/global/security/rsecssfs/key/SSFS_"${SAPSID}".KEY
```

Clean up the files in your home directory, register the secondary as `SID_LCadm`, and start SAP HANA:

Adapted (not in the official docs): `"${HOME}"/rsecssfs`, as above.

```console
$ rm -r "${HOME}"/rsecssfs
```

```console
> hdbnsutil -sr_register --remoteHost=primary-host-name --remoteInstance=inst_num \
--replicationMode=syncmem --operationMode=logreplay --name=secondary-host-name
```

```console
> HDB start
```

### Validate system replication

On the primary host as `SID_LCadm`:

Adapted (not in the official docs): `$DIR_INSTANCE` is quoted (`"${DIR_INSTANCE}"`).

```console
$ python "${DIR_INSTANCE}"/exe/python_support/systemReplicationStatus.py
```

## Options / Props

| Indicator | Expected value |
| --- | --- |
| `Secondary Active Status` (for `xsengine`, `nameserver`, `indexserver`) | `YES` |
| `Replication Status` (same services) | `ACTIVE` |
| `overall system replication status` | `ACTIVE` |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-hana-scaleup-ha-manual-config-sles and https://docs.cloud.google.com/sap/docs/sap-hana-scaleup-ha-manual-config-rhel, retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0.
- Adapted from the official docs: the RHEL firewalld rich rule before `hdbnsutil -sr_enable`. It builds on the RHEL guide's step "In the RHEL images provided by Google Cloud, the OS firewall service is active by default. Configure the firewall service to allow high-availability traffic", which allows only the `high-availability` service, later, on the cluster page; without the SAP HANA ports, replication cannot reach `ACTIVE`. The VPC firewall rules of the deployment do not open the host firewall.
- Merged page: the SLES guide copies the files as root with `scp -o StrictHostKeyChecking=no`; the RHEL guide copies them with the SSH user account and `sudo`. The `hdbnsutil` options are the same on both.
- Adapted from the official docs: the SLES `scp -o StrictHostKeyChecking=no` skips SSH host-key confirmation for the primary host; the option is removed so the host key is verified.
- These commands stop SAP HANA, replace the secure store files and register replication on a SAP system; run them against a non-production pair first.
- Adapted from the official docs: the RHEL secure store copy uses `/home/"${myid}"/rsecssfs`, which does not exist for root (home `/root`), the account the SAP HANA setup page uses for SSH; the commands use `"${HOME}"/rsecssfs`, and the secondary checks the copied files with `ls -l` before removing its own.
- Adapted from the official docs: shell variables in the commands (`$DIR_INSTANCE` and others) are quoted.

## Related

- [hana-scaleup-ha-hana-setup.md](./hana-scaleup-ha-hana-setup.md)
- [hana-scaleup-ha-hadr-hooks.md](./hana-scaleup-ha-hadr-hooks.md)
- [hana-scaleup-ha-active-active.md](./hana-scaleup-ha-active-active.md)
- [hana-scaleup-ha-pacemaker-cluster-rhel.md](./hana-scaleup-ha-pacemaker-cluster-rhel.md)
