---
source: https://docs.cloud.google.com/sdk/gcloud/reference/pam/check-onboarding-status
---

# gcloud pam check-onboarding-status

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud pam check-onboarding-status

```text
NAME
    gcloud pam check-onboarding-status - check Privileged Access Manager
        onboarding status for a resource

SYNOPSIS
    gcloud pam check-onboarding-status
        (--location=LOCATION : --folder=FOLDER --organization=ORGANIZATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Check Privileged Access Manager (PAM) onboarding status for a
    project/organization/folder location.

EXAMPLES
    The following command checks the PAM onboarding status for a project named
    sample-project and in location global:

        $ gcloud pam check-onboarding-status --project=sample-project \
            --location=global

    The following command checks the PAM onboarding status for a folder with ID
    FOLDER_ID and in location global:

        $ gcloud pam check-onboarding-status --folder=FOLDER_ID \
            --location=global

    The following command checks the PAM onboarding status for an organization
    with ID ORGANIZATION_ID and in location global:

        $ gcloud pam check-onboarding-status \
            --organization=ORGANIZATION_ID --location=global

REQUIRED FLAGS
     Location resource - The project/organization/folder location for which the
     onboarding status is to be checked. The arguments in this group can be
     used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project. This resource can be one of the
        following types: [privilegedaccessmanager.projects.locations,
        privilegedaccessmanager.folders.locations,
        privilegedaccessmanager.organizations.locations].

     This must be specified.

       --location=LOCATION
          ID of the location or fully qualified identifier for the location.

          To set the location attribute:
          + provide the argument --location on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --folder=FOLDER
          The name of the folder

          To set the folder attribute:
          + provide the argument --location on the command line with a fully
            specified name;
          + provide the argument --folder on the command line. Must be
            specified for resource of type
            [privilegedaccessmanager.folders.locations].

       --organization=ORGANIZATION
          The name of the organization

          To set the organization attribute:
          + provide the argument --location on the command line with a fully
            specified name;
          + provide the argument --organization on the command line. Must be
            specified for resource of type
            [privilegedaccessmanager.organizations.locations].

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the privilegedaccessmanager/v1 API. The full
    documentation for this API can be found at:
    https://cloud.google.com/iam/docs/pam-overview

NOTES
    These variants are also available:

        $ gcloud alpha pam check-onboarding-status

        $ gcloud beta pam check-onboarding-status
```

### gcloud beta pam check-onboarding-status

```text
NAME
    gcloud beta pam check-onboarding-status - check Privileged Access Manager
        onboarding status for a resource

SYNOPSIS
    gcloud beta pam check-onboarding-status
        (--location=LOCATION : --folder=FOLDER --organization=ORGANIZATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha pam check-onboarding-status

```text
NAME
    gcloud alpha pam check-onboarding-status - check Privileged Access Manager
        onboarding status for a resource

SYNOPSIS
    gcloud alpha pam check-onboarding-status
        (--location=LOCATION : --folder=FOLDER --organization=ORGANIZATION)
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud pam check-onboarding-status` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud pam check-onboarding-status` | `--folder=FOLDER` | REQUIRED FLAGS | The name of the folder |
| `gcloud pam check-onboarding-status` | `--organization=ORGANIZATION` | REQUIRED FLAGS | The name of the organization |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/pam/check-onboarding-status (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
