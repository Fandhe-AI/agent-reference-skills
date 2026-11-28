---
source: https://docs.cloud.google.com/sdk/gcloud/reference/metastore/services/delete
---

# gcloud metastore services delete

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud metastore services delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud metastore services delete - delete one or more Dataproc Metastore
        services

SYNOPSIS
    gcloud metastore services delete
        (SERVICES [SERVICES ...] : --location=LOCATION) [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    If run asynchronously with --async, exits after printing one or more
    operation names that can be used to poll the status of the deletion(s) via:

        gcloud metastore operations describe

EXAMPLES
    To delete a Dataproc Metastore service with the name my-metastore-service
    in location us-central1, run:

        $ gcloud metastore services delete my-metastore-service \
            --location=us-central1 \
            --project=PROJECT_ID

    To delete multiple Dataproc Metastore services with the name service-1 and
    service-2 in the same location us-central1, run:

        $ gcloud metastore services delete service-1 service-2 \
            --location=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Service resource - The services to delete. The arguments in this group can
     be used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument services on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       SERVICES [SERVICES ...]
          IDs of the services or fully qualified identifiers for the services.

          To set the service attribute:
          + provide the argument services on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location to which the services belongs.

          To set the location attribute:
          + provide the argument services on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property metastore/location.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha metastore services delete

        $ gcloud beta metastore services delete
```

### gcloud beta metastore services delete

```text
NAME
    gcloud beta metastore services delete - delete one or more Dataproc
        Metastore services

SYNOPSIS
    gcloud beta metastore services delete
        (SERVICES [SERVICES ...] : --location=LOCATION) [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha metastore services delete

```text
NAME
    gcloud alpha metastore services delete - delete one or more Dataproc
        Metastore services

SYNOPSIS
    gcloud alpha metastore services delete
        (SERVICES [SERVICES ...] : --location=LOCATION) [--async]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud metastore services delete` | `SERVICES [SERVICES ...]` | POSITIONAL ARGUMENTS | IDs of the services or fully qualified identifiers for the services. |
| `gcloud metastore services delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location to which the services belongs. |
| `gcloud metastore services delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-28); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-28) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `delete` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/metastore/services/delete (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
