---
source: https://docs.cloud.google.com/sdk/gcloud/reference/observability/scopes
---

# gcloud observability scopes

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud observability scopes describe

Adapted (not in the official docs): in this help text, the `gcloud observability scopes describe` example adds the arguments that the SYNOPSIS requires (`SCOPE --location=LOCATION`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud observability scopes describe - describe scopes

SYNOPSIS
    gcloud observability scopes describe (SCOPE : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a scope

EXAMPLES
    To describe the scope, run:

        $ gcloud observability scopes describe SCOPE --location=LOCATION --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Scope resource - Name of the resource. The format is:

         projects/{project}/locations/{location}/scopes/{scope}

     The {location} field must be set to global. The {scope} field must be set
     to Default. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument scope on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       SCOPE
          ID of the scope or fully qualified identifier for the scope.

          To set the scope attribute:
          + provide the argument scope on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the scope resource.

          To set the location attribute:
          + provide the argument scope on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the observability/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/stackdriver/docs/

NOTES
    These variants are also available:

        $ gcloud alpha observability scopes describe

        $ gcloud beta observability scopes describe
```

### gcloud observability scopes update

Adapted (not in the official docs): in this help text, the `gcloud observability scopes update` example adds the arguments that the SYNOPSIS requires and a field to change (`SCOPE --location=LOCATION --log-scope=LOG_SCOPE`) and the target project (`--project=PROJECT_ID`), and its description is changed to match those arguments; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud observability scopes update - update scopes

SYNOPSIS
    gcloud observability scopes update (SCOPE : --location=LOCATION)
        [--log-scope=LOG_SCOPE] [--trace-scope=TRACE_SCOPE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a scope

EXAMPLES
    To update the log scope of the scope, run:

        $ gcloud observability scopes update SCOPE --location=LOCATION --log-scope=LOG_SCOPE --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Scope resource - Identifier. Name of the resource. The format is:

         projects/{project}/locations/{location}/scopes/{scope}

     The {location} field must be set to global. The {scope} field must be set
     to Default. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument scope on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       SCOPE
          ID of the scope or fully qualified identifier for the scope.

          To set the scope attribute:
          + provide the argument scope on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the scope resource.

          To set the location attribute:
          + provide the argument scope on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

FLAGS
     --log-scope=LOG_SCOPE
        The full resource name of the LogScope. For example:

            //logging.googleapis.com/projects/myproject/locations/global/logScopes/my-log-scope

     --trace-scope=TRACE_SCOPE
        The resource name of the TraceScope. For example:

            projects/myproject/locations/global/traceScopes/my-trace-scope

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the observability/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/stackdriver/docs/

NOTES
    These variants are also available:

        $ gcloud alpha observability scopes update

        $ gcloud beta observability scopes update
```

### gcloud beta observability scopes describe

```text
NAME
    gcloud beta observability scopes describe - describe scopes

SYNOPSIS
    gcloud beta observability scopes describe (SCOPE : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta observability scopes update

```text
NAME
    gcloud beta observability scopes update - update scopes

SYNOPSIS
    gcloud beta observability scopes update (SCOPE : --location=LOCATION)
        [--log-scope=LOG_SCOPE] [--trace-scope=TRACE_SCOPE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha observability scopes describe

```text
NAME
    gcloud alpha observability scopes describe - describe scopes

SYNOPSIS
    gcloud alpha observability scopes describe (SCOPE : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha observability scopes update

```text
NAME
    gcloud alpha observability scopes update - update scopes

SYNOPSIS
    gcloud alpha observability scopes update (SCOPE : --location=LOCATION)
        [--log-scope=LOG_SCOPE] [--trace-scope=TRACE_SCOPE]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud observability scopes describe` | `SCOPE` | POSITIONAL ARGUMENTS | ID of the scope or fully qualified identifier for the scope. |
| `gcloud observability scopes describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the scope resource. |
| `gcloud observability scopes update` | `SCOPE` | POSITIONAL ARGUMENTS | ID of the scope or fully qualified identifier for the scope. |
| `gcloud observability scopes update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the scope resource. |
| `gcloud observability scopes update` | `--log-scope=LOG_SCOPE` | FLAGS | The full resource name of the LogScope. |
| `gcloud observability scopes update` | `--trace-scope=TRACE_SCOPE` | FLAGS | The resource name of the TraceScope. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples that give only the command): the examples of `gcloud observability scopes describe` (added: `SCOPE --location=LOCATION`); `gcloud observability scopes update` (added: `SCOPE --location=LOCATION --log-scope=LOG_SCOPE`) in `gcloud help` give only the command, without the arguments that the SYNOPSIS requires; the examples here add them as the SYNOPSIS placeholders, plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property. Replace them with your values.
- Corrected from the official docs (update example): the `gcloud observability scopes update` example names no field to change; the example here adds `--log-scope=LOG_SCOPE`, the first update flag in the SYNOPSIS that takes a single value, and its description says which field it changes. Use the update flags on this page for other fields.
- Corrected from the official docs (example description): the description of the `gcloud observability scopes update` example in `gcloud help` ("To update the scope, run:") does not match the arguments that the example now passes; this page writes "To update the log scope of the scope, run:" (Adapted).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the `describe` example gives only the command, without the scope and `--location` that the SYNOPSIS requires (`gcloud observability scopes describe (SCOPE : --location=LOCATION)`; gcloud 593.0.0: "Must be specified"); the runnable form adds the SYNOPSIS placeholders.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the `update` example gives only the command, without the scope and `--location` that the SYNOPSIS requires (`gcloud observability scopes update (SCOPE : --location=LOCATION)`; gcloud 593.0.0: "Must be specified"); the runnable form adds the SYNOPSIS placeholders, and `--log-scope` (one of the optional change flags `--log-scope` / `--trace-scope`), since an update without a change flag has nothing to apply.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them); the examples that gave only the command add the SYNOPSIS placeholders (see the Corrected line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/observability/scopes (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
