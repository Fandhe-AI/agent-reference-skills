---
source: https://docs.cloud.google.com/sdk/gcloud/reference/netapp/volumes/update
---

# gcloud netapp volumes update

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud netapp volumes update

Adapted (not in the official docs): in this help text, the `--clear-labels` examples in the flag descriptions add the arguments that the SYNOPSIS requires and the target project (`VOLUME_ID --location=LOCATION --project=PROJECT_ID`); the `update` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud netapp volumes update - update a Cloud NetApp Volume

SYNOPSIS
    gcloud netapp volumes update (VOLUME : --location=LOCATION) [--async]
        [--backup-config=[backup-policies=BACKUP-POLICIES],
          [backup-vault=BACKUP-VAULT],
          [enable-scheduled-backups=ENABLE-SCHEDULED-BACKUPS]]
        [--block-devices=[host-groups=HOST-GROUPS],
          [name=NAME],[os-type=OS-TYPE],[size-gib=SIZE-GIB]]
        [--cache-parameters=[cache-config=CACHE-CONFIG],
          [enable-global-file-lock=ENABLE-GLOBAL-FILE-LOCK],
          [peer-cluster-name=PEER-CLUSTER-NAME],
          [peer-ip-addresses=PEER-IP-ADDRESSES],
          [peer-svm-name=PEER-SVM-NAME],[peer-volume-name=PEER-VOLUME-NAME]]
        [--cache-pre-populate=[exclude-path-list=EXCLUDE-PATH-LIST],
          [path-list=PATH-LIST],[recursion=RECURSION]] [--capacity=CAPACITY]
        [--description=DESCRIPTION] [--enable-kerberos=ENABLE_KERBEROS]
        [--export-policy=[access-type=ACCESS-TYPE],
          [allowed-clients=ALLOWED-CLIENTS],[anon-uid=ANON-UID],
          [has-root-access=HAS-ROOT-ACCESS],
          [kerberos-5-read-only=KERBEROS-5-READ-ONLY],
          [kerberos-5-read-write=KERBEROS-5-READ-WRITE],
          [kerberos-5i-read-only=KERBEROS-5I-READ-ONLY],
          [kerberos-5i-read-write=KERBEROS-5I-READ-WRITE],
          [kerberos-5p-read-only=KERBEROS-5P-READ-ONLY],
          [kerberos-5p-read-write=KERBEROS-5P-READ-WRITE],
          [nfsv3=NFSV3],[nfsv4=NFSV4],[squash-mode=SQUASH-MODE]]
        [--protocols=PROTOCOL,[PROTOCOL,...]]
        [--restricted-actions=RESTRICTED_ACTION,[...]]
        [--security-style=SECURITY_STYLE; default="SECURITY_STYLE_UNSPECIFIED"]
        [--share-name=SHARE_NAME]
        [--smb-settings=SMB_SETTING,[SMB_SETTING,...]]
        [--snap-reserve=SNAP_RESERVE]
        [--snapshot-daily=[hour=HOUR],
          [minute=MINUTE],[snapshots-to-keep=SNAPSHOTS-TO-KEEP]]
        [--snapshot-directory=SNAPSHOT_DIRECTORY; default="true"]
        [--snapshot-hourly=[minute=MINUTE],
          [snapshots-to-keep=SNAPSHOTS-TO-KEEP]]
        [--snapshot-monthly=[day=DAY],
          [hour=HOUR],[minute=MINUTE],[snapshots-to-keep=SNAPSHOTS-TO-KEEP]]
        [--snapshot-weekly=[day=DAY],
          [hour=HOUR],[minute=MINUTE],[snapshots-to-keep=SNAPSHOTS-TO-KEEP]]
        [--source-snapshot=SOURCE_SNAPSHOT] [--storage-pool=STORAGE_POOL]
        [--throughput-mibps=THROUGHPUT_MIBPS]
        [--tiering-policy=[tier-action=ENABLED|PAUSED,...]]
        [--unix-permissions=UNIX_PERMISSIONS] [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]]
        [--source-backup=SOURCE_BACKUP : --backup_vault=BACKUP_VAULT]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a Cloud NetApp Volume and its specified parameters

