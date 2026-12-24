---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/filestore/volume-pools
---

# gcloud filestore volume-pools

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta filestore volume-pools create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta filestore volume-pools create - create a Filestore volume pool

SYNOPSIS
    gcloud beta filestore volume-pools create
        (VOLUME_POOL : --location=LOCATION) --network=NETWORK
        [--active-volume-iops=ACTIVE_VOLUME_IOPS] [--async]
        [--auto-freeze-delay=AUTO_FREEZE_DELAY]
        [--default-volume-quota=DEFAULT_VOLUME_QUOTA]
        [--description=DESCRIPTION] [--endpoint-mode=ENDPOINT_MODE]
        [--labels=[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create a volume pool named my-pool in us-central1 on the default
    network, run:

        $ gcloud beta filestore volume-pools create my-pool \
            --location=us-central1 --network=default \
            --project=PROJECT_ID

    To create a volume pool with a default volume quota of 2 GiB and a 3-day
    auto-freeze delay, run:

        $ gcloud beta filestore volume-pools create my-pool \
            --location=us-central1 --network=default \
            --default-volume-quota=2GiB --auto-freeze-delay=3d \
            --project=PROJECT_ID
```

### gcloud beta filestore volume-pools delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`VOLUME_POOL_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta filestore volume-pools delete - delete a Filestore volume pool

SYNOPSIS
    gcloud beta filestore volume-pools delete
        (VOLUME_POOL : --location=LOCATION) [--async]
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete the volume pool VOLUME_POOL_ID in us-central1, run:

        $ gcloud beta filestore volume-pools delete VOLUME_POOL_ID \
            --location=us-central1 \
            --project=PROJECT_ID
```

### gcloud beta filestore volume-pools describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`VOLUME_POOL_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta filestore volume-pools describe - describe a Filestore volume
        pool

SYNOPSIS
    gcloud beta filestore volume-pools describe
        (VOLUME_POOL : --location=LOCATION) [--endpoint-mode=ENDPOINT_MODE]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe the volume pool VOLUME_POOL_ID in us-central1, run:

        $ gcloud beta filestore volume-pools describe VOLUME_POOL_ID \
            --location=us-central1 \
            --project=PROJECT_ID
```

### gcloud beta filestore volume-pools list

```text
NAME
    gcloud beta filestore volume-pools list - list Filestore volume pools

SYNOPSIS
    gcloud beta filestore volume-pools list [--endpoint-mode=ENDPOINT_MODE]
        [--location=LOCATION] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list all volume pools in us-central1, run:

        $ gcloud beta filestore volume-pools list --location=us-central1

    To list volume pools in all locations, run:

        $ gcloud beta filestore volume-pools list
```

### gcloud beta filestore volume-pools volumes create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta filestore volume-pools volumes create - create a Filestore
        volume

SYNOPSIS
    gcloud beta filestore volume-pools volumes create
        (VOLUME : --location=LOCATION --volume-pool=VOLUME_POOL)
        [--endpoint-mode=ENDPOINT_MODE]
        [--ip-acl=[ip-ranges=IP_RANGES,[access-mode=ACCESS_MODE],
          [squash-mode=SQUASH_MODE],
          [anon-uid=ANON_UID],[anon-gid=ANON_GID],...]] [--quota=QUOTA]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create a volume named my-volume in the volume pool my-pool in
    us-central1 that is readable and writable from 10.0.0.0/24, run:

        $ gcloud beta filestore volume-pools volumes create my-volume \
            --volume-pool=my-pool --location=us-central1 \
            --ip-acl=ip-ranges=10.0.0.0/24,access-mode=read-write \
            --project=PROJECT_ID
```

### gcloud beta filestore volume-pools volumes delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`VOLUME_ID`, `VOLUME_POOL_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta filestore volume-pools volumes delete - delete a Filestore
        volume

SYNOPSIS
    gcloud beta filestore volume-pools volumes delete
        (VOLUME : --location=LOCATION --volume-pool=VOLUME_POOL)
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete the volume VOLUME_ID in the volume pool VOLUME_POOL_ID in us-central1,
    run:

        $ gcloud beta filestore volume-pools volumes delete VOLUME_ID \
            --volume-pool=VOLUME_POOL_ID --location=us-central1 \
            --project=PROJECT_ID
```

### gcloud beta filestore volume-pools volumes describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`VOLUME_ID`, `VOLUME_POOL_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta filestore volume-pools volumes describe - describe a Filestore
        volume

SYNOPSIS
    gcloud beta filestore volume-pools volumes describe
        (VOLUME : --location=LOCATION --volume-pool=VOLUME_POOL)
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe the volume VOLUME_ID in the volume pool VOLUME_POOL_ID in us-central1,
    run:

        $ gcloud beta filestore volume-pools volumes describe VOLUME_ID \
            --volume-pool=VOLUME_POOL_ID --location=us-central1 \
            --project=PROJECT_ID
```

### gcloud beta filestore volume-pools volumes freeze

Adapted (not in the official docs): in this help text, the `freeze` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`VOLUME_ID`, `VOLUME_POOL_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta filestore volume-pools volumes freeze - freeze a Filestore
        volume

SYNOPSIS
    gcloud beta filestore volume-pools volumes freeze
        (VOLUME : --location=LOCATION --volume-pool=VOLUME_POOL)
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To freeze the volume VOLUME_ID in the volume pool VOLUME_POOL_ID in us-central1,
    run:

        $ gcloud beta filestore volume-pools volumes freeze VOLUME_ID \
            --volume-pool=VOLUME_POOL_ID --location=us-central1 \
            --project=PROJECT_ID
```

### gcloud beta filestore volume-pools volumes list

```text
NAME
    gcloud beta filestore volume-pools volumes list - list Filestore volumes

SYNOPSIS
    gcloud beta filestore volume-pools volumes list
        (--volume-pool=VOLUME_POOL : --location=LOCATION)
        [--endpoint-mode=ENDPOINT_MODE] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list all volumes in the volume pool my-pool in us-central1, run:

        $ gcloud beta filestore volume-pools volumes list \
            --volume-pool=my-pool --location=us-central1
```

### gcloud beta filestore volume-pools volumes restore

Adapted (not in the official docs): in this help text, the `restore` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`VOLUME_ID`, `VOLUME_POOL_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta filestore volume-pools volumes restore - restore a Filestore
        backup into a new volume

SYNOPSIS
    gcloud beta filestore volume-pools volumes restore
        (VOLUME : --location=LOCATION --volume-pool=VOLUME_POOL)
        --source-backup=SOURCE_BACKUP [--async] [--endpoint-mode=ENDPOINT_MODE]
        [--ip-acl=[ip-ranges=IP_RANGES,[access-mode=ACCESS_MODE],
          [squash-mode=SQUASH_MODE],
          [anon-uid=ANON_UID],[anon-gid=ANON_GID],...]] [--quota=QUOTA]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To restore the backup my-backup into a new volume named VOLUME_ID in the
    volume pool VOLUME_POOL_ID in us-central1, run:

        $ gcloud beta filestore volume-pools volumes restore VOLUME_ID \
            --volume-pool=VOLUME_POOL_ID --location=us-central1 \
            --source-backup=my-backup \
            --ip-acl=ip-ranges=10.0.0.0/24,access-mode=read-write \
            --project=PROJECT_ID
```

### gcloud beta filestore volume-pools volumes unfreeze

Adapted (not in the official docs): in this help text, the `unfreeze` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`VOLUME_ID`, `VOLUME_POOL_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta filestore volume-pools volumes unfreeze - unfreeze a COLD
        Filestore volume

SYNOPSIS
    gcloud beta filestore volume-pools volumes unfreeze
        (VOLUME : --location=LOCATION --volume-pool=VOLUME_POOL) [--async]
        [--endpoint-mode=ENDPOINT_MODE]
        [--ip-acl=[ip-ranges=IP_RANGES,[access-mode=ACCESS_MODE],
          [squash-mode=SQUASH_MODE],
          [anon-uid=ANON_UID],[anon-gid=ANON_GID],...]] [--quota=QUOTA]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To unfreeze the volume VOLUME_ID in the volume pool VOLUME_POOL_ID in us-central1
    and let the service restore its access rules, run:

        $ gcloud beta filestore volume-pools volumes unfreeze VOLUME_ID \
            --volume-pool=VOLUME_POOL_ID --location=us-central1 \
            --project=PROJECT_ID

    To unfreeze the volume, grow its quota to 4 GiB, and allow read-write
    access from 10.0.0.0/24, run:

        $ gcloud beta filestore volume-pools volumes unfreeze VOLUME_ID \
            --volume-pool=VOLUME_POOL_ID --location=us-central1 --quota=4GiB \
            --ip-acl=ip-ranges=10.0.0.0/24,access-mode=read-write \
            --project=PROJECT_ID
```

### gcloud beta filestore volume-pools volumes update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`VOLUME_ID`, `VOLUME_POOL_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta filestore volume-pools volumes update - update a Filestore
        volume

SYNOPSIS
    gcloud beta filestore volume-pools volumes update
        (VOLUME : --location=LOCATION --volume-pool=VOLUME_POOL)
        (--clear-ip-acls
          | --ip-acl=[ip-ranges=IP_RANGES,[access-mode=ACCESS_MODE],
          [squash-mode=SQUASH_MODE],
          [anon-uid=ANON_UID],[anon-gid=ANON_GID],...] | --quota=QUOTA)
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To grow the quota of the volume VOLUME_ID in the volume pool VOLUME_POOL_ID in
    us-central1 to 4 GiB, run:

        $ gcloud beta filestore volume-pools volumes update VOLUME_ID \
            --volume-pool=VOLUME_POOL_ID --location=us-central1 --quota=4GiB \
            --project=PROJECT_ID

    To replace the IP ACLs of the volume, or to activate a WARM volume, run:

        $ gcloud beta filestore volume-pools volumes update VOLUME_ID \
            --volume-pool=VOLUME_POOL_ID --location=us-central1 \
            --ip-acl=ip-ranges=10.0.1.0/24,access-mode=read-only \
            --project=PROJECT_ID

    To remove all IP ACLs from the volume, run:

        $ gcloud beta filestore volume-pools volumes update VOLUME_ID \
            --volume-pool=VOLUME_POOL_ID --location=us-central1 --clear-ip-acls \
            --project=PROJECT_ID
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta filestore volume-pools create` | `VOLUME_POOL` | POSITIONAL ARGUMENTS | ID of the volume pool or fully qualified identifier for the volume pool. |
| `gcloud beta filestore volume-pools create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the Filestore volume pool. |
| `gcloud beta filestore volume-pools create` | `--network=NETWORK` | REQUIRED FLAGS | VPC network to attach the volume pool to through Private Service Connect. |
| `gcloud beta filestore volume-pools create` | `--active-volume-iops=ACTIVE_VOLUME_IOPS` | OPTIONAL FLAGS | Number of IOPS provisioned for each active volume in the pool. |
| `gcloud beta filestore volume-pools create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud beta filestore volume-pools create` | `--auto-freeze-delay=AUTO_FREEZE_DELAY` | OPTIONAL FLAGS | How long a volume stays WARM after it is deactivated before it is automatically frozen (moved to COLD), for example 12h or 3d. |
| `gcloud beta filestore volume-pools create` | `--default-volume-quota=DEFAULT_VOLUME_QUOTA` | OPTIONAL FLAGS | Default quota for each volume in the pool, for example 512MiB or 1GiB. |
| `gcloud beta filestore volume-pools create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | Description of the volume pool. |
| `gcloud beta filestore volume-pools create` | `--endpoint-mode=ENDPOINT_MODE` | OPTIONAL FLAGS | Specifies endpoint mode for a given command. |
| `gcloud beta filestore volume-pools create` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud beta filestore volume-pools delete` | `VOLUME_POOL` | POSITIONAL ARGUMENTS | ID of the volume pool or fully qualified identifier for the volume pool. |
| `gcloud beta filestore volume-pools delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the Filestore volume pool. |
| `gcloud beta filestore volume-pools delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud beta filestore volume-pools delete` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud beta filestore volume-pools describe` | `VOLUME_POOL` | POSITIONAL ARGUMENTS | ID of the volume pool or fully qualified identifier for the volume pool. |
| `gcloud beta filestore volume-pools describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the Filestore volume pool. |
| `gcloud beta filestore volume-pools describe` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud beta filestore volume-pools list` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud beta filestore volume-pools list` | `--location=LOCATION` | FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud beta filestore volume-pools list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud beta filestore volume-pools list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud beta filestore volume-pools list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud beta filestore volume-pools list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud beta filestore volume-pools list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud beta filestore volume-pools volumes create` | `VOLUME` | POSITIONAL ARGUMENTS | ID of the volume or fully qualified identifier for the volume. |
| `gcloud beta filestore volume-pools volumes create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the Filestore volume. |
| `gcloud beta filestore volume-pools volumes create` | `--volume-pool=VOLUME_POOL` | POSITIONAL ARGUMENTS | The Filestore volume pool of the volume. |
| `gcloud beta filestore volume-pools volumes create` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud beta filestore volume-pools volumes create` | `--ip-acl=[ip-ranges=IP_RANGES,[access-mode=ACCESS_MODE],[squash-mode=SQUASH_MODE],[anon-uid=ANON_UID],[anon-gid=ANON_GID],...]` | FLAGS | An IP ACL for the volume. |
| `gcloud beta filestore volume-pools volumes create` | `--quota=QUOTA` | FLAGS | Maximum size of the volume, for example 512MiB or 10GiB. |
| `gcloud beta filestore volume-pools volumes delete` | `VOLUME` | POSITIONAL ARGUMENTS | ID of the volume or fully qualified identifier for the volume. |
| `gcloud beta filestore volume-pools volumes delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the Filestore volume. |
| `gcloud beta filestore volume-pools volumes delete` | `--volume-pool=VOLUME_POOL` | POSITIONAL ARGUMENTS | The Filestore volume pool of the volume. |
| `gcloud beta filestore volume-pools volumes delete` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud beta filestore volume-pools volumes describe` | `VOLUME` | POSITIONAL ARGUMENTS | ID of the volume or fully qualified identifier for the volume. |
| `gcloud beta filestore volume-pools volumes describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the Filestore volume. |
| `gcloud beta filestore volume-pools volumes describe` | `--volume-pool=VOLUME_POOL` | POSITIONAL ARGUMENTS | The Filestore volume pool of the volume. |
| `gcloud beta filestore volume-pools volumes describe` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud beta filestore volume-pools volumes freeze` | `VOLUME` | POSITIONAL ARGUMENTS | ID of the volume or fully qualified identifier for the volume. |
| `gcloud beta filestore volume-pools volumes freeze` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the Filestore volume. |
| `gcloud beta filestore volume-pools volumes freeze` | `--volume-pool=VOLUME_POOL` | POSITIONAL ARGUMENTS | The Filestore volume pool of the volume. |
| `gcloud beta filestore volume-pools volumes freeze` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud beta filestore volume-pools volumes list` | `--volume-pool=VOLUME_POOL` | REQUIRED FLAGS | ID of the volume pool or fully qualified identifier for the volume pool. |
| `gcloud beta filestore volume-pools volumes list` | `--location=LOCATION` | REQUIRED FLAGS | The location of the Filestore volume pool. |
| `gcloud beta filestore volume-pools volumes list` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud beta filestore volume-pools volumes list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud beta filestore volume-pools volumes list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud beta filestore volume-pools volumes list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud beta filestore volume-pools volumes list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud beta filestore volume-pools volumes list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud beta filestore volume-pools volumes restore` | `VOLUME` | POSITIONAL ARGUMENTS | ID of the volume or fully qualified identifier for the volume. |
| `gcloud beta filestore volume-pools volumes restore` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the Filestore volume. |
| `gcloud beta filestore volume-pools volumes restore` | `--volume-pool=VOLUME_POOL` | POSITIONAL ARGUMENTS | The Filestore volume pool of the volume. |
| `gcloud beta filestore volume-pools volumes restore` | `--source-backup=SOURCE_BACKUP` | REQUIRED FLAGS | The Filestore backup to restore. |
| `gcloud beta filestore volume-pools volumes restore` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud beta filestore volume-pools volumes restore` | `--endpoint-mode=ENDPOINT_MODE` | OPTIONAL FLAGS | Specifies endpoint mode for a given command. |
| `gcloud beta filestore volume-pools volumes restore` | `--ip-acl=[ip-ranges=IP_RANGES,[access-mode=ACCESS_MODE],[squash-mode=SQUASH_MODE],[anon-uid=ANON_UID],[anon-gid=ANON_GID],...]` | OPTIONAL FLAGS | An IP ACL for the volume. |
| `gcloud beta filestore volume-pools volumes restore` | `--quota=QUOTA` | OPTIONAL FLAGS | Target storage quota for the restored volume, for example 512MiB or 10GiB. |
| `gcloud beta filestore volume-pools volumes unfreeze` | `VOLUME` | POSITIONAL ARGUMENTS | ID of the volume or fully qualified identifier for the volume. |
| `gcloud beta filestore volume-pools volumes unfreeze` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the Filestore volume. |
| `gcloud beta filestore volume-pools volumes unfreeze` | `--volume-pool=VOLUME_POOL` | POSITIONAL ARGUMENTS | The Filestore volume pool of the volume. |
| `gcloud beta filestore volume-pools volumes unfreeze` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud beta filestore volume-pools volumes unfreeze` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud beta filestore volume-pools volumes unfreeze` | `--ip-acl=[ip-ranges=IP_RANGES,[access-mode=ACCESS_MODE],[squash-mode=SQUASH_MODE],[anon-uid=ANON_UID],[anon-gid=ANON_GID],...]` | FLAGS | An IP ACL for the volume. |
| `gcloud beta filestore volume-pools volumes unfreeze` | `--quota=QUOTA` | FLAGS | New storage quota when unfreezing the volume, for example 4GiB. |
| `gcloud beta filestore volume-pools volumes update` | `VOLUME` | POSITIONAL ARGUMENTS | ID of the volume or fully qualified identifier for the volume. |
| `gcloud beta filestore volume-pools volumes update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the Filestore volume. |
| `gcloud beta filestore volume-pools volumes update` | `--volume-pool=VOLUME_POOL` | POSITIONAL ARGUMENTS | The Filestore volume pool of the volume. |
| `gcloud beta filestore volume-pools volumes update` | `--clear-ip-acls` | REQUIRED FLAGS | Remove all IP ACLs from a HOT volume. |
| `gcloud beta filestore volume-pools volumes update` | `--ip-acl=[ip-ranges=IP_RANGES,[access-mode=ACCESS_MODE],[squash-mode=SQUASH_MODE],[anon-uid=ANON_UID],[anon-gid=ANON_GID],...]` | REQUIRED FLAGS | An IP ACL for the volume. |
| `gcloud beta filestore volume-pools volumes update` | `--quota=QUOTA` | REQUIRED FLAGS | New maximum size of the volume, for example 4GiB. |
| `gcloud beta filestore volume-pools volumes update` | `--endpoint-mode=ENDPOINT_MODE` | OPTIONAL FLAGS | Specifies endpoint mode for a given command. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `freeze` / `restore` / `unfreeze` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`VOLUME_ID`, `VOLUME_POOL_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: beta.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/filestore/volume-pools (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
