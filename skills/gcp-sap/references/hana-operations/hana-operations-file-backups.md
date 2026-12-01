---
source: https://docs.cloud.google.com/sap/docs/sap-hana-operations-guide
---

# SAP HANA operations: file system based backups and Cloud Storage scripts

How to create file system based backups for SAP HANA systems deployed with the Terraform deployment guide: the backup `global.ini` settings, notes for scale-out deployments, the Python client for Cloud Storage, and an example backup creation and restoration with SAP HANA Studio.

## Signature / Usage

### How file system based backups work

Systems deployed with the deployment guide have Persistent Disk or Hyperdisk volumes used as an NFS-mounted backup destination. Backups are first stored on these local disks and you then copy them to Cloud Storage for long-term storage, either manually or scheduled in a `crontab`. With the Backint feature of Google Cloud's Agent for SAP you back up to and recover from a Cloud Storage bucket directly, so no persistent disk storage for backups is needed. To start or schedule data backups use SAP HANA Studio, SQL commands or the DBA Cockpit. Log backups are written automatically unless disabled.

### Configuring SAP HANA `global.ini`

With the deployment guide, `global.ini` is customized with database backups in `/hanabackup/data/` and automatic log archival files in `/hanabackup/log/`:

```text
[persistence]
basepath_datavolumes = /hana/data
basepath_logvolumes = /hana/log
basepath_databackup = /hanabackup/data
basepath_logbackup = /hanabackup/log

[system_information]
usage = production
```

To customize `global.ini` for the Backint feature, see "Configure SAP HANA for the Backint feature" (`https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/configure-backint-backup-recovery#configure_sap_hana_for_the_backint_feature`).

### Notes for scale-out deployments

In scale-out, the HA solution with live migration and automatic restart works as in a single-host setup, except that `/hana/shared` is NFS-mounted to all worker hosts and mastered in the HANA master: there is a brief period of inaccessibility of the NFS volume during a master host's live migration or auto restart, after which operation resumes automatically. `/hanabackup` must be available on all hosts during backup and recovery: after a failure verify that it is mounted on all hosts and remount any that are not. When copying the backup set to another volume or Cloud Storage, run the copy on the master host for better I/O performance and lower network usage. To simplify backup and recovery you can use Cloud Storage FUSE to mount the bucket on each host. Scale-out performance depends on data distribution (SAP Note 2081591 - FAQ: SAP HANA Table Distribution, `https://launchpad.support.sap.com/#/notes/0002081591`).

### Gcloud Python

Gcloud Python is an idiomatic Python client for Google Cloud services; this guide uses it for backup and restore to and from Cloud Storage. If you followed the deployment guide the libraries are already on the Compute Engine instances. If not, as root on SLES run:

```bash
zypper in python-pip python-devel gcc
pip install packaging
pip install appdirs
pip install --upgrade google-cloud-storage
```

List the objects (available backups) in your bucket (replace `<bucket_name>` with your bucket name):

```bash
python 2>/dev/null - <<EOF
from google.cloud import storage
storage_client = storage.Client()
bucket = storage_client.get_bucket("<bucket_name>")
blobs = bucket.list_blobs()
for fileblob in blobs:
     print(fileblob.name)
EOF
```

### Example backup creation (SAP HANA Studio)

1. In the SAP HANA Backup Editor, select **Open Backup Wizard**, select **File** as the destination type, specify the backup destination `/hanabackup/data/SID` (replace `SID` with the system ID) and the backup prefix, click **Next**, then **Finish** to start the backup. Wait for the status window to show `Finished`.
2. Sign in to your SAP HANA system and verify that the backups are available at the expected locations in the file system.
3. Push or synchronize the backup files from `/hanabackup` to Cloud Storage. The sample script pushes data from `/hanabackup/data` and `/hanabackup/log` to the bucket in the form `NODE_NAME/DATA` or `LOG/YYYY/MM/DD/HH/BACKUP_FILE_NAME`, so you can identify files by the time they were copied. Run it at your OS bash prompt:

