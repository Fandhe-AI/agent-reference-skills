---
source: https://docs.cloud.google.com/sdk/gcloud/reference/logging/metrics
---

# gcloud logging metrics

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud logging metrics create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud logging metrics create - create a logs-based metric

SYNOPSIS
    gcloud logging metrics create METRIC_NAME
        (--config-from-file=PATH_TO_FILE
          | [--description=DESCRIPTION --log-filter=LOG_FILTER
          : --bucket-name=BUCKET_NAME]) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a logs-based metric to count the number of log entries that match a
    filter expression. Logs-based metrics can also be used to extract values
    from logs and create a distribution of the values.

    For more information, see the logs-based metrics overview at:
    https://cloud.google.com/logging/docs/logs-based-metrics.

EXAMPLES
    To create a metric that counts the number of log entries with a severity
    level higher than WARNING, run:

        $ gcloud logging metrics create high_severity_count \
            --description="Number of high severity log entries" \
            --log-filter="severity > WARNING" \
            --project=PROJECT_ID

    Detailed information about filters can be found at:
    https://cloud.google.com/logging/docs/view/logging-query-language

    To create a metric that uses advanced features like distribution or
    user-defined labels, run:

        $ gcloud logging metrics create my_metric \
            --config-from-file=$PATH_TO_FILE \
            --project=PROJECT_ID

    The config file can be in YAML or JSON format. Detailed information about
    how to configure metrics can be found at:
    https://cloud.google.com/logging/docs/reference/v2/rest/v2/projects.metrics#LogMetric.

    For an example of the file structure for a distribution metric, see:
    https://cloud.google.com/logging/docs/logs-based-metrics/distribution-metrics#example.

    To create a bucket log-based metric, run:

        $ gcloud logging metrics create my_bucket_metric \
            --description="DESCRIPTION" --log-filter="LOG_FILTER" \
            --bucket-name="BUCKET_NAME" \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     METRIC_NAME
        The name of the new metric.

REQUIRED FLAGS
     Data about the new metric.

     Exactly one of these must be specified:

       --config-from-file=PATH_TO_FILE
          A path to a YAML or JSON file specifying the logs-based metric to
          create. For an example of the file structure, see
          https://cloud.google.com/logging/docs/logs-based-metrics/distribution-metrics#example.
          Use a full or relative path to a local file containing the value of
          config.

       Or at least one of these can be specified:

         A group of arguments to specify simple counter logs-based metrics.

         --description=DESCRIPTION
            The metric's description.

            This flag argument must be specified if any of the other arguments
            in this group are specified.

         --log-filter=LOG_FILTER
            The metric's filter expression.

            This flag argument must be specified if any of the other arguments
            in this group are specified.

         --bucket-name=BUCKET_NAME
            The Log Bucket name which owns the log-based metric.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha logging metrics create

        $ gcloud beta logging metrics create
```

Adapted (not in the official docs): runnable form of the example(s) above: `$VARIABLE` placeholders are quoted and the corrections listed in Notes are applied.

```bash
gcloud logging metrics create my_metric \
    --config-from-file="${PATH_TO_FILE}" \
    --project=PROJECT_ID
```

### gcloud logging metrics delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud logging metrics delete - delete a logs-based metric

SYNOPSIS
    gcloud logging metrics delete METRIC_NAME [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a logs-based metric called high_severity_count.

EXAMPLES
    To delete a metric called high_severity_count, run:

        $ gcloud logging metrics delete high_severity_count \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     METRIC_NAME
        The name of the metric to delete.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha logging metrics delete

        $ gcloud beta logging metrics delete
```

### gcloud logging metrics describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud logging metrics describe - display the definition of a logs-based
        metric

