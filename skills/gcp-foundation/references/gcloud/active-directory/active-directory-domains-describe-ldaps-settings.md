---
source: https://docs.cloud.google.com/sdk/gcloud/reference/active-directory/domains/describe-ldaps-settings
---

# gcloud active-directory domains describe-ldaps-settings

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud active-directory domains describe-ldaps-settings

Adapted (not in the official docs): in this help text, the `describe-ldaps-settings` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud active-directory domains describe-ldaps-settings - describe the
        LDAPS settings of a Managed Microsoft AD domain

SYNOPSIS
    gcloud active-directory domains describe-ldaps-settings DOMAIN
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe the Lightweight Directory Access Protocol over TLS/SSL (LDAPS)
    settings of a Managed Microsoft AD domain.

    This command can fail for the following reasons:
      o The domain specified does not exist.
      o The active account does not have permission to view LDAPS settings
        for the domain.

EXAMPLES
    The following command shows the LDAPS settings for an AD domain with the
    name my-domain.com.

        $ gcloud active-directory domains describe-ldaps-settings \
            my-domain.com \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Domain resource - Name of the Managed Microsoft AD domain you want to
     describe. This represents a Cloud resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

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

        $ gcloud alpha active-directory domains describe-ldaps-settings

        $ gcloud beta active-directory domains describe-ldaps-settings
```

### gcloud beta active-directory domains describe-ldaps-settings

```text
NAME
    gcloud beta active-directory domains describe-ldaps-settings - describe the
        LDAPS settings of a Managed Microsoft AD domain

SYNOPSIS
    gcloud beta active-directory domains describe-ldaps-settings DOMAIN
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha active-directory domains describe-ldaps-settings

```text
NAME
    gcloud alpha active-directory domains describe-ldaps-settings - describe
        the LDAPS settings of a Managed Microsoft AD domain

SYNOPSIS
    gcloud alpha active-directory domains describe-ldaps-settings DOMAIN
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud active-directory domains describe-ldaps-settings` | `DOMAIN` | POSITIONAL ARGUMENTS | ID of the domain or fully qualified identifier for the domain. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe-ldaps-settings` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/active-directory/domains/describe-ldaps-settings (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
