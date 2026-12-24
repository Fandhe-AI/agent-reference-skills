---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/workload-manager/evaluations
---

# gcloud workload-manager evaluations

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta workload-manager evaluations describe

```text
NAME
    gcloud beta workload-manager evaluations describe - describe a Workload
        Manager evaluation

SYNOPSIS
    gcloud beta workload-manager evaluations describe
        (EVALUATION : --location=LOCATION) [--endpoint-mode=ENDPOINT_MODE]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe the evaluation my-evaluation in location us-central1, run:

        $ gcloud beta workload-manager evaluations describe my-evaluation \
            --location=us-central1
```

### gcloud beta workload-manager evaluations executions describe

```text
NAME
    gcloud beta workload-manager evaluations executions describe - describe a
        Workload Manager evaluation execution

SYNOPSIS
    gcloud beta workload-manager evaluations executions describe
        (EXECUTION : --evaluation=EVALUATION --location=LOCATION)
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe the execution my-execution under evaluation my-eval in location
    us-central1, run:

        $ gcloud beta workload-manager evaluations executions describe \
            my-execution --evaluation=my-eval --location=us-central1
```

### gcloud beta workload-manager evaluations executions list

```text
NAME
    gcloud beta workload-manager evaluations executions list - list Workload
        Manager evaluation executions

SYNOPSIS
    gcloud beta workload-manager evaluations executions list
        (--evaluation=EVALUATION : --location=LOCATION)
        [--endpoint-mode=ENDPOINT_MODE] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list all executions under evaluation my-eval in location us-central1,
    run:

        $ gcloud beta workload-manager evaluations executions list \
            --evaluation=my-eval --location=us-central1
```

### gcloud beta workload-manager evaluations executions list-results

```text
NAME
    gcloud beta workload-manager evaluations executions list-results - list
        results of a Workload Manager evaluation execution

SYNOPSIS
    gcloud beta workload-manager evaluations executions list-results
        (--execution=EXECUTION : --evaluation=EVALUATION --location=LOCATION)
        [--endpoint-mode=ENDPOINT_MODE] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list all results of execution my-execution under evaluation
    my-evaluation in location us-central1, run:

        $ gcloud beta workload-manager evaluations executions list-results \
            --execution=my-execution --evaluation=my-evaluation \
            --location=us-central1
```

### gcloud beta workload-manager evaluations executions list-scanned-resources

```text
NAME
    gcloud beta workload-manager evaluations executions list-scanned-resources
        - list scanned resources of a Workload Manager evaluation execution

SYNOPSIS
    gcloud beta workload-manager evaluations executions list-scanned-resources
        (--execution=EXECUTION : --evaluation=EVALUATION --location=LOCATION)
        [--endpoint-mode=ENDPOINT_MODE] [--rule=RULE] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list scanned resources of execution my-execution under evaluation
    my-evaluation in location us-central1, run:

        $ gcloud beta workload-manager evaluations executions \
            list-scanned-resources --execution=my-execution \
            --evaluation=my-evaluation --location=us-central1
```

### gcloud beta workload-manager evaluations list

```text
NAME
    gcloud beta workload-manager evaluations list - list Workload Manager
        evaluations

SYNOPSIS
    gcloud beta workload-manager evaluations list --location=LOCATION
        [--endpoint-mode=ENDPOINT_MODE] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list all evaluations in the location us-central1, run:

        $ gcloud beta workload-manager evaluations list \
            --location=us-central1
```

### gcloud alpha workload-manager evaluations describe

```text
NAME
    gcloud alpha workload-manager evaluations describe - describe a Workload
        Manager evaluation

SYNOPSIS
    gcloud alpha workload-manager evaluations describe
        (EVALUATION : --location=LOCATION) [--endpoint-mode=ENDPOINT_MODE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha workload-manager evaluations executions describe

```text
NAME
    gcloud alpha workload-manager evaluations executions describe - describe a
        Workload Manager evaluation execution

SYNOPSIS
    gcloud alpha workload-manager evaluations executions describe
        (EXECUTION : --evaluation=EVALUATION --location=LOCATION)
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha workload-manager evaluations executions list

```text
NAME
    gcloud alpha workload-manager evaluations executions list - list Workload
        Manager evaluation executions

SYNOPSIS
    gcloud alpha workload-manager evaluations executions list
        (--evaluation=EVALUATION : --location=LOCATION)
        [--endpoint-mode=ENDPOINT_MODE] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha workload-manager evaluations executions list-results

```text
NAME
    gcloud alpha workload-manager evaluations executions list-results - list
        results of a Workload Manager evaluation execution

