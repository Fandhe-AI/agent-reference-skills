---
source: https://docs.cloud.google.com/sdk/gcloud/reference/dns/record-sets/export
---

# gcloud dns record-sets export

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud dns record-sets export

Adapted (not in the official docs): in this help text, the `export` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dns record-sets export - export your record-sets into a file

SYNOPSIS
    gcloud dns record-sets export RECORDS_FILE --zone=ZONE, -z ZONE
        [--location=LOCATION] [--zone-file-format] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command exports the record-sets contained within the specified
    managed-zone into a file. The formats you can export to are YAML records
    format (default) and BIND zone file format.

EXAMPLES
    To export record-sets into a yaml file, run:

        $ gcloud dns record-sets export records.yaml --zone=examplezonename \
            --project=PROJECT_ID

    To export record-sets into a BIND zone formatted file instead, run:

        $ gcloud dns record-sets export pathto.zonefile \
            --zone=examplezonename --zone-file-format \
            --project=PROJECT_ID

    Similarly, to import record-sets into a BIND zone formatted zone file, run:

        $ gcloud dns record-sets import pathto.zonefile --zone-file-format \
            --zone=examplezonename \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     RECORDS_FILE
        File to which record-sets should be exported.

REQUIRED FLAGS
     --zone=ZONE, -z ZONE
        Name of the managed zone whose record sets you want to manage.

OPTIONAL FLAGS
     --location=LOCATION
        Specifies the desired service location the request is sent to. Defaults
        to Cloud DNS global service. Use --location=global if you want to
        target the global service.

     --zone-file-format
        Indicates that records-file should be in the zone file format. When
        using this flag, expect the record-set to be exported to a BIND zone
        formatted file. If you omit this flag, the record-set is exported into
        a YAML formatted records file. Note, this format flag determines the
        format of the output recorded in the records-file; it is different from
        the global --format flag which affects console output alone.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha dns record-sets export

        $ gcloud beta dns record-sets export
```

### gcloud beta dns record-sets export

```text
NAME
    gcloud beta dns record-sets export - export your record-sets into a file

SYNOPSIS
    gcloud beta dns record-sets export RECORDS_FILE --zone=ZONE, -z ZONE
        [--location=LOCATION] [--zone-file-format] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dns record-sets export

```text
NAME
    gcloud alpha dns record-sets export - export your record-sets into a file

SYNOPSIS
    gcloud alpha dns record-sets export RECORDS_FILE --zone=ZONE, -z ZONE
        [--location=LOCATION] [--zone-file-format] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud dns record-sets export` | `RECORDS_FILE` | POSITIONAL ARGUMENTS | File to which record-sets should be exported. |
| `gcloud dns record-sets export` | `--zone=ZONE, -z ZONE` | REQUIRED FLAGS | Name of the managed zone whose record sets you want to manage. |
| `gcloud dns record-sets export` | `--location=LOCATION` | OPTIONAL FLAGS | Specifies the desired service location the request is sent to. |
| `gcloud dns record-sets export` | `--zone-file-format` | OPTIONAL FLAGS | Indicates that records-file should be in the zone file format. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `export` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/dns/record-sets/export (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
