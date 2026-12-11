---
source: https://docs.cloud.google.com/sdk/gcloud/reference/recommender/insight-type-config
---

# gcloud recommender insight-type-config

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud recommender insight-type-config describe

```text
NAME
    gcloud recommender insight-type-config describe - describe an insight type
        configuration

SYNOPSIS
    gcloud recommender insight-type-config describe INSIGHT_TYPE
        --location=LOCATION
        (--billing-account=BILLING_ACCOUNT | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe an insight type configuration based on a given entity (project,
    organization, billing account), location, and insight type.

EXAMPLES
    To describe an insight type configuration, run:

        $ gcloud recommender insight-type-config describe ${INSIGHT_TYPE} \
            --project=${PROJECT} --location=${LOCATION}

POSITIONAL ARGUMENTS
     INSIGHT_TYPE
        Insight type to use for this invocation.

REQUIRED FLAGS
     --location=LOCATION
        Location to use for this invocation.

     Resource that is associated with cloud entity type.

     Exactly one of these must be specified:

       --billing-account=BILLING_ACCOUNT
          The Google Cloud billing account ID to use for this invocation.

       --organization=ORGANIZATION_ID
          The Google Cloud organization ID to use for this invocation.

       --project=PROJECT_ID
          The Google Cloud project ID. Overrides the default core/project
          property value for this command invocation.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta recommender insight-type-config describe
```

Adapted (not in the official docs): runnable form of the example(s) above: `${VARIABLE}` placeholders are quoted and lines wrapped by `gcloud help` are joined.

```bash
gcloud recommender insight-type-config describe "${INSIGHT_TYPE}" \
    --project="${PROJECT}" \
    --location="${LOCATION}"
```

### gcloud recommender insight-type-config update

```text
NAME
    gcloud recommender insight-type-config update - update an insight type
        configuration

SYNOPSIS
    gcloud recommender insight-type-config update INSIGHT_TYPE --etag=ETAG
        --location=LOCATION
        (--billing-account=BILLING_ACCOUNT | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID) [--annotations=KEY=VALUE,[KEY=VALUE,...]]
        [--config-file=CONFIG_FILE] [--display-name=DISPLAY_NAME]
        [--validate-only] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update an insight type configuration based on a given entity (project,
    organization, billing account), location, and insight type.

EXAMPLES
    To update an insight type configuration, run:

        $ gcloud recommender insight-type-config update ${INSIGHT_TYPE} \
             --project=${PROJECT} --location=${LOCATION} --etag=\"123\" \
             --config-file=config.yaml

POSITIONAL ARGUMENTS
     INSIGHT_TYPE
        Insight type to use for this invocation.

REQUIRED FLAGS
     --etag=ETAG
        Etag of the insight type configuration.

     --location=LOCATION
        Location to use for this invocation.

     Resource that is associated with cloud entity type.

     Exactly one of these must be specified:

       --billing-account=BILLING_ACCOUNT
          The Google Cloud billing account ID to use for this invocation.

       --organization=ORGANIZATION_ID
          The Google Cloud organization ID to use for this invocation.

       --project=PROJECT_ID
          The Google Cloud project ID. Overrides the default core/project
          property value for this command invocation.

OPTIONAL FLAGS
     --annotations=KEY=VALUE,[KEY=VALUE,...]
        Store small amounts of arbitrary data on the insight type
        configuration.

     --config-file=CONFIG_FILE
        Generation configuration file for the insight type configuration.

     --display-name=DISPLAY_NAME
        Display name of the insight type configuration.

     --validate-only
        If true, validate the request and preview the change, but do not
        actually update it.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta recommender insight-type-config update
```

Adapted (not in the official docs): runnable form of the example(s) above: `${VARIABLE}` placeholders are quoted and lines wrapped by `gcloud help` are joined.

```bash
gcloud recommender insight-type-config update "${INSIGHT_TYPE}" \
    --project="${PROJECT}" \
    --location="${LOCATION}" \
    --etag=ETAG \
    --config-file=config.yaml
```

### gcloud beta recommender insight-type-config describe

```text
NAME
    gcloud beta recommender insight-type-config describe - describe an insight
        type configuration

SYNOPSIS
    gcloud beta recommender insight-type-config describe INSIGHT_TYPE
        --location=LOCATION
        (--billing-account=BILLING_ACCOUNT | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta recommender insight-type-config update

```text
NAME
    gcloud beta recommender insight-type-config update - update an insight type
        configuration

SYNOPSIS
    gcloud beta recommender insight-type-config update INSIGHT_TYPE --etag=ETAG
        --location=LOCATION
        (--billing-account=BILLING_ACCOUNT | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID) [--annotations=KEY=VALUE,[KEY=VALUE,...]]
        [--config-file=CONFIG_FILE] [--display-name=DISPLAY_NAME]
        [--validate-only] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud recommender insight-type-config describe` | `INSIGHT_TYPE` | POSITIONAL ARGUMENTS | Insight type to use for this invocation. |
| `gcloud recommender insight-type-config describe` | `--location=LOCATION` | REQUIRED FLAGS | Location to use for this invocation. |
| `gcloud recommender insight-type-config describe` | `--billing-account=BILLING_ACCOUNT` | REQUIRED FLAGS | The Google Cloud billing account ID to use for this invocation. |
| `gcloud recommender insight-type-config describe` | `--organization=ORGANIZATION_ID` | REQUIRED FLAGS | The Google Cloud organization ID to use for this invocation. |
| `gcloud recommender insight-type-config describe` | `--project=PROJECT_ID` | REQUIRED FLAGS | The Google Cloud project ID. |
| `gcloud recommender insight-type-config update` | `INSIGHT_TYPE` | POSITIONAL ARGUMENTS | Insight type to use for this invocation. |
| `gcloud recommender insight-type-config update` | `--etag=ETAG` | REQUIRED FLAGS | Etag of the insight type configuration. |
| `gcloud recommender insight-type-config update` | `--location=LOCATION` | REQUIRED FLAGS | Location to use for this invocation. |
| `gcloud recommender insight-type-config update` | `--billing-account=BILLING_ACCOUNT` | REQUIRED FLAGS | The Google Cloud billing account ID to use for this invocation. |
| `gcloud recommender insight-type-config update` | `--organization=ORGANIZATION_ID` | REQUIRED FLAGS | The Google Cloud organization ID to use for this invocation. |
| `gcloud recommender insight-type-config update` | `--project=PROJECT_ID` | REQUIRED FLAGS | The Google Cloud project ID. |
| `gcloud recommender insight-type-config update` | `--annotations=KEY=VALUE,[KEY=VALUE,...]` | OPTIONAL FLAGS | Store small amounts of arbitrary data on the insight type configuration. |
| `gcloud recommender insight-type-config update` | `--config-file=CONFIG_FILE` | OPTIONAL FLAGS | Generation configuration file for the insight type configuration. |
| `gcloud recommender insight-type-config update` | `--display-name=DISPLAY_NAME` | OPTIONAL FLAGS | Display name of the insight type configuration. |
| `gcloud recommender insight-type-config update` | `--validate-only` | OPTIONAL FLAGS | If true, validate the request and preview the change, but do not actually update it. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: where `gcloud help` leaves `${VARIABLE}` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text (`--etag=\"123\"` in the help is written as the `ETAG` placeholder: use the etag from the `describe` output of the same resource).
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: beta, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/recommender/insight-type-config (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
