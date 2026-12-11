---
source: https://docs.cloud.google.com/sdk/gcloud/reference/functions/event-types
---

# gcloud functions event-types

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud functions event-types list

```text
NAME
    gcloud functions event-types list - list types of events that can be a
        trigger for a Google Cloud Function

SYNOPSIS
    gcloud functions event-types list [--gen2] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud functions event-types list displays types of events that can be a
    trigger for a Google Cloud Function.

      o For an event type, EVENT_TYPE_DEFAULT marks whether the given event
        type is the default (in which case the --trigger-event flag may be
        omitted).
      o For a resource, RESOURCE_OPTIONAL marks whether the resource has a
        corresponding default value (in which case the --trigger-resource flag
        may be omitted).

FLAGS
     --gen2
        If enabled, this command will use Cloud Functions (Second generation).
        If disabled with --no-gen2, Cloud Functions (First generation) will be
        used. If not specified, the value of this flag will be taken from the
        functions/gen2 configuration property.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha functions event-types list

        $ gcloud beta functions event-types list
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`.

```bash
gcloud functions event-types list \
    --project=PROJECT_ID
```

### gcloud beta functions event-types list

```text
NAME
    gcloud beta functions event-types list - list types of events that can be a
        trigger for a Google Cloud Function

SYNOPSIS
    gcloud beta functions event-types list [--gen2] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha functions event-types list

```text
NAME
    gcloud alpha functions event-types list - list types of events that can be
        a trigger for a Google Cloud Function

SYNOPSIS
    gcloud alpha functions event-types list [--gen2] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud functions event-types list` | `--gen2` | FLAGS | If enabled, this command will use Cloud Functions (Second generation). |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud functions event-types list` has no EXAMPLES in any release track on this page; this page adds a minimal example after its help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values), and `--project=PROJECT_ID`; optional arguments are left out.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/functions/event-types (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
