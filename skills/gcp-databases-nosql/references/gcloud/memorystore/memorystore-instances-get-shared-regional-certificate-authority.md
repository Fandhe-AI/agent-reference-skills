---
source: https://docs.cloud.google.com/sdk/gcloud/reference/memorystore/instances/get-shared-regional-certificate-authority
---

# gcloud memorystore instances get-shared-regional-certificate-authority

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud memorystore instances get-shared-regional-certificate-authority

Adapted (not in the official docs): in this help text, the `gcloud memorystore instances get-shared-regional-certificate-authority` example adds the arguments that the SYNOPSIS requires (`--location=LOCATION`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud memorystore instances get-shared-regional-certificate-authority -
        get the shared regional CA certificate bundle for Memorystore

SYNOPSIS
    gcloud memorystore instances get-shared-regional-certificate-authority
        --location=LOCATION [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Get the shared regional CA certificate bundle for Memorystore.

    This command can fail for the following reasons:
      o The active account doesn't have permission to access the given
        region.

EXAMPLES
    To get the shared, regional CA certificate bundle in the default region,
    run:

        $ gcloud memorystore instances get-shared-regional-certificate-authority --location=LOCATION --project=PROJECT_ID

REQUIRED FLAGS
     Location resource - Arguments and flags that specify the location. This
     represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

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

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the memorystore/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/memorystore/

NOTES
    These variants are also available:

        $ gcloud alpha memorystore instances \
            get-shared-regional-certificate-authority

        $ gcloud beta memorystore instances \
            get-shared-regional-certificate-authority
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud memorystore instances get-shared-regional-certificate-authority \
    --location=us-central1
```

### gcloud beta memorystore instances get-shared-regional-certificate-authority

```text
NAME
    gcloud beta memorystore instances get-shared-regional-certificate-authority
        - get the shared regional CA certificate bundle for Memorystore

SYNOPSIS
    gcloud beta memorystore instances get-shared-regional-certificate-authority
        --location=LOCATION [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha memorystore instances get-shared-regional-certificate-authority

```text
NAME
    gcloud alpha memorystore instances
        get-shared-regional-certificate-authority - get the shared regional CA
        certificate bundle for Memorystore

SYNOPSIS
    gcloud alpha memorystore instances
        get-shared-regional-certificate-authority --location=LOCATION
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud memorystore instances get-shared-regional-certificate-authority` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples that give only the command): the example of `gcloud memorystore instances get-shared-regional-certificate-authority` (added: `--location=LOCATION`) in `gcloud help` gives only the command, without the arguments that the SYNOPSIS requires; the example here adds them as the SYNOPSIS placeholders, plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property. Replace them with your values.
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the examples give only the command, without the `--location` that the SYNOPSIS requires (gcloud 593.0.0: "Must be specified"); the runnable form adds sample values.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them); the examples that gave only the command add the SYNOPSIS placeholders (see the Corrected line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/memorystore/instances/get-shared-regional-certificate-authority (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
