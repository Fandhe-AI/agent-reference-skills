---
source: https://docs.cloud.google.com/sdk/gcloud/reference/iam/service-accounts/sign-blob
---

# gcloud iam service-accounts sign-blob

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud iam service-accounts sign-blob

Adapted (not in the official docs): in this help text, the `sign-blob` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud iam service-accounts sign-blob - sign a blob with a managed service
        account key

SYNOPSIS
    gcloud iam service-accounts sign-blob INPUT-FILE OUTPUT-FILE
        --iam-account=IAM_ACCOUNT [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command signs a file containing arbitrary binary data (a blob) using a
    system-managed service account key.

    If the service account does not exist, this command returns a
    PERMISSION_DENIED error.

EXAMPLES
    To sign a blob file with a system-managed service account key, run:

        $ gcloud iam service-accounts sign-blob \
            --iam-account=my-iam-account@my-project.iam.gserviceaccount.com \
        input.bin output.bin \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     INPUT-FILE
        A path to the blob file to be signed.

     OUTPUT-FILE
        A path the resulting signed blob will be written to.

REQUIRED FLAGS
     --iam-account=IAM_ACCOUNT
        The service account to sign as.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

SEE ALSO
    For more information on how this command ties into the wider cloud
    infrastructure, please see
    https://cloud.google.com/appengine/docs/java/appidentity/

NOTES
    These variants are also available:

        $ gcloud alpha iam service-accounts sign-blob

        $ gcloud beta iam service-accounts sign-blob
```

### gcloud beta iam service-accounts sign-blob

```text
NAME
    gcloud beta iam service-accounts sign-blob - sign a blob with a managed
        service account key

SYNOPSIS
    gcloud beta iam service-accounts sign-blob INPUT-FILE OUTPUT-FILE
        --iam-account=IAM_ACCOUNT [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha iam service-accounts sign-blob

```text
NAME
    gcloud alpha iam service-accounts sign-blob - sign a blob with a managed
        service account key

SYNOPSIS
    gcloud alpha iam service-accounts sign-blob INPUT-FILE OUTPUT-FILE
        --iam-account=IAM_ACCOUNT [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud iam service-accounts sign-blob` | `INPUT-FILE` | POSITIONAL ARGUMENTS | A path to the blob file to be signed. |
| `gcloud iam service-accounts sign-blob` | `OUTPUT-FILE` | POSITIONAL ARGUMENTS | A path the resulting signed blob will be written to. |
| `gcloud iam service-accounts sign-blob` | `--iam-account=IAM_ACCOUNT` | REQUIRED FLAGS | The service account to sign as. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `sign-blob` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/iam/service-accounts/sign-blob (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
