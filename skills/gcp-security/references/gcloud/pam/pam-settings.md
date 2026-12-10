---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/pam/settings
---

# gcloud pam settings

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta pam settings describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta pam settings describe - show details of Privileged Access
        Manager settings on a resource

SYNOPSIS
    gcloud beta pam settings describe
        (--location=LOCATION : --folder=FOLDER --organization=ORGANIZATION)
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    The following command describes settings on a project named PROJECT_ID,
    and in location global:

        $ gcloud beta pam settings describe --project=PROJECT_ID \
            --location=global

    The following command describes settings on a folder with ID FOLDER_ID, and
    in location global:

        $ gcloud beta pam settings describe --folder=FOLDER_ID \
            --location=global \
            --project=PROJECT_ID

    The following command describes settings on an organization with ID
    ORGANIZATION_ID, and in location global:

        $ gcloud beta pam settings describe --organization=ORGANIZATION_ID \
            --location=global \
            --project=PROJECT_ID
```

### gcloud beta pam settings describe-effective

Adapted (not in the official docs): in this help text, the `describe-effective` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta pam settings describe-effective - show effective Privileged
        Access Manager settings on a resource

SYNOPSIS
    gcloud beta pam settings describe-effective
        (--location=LOCATION : --folder=FOLDER --organization=ORGANIZATION)
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    The following command describes effective settings on a project named
    sample-project, and in location global:

        $ gcloud beta pam settings describe-effective \
            --project=PROJECT_ID --location=global

    The following command describes effective settings on a folder with ID
    FOLDER_ID, and in location global:

        $ gcloud beta pam settings describe-effective --folder=FOLDER_ID \
            --location=global \
            --project=PROJECT_ID

    The following command describes effective settings on an organization with
    ID ORGANIZATION_ID, and in location global:

        $ gcloud beta pam settings describe-effective \
            --organization=ORGANIZATION_ID --location=global \
            --project=PROJECT_ID
```

### gcloud beta pam settings export

Adapted (not in the official docs): in this help text, the `export` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta pam settings export - export Privileged Access Manager settings
        configured on a project, folder, or organization to a local YAML file

SYNOPSIS
    gcloud beta pam settings export
        (--location=LOCATION : --folder=FOLDER --organization=ORGANIZATION)
        [--destination=DESTINATION] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    The following command exports PAM settings for the project named
    sample-project in location global to a local YAML file named
    pam-settings.yaml:

        $ gcloud beta pam settings export --project=PROJECT_ID \
            --location=global --destination=pam-settings.yaml

    The following command exports PAM settings for the folder with ID FOLDER_ID
    in location global to a local YAML file named pam-settings.yaml:

        $ gcloud beta pam settings export --folder=FOLDER_ID \
            --location=global --destination=pam-settings.yaml \
            --project=PROJECT_ID

    The following command exports PAM settings for the organization with ID
    ORGANIZATION_ID in location global to a local YAML file named
    pam-settings.yaml:

        $ gcloud beta pam settings export --organization=ORGANIZATION_ID \
            --location=global --destination=pam-settings.yaml \
            --project=PROJECT_ID
```

### gcloud beta pam settings update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta pam settings update - update Privileged Access Manager settings
        configured on a project, folder, or organization

SYNOPSIS
    gcloud beta pam settings update --settings-file=PATH_TO_FILE
        (--location=LOCATION : --folder=FOLDER --organization=ORGANIZATION)
        [--async] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    The following command updates PAM settings for the project named
    sample-project in location global, using the settings defined in a file
    named pam_settings.yaml:

        $ gcloud beta pam settings update --project=PROJECT_ID \
            --location=global --settings-file=pam_settings.yaml

    The following command updates PAM settings for the folder with ID FOLDER_ID
    in location global, using the settings defined in a file named
    pam_settings.yaml:

        $ gcloud beta pam settings update --folder=FOLDER_ID \
            --location=global --settings-file=pam_settings.yaml \
            --project=PROJECT_ID

    The following command updates PAM settings for the organization with ID
    ORGANIZATION_ID in location global, using the settings defined in a file
    named pam_settings.yaml:

        $ gcloud beta pam settings update --organization=ORGANIZATION_ID \
            --location=global --settings-file=pam_settings.yaml \
            --project=PROJECT_ID
```

### gcloud alpha pam settings describe

```text
NAME
    gcloud alpha pam settings describe - show details of Privileged Access
        Manager settings on a resource

SYNOPSIS
    gcloud alpha pam settings describe
        (--location=LOCATION : --folder=FOLDER --organization=ORGANIZATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha pam settings describe-effective

```text
NAME
    gcloud alpha pam settings describe-effective - show effective Privileged
        Access Manager settings on a resource

SYNOPSIS
    gcloud alpha pam settings describe-effective
        (--location=LOCATION : --folder=FOLDER --organization=ORGANIZATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha pam settings export

```text
NAME
    gcloud alpha pam settings export - export Privileged Access Manager
        settings configured on a project, folder, or organization to a local
        YAML file

SYNOPSIS
    gcloud alpha pam settings export
        (--location=LOCATION : --folder=FOLDER --organization=ORGANIZATION)
        [--destination=DESTINATION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha pam settings update

```text
NAME
    gcloud alpha pam settings update - update Privileged Access Manager
        settings configured on a project, folder, or organization

SYNOPSIS
    gcloud alpha pam settings update --settings-file=PATH_TO_FILE
        (--location=LOCATION : --folder=FOLDER --organization=ORGANIZATION)
        [--async] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta pam settings describe` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud beta pam settings describe` | `--folder=FOLDER` | REQUIRED FLAGS | The name of the folder |
| `gcloud beta pam settings describe` | `--organization=ORGANIZATION` | REQUIRED FLAGS | The name of the organization |
| `gcloud beta pam settings describe-effective` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud beta pam settings describe-effective` | `--folder=FOLDER` | REQUIRED FLAGS | The name of the folder |
| `gcloud beta pam settings describe-effective` | `--organization=ORGANIZATION` | REQUIRED FLAGS | The name of the organization |
| `gcloud beta pam settings export` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud beta pam settings export` | `--folder=FOLDER` | REQUIRED FLAGS | The name of the folder |
| `gcloud beta pam settings export` | `--organization=ORGANIZATION` | REQUIRED FLAGS | The name of the organization |
| `gcloud beta pam settings export` | `--destination=DESTINATION` | OPTIONAL FLAGS | Path to a YAML file where the configuration will be exported. |
| `gcloud beta pam settings update` | `--settings-file=PATH_TO_FILE` | REQUIRED FLAGS | YAML file containing the new configuration of the PAM settings. |
| `gcloud beta pam settings update` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud beta pam settings update` | `--folder=FOLDER` | REQUIRED FLAGS | The name of the folder |
| `gcloud beta pam settings update` | `--organization=ORGANIZATION` | REQUIRED FLAGS | The name of the organization |
| `gcloud beta pam settings update` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `export` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` / `describe-effective` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/pam/settings (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
