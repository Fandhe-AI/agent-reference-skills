---
source: https://docs.cloud.google.com/sdk/gcloud/reference/design-center/spaces/shared-templates/describe
---

# gcloud design-center spaces shared-templates describe

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud design-center spaces shared-templates describe

Adapted (not in the official docs): in this help text, example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud design-center spaces shared-templates describe - describe a shared
        template

SYNOPSIS
    gcloud design-center spaces shared-templates describe SHARED_TEMPLATE
        [--location=LOCATION]
        [--google-catalog | --project=PROJECT --space=SPACE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a shared template.

EXAMPLES
    To describe the shared template my-shared-template in space my-space,
    project my-project and location us-central1, run:

        $ gcloud design-center spaces shared-templates describe \
            my-shared-template --space=my-space --project=my-project \
            --location=us-central1

    Or run:

        $ gcloud design-center spaces shared-templates describe \
            projects/my-project/locations/us-central1/spaces/my-space/sharedTemplates/my-shared-template

    To describe a shared template google-template from the Google Catalog and
    location us-central1, run:

        $ gcloud design-center spaces shared-templates describe \
            google-template --google-catalog --location=us-central1

POSITIONAL ARGUMENTS
     SHARED_TEMPLATE
        ID of the sharedTemplate or fully qualified identifier for the
        sharedTemplate. Format:
        projects/$project/locations/$location/spaces/$space/sharedTemplates/$sharedTemplate
        To set the shared_template attribute:
        * provide the fully qualified identifier shared_template on the
          command line;
        * provide the argument shared_template which represents the shared
          template id and the other arguments --location, --project, --space or
          --google-catalog on the command line.

FLAGS
     --location=LOCATION
        The location id of the sharedTemplate resource.

        To set the location attribute:
        * provide the argument shared_template on the command line with a
          fully specified name;
        * provide the argument --location on the command line.

     At most one of these can be specified:

       --google-catalog
          If provided, describes a shared template from the Google Catalog.
          This sets the project to "gcpdesigncenter" and space to
          "googlespace".

       Or at least one of these can be specified:

         Specify --project and --space for custom shared templates.

         --project=PROJECT
            The project id of the sharedTemplate resource.

            To set the project attribute:
            - provide the argument shared_template on the command line with a
              fully specified name;
            - provide the argument --project on the command line;
            - set the property core/project.

         --space=SPACE
            The space id of the sharedTemplate resource.

            To set the space attribute:
            - provide the argument shared_template on the command line with a
              fully specified name;
            - provide the argument --space on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the designcenter/v1 API. The full documentation for this
    API can be found at: http://cloud.google.com/application-design-center/docs

NOTES
    This variant is also available:

        $ gcloud alpha design-center spaces shared-templates describe
```

### gcloud alpha design-center spaces shared-templates describe

```text
NAME
    gcloud alpha design-center spaces shared-templates describe - describe a
        shared template

SYNOPSIS
    gcloud alpha design-center spaces shared-templates describe SHARED_TEMPLATE
        [--location=LOCATION]
        [--google-catalog | --project=PROJECT --space=SPACE]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud design-center spaces shared-templates describe` | `SHARED_TEMPLATE` | POSITIONAL ARGUMENTS | ID of the sharedTemplate or fully qualified identifier for the sharedTemplate. |
| `gcloud design-center spaces shared-templates describe` | `--location=LOCATION` | FLAGS | The location id of the sharedTemplate resource. |
| `gcloud design-center spaces shared-templates describe` | `--google-catalog` | FLAGS | If provided, describes a shared template from the Google Catalog. |
| `gcloud design-center spaces shared-templates describe` | `--project=PROJECT` | FLAGS | The project id of the sharedTemplate resource. |
| `gcloud design-center spaces shared-templates describe` | `--space=SPACE` | FLAGS | The space id of the sharedTemplate resource. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/design-center/spaces/shared-templates/describe (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
