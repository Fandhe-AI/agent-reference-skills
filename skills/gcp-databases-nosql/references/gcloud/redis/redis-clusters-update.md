---
source: https://docs.cloud.google.com/sdk/gcloud/reference/redis/clusters/update
---

# gcloud redis clusters update

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud redis clusters update

Adapted (not in the official docs): in this help text, the `--clear-labels` examples in the flag descriptions add the arguments that the SYNOPSIS requires and the target project (`CLUSTER_ID --region=REGION --project=PROJECT_ID`); the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CLUSTER_ID`), and adds `--region=REGION`, which the SYNOPSIS requires; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud redis clusters update - update Memorystore Cluster for Redis
        instance

SYNOPSIS
    gcloud redis clusters update (CLUSTER : --region=REGION)
        [--acl-policy=ACL_POLICY] [--aof-append-fsync=AOF_APPEND_FSYNC]
        [--async] [--auth-mode=AUTH_MODE]
        [--automated-backup-mode=AUTOMATED_BACKUP_MODE]
        [--automated-backup-start-time=AUTOMATED_BACKUP_START_TIME]
        [--automated-backup-ttl=AUTOMATED_BACKUP_TTL] [--deletion-protection]
        [--maintenance-version=MAINTENANCE_VERSION] [--node-type=NODE_TYPE]
        [--persistence-mode=PERSISTENCE_MODE]
        [--rdb-snapshot-period=RDB_SNAPSHOT_PERIOD]
        [--rdb-snapshot-start-time=RDB_SNAPSHOT_START_TIME]
        [--remove-redis-config=[KEY,...]] [--replica-count=REPLICA_COUNT]
        [--rotate-server-certificate] [--shard-count=SHARD_COUNT]
        [--simulate-maintenance-event] [--update-labels=[KEY=VALUE,...]]
        [--update-redis-config=KEY=VALUE]
        [--clear-labels | --remove-labels=[KEY,...]]
        [--maintenance-window-any
          | --maintenance-window-day=MAINTENANCE_WINDOW_DAY
          --maintenance-window-hour=MAINTENANCE_WINDOW_HOUR]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update the metadata and/or configuration parameters of a Redis cluster.

    This command can fail for the following reasons:
      o The cluster specified does not exist.
      o The active account does not have permission to update the given
        cluster.

EXAMPLES
    To update a Redis cluster with 5 shard and 2 replica, run:

        $ gcloud redis clusters update CLUSTER_ID --shard-count=5 \
            --replica-count=2 \
            --project=PROJECT_ID \
            --region=REGION

POSITIONAL ARGUMENTS
     Cluster resource - Arguments and flags that specify the Memorystore Redis
     cluster you want to update. The arguments in this group can be used to
     specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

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

         token-auth
            Token based authorization is enabled for the cluster.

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

     --deletion-protection
        Enable deletion protection for the Redis Cluster. Use
        --deletion-protection/--no-deletion-protection to enable/disable it.

     --maintenance-version=MAINTENANCE_VERSION
        The maintenance version of the cluster.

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

     --remove-redis-config=[KEY,...]
        A list of Redis Cluster config parameters to remove. Removing a
        non-existent config parameter is silently ignored.

     --replica-count=REPLICA_COUNT
        The replica count of each shard.

     --rotate-server-certificate
        Rotate the server certificates for the cluster. This is allowed only
        for clusters using a customer-managed CA.

     --shard-count=SHARD_COUNT
        The shard count of the cluster.

     --simulate-maintenance-event
        Trigger a simulation for maintenance event.

     --update-labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to update. If a label exists, its value
        is modified. Otherwise, a new label is created.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     --update-redis-config=KEY=VALUE
        A list of Redis Cluster config KEY=VALUE pairs to update. If a config
        parameter is already set, its value is modified; otherwise a new Redis
        config parameter is added.

     At most one of these can be specified:

       --clear-labels
          Remove all labels. If --update-labels is also specified then
          --clear-labels is applied first.

          For example, to remove all labels:

              $ gcloud redis clusters update CLUSTER_ID --region=REGION --project=PROJECT_ID --clear-labels

          To remove all existing labels and create two new labels, foo and baz:

              $ gcloud redis clusters update CLUSTER_ID --region=REGION --project=PROJECT_ID --clear-labels \
                --update-labels foo=bar,baz=qux

       --remove-labels=[KEY,...]
          List of label keys to remove. If a label does not exist it is
          silently ignored. If --update-labels is also specified then
          --update-labels is applied first.

     At most one of these can be specified:

       --maintenance-window-any
          Removes the user-specified maintenance window.

       Or at least one of these can be specified:

         --maintenance-window-day=MAINTENANCE_WINDOW_DAY
            The day of week when the window starts, e.g. sunday.
            MAINTENANCE_WINDOW_DAY must be one of: friday, monday, saturday,
            sunday, thursday, tuesday, wednesday.

         --maintenance-window-hour=MAINTENANCE_WINDOW_HOUR
            Hour of day (0 to 23) for the start of maintenance window, in UTC
            time zone.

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

        $ gcloud alpha redis clusters update

        $ gcloud beta redis clusters update
```

