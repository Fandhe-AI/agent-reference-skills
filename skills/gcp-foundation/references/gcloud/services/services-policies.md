---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/services/policies
---

# gcloud services policies

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta services policies get

Adapted (not in the official docs): in this help text, the `get` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta services policies get - get the consumer policy for a project,
        folder or organization

SYNOPSIS
    gcloud beta services policies get [--output-file=OUTPUT_FILE]
        [--policy-name=POLICY_NAME; default="default"]
        [--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    Get consumer policy for default policy on current project:

        $ gcloud beta services policies get \
            --project=PROJECT_ID

        OR

        $ gcloud beta services policies get --policy-name=default \
            --project=PROJECT_ID

    Get consumer policy for default policy on current project and save the
    content in an output file:

        $ gcloud beta services policies get \
            --output-file=/path/to/the/file.yaml \
            --project=PROJECT_ID

        OR

        $ gcloud beta services policies get \
            --output-file=/path/to/the/file.json \
            --project=PROJECT_ID
```

### gcloud beta services policies get-effective

```text
NAME
    gcloud beta services policies get-effective - get effective policy for a
        project, folder or organization

SYNOPSIS
    gcloud beta services policies get-effective [--view=VIEW; default="BASIC"]
        [--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    Get effective policy for the current project:

        $ gcloud beta services policies get-effective

    Get effective policy for project my-project:

        $ gcloud beta services policies get-effective --project=my-project
```

### gcloud beta services policies test-enabled

Adapted (not in the official docs): in this help text, the `test-enabled` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SERVICE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta services policies test-enabled - test a value against the
        result of merging consumer policies in the resource hierarchy

SYNOPSIS
    gcloud beta services policies test-enabled SERVICE
        [--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    Test for service SERVICE_ID for current project:

        $ gcloud beta services policies test-enabled SERVICE_ID \
            --project=PROJECT_ID

    Test for service SERVICE_ID for project PROJECT_ID:

        $ gcloud beta services policies test-enabled SERVICE_ID \
            --project=PROJECT_ID
```

### gcloud beta services policies update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta services policies update - update the consumer policy for a
        project, folder or organization

SYNOPSIS
    gcloud beta services policies update
        --consumer-policy-file=CONSUMER_POLICY_FILE [--bypass-api-usage-check]
        [--bypass-dependency-check] [--validate-only] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    Update the consumer policy

        $ gcloud beta services policies update \
             --consumer-policy-file=/path/to/the/file.yaml \
             --project=PROJECT_ID

    Validate the update action on the policy:

        $ gcloud beta services policies update \
             --consumer-policy-file=/path/to/the/file.yaml --validate-only \
             --project=PROJECT_ID

    Update consumer policy and bypass dependency check:

        $ gcloud beta services policies update \
             --consumer-policy-file=/path/to/the/file.yaml \
             --bypass-dependency-check \
             --project=PROJECT_ID

    Update consumer policy and bypass api usage check:

        $ gcloud beta services policies update \
             --consumer-policy-file=/path/to/the/file.yaml \
             --bypass-api-usage-check \
             --project=PROJECT_ID
```

### gcloud alpha services policies get

```text
NAME
    gcloud alpha services policies get - get the consumer policy for a project,
        folder or organization

SYNOPSIS
    gcloud alpha services policies get [--output-file=OUTPUT_FILE]
        [--policy-name=POLICY_NAME; default="default"]
        [--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha services policies get-effective

```text
NAME
    gcloud alpha services policies get-effective - get effective policy for a
        project, folder or organization

SYNOPSIS
    gcloud alpha services policies get-effective [--view=VIEW; default="BASIC"]
        [--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha services policies test-enabled

```text
NAME
    gcloud alpha services policies test-enabled - test a value against the
        result of merging consumer policies in the resource hierarchy

SYNOPSIS
    gcloud alpha services policies test-enabled SERVICE
        [--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha services policies update

```text
NAME
    gcloud alpha services policies update - update the consumer policy for a
        project, folder or organization

SYNOPSIS
    gcloud alpha services policies update
        --consumer-policy-file=CONSUMER_POLICY_FILE [--bypass-api-usage-check]
        [--bypass-dependency-check] [--validate-only] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta services policies get` | `--output-file=OUTPUT_FILE` | FLAGS | Path to the file to write policy contents to. |
| `gcloud beta services policies get` | `--policy-name=POLICY_NAME` | FLAGS | Name of the consumer policy. Default: "default". |
| `gcloud beta services policies get` | `--folder=FOLDER_ID` | FLAGS | The Google Cloud Platform folder ID to use for this invocation. |
| `gcloud beta services policies get` | `--organization=ORGANIZATION_ID` | FLAGS | The Google Cloud Platform organization ID to use for this invocation. |
| `gcloud beta services policies get` | `--project=PROJECT_ID` | FLAGS | The Google Cloud project ID to use for this invocation. |
| `gcloud beta services policies get-effective` | `--view=VIEW` | FLAGS | The view of the effective policy. Default: "BASIC". |
| `gcloud beta services policies get-effective` | `--folder=FOLDER_ID` | FLAGS | The Google Cloud Platform folder ID to use for this invocation. |
| `gcloud beta services policies get-effective` | `--organization=ORGANIZATION_ID` | FLAGS | The Google Cloud Platform organization ID to use for this invocation. |
| `gcloud beta services policies get-effective` | `--project=PROJECT_ID` | FLAGS | The Google Cloud project ID to use for this invocation. |
| `gcloud beta services policies test-enabled` | `SERVICE` | POSITIONAL ARGUMENTS | Name of the service. |
| `gcloud beta services policies test-enabled` | `--folder=FOLDER_ID` | FLAGS | The Google Cloud Platform folder ID to use for this invocation. |
| `gcloud beta services policies test-enabled` | `--organization=ORGANIZATION_ID` | FLAGS | The Google Cloud Platform organization ID to use for this invocation. |
| `gcloud beta services policies test-enabled` | `--project=PROJECT_ID` | FLAGS | The Google Cloud project ID to use for this invocation. |
| `gcloud beta services policies update` | `--consumer-policy-file=CONSUMER_POLICY_FILE` | REQUIRED FLAGS | Path to the file that contains the consumer policy in the YAML format. |
| `gcloud beta services policies update` | `--bypass-api-usage-check` | OPTIONAL FLAGS | If true, the system will bypass usage checks for services that are being removed. |
| `gcloud beta services policies update` | `--bypass-dependency-check` | OPTIONAL FLAGS | This flag controls dependency management within the consumer policy. |
| `gcloud beta services policies update` | `--validate-only` | OPTIONAL FLAGS | Validate the to update action, but don't actually perform it |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `get` / `test-enabled` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`SERVICE_ID`), also in their descriptions.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/services/policies (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
