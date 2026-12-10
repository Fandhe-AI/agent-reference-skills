---
source: https://docs.cloud.google.com/sdk/gcloud/reference/lustre/instances/directory-policies
---

# gcloud lustre instances directory-policies

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud lustre instances directory-policies create

Adapted (not in the official docs): in this help text, the `gcloud lustre instances directory-policies create` example adds the arguments that the SYNOPSIS requires (`DIRECTORY_POLICY --instance=INSTANCE --location=LOCATION --directory-path=DIRECTORY_PATH`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud lustre instances directory-policies create - create
        directoryPolicies

SYNOPSIS
    gcloud lustre instances directory-policies create
        (DIRECTORY_POLICY : --instance=INSTANCE --location=LOCATION)
        --directory-path=DIRECTORY_PATH [--async] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a directoryPolicy

EXAMPLES
    To create the directoryPolicy, run:

        $ gcloud lustre instances directory-policies create DIRECTORY_POLICY --instance=INSTANCE --location=LOCATION --directory-path=DIRECTORY_PATH --project=PROJECT_ID

POSITIONAL ARGUMENTS
     DirectoryPolicy resource - Identifier. The resource name of the directory
     policy. DirectoryPolicy names have the form
     projects/{project}/locations/{location}/instances/{instance}/directoryPolicies/{id}.
     {id} is user provided. The arguments in this group can be used to specify
     the attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument directory_policy on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       DIRECTORY_POLICY
          ID of the directoryPolicy or fully qualified identifier for the
          directoryPolicy.

          To set the directory_policy attribute:
          + provide the argument directory_policy on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --instance=INSTANCE
          The instance id of the directoryPolicy resource.

          To set the instance attribute:
          + provide the argument directory_policy on the command line with a
            fully specified name;
          + provide the argument --instance on the command line.

       --location=LOCATION
          The location id of the directoryPolicy resource.

          To set the location attribute:
          + provide the argument directory_policy on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

REQUIRED FLAGS
     --directory-path=DIRECTORY_PATH
        The lustre instance filesystem full path of the directory. It must
        start with a slash. e.g. /lustre/testFolder

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the lustre/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/managed-lustre/docs

NOTES
    This variant is also available:

        $ gcloud alpha lustre instances directory-policies create
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud lustre instances directory-policies create my-policy \
    --instance=INSTANCE_ID \
    --location=us-central1-a \
    --directory-path=/lustre/testFolder \
    --project=PROJECT_ID
```

### gcloud lustre instances directory-policies delete

Adapted (not in the official docs): in this help text, the `gcloud lustre instances directory-policies delete` example adds the arguments that the SYNOPSIS requires (`DIRECTORY_POLICY --instance=INSTANCE --location=LOCATION`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud lustre instances directory-policies delete - delete
        directoryPolicies

SYNOPSIS
    gcloud lustre instances directory-policies delete
        (DIRECTORY_POLICY : --instance=INSTANCE --location=LOCATION) [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a directoryPolicy

EXAMPLES
    To delete the directoryPolicy, run:

        $ gcloud lustre instances directory-policies delete DIRECTORY_POLICY --instance=INSTANCE --location=LOCATION --project=PROJECT_ID

POSITIONAL ARGUMENTS
     DirectoryPolicy resource - The resource name of the directory policy.
     DirectoryPolicy names have the form
     projects/{project}/locations/{location}/instances/{instance}/directoryPolicies/{id}.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument directory_policy on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       DIRECTORY_POLICY
          ID of the directoryPolicy or fully qualified identifier for the
          directoryPolicy.

          To set the directory_policy attribute:
          + provide the argument directory_policy on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --instance=INSTANCE
          The instance id of the directoryPolicy resource.

          To set the instance attribute:
          + provide the argument directory_policy on the command line with a
            fully specified name;
          + provide the argument --instance on the command line.

       --location=LOCATION
          The location id of the directoryPolicy resource.

          To set the location attribute:
          + provide the argument directory_policy on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the lustre/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/managed-lustre/docs

NOTES
    This variant is also available:

        $ gcloud alpha lustre instances directory-policies delete
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud lustre instances directory-policies delete DIRECTORY_POLICY_ID \
    --instance=INSTANCE_ID \
    --location=us-central1-a \
    --project=PROJECT_ID
```

### gcloud lustre instances directory-policies describe

Adapted (not in the official docs): in this help text, the `gcloud lustre instances directory-policies describe` example adds the arguments that the SYNOPSIS requires (`DIRECTORY_POLICY --instance=INSTANCE --location=LOCATION`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud lustre instances directory-policies describe - describe
        directoryPolicies

SYNOPSIS
    gcloud lustre instances directory-policies describe
        (DIRECTORY_POLICY : --instance=INSTANCE --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a directoryPolicy

EXAMPLES
    To describe the directoryPolicy, run:

        $ gcloud lustre instances directory-policies describe DIRECTORY_POLICY --instance=INSTANCE --location=LOCATION --project=PROJECT_ID

POSITIONAL ARGUMENTS
     DirectoryPolicy resource - The resource name of the directory policy.
     DirectoryPolicy names have the form
     projects/{project}/locations/{location}/instances/{instance}/directoryPolicies/{id}.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument directory_policy on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       DIRECTORY_POLICY
          ID of the directoryPolicy or fully qualified identifier for the
          directoryPolicy.

          To set the directory_policy attribute:
          + provide the argument directory_policy on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --instance=INSTANCE
          The instance id of the directoryPolicy resource.

          To set the instance attribute:
          + provide the argument directory_policy on the command line with a
            fully specified name;
          + provide the argument --instance on the command line.

       --location=LOCATION
          The location id of the directoryPolicy resource.

          To set the location attribute:
          + provide the argument directory_policy on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the lustre/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/managed-lustre/docs

NOTES
    This variant is also available:

        $ gcloud alpha lustre instances directory-policies describe
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud lustre instances directory-policies describe DIRECTORY_POLICY_ID \
    --instance=INSTANCE_ID \
    --location=us-central1-a \
    --project=PROJECT_ID
```

### gcloud lustre instances directory-policies list

Adapted (not in the official docs): in this help text, the `gcloud lustre instances directory-policies list` example adds the arguments that the SYNOPSIS requires (`--instance=INSTANCE --location=LOCATION`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud lustre instances directory-policies list - list directoryPolicies

SYNOPSIS
    gcloud lustre instances directory-policies list
        (--instance=INSTANCE : --location=LOCATION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List directoryPolicies

EXAMPLES
    To list all directoryPolicies, run:

        $ gcloud lustre instances directory-policies list --instance=INSTANCE --location=LOCATION --project=PROJECT_ID

REQUIRED FLAGS
     Instance resource - The parent instance. It must be in the format of
     projects/{project}/locations/{location}/instances/{instance}. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --instance on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --instance=INSTANCE
          ID of the instance or fully qualified identifier for the instance.

          To set the instance attribute:
          + provide the argument --instance on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --location=LOCATION
          The location id of the instance resource.

          To set the location attribute:
          + provide the argument --instance on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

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

API REFERENCE
    This command uses the lustre/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/managed-lustre/docs

NOTES
    This variant is also available:

        $ gcloud alpha lustre instances directory-policies list
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud lustre instances directory-policies list \
    --instance=my-instance \
    --location=us-central1-a
```

### gcloud alpha lustre instances directory-policies create

```text
NAME
    gcloud alpha lustre instances directory-policies create - create
        directoryPolicies

SYNOPSIS
    gcloud alpha lustre instances directory-policies create
        (DIRECTORY_POLICY : --instance=INSTANCE --location=LOCATION)
        --directory-path=DIRECTORY_PATH [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha lustre instances directory-policies delete

```text
NAME
    gcloud alpha lustre instances directory-policies delete - delete
        directoryPolicies

SYNOPSIS
    gcloud alpha lustre instances directory-policies delete
        (DIRECTORY_POLICY : --instance=INSTANCE --location=LOCATION) [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha lustre instances directory-policies describe

```text
NAME
    gcloud alpha lustre instances directory-policies describe - describe
        directoryPolicies

SYNOPSIS
    gcloud alpha lustre instances directory-policies describe
        (DIRECTORY_POLICY : --instance=INSTANCE --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha lustre instances directory-policies list

```text
NAME
    gcloud alpha lustre instances directory-policies list - list
        directoryPolicies

SYNOPSIS
    gcloud alpha lustre instances directory-policies list
        (--instance=INSTANCE : --location=LOCATION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud lustre instances directory-policies create` | `DIRECTORY_POLICY` | POSITIONAL ARGUMENTS | ID of the directoryPolicy or fully qualified identifier for the directoryPolicy. |
| `gcloud lustre instances directory-policies create` | `--instance=INSTANCE` | POSITIONAL ARGUMENTS | The instance id of the directoryPolicy resource. |
| `gcloud lustre instances directory-policies create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the directoryPolicy resource. |
| `gcloud lustre instances directory-policies create` | `--directory-path=DIRECTORY_PATH` | REQUIRED FLAGS | The lustre instance filesystem full path of the directory. |
| `gcloud lustre instances directory-policies create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud lustre instances directory-policies delete` | `DIRECTORY_POLICY` | POSITIONAL ARGUMENTS | ID of the directoryPolicy or fully qualified identifier for the directoryPolicy. |
| `gcloud lustre instances directory-policies delete` | `--instance=INSTANCE` | POSITIONAL ARGUMENTS | The instance id of the directoryPolicy resource. |
| `gcloud lustre instances directory-policies delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the directoryPolicy resource. |
| `gcloud lustre instances directory-policies delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud lustre instances directory-policies describe` | `DIRECTORY_POLICY` | POSITIONAL ARGUMENTS | ID of the directoryPolicy or fully qualified identifier for the directoryPolicy. |
| `gcloud lustre instances directory-policies describe` | `--instance=INSTANCE` | POSITIONAL ARGUMENTS | The instance id of the directoryPolicy resource. |
| `gcloud lustre instances directory-policies describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the directoryPolicy resource. |
| `gcloud lustre instances directory-policies list` | `--instance=INSTANCE` | REQUIRED FLAGS | ID of the instance or fully qualified identifier for the instance. |
| `gcloud lustre instances directory-policies list` | `--location=LOCATION` | REQUIRED FLAGS | The location id of the instance resource. |
| `gcloud lustre instances directory-policies list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud lustre instances directory-policies list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud lustre instances directory-policies list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud lustre instances directory-policies list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud lustre instances directory-policies list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`DIRECTORY_POLICY_ID`, `INSTANCE_ID`), also in their descriptions.
- Corrected from the official docs (examples that give only the command): the examples of `gcloud lustre instances directory-policies create` (added: `DIRECTORY_POLICY --instance=INSTANCE --location=LOCATION --directory-path=DIRECTORY_PATH`); `gcloud lustre instances directory-policies delete` (added: `DIRECTORY_POLICY --instance=INSTANCE --location=LOCATION`); `gcloud lustre instances directory-policies describe` (added: `DIRECTORY_POLICY --instance=INSTANCE --location=LOCATION`); `gcloud lustre instances directory-policies list` (added: `--instance=INSTANCE --location=LOCATION`) in `gcloud help` give only the command, without the arguments that the SYNOPSIS requires; the examples here add them as the SYNOPSIS placeholders, plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property. Replace them with your values.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the examples give only the command, without the directory policy, `--instance` and `--location` that the SYNOPSIS requires, and `--directory-path` for `create` (gcloud 593.0.0: "Must be specified"); the runnable forms pass the zone `us-central1-a` used by the other Lustre examples and, for `create` only, the policy `my-policy`, and, for `list` only, the instance `my-instance` (`list` takes no policy); the `create` / `delete` / `describe` examples use the placeholders `--instance=INSTANCE_ID` and `--project=PROJECT_ID`, and `delete` / `describe` use `DIRECTORY_POLICY_ID`, and `/lustre/testFolder`, the example path in the `--directory-path` description.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them); the examples that gave only the command add the SYNOPSIS placeholders (see the Corrected line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/lustre/instances/directory-policies (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
