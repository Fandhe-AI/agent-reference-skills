---
source: https://docs.cloud.google.com/sdk/gcloud/reference/asset/saved-queries
---

# gcloud asset saved-queries

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud asset saved-queries create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder, also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud asset saved-queries create - create a Cloud Asset Inventory saved
        query

SYNOPSIS
    gcloud asset saved-queries create QUERY_ID
        --query-file-path=QUERY_FILE_PATH
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID) [--description=DESCRIPTION]
        [--labels=[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a new Cloud Asset Inventory saved query.

EXAMPLES
    To create a new saved 'query-id-1' in project 'PROJECT_ID' with the content of the
    query stored locally in query.json, run:

        $ gcloud asset saved-queries create query-id-1 --project=PROJECT_ID \
            --query-file-path=./query-content.json \
            --description="This is an example saved query with query id query-id-1" --labels="key1=val1"

POSITIONAL ARGUMENTS
     QUERY_ID
        Saved query identifier being created. It must be unique under the
        specified parent resource project/folder/organization.

REQUIRED FLAGS
     --query-file-path=QUERY_FILE_PATH
        Path to JSON or YAML file that contains the query.

     Exactly one of these must be specified:

       --folder=FOLDER_ID
          Folder of the saved query.

       --organization=ORGANIZATION_ID
          Organization of the saved query.

       --project=PROJECT_ID
          Project of the saved query.

          The Google Cloud project ID to use for this invocation. If omitted,
          then the current project is assumed; the current project can be
          listed using gcloud config list --format='text(core.project)' and can
          be set using gcloud config set project PROJECTID.

          --project and its fallback core/project property play two roles in
          the invocation: they specify both the project of the resource to
          operate on, and the project for API enablement checks, quota, and
          billing. To specify a different project for quota and billing, use
          the --billing-project flag or the billing/quota_project property.

OPTIONAL FLAGS
     --description=DESCRIPTION
        A string describing the query.

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha asset saved-queries create

        $ gcloud beta asset saved-queries create
```

### gcloud asset saved-queries delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud asset saved-queries delete - delete a Cloud Asset Inventory saved
        query

SYNOPSIS
    gcloud asset saved-queries delete QUERY_ID
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a Cloud Asset Inventory saved query.

EXAMPLES
    To delete a saved query with id 'query1' in project 'PROJECT_ID', run:

        $ gcloud asset saved-queries delete query1 --project=PROJECT_ID

POSITIONAL ARGUMENTS
     QUERY_ID
        Asset saved query identifier to be deleted. It must be unique under the
        specified parent resource project/folder/organization.

REQUIRED FLAGS
     Exactly one of these must be specified:

       --folder=FOLDER_ID
          Folder of the saved query.

       --organization=ORGANIZATION_ID
          Organization of the saved query.

       --project=PROJECT_ID
          Project of the saved query.

          The Google Cloud project ID to use for this invocation. If omitted,
          then the current project is assumed; the current project can be
          listed using gcloud config list --format='text(core.project)' and can
          be set using gcloud config set project PROJECTID.

          --project and its fallback core/project property play two roles in
          the invocation: they specify both the project of the resource to
          operate on, and the project for API enablement checks, quota, and
          billing. To specify a different project for quota and billing, use
          the --billing-project flag or the billing/quota_project property.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha asset saved-queries delete

        $ gcloud beta asset saved-queries delete
```

### gcloud asset saved-queries describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud asset saved-queries describe - describe a Cloud Asset Inventory
        saved query

SYNOPSIS
    gcloud asset saved-queries describe QUERY_ID
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a Cloud Asset Inventory saved query.

EXAMPLES
    To describe a saved query with query id 'query1' in project 'PROJECT_ID', run:

        $ gcloud asset saved-queries describe query1 --project=PROJECT_ID

POSITIONAL ARGUMENTS
     QUERY_ID
        Asset Saved Query identifier being described. It must be unique under
        the specified parent resource: project/folder/organization.

REQUIRED FLAGS
     Exactly one of these must be specified:

       --folder=FOLDER_ID
          Folder of the saved query.

       --organization=ORGANIZATION_ID
          Organization of the saved query.

       --project=PROJECT_ID
          Project of the saved query.

          The Google Cloud project ID to use for this invocation. If omitted,
          then the current project is assumed; the current project can be
          listed using gcloud config list --format='text(core.project)' and can
          be set using gcloud config set project PROJECTID.

          --project and its fallback core/project property play two roles in
          the invocation: they specify both the project of the resource to
          operate on, and the project for API enablement checks, quota, and
          billing. To specify a different project for quota and billing, use
          the --billing-project flag or the billing/quota_project property.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha asset saved-queries describe

        $ gcloud beta asset saved-queries describe
```

### gcloud asset saved-queries list

```text
NAME
    gcloud asset saved-queries list - list Cloud Asset Inventory saved query

SYNOPSIS
    gcloud asset saved-queries list
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List Cloud Asset Inventory saved queries under a parent resource.

EXAMPLES
    To list saved queries in organization 'org1', run:

        $ gcloud asset saved-queries list --organization=org1

REQUIRED FLAGS
     Exactly one of these must be specified:

       --folder=FOLDER_ID
          Folder of the saved query.

       --organization=ORGANIZATION_ID
          Organization of the saved query.

       --project=PROJECT_ID
          Project of the saved query.

          The Google Cloud project ID to use for this invocation. If omitted,
          then the current project is assumed; the current project can be
          listed using gcloud config list --format='text(core.project)' and can
          be set using gcloud config set project PROJECTID.

          --project and its fallback core/project property play two roles in
          the invocation: they specify both the project of the resource to
          operate on, and the project for API enablement checks, quota, and
          billing. To specify a different project for quota and billing, use
          the --billing-project flag or the billing/quota_project property.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha asset saved-queries list

        $ gcloud beta asset saved-queries list
```

### gcloud asset saved-queries update

Adapted (not in the official docs): in this help text, the `--clear-labels` examples in the flag descriptions add the arguments that the SYNOPSIS requires and the target project (`QUERY_ID --folder=FOLDER_ID`); the `update` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud asset saved-queries update - update an existing Cloud Asset
        Inventory saved query

SYNOPSIS
    gcloud asset saved-queries update QUERY_ID
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID) [--description=DESCRIPTION]
        [--query-file-path=QUERY_FILE_PATH] [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update an existing Cloud Asset Inventory saved query.

EXAMPLES
    To update the content of an existing saved query, run:

        $ gcloud asset saved-queries update query-id-1 --project=PROJECT_ID \
            --query-file-path=./query-content.json \
            --description="updating a query with query id query-id-1" \
            --update-labels="key1=val1"

POSITIONAL ARGUMENTS
     QUERY_ID
        Saved query identifier being updated. It must be unique under the
        specified parent resource project/folder/organization.

REQUIRED FLAGS
     Exactly one of these must be specified:

       --folder=FOLDER_ID
          Folder of the saved query.

       --organization=ORGANIZATION_ID
          Organization of the saved query.

       --project=PROJECT_ID
          Project of the saved query.

          The Google Cloud project ID to use for this invocation. If omitted,
          then the current project is assumed; the current project can be
          listed using gcloud config list --format='text(core.project)' and can
          be set using gcloud config set project PROJECTID.

          --project and its fallback core/project property play two roles in
          the invocation: they specify both the project of the resource to
          operate on, and the project for API enablement checks, quota, and
          billing. To specify a different project for quota and billing, use
          the --billing-project flag or the billing/quota_project property.

OPTIONAL FLAGS
     --description=DESCRIPTION
        A string describing the query.

     --query-file-path=QUERY_FILE_PATH
        Path to JSON or YAML file that contains the query.

     --update-labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to update. If a label exists, its value
        is modified. Otherwise, a new label is created.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     At most one of these can be specified:

       --clear-labels
          Remove all labels. If --update-labels is also specified then
          --clear-labels is applied first.

          For example, to remove all labels:

              $ gcloud asset saved-queries update QUERY_ID --folder=FOLDER_ID --clear-labels

          To remove all existing labels and create two new labels, foo and baz:

              $ gcloud asset saved-queries update QUERY_ID --folder=FOLDER_ID --clear-labels \
                --update-labels foo=bar,baz=qux

       --remove-labels=[KEY,...]
          List of label keys to remove. If a label does not exist it is
          silently ignored. If --update-labels is also specified then
          --update-labels is applied first.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha asset saved-queries update

        $ gcloud beta asset saved-queries update
```

### gcloud beta asset saved-queries create

```text
NAME
    gcloud beta asset saved-queries create - create a Cloud Asset Inventory
        saved query

SYNOPSIS
    gcloud beta asset saved-queries create QUERY_ID
        --query-file-path=QUERY_FILE_PATH
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID) [--description=DESCRIPTION]
        [--labels=[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta asset saved-queries delete

```text
NAME
    gcloud beta asset saved-queries delete - delete a Cloud Asset Inventory
        saved query

SYNOPSIS
    gcloud beta asset saved-queries delete QUERY_ID
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta asset saved-queries describe

```text
NAME
    gcloud beta asset saved-queries describe - describe a Cloud Asset Inventory
        saved query

SYNOPSIS
    gcloud beta asset saved-queries describe QUERY_ID
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta asset saved-queries list

```text
NAME
    gcloud beta asset saved-queries list - list Cloud Asset Inventory saved
        query

SYNOPSIS
    gcloud beta asset saved-queries list
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta asset saved-queries update

```text
NAME
    gcloud beta asset saved-queries update - update an existing Cloud Asset
        Inventory saved query

SYNOPSIS
    gcloud beta asset saved-queries update QUERY_ID
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID) [--description=DESCRIPTION]
        [--query-file-path=QUERY_FILE_PATH] [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha asset saved-queries create

```text
NAME
    gcloud alpha asset saved-queries create - create a Cloud Asset Inventory
        saved query

SYNOPSIS
    gcloud alpha asset saved-queries create QUERY_ID
        --query-file-path=QUERY_FILE_PATH
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID) [--description=DESCRIPTION]
        [--labels=[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha asset saved-queries delete

```text
NAME
    gcloud alpha asset saved-queries delete - delete a Cloud Asset Inventory
        saved query

SYNOPSIS
    gcloud alpha asset saved-queries delete QUERY_ID
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha asset saved-queries describe

```text
NAME
    gcloud alpha asset saved-queries describe - describe a Cloud Asset
        Inventory saved query

SYNOPSIS
    gcloud alpha asset saved-queries describe QUERY_ID
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha asset saved-queries list

```text
NAME
    gcloud alpha asset saved-queries list - list Cloud Asset Inventory saved
        query

SYNOPSIS
    gcloud alpha asset saved-queries list
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha asset saved-queries update

```text
NAME
    gcloud alpha asset saved-queries update - update an existing Cloud Asset
        Inventory saved query

SYNOPSIS
    gcloud alpha asset saved-queries update QUERY_ID
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID) [--description=DESCRIPTION]
        [--query-file-path=QUERY_FILE_PATH] [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud asset saved-queries create` | `QUERY_ID` | POSITIONAL ARGUMENTS | Saved query identifier being created. |
| `gcloud asset saved-queries create` | `--query-file-path=QUERY_FILE_PATH` | REQUIRED FLAGS | Path to JSON or YAML file that contains the query. |
| `gcloud asset saved-queries create` | `--folder=FOLDER_ID` | REQUIRED FLAGS | Folder of the saved query. |
| `gcloud asset saved-queries create` | `--organization=ORGANIZATION_ID` | REQUIRED FLAGS | Organization of the saved query. |
| `gcloud asset saved-queries create` | `--project=PROJECT_ID` | REQUIRED FLAGS | Project of the saved query. |
| `gcloud asset saved-queries create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | A string describing the query. |
| `gcloud asset saved-queries create` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud asset saved-queries delete` | `QUERY_ID` | POSITIONAL ARGUMENTS | Asset saved query identifier to be deleted. |
| `gcloud asset saved-queries delete` | `--folder=FOLDER_ID` | REQUIRED FLAGS | Folder of the saved query. |
| `gcloud asset saved-queries delete` | `--organization=ORGANIZATION_ID` | REQUIRED FLAGS | Organization of the saved query. |
| `gcloud asset saved-queries delete` | `--project=PROJECT_ID` | REQUIRED FLAGS | Project of the saved query. |
| `gcloud asset saved-queries describe` | `QUERY_ID` | POSITIONAL ARGUMENTS | Asset Saved Query identifier being described. |
| `gcloud asset saved-queries describe` | `--folder=FOLDER_ID` | REQUIRED FLAGS | Folder of the saved query. |
| `gcloud asset saved-queries describe` | `--organization=ORGANIZATION_ID` | REQUIRED FLAGS | Organization of the saved query. |
| `gcloud asset saved-queries describe` | `--project=PROJECT_ID` | REQUIRED FLAGS | Project of the saved query. |
| `gcloud asset saved-queries list` | `--folder=FOLDER_ID` | REQUIRED FLAGS | Folder of the saved query. |
| `gcloud asset saved-queries list` | `--organization=ORGANIZATION_ID` | REQUIRED FLAGS | Organization of the saved query. |
| `gcloud asset saved-queries list` | `--project=PROJECT_ID` | REQUIRED FLAGS | Project of the saved query. |
| `gcloud asset saved-queries update` | `QUERY_ID` | POSITIONAL ARGUMENTS | Saved query identifier being updated. |
| `gcloud asset saved-queries update` | `--folder=FOLDER_ID` | REQUIRED FLAGS | Folder of the saved query. |
| `gcloud asset saved-queries update` | `--organization=ORGANIZATION_ID` | REQUIRED FLAGS | Organization of the saved query. |
| `gcloud asset saved-queries update` | `--project=PROJECT_ID` | REQUIRED FLAGS | Project of the saved query. |
| `gcloud asset saved-queries update` | `--description=DESCRIPTION` | OPTIONAL FLAGS | A string describing the query. |
| `gcloud asset saved-queries update` | `--query-file-path=QUERY_FILE_PATH` | OPTIONAL FLAGS | Path to JSON or YAML file that contains the query. |
| `gcloud asset saved-queries update` | `--update-labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to update. |
| `gcloud asset saved-queries update` | `--clear-labels` | OPTIONAL FLAGS | Remove all labels. |
| `gcloud asset saved-queries update` | `--remove-labels=[KEY,...]` | OPTIONAL FLAGS | List of label keys to remove. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (labels examples in flag descriptions): the `--clear-labels` examples in the flag descriptions of `gcloud asset saved-queries update` (added: `QUERY_ID --folder=FOLDER_ID`) give only the command and the labels flags, without the resource and the arguments that the SYNOPSIS requires (they are the common labels help of gcloud); the examples here add them as the SYNOPSIS placeholders, plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property. Replace them with your values.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/asset/saved-queries (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