### gcloud beta redis clusters update

```text
NAME
    gcloud beta redis clusters update - update Memorystore Cluster for Redis
        instance

SYNOPSIS
    gcloud beta redis clusters update (CLUSTER : --region=REGION)
        [--acl-policy=ACL_POLICY] [--aof-append-fsync=AOF_APPEND_FSYNC]
        [--async] [--auth-mode=AUTH_MODE]
        [--automated-backup-mode=AUTOMATED_BACKUP_MODE]
        [--automated-backup-start-time=AUTOMATED_BACKUP_START_TIME]
        [--automated-backup-ttl=AUTOMATED_BACKUP_TTL] [--deletion-protection]
        [--maintenance-version=MAINTENANCE_VERSION] [--node-type=NODE_TYPE]
        [--persistence-mode=PERSISTENCE_MODE]
        [--rdb-snapshot-period=RDB_SNAPSHOT_PERIOD]
        [--rdb-snapshot-start-time=RDB_SNAPSHOT_START_TIME]
        [--remove-redis-config=[KEY,...]] [--replica-count=REPLICA_COUNT]
        [--rotate-server-certificate] [--shard-count=SHARD_COUNT]
        [--simulate-maintenance-event] [--update-labels=[KEY=VALUE,...]]
        [--update-redis-config=KEY=VALUE]
        [--clear-labels | --remove-labels=[KEY,...]]
        [--maintenance-window-any
          | --maintenance-window-day=MAINTENANCE_WINDOW_DAY
          --maintenance-window-hour=MAINTENANCE_WINDOW_HOUR]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha redis clusters update

```text
NAME
    gcloud alpha redis clusters update - update Memorystore Cluster for Redis
        instance