Adapted (not in the official docs): the log loop selects files by the `log_backup` file name prefix instead of `COMPLETE_DATA_BACKUP` so that log backups are actually uploaded, the object key keeps each file's path relative to the backup directory (so same-named files in different subdirectories do not collide), an object that already exists with the same MD5 hash as the local file is skipped (so a rerun in the same hour continues) while one with a different or missing MD5 hash stops the script, `if_generation_match=0` makes the upload fail instead of overwriting an object created meanwhile, and the `2>/dev/null` stderr redirect is removed so failures stay visible.

```bash
python - <<EOF
import base64
import hashlib
import os
import socket
from datetime import datetime
from google.cloud import storage
storage_client = storage.Client()
today = datetime.today()
current_hour = today.strftime('%Y/%m/%d/%H')
hostname = socket.gethostname()
bucket = storage_client.get_bucket("hanabackup")
def upload(backup_file, backupfilename):
  existing = bucket.get_blob(backup_file)
  if existing is not None:
    digest = hashlib.md5()
    with open(backupfilename, 'rb') as f:
      for chunk in iter(lambda: f.read(1 << 20), b''):
        digest.update(chunk)
    if existing.md5_hash and existing.md5_hash == base64.b64encode(digest.digest()).decode():
      return
    raise SystemExit('object exists with different content: ' + backup_file)
  bucket.blob(backup_file).upload_from_filename(filename=backupfilename, if_generation_match=0)
for subdir, dirs, files in os.walk('/hanabackup/data/H2D/'):
  for file in files:
      backupfilename = os.path.join(subdir, file)
      if 'COMPLETE_DATA_BACKUP' in backupfilename:
            rel_path = os.path.relpath(backupfilename, '/hanabackup/data/H2D/')
            backup_file = hostname + '/data/' + current_hour + '/' + rel_path
            upload(backup_file, backupfilename)
for subdir, dirs, files in os.walk('/hanabackup/log/H2D/'):
  for file in files:
      backupfilename = os.path.join(subdir, file)
      if file.startswith('log_backup'):
          rel_path = os.path.relpath(backupfilename, '/hanabackup/log/H2D/')
          backup_file = hostname + '/log/' + current_hour + '/' + rel_path
          upload(backup_file, backupfilename)
EOF
```

4. Use either the Gcloud Python libraries or the Google Cloud console to list the backup data.

### Example restoration of backup

1. If the backup files are not in `/hanabackup` but are in Cloud Storage, download them from your OS bash prompt. Replace `HOSTNAME` with the host name that uploaded the backup and `YYYY/MM/DD/HH` with the copy time of the backup set (the same path elements the push script wrote):

Adapted (not in the official docs): the download is restricted to one explicit host and copy-time prefix, the data or log destination is taken from the `data` / `log` path element of the object key, the relative path below that prefix is restored (subdirectories are created; an absolute path, or a path that resolves outside `/hanabackup/<data|log>/H2D` after `..` and symbolic links, stops the script), and the script stops instead of overwriting an existing local file.

```bash
python - <<EOF
import os
from google.cloud import storage
storage_client = storage.Client()
bucket = storage_client.get_bucket("hanabackup")
host = "HOSTNAME"
backup_hour = "YYYY/MM/DD/HH"
for kind in ('data', 'log'):
  prefix = host + '/' + kind + '/' + backup_hour + '/'
  for fileblob in bucket.list_blobs(prefix=prefix):
      rel_path = fileblob.name[len(prefix):]
      if not rel_path or rel_path.endswith('/'):
          continue
      root = os.path.realpath(os.path.join('/hanabackup', kind, 'H2D'))
      target = os.path.realpath(os.path.join(root, rel_path))
      if os.path.isabs(rel_path) or os.path.commonpath([root, target]) != root:
          raise SystemExit('refusing object outside the restore directory: ' + fileblob.name)
      if os.path.exists(target):
          raise SystemExit('refusing to overwrite existing file: ' + target)
      os.makedirs(os.path.dirname(target), exist_ok=True)
      blob = bucket.blob(fileblob.name)
      blob.chunk_size=1<<30
      blob.download_to_filename(target)
EOF
```

