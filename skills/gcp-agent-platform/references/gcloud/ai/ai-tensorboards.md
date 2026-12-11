---
source: https://docs.cloud.google.com/sdk/gcloud/reference/ai/tensorboards
---

# gcloud ai tensorboards

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud ai tensorboards create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the example that repeats `--labels` passes the values in one flag, in the form of the SYNOPSIS (Notes); the `create` examples add `--region=REGION`, and the ones with `--description` and `--labels` also `--display-name=DISPLAY_NAME`, which the SYNOPSIS requires (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud ai tensorboards create - create a new Vertex AI Tensorboard

SYNOPSIS
    gcloud ai tensorboards create --display-name=DISPLAY_NAME
        [--description=DESCRIPTION] [--labels=[KEY=VALUE,...]]
        [--region=REGION]
        [--kms-key=KMS_KEY : --kms-keyring=KMS_KEYRING
          --kms-location=KMS_LOCATION --kms-project=KMS_PROJECT]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a new Vertex AI Tensorboard.

EXAMPLES
    To create a Tensorboard with the display name my tensorboard:

        $ gcloud ai tensorboards create --display-name="my tensorboard" \
            --project=PROJECT_ID \
            --region=REGION

    You may also provide a description:

        $ gcloud ai tensorboards create --display-name=DISPLAY_NAME --description="my description" \
            --project=PROJECT_ID \
            --region=REGION

    You may also provide labels:

        $ gcloud ai tensorboards create --display-name=DISPLAY_NAME --labels="label1=value1,label2=value2" \
            --project=PROJECT_ID \
            --region=REGION

REQUIRED FLAGS
     --display-name=DISPLAY_NAME
        Display name of the tensorboard.

OPTIONAL FLAGS
     --description=DESCRIPTION
        Description of the tensorboard.

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     Region resource - Cloud region to create a Tensorboard. This represents a
     Cloud resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument --region on the command line with a fully
        specified name;
      * set the property ai/region with a fully specified name;
      * choose one from the prompted list of available regions with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --region=REGION
        ID of the region or fully qualified identifier for the region.

        To set the region attribute:
        * provide the argument --region on the command line;
        * set the property ai/region;
        * choose one from the prompted list of available regions.

     Key resource - The Cloud KMS (Key Management Service) cryptokey that will
     be used to protect the tensorboard. The 'Vertex AI Service Agent' service
     account must hold permission 'Cloud KMS CryptoKey Encrypter/Decrypter'.
     The arguments in this group can be used to specify the attributes of this
     resource.

     --kms-key=KMS_KEY
        ID of the key or fully qualified identifier for the key.

        To set the kms-key attribute:
        * provide the argument --kms-key on the command line.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --kms-keyring=KMS_KEYRING
        The KMS keyring of the key.

        To set the kms-keyring attribute:
        * provide the argument --kms-key on the command line with a fully
          specified name;
        * provide the argument --kms-keyring on the command line.

     --kms-location=KMS_LOCATION
        The Google Cloud location for the key.

        To set the kms-location attribute:
        * provide the argument --kms-key on the command line with a fully
          specified name;
        * provide the argument --kms-location on the command line.

     --kms-project=KMS_PROJECT
        The Google Cloud project for the key.

        To set the kms-project attribute:
        * provide the argument --kms-key on the command line with a fully
          specified name;
        * provide the argument --kms-project on the command line;
        * set the property core/project.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha ai tensorboards create

        $ gcloud beta ai tensorboards create
```

### gcloud ai tensorboards delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`TENSORBOARD_ID`), and adds `--region=us-central1`, which the SYNOPSIS requires, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud ai tensorboards delete - delete an existing Vertex AI Tensorboard

SYNOPSIS
    gcloud ai tensorboards delete (TENSORBOARD : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete an existing Vertex AI Tensorboard.

EXAMPLES
    To delete a Tensorboard TENSORBOARD_ID in region us-central1 and project PROJECT_ID:

        $ gcloud ai tensorboards delete \
          projects/PROJECT_ID/locations/us-central1/tensorboards/TENSORBOARD_ID

    Or with flags:

        $ gcloud ai tensorboards delete TENSORBOARD_ID \
            --project=PROJECT_ID \
            --region=us-central1

POSITIONAL ARGUMENTS
     Tensorboard resource - The tensorboard to delete. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument tensorboard on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       TENSORBOARD
          ID of the tensorboard or fully qualified identifier for the
          tensorboard.

          To set the name attribute:
          + provide the argument tensorboard on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Cloud region for the tensorboard.

          To set the region attribute:
          + provide the argument tensorboard on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + set the property ai/region;
          + choose one from the prompted list of available regions.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha ai tensorboards delete

        $ gcloud beta ai tensorboards delete
```

### gcloud ai tensorboards describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`TENSORBOARD_ID`), and adds `--region=us-central1`, which the SYNOPSIS requires with the short ID, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud ai tensorboards describe - gets detailed Tensorboard information
        about the given Tensorboard id

SYNOPSIS
    gcloud ai tensorboards describe (TENSORBOARD : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Gets detailed Tensorboard information about the given Tensorboard id.

EXAMPLES
    To describe a Tensorboard TENSORBOARD_ID in region us-central1 and project
    PROJECT_ID:

        $ gcloud ai tensorboards describe \
          projects/PROJECT_ID/locations/us-central1/tensorboards/TENSORBOARD_ID

    Or with flags:

        $ gcloud ai tensorboards describe TENSORBOARD_ID \
            --project=PROJECT_ID \
            --region=us-central1

POSITIONAL ARGUMENTS
     Tensorboard resource - The tensorboard to describe. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument tensorboard on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       TENSORBOARD
          ID of the tensorboard or fully qualified identifier for the
          tensorboard.

          To set the name attribute:
          + provide the argument tensorboard on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Cloud region for the tensorboard.

          To set the region attribute:
          + provide the argument tensorboard on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + set the property ai/region;
          + choose one from the prompted list of available regions.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha ai tensorboards describe

        $ gcloud beta ai tensorboards describe
```

### gcloud ai tensorboards list

Adapted (not in the official docs): in this help text, the `list` example adds `--region=REGION` (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud ai tensorboards list - lists the Tensorboards of the given project
        and region

SYNOPSIS
    gcloud ai tensorboards list [--region=REGION] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Lists the Tensorboards of the given project and region.

EXAMPLES
    To list Tensorboards:

        $ gcloud ai tensorboards list --region=REGION

FLAGS
     Region resource - Cloud region to list Tensorboards. This represents a
     Cloud resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument --region on the command line with a fully
        specified name;
      * set the property ai/region with a fully specified name;
      * choose one from the prompted list of available regions with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --region=REGION
        ID of the region or fully qualified identifier for the region.

        To set the region attribute:
        * provide the argument --region on the command line;
        * set the property ai/region;
        * choose one from the prompted list of available regions.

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

     --page-size=PAGE_SIZE
        Some services group resource list output into pages. This flag
        specifies the maximum number of resources per page. The default is
        determined by the service if it supports paging, otherwise it is
        unlimited (no paging). Paging may be applied before or after --filter
        and --limit depending on the service.

     --sort-by=[FIELD,...]
        Comma-separated list of resource field key names to sort by. The
        default order is ascending. Prefix a field with ``~'' for descending
        order on that field. This flag interacts with other flags that are
        applied in this order: --flatten, --sort-by, --filter, --limit.

     --uri
        Print a list of resource URIs instead of the default output, and change
        the command output to a list of URIs. If this flag is used with
        --format, the formatting is applied on this URI list. To display URIs
        alongside other keys instead, use the uri() transform.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha ai tensorboards list

        $ gcloud beta ai tensorboards list
```

### gcloud ai tensorboards update

Adapted (not in the official docs): in this help text, the `--clear-labels` examples in the flag descriptions add the arguments that the SYNOPSIS requires and the target project (`TENSORBOARD_ID --region=REGION --project=PROJECT_ID`); the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`TENSORBOARD_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud ai tensorboards update - update an existing Vertex AI Tensorboard

SYNOPSIS
    gcloud ai tensorboards update (TENSORBOARD : --region=REGION)
        [--description=DESCRIPTION] [--display-name=DISPLAY_NAME]
        [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update an existing Vertex AI Tensorboard.

EXAMPLES
    To update a Tensorboard TENSORBOARD_ID, in region us-central1 and project
    PROJECT_ID, with the display name updated display name:

        $ gcloud ai tensorboards update \
          projects/PROJECT_ID/locations/us-central1/tensorboards/TENSORBOARD_ID \
          --display-name="updated display name"

POSITIONAL ARGUMENTS
     Tensorboard resource - The tensorboard to update. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument tensorboard on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       TENSORBOARD
          ID of the tensorboard or fully qualified identifier for the
          tensorboard.

          To set the name attribute:
          + provide the argument tensorboard on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Cloud region for the tensorboard.

          To set the region attribute:
          + provide the argument tensorboard on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + set the property ai/region;
          + choose one from the prompted list of available regions.

FLAGS
     --description=DESCRIPTION
        Description of the tensorboard.

     --display-name=DISPLAY_NAME
        Display name of the tensorboard.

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

              $ gcloud ai tensorboards update TENSORBOARD_ID --region=REGION --project=PROJECT_ID --clear-labels

          To remove all existing labels and create two new labels, foo and baz:

              $ gcloud ai tensorboards update TENSORBOARD_ID --region=REGION --project=PROJECT_ID --clear-labels \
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

        $ gcloud alpha ai tensorboards update

        $ gcloud beta ai tensorboards update
```

### gcloud beta ai tensorboards create

```text
NAME
    gcloud beta ai tensorboards create - create a new Vertex AI Tensorboard

SYNOPSIS
    gcloud beta ai tensorboards create --display-name=DISPLAY_NAME
        [--description=DESCRIPTION] [--labels=[KEY=VALUE,...]]
        [--region=REGION]
        [--kms-key=KMS_KEY : --kms-keyring=KMS_KEYRING
          --kms-location=KMS_LOCATION --kms-project=KMS_PROJECT]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta ai tensorboards delete

```text
NAME
    gcloud beta ai tensorboards delete - delete an existing Vertex AI
        Tensorboard

SYNOPSIS
    gcloud beta ai tensorboards delete (TENSORBOARD : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta ai tensorboards describe

```text
NAME
    gcloud beta ai tensorboards describe - gets detailed Tensorboard
        information about the given Tensorboard id

SYNOPSIS
    gcloud beta ai tensorboards describe (TENSORBOARD : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta ai tensorboards list

```text
NAME
    gcloud beta ai tensorboards list - lists the Tensorboards of the given
        project and region

SYNOPSIS
    gcloud beta ai tensorboards list [--region=REGION] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta ai tensorboards update

```text
NAME
    gcloud beta ai tensorboards update - update an existing Vertex AI
        Tensorboard

SYNOPSIS
    gcloud beta ai tensorboards update (TENSORBOARD : --region=REGION)
        [--description=DESCRIPTION] [--display-name=DISPLAY_NAME]
        [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai tensorboards create

```text
NAME
    gcloud alpha ai tensorboards create - create a new Vertex AI Tensorboard

SYNOPSIS
    gcloud alpha ai tensorboards create --display-name=DISPLAY_NAME
        [--description=DESCRIPTION] [--labels=[KEY=VALUE,...]]
        [--region=REGION]
        [--kms-key=KMS_KEY : --kms-keyring=KMS_KEYRING
          --kms-location=KMS_LOCATION --kms-project=KMS_PROJECT]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai tensorboards delete

```text
NAME
    gcloud alpha ai tensorboards delete - delete an existing Vertex AI
        Tensorboard

SYNOPSIS
    gcloud alpha ai tensorboards delete (TENSORBOARD : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai tensorboards describe

```text
NAME
    gcloud alpha ai tensorboards describe - gets detailed Tensorboard
        information about the given Tensorboard id

SYNOPSIS
    gcloud alpha ai tensorboards describe (TENSORBOARD : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai tensorboards list

```text
NAME
    gcloud alpha ai tensorboards list - lists the Tensorboards of the given
        project and region

SYNOPSIS
    gcloud alpha ai tensorboards list [--region=REGION] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai tensorboards update

```text
NAME
    gcloud alpha ai tensorboards update - update an existing Vertex AI
        Tensorboard

SYNOPSIS
    gcloud alpha ai tensorboards update (TENSORBOARD : --region=REGION)
        [--description=DESCRIPTION] [--display-name=DISPLAY_NAME]
        [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud ai tensorboards create` | `--display-name=DISPLAY_NAME` | REQUIRED FLAGS | Display name of the tensorboard. |
| `gcloud ai tensorboards create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | Description of the tensorboard. |
| `gcloud ai tensorboards create` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud ai tensorboards create` | `--region=REGION` | OPTIONAL FLAGS | ID of the region or fully qualified identifier for the region. |
| `gcloud ai tensorboards create` | `--kms-key=KMS_KEY` | OPTIONAL FLAGS | ID of the key or fully qualified identifier for the key. |
| `gcloud ai tensorboards create` | `--kms-keyring=KMS_KEYRING` | OPTIONAL FLAGS | The KMS keyring of the key. |
| `gcloud ai tensorboards create` | `--kms-location=KMS_LOCATION` | OPTIONAL FLAGS | The Google Cloud location for the key. |
| `gcloud ai tensorboards create` | `--kms-project=KMS_PROJECT` | OPTIONAL FLAGS | The Google Cloud project for the key. |
| `gcloud ai tensorboards delete` | `TENSORBOARD` | POSITIONAL ARGUMENTS | ID of the tensorboard or fully qualified identifier for the tensorboard. |
| `gcloud ai tensorboards delete` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the tensorboard. |
| `gcloud ai tensorboards describe` | `TENSORBOARD` | POSITIONAL ARGUMENTS | ID of the tensorboard or fully qualified identifier for the tensorboard. |
| `gcloud ai tensorboards describe` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the tensorboard. |
| `gcloud ai tensorboards list` | `--region=REGION` | FLAGS | ID of the region or fully qualified identifier for the region. |
| `gcloud ai tensorboards list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud ai tensorboards list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud ai tensorboards list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud ai tensorboards list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud ai tensorboards list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud ai tensorboards update` | `TENSORBOARD` | POSITIONAL ARGUMENTS | ID of the tensorboard or fully qualified identifier for the tensorboard. |
| `gcloud ai tensorboards update` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the tensorboard. |
| `gcloud ai tensorboards update` | `--description=DESCRIPTION` | FLAGS | Description of the tensorboard. |
| `gcloud ai tensorboards update` | `--display-name=DISPLAY_NAME` | FLAGS | Display name of the tensorboard. |
| `gcloud ai tensorboards update` | `--update-labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to update. |
| `gcloud ai tensorboards update` | `--clear-labels` | FLAGS | Remove all labels. |
| `gcloud ai tensorboards update` | `--remove-labels=[KEY,...]` | FLAGS | List of label keys to remove. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-26) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID` (the `update` example names the project only inside the full resource names of its arguments, so `PROJECT_ID` replaces the project in each of those names, `projects/PROJECT_ID/...`, instead). Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) are written as placeholders (`TENSORBOARD_ID`), also in their descriptions. Examples that omit the `--region` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--region=us-central1`.
- Corrected from the official docs (labels examples in flag descriptions): the `--clear-labels` examples in the flag descriptions of `gcloud ai tensorboards update` (added: `TENSORBOARD_ID --region=REGION --project=PROJECT_ID`) give only the command and the labels flags, without the resource and the arguments that the SYNOPSIS requires (they are the common labels help of gcloud); the examples here add them as the SYNOPSIS placeholders, plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property. Replace them with your values.
- Corrected from the official docs: the `create` examples with `--description` and with `--labels` ("You may also provide a description" / "labels") omit `--display-name`, which the SYNOPSIS requires (gcloud 593.0.0: "argument --display-name: Must be specified."), and the `create` and `list` examples give no `--region`; without `--region` or the `ai/region` property, gcloud 593.0.0 fails with "Error parsing [region]". This page adds `--display-name=DISPLAY_NAME` and `--region=REGION` to those examples (Adapted); the read-only `list` example keeps relying on the `core/project` property as before.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it. Those that omit the `--region` that the SYNOPSIS requires with the short ID (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--region=us-central1`.
- Adapted from the official docs: a `--region` / `--location` that this page adds where the SYNOPSIS requires it takes the value of the full resource name in the example before an "Or with flags" example, or the region or location that the description of the example names; the `REGION` / `LOCATION` placeholder is used only when neither gives one.
- Adapted from the official docs: examples in `gcloud help` repeat `--labels` with one `KEY=VALUE` each (such as `--labels="label1=value1" --labels="label2=value2"`). gcloud 593.0.0 merges the repeated flag (the flag uses `arg_parsers.UpdateAction`; parsing `--labels=label1=value1 --labels=label2=value2` without running the command gives `{'label1': 'value1', 'label2': 'value2'}`), so the result is the same, but this page passes the values in one flag in the form of the SYNOPSIS (`--labels=[KEY=VALUE,...]`), such as `--labels="label1=value1,label2=value2"`.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/ai/tensorboards (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
