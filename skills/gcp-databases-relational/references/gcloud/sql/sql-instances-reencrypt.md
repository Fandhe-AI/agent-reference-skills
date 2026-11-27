---
source: https://docs.cloud.google.com/sdk/gcloud/reference/sql/instances/reencrypt
---

# gcloud sql instances reencrypt

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud sql instances reencrypt

Adapted (not in the official docs): in this help text, the `reencrypt` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud sql instances reencrypt - reencrypts a Cloud SQL CMEK instance

SYNOPSIS
    gcloud sql instances reencrypt INSTANCE [--async] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Reencrypt a Cloud SQL CMEK instance with the primary key version.

EXAMPLES
    To reencrypt a Cloud SQL CMEK instance with the primary key version:

        $ gcloud sql instances reencrypt instance-foo \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     INSTANCE
        Cloud SQL instance ID.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha sql instances reencrypt

        $ gcloud beta sql instances reencrypt
```

### gcloud beta sql instances reencrypt

```text
NAME
    gcloud beta sql instances reencrypt - reencrypts a Cloud SQL CMEK instance

SYNOPSIS
    gcloud beta sql instances reencrypt INSTANCE [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha sql instances reencrypt

```text
NAME
    gcloud alpha sql instances reencrypt - reencrypts a Cloud SQL CMEK instance

SYNOPSIS
    gcloud alpha sql instances reencrypt INSTANCE [--async]
        [GCLOUD_WIDE_FLAG ...]
```

## Notes

- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `reencrypt` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/sql/instances/reencrypt (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