2. In SAP HANA Studio click **Backup and Recovery** > **Recover System**, click **Next**, specify the location of your backups in the local file system and click **Add**, click **Next**, select **Recover without the backup catalog**, click **Next**, select **File** as the destination type and specify the location of the backup files and the correct prefix (`COMPLETE_DATA_BACKUP` if you followed the example backup creation), click **Next** twice, then **Finish** to start the recovery.
3. When recovery completes, resume normal operations and remove backup files from the `/hanabackup/data/SID/*` directories.

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-hana-operations-guide (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Backing up directly to Cloud Storage buckets by using Cloud Storage FUSE is not supported. If you want to use Cloud Storage FUSE, you can mount your Cloud Storage volumes to `/hanabackup_gcs` and create a script to schedule the movement of your backups from `/hanabackup` to `/hanabackup_gcs`; this would replace the push operations of the example.
- The sample scripts hard-code the SID `H2D` and the bucket name `hanabackup`; adapt the paths, bucket name and prefix to your system. The source matches files containing `COMPLETE_DATA_BACKUP` in both the data and the log loops.
- Corrected from the official docs: the source's log upload loop matches `COMPLETE_DATA_BACKUP`, which log backup files do not contain, so no log backup would be uploaded. The page selects files whose name starts with `log_backup` (the usual SAP HANA file-based log backup naming, not stated in the source); verify the file names in `/hanabackup/log/` on your system.
- Adapted from the official docs: the source push script discards stderr (`2>/dev/null`), which hides authentication or upload failures; the redirect is removed so errors and the exit status are visible (when scheduled in a `crontab`, cron mails the output or redirect it to a log file). The source's list script and its `2>/dev/null` are unchanged.
- Corrected from the official docs: the source restore script lists the whole bucket, keeps only the last path element of every key and picks the `log` directory when the file name contains `log`, so same-named files from other hosts or copy times overwrite each other and a data file could be misrouted. The page limits the download to one host and copy-time prefix, decides data or log from the key's `data` / `log` element (the one the push script writes), and refuses to overwrite an existing file.
- The example upload and restore scripts write to a Cloud Storage bucket and to the SAP HANA backup directories of a production system: test them in a non-production system first. The instance's service account needs write (upload) and read (download) access to the bucket.
- The source also shows screenshots of the SAP HANA Studio wizards; they are omitted. The Python code in the source is indented and not language-tagged; it is shown as `bash` because it runs through a shell heredoc.
- Cloud Storage and Cloud Storage FUSE belong to `gcp-storage`; the Python client library belongs to `gcp-client-libraries`.
- Adapted from the official docs: the source's push script stores every file under `<host>/<data|log>/<YYYY/MM/DD/HH>/<file name>`, dropping the subdirectory below `/hanabackup/<data|log>/H2D/`, so same-named backup files of different subdirectories (for example per tenant database) overwrite each other in the bucket. The scripts keep the relative path in the key and on restore, and the upload uses the Cloud Storage precondition `if_generation_match=0` (succeeds only if the object does not exist yet). An existing object is treated as already transferred and skipped only when its MD5 hash (`Blob.md5_hash`, base64-encoded) equals the MD5 of the local file; any other existing object (different content, or no MD5 hash such as a composite object) stops the script instead of mixing old and new backup files.

## Related

- [hana-operations-backup-recovery.md](./hana-operations-backup-recovery.md)
- [hana-operations-disk-settings.md](./hana-operations-disk-settings.md)
