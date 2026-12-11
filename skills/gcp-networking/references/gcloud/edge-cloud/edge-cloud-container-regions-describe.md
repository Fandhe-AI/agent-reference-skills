---
source: https://docs.cloud.google.com/sdk/gcloud/reference/edge-cloud/container/regions/describe
---

# gcloud edge-cloud container regions describe

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud edge-cloud container regions describe

```text
NAME
    gcloud edge-cloud container regions describe - describe an Edge Container
        region (location)

SYNOPSIS
    gcloud edge-cloud container regions describe [LOCATION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe an Edge Container region (location).

EXAMPLES
    To display the metadata for the region us-central1, run:

        $ gcloud edge-cloud container regions describe us-central1

POSITIONAL ARGUMENTS
     Location resource - The region to describe. This represents a Cloud
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument location on the command line with a fully
        specified name;
      * set the property edge_container/location with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     [LOCATION]
        ID of the location or fully qualified identifier for the location.

        To set the location attribute:
        * provide the argument location on the command line;
        * set the property edge_container/location.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the edgecontainer/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/edge-cloud

NOTES
    This variant is also available:

        $ gcloud alpha edge-cloud container regions describe
```

### gcloud alpha edge-cloud container regions describe

```text
NAME
    gcloud alpha edge-cloud container regions describe - describe an Edge
        Container region (location)

SYNOPSIS
    gcloud alpha edge-cloud container regions describe [LOCATION]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud edge-cloud container regions describe` | `[LOCATION]` | POSITIONAL ARGUMENTS | ID of the location or fully qualified identifier for the location. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/edge-cloud/container/regions/describe (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
