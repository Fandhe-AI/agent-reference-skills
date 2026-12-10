---
source: https://docs.cloud.google.com/sdk/gcloud/reference/redis/clusters/create
---

# gcloud redis clusters create

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud redis clusters create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud redis clusters create - create a new Memorystore for Redis Cluster
        instance

SYNOPSIS
    gcloud redis clusters create (CLUSTER : --region=REGION)
        [--acl-policy=ACL_POLICY] [--aof-append-fsync=AOF_APPEND_FSYNC]
        [--async] [--auth-mode=AUTH_MODE]
        [--automated-backup-mode=AUTOMATED_BACKUP_MODE]
        [--automated-backup-start-time=AUTOMATED_BACKUP_START_TIME]
        [--automated-backup-ttl=AUTOMATED_BACKUP_TTL]
        [--cross-cluster-replication-role=CROSS_CLUSTER_REPLICATION_ROLE]
        [--deletion-protection] [--kms-key=KMS_KEY] [--labels=[KEY=VALUE,...]]
        [--maintenance-window-day=MAINTENANCE_WINDOW_DAY]
        [--maintenance-window-hour=MAINTENANCE_WINDOW_HOUR] [--network=NETWORK]
        [--node-type=NODE_TYPE] [--persistence-mode=PERSISTENCE_MODE]
        [--primary-cluster=PRIMARY_CLUSTER]
        [--rdb-snapshot-period=RDB_SNAPSHOT_PERIOD]
        [--rdb-snapshot-start-time=RDB_SNAPSHOT_START_TIME]
        [--redis-config=[KEY=VALUE,...]] [--replica-count=REPLICA_COUNT]
        [--server-ca-mode=SERVER_CA_MODE] [--server-ca-pool=SERVER_CA_POOL]
        [--shard-count=SHARD_COUNT]
        [--transit-encryption-mode=TRANSIT_ENCRYPTION_MODE] [--zone=ZONE]
        [--zone-distribution-mode=ZONE_DISTRIBUTION_MODE] [--zones=[ZONES,...]]
        [--import-gcs-object-uris=[IMPORT_GCS_OBJECT_URIS,...]
          | --import-managed-backup=IMPORT_MANAGED_BACKUP]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a new Memorystore for Redis Cluster instance, and uses Private
    Service Connect service connectivity automation to automate connectivity
    for instances.

    This command can fail for the following reasons:
      o A cluster with the same name already exists.
      o The active account does not have permission to create clusters.
      o Some required APIs not enabled yet.
      o No connection policy defined yet on the network and in the region a
        cluster will be created.
      o Miss the steps for creating and configuring a service account (to
        grant permissions) in both host project and service project, if a
        shared VPC network is used.

    Refer to
    https://cloud.google.com/memorystore/docs/cluster/networking#prerequisites_required_before_creating_a_cluster
    for prerequisites.

EXAMPLES
    To create a cluster with name my-redis-cluster in region us-central1 with 3
    shards and with a discovery endpoint created on network "default", run:

        $ gcloud redis clusters create my-redis-cluster \
            --region=us-central1 --shard-count=3 \
            --network=projects/NETWORK_PROJECT_ID/global/networks/default \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Cluster resource - Arguments and flags that specify the cluster you want
     to create. Your cluster ID must be 1 to 63 characters and use only
     lowercase letters, numbers, or hyphens. It must start with a lowercase
     letter and end with a lowercase letter or number. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument cluster on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CLUSTER
          ID of the cluster or fully qualified identifier for the cluster.

          To set the cluster attribute:
          + provide the argument cluster on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          The name of the Redis region of the cluster. Overrides the default
          redis/region property value for this command invocation.

          To set the region attribute:
          + provide the argument cluster on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + set the property redis/region.

