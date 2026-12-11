---
source: https://docs.cloud.google.com/sdk/gcloud/reference/observability/settings
---

# gcloud observability settings

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud observability settings describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud observability settings describe - show details of Observability
        settings on a resource

SYNOPSIS
    gcloud observability settings describe
        (--location=LOCATION : --folder=FOLDER --organization=ORGANIZATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Show details of Observability settings on a resource.

EXAMPLES
    The following command describes settings on a project named PROJECT_ID,
    and in location global:

        $ gcloud observability settings describe --project=PROJECT_ID \
            --location=global

    The following command describes settings on a folder with ID FOLDER_ID, and
    in location global:

        $ gcloud observability settings describe --folder=FOLDER_ID \
            --location=global \
            --project=PROJECT_ID

    The following command describes settings on an organization with ID
    ORGANIZATION_ID, and in location global:

        $ gcloud observability settings describe \
            --organization=ORGANIZATION_ID --location=global \
            --project=PROJECT_ID

REQUIRED FLAGS
     Location resource - The project/organization/folder location for which the
     settings are to be described. The arguments in this group can be used to
     specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project. This resource can be one of the
        following types: [observability.projects.locations,
        observability.folders.locations,
        observability.organizations.locations].

     This must be specified.

       --location=LOCATION
          ID of the location or fully qualified identifier for the location.

          To set the location attribute:
          + provide the argument --location on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --folder=FOLDER
          The id of the folder

          To set the folder attribute:
          + provide the argument --location on the command line with a fully
            specified name;
          + provide the argument --folder on the command line. Must be
            specified for resource of type [observability.folders.locations].

       --organization=ORGANIZATION
          The id of the organization

          To set the organization attribute:
          + provide the argument --location on the command line with a fully
            specified name;
          + provide the argument --organization on the command line. Must be
            specified for resource of type
            [observability.organizations.locations].

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the observability/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/stackdriver/docs/

NOTES
    This variant is also available:

        $ gcloud beta observability settings describe
```

### gcloud observability settings update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud observability settings update - update Observability settings
        configured on a project, folder, or organization

SYNOPSIS
    gcloud observability settings update
        (--location=LOCATION : --folder=FOLDER --organization=ORGANIZATION)
        [--async] [--default-storage-location=DEFAULT_STORAGE_LOCATION]
        [--kms-key-name=KMS_KEY_NAME] [--update-mask=UPDATE_MASK]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update the Observability settings configured for a specified project,
    folder, or organization.

EXAMPLES
    The following command updates Observability settings for the project named
    sample-project in location global:

        $ gcloud observability settings update --project=PROJECT_ID \
            --location=global --update-mask=default_storage_location \
            --default-storage-location="us"

REQUIRED FLAGS
     Location resource - The project/organization/folder location for which the
     settings are to be updated. The arguments in this group can be used to
     specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project. This resource can be one of the
        following types: [observability.projects.locations,
        observability.folders.locations,
        observability.organizations.locations].

     This must be specified.

       --location=LOCATION
          ID of the location or fully qualified identifier for the location.

          To set the location attribute:
          + provide the argument --location on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --folder=FOLDER
          The id of the folder

          To set the folder attribute:
          + provide the argument --location on the command line with a fully
            specified name;
          + provide the argument --folder on the command line. Must be
            specified for resource of type [observability.folders.locations].

       --organization=ORGANIZATION
          The id of the organization

          To set the organization attribute:
          + provide the argument --location on the command line with a fully
            specified name;
          + provide the argument --organization on the command line. Must be
            specified for resource of type
            [observability.organizations.locations].

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --default-storage-location=DEFAULT_STORAGE_LOCATION
        Updated default storage location.

     --kms-key-name=KMS_KEY_NAME
        Updated kms key name.

     --update-mask=UPDATE_MASK
        Comma-separated string containing list of fields to be updated.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the observability/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/stackdriver/docs/

NOTES
    This variant is also available:

        $ gcloud beta observability settings update
```

### gcloud beta observability settings describe

```text
NAME
    gcloud beta observability settings describe - show details of Observability
        settings on a resource

SYNOPSIS
    gcloud beta observability settings describe
        (--location=LOCATION : --folder=FOLDER --organization=ORGANIZATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta observability settings update

```text
NAME
    gcloud beta observability settings update - update Observability settings
        configured on a project, folder, or organization

SYNOPSIS
    gcloud beta observability settings update
        (--location=LOCATION : --folder=FOLDER --organization=ORGANIZATION)
        [--async] [--default-storage-location=DEFAULT_STORAGE_LOCATION]
        [--kms-key-name=KMS_KEY_NAME] [--update-mask=UPDATE_MASK]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud observability settings describe` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud observability settings describe` | `--folder=FOLDER` | REQUIRED FLAGS | The id of the folder |
| `gcloud observability settings describe` | `--organization=ORGANIZATION` | REQUIRED FLAGS | The id of the organization |
| `gcloud observability settings update` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud observability settings update` | `--folder=FOLDER` | REQUIRED FLAGS | The id of the folder |
| `gcloud observability settings update` | `--organization=ORGANIZATION` | REQUIRED FLAGS | The id of the organization |
| `gcloud observability settings update` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud observability settings update` | `--default-storage-location=DEFAULT_STORAGE_LOCATION` | OPTIONAL FLAGS | Updated default storage location. |
| `gcloud observability settings update` | `--kms-key-name=KMS_KEY_NAME` | OPTIONAL FLAGS | Updated kms key name. |
| `gcloud observability settings update` | `--update-mask=UPDATE_MASK` | OPTIONAL FLAGS | Comma-separated string containing list of fields to be updated. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/observability/settings (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
