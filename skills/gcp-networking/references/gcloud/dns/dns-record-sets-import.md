---
source: https://docs.cloud.google.com/sdk/gcloud/reference/dns/record-sets/import
---

# gcloud dns record-sets import

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud dns record-sets import

Adapted (not in the official docs): in this help text, the `import` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dns record-sets import - import record-sets into your managed-zone

SYNOPSIS
    gcloud dns record-sets import RECORDS_FILE --zone=ZONE, -z ZONE
        [--delete-all-existing] [--location=LOCATION] [--replace-origin-ns]
        [--skip-soa-update] [--zone-file-format] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command imports record-sets contained within the specified record-sets
    file into your managed-zone. Note that NS records for the origin of the
    zone and the SOA NS field are not imported since name-servers are managed
    by Cloud DNS. By default, record-sets cannot be imported if there are any
    conflicts. A conflict exists if an existing record-set has the same name
    and type as a record-set that is being imported. In contrast, if the
    --delete-all-existing flag is used, the imported record-sets will replace
    all the records-sets currently in the managed-zone.

EXAMPLES
    To import record-sets from a yaml record-sets file, run:

        $ gcloud dns record-sets import YAML_RECORDS_FILE --zone=MANAGED_ZONE \
            --project=PROJECT_ID

    To import record-sets from a zone file, run:

        $ gcloud dns record-sets import ZONE_FILE --zone-file-format \
            --zone=MANAGED_ZONE \
            --project=PROJECT_ID

    To replace all the record-sets in your zone with records from a yaml file,
    run:

        $ gcloud dns record-sets import YAML_RECORDS_FILE \
            --delete-all-existing --zone=MANAGED_ZONE \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     RECORDS_FILE
        File from which record-sets should be imported. For examples of
        YAML-formatted and BIND zone-formatted records files, refer to
        https://cloud.google.com/dns/records#importing_and_exporting_record_sets

REQUIRED FLAGS
     --zone=ZONE, -z ZONE
        Name of the managed zone whose record sets you want to manage.

OPTIONAL FLAGS
     --delete-all-existing
        Indicates that all existing record-sets should be deleted before
        importing the record-sets in the records-file.

     --location=LOCATION
        Specifies the desired service location the request is sent to. Defaults
        to Cloud DNS global service. Use --location=global if you want to
        target the global service.

     --replace-origin-ns
        Indicates that NS records for the origin of a zone should be imported
        if defined

     --skip-soa-update
        Skip incrementing the serial number of the SOA record when making
        changes to the record-sets.

     --zone-file-format
        Indicates that the input records-file is in BIND zone format. If
        omitted, indicates that the records-file is in YAML format.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha dns record-sets import

        $ gcloud beta dns record-sets import
```

### gcloud beta dns record-sets import

```text
NAME
    gcloud beta dns record-sets import - import record-sets into your
        managed-zone

SYNOPSIS
    gcloud beta dns record-sets import RECORDS_FILE --zone=ZONE, -z ZONE
        [--delete-all-existing] [--location=LOCATION] [--replace-origin-ns]
        [--skip-soa-update] [--zone-file-format] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dns record-sets import

```text
NAME
    gcloud alpha dns record-sets import - import record-sets into your
        managed-zone

SYNOPSIS
    gcloud alpha dns record-sets import RECORDS_FILE --zone=ZONE, -z ZONE
        [--delete-all-existing] [--location=LOCATION] [--replace-origin-ns]
        [--skip-soa-update] [--zone-file-format] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud dns record-sets import` | `RECORDS_FILE` | POSITIONAL ARGUMENTS | File from which record-sets should be imported. |
| `gcloud dns record-sets import` | `--zone=ZONE, -z ZONE` | REQUIRED FLAGS | Name of the managed zone whose record sets you want to manage. |
| `gcloud dns record-sets import` | `--delete-all-existing` | OPTIONAL FLAGS | Indicates that all existing record-sets should be deleted before importing the record-sets in the records-file. |
| `gcloud dns record-sets import` | `--location=LOCATION` | OPTIONAL FLAGS | Specifies the desired service location the request is sent to. |
| `gcloud dns record-sets import` | `--replace-origin-ns` | OPTIONAL FLAGS | Indicates that NS records for the origin of a zone should be imported if defined |
| `gcloud dns record-sets import` | `--skip-soa-update` | OPTIONAL FLAGS | Skip incrementing the serial number of the SOA record when making changes to the record-sets. |
| `gcloud dns record-sets import` | `--zone-file-format` | OPTIONAL FLAGS | Indicates that the input records-file is in BIND zone format. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `import` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/dns/record-sets/import (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