EXAMPLES
    The following command updates a Volume named NAME and its specified
    parameters

        $ gcloud netapp volumes update NAME --location=us-central1 \
          --capacity=4096 --description="new description" \
          --enable-kerberos=false --storage-pool=sp3 \
          --unix-permissions=0777 \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Volume resource - The Volume to update. The arguments in this group can be
     used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument volume on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       VOLUME
          ID of the volume or fully qualified identifier for the volume.

          To set the volume attribute:
          + provide the argument volume on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the volume.

          To set the location attribute:
          + provide the argument volume on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property netapp/location.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --backup-config=[backup-policies=BACKUP-POLICIES],[backup-vault=BACKUP-VAULT],[enable-scheduled-backups=ENABLE-SCHEDULED-BACKUPS]
        Backup Config contains backup related config on a volume.

            Backup Config will have the following format:
            `--backup-config=backup-policies=BACKUP_POLICIES,backup-vault=BACKUP_VAULT_NAME,enable-scheduled-backups=ENABLE_SCHEDULED_BACKUPS`

        backup-policies is a pound-separated (#) list of backup policy names,
        backup-vault can include a single backup-vault resource name, and
        enable-scheduled-backups is a Boolean value indicating whether or not
        scheduled backups are enabled on the volume.

     --block-devices=[host-groups=HOST-GROUPS],[name=NAME],[os-type=OS-TYPE],[size-gib=SIZE-GIB]
        A block device to be created with the volume.

        This flag can be repeated to specify multiple block devices.

        The following keys are available:
         name
            A user-defined name for the block device.
         host-groups
            A comma-separated list of host groups that can mount the block
            volume.
         os-type
            The OS type of the volume. Allowed values are OS_TYPE_UNSPECIFIED,
            LINUX, WINDOWS.
         size-gib
            The size of the block device in GiB. Note that this value is
            ignored during volume creation and is system-managed.

     --cache-parameters=[cache-config=CACHE-CONFIG],[enable-global-file-lock=ENABLE-GLOBAL-FILE-LOCK],[peer-cluster-name=PEER-CLUSTER-NAME],[peer-ip-addresses=PEER-IP-ADDRESSES],[peer-svm-name=PEER-SVM-NAME],[peer-volume-name=PEER-VOLUME-NAME]
        Cache Parameters contains cache parameters of a volume.

            Cache Parameters will have the following format:
            `--cache-parameters=peer-volume-name=PEER_VOLUME_NAME,peer-cluster-name=PEER_CLUSTER_NAME,peer-svm-name=PEER_SVM_NAME,peer-ip-addresses=[PEER-IP-ADDRESS1#PEER-IP-ADDRESS2#...],enable-global-file-lock=ENABLE_GLOBAL_FILE_LOCK,cache-config=CACHE_CONFIG`

            *peer-volume-name*::: Name of the user's local source volume
            *peer-cluster-name*::: Name of the user's local source cluster
            *peer-svm-name*::: Name of the user's local source vserver svm
            *peer-ip-addresses*::: Hashtag-separated(#) list of IP addresses
            *enable-global-file-lock*::: If true, enable global file lock
            *cache-config*::: Cache-config as a hashtag-separated(#) list of key-value pairs

     --cache-pre-populate=[exclude-path-list=EXCLUDE-PATH-LIST],[path-list=PATH-LIST],[recursion=RECURSION]
        Cache Pre-populate contains cache pre-populate parameters of a volume.

        Cache Pre-populate will have the following format:
        --cache-pre-populate=path-list=PATH_LIST1#PATH_LIST2,exclude-path-list=EXCLUDE_PATH_LIST1#EXCLUDE_PATH_LIST2,recursion=RECURSION

         path-list
            Hashtag-separated(#) list of paths to be pre-populated
         exclude-path-list
            Hashtag-separated(#) list of paths to be excluded from
            pre-population
         recursion
            Boolean value indicating pre-populate recursion.

     --capacity=CAPACITY
        The desired capacity of the Volume in GiB or TiB units.If no capacity
        unit is specified, GiB is assumed.

     --description=DESCRIPTION
        A description of the Cloud NetApp Volume

     --enable-kerberos=ENABLE_KERBEROS
        Boolean flag indicating whether Volume is a kerberos Volume or not

     --export-policy=[access-type=ACCESS-TYPE],[allowed-clients=ALLOWED-CLIENTS],[anon-uid=ANON-UID],[has-root-access=HAS-ROOT-ACCESS],[kerberos-5-read-only=KERBEROS-5-READ-ONLY],[kerberos-5-read-write=KERBEROS-5-READ-WRITE],[kerberos-5i-read-only=KERBEROS-5I-READ-ONLY],[kerberos-5i-read-write=KERBEROS-5I-READ-WRITE],[kerberos-5p-read-only=KERBEROS-5P-READ-ONLY],[kerberos-5p-read-write=KERBEROS-5P-READ-WRITE],[nfsv3=NFSV3],[nfsv4=NFSV4],[squash-mode=SQUASH-MODE]
        Export Policy of a Cloud NetApp Files Volume. This will be a field
        similar to network in which export policy fields can be specified as
        such:
        --export-policy=allowed-clients=ALLOWED_CLIENTS_IP_ADDRESSES,has-root-access=HAS_ROOT_ACCESS_BOOL,access-type=ACCESS_TYPE,nfsv3=NFSV3,nfsv4=NFSV4,kerberos-5-read-only=KERBEROS_5_READ_ONLY,kerberos-5-read-write=KERBEROS_5_READ_WRITE,kerberos-5i-read-only=KERBEROS_5I_READ_ONLY,kerberos-5i-read-write=KERBEROS_5I_READ_WRITE,kerberos-5p-read-only=KERBEROS_5P_READ_ONLY,kerberos-5p-read-write=KERBEROS_5P_READ_WRITE,squash-mode=SQUASH_MODE,anon-uid=ANON_UID

     --protocols=PROTOCOL,[PROTOCOL,...]
        Type of File System protocols for the Cloud NetApp Volume. Valid
        component values are: NFSV3, NFSV4, SMB, ISCSI.

     --restricted-actions=RESTRICTED_ACTION,[...]
        Actions to be restricted for a volume. Valid restricted action options
        are: 'DELETE'.

     --security-style=SECURITY_STYLE; default="SECURITY_STYLE_UNSPECIFIED"
        The security style of the Volume. This can either be UNIX or NTFS.

        SECURITY_STYLE must be one of:

         ntfs
            NTFS security style for Volume.
         unix
            UNIX security style for Volume

     --share-name=SHARE_NAME
        Share name of the Mount path clients will use.

     --smb-settings=SMB_SETTING,[SMB_SETTING,...]
        List of settings specific to SMB protocol for a Cloud NetApp Files
        Volume. Valid component values are: ENCRYPT_DATA, BROWSABLE,
        CHANGE_NOTIFY, NON_BROWSABLE, OPLOCKS, SHOW_SNAPSHOT,
        SHOW_PREVIOUS_VERSIONS, ACCESS_BASED_ENUMERATION,
        CONTINUOUSLY_AVAILABLE.

     --snap-reserve=SNAP_RESERVE
        (DEPRECATED) The percentage of volume storage reserved for snapshot
        storage. The default value for this is 0 percent

        The snap-reserve option is deprecated

     --snapshot-daily=[hour=HOUR],[minute=MINUTE],[snapshots-to-keep=SNAPSHOTS-TO-KEEP]
        Make a snapshot every day e.g. at 06:00, 05:20, 23:50

     --snapshot-directory=SNAPSHOT_DIRECTORY; default="true"
        Snapshot Directory if enabled (true) makes the Volume contain a
        read-only .snapshot directory which provides access to each of the
        volume's snapshots

     --snapshot-hourly=[minute=MINUTE],[snapshots-to-keep=SNAPSHOTS-TO-KEEP]
        Make a snapshot every hour e.g. at 04:00, 05:20, 06:00

     --snapshot-monthly=[day=DAY],[hour=HOUR],[minute=MINUTE],[snapshots-to-keep=SNAPSHOTS-TO-KEEP]
        Make a snapshot once a month e.g. at 2nd 04:00, 7th 05:20, 24th 23:50

     --snapshot-weekly=[day=DAY],[hour=HOUR],[minute=MINUTE],[snapshots-to-keep=SNAPSHOTS-TO-KEEP]
        Make a snapshot every week e.g. at Monday 04:00, Wednesday 05:20,
        Sunday 23:50

     Snapshot resource - The source Snapshot to create the Volume from. This
     represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --source-snapshot on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the location attribute:
      * provide the argument --source-snapshot on the command line with a
        fully specified name;
      * set the property netapp/location.

     To set the volume attribute:
      * provide the argument --source-snapshot on the command line with a
        fully specified name.

     --source-snapshot=SOURCE_SNAPSHOT
        ID of the snapshot or fully qualified identifier for the snapshot.

        To set the snapshot attribute:
        * provide the argument --source-snapshot on the command line.

     Storage pool resource - The Storage Pool to associate with Volume. This
     represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --storage-pool on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the location attribute:
      * provide the argument --storage-pool on the command line with a fully
        specified name;
      * provide the argument --location on the command line;
      * set the property netapp/location.

     --storage-pool=STORAGE_POOL
        ID of the storage_pool or fully qualified identifier for the
        storage_pool.

        To set the storage_pool attribute:
        * provide the argument --storage-pool on the command line.

     --throughput-mibps=THROUGHPUT_MIBPS
        The desired throughput of the volume in MiB/s.

     --tiering-policy=[tier-action=ENABLED|PAUSED,...]
        Tiering Policy contains auto tiering policy on a volume.

            Tiering Policy will have the following format:
            `--tiering-policy=tier-action=TIER_ACTION,cooling-threshold-days=COOLING_THRESHOLD_DAYS`

            tier-action is an enum, supported values are ENABLED or PAUSED,
        cooling-threshold-days is an integer represents time in days to mark
        the volume's data block as cold and make it eligible for tiering, can
        be range from 7-183. Default is 31.

     --unix-permissions=UNIX_PERMISSIONS
        Unix permissions the mount point will be created with. Unix permissions
        are only applicable with NFS protocol only

     --update-labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to update. If a label exists, its value
        is modified. Otherwise, a new label is created.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     At most one of these can be specified:

       --clear-labels
          Remove all labels. If --update-labels is also specified then
          --clear-labels is applied first.

          For example, to remove all labels:

              $ gcloud netapp volumes update VOLUME_ID --location=LOCATION --project=PROJECT_ID --clear-labels

          To remove all existing labels and create two new labels, foo and baz:

              $ gcloud netapp volumes update VOLUME_ID --location=LOCATION --project=PROJECT_ID --clear-labels \
                --update-labels foo=bar,baz=qux

       --remove-labels=[KEY,...]
          List of label keys to remove. If a label does not exist it is
          silently ignored. If --update-labels is also specified then
          --update-labels is applied first.

     Backup resource - The source Backup to create the Volume from. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --source-backup on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the location attribute:
      * provide the argument --source-backup on the command line with a fully
        specified name;
      * set the property netapp/location.

     --source-backup=SOURCE_BACKUP
        ID of the backup or fully qualified identifier for the backup.

        To set the backup attribute:
        * provide the argument --source-backup on the command line.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --backup_vault=BACKUP_VAULT
        The Backup Vault of the backup.

        To set the backup_vault attribute:
        * provide the argument --source-backup on the command line with a
          fully specified name;
        * provide the argument --backup_vault on the command line;
        * provide the argument --backup-vault on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha netapp volumes update

        $ gcloud beta netapp volumes update
```

### gcloud beta netapp volumes update

```text
NAME
    gcloud beta netapp volumes update - update a Cloud NetApp Volume

SYNOPSIS
    gcloud beta netapp volumes update (VOLUME : --location=LOCATION) [--async]
        [--backup-config=[backup-policies=BACKUP-POLICIES],
          [backup-vault=BACKUP-VAULT],
          [enable-scheduled-backups=ENABLE-SCHEDULED-BACKUPS]]
        [--block-devices=[host-groups=HOST-GROUPS],
          [name=NAME],[os-type=OS-TYPE],[size-gib=SIZE-GIB]]
        [--cache-parameters=[cache-config=CACHE-CONFIG],
          [enable-global-file-lock=ENABLE-GLOBAL-FILE-LOCK],
          [peer-cluster-name=PEER-CLUSTER-NAME],
          [peer-ip-addresses=PEER-IP-ADDRESSES],
          [peer-svm-name=PEER-SVM-NAME],[peer-volume-name=PEER-VOLUME-NAME]]
        [--cache-pre-populate=[exclude-path-list=EXCLUDE-PATH-LIST],
          [path-list=PATH-LIST],[recursion=RECURSION]] [--capacity=CAPACITY]
        [--description=DESCRIPTION] [--enable-kerberos=ENABLE_KERBEROS]
        [--export-policy=[access-type=ACCESS-TYPE],
          [allowed-clients=ALLOWED-CLIENTS],[anon-uid=ANON-UID],
          [has-root-access=HAS-ROOT-ACCESS],
          [kerberos-5-read-only=KERBEROS-5-READ-ONLY],
          [kerberos-5-read-write=KERBEROS-5-READ-WRITE],
          [kerberos-5i-read-only=KERBEROS-5I-READ-ONLY],
          [kerberos-5i-read-write=KERBEROS-5I-READ-WRITE],
          [kerberos-5p-read-only=KERBEROS-5P-READ-ONLY],
          [kerberos-5p-read-write=KERBEROS-5P-READ-WRITE],
          [nfsv3=NFSV3],[nfsv4=NFSV4],[squash-mode=SQUASH-MODE]]
        [--protocols=PROTOCOL,[PROTOCOL,...]]
        [--restricted-actions=RESTRICTED_ACTION,[...]]
        [--security-style=SECURITY_STYLE; default="SECURITY_STYLE_UNSPECIFIED"]
        [--share-name=SHARE_NAME]
        [--smb-settings=SMB_SETTING,[SMB_SETTING,...]]
        [--snap-reserve=SNAP_RESERVE]
        [--snapshot-daily=[hour=HOUR],
          [minute=MINUTE],[snapshots-to-keep=SNAPSHOTS-TO-KEEP]]
        [--snapshot-directory=SNAPSHOT_DIRECTORY; default="true"]
        [--snapshot-hourly=[minute=MINUTE],
          [snapshots-to-keep=SNAPSHOTS-TO-KEEP]]
        [--snapshot-monthly=[day=DAY],
          [hour=HOUR],[minute=MINUTE],[snapshots-to-keep=SNAPSHOTS-TO-KEEP]]
        [--snapshot-weekly=[day=DAY],
          [hour=HOUR],[minute=MINUTE],[snapshots-to-keep=SNAPSHOTS-TO-KEEP]]
        [--source-snapshot=SOURCE_SNAPSHOT] [--storage-pool=STORAGE_POOL]
        [--throughput-mibps=THROUGHPUT_MIBPS]
        [--tiering-policy=[tier-action=ENABLED|PAUSED,...]]
        [--unix-permissions=UNIX_PERMISSIONS] [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]]
        [--source-backup=SOURCE_BACKUP : --backup_vault=BACKUP_VAULT]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha netapp volumes update

```text
NAME
    gcloud alpha netapp volumes update - update a Cloud NetApp Volume

SYNOPSIS
    gcloud alpha netapp volumes update (VOLUME : --location=LOCATION) [--async]
        [--block-devices=[host-groups=HOST-GROUPS],
          [name=NAME],[os-type=OS-TYPE],[size-gib=SIZE-GIB]]
        [--cache-parameters=[cache-config=CACHE-CONFIG],
          [enable-global-file-lock=ENABLE-GLOBAL-FILE-LOCK],
          [peer-cluster-name=PEER-CLUSTER-NAME],
          [peer-ip-addresses=PEER-IP-ADDRESSES],
          [peer-svm-name=PEER-SVM-NAME],[peer-volume-name=PEER-VOLUME-NAME]]
        [--cache-pre-populate=[exclude-path-list=EXCLUDE-PATH-LIST],
          [path-list=PATH-LIST],[recursion=RECURSION]] [--capacity=CAPACITY]
        [--description=DESCRIPTION] [--enable-kerberos=ENABLE_KERBEROS]
        [--export-policy=[access-type=ACCESS-TYPE],
          [allowed-clients=ALLOWED-CLIENTS],[anon-uid=ANON-UID],
          [has-root-access=HAS-ROOT-ACCESS],
          [kerberos-5-read-only=KERBEROS-5-READ-ONLY],
          [kerberos-5-read-write=KERBEROS-5-READ-WRITE],
          [kerberos-5i-read-only=KERBEROS-5I-READ-ONLY],
          [kerberos-5i-read-write=KERBEROS-5I-READ-WRITE],
          [kerberos-5p-read-only=KERBEROS-5P-READ-ONLY],
          [kerberos-5p-read-write=KERBEROS-5P-READ-WRITE],
          [nfsv3=NFSV3],[nfsv4=NFSV4],[squash-mode=SQUASH-MODE]]
        [--protocols=PROTOCOL,[PROTOCOL,...]]
        [--restricted-actions=RESTRICTED_ACTION,[...]]
        [--security-style=SECURITY_STYLE; default="SECURITY_STYLE_UNSPECIFIED"]
        [--share-name=SHARE_NAME]
        [--smb-settings=SMB_SETTING,[SMB_SETTING,...]]
        [--snap-reserve=SNAP_RESERVE]
        [--snapshot-daily=[hour=HOUR],
          [minute=MINUTE],[snapshots-to-keep=SNAPSHOTS-TO-KEEP]]
        [--snapshot-directory=SNAPSHOT_DIRECTORY; default="true"]
        [--snapshot-hourly=[minute=MINUTE],
          [snapshots-to-keep=SNAPSHOTS-TO-KEEP]]
        [--snapshot-monthly=[day=DAY],
          [hour=HOUR],[minute=MINUTE],[snapshots-to-keep=SNAPSHOTS-TO-KEEP]]
        [--snapshot-weekly=[day=DAY],
          [hour=HOUR],[minute=MINUTE],[snapshots-to-keep=SNAPSHOTS-TO-KEEP]]
        [--source-snapshot=SOURCE_SNAPSHOT] [--storage-pool=STORAGE_POOL]
        [--throughput-mibps=THROUGHPUT_MIBPS]
        [--tiering-policy=[tier-action=ENABLED|PAUSED,...]]
        [--unix-permissions=UNIX_PERMISSIONS] [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud netapp volumes update` | `VOLUME` | POSITIONAL ARGUMENTS | ID of the volume or fully qualified identifier for the volume. |
| `gcloud netapp volumes update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the volume. |
| `gcloud netapp volumes update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud netapp volumes update` | `--backup-config=[backup-policies=BACKUP-POLICIES],[backup-vault=BACKUP-VAULT],[enable-scheduled-backups=ENABLE-SCHEDULED-BACKUPS]` | FLAGS | Backup Config contains backup related config on a volume. |
| `gcloud netapp volumes update` | `--block-devices=[host-groups=HOST-GROUPS],[name=NAME],[os-type=OS-TYPE],[size-gib=SIZE-GIB]` | FLAGS | A block device to be created with the volume. |
| `gcloud netapp volumes update` | `--cache-parameters=[cache-config=CACHE-CONFIG],[enable-global-file-lock=ENABLE-GLOBAL-FILE-LOCK],[peer-cluster-name=PEER-CLUSTER-NAME],[peer-ip-addresses=PEER-IP-ADDRESSES],[peer-svm-name=PEER-SVM-NAME],[peer-volume-name=PEER-VOLUME-NAME]` | FLAGS | Cache Parameters contains cache parameters of a volume. |
| `gcloud netapp volumes update` | `--cache-pre-populate=[exclude-path-list=EXCLUDE-PATH-LIST],[path-list=PATH-LIST],[recursion=RECURSION]` | FLAGS | Cache Pre-populate contains cache pre-populate parameters of a volume. |
| `gcloud netapp volumes update` | `--capacity=CAPACITY` | FLAGS | The desired capacity of the Volume in GiB or TiB units.If no capacity unit is specified, GiB is assumed. |
| `gcloud netapp volumes update` | `--description=DESCRIPTION` | FLAGS | A description of the Cloud NetApp Volume |
| `gcloud netapp volumes update` | `--enable-kerberos=ENABLE_KERBEROS` | FLAGS | Boolean flag indicating whether Volume is a kerberos Volume or not |
| `gcloud netapp volumes update` | `--export-policy=[access-type=ACCESS-TYPE],[allowed-clients=ALLOWED-CLIENTS],[anon-uid=ANON-UID],[has-root-access=HAS-ROOT-ACCESS],[kerberos-5-read-only=KERBEROS-5-READ-ONLY],[kerberos-5-read-write=KERBEROS-5-READ-WRITE],[kerberos-5i-read-only=KERBEROS-5I-READ-ONLY],[kerberos-5i-read-write=KERBEROS-5I-READ-WRITE],[kerberos-5p-read-only=KERBEROS-5P-READ-ONLY],[kerberos-5p-read-write=KERBEROS-5P-READ-WRITE],[nfsv3=NFSV3],[nfsv4=NFSV4],[squash-mode=SQUASH-MODE]` | FLAGS | Export Policy of a Cloud NetApp Files Volume. |
| `gcloud netapp volumes update` | `--protocols=PROTOCOL,[PROTOCOL,...]` | FLAGS | Type of File System protocols for the Cloud NetApp Volume. |
| `gcloud netapp volumes update` | `--restricted-actions=RESTRICTED_ACTION,[...]` | FLAGS | Actions to be restricted for a volume. |
| `gcloud netapp volumes update` | `--security-style=SECURITY_STYLE` | FLAGS | The security style of the Volume. Default: "SECURITY\_STYLE\_UNSPECIFIED". |
| `gcloud netapp volumes update` | `--share-name=SHARE_NAME` | FLAGS | Share name of the Mount path clients will use. |
| `gcloud netapp volumes update` | `--smb-settings=SMB_SETTING,[SMB_SETTING,...]` | FLAGS | List of settings specific to SMB protocol for a Cloud NetApp Files Volume. |
| `gcloud netapp volumes update` | `--snap-reserve=SNAP_RESERVE` | FLAGS | (DEPRECATED) The percentage of volume storage reserved for snapshot storage. |
| `gcloud netapp volumes update` | `--snapshot-daily=[hour=HOUR],[minute=MINUTE],[snapshots-to-keep=SNAPSHOTS-TO-KEEP]` | FLAGS | Make a snapshot every day e.g. at 06:00, 05:20, 23:50 |
| `gcloud netapp volumes update` | `--snapshot-directory=SNAPSHOT_DIRECTORY` | FLAGS | Snapshot Directory if enabled (true) makes the Volume contain a read-only .snapshot directory which provides access to each of the volume's snapshots. Default: "true". |
| `gcloud netapp volumes update` | `--snapshot-hourly=[minute=MINUTE],[snapshots-to-keep=SNAPSHOTS-TO-KEEP]` | FLAGS | Make a snapshot every hour e.g. at 04:00, 05:20, 06:00 |
| `gcloud netapp volumes update` | `--snapshot-monthly=[day=DAY],[hour=HOUR],[minute=MINUTE],[snapshots-to-keep=SNAPSHOTS-TO-KEEP]` | FLAGS | Make a snapshot once a month e.g. at 2nd 04:00, 7th 05:20, 24th 23:50 |
| `gcloud netapp volumes update` | `--snapshot-weekly=[day=DAY],[hour=HOUR],[minute=MINUTE],[snapshots-to-keep=SNAPSHOTS-TO-KEEP]` | FLAGS | Make a snapshot every week e.g. at Monday 04:00, Wednesday 05:20, Sunday 23:50 |
| `gcloud netapp volumes update` | `--source-snapshot=SOURCE_SNAPSHOT` | FLAGS | ID of the snapshot or fully qualified identifier for the snapshot. |
| `gcloud netapp volumes update` | `--storage-pool=STORAGE_POOL` | FLAGS | ID of the storage\_pool or fully qualified identifier for the storage\_pool. |
| `gcloud netapp volumes update` | `--throughput-mibps=THROUGHPUT_MIBPS` | FLAGS | The desired throughput of the volume in MiB/s. |
| `gcloud netapp volumes update` | `--tiering-policy=[tier-action=ENABLED\|PAUSED,...]` | FLAGS | Tiering Policy contains auto tiering policy on a volume. |
| `gcloud netapp volumes update` | `--unix-permissions=UNIX_PERMISSIONS` | FLAGS | Unix permissions the mount point will be created with. |
| `gcloud netapp volumes update` | `--update-labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to update. |
| `gcloud netapp volumes update` | `--clear-labels` | FLAGS | Remove all labels. |
| `gcloud netapp volumes update` | `--remove-labels=[KEY,...]` | FLAGS | List of label keys to remove. |
| `gcloud netapp volumes update` | `--source-backup=SOURCE_BACKUP` | FLAGS | ID of the backup or fully qualified identifier for the backup. |
| `gcloud netapp volumes update` | `--backup_vault=BACKUP_VAULT` | FLAGS | The Backup Vault of the backup. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (labels examples in flag descriptions): the `--clear-labels` examples in the flag descriptions of `gcloud netapp volumes update` (added: `VOLUME_ID --location=LOCATION --project=PROJECT_ID`) give only the command and the labels flags, without the resource and the arguments that the SYNOPSIS requires (they are the common labels help of gcloud); the examples here add them as the SYNOPSIS placeholders, plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property. Replace them with your values.
- Deprecated (quoted from the 593.0.0 help; the migration target is the one the help names): `gcloud netapp volumes update --snap-reserve`: "The snap-reserve option is deprecated".
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/netapp/volumes/update (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
