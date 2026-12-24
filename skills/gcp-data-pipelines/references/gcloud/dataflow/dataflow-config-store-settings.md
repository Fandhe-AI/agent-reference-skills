---
source: https://docs.cloud.google.com/sdk/gcloud/reference/dataflow/config-store-settings
---

# gcloud dataflow config-store-settings

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud dataflow config-store-settings create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder (`PROJECT_NUMBER` in the example that gives a project number) and the existing resources with placeholders (`FOLDER_ID`, `ORGANIZATION_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataflow config-store-settings create - create a new Dataflow
        ConfigStore setting

SYNOPSIS
    gcloud dataflow config-store-settings create
        (SETTING
          : --folder=FOLDER --location=LOCATION --organization=ORGANIZATION)
        (--disable | --enable | --value=VALUE) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a new Dataflow ConfigStore setting.

EXAMPLES
    To create a string setting on a project (use either project ID or project
    number):

        $ gcloud dataflow config-store-settings create SETTING_NAME \
            --project=PROJECT_ID --location=us-central1 --value="VALUE"

        $ gcloud dataflow config-store-settings create SETTING_NAME \
            --project=PROJECT_NUMBER --location=us-central1 --value="VALUE"

    To create a boolean setting on a project:

        $ gcloud dataflow config-store-settings create SETTING_NAME \
            --project=PROJECT_ID --location=us-central1 --enable

    To create a setting on a folder or an organization:

        $ gcloud dataflow config-store-settings create SETTING_NAME \
            --folder=FOLDER_ID --location=us-central1 --value="VALUE"

        $ gcloud dataflow config-store-settings create SETTING_NAME \
            --organization=ORGANIZATION_ID --location=us-central1 --value="VALUE"

POSITIONAL ARGUMENTS
     Setting resource - The ConfigStore setting to create. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument setting on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project. This resource can be one of the
        following types: [project_setting, folder_setting, org_setting].

     This must be specified.

       SETTING
          ID of the setting or fully qualified identifier for the setting.

          To set the setting_id attribute:
          + provide the argument setting on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --folder=FOLDER
          The Google Cloud folder ID.

          To set the folder attribute:
          + provide the argument setting on the command line with a fully
            specified name;
          + provide the argument --folder on the command line. Must be
            specified for resource of type [folder_setting].

       --location=LOCATION
          The location of the ConfigStore setting (e.g. us-central1).

          To set the location attribute:
          + provide the argument setting on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --organization=ORGANIZATION
          The Google Cloud organization ID.

          To set the organization attribute:
          + provide the argument setting on the command line with a fully
            specified name;
          + provide the argument --organization on the command line. Must be
            specified for resource of type [org_setting].

REQUIRED FLAGS
     Value of the configuration setting.

     Exactly one of these must be specified:

       --disable
          Disable the boolean configuration setting.

       --enable
          Enable the boolean configuration setting.

       --value=VALUE
          String value of the configuration setting.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha dataflow config-store-settings create
```

### gcloud dataflow config-store-settings delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder (`PROJECT_NUMBER` in the example that gives a project number) and the existing resources with placeholders (`FOLDER_ID`, `ORGANIZATION_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataflow config-store-settings delete - delete a Dataflow
        ConfigStore setting

SYNOPSIS
    gcloud dataflow config-store-settings delete
        (SETTING
          : --folder=FOLDER --location=LOCATION --organization=ORGANIZATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a Dataflow ConfigStore setting.

EXAMPLES
    To delete a setting on a project (use either project ID or project number):

        $ gcloud dataflow config-store-settings delete SETTING_NAME \
            --project=PROJECT_ID --location=us-central1

        $ gcloud dataflow config-store-settings delete SETTING_NAME \
            --project=PROJECT_NUMBER --location=us-central1

    To delete the same setting on a folder or an organization:

        $ gcloud dataflow config-store-settings delete SETTING_NAME \
            --folder=FOLDER_ID --location=us-central1

        $ gcloud dataflow config-store-settings delete SETTING_NAME \
            --organization=ORGANIZATION_ID --location=us-central1

POSITIONAL ARGUMENTS
     Setting resource - The ConfigStore setting to delete. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument setting on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project. This resource can be one of the
        following types: [project_setting, folder_setting, org_setting].

     This must be specified.

       SETTING
          ID of the setting or fully qualified identifier for the setting.

          To set the setting_id attribute:
          + provide the argument setting on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --folder=FOLDER
          The Google Cloud folder ID.

          To set the folder attribute:
          + provide the argument setting on the command line with a fully
            specified name;
          + provide the argument --folder on the command line. Must be
            specified for resource of type [folder_setting].

       --location=LOCATION
          The location of the ConfigStore setting (e.g. us-central1).

          To set the location attribute:
          + provide the argument setting on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --organization=ORGANIZATION
          The Google Cloud organization ID.

          To set the organization attribute:
          + provide the argument setting on the command line with a fully
            specified name;
          + provide the argument --organization on the command line. Must be
            specified for resource of type [org_setting].

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha dataflow config-store-settings delete
```

### gcloud dataflow config-store-settings describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`FOLDER_ID`, `ORGANIZATION_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataflow config-store-settings describe - describe a Dataflow
        ConfigStore setting

SYNOPSIS
    gcloud dataflow config-store-settings describe
        (SETTING
          : --folder=FOLDER --location=LOCATION --organization=ORGANIZATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a Dataflow ConfigStore setting.

EXAMPLES
    To describe a setting on a project (use either project ID or project
    number):

        $ gcloud dataflow config-store-settings describe SETTING_NAME \
            --project=PROJECT_ID --location=us-central1

        $ gcloud dataflow config-store-settings describe SETTING_NAME \
            --project=123456789 --location=us-central1

    To describe the same setting on a folder or an organization:

        $ gcloud dataflow config-store-settings describe SETTING_NAME \
            --folder=FOLDER_ID --location=us-central1

        $ gcloud dataflow config-store-settings describe SETTING_NAME \
            --organization=ORGANIZATION_ID --location=us-central1

POSITIONAL ARGUMENTS
     Setting resource - The ConfigStore setting to describe. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument setting on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project. This resource can be one of the
        following types: [project_setting, folder_setting, org_setting].

     This must be specified.

       SETTING
          ID of the setting or fully qualified identifier for the setting.

          To set the setting_id attribute:
          + provide the argument setting on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --folder=FOLDER
          The Google Cloud folder ID.

          To set the folder attribute:
          + provide the argument setting on the command line with a fully
            specified name;
          + provide the argument --folder on the command line. Must be
            specified for resource of type [folder_setting].

       --location=LOCATION
          The location of the ConfigStore setting (e.g. us-central1).

          To set the location attribute:
          + provide the argument setting on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --organization=ORGANIZATION
          The Google Cloud organization ID.

          To set the organization attribute:
          + provide the argument setting on the command line with a fully
            specified name;
          + provide the argument --organization on the command line. Must be
            specified for resource of type [org_setting].

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha dataflow config-store-settings describe
```

### gcloud dataflow config-store-settings list

```text
NAME
    gcloud dataflow config-store-settings list - list Dataflow ConfigStore
        settings

SYNOPSIS
    gcloud dataflow config-store-settings list
        [--folder=FOLDER --location=LOCATION --organization=ORGANIZATION]
        [--page-size=PAGE_SIZE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List Dataflow ConfigStore settings.

EXAMPLES
    To list the settings on a project (use either project ID or project
    number):

        $ gcloud dataflow config-store-settings list --project=my-project \
            --location=us-central1

        $ gcloud dataflow config-store-settings list --project=123456789 \
            --location=us-central1

    To list the settings on a folder or an organization:

        $ gcloud dataflow config-store-settings list --folder=123456 \
            --location=us-central1

        $ gcloud dataflow config-store-settings list --organization=789012 \
            --location=us-central1

FLAGS
     Setting resource - The ConfigStore setting to list. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * it is not required with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the setting_id attribute:
      * it is not required. This resource can be one of the following types:
        [project_setting, folder_setting, org_setting].

     --folder=FOLDER
        The Google Cloud folder ID.

        To set the folder attribute:
        * it is not required with a fully specified name;
        * provide the argument --folder on the command line. Must be
          specified for resource of type [folder_setting].

     --location=LOCATION
        The location of the ConfigStore setting (e.g. us-central1).

        To set the location attribute:
        * it is not required with a fully specified name;
        * provide the argument --location on the command line.

     --organization=ORGANIZATION
        The Google Cloud organization ID.

        To set the organization attribute:
        * it is not required with a fully specified name;
        * provide the argument --organization on the command line. Must be
          specified for resource of type [org_setting].

LIST COMMAND FLAGS
     --page-size=PAGE_SIZE
        Some services group resource list output into pages. This flag
        specifies the maximum number of resources per page. The default is
        determined by the service if it supports paging, otherwise it is
        unlimited (no paging). Paging may be applied before or after --filter
        and --limit depending on the service.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha dataflow config-store-settings list
```

### gcloud dataflow config-store-settings resolve

Adapted (not in the official docs): in this help text, the `resolve` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`FOLDER_ID`, `ORGANIZATION_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataflow config-store-settings resolve - resolve the effective value
        of a Dataflow ConfigStore setting

SYNOPSIS
    gcloud dataflow config-store-settings resolve
        (SETTING
          : --folder=FOLDER --location=LOCATION --organization=ORGANIZATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Resolve the effective value of a Dataflow ConfigStore setting.

EXAMPLES
    To resolve a setting on a project (use either project ID or project
    number):

        $ gcloud dataflow config-store-settings resolve SETTING_NAME \
            --project=PROJECT_ID --location=us-central1

        $ gcloud dataflow config-store-settings resolve SETTING_NAME \
            --project=123456789 --location=us-central1

    To resolve the same setting on a folder or an organization:

        $ gcloud dataflow config-store-settings resolve SETTING_NAME \
            --folder=FOLDER_ID --location=us-central1

        $ gcloud dataflow config-store-settings resolve SETTING_NAME \
            --organization=ORGANIZATION_ID --location=us-central1

POSITIONAL ARGUMENTS
     Setting resource - The ConfigStore setting to resolve. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument setting on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project. This resource can be one of the
        following types: [project_setting, folder_setting, org_setting].

     This must be specified.

       SETTING
          ID of the setting or fully qualified identifier for the setting.

          To set the setting_id attribute:
          + provide the argument setting on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --folder=FOLDER
          The Google Cloud folder ID.

          To set the folder attribute:
          + provide the argument setting on the command line with a fully
            specified name;
          + provide the argument --folder on the command line. Must be
            specified for resource of type [folder_setting].

       --location=LOCATION
          The location of the ConfigStore setting (e.g. us-central1).

          To set the location attribute:
          + provide the argument setting on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --organization=ORGANIZATION
          The Google Cloud organization ID.

          To set the organization attribute:
          + provide the argument setting on the command line with a fully
            specified name;
          + provide the argument --organization on the command line. Must be
            specified for resource of type [org_setting].

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha dataflow config-store-settings resolve
```

### gcloud alpha dataflow config-store-settings create

```text
NAME
    gcloud alpha dataflow config-store-settings create - create a new Dataflow
        ConfigStore setting

SYNOPSIS
    gcloud alpha dataflow config-store-settings create
        (SETTING
          : --folder=FOLDER --location=LOCATION --organization=ORGANIZATION)
        (--disable | --enable | --value=VALUE) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dataflow config-store-settings delete

```text
NAME
    gcloud alpha dataflow config-store-settings delete - delete a Dataflow
        ConfigStore setting

SYNOPSIS
    gcloud alpha dataflow config-store-settings delete
        (SETTING
          : --folder=FOLDER --location=LOCATION --organization=ORGANIZATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dataflow config-store-settings describe

```text
NAME
    gcloud alpha dataflow config-store-settings describe - describe a Dataflow
        ConfigStore setting

SYNOPSIS
    gcloud alpha dataflow config-store-settings describe
        (SETTING
          : --folder=FOLDER --location=LOCATION --organization=ORGANIZATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dataflow config-store-settings list

```text
NAME
    gcloud alpha dataflow config-store-settings list - list Dataflow
        ConfigStore settings

SYNOPSIS
    gcloud alpha dataflow config-store-settings list
        [--folder=FOLDER --location=LOCATION --organization=ORGANIZATION]
        [--page-size=PAGE_SIZE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dataflow config-store-settings resolve

```text
NAME
    gcloud alpha dataflow config-store-settings resolve - resolve the effective
        value of a Dataflow ConfigStore setting

SYNOPSIS
    gcloud alpha dataflow config-store-settings resolve
        (SETTING
          : --folder=FOLDER --location=LOCATION --organization=ORGANIZATION)
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud dataflow config-store-settings create` | `SETTING` | POSITIONAL ARGUMENTS | ID of the setting or fully qualified identifier for the setting. |
| `gcloud dataflow config-store-settings create` | `--folder=FOLDER` | POSITIONAL ARGUMENTS | The Google Cloud folder ID. |
| `gcloud dataflow config-store-settings create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the ConfigStore setting (e.g. us-central1). |
| `gcloud dataflow config-store-settings create` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | The Google Cloud organization ID. |
| `gcloud dataflow config-store-settings create` | `--disable` | REQUIRED FLAGS | Disable the boolean configuration setting. |
| `gcloud dataflow config-store-settings create` | `--enable` | REQUIRED FLAGS | Enable the boolean configuration setting. |
| `gcloud dataflow config-store-settings create` | `--value=VALUE` | REQUIRED FLAGS | String value of the configuration setting. |
| `gcloud dataflow config-store-settings delete` | `SETTING` | POSITIONAL ARGUMENTS | ID of the setting or fully qualified identifier for the setting. |
| `gcloud dataflow config-store-settings delete` | `--folder=FOLDER` | POSITIONAL ARGUMENTS | The Google Cloud folder ID. |
| `gcloud dataflow config-store-settings delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the ConfigStore setting (e.g. us-central1). |
| `gcloud dataflow config-store-settings delete` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | The Google Cloud organization ID. |
| `gcloud dataflow config-store-settings describe` | `SETTING` | POSITIONAL ARGUMENTS | ID of the setting or fully qualified identifier for the setting. |
| `gcloud dataflow config-store-settings describe` | `--folder=FOLDER` | POSITIONAL ARGUMENTS | The Google Cloud folder ID. |
| `gcloud dataflow config-store-settings describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the ConfigStore setting (e.g. us-central1). |
| `gcloud dataflow config-store-settings describe` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | The Google Cloud organization ID. |
| `gcloud dataflow config-store-settings list` | `--folder=FOLDER` | FLAGS | The Google Cloud folder ID. |
| `gcloud dataflow config-store-settings list` | `--location=LOCATION` | FLAGS | The location of the ConfigStore setting (e.g. us-central1). |
| `gcloud dataflow config-store-settings list` | `--organization=ORGANIZATION` | FLAGS | The Google Cloud organization ID. |
| `gcloud dataflow config-store-settings list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud dataflow config-store-settings resolve` | `SETTING` | POSITIONAL ARGUMENTS | ID of the setting or fully qualified identifier for the setting. |
| `gcloud dataflow config-store-settings resolve` | `--folder=FOLDER` | POSITIONAL ARGUMENTS | The Google Cloud folder ID. |
| `gcloud dataflow config-store-settings resolve` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the ConfigStore setting (e.g. us-central1). |
| `gcloud dataflow config-store-settings resolve` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | The Google Cloud organization ID. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `resolve` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID` (`--project=PROJECT_NUMBER` in the `create` and `delete` examples that give a project number; the `resolve`, `describe` and `list` examples keep the number of the help, `123456789`, so replace it with yours), except the examples with `--folder` or `--organization`: those name the parent of the setting themselves, and adding `--project` makes the command fail when it cannot prompt ("Failed to determine type of [setting] resource", tested with gcloud 596.0.1 `describe` and `resolve`). Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) are written as placeholders (`FOLDER_ID`, `ORGANIZATION_ID`).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (except the one that keeps the project number of the help and those with `--folder` or `--organization`, see above) and placeholders for resource IDs, for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/dataflow/config-store-settings (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
