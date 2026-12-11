---
source: https://docs.cloud.google.com/sdk/gcloud/reference/design-center/spaces/applications/import-iac
---

# gcloud design-center spaces applications import-iac

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud design-center spaces applications import-iac

Adapted (not in the official docs): in this help text, the `import-iac` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`APPLICATION_ID`, `SPACE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud design-center spaces applications import-iac - import Infrastructure
        as Code (IaC) for an Application

SYNOPSIS
    gcloud design-center spaces applications import-iac
        (APPLICATION : --location=LOCATION --space=SPACE)
        (--gcs-uri=GCS_URI | --iac-module-from-file=PATH_TO_FILE)
        [--allow-partial-import] [--validate-iac] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Import Infrastructure as Code (IaC) for a Design Center Application.

EXAMPLES
    To import IaC from a Google Cloud Storage URI into the application APPLICATION_ID
    in space SPACE_ID and location us-central1, run:

        $ gcloud design-center spaces applications import-iac APPLICATION_ID \
            --location=us-central1 --space=SPACE_ID \
            --gcs-uri=gs://my-bucket/iac \
            --project=PROJECT_ID

    To import IaC from a local YAML file named iac_module.yaml into the
    application APPLICATION_ID in space SPACE_ID and location us-central1, run:

        $ gcloud design-center spaces applications import-iac APPLICATION_ID \
            --location=us-central1 --space=SPACE_ID \
            --iac-module-from-file=iac_module.yaml \
            --project=PROJECT_ID

    To import IaC from a Google Cloud Storage URI into the application APPLICATION_ID,
    allowing partial imports of valid edits, run:

        $ gcloud design-center spaces applications import-iac APPLICATION_ID \
            --location=us-central1 --space=SPACE_ID \
            --gcs-uri=gs://my-bucket/iac --allow-partial-import \
            --project=PROJECT_ID

    To import IaC from a local YAML file into the application APPLICATION_ID, allowing
    partial imports of valid edits, run:

        $ gcloud design-center spaces applications import-iac APPLICATION_ID \
            --location=us-central1 --space=SPACE_ID \
            --iac-module-from-file=iac_module.yaml --allow-partial-import \
            --project=PROJECT_ID

    To validate IaC from a Google Cloud Storage URI for the application APPLICATION_ID
    without importing, run:

        $ gcloud design-center spaces applications import-iac APPLICATION_ID \
            --location=us-central1 --space=SPACE_ID \
            --gcs-uri=gs://my-bucket/iac --validate-iac \
            --project=PROJECT_ID

    To validate IaC from a local YAML file for the application APPLICATION_ID without
    importing, run:

        $ gcloud design-center spaces applications import-iac APPLICATION_ID \
            --location=us-central1 --space=SPACE_ID \
            --iac-module-from-file=iac_module.yaml --validate-iac \
            --project=PROJECT_ID

    To validate IaC from a Google Cloud Storage URI for the application APPLICATION_ID
    and indicate that a future import should allow partial success, run:

        $ gcloud design-center spaces applications import-iac APPLICATION_ID \
            --location=us-central1 --space=SPACE_ID \
            --gcs-uri=gs://my-bucket/iac --validate-iac \
            --allow-partial-import \
            --project=PROJECT_ID

    To validate IaC from a local YAML file for the application APPLICATION_ID and
    indicate that a future import should allow partial success, run:

        $ gcloud design-center spaces applications import-iac APPLICATION_ID \
            --location=us-central1 --space=SPACE_ID \
            --iac-module-from-file=iac_module.yaml --validate-iac \
            --allow-partial-import \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Application resource - The application to import IaC into IaC. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument APPLICATION on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       APPLICATION
          ID of the application or fully qualified identifier for the
          application.

          To set the application attribute:
          + provide the argument APPLICATION on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The Cloud location for the application.

          To set the location attribute:
          + provide the argument APPLICATION on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --space=SPACE
          The ID of the space.

          To set the space attribute:
          + provide the argument APPLICATION on the command line with a fully
            specified name;
          + provide the argument --space on the command line.

REQUIRED FLAGS
     Exactly one of these must be specified:

       --gcs-uri=GCS_URI
          The Cloud Storage URI of the Terraform code (e.g.,
          gs://my-bucket/iac).

       --iac-module-from-file=PATH_TO_FILE
          Path to a local YAML or JSON file containing the IaC module
          definition. Use a full or relative path to a local file containing
          the value of iac_module.

OPTIONAL FLAGS
     --allow-partial-import
        If set, partially import valid IaC changes and ignore invalid ones.

     --validate-iac
        Validate the IaC without performing the import.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the designcenter/v1alpha API. The full documentation for
    this API can be found at:
    http://cloud.google.com/application-design-center/docs

NOTES
    This variant is also available:

        $ gcloud alpha design-center spaces applications import-iac
```

### gcloud alpha design-center spaces applications import-iac

```text
NAME
    gcloud alpha design-center spaces applications import-iac - import
        Infrastructure as Code (IaC) for an Application

SYNOPSIS
    gcloud alpha design-center spaces applications import-iac
        (APPLICATION : --location=LOCATION --space=SPACE)
        (--gcs-uri=GCS_URI | --iac-module-from-file=PATH_TO_FILE)
        [--allow-partial-import] [--validate-iac] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud design-center spaces applications import-iac` | `APPLICATION` | POSITIONAL ARGUMENTS | ID of the application or fully qualified identifier for the application. |
| `gcloud design-center spaces applications import-iac` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The Cloud location for the application. |
| `gcloud design-center spaces applications import-iac` | `--space=SPACE` | POSITIONAL ARGUMENTS | The ID of the space. |
| `gcloud design-center spaces applications import-iac` | `--gcs-uri=GCS_URI` | REQUIRED FLAGS | The Cloud Storage URI of the Terraform code (e.g., gs://my-bucket/iac). |
| `gcloud design-center spaces applications import-iac` | `--iac-module-from-file=PATH_TO_FILE` | REQUIRED FLAGS | Path to a local YAML or JSON file containing the IaC module definition. |
| `gcloud design-center spaces applications import-iac` | `--allow-partial-import` | OPTIONAL FLAGS | If set, partially import valid IaC changes and ignore invalid ones. |
| `gcloud design-center spaces applications import-iac` | `--validate-iac` | OPTIONAL FLAGS | Validate the IaC without performing the import. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `import-iac` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`APPLICATION_ID`, `SPACE_ID`), also in their descriptions.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/design-center/spaces/applications/import-iac (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
