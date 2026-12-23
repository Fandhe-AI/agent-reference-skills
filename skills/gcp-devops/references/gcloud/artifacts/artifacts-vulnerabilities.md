---
source: https://docs.cloud.google.com/sdk/gcloud/reference/artifacts/vulnerabilities
---

# gcloud artifacts vulnerabilities

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud artifacts vulnerabilities list

Adapted (not in the official docs): in this help text, example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud artifacts vulnerabilities list - command for listing
        vulnerabilities. To see all fields, use --format=json

SYNOPSIS
    gcloud artifacts vulnerabilities list ARTIFACT_URI [--location=LOCATION]
        [--occurrence-filter=OCCURRENCE_FILTER] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Command for listing vulnerabilities. To see all fields, use --format=json.

EXAMPLES
    To list vulnerabilities for an artifact, run:

        $ gcloud artifacts vulnerabilities list \
            us-east1-docker.pkg.dev/project123/repository123/someimage@sha256:49765698074d6d7baa82f

POSITIONAL ARGUMENTS
     ARTIFACT_URI
        An URI identifying a container image or package in Artifact Registry or
        Google Cloud Registry.

FLAGS
     --location=LOCATION
        If specified, all requests to Artifact Analysis for occurrences will go
        to location specified

     --occurrence-filter=OCCURRENCE_FILTER
        A filter for the occurrences which will be summarized. See link for
        officially supported filters:
        https://cloud.google.com/container-analysis/docs/os-scanning-automatically#filtering

LIST COMMAND FLAGS
     --filter=EXPRESSION
        Apply a Boolean filter EXPRESSION to each resource item to be listed.
        If the expression evaluates True, then that item is listed. For more
        details and examples of filter expressions, run $ gcloud topic filters.
        This flag interacts with other flags that are applied in this order:
        --flatten, --sort-by, --filter, --limit.

     --limit=LIMIT
        Maximum number of resources to list. The default is unlimited. This
        flag interacts with other flags that are applied in this order:
        --flatten, --sort-by, --filter, --limit.

     --page-size=PAGE_SIZE
        Some services group resource list output into pages. This flag
        specifies the maximum number of resources per page. The default is
        determined by the service if it supports paging, otherwise it is
        unlimited (no paging). Paging may be applied before or after --filter
        and --limit depending on the service.

     --sort-by=[FIELD,...]
        Comma-separated list of resource field key names to sort by. The
        default order is ascending. Prefix a field with ``~'' for descending
        order on that field. This flag interacts with other flags that are
        applied in this order: --flatten, --sort-by, --filter, --limit.

     --uri
        Print a list of resource URIs instead of the default output, and change
        the command output to a list of URIs. If this flag is used with
        --format, the formatting is applied on this URI list. To display URIs
        alongside other keys instead, use the uri() transform.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.
```

### gcloud artifacts vulnerabilities load-vex

Adapted (not in the official docs): in this help text, the `load-vex` example names the target project with the `PROJECT_ID` placeholder; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud artifacts vulnerabilities load-vex - load VEX data from a CSAF file
        into Artifact Analysis

SYNOPSIS
    gcloud artifacts vulnerabilities load-vex --source=SOURCE --uri=URI
        [--location=LOCATION] [--project=PROJECT] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Command loads VEX data from a Common Security Advisory Framework (CSAF)
    file into Artifact Analysis as VulnerabilityAssessment Notes. VEX data
    tells Artifact Analysis whether vulnerabilities are relevant and how.

EXAMPLES
    To load a CSAF security advisory file given an artifact in Artifact
    Registry and the file on disk, run:

        $ gcloud artifacts vulnerabilities load-vex \
        --uri=us-east1-docker.pkg.dev/PROJECT_ID/repository123/someimage@sha256:49765698074d6d7baa82f --source=/path/to/vex/file \
        --project=PROJECT_ID

    To load a CSAF security advisory file given an artifact with a tag and a
    file on disk, run:

        $ gcloud artifacts vulnerabilities load-vex \
        --uri=us-east1-docker.pkg.dev/PROJECT_ID/repository123/someimage:latest --source=/path/to/vex/file \
        --project=PROJECT_ID

REQUIRED FLAGS
     --source=SOURCE
        The path of the VEX file.

     --uri=URI
        The path of the artifact in Artifact Registry. A 'gcr.io' image can
        also be used if redirection is enabled in Artifact Registry. Make sure
        'artifactregistry.projectsettings.get' permission is granted to the
        current gcloud user to verify the redirection status.

OPTIONAL FLAGS
     --location=LOCATION
        If specified, all requests to Artifact Analysis for occurrences will go
        to location specified

     --project=PROJECT
        The parent project to load security advisory into.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud artifacts vulnerabilities list` | `ARTIFACT_URI` | POSITIONAL ARGUMENTS | An URI identifying a container image or package in Artifact Registry or Google Cloud Registry. |
| `gcloud artifacts vulnerabilities list` | `--location=LOCATION` | FLAGS | If specified, all requests to Artifact Analysis for occurrences will go to location specified |
| `gcloud artifacts vulnerabilities list` | `--occurrence-filter=OCCURRENCE_FILTER` | FLAGS | A filter for the occurrences which will be summarized. |
| `gcloud artifacts vulnerabilities list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud artifacts vulnerabilities list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud artifacts vulnerabilities list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud artifacts vulnerabilities list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud artifacts vulnerabilities list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud artifacts vulnerabilities load-vex` | `--source=SOURCE` | REQUIRED FLAGS | The path of the VEX file. |
| `gcloud artifacts vulnerabilities load-vex` | `--uri=URI` | REQUIRED FLAGS | The path of the artifact in Artifact Registry. |
| `gcloud artifacts vulnerabilities load-vex` | `--location=LOCATION` | OPTIONAL FLAGS | If specified, all requests to Artifact Analysis for occurrences will go to location specified |
| `gcloud artifacts vulnerabilities load-vex` | `--project=PROJECT` | OPTIONAL FLAGS | The parent project to load security advisory into. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `load-vex` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/artifacts/vulnerabilities (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
