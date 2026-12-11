---
source: https://docs.cloud.google.com/sdk/gcloud/reference/netapp/volumes/create
---

# gcloud netapp volumes create

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud netapp volumes create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder, and adds `--location=LOCATION`, which the SYNOPSIS requires; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud netapp volumes create - create a Cloud NetApp Volume

SYNOPSIS
    gcloud netapp volumes create (VOLUME : --location=LOCATION)
        --capacity=CAPACITY --protocols=PROTOCOL,[PROTOCOL,...]
        --storage-pool=STORAGE_POOL [--async]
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
          [path-list=PATH-LIST],[recursion=RECURSION]]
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
        [--hybrid-replication-parameters=[cluster-location=CLUSTER-LOCATION],
          [description=DESCRIPTION],
          [hybrid-replication-type=HYBRID-REPLICATION-TYPE],[labels=LABELS],
          [large-volume-constituent-count=LARGE-VOLUME-CONSTITUENT-COUNT],
          [peer-cluster-name=PEER-CLUSTER-NAME],
          [peer-ip-addresses=PEER-IP-ADDRESSES],[peer-svm-name=PEER-SVM-NAME],
          [peer-volume-name=PEER-VOLUME-NAME],[replication=REPLICATION],
          [replication-schedule=REPLICATION-SCHEDULE]]
        [--labels=[KEY=VALUE,...]] [--large-capacity=LARGE_CAPACITY]
        [--large-capacity-config[=[constituent-count=CONSTITUENT-COUNT]]]
        [--multiple-endpoints=MULTIPLE_ENDPOINTS]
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
        [--source-snapshot=SOURCE_SNAPSHOT]
        [--throughput-mibps=THROUGHPUT_MIBPS]
        [--tiering-policy=[tier-action=ENABLED|PAUSED,...]]
        [--unix-permissions=UNIX_PERMISSIONS]
        [--source-backup=SOURCE_BACKUP : --backup_vault=BACKUP_VAULT]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a Cloud NetApp Volume

EXAMPLES
    The following command creates a NFS Volume named NAME asynchronously using
    the specified arguments

        $ gcloud netapp volumes create NAME --capacity=1024 \
          --protocols=nfsv3,nfsv4 --share-name=share1 --storage-pool=sp1 \
          --description="test description" --enable-kerberos=true \
          --unix-permissions=0755 --async \
          --project=PROJECT_ID \
          --location=LOCATION

    The following command creates a SMB Volume named NAME asynchronously using
    the specified arguments

        $ gcloud netapp volumes create NAME --capacity=1024 \
          --protocols=smb --share-name=share2 --storage-pool=sp2 \
          --description="test smb" --security-style=ntfs \
          --smb-settings=SHOW_SNAPSHOT,SHOW_PREVIOUS_VERSIONS,ACCESS_BASED_ENUMERATION --snap-reserve=0.1 --async \
          --project=PROJECT_ID \
          --location=LOCATION

POSITIONAL ARGUMENTS
     Volume resource - The Volume to create. The arguments in this group can be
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

REQUIRED FLAGS
     --capacity=CAPACITY
        The desired capacity of the Volume in GiB or TiB units.If no capacity
        unit is specified, GiB is assumed.

     --protocols=PROTOCOL,[PROTOCOL,...]
        Type of File System protocols for the Cloud NetApp Volume. Valid
        component values are: NFSV3, NFSV4, SMB, ISCSI.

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

     This must be specified.

       --storage-pool=STORAGE_POOL
          ID of the storage_pool or fully qualified identifier for the
          storage_pool.

          To set the storage_pool attribute:
          + provide the argument --storage-pool on the command line.

