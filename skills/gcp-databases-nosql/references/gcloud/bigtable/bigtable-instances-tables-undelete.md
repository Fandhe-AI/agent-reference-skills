---
source: https://docs.cloud.google.com/sdk/gcloud/reference/bigtable/instances/tables/undelete
---

# gcloud bigtable instances tables undelete

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud bigtable instances tables undelete

Adapted (not in the official docs): in this help text, the `undelete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`INSTANCE_ID`, `TABLE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud bigtable instances tables undelete - undelete a previously deleted
        Cloud Bigtable table

SYNOPSIS
    gcloud bigtable instances tables undelete (TABLE : --instance=INSTANCE)
        [--async] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Undelete a previously deleted Cloud Bigtable table.

EXAMPLES
    To undelete the table TABLE_ID in instance INSTANCE_ID, run:

        $ gcloud bigtable instances tables undelete TABLE_ID \
            --instance=INSTANCE_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Table resource - Cloud Bigtable table to undelete. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument table on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       TABLE
          ID of the table or fully qualified identifier for the table.

          To set the table attribute:
          + provide the argument table on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --instance=INSTANCE
          Name of the Bigtable instance.

          To set the instance attribute:
          + provide the argument table on the command line with a fully
            specified name;
          + provide the argument --instance on the command line.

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

API REFERENCE
    This command uses the bigtableadmin/v2 API. The full documentation for this
    API can be found at: https://cloud.google.com/bigtable/

NOTES
    These variants are also available:

        $ gcloud alpha bigtable instances tables undelete

        $ gcloud beta bigtable instances tables undelete
```

### gcloud beta bigtable instances tables undelete

```text
NAME
    gcloud beta bigtable instances tables undelete - undelete a previously
        deleted Cloud Bigtable table

SYNOPSIS
    gcloud beta bigtable instances tables undelete
        (TABLE : --instance=INSTANCE) [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha bigtable instances tables undelete

```text
NAME
    gcloud alpha bigtable instances tables undelete - undelete a previously
        deleted Cloud Bigtable table

SYNOPSIS
    gcloud alpha bigtable instances tables undelete
        (TABLE : --instance=INSTANCE) [--async] [GCLOUD_WIDE_FLAG ...]
```

## Notes

- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `undelete` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`INSTANCE_ID`, `TABLE_ID`), also in their descriptions.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/bigtable/instances/tables/undelete (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