SYNOPSIS
    gcloud logging metrics describe METRIC_NAME [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Show the definition of a logs-based metric.

EXAMPLES
    To show the definition of a metric called high_severity_count, run:

        $ gcloud logging metrics describe high_severity_count \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     METRIC_NAME
        The name of the metric.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha logging metrics describe

        $ gcloud beta logging metrics describe
```

### gcloud logging metrics list

```text
NAME
    gcloud logging metrics list - display all logs-based metrics

SYNOPSIS
    gcloud logging metrics list [--filter=EXPRESSION] [--limit=LIMIT]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List all logs-based metrics.

EXAMPLES
    To list the top 10 logs-based metrics, run:

        $ gcloud logging metrics list --limit=10

LIST COMMAND FLAGS
     --filter=EXPRESSION
        Apply a Boolean filter EXPRESSION to each resource item to be listed.
        If the expression evaluates True, then that item is listed. For more
        details and examples of filter expressions, run $ gcloud topic filters.
        This flag interacts with other flags that are applied in this order:
        --flatten, --sort-by, --filter, --limit.

     --limit=LIMIT
        Maximum number of resources to list. The default is unlimited. This
        flag interacts with other flags that are applied in this order:
        --flatten, --sort-by, --filter, --limit.

     --sort-by=[FIELD,...]
        Comma-separated list of resource field key names to sort by. The
        default order is ascending. Prefix a field with ``~'' for descending
        order on that field. This flag interacts with other flags that are
        applied in this order: --flatten, --sort-by, --filter, --limit.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha logging metrics list

        $ gcloud beta logging metrics list
```

### gcloud logging metrics update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`METRIC_NAME_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud logging metrics update - update the definition of a logs-based
        metric

SYNOPSIS
    gcloud logging metrics update METRIC_NAME
        (--config-from-file=PATH_TO_FILE | --bucket-name=BUCKET_NAME
          --description=DESCRIPTION --log-filter=LOG_FILTER)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update the description or the filter expression of an existing logs-based
    metric.

    For more information, see the logs-based metrics overview at:
    https://cloud.google.com/logging/docs/logs-based-metrics.

EXAMPLES
    To update the description of a metric called high_severity_count, run:

        $ gcloud logging metrics update high_severity_count \
            --description="Count of high-severity log entries." \
            --project=PROJECT_ID

    To update the filter expression of the metric, run:

        $ gcloud logging metrics update high_severity_count \
            --log-filter="severity >= WARNING" \
            --project=PROJECT_ID

    Detailed information about filters can be found at:
    https://cloud.google.com/logging/docs/view/logging-query-language

    For advanced features such as user-defined labels and distribution metrics,
    update using a config file:

        $ gcloud logging metrics update high_severity_count \
            --config-from-file=$PATH_TO_FILE \
            --project=PROJECT_ID

    The config file should be in YAML format. Detailed information about how to
    configure metrics can be found at:
    https://cloud.google.com/logging/docs/reference/v2/rest/v2/projects.metrics#LogMetric.

    For an example of the file structure for a distribution metric, see:
    https://cloud.google.com/logging/docs/logs-based-metrics/distribution-metrics#example.

    Any top-level fields in the LogMetric definition that aren't specified in
    the config file will not be updated in the metric.

    To update the bucket associated with a bucket log-based metric, run:

        $ gcloud logging metrics update METRIC_NAME_ID \
            --bucket-name="NEW_BUCKET_NAME" \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     METRIC_NAME
        The name of the log-based metric to update.

REQUIRED FLAGS
     Data about the metric to update.

     Exactly one of these must be specified:

       --config-from-file=PATH_TO_FILE
          A path to a YAML file specifying the updates to be made to the
          logs-based metric. For an example of the file structure, see
          https://cloud.google.com/logging/docs/logs-based-metrics/distribution-metrics#example.
          Use a full or relative path to a local file containing the value of
          config.

       Or at least one of these can be specified:

         Arguments to specify information about simple counter logs-based
         metrics.

         --bucket-name=BUCKET_NAME
            The Log Bucket name which owns the log-based metric.

         --description=DESCRIPTION
            A new description for the metric. If omitted, the description is
            not changed.

         --log-filter=LOG_FILTER
            A new filter string for the metric. If omitted, the filter is not
            changed.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha logging metrics update

        $ gcloud beta logging metrics update
```

Adapted (not in the official docs): runnable form of the example(s) above: `$VARIABLE` placeholders are quoted and the corrections listed in Notes are applied.

```bash
gcloud logging metrics update high_severity_count \
    --config-from-file="${PATH_TO_FILE}" \
    --project=PROJECT_ID
```

### gcloud beta logging metrics create

```text
NAME
    gcloud beta logging metrics create - create a logs-based metric

SYNOPSIS
    gcloud beta logging metrics create METRIC_NAME
        (--config-from-file=PATH_TO_FILE
          | [--description=DESCRIPTION --log-filter=LOG_FILTER
          : --bucket-name=BUCKET_NAME]) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta logging metrics delete

```text
NAME
    gcloud beta logging metrics delete - delete a logs-based metric

SYNOPSIS
    gcloud beta logging metrics delete METRIC_NAME [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta logging metrics describe

```text
NAME
    gcloud beta logging metrics describe - display the definition of a
        logs-based metric

SYNOPSIS
    gcloud beta logging metrics describe METRIC_NAME [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta logging metrics list

```text
NAME
    gcloud beta logging metrics list - display all logs-based metrics

SYNOPSIS
    gcloud beta logging metrics list [--filter=EXPRESSION] [--limit=LIMIT]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta logging metrics update

```text
NAME
    gcloud beta logging metrics update - update the definition of a logs-based
        metric

SYNOPSIS
    gcloud beta logging metrics update METRIC_NAME
        (--config-from-file=PATH_TO_FILE | --bucket-name=BUCKET_NAME
          --description=DESCRIPTION --log-filter=LOG_FILTER)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha logging metrics create

```text
NAME
    gcloud alpha logging metrics create - create a logs-based metric

SYNOPSIS
    gcloud alpha logging metrics create METRIC_NAME
        (--config-from-file=PATH_TO_FILE
          | [--description=DESCRIPTION --log-filter=LOG_FILTER
          : --bucket-name=BUCKET_NAME]) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha logging metrics delete

```text
NAME
    gcloud alpha logging metrics delete - delete a logs-based metric

SYNOPSIS
    gcloud alpha logging metrics delete METRIC_NAME [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha logging metrics describe

```text
NAME
    gcloud alpha logging metrics describe - display the definition of a
        logs-based metric

SYNOPSIS
    gcloud alpha logging metrics describe METRIC_NAME [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha logging metrics list

```text
NAME
    gcloud alpha logging metrics list - display all logs-based metrics

SYNOPSIS
    gcloud alpha logging metrics list [--filter=EXPRESSION] [--limit=LIMIT]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha logging metrics update

```text
NAME
    gcloud alpha logging metrics update - update the definition of a logs-based
        metric

SYNOPSIS
    gcloud alpha logging metrics update METRIC_NAME
        (--config-from-file=PATH_TO_FILE | --bucket-name=BUCKET_NAME
          --description=DESCRIPTION --log-filter=LOG_FILTER)
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud logging metrics create` | `METRIC_NAME` | POSITIONAL ARGUMENTS | The name of the new metric. |
| `gcloud logging metrics create` | `--config-from-file=PATH_TO_FILE` | REQUIRED FLAGS | A path to a YAML or JSON file specifying the logs-based metric to create. |
| `gcloud logging metrics create` | `--description=DESCRIPTION` | REQUIRED FLAGS | The metric's description. |
| `gcloud logging metrics create` | `--log-filter=LOG_FILTER` | REQUIRED FLAGS | The metric's filter expression. |
| `gcloud logging metrics create` | `--bucket-name=BUCKET_NAME` | REQUIRED FLAGS | The Log Bucket name which owns the log-based metric. |
| `gcloud logging metrics delete` | `METRIC_NAME` | POSITIONAL ARGUMENTS | The name of the metric to delete. |
| `gcloud logging metrics describe` | `METRIC_NAME` | POSITIONAL ARGUMENTS | The name of the metric. |
| `gcloud logging metrics list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud logging metrics list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud logging metrics list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud logging metrics update` | `METRIC_NAME` | POSITIONAL ARGUMENTS | The name of the log-based metric to update. |
| `gcloud logging metrics update` | `--config-from-file=PATH_TO_FILE` | REQUIRED FLAGS | A path to a YAML file specifying the updates to be made to the logs-based metric. |
| `gcloud logging metrics update` | `--bucket-name=BUCKET_NAME` | REQUIRED FLAGS | The Log Bucket name which owns the log-based metric. |
| `gcloud logging metrics update` | `--description=DESCRIPTION` | REQUIRED FLAGS | A new description for the metric. |
| `gcloud logging metrics update` | `--log-filter=LOG_FILTER` | REQUIRED FLAGS | A new filter string for the metric. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`METRIC_NAME_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/logging/metrics (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