FLAGS
     --acl-policy=ACL_POLICY
        The ACL policy to use for the cluster.

     --aof-append-fsync=AOF_APPEND_FSYNC
        Fsync configuration. AOF_APPEND_FSYNC must be one of:

         always
            Redis explicitly calls fsync for every write command.

         everysec
            (default) Redis explicitly calls fsync every second.

         no
            Redis will not explicitly call fsync.

     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --auth-mode=AUTH_MODE
        Available authorization mode of a Redis cluster. AUTH_MODE must be one
        of:

         disabled
            Authorization is disabled for the cluster.

         iam-auth
            IAM basic authorization is enabled for the cluster.

     --automated-backup-mode=AUTOMATED_BACKUP_MODE
        Automated backup mode. AUTOMATED_BACKUP_MODE must be one of:

         disabled
            (default) Automated backup is disabled.

         enabled
            Automated backup is enabled.

     --automated-backup-start-time=AUTOMATED_BACKUP_START_TIME
        One-hour window when you want automated-backup operations to start.
        Specify the time in the format HH:00 on a 24-hour cycle in UTC time.

     --automated-backup-ttl=AUTOMATED_BACKUP_TTL
        Time to live for automated backups. A backup will be deleted
        automatically after the TTL is reached. It ranges from 1 day to 365
        days. For example, "10d" for 10 days. If not specified, the default
        value is 35 days.

     --cross-cluster-replication-role=CROSS_CLUSTER_REPLICATION_ROLE
        The role of the cluster in cross cluster replication.
        CROSS_CLUSTER_REPLICATION_ROLE must be (only one value is supported):

         secondary
            Create a secondary cluster.

     --deletion-protection
        Enable deletion protection for the Redis Cluster. Use
        --deletion-protection/--no-deletion-protection to enable/disable it.

     --kms-key=KMS_KEY
        The resource name of the customer-managed encryption key (CMEK) to use
        for the cluster. It must use this format:
        projects/PROJECT_ID/locations/LOCATION/keyRings/KEY_RING/cryptoKeys/CRYPTO_KEY.
        The key must be in the same region as the cluster. Otherwise, the
        create operation fails.

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     --maintenance-window-day=MAINTENANCE_WINDOW_DAY
        Day of week when the window starts, e.g. sunday. MAINTENANCE_WINDOW_DAY
        must be one of: friday, monday, saturday, sunday, thursday, tuesday,
        wednesday.

     --maintenance-window-hour=MAINTENANCE_WINDOW_HOUR
        Hour of day (0 to 23) for the start of maintenance window, in UTC time
        zone.

     --network=NETWORK
        The network used to create your instance. It must use the format:
        projects/NETWORK_PROJECT_ID/global/networks/NETWORK_ID. The network ID
        used here must match the network ID used by the service connection
        policy. Otherwise, the create operation fails

     --node-type=NODE_TYPE
        Node Type of the redis cluster Node. NODE_TYPE must be one of:
        redis-highcpu-medium, redis-highmem-2xlarge, redis-highmem-medium,
        redis-highmem-xlarge, redis-shared-core-nano, redis-standard-large,
        redis-standard-small.

     --persistence-mode=PERSISTENCE_MODE
        Operation mode for persistence. PERSISTENCE_MODE must be one of:

         aof
            AOF-based persistence
         disabled
            Persistence mode is disabled
         rdb
            RDB-based persistence

     --primary-cluster=PRIMARY_CLUSTER
        The primary cluster that the secondary cluster will replicate from. It
        must use the format:
        projects/PROJECT_ID/locations/REGION/clusters/CLUSTER_ID. It must refer
        to an existing cluster. Otherwise, the create operation fails.

     --rdb-snapshot-period=RDB_SNAPSHOT_PERIOD
        Attempted period between RDB snapshots. RDB_SNAPSHOT_PERIOD must be one
        of:

         12h
            12 hours
         1h
            1 hour
         24h
            (default) 24 hours
         6h
            6 hours

     --rdb-snapshot-start-time=RDB_SNAPSHOT_START_TIME
        Date and time of the first snapshot in the ISO 1801 format, and
        alignment time for future snapshots. For example, 2024-01-01T01:00:00Z.
        If not specified, the current time will be used.

     --redis-config=[KEY=VALUE,...]
        A list of Redis config KEY=VALUE pairs to set on the Redis Cluster
        according to http://redis.io/topics/config. Currently the supported
        Redis configs are:

            maxmemory-clients, maxmemory, maxmemory-policy, notify-keyspace-events,
            slowlog-log-slower-than, maxclients.

     --replica-count=REPLICA_COUNT
        The replica count of each shard.

     --server-ca-mode=SERVER_CA_MODE
        Server CA mode for the cluster. This field is immutable. SERVER_CA_MODE
        must be one of:

         customer-managed-cas-ca
            The cluster uses a customer-managed CA from Google Cloud
            Certificate Authority Service (CAS).

         google-managed-per-instance-ca
            Each cluster has its unique Google-managed CA infrastructure.

         google-managed-shared-ca
            The cluster uses the Google-managed shared CA infrastructure for
            the region.

     --server-ca-pool=SERVER_CA_POOL
        The customer-managed Certificate Authority Service CA Pool resource
        name to use for issuing server certificates. Format:
        projects/{project}/locations/{region}/caPools/{ca_pool}. This is
        applicable only if --server-ca-mode is set to customer-managed-cas-ca.
        This field is immutable.

     --shard-count=SHARD_COUNT
        The shard count of the cluster.

     --transit-encryption-mode=TRANSIT_ENCRYPTION_MODE
        Transit encryption mode used for the Redis cluster. If not provided,
        encryption is disabled for the cluster. TRANSIT_ENCRYPTION_MODE must be
        one of:

         disabled
            In-transit encryption is disabled for the cluster.

         server-authentication
            The cluster uses server managed encryption for in-transit
            encryption.

     --zone=ZONE
        The zone used to allocate the cluster nodes. Applicable only if the
        zone-distribution-mode is set to single-zone.

     --zone-distribution-mode=ZONE_DISTRIBUTION_MODE
        Determines how the cluster nodes are distributed across zones.
        ZONE_DISTRIBUTION_MODE must be one of:

         multi-zone
            Allocate cluster nodes across multiple zones.

         single-zone
            Allocate cluster nodes in a single zone.

     --zones=[ZONES,...]
        Specify the zones of a multi-zone cluster where Memorystore for Redis
        Cluster allocates resources. This flag isn't applicable for single-zone
        clusters.

     At most one of these can be specified:

       --import-gcs-object-uris=[IMPORT_GCS_OBJECT_URIS,...]
          URIs of Google Cloud Storage objects to import from. For example,
          gs://bucket/folder/file1.rdb,gs://bucket/folder/file2.rdb.

       --import-managed-backup=IMPORT_MANAGED_BACKUP
          Managed backup to import from. For example,
          projects/PROJECT_ID/locations/REGION/backupCollections/BACKUP_COLLECTION_ID/backups/BACKUP_ID.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the redis/v1 API. The full documentation for this API can
    be found at: https://cloud.google.com/memorystore/docs/redis/

