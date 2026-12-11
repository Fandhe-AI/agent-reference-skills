---
source: https://docs.cloud.google.com/sdk/gcloud/reference/design-center/spaces/update
---

# gcloud design-center spaces update

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud design-center spaces update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SPACE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud design-center spaces update - update a space

SYNOPSIS
    gcloud design-center spaces update (SPACE : --location=LOCATION)
        [--description=DESCRIPTION] [--display-name=DISPLAY_NAME]
        [--[no-]enable-gcp-shared-templates] [--gcs-bucket=GCS_BUCKET]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a space.

EXAMPLES
    To update the display name to My New Space Name in the space SPACE_ID in
    project PROJECT_ID and location us-central1, run:

        $ gcloud design-center spaces update SPACE_ID --project=PROJECT_ID \
            --location=us-central1 --display-name="My New Space Name"

    Or run:

        $ gcloud design-center spaces update \
            projects/PROJECT_ID/locations/us-central1/spaces/SPACE_ID \
            --display-name="My New Space Name"

    To disable google templates in the space SPACE_ID in project PROJECT_ID and
    location us-central1 , run:

        $ gcloud design-center spaces update SPACE_ID --project=PROJECT_ID \
            --location=us-central1 --no-enable-gcp-shared-templates

    To update the display name, description, and enable google templates in the
    space SPACE_ID in project PROJECT_ID and location us-central1, run:

        $ gcloud design-center spaces update SPACE_ID --project=PROJECT_ID \
            --location=us-central1 --display-name="My Updated Space" \
            --description="Updated description" \
            --enable-gcp-shared-templates

POSITIONAL ARGUMENTS
     Space resource - Identifier. The space name. The arguments in this group
     can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument space on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       SPACE
          ID of the space or fully qualified identifier for the space.

          To set the space attribute:
          + provide the argument space on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the space resource.

          To set the location attribute:
          + provide the argument space on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

FLAGS
     --description=DESCRIPTION
        Description for the space.

     --display-name=DISPLAY_NAME
        Display name for the space.

     Arguments for the enable gcp shared templates.

     --[no-]enable-gcp-shared-templates
        Flag to enable Google opinionated shared templates. Use
        --enable-gcp-shared-templates to enable and
        --no-enable-gcp-shared-templates to disable.

     --gcs-bucket=GCS_BUCKET
        An existing Google Cloud Storage bucket that you want to use instead of
        creating a new bucket during Application Design Center setup. If not
        provided, a default bucket is created during setup. The bucket must
        exist in the same project as the space. If the bucket name does not
        exist in the same project as the space, the request fails with an
        INVALID_ARGUMENT error. If you do not have access to the bucket, the
        request fails with a PERMISSION_DENIED error. Format: {$bucket_name}
        For example, if the Cloud Storage bucket URI is gs:\/\/{$bucket_name},
        the format is {$bucket_name}.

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

        $ gcloud alpha design-center spaces update
```

### gcloud alpha design-center spaces update

```text
NAME
    gcloud alpha design-center spaces update - update a space

SYNOPSIS
    gcloud alpha design-center spaces update (SPACE : --location=LOCATION)
        [--description=DESCRIPTION] [--display-name=DISPLAY_NAME]
        [--[no-]enable-gcp-shared-templates] [--gcs-bucket=GCS_BUCKET]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud design-center spaces update` | `SPACE` | POSITIONAL ARGUMENTS | ID of the space or fully qualified identifier for the space. |
| `gcloud design-center spaces update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the space resource. |
| `gcloud design-center spaces update` | `--description=DESCRIPTION` | FLAGS | Description for the space. |
| `gcloud design-center spaces update` | `--display-name=DISPLAY_NAME` | FLAGS | Display name for the space. |
| `gcloud design-center spaces update` | `--[no-]enable-gcp-shared-templates` | FLAGS | Flag to enable Google opinionated shared templates. |
| `gcloud design-center spaces update` | `--gcs-bucket=GCS_BUCKET` | FLAGS | An existing Google Cloud Storage bucket that you want to use instead of creating a new bucket during Application Design Center setup. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`SPACE_ID`), also in their descriptions.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/design-center/spaces/update (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
