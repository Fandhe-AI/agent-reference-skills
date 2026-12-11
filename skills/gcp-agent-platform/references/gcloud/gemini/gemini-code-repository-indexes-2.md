---
source: https://docs.cloud.google.com/sdk/gcloud/reference/gemini/code-repository-indexes
---

# gcloud gemini code-repository-indexes (part 2/2)

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud gemini code-repository-indexes update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder, also in its description; the `update` example passes `my-instance` without backticks (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud gemini code-repository-indexes update - update the configuration of
        a code repository index instance

SYNOPSIS
    gcloud gemini code-repository-indexes update
        (CODE_REPOSITORY_INDEX : --location=LOCATION) [--async]
        [--request-id=REQUEST_ID]
        [--labels=[LABELS,...]
          | --update-labels=[UPDATE_LABELS,...] --clear-labels
          | --remove-labels=REMOVE_LABELS] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update the configuration of a code repository index instance.

EXAMPLES
    To update code repository index instance my-instance in project PROJECT_ID
    and location us-central1 with new labels, run:

        $ gcloud gemini code-repository-indexes update my-instance \
            --project=PROJECT_ID --location=us-central1 \
            --labels='{"my_label": "my_value"}'

POSITIONAL ARGUMENTS
     CodeRepositoryIndex resource - Identifier. name of resource The arguments
     in this group can be used to specify the attributes of this resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

     To set the project attribute:
      * provide the argument code_repository_index on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CODE_REPOSITORY_INDEX
          ID of the codeRepositoryIndex or fully qualified identifier for the
          codeRepositoryIndex.

          To set the code_repository_index attribute:
          + provide the argument code_repository_index on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the codeRepositoryIndex resource.

          To set the location attribute:
          + provide the argument code_repository_index on the command line
            with a fully specified name;
          + provide the argument --location on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --request-id=REQUEST_ID
        An optional request ID to identify requests. Specify a unique request
        ID so that if you must retry your request, the server will know to
        ignore the request if it has already been completed. The server will
        guarantee that for at least 60 minutes since the first request.

        The request ID must be a valid UUID with the exception that zero UUID
        is not supported (00000000-0000-0000-0000-000000000000).

     Update labels.

     At most one of these can be specified:

       --labels=[LABELS,...]
          Set labels to new value. Labels as key value pairs.

           KEY
              Keys must start with a lowercase character and contain only
              hyphens (-), underscores (_), lowercase characters, and numbers.

           VALUE
              Values must contain only hyphens (-), underscores (_), lowercase
              characters, and numbers.

          Shorthand Example:

              --labels=string=string

          JSON Example:

              --labels='{"string": "string"}'

          File Example:

              --labels=path_to_file.(yaml|json)

       Or at least one of these can be specified:

         --update-labels=[UPDATE_LABELS,...]
            Update labels value or add key value pair. Labels as key value
            pairs.

             KEY
                Keys must start with a lowercase character and contain only
                hyphens (-), underscores (_), lowercase characters, and
                numbers.

             VALUE
                Values must contain only hyphens (-), underscores (_),
                lowercase characters, and numbers.

            Shorthand Example:

                --update-labels=string=string

            JSON Example:

                --update-labels='{"string": "string"}'

            File Example:

                --update-labels=path_to_file.(yaml|json)

         At most one of these can be specified:

           --clear-labels
              Clear labels value and set to empty map.

           --remove-labels=REMOVE_LABELS
              Remove existing value from map labels. Sets remove_labels value.

              Shorthand Example:

                  --remove-labels=string,string

              JSON Example:

                  --remove-labels=["string"]

              File Example:

                  --remove-labels=path_to_file.(yaml|json)

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the cloudaicompanion/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/gemini
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud gemini code-repository-indexes update` | `CODE_REPOSITORY_INDEX` | POSITIONAL ARGUMENTS | ID of the codeRepositoryIndex or fully qualified identifier for the codeRepositoryIndex. |
| `gcloud gemini code-repository-indexes update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the codeRepositoryIndex resource. |
| `gcloud gemini code-repository-indexes update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud gemini code-repository-indexes update` | `--request-id=REQUEST_ID` | FLAGS | An optional request ID to identify requests. |
| `gcloud gemini code-repository-indexes update` | `--labels=[LABELS,...]` | FLAGS | Set labels to new value. |
| `gcloud gemini code-repository-indexes update` | `--update-labels=[UPDATE_LABELS,...]` | FLAGS | Update labels value or add key value pair. |
| `gcloud gemini code-repository-indexes update` | `--clear-labels` | FLAGS | Clear labels value and set to empty map. |
| `gcloud gemini code-repository-indexes update` | `--remove-labels=REMOVE_LABELS` | FLAGS | Remove existing value from map labels. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-26) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs: the `update` example wraps the instance ID in backticks (`` `my-instance` ``), which a shell runs as command substitution, so no `CODE_REPOSITORY_INDEX` argument reaches gcloud; this page writes `my-instance` without backticks in the example, as the `create` and `delete` examples on these pages do (Adapted).
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the `update` example wraps the instance ID in backticks (`` `my-instance` ``), which a shell runs as command substitution, so no `CODE_REPOSITORY_INDEX` argument reaches gcloud; the runnable form quotes the ID with single quotes.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/gemini/code-repository-indexes (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