SYNOPSIS
    gcloud alpha redis clusters update (CLUSTER : --region=REGION)
        [--acl-policy=ACL_POLICY] [--aof-append-fsync=AOF_APPEND_FSYNC]
        [--async] [--auth-mode=AUTH_MODE]
        [--automated-backup-mode=AUTOMATED_BACKUP_MODE]
        [--automated-backup-start-time=AUTOMATED_BACKUP_START_TIME]
        [--automated-backup-ttl=AUTOMATED_BACKUP_TTL] [--deletion-protection]
        [--maintenance-version=MAINTENANCE_VERSION] [--node-type=NODE_TYPE]
        [--persistence-mode=PERSISTENCE_MODE]
        [--rdb-snapshot-period=RDB_SNAPSHOT_PERIOD]
        [--rdb-snapshot-start-time=RDB_SNAPSHOT_START_TIME]
        [--remove-redis-config=[KEY,...]] [--replica-count=REPLICA_COUNT]
        [--rotate-server-certificate] [--shard-count=SHARD_COUNT]
        [--simulate-maintenance-event] [--update-labels=[KEY=VALUE,...]]
        [--update-redis-config=KEY=VALUE]
        [--clear-labels | --remove-labels=[KEY,...]]
        [--maintenance-window-any
          | --maintenance-window-day=MAINTENANCE_WINDOW_DAY
          --maintenance-window-hour=MAINTENANCE_WINDOW_HOUR]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud redis clusters update` | `CLUSTER` | POSITIONAL ARGUMENTS | ID of the cluster or fully qualified identifier for the cluster. |
| `gcloud redis clusters update` | `--region=REGION` | POSITIONAL ARGUMENTS | The name of the Redis region of the cluster. |
| `gcloud redis clusters update` | `--acl-policy=ACL_POLICY` | FLAGS | The ACL policy to use for the cluster. |
| `gcloud redis clusters update` | `--aof-append-fsync=AOF_APPEND_FSYNC` | FLAGS | Fsync configuration. |
| `gcloud redis clusters update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud redis clusters update` | `--auth-mode=AUTH_MODE` | FLAGS | Available authorization mode of a Redis cluster. |
| `gcloud redis clusters update` | `--automated-backup-mode=AUTOMATED_BACKUP_MODE` | FLAGS | Automated backup mode. |
| `gcloud redis clusters update` | `--automated-backup-start-time=AUTOMATED_BACKUP_START_TIME` | FLAGS | One-hour window when you want automated-backup operations to start. |
| `gcloud redis clusters update` | `--automated-backup-ttl=AUTOMATED_BACKUP_TTL` | FLAGS | Time to live for automated backups. |
| `gcloud redis clusters update` | `--deletion-protection` | FLAGS | Enable deletion protection for the Redis Cluster. |
| `gcloud redis clusters update` | `--maintenance-version=MAINTENANCE_VERSION` | FLAGS | The maintenance version of the cluster. |
| `gcloud redis clusters update` | `--node-type=NODE_TYPE` | FLAGS | Node Type of the redis cluster Node. |
| `gcloud redis clusters update` | `--persistence-mode=PERSISTENCE_MODE` | FLAGS | Operation mode for persistence. |
| `gcloud redis clusters update` | `--rdb-snapshot-period=RDB_SNAPSHOT_PERIOD` | FLAGS | Attempted period between RDB snapshots. |
| `gcloud redis clusters update` | `--rdb-snapshot-start-time=RDB_SNAPSHOT_START_TIME` | FLAGS | Date and time of the first snapshot in the ISO 1801 format, and alignment time for future snapshots. |
| `gcloud redis clusters update` | `--remove-redis-config=[KEY,...]` | FLAGS | A list of Redis Cluster config parameters to remove. |
| `gcloud redis clusters update` | `--replica-count=REPLICA_COUNT` | FLAGS | The replica count of each shard. |
| `gcloud redis clusters update` | `--rotate-server-certificate` | FLAGS | Rotate the server certificates for the cluster. |
| `gcloud redis clusters update` | `--shard-count=SHARD_COUNT` | FLAGS | The shard count of the cluster. |
| `gcloud redis clusters update` | `--simulate-maintenance-event` | FLAGS | Trigger a simulation for maintenance event. |
| `gcloud redis clusters update` | `--update-labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to update. |
| `gcloud redis clusters update` | `--update-redis-config=KEY=VALUE` | FLAGS | A list of Redis Cluster config KEY=VALUE pairs to update. |
| `gcloud redis clusters update` | `--clear-labels` | FLAGS | Remove all labels. |
| `gcloud redis clusters update` | `--remove-labels=[KEY,...]` | FLAGS | List of label keys to remove. |
| `gcloud redis clusters update` | `--maintenance-window-any` | FLAGS | Removes the user-specified maintenance window. |
| `gcloud redis clusters update` | `--maintenance-window-day=MAINTENANCE_WINDOW_DAY` | FLAGS | The day of week when the window starts, e.g. sunday. |
| `gcloud redis clusters update` | `--maintenance-window-hour=MAINTENANCE_WINDOW_HOUR` | FLAGS | Hour of day (0 to 23) for the start of maintenance window, in UTC time zone. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`CLUSTER_ID`), also in their descriptions. Examples that omit the `--region` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--region=REGION`.
- Corrected from the official docs (labels examples in flag descriptions): the `--clear-labels` examples in the flag descriptions of `gcloud redis clusters update` (added: `CLUSTER_ID --region=REGION --project=PROJECT_ID`) give only the command and the labels flags, without the resource and the arguments that the SYNOPSIS requires (they are the common labels help of gcloud); the examples here add them as the SYNOPSIS placeholders, plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property. Replace them with your values.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/redis/clusters/update (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
