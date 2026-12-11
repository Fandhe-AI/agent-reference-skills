---
source: https://docs.cloud.google.com/sdk/gcloud/reference/domains/registrations/initiate-push-transfer
---

# gcloud domains registrations initiate-push-transfer

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud domains registrations initiate-push-transfer

Adapted (not in the official docs): in this help text, the `initiate-push-transfer` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud domains registrations initiate-push-transfer - initiates the push
        transfer process

SYNOPSIS
    gcloud domains registrations initiate-push-transfer REGISTRATION [--async]
        [--tag=TAG] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Initiates the Push Transfer process to transfer the domain to another
    registrar. The process might complete instantly or might require
    confirmation or additional work. Check the emails sent to the email address
    of the registrant. The process is aborted after a timeout if it's not
    completed.

    This method is only supported for domains that have the
    REQUIRE_PUSH_TRANSFER property in the list of domain_properties. The domain
    must also be unlocked before it can be transferred to a different
    registrar.

EXAMPLES
    To initiate a push transfer for example.co.uk, run:

        $ gcloud domains registrations initiate-push-transfer \
            example.co.uk --tag=NEW_REGISTRY_TAG \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Registration resource - The domain registration to transfer. This
     represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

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

     --tag=TAG
        The Tag of the new registrar. Can be found at
        https://nominet.uk/registrar-list/

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha domains registrations initiate-push-transfer

        $ gcloud beta domains registrations initiate-push-transfer
```

### gcloud beta domains registrations initiate-push-transfer

```text
NAME
    gcloud beta domains registrations initiate-push-transfer - initiates the
        push transfer process

SYNOPSIS
    gcloud beta domains registrations initiate-push-transfer REGISTRATION
        [--async] [--tag=TAG] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha domains registrations initiate-push-transfer

```text
NAME
    gcloud alpha domains registrations initiate-push-transfer - initiates the
        push transfer process

SYNOPSIS
    gcloud alpha domains registrations initiate-push-transfer REGISTRATION
        [--async] [--tag=TAG] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud domains registrations initiate-push-transfer` | `REGISTRATION` | POSITIONAL ARGUMENTS | ID of the registration or fully qualified identifier for the registration. |
| `gcloud domains registrations initiate-push-transfer` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud domains registrations initiate-push-transfer` | `--tag=TAG` | FLAGS | The Tag of the new registrar. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `initiate-push-transfer` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/domains/registrations/initiate-push-transfer (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