NOTES
    These variants are also available:

        $ gcloud alpha redis clusters create

        $ gcloud beta redis clusters create
```

### gcloud beta redis clusters create

```text
NAME
    gcloud beta redis clusters create - create a new Memorystore for Redis
        Cluster instance

SYNOPSIS
    gcloud beta redis clusters create (CLUSTER : --region=REGION)
        [--acl-policy=ACL_POLICY] [--aof-append-fsync=AOF_APPEND_FSYNC]
        [--async] [--auth-mode=AUTH_MODE]
        [--automated-backup-mode=AUTOMATED_BACKUP_MODE]
        [--automated-backup-start-time=AUTOMATED_BACKUP_START_TIME]
        [--automated-backup-ttl=AUTOMATED_BACKUP_TTL]
        [--cross-cluster-replication-role=CROSS_CLUSTER_REPLICATION_ROLE]
        [--deletion-protection] [--kms-key=KMS_KEY] [--labels=[KEY=VALUE,...]]
        [--maintenance-window-day=MAINTENANCE_WINDOW_DAY]
        [--maintenance-window-hour=MAINTENANCE_WINDOW_HOUR] [--network=NETWORK]
        [--node-type=NODE_TYPE] [--persistence-mode=PERSISTENCE_MODE]
        [--primary-cluster=PRIMARY_CLUSTER]
        [--rdb-snapshot-period=RDB_SNAPSHOT_PERIOD]
        [--rdb-snapshot-start-time=RDB_SNAPSHOT_START_TIME]
        [--redis-config=[KEY=VALUE,...]] [--replica-count=REPLICA_COUNT]
        [--server-ca-mode=SERVER_CA_MODE] [--server-ca-pool=SERVER_CA_POOL]
        [--shard-count=SHARD_COUNT]
        [--transit-encryption-mode=TRANSIT_ENCRYPTION_MODE] [--zone=ZONE]
        [--zone-distribution-mode=ZONE_DISTRIBUTION_MODE] [--zones=[ZONES,...]]
        [--import-gcs-object-uris=[IMPORT_GCS_OBJECT_URIS,...]
          | --import-managed-backup=IMPORT_MANAGED_BACKUP]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha redis clusters create

