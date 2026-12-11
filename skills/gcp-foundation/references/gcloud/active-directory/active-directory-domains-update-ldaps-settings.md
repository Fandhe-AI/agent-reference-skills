---
source: https://docs.cloud.google.com/sdk/gcloud/reference/active-directory/domains/update-ldaps-settings
---

# gcloud active-directory domains update-ldaps-settings

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud active-directory domains update-ldaps-settings

Adapted (not in the official docs): in this help text, the `update-ldaps-settings` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud active-directory domains update-ldaps-settings - update the LDAPS
        settings for a domain

SYNOPSIS
    gcloud active-directory domains update-ldaps-settings DOMAIN
        (--clear-certificates | [--certificate-pfx-file=PATH_TO_FILE
          : --certificate-password=CERTIFICATE_PASSWORD]) [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a Managed Microsoft AD domain's Lightweight Directory Access
    Protocol over TLS/SSL (LDAPS) settings. You must be safelisted for the
    Managed AD LDAPS Alpha in order to use this feature. Consult the API
    documentation for a list of certificate requirements.

    This command can fail for the following reasons:
      o The certificate is invalid.
      o The domain specified does not exist.
      o The active account does not have permission to view LDAPS settings
        for the domain.

EXAMPLES
    To enable LDAPS for the first time or update the certificates being used:

        $ gcloud active-directory domains update-ldaps-settings \
            my-domain.com \
            --certificate-pfx-file=certificate-chain-with-private-key.pfx \
            --certificate-password="password" \
            --project=PROJECT_ID

    To disable LDAPS:

        $ gcloud active-directory domains update-ldaps-settings \
            my-domain.com --clear-certificates \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Domain resource - Name of the managed Managed Microsoft AD domain you want
     to update. This represents a Cloud resource. (NOTE) Some attributes are
     not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument domain on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       DOMAIN
          ID of the domain or fully qualified identifier for the domain.

          To set the domain attribute:
          + provide the argument domain on the command line.

REQUIRED FLAGS
     Exactly one of these must be specified:

       --clear-certificates
          Disable LDAPS by deleting all existing certificates. Certificates
          will need to be re-uploaded if LDAPS is to be re-enabled.

       Or at least one of these can be specified:

         --certificate-pfx-file=PATH_TO_FILE
            PKCS#12-formatted pfx file that specifies the certificate chain
            used to configure LDAPS. If certificate-password is not specified,
            command will prompt user for secret. Use a full or relative path to
            a local file containing the value of certificate_pfx_file.

            This flag argument must be specified if any of the other arguments
            in this group are specified.

         --certificate-password=CERTIFICATE_PASSWORD
            Password used to encrypt the PKCS#12 certificate. If not specified,
            command will prompt user for secret.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the managedidentities/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/managed-microsoft-ad/

NOTES
    These variants are also available:

        $ gcloud alpha active-directory domains update-ldaps-settings

        $ gcloud beta active-directory domains update-ldaps-settings
```

### gcloud beta active-directory domains update-ldaps-settings

```text
NAME
    gcloud beta active-directory domains update-ldaps-settings - update the
        LDAPS settings for a domain

SYNOPSIS
    gcloud beta active-directory domains update-ldaps-settings DOMAIN
        (--clear-certificates | [--certificate-pfx-file=PATH_TO_FILE
          : --certificate-password=CERTIFICATE_PASSWORD]) [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha active-directory domains update-ldaps-settings

```text
NAME
    gcloud alpha active-directory domains update-ldaps-settings - update the
        LDAPS settings for a domain

SYNOPSIS
    gcloud alpha active-directory domains update-ldaps-settings DOMAIN
        (--clear-certificates | [--certificate-pfx-file=PATH_TO_FILE
          : --certificate-password=CERTIFICATE_PASSWORD]) [--async]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud active-directory domains update-ldaps-settings` | `DOMAIN` | POSITIONAL ARGUMENTS | ID of the domain or fully qualified identifier for the domain. |
| `gcloud active-directory domains update-ldaps-settings` | `--clear-certificates` | REQUIRED FLAGS | Disable LDAPS by deleting all existing certificates. |
| `gcloud active-directory domains update-ldaps-settings` | `--certificate-pfx-file=PATH_TO_FILE` | REQUIRED FLAGS | PKCS#12-formatted pfx file that specifies the certificate chain used to configure LDAPS. |
| `gcloud active-directory domains update-ldaps-settings` | `--certificate-password=CERTIFICATE_PASSWORD` | REQUIRED FLAGS | Password used to encrypt the PKCS#12 certificate. |
| `gcloud active-directory domains update-ldaps-settings` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update-ldaps-settings` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/active-directory/domains/update-ldaps-settings (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
