---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/monitoring/metrics-scopes
---

# gcloud monitoring metrics-scopes

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta monitoring metrics-scopes create

Adapted (not in the official docs): in this help text, the `create` examples name the target project with the `PROJECT_ID` placeholder (and `METRICS_SCOPE_PROJECT_ID` for the metrics scope project), and the "assuming ... is the default project" clause is dropped because `--project` is given; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta monitoring metrics-scopes create - create a monitored project
        in a metrics scope

SYNOPSIS
    gcloud beta monitoring metrics-scopes create
        MONITORED_RESOURCE_CONTAINER_NAME [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    The following command adds a monitored project with the ID
    monitored-project-1 to a metrics scope with project id PROJECT_ID:

        $ gcloud beta monitoring metrics-scopes create \
            projects/monitored-project-1 --project=PROJECT_ID

    The following command adds a monitored project with the ID
    monitored-project-1 to a metrics scope with project id METRICS_SCOPE_PROJECT_ID:

        $ gcloud beta monitoring metrics-scopes create \
            locations/global/metricsScopes/METRICS_SCOPE_PROJECT_ID/projects/monitored-project-1 \
            --project=PROJECT_ID
```

### gcloud beta monitoring metrics-scopes delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder (and `METRICS_SCOPE_PROJECT_ID` for the metrics scope project), its descriptions say that the command removes (not adds) a monitored project, and the "default project" assumption is dropped because `--project` is given; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta monitoring metrics-scopes delete - delete a monitored project
        in a metrics scope

SYNOPSIS
    gcloud beta monitoring metrics-scopes delete
        MONITORED_RESOURCE_CONTAINER_NAME [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    The following command removes a monitored project with the ID
    monitored-project-1 from a metrics scope with project id PROJECT_ID:

        $ gcloud beta monitoring metrics-scopes delete \
            projects/monitored-project-1 --project=PROJECT_ID

    The following command removes a monitored project with the ID
    monitored-project-1 from a metrics scope with project id METRICS_SCOPE_PROJECT_ID:

        $ gcloud beta monitoring metrics-scopes delete \
            locations/global/metricsScopes/METRICS_SCOPE_PROJECT_ID/projects/monitored-project-1 \
            --project=PROJECT_ID
```

### gcloud beta monitoring metrics-scopes describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta monitoring metrics-scopes describe - describe a Cloud
        Monitoring metrics scope

SYNOPSIS
    gcloud beta monitoring metrics-scopes describe METRICS_SCOPE
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe a metrics scope contained within a specific project, run:

        $ gcloud beta monitoring metrics-scopes describe \
            MY-METRICS-SCOPE-PROJECT-ID \
            --project=PROJECT_ID

    To describe a metrics scope in JSON, run:

        $ gcloud beta monitoring metrics-scopes describe \
            MY-METRICS-SCOPE-PROJECT-ID --format=json \
            --project=PROJECT_ID

    To describe a metrics scope with a fully qualified metrics scope ID, run:

        $ gcloud beta monitoring metrics-scopes describe \
            locations/global/metricsScopes/MY-METRICS-SCOPE-PROJECT-ID \
            --project=PROJECT_ID
```

### gcloud beta monitoring metrics-scopes list

```text
NAME
    gcloud beta monitoring metrics-scopes list - list the metrics scopes
        monitoring the specified monitored resource container

SYNOPSIS
    gcloud beta monitoring metrics-scopes list
        MONITORED_RESOURCE_CONTAINER_NAME [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list the metrics scopes monitoring MY-PROJECT-ID

        $ gcloud beta monitoring metrics-scopes list projects/MY-PROJECT-ID
```

### gcloud alpha monitoring metrics-scopes create

```text
NAME
    gcloud alpha monitoring metrics-scopes create - create a monitored project
        in a metrics scope

SYNOPSIS
    gcloud alpha monitoring metrics-scopes create
        MONITORED_RESOURCE_CONTAINER_NAME [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha monitoring metrics-scopes delete

```text
NAME
    gcloud alpha monitoring metrics-scopes delete - delete a monitored project
        in a metrics scope

SYNOPSIS
    gcloud alpha monitoring metrics-scopes delete
        MONITORED_RESOURCE_CONTAINER_NAME [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha monitoring metrics-scopes describe

```text
NAME
    gcloud alpha monitoring metrics-scopes describe - describe a Cloud
        Monitoring metrics scope

SYNOPSIS
    gcloud alpha monitoring metrics-scopes describe METRICS_SCOPE
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha monitoring metrics-scopes list

```text
NAME
    gcloud alpha monitoring metrics-scopes list - list the metrics scopes
        monitoring the specified monitored resource container

SYNOPSIS
    gcloud alpha monitoring metrics-scopes list
        MONITORED_RESOURCE_CONTAINER_NAME [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta monitoring metrics-scopes create` | `MONITORED_RESOURCE_CONTAINER_NAME` | POSITIONAL ARGUMENTS | Monitored resource container (example - projects/PROJECT\_ID) project you want to create. |
| `gcloud beta monitoring metrics-scopes delete` | `MONITORED_RESOURCE_CONTAINER_NAME` | POSITIONAL ARGUMENTS | Monitored resource container (example - projects/PROJECT\_ID) project you want to delete. |
| `gcloud beta monitoring metrics-scopes describe` | `METRICS_SCOPE` | POSITIONAL ARGUMENTS | ID of the metrics\_scope or fully qualified identifier for the metrics\_scope. |
| `gcloud beta monitoring metrics-scopes list` | `MONITORED_RESOURCE_CONTAINER_NAME` | POSITIONAL ARGUMENTS | Monitored resource container (example - projects/PROJECT\_ID) project you want to list. |
| `gcloud beta monitoring metrics-scopes list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud beta monitoring metrics-scopes list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud beta monitoring metrics-scopes list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud beta monitoring metrics-scopes list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud beta monitoring metrics-scopes list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Corrected from the official docs: the `delete` examples in `gcloud help` say that the command "adds" a monitored project "to" a metrics scope, and repeat the `create` example text; this page says "removes ... from" and shows each example once.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/monitoring/metrics-scopes (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