SYNOPSIS
    gcloud alpha workload-manager evaluations executions list-results
        (--execution=EXECUTION : --evaluation=EVALUATION --location=LOCATION)
        [--endpoint-mode=ENDPOINT_MODE] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha workload-manager evaluations executions list-scanned-resources

```text
NAME
    gcloud alpha workload-manager evaluations executions list-scanned-resources
        - list scanned resources of a Workload Manager evaluation execution

SYNOPSIS
    gcloud alpha workload-manager evaluations executions list-scanned-resources
        (--execution=EXECUTION : --evaluation=EVALUATION --location=LOCATION)
        [--endpoint-mode=ENDPOINT_MODE] [--rule=RULE] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha workload-manager evaluations list

```text
NAME
    gcloud alpha workload-manager evaluations list - list Workload Manager
        evaluations

SYNOPSIS
    gcloud alpha workload-manager evaluations list --location=LOCATION
        [--endpoint-mode=ENDPOINT_MODE] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta workload-manager evaluations describe` | `EVALUATION` | POSITIONAL ARGUMENTS | ID of the evaluation or fully qualified identifier for the evaluation. |
| `gcloud beta workload-manager evaluations describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The Cloud location for the evaluation. |
| `gcloud beta workload-manager evaluations describe` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud beta workload-manager evaluations executions describe` | `EXECUTION` | POSITIONAL ARGUMENTS | ID of the execution or fully qualified identifier for the execution. |
| `gcloud beta workload-manager evaluations executions describe` | `--evaluation=EVALUATION` | POSITIONAL ARGUMENTS | The evaluation ID. |
| `gcloud beta workload-manager evaluations executions describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The Cloud location for the execution. |
| `gcloud beta workload-manager evaluations executions describe` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud beta workload-manager evaluations executions list` | `--evaluation=EVALUATION` | REQUIRED FLAGS | ID of the evaluation or fully qualified identifier for the evaluation. |
| `gcloud beta workload-manager evaluations executions list` | `--location=LOCATION` | REQUIRED FLAGS | The Cloud location for the evaluation. |
| `gcloud beta workload-manager evaluations executions list` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud beta workload-manager evaluations executions list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud beta workload-manager evaluations executions list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud beta workload-manager evaluations executions list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud beta workload-manager evaluations executions list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud beta workload-manager evaluations executions list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud beta workload-manager evaluations executions list-results` | `--execution=EXECUTION` | REQUIRED FLAGS | ID of the execution or fully qualified identifier for the execution. |
| `gcloud beta workload-manager evaluations executions list-results` | `--evaluation=EVALUATION` | REQUIRED FLAGS | The evaluation ID. |
| `gcloud beta workload-manager evaluations executions list-results` | `--location=LOCATION` | REQUIRED FLAGS | The Cloud location for the execution. |
| `gcloud beta workload-manager evaluations executions list-results` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud beta workload-manager evaluations executions list-results` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud beta workload-manager evaluations executions list-results` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud beta workload-manager evaluations executions list-results` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud beta workload-manager evaluations executions list-results` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud beta workload-manager evaluations executions list-scanned-resources` | `--execution=EXECUTION` | REQUIRED FLAGS | ID of the execution or fully qualified identifier for the execution. |
| `gcloud beta workload-manager evaluations executions list-scanned-resources` | `--evaluation=EVALUATION` | REQUIRED FLAGS | The evaluation ID. |
| `gcloud beta workload-manager evaluations executions list-scanned-resources` | `--location=LOCATION` | REQUIRED FLAGS | The Cloud location for the execution. |
| `gcloud beta workload-manager evaluations executions list-scanned-resources` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud beta workload-manager evaluations executions list-scanned-resources` | `--rule=RULE` | FLAGS | Rule name to filter scanned resources by. |
| `gcloud beta workload-manager evaluations executions list-scanned-resources` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud beta workload-manager evaluations executions list-scanned-resources` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud beta workload-manager evaluations executions list-scanned-resources` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud beta workload-manager evaluations executions list-scanned-resources` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud beta workload-manager evaluations list` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud beta workload-manager evaluations list` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud beta workload-manager evaluations list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud beta workload-manager evaluations list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud beta workload-manager evaluations list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud beta workload-manager evaluations list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud beta workload-manager evaluations list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23).
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/workload-manager/evaluations (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
