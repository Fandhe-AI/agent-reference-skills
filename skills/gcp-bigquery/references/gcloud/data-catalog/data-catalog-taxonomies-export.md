---
source: https://docs.cloud.google.com/sdk/gcloud/reference/data-catalog/taxonomies/export
---

# gcloud data-catalog taxonomies export

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud data-catalog taxonomies export

Adapted (not in the official docs): in this help text, the `export` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud data-catalog taxonomies export - export a list of taxonomies from a
        certain project

SYNOPSIS
    gcloud data-catalog taxonomies export TAXONOMIES --location=LOCATION
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Export a list of taxonomies from a certain project.

EXAMPLES
    To export 'TAXONOMY1' and 'TAXONOMY2' from your project within location
    LOCATION and render the export on the command line:

        $ gcloud data-catalog taxonomies export "TAXONOMY1,TAXONOMY2" \
            --location=LOCATION \
            --project=PROJECT_ID

    To export 'TAXONOMY1' and 'TAXONOMY2' from your project within location
    LOCATION and store the export into a file "/path/file.yaml":

        $ gcloud data-catalog taxonomies export "TAXONOMY1,TAXONOMY2" \
            --location=LOCATION > /path/file.yaml \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     TAXONOMIES
        List of taxonomies to bring.

REQUIRED FLAGS
     Location resource - Location to export taxonomies from. This represents a
     Cloud resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --location=LOCATION
          ID of the location or fully qualified identifier for the location.

          To set the location attribute:
          + provide the argument --location on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha data-catalog taxonomies export

        $ gcloud beta data-catalog taxonomies export
```

### gcloud beta data-catalog taxonomies export

```text
NAME
    gcloud beta data-catalog taxonomies export - export a list of taxonomies
        from a certain project

SYNOPSIS
    gcloud beta data-catalog taxonomies export TAXONOMIES --location=LOCATION
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha data-catalog taxonomies export

```text
NAME
    gcloud alpha data-catalog taxonomies export - export a list of taxonomies
        from a certain project

SYNOPSIS
    gcloud alpha data-catalog taxonomies export TAXONOMIES --location=LOCATION
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud data-catalog taxonomies export` | `TAXONOMIES` | POSITIONAL ARGUMENTS | List of taxonomies to bring. |
| `gcloud data-catalog taxonomies export` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `export` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Not deprecated: the commands on this page manage Policy Tag Manager taxonomies and policy tags; the Data Catalog deprecations page lists Data Catalog with deprecated date "February 3, 2025" and shutdown date "June 1, 2026", and says "This deprecation applies to Data Catalog metadata search and cataloging features (such as custom entries, entry groups, and tag templates). The Policy Tag Manager service (taxonomies and policy tags), which is used for column-level access control and dynamic data masking in BigQuery, isn't deprecated and continues to be served under the `datacatalog.googleapis.com` API endpoint. The `datacatalog.googleapis.com` API must remain enabled for projects that use BigQuery policy tags."; for metadata search and cataloging it points to Knowledge Catalog (https://docs.cloud.google.com/dataplex/docs/transition-to-dataplex-catalog) (https://docs.cloud.google.com/data-catalog/docs/deprecations, retrieved 2026-11-19).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/data-catalog/taxonomies/export (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
