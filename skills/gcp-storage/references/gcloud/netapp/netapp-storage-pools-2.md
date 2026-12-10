---
source: https://docs.cloud.google.com/sdk/gcloud/reference/netapp/storage-pools
---

# gcloud netapp storage-pools (part 2/2)

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha netapp storage-pools update

```text
NAME
    gcloud alpha netapp storage-pools update - update a Cloud NetApp Storage
        Pool

SYNOPSIS
    gcloud alpha netapp storage-pools update
        (STORAGE_POOL : --location=LOCATION)
        [--active-directory=ACTIVE_DIRECTORY]
        [--allow-auto-tiering=ALLOW_AUTO_TIERING] [--async]
        [--capacity=CAPACITY] [--description=DESCRIPTION]
        [--enable-hot-tier-auto-resize=ENABLE_HOT_TIER_AUTO_RESIZE]
        [--hot-tier-size=HOT_TIER_SIZE] [--qos-type=QOS_TYPE]
        [--replica-zone=REPLICA_ZONE] [--total-iops=TOTAL_IOPS]
        [--total-throughput=TOTAL_THROUGHPUT] [--update-labels=[KEY=VALUE,...]]
        [--zone=ZONE] [--clear-labels | --remove-labels=[KEY,...]]
        [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help text on this page has no EXAMPLES; the GA help and EXAMPLES are on [netapp-storage-pools-1.md](./netapp-storage-pools-1.md)); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; it also passes `--active-directory=ACTIVE_DIRECTORY`, the first update flag in the SYNOPSIS that takes a single value, as the field to change; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud alpha netapp storage-pools update STORAGE_POOL_ID \
    --location=LOCATION \
    --active-directory=ACTIVE_DIRECTORY \
    --project=PROJECT_ID
```

### gcloud alpha netapp storage-pools update-backup-config

```text
NAME
    gcloud alpha netapp storage-pools update-backup-config - update backup
        config of a volume in an ONTAP-mode Storage Pool

SYNOPSIS
    gcloud alpha netapp storage-pools update-backup-config
        (STORAGE_POOL : --location=LOCATION)
        --backup-config=[backup-policies=BACKUP-POLICIES],
          [backup-vault=BACKUP-VAULT],
          [enable-scheduled-backups=ENABLE-SCHEDULED-BACKUPS]
        --volume-uuid=VOLUME_UUID [--async] [GCLOUD_WIDE_FLAG ...]
```

## Notes

- Adapted from the official docs: the help of `gcloud alpha netapp storage-pools update` has no EXAMPLES in any release track on this page; this page adds a minimal example after its help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values), and `--project=PROJECT_ID`; optional arguments are left out. Before running `gcloud alpha netapp storage-pools update`, which change resources or send a request, check the target with the `describe` command of the same group where it exists, with the same project, location and ID as the change. The minimal example of `gcloud alpha netapp storage-pools update` also passes `--active-directory=ACTIVE_DIRECTORY`, the first update flag in the SYNOPSIS that takes a single value, as the field to change; use the update flags on this page for other fields.
- The alpha / beta commands on this page have GA versions; the help text and EXAMPLES of the GA commands (including their runnable forms) are on [netapp-storage-pools-1.md](./netapp-storage-pools-1.md).
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/netapp/storage-pools (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
