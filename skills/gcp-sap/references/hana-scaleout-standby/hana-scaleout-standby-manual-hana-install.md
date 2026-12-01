---
source: https://docs.cloud.google.com/sap/docs/sap-hana-scaleout-with-standby-nodes-manual-config-sles
---

# SAP HANA scale-out with standby hosts on SLES (manual): install SAP HANA and configure host auto-failover

Install SAP HANA with the SAP HANA database lifecycle manager (HDBLCM) using `gceStorageClient` as the storage provider, add the worker and standby hosts, check autostart, enable fencing, set the secondary and tertiary master nodes, and finish with the post-deployment tasks. The `hana_install.cfg` parameter `storage_cfg=/hana/shared/gceStorageClient` directs HDBLCM to bypass the standard storage checks and rely on `gceStorageClient` for the mounting profiles during failover.

## Signature / Usage

### Install the master node

On the compute instance of the master node (the name without a suffix; in the source's example `hana-scaleout-w-failover`), create the deployment directory and the silent configuration file `hana_install.cfg`. The `number` value must equal the `sap_hana_instance_number` you deployed with Terraform: the source's infrastructure example sets `sap_hana_instance_number = 11`, but this file's example shows `number=00` (and its sample output uses `HS4_HDB00_...`); use your own instance number in `number`, in the `hdbsql -i` option below and when reading the sample output.

```bash
sudo mkdir -p /root/.deploy
```

```bash
sudo tee /root/.deploy/hana_install.cfg > /dev/null << 'EOF'
[General]
components=client,server
[Server]
sid=HS4
number=00
userid=900
groupid=79
apply_system_size_dependent_parameters=off
autostart=y
# Connects the core SAP HANA kernel parameters to the Google Storage Client hooks
storage_cfg=/hana/shared/gceStorageClient
EOF
```

Download the SAP HANA installation media and extract it in a directory. In that directory start the installation with the configuration file:

```bash
sudo ./hdblcm --configfile=/root/.deploy/hana_install.cfg
```

### Add the worker and standby nodes

On the master node create `add_hosts.cfg` with the host names and roles (`worker` or `standby`) in the `[AddHosts]` section and the `storage_cfg` parameter. Replace `WORKER1_HOSTNAME`, `WORKER2_HOSTNAME` and `STANDBY1_HOSTNAME` with the names of the compute instances of the worker and standby nodes:

```bash
sudo tee /root/.deploy/add_hosts.cfg > /dev/null << 'EOF'
[AddHosts]
# Register all target worker and standby hosts simultaneously
addhosts=WORKER1_HOSTNAME:role=worker,WORKER2_HOSTNAME:role=worker,STANDBY1_HOSTNAME:role=standby
storage_cfg=/hana/shared/gceStorageClient
listen_interface=global
root_user=root
EOF
```

Go to the HDBLCM directory (replace `SID`) and run it with the file. Follow the prompts, which include entering the storage partition ID of each node defined in the `global.ini` file:

```bash
cd /hana/shared/SID/hdblcm
```

```bash
sudo ./hdblcm --action=add_hosts --configfile=/root/.deploy/add_hosts.cfg
```

### Verify that autostart is active

Verify that `autostart` is enabled in the SAP HANA instance profile; the output must include `Autostart=1`:

```bash
grep "Autostart" /hana/shared/SID/profile/*
```

The source's sample output lists one `.../HS4_HDB00_<host>:Autostart=1` line per host (master, `w1` to `w4`).

### Enable fencing

On the master node switch to `SID_LCadm`. `cdcoc` navigates to `/usr/sap/SID/SYS/global/hdb/custom/config`, which contains `global.ini`. Enable fencing in the `global.ini` file:

```bash
sudo su - SID_LCadm
cdcoc
sed -i -e 's/partition_\*_\*__fencing = disabled/partition_*_*__fencing = enabled/g' global.ini
```

Verify the result:

```bash
cat global.ini | grep fencing
```

```ini
partition_*_*__fencing = enabled
```

### Configure the secondary and tertiary master nodes

Configuring the secondary and tertiary master nodes lets SAP HANA determine which active node is promoted as the new master node on a failover. As `SID_LCadm` on the master node:

```bash
sudo su - SID_LCadm
```

Create `update_landscape.sql` with the names and roles of all nodes; in the example the first worker node and the first standby node are the secondary and tertiary master nodes:

```bash
cat << 'EOF' > update_landscape.sql
CALL SYS.UPDATE_LANDSCAPE_CONFIGURATION('deploy','{
  "HOSTS": {
    "WORKER1_HOSTNAME": {
      "INDEXSERVER_CONFIG_ROLE": "WORKER",
      "NAMESERVER_CONFIG_ROLE": "MASTER 2"
    },
    "STANDBY1_HOSTNAME": {
      "INDEXSERVER_CONFIG_ROLE": "STANDBY",
      "NAMESERVER_CONFIG_ROLE": "MASTER 3"
    }
  }
}');
EOF
```

Run the file (replace `SYSTEM_PASSWORD` with the password of the `SYSTEM` user; `INSTANCE_NUMBER` is the instance number):

```bash
hdbsql -i INSTANCE_NUMBER -d SYSTEMDB -u SYSTEM -p 'SYSTEM_PASSWORD' -I update_landscape.sql
```

Verify that the **NameServer Config Role** shows `master 2` and `master 3` on separate nodes (conventionally the first worker node and the first standby node):

```bash
cdpy; python landscapeHostConfiguration.py
```

In the source's sample output the host ending in `w1` has Config Role `master 2`, the host ending in `w4` (the standby, Config Partition `0`) has `master 3`, and `overall host status: ok`.

Then stop and start the SAP HANA database to reflect the changes.

### After the installation

- Connect: the instructions set up no external IP address, so connect only through a bastion instance by SSH, or through SAP HANA Studio on a Windows Server compute instance reached by a remote desktop client (install SAP HANA Studio there and access the database).
- Enable the SAP HANA Fast Restart option and run the failover test (separate pages of this category), and verify transaction `ST06` (**Cloud Provider** `Google Cloud Platform`, **Enhanced Monitoring Access** `TRUE`, **Enhanced Monitoring Details** `ACTIVE`).
- Post-deployment tasks: change the temporary passwords of the SAP HANA system administrator and database superuser; update the SAP HANA software with the latest patches; if on a VirtIO network interface set the TCP parameter `/proc/sys/net/ipv4/tcp_limit_output_bytes` to `1048576`; install additional components such as Application Function Libraries (AFL) or Smart Data Access (SDA); when upgrading an existing system, load the data with standard backup and restore or SAP HANA system replication; configure and back up the new database (SAP HANA operations guide, "Backup and recovery").

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-hana-scaleout-with-standby-nodes-manual-config-sles (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source inconsistency: the example `hana_install.cfg` uses `sid=HS4` and `number=00` while the infrastructure example sets `sap_hana_instance_number = 11`; the files are kept as the source writes them, and the text above says the two values must match.
- `hdbsql ... -p 'SYSTEM_PASSWORD'` puts the SYSTEM password on the command line and in the shell history; use a placeholder only and avoid leaving it in history. HDBLCM runs as root.
- Fencing, `hdblcm --action=add_hosts`, `sudo tee` into `/root/.deploy`, SQL changes to the landscape configuration and stopping and starting SAP HANA change a production SAP system; test in a non-production system first.
- The Terraform guide's `su - SID_LCadm` and `HDB stop` commands appear on the failover test page.
- SAP HANA Studio and HDBLCM documentation belong to SAP; Workload Manager evaluations and SAP observability (the source's next steps, https://docs.cloud.google.com/workload-manager/docs/about-evaluations and https://docs.cloud.google.com/workload-manager/docs/observe/sap/overview) belong to the gcp-devops skill.

## Related

- [hana-scaleout-standby-manual-storage-manager.md](./hana-scaleout-standby-manual-storage-manager.md)
- [hana-scaleout-standby-fast-restart.md](./hana-scaleout-standby-fast-restart.md)
- [hana-scaleout-standby-failover-test.md](./hana-scaleout-standby-failover-test.md)
