---
source: https://docs.cloud.google.com/sdk/gcloud/reference/monitoring/policies/migrate
---

# gcloud monitoring policies migrate

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud monitoring policies migrate

```text
NAME
    gcloud monitoring policies migrate - migrate a Prometheus configuration
        file to Cloud Monitoring

SYNOPSIS
    gcloud monitoring policies migrate
        [--channels-from-prometheus-alertmanager-yaml=PROMETHEUS_ALERT_MANAGER_FILE_PATH --policies-from-prometheus-alert-rules-yaml=[PROMETHEUS_ALERT_RULE_FILE_PATHS,
          ...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Creates new alerting policies and/or notification channels based on
    provided Prometheus files. The rules YAML file, which holds the alert
    rules, must be specified as a file through the
    --policies-from-prometheus-alert-rules-yaml flag.

FLAGS
     --channels-from-prometheus-alertmanager-yaml=PROMETHEUS_ALERT_MANAGER_FILE_PATH
        Prometheus alert manager YAML file to be converted to Cloud Monitoring
        notification channels. Specifying this flag with the
        --policies-from-prometheus-alert-rules-yaml flag puts the newly created
        notification channels into the translated Alert Policies' definition.
        Use a full or relative path to a local file containing the value of
        channels_from_prometheus_alertmanager_yaml.

     --policies-from-prometheus-alert-rules-yaml=[PROMETHEUS_ALERT_RULE_FILE_PATHS,...]
        One or more Prometheus alert rule YAML files (separated by commas if
        multiple) to be converted to Cloud Alerting Policies. Example:
        --policies-from-prometheus-alert-rules-yaml=rules_1.yaml,rules_2.yaml

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha monitoring policies migrate

        $ gcloud beta monitoring policies migrate
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes the arguments that the SYNOPSIS requires, with placeholders, `--project=PROJECT_ID`, and `--policies-from-prometheus-alert-rules-yaml`, which the DESCRIPTION says must be specified; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud monitoring policies migrate \
    --policies-from-prometheus-alert-rules-yaml=PROMETHEUS_ALERT_RULE_FILE_PATH \
    --project=PROJECT_ID
```

### gcloud beta monitoring policies migrate

```text
NAME
    gcloud beta monitoring policies migrate - migrate a Prometheus
        configuration file to Cloud Monitoring

SYNOPSIS
    gcloud beta monitoring policies migrate
        [--channels-from-prometheus-alertmanager-yaml=PROMETHEUS_ALERT_MANAGER_FILE_PATH --policies-from-prometheus-alert-rules-yaml=[PROMETHEUS_ALERT_RULE_FILE_PATHS,
          ...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha monitoring policies migrate

```text
NAME
    gcloud alpha monitoring policies migrate - migrate a Prometheus
        configuration file to Cloud Monitoring

SYNOPSIS
    gcloud alpha monitoring policies migrate
        [--channels-from-prometheus-alertmanager-yaml=PROMETHEUS_ALERT_MANAGER_FILE_PATH --policies-from-prometheus-alert-rules-yaml=[PROMETHEUS_ALERT_RULE_FILE_PATHS,
          ...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud monitoring policies migrate` | `--channels-from-prometheus-alertmanager-yaml=PROMETHEUS_ALERT_MANAGER_FILE_PATH` | FLAGS | Prometheus alert manager YAML file to be converted to Cloud Monitoring notification channels. |
| `gcloud monitoring policies migrate` | `--policies-from-prometheus-alert-rules-yaml=[PROMETHEUS_ALERT_RULE_FILE_PATHS,...]` | FLAGS | One or more Prometheus alert rule YAML files (separated by commas if multiple) to be converted to Cloud Alerting Policies. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud monitoring policies migrate` has no EXAMPLES in any release track on this page; this page adds a minimal example after its help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values), and `--project=PROJECT_ID`; optional arguments are left out, except that the example also passes `--policies-from-prometheus-alert-rules-yaml=PROMETHEUS_ALERT_RULE_FILE_PATH`, an optional flag in the SYNOPSIS, so that the command has the payload it acts on. Before running `gcloud monitoring policies migrate`, which change resources or send a request, check the target with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/monitoring/policies/migrate (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