```text
NAME
    gcloud alpha redis clusters create - create a new Memorystore for Redis
        Cluster instance

SYNOPSIS
    gcloud alpha redis clusters create (CLUSTER : --region=REGION)
        [--acl-policy=ACL_POLICY] [--aof-append-fsync=AOF_APPEND_FSYNC]
        [--async] [--auth-mode=AUTH_MODE]
        [--automated-backup-mode=AUTOMATED_BACKUP_MODE]
        [--automated-backup-start-time=AUTOMATED_BACKUP_START_TIME]
        [--automated-backup-ttl=AUTOMATED_BACKUP_TTL]
        [--cross-cluster-replication-role=CROSS_CLUSTER_REPLICATION_ROLE]
        [--deletion-protection] [--kms-key=KMS_KEY] [--labels=[KEY=VALUE,...]]
        [--maintenance-window-day=MAINTENANCE_WINDOW_DAY]
        [--maintenance-window-hour=MAINTENANCE_WINDOW_HOUR] [--network=NETWORK]
        [--node-type=NODE_TYPE] [--persistence-mode=PERSISTENCE_MODE]
        [--primary-cluster=PRIMARY_CLUSTER]
        [--rdb-snapshot-period=RDB_SNAPSHOT_PERIOD]
        [--rdb-snapshot-start-time=RDB_SNAPSHOT_START_TIME]
        [--redis-config=[KEY=VALUE,...]] [--replica-count=REPLICA_COUNT]
        [--server-ca-mode=SERVER_CA_MODE] [--server-ca-pool=SERVER_CA_POOL]
        [--shard-count=SHARD_COUNT]
        [--transit-encryption-mode=TRANSIT_ENCRYPTION_MODE] [--zone=ZONE]
        [--zone-distribution-mode=ZONE_DISTRIBUTION_MODE] [--zones=[ZONES,...]]
        [--import-gcs-object-uris=[IMPORT_GCS_OBJECT_URIS,...]
          | --import-managed-backup=IMPORT_MANAGED_BACKUP]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud redis clusters create` | `CLUSTER` | POSITIONAL ARGUMENTS | ID of the cluster or fully qualified identifier for the cluster. |
