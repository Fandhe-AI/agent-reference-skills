---
source: https://docs.cloud.google.com/sdk/gcloud/reference/domains/registrations/delete
---

# gcloud domains registrations delete

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud domains registrations delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud domains registrations delete - delete a Cloud Domains registration

SYNOPSIS
    gcloud domains registrations delete REGISTRATION [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a registration resource.

    Delete can only be called on registrations in state EXPORTED with
    expire_time in the past. It also works for registrations in state
    REGISTRATION_FAILED, TRANSFER_FAILED, and TRANSFER_PENDING.

EXAMPLES
    To delete a registration for example.com, run:

        $ gcloud domains registrations delete example.com \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Registration resource - The domain registration to delete. This represents
     a Cloud resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument registration on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the location attribute:
      * provide the argument registration on the command line with a fully
        specified name;
      * location is always global.

     This must be specified.

       REGISTRATION
          ID of the registration or fully qualified identifier for the
          registration.

          To set the registration attribute:
          + provide the argument registration on the command line.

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

        $ gcloud alpha domains registrations delete

        $ gcloud beta domains registrations delete
```

### gcloud beta domains registrations delete

```text
NAME
    gcloud beta domains registrations delete - delete a Cloud Domains
        registration

SYNOPSIS
    gcloud beta domains registrations delete REGISTRATION [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha domains registrations delete

```text
NAME
    gcloud alpha domains registrations delete - delete a Cloud Domains
        registration

SYNOPSIS
    gcloud alpha domains registrations delete REGISTRATION [--async]
        [GCLOUD_WIDE_FLAG ...]
```

## Notes

- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `delete` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/domains/registrations/delete (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