OPTIONAL FLAGS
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

     --description=DESCRIPTION
        A description of the Cloud NetApp Volume

     --enable-kerberos=ENABLE_KERBEROS
        Boolean flag indicating whether Volume is a kerberos Volume or not

     --export-policy=[access-type=ACCESS-TYPE],[allowed-clients=ALLOWED-CLIENTS],[anon-uid=ANON-UID],[has-root-access=HAS-ROOT-ACCESS],[kerberos-5-read-only=KERBEROS-5-READ-ONLY],[kerberos-5-read-write=KERBEROS-5-READ-WRITE],[kerberos-5i-read-only=KERBEROS-5I-READ-ONLY],[kerberos-5i-read-write=KERBEROS-5I-READ-WRITE],[kerberos-5p-read-only=KERBEROS-5P-READ-ONLY],[kerberos-5p-read-write=KERBEROS-5P-READ-WRITE],[nfsv3=NFSV3],[nfsv4=NFSV4],[squash-mode=SQUASH-MODE]
        Export Policy of a Cloud NetApp Files Volume. This will be a field
        similar to network in which export policy fields can be specified as
        such:
        --export-policy=allowed-clients=ALLOWED_CLIENTS_IP_ADDRESSES,has-root-access=HAS_ROOT_ACCESS_BOOL,access-type=ACCESS_TYPE,nfsv3=NFSV3,nfsv4=NFSV4,kerberos-5-read-only=KERBEROS_5_READ_ONLY,kerberos-5-read-write=KERBEROS_5_READ_WRITE,kerberos-5i-read-only=KERBEROS_5I_READ_ONLY,kerberos-5i-read-write=KERBEROS_5I_READ_WRITE,kerberos-5p-read-only=KERBEROS_5P_READ_ONLY,kerberos-5p-read-write=KERBEROS_5P_READ_WRITE,squash-mode=SQUASH_MODE,anon-uid=ANON_UID

     --hybrid-replication-parameters=[cluster-location=CLUSTER-LOCATION],[description=DESCRIPTION],[hybrid-replication-type=HYBRID-REPLICATION-TYPE],[labels=LABELS],[large-volume-constituent-count=LARGE-VOLUME-CONSTITUENT-COUNT],[peer-cluster-name=PEER-CLUSTER-NAME],[peer-ip-addresses=PEER-IP-ADDRESSES],[peer-svm-name=PEER-SVM-NAME],[peer-volume-name=PEER-VOLUME-NAME],[replication=REPLICATION],[replication-schedule=REPLICATION-SCHEDULE]
        Hybrid Replication Parameters contains hybrid replication parameters on
        a volume.

            Hybrid Replication Parameters will have the following format:
            `--hybrid-replication-parameters=replication=REPLICATION,peer-volume-name=PEER_VOLUME_NAME,peer-cluster-name=PEER_CLUSTER_NAME,peer-svm-name=PEER_SVM_NAME,peer-ip-addresses=[PEER-IP-ADDRESS1#PEER-IP-ADDRESS2#...],cluster-location=CLUSTER_LOCATION,description=DESCRIPTION,replication-schedule=REPLICATION_SCHEDULE,hybrid-replication-type=HYBRID_REPLICATION_TYPE,large-volume-constituent-count=LARGE_VOLUME_CONSTITUENT_COUNT,labels=[KEY1:VALUE1#KEY2:VALUE2#...]`

        replication is the desired name for the replication of the volume,
        peer-volume-name is the name of the user's local source volume,
        peer-cluster-name is the name of the user's local source cluster,
        peer-svm-name is the name of the user's local source vserver svm,
        peer-ip-addresses is a ampersand-separated(#) list of ip addresses,
        cluster-location is the name of the source cluster location,
        description is the description of the replication, replication-schedule
        is the schedule of corresponding hybrid replication created,
        hybrid-replication-type is the hybrid replication type of the
        corresponding hybrid replication created,
        large-volume-constituent-count is the number of constituent volumes in
        the large volume, and labels is an hashtag-separated(#) key value pair
        of labels with key and value separated by colon(:) for the replication.

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     --large-capacity=LARGE_CAPACITY
        Boolean flag indicating whether Volume is a large capacity Volume or
        not

     --large-capacity-config[=[constituent-count=CONSTITUENT-COUNT]]
        Large Capacity Config contains configuration for large capacity
        volumes.

        Large Capacity Config has the following format:
        --large-capacity-config=constituent-count=CONSTITUENT_COUNT
        --large-capacity-config

         constituent-count
            (optional) The number of constituents for a large capacity volume.

     --multiple-endpoints=MULTIPLE_ENDPOINTS
        Boolean flag indicating whether Volume is a multiple endpoints Volume
        or not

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

        $ gcloud alpha netapp volumes create

        $ gcloud beta netapp volumes create
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined and the corrections listed in Notes are applied.

```bash
gcloud netapp volumes create NAME \
    --location=us-central1 \
    --capacity=1024 \
    --protocols=smb \
    --share-name=share2 \
    --storage-pool=sp2 \
    --description="test smb" \
    --security-style=ntfs \
    --smb-settings=SHOW_SNAPSHOT,SHOW_PREVIOUS_VERSIONS,ACCESS_BASED_ENUMERATION \
    --snap-reserve=0.1 \
    --async \
    --project=PROJECT_ID
```

### gcloud beta netapp volumes create

```text
NAME
    gcloud beta netapp volumes create - create a Cloud NetApp Volume

SYNOPSIS
    gcloud beta netapp volumes create (VOLUME : --location=LOCATION)
        --capacity=CAPACITY --protocols=PROTOCOL,[PROTOCOL,...]
        --storage-pool=STORAGE_POOL [--async]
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
          [path-list=PATH-LIST],[recursion=RECURSION]]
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
        [--hybrid-replication-parameters=[cluster-location=CLUSTER-LOCATION],
          [description=DESCRIPTION],
          [hybrid-replication-type=HYBRID-REPLICATION-TYPE],[labels=LABELS],
          [large-volume-constituent-count=LARGE-VOLUME-CONSTITUENT-COUNT],
          [peer-cluster-name=PEER-CLUSTER-NAME],
          [peer-ip-addresses=PEER-IP-ADDRESSES],[peer-svm-name=PEER-SVM-NAME],
          [peer-volume-name=PEER-VOLUME-NAME],[replication=REPLICATION],
          [replication-schedule=REPLICATION-SCHEDULE]]
        [--labels=[KEY=VALUE,...]] [--large-capacity=LARGE_CAPACITY]
        [--large-capacity-config[=[constituent-count=CONSTITUENT-COUNT]]]
        [--multiple-endpoints=MULTIPLE_ENDPOINTS]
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
        [--source-snapshot=SOURCE_SNAPSHOT]
        [--throughput-mibps=THROUGHPUT_MIBPS]
        [--tiering-policy=[tier-action=ENABLED|PAUSED,...]]
        [--unix-permissions=UNIX_PERMISSIONS]
        [--source-backup=SOURCE_BACKUP : --backup_vault=BACKUP_VAULT]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha netapp volumes create

```text
NAME
    gcloud alpha netapp volumes create - create a Cloud NetApp Volume

SYNOPSIS
    gcloud alpha netapp volumes create (VOLUME : --location=LOCATION)
        --capacity=CAPACITY --protocols=PROTOCOL,[PROTOCOL,...]
        --storage-pool=STORAGE_POOL [--async]
        [--block-devices=[host-groups=HOST-GROUPS],
          [name=NAME],[os-type=OS-TYPE],[size-gib=SIZE-GIB]]
        [--cache-parameters=[cache-config=CACHE-CONFIG],
          [enable-global-file-lock=ENABLE-GLOBAL-FILE-LOCK],
          [peer-cluster-name=PEER-CLUSTER-NAME],
          [peer-ip-addresses=PEER-IP-ADDRESSES],
          [peer-svm-name=PEER-SVM-NAME],[peer-volume-name=PEER-VOLUME-NAME]]
        [--cache-pre-populate=[exclude-path-list=EXCLUDE-PATH-LIST],
          [path-list=PATH-LIST],[recursion=RECURSION]]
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
        [--hybrid-replication-parameters=[cluster-location=CLUSTER-LOCATION],
          [description=DESCRIPTION],
          [hybrid-replication-type=HYBRID-REPLICATION-TYPE],[labels=LABELS],
          [large-volume-constituent-count=LARGE-VOLUME-CONSTITUENT-COUNT],
          [peer-cluster-name=PEER-CLUSTER-NAME],
          [peer-ip-addresses=PEER-IP-ADDRESSES],[peer-svm-name=PEER-SVM-NAME],
          [peer-volume-name=PEER-VOLUME-NAME],[replication=REPLICATION],
          [replication-schedule=REPLICATION-SCHEDULE]]
        [--labels=[KEY=VALUE,...]] [--large-capacity=LARGE_CAPACITY]
        [--large-capacity-config[=[constituent-count=CONSTITUENT-COUNT]]]
        [--multiple-endpoints=MULTIPLE_ENDPOINTS]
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
        [--source-snapshot=SOURCE_SNAPSHOT]
        [--throughput-mibps=THROUGHPUT_MIBPS]
        [--tiering-policy=[tier-action=ENABLED|PAUSED,...]]
        [--unix-permissions=UNIX_PERMISSIONS] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud netapp volumes create` | `VOLUME` | POSITIONAL ARGUMENTS | ID of the volume or fully qualified identifier for the volume. |
| `gcloud netapp volumes create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the volume. |
| `gcloud netapp volumes create` | `--capacity=CAPACITY` | REQUIRED FLAGS | The desired capacity of the Volume in GiB or TiB units.If no capacity unit is specified, GiB is assumed. |
| `gcloud netapp volumes create` | `--protocols=PROTOCOL,[PROTOCOL,...]` | REQUIRED FLAGS | Type of File System protocols for the Cloud NetApp Volume. |
| `gcloud netapp volumes create` | `--storage-pool=STORAGE_POOL` | REQUIRED FLAGS | ID of the storage\_pool or fully qualified identifier for the storage\_pool. |
| `gcloud netapp volumes create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud netapp volumes create` | `--backup-config=[backup-policies=BACKUP-POLICIES],[backup-vault=BACKUP-VAULT],[enable-scheduled-backups=ENABLE-SCHEDULED-BACKUPS]` | OPTIONAL FLAGS | Backup Config contains backup related config on a volume. |
| `gcloud netapp volumes create` | `--block-devices=[host-groups=HOST-GROUPS],[name=NAME],[os-type=OS-TYPE],[size-gib=SIZE-GIB]` | OPTIONAL FLAGS | A block device to be created with the volume. |
| `gcloud netapp volumes create` | `--cache-parameters=[cache-config=CACHE-CONFIG],[enable-global-file-lock=ENABLE-GLOBAL-FILE-LOCK],[peer-cluster-name=PEER-CLUSTER-NAME],[peer-ip-addresses=PEER-IP-ADDRESSES],[peer-svm-name=PEER-SVM-NAME],[peer-volume-name=PEER-VOLUME-NAME]` | OPTIONAL FLAGS | Cache Parameters contains cache parameters of a volume. |
| `gcloud netapp volumes create` | `--cache-pre-populate=[exclude-path-list=EXCLUDE-PATH-LIST],[path-list=PATH-LIST],[recursion=RECURSION]` | OPTIONAL FLAGS | Cache Pre-populate contains cache pre-populate parameters of a volume. |
| `gcloud netapp volumes create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | A description of the Cloud NetApp Volume |
| `gcloud netapp volumes create` | `--enable-kerberos=ENABLE_KERBEROS` | OPTIONAL FLAGS | Boolean flag indicating whether Volume is a kerberos Volume or not |
| `gcloud netapp volumes create` | `--export-policy=[access-type=ACCESS-TYPE],[allowed-clients=ALLOWED-CLIENTS],[anon-uid=ANON-UID],[has-root-access=HAS-ROOT-ACCESS],[kerberos-5-read-only=KERBEROS-5-READ-ONLY],[kerberos-5-read-write=KERBEROS-5-READ-WRITE],[kerberos-5i-read-only=KERBEROS-5I-READ-ONLY],[kerberos-5i-read-write=KERBEROS-5I-READ-WRITE],[kerberos-5p-read-only=KERBEROS-5P-READ-ONLY],[kerberos-5p-read-write=KERBEROS-5P-READ-WRITE],[nfsv3=NFSV3],[nfsv4=NFSV4],[squash-mode=SQUASH-MODE]` | OPTIONAL FLAGS | Export Policy of a Cloud NetApp Files Volume. |
| `gcloud netapp volumes create` | `--hybrid-replication-parameters=[cluster-location=CLUSTER-LOCATION],[description=DESCRIPTION],[hybrid-replication-type=HYBRID-REPLICATION-TYPE],[labels=LABELS],[large-volume-constituent-count=LARGE-VOLUME-CONSTITUENT-COUNT],[peer-cluster-name=PEER-CLUSTER-NAME],[peer-ip-addresses=PEER-IP-ADDRESSES],[peer-svm-name=PEER-SVM-NAME],[peer-volume-name=PEER-VOLUME-NAME],[replication=REPLICATION],[replication-schedule=REPLICATION-SCHEDULE]` | OPTIONAL FLAGS | Hybrid Replication Parameters contains hybrid replication parameters on a volume. |
| `gcloud netapp volumes create` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud netapp volumes create` | `--large-capacity=LARGE_CAPACITY` | OPTIONAL FLAGS | Boolean flag indicating whether Volume is a large capacity Volume or not |
| `gcloud netapp volumes create` | `--large-capacity-config[=[constituent-count=CONSTITUENT-COUNT]]` | OPTIONAL FLAGS | Large Capacity Config contains configuration for large capacity volumes. |
| `gcloud netapp volumes create` | `--multiple-endpoints=MULTIPLE_ENDPOINTS` | OPTIONAL FLAGS | Boolean flag indicating whether Volume is a multiple endpoints Volume or not |
| `gcloud netapp volumes create` | `--restricted-actions=RESTRICTED_ACTION,[...]` | OPTIONAL FLAGS | Actions to be restricted for a volume. |
| `gcloud netapp volumes create` | `--security-style=SECURITY_STYLE` | OPTIONAL FLAGS | The security style of the Volume. Default: "SECURITY\_STYLE\_UNSPECIFIED". |
| `gcloud netapp volumes create` | `--share-name=SHARE_NAME` | OPTIONAL FLAGS | Share name of the Mount path clients will use. |
| `gcloud netapp volumes create` | `--smb-settings=SMB_SETTING,[SMB_SETTING,...]` | OPTIONAL FLAGS | List of settings specific to SMB protocol for a Cloud NetApp Files Volume. |
| `gcloud netapp volumes create` | `--snap-reserve=SNAP_RESERVE` | OPTIONAL FLAGS | (DEPRECATED) The percentage of volume storage reserved for snapshot storage. |
| `gcloud netapp volumes create` | `--snapshot-daily=[hour=HOUR],[minute=MINUTE],[snapshots-to-keep=SNAPSHOTS-TO-KEEP]` | OPTIONAL FLAGS | Make a snapshot every day e.g. at 06:00, 05:20, 23:50 |
| `gcloud netapp volumes create` | `--snapshot-directory=SNAPSHOT_DIRECTORY` | OPTIONAL FLAGS | Snapshot Directory if enabled (true) makes the Volume contain a read-only .snapshot directory which provides access to each of the volume's snapshots. Default: "true". |
| `gcloud netapp volumes create` | `--snapshot-hourly=[minute=MINUTE],[snapshots-to-keep=SNAPSHOTS-TO-KEEP]` | OPTIONAL FLAGS | Make a snapshot every hour e.g. at 04:00, 05:20, 06:00 |
| `gcloud netapp volumes create` | `--snapshot-monthly=[day=DAY],[hour=HOUR],[minute=MINUTE],[snapshots-to-keep=SNAPSHOTS-TO-KEEP]` | OPTIONAL FLAGS | Make a snapshot once a month e.g. at 2nd 04:00, 7th 05:20, 24th 23:50 |
| `gcloud netapp volumes create` | `--snapshot-weekly=[day=DAY],[hour=HOUR],[minute=MINUTE],[snapshots-to-keep=SNAPSHOTS-TO-KEEP]` | OPTIONAL FLAGS | Make a snapshot every week e.g. at Monday 04:00, Wednesday 05:20, Sunday 23:50 |
| `gcloud netapp volumes create` | `--source-snapshot=SOURCE_SNAPSHOT` | OPTIONAL FLAGS | ID of the snapshot or fully qualified identifier for the snapshot. |
| `gcloud netapp volumes create` | `--throughput-mibps=THROUGHPUT_MIBPS` | OPTIONAL FLAGS | The desired throughput of the volume in MiB/s. |
| `gcloud netapp volumes create` | `--tiering-policy=[tier-action=ENABLED|PAUSED,...]` | OPTIONAL FLAGS | Tiering Policy contains auto tiering policy on a volume. |
| `gcloud netapp volumes create` | `--unix-permissions=UNIX_PERMISSIONS` | OPTIONAL FLAGS | Unix permissions the mount point will be created with. |
| `gcloud netapp volumes create` | `--source-backup=SOURCE_BACKUP` | OPTIONAL FLAGS | ID of the backup or fully qualified identifier for the backup. |
| `gcloud netapp volumes create` | `--backup_vault=BACKUP_VAULT` | OPTIONAL FLAGS | The Backup Vault of the backup. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Examples that omit the `--location` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--location=LOCATION`.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Deprecated (quoted from the 593.0.0 help; the migration target is the one the help names): `gcloud netapp volumes create --snap-reserve`: "The snap-reserve option is deprecated".
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Deprecated flag: the SMB example passes `--snap-reserve=0.1`, which the 593.0.0 help marks as deprecated ("The snap-reserve option is deprecated"); it is kept as in the help example and can be omitted.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the SMB `volumes create` help example has no `--location`; the volume resource takes its location from a fully specified name, `--location` or the `netapp/location` property (no default), so the runnable form adds `--location=us-central1`.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/netapp/volumes/create (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
