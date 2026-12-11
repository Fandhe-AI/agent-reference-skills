---
source: https://docs.cloud.google.com/sdk/gcloud/reference/secrets/enable-managed-rotation
---

# gcloud secrets enable-managed-rotation

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud secrets enable-managed-rotation

Adapted (not in the official docs): in this help text, the `enable-managed-rotation` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`INSTANCE_ID`, `SECRET_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud secrets enable-managed-rotation - enable managed rotation for a
        secret

SYNOPSIS
    gcloud secrets enable-managed-rotation SECRET --location=LOCATION
        (--instance-id=INSTANCE_ID --username=USERNAME : --password=PASSWORD)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Enable managed rotation for the specified secret. This command is used for
    the initial setup of managed rotation, currently supporting Cloud SQL
    single-user credentials.

EXAMPLES
    To enable managed rotation for a secret SECRET_ID targeting a Cloud SQL
    instance:

        $ gcloud secrets enable-managed-rotation SECRET_ID \
            --location=us-central1 --instance-id=INSTANCE_ID \
            --username=db-user \
            --project=PROJECT_ID

    To enable managed rotation and set an initial password:

        $ gcloud secrets enable-managed-rotation SECRET_ID \
            --location=us-central1 --instance-id=INSTANCE_ID \
            --username=db-user --password="s3cr3tPassword" \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Secret resource - The secret to enable managed rotation for. This
     represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument SECRET on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       SECRET
          ID of the secret or fully qualified identifier for the secret.

          To set the secret attribute:
          + provide the argument SECRET on the command line.

REQUIRED FLAGS
     Location resource - The location of the secret. This represents a Cloud
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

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

     Cloud SQL single-user credential settings.

     This must be specified.

       --instance-id=INSTANCE_ID
          The Cloud SQL instance ID.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --username=USERNAME
          The database username.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --password=PASSWORD
          The initial password to set for the database user. If not provided, a
          random password will be generated.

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
| `gcloud secrets enable-managed-rotation` | `SECRET` | POSITIONAL ARGUMENTS | ID of the secret or fully qualified identifier for the secret. |
| `gcloud secrets enable-managed-rotation` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud secrets enable-managed-rotation` | `--instance-id=INSTANCE_ID` | REQUIRED FLAGS | The Cloud SQL instance ID. |
| `gcloud secrets enable-managed-rotation` | `--username=USERNAME` | REQUIRED FLAGS | The database username. |
| `gcloud secrets enable-managed-rotation` | `--password=PASSWORD` | REQUIRED FLAGS | The initial password to set for the database user. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `enable-managed-rotation` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`INSTANCE_ID`, `SECRET_ID`), also in their descriptions.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/secrets/enable-managed-rotation (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