| `gcloud redis clusters create` | `--region=REGION` | POSITIONAL ARGUMENTS | The name of the Redis region of the cluster. |
| `gcloud redis clusters create` | `--acl-policy=ACL_POLICY` | FLAGS | The ACL policy to use for the cluster. |
| `gcloud redis clusters create` | `--aof-append-fsync=AOF_APPEND_FSYNC` | FLAGS | Fsync configuration. |
| `gcloud redis clusters create` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud redis clusters create` | `--auth-mode=AUTH_MODE` | FLAGS | Available authorization mode of a Redis cluster. |
| `gcloud redis clusters create` | `--automated-backup-mode=AUTOMATED_BACKUP_MODE` | FLAGS | Automated backup mode. |
| `gcloud redis clusters create` | `--automated-backup-start-time=AUTOMATED_BACKUP_START_TIME` | FLAGS | One-hour window when you want automated-backup operations to start. |
| `gcloud redis clusters create` | `--automated-backup-ttl=AUTOMATED_BACKUP_TTL` | FLAGS | Time to live for automated backups. |
| `gcloud redis clusters create` | `--cross-cluster-replication-role=CROSS_CLUSTER_REPLICATION_ROLE` | FLAGS | The role of the cluster in cross cluster replication. |
| `gcloud redis clusters create` | `--deletion-protection` | FLAGS | Enable deletion protection for the Redis Cluster. |
| `gcloud redis clusters create` | `--kms-key=KMS_KEY` | FLAGS | The resource name of the customer-managed encryption key (CMEK) to use for the cluster. |
| `gcloud redis clusters create` | `--labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud redis clusters create` | `--maintenance-window-day=MAINTENANCE_WINDOW_DAY` | FLAGS | Day of week when the window starts, e.g. sunday. |
| `gcloud redis clusters create` | `--maintenance-window-hour=MAINTENANCE_WINDOW_HOUR` | FLAGS | Hour of day (0 to 23) for the start of maintenance window, in UTC time zone. |
| `gcloud redis clusters create` | `--network=NETWORK` | FLAGS | The network used to create your instance. |
| `gcloud redis clusters create` | `--node-type=NODE_TYPE` | FLAGS | Node Type of the redis cluster Node. |
| `gcloud redis clusters create` | `--persistence-mode=PERSISTENCE_MODE` | FLAGS | Operation mode for persistence. |
| `gcloud redis clusters create` | `--primary-cluster=PRIMARY_CLUSTER` | FLAGS | The primary cluster that the secondary cluster will replicate from. |
| `gcloud redis clusters create` | `--rdb-snapshot-period=RDB_SNAPSHOT_PERIOD` | FLAGS | Attempted period between RDB snapshots. |
| `gcloud redis clusters create` | `--rdb-snapshot-start-time=RDB_SNAPSHOT_START_TIME` | FLAGS | Date and time of the first snapshot in the ISO 1801 format, and alignment time for future snapshots. |
| `gcloud redis clusters create` | `--redis-config=[KEY=VALUE,...]` | FLAGS | A list of Redis config KEY=VALUE pairs to set on the Redis Cluster according to http://redis.io/topics/config. |
| `gcloud redis clusters create` | `--replica-count=REPLICA_COUNT` | FLAGS | The replica count of each shard. |
| `gcloud redis clusters create` | `--server-ca-mode=SERVER_CA_MODE` | FLAGS | Server CA mode for the cluster. |
| `gcloud redis clusters create` | `--server-ca-pool=SERVER_CA_POOL` | FLAGS | The customer-managed Certificate Authority Service CA Pool resource name to use for issuing server certificates. |
| `gcloud redis clusters create` | `--shard-count=SHARD_COUNT` | FLAGS | The shard count of the cluster. |
| `gcloud redis clusters create` | `--transit-encryption-mode=TRANSIT_ENCRYPTION_MODE` | FLAGS | Transit encryption mode used for the Redis cluster. |
| `gcloud redis clusters create` | `--zone=ZONE` | FLAGS | The zone used to allocate the cluster nodes. |
| `gcloud redis clusters create` | `--zone-distribution-mode=ZONE_DISTRIBUTION_MODE` | FLAGS | Determines how the cluster nodes are distributed across zones. |
| `gcloud redis clusters create` | `--zones=[ZONES,...]` | FLAGS | Specify the zones of a multi-zone cluster where Memorystore for Redis Cluster allocates resources. |
| `gcloud redis clusters create` | `--import-gcs-object-uris=[IMPORT_GCS_OBJECT_URIS,...]` | FLAGS | URIs of Google Cloud Storage objects to import from. |
| `gcloud redis clusters create` | `--import-managed-backup=IMPORT_MANAGED_BACKUP` | FLAGS | Managed backup to import from. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/redis/clusters/create (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
