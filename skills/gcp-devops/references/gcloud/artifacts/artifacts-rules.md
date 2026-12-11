---
source: https://docs.cloud.google.com/sdk/gcloud/reference/artifacts/rules
---

# gcloud artifacts rules

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud artifacts rules create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder, and adds `--location=LOCATION`, `--repository=REPOSITORY`, which the SYNOPSIS requires; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud artifacts rules create - create an Artifact Registry rule

SYNOPSIS
    gcloud artifacts rules create
        (RULE : --location=LOCATION --repository=REPOSITORY) --action=ACTION
        [--condition=CONDITION] [--operation=OPERATION; default="DOWNLOAD"]
        [--package=PACKAGE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a new Artifact Registry rule.

    This command can fail for the following reasons:
      o A rule with the same name already exists.
      o The active account does not have permission to create repositories.
      o A rule with given package already exists.

EXAMPLES
    To create a rule with the name my-rule for package my-pkg with action deny
    under the current project, repository, run:

        $ gcloud artifacts rules create my-rule --package=my-pkg \
            --action=deny \
            --project=PROJECT_ID \
            --location=LOCATION \
            --repository=REPOSITORY

POSITIONAL ARGUMENTS
     Rule resource - The Artifact Registry rule to create. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument rule on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       RULE
          ID of the rule or fully qualified identifier for the rule.

          To set the rule attribute:
          + provide the argument rule on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location of the rule. Overrides the default artifacts/location
          property value for this command invocation. To configure the default
          location, use the command: gcloud config set artifacts/location.

          To set the location attribute:
          + provide the argument rule on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property artifacts/location.

       --repository=REPOSITORY
          The repository associated with the rule. Overrides the default
          artifacts/repository property value for this command invocation. To
          configure the default repository, use the command: gcloud config set
          artifacts/repository.

          To set the repository attribute:
          + provide the argument rule on the command line with a fully
            specified name;
          + provide the argument --repository on the command line;
          + set the property artifacts/repository.

REQUIRED FLAGS
     --action=ACTION
        The action the rule would make, can only be DENY or ALLOW. ACTION must
        be one of: allow, deny.

OPTIONAL FLAGS
     --condition=CONDITION
        The CEL expression for the rule.

     --operation=OPERATION; default="DOWNLOAD"
        The operation the rule applies to. OPERATION must be (only one value is
        supported): download.

     --package=PACKAGE
        The package the rule applies to. Empty means the rule is set for the
        entire repository.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the artifactregistry/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/artifacts/docs/
```

### gcloud artifacts rules delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`RULE_ID`), and adds `--location=LOCATION`, `--repository=REPOSITORY`, which the SYNOPSIS requires; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud artifacts rules delete - delete an Artifact Registry rule

SYNOPSIS
    gcloud artifacts rules delete
        (RULE : --location=LOCATION --repository=REPOSITORY)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete an Artifact Registry rule.

    This command can fail for the following reasons:
      o The specified rule does not exist.
      o The active account does not have permission to delete rules.

EXAMPLES
    To delete a rule named RULE_ID under the current project, repository, and
    location, run:

        $ gcloud artifacts rules delete RULE_ID \
            --project=PROJECT_ID \
            --location=LOCATION \
            --repository=REPOSITORY

POSITIONAL ARGUMENTS
     Rule resource - The Artifact Registry rule to delete. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument rule on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       RULE
          ID of the rule or fully qualified identifier for the rule.

          To set the rule attribute:
          + provide the argument rule on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location of the rule. Overrides the default artifacts/location
          property value for this command invocation. To configure the default
          location, use the command: gcloud config set artifacts/location.

          To set the location attribute:
          + provide the argument rule on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property artifacts/location.

       --repository=REPOSITORY
          The repository associated with the rule. Overrides the default
          artifacts/repository property value for this command invocation. To
          configure the default repository, use the command: gcloud config set
          artifacts/repository.

          To set the repository attribute:
          + provide the argument rule on the command line with a fully
            specified name;
          + provide the argument --repository on the command line;
          + set the property artifacts/repository.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the artifactregistry/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/artifacts/docs/
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud artifacts rules delete RULE_ID \
    --repository=REPOSITORY_ID \
    --location=us \
    --project=PROJECT_ID
```

### gcloud artifacts rules describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`RULE_ID`), and adds `--location=LOCATION`, `--repository=REPOSITORY`, which the SYNOPSIS requires with the short ID, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud artifacts rules describe - describe an Artifact Registry rule

SYNOPSIS
    gcloud artifacts rules describe
        (RULE : --location=LOCATION --repository=REPOSITORY)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe an Artifact Registry rule.

    This command can fail for the following reasons:
      o The specified rule does not exist.
      o The active account does not have permission to view rules.

EXAMPLES
    To describe a rule named RULE_ID under the current project, repository, and
    location, run:

        $ gcloud artifacts rules describe RULE_ID \
            --project=PROJECT_ID \
            --location=LOCATION \
            --repository=REPOSITORY

POSITIONAL ARGUMENTS
     Rule resource - The Artifact Registry rule to describe. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument rule on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       RULE
          ID of the rule or fully qualified identifier for the rule.

          To set the rule attribute:
          + provide the argument rule on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location of the rule. Overrides the default artifacts/location
          property value for this command invocation. To configure the default
          location, use the command: gcloud config set artifacts/location.

          To set the location attribute:
          + provide the argument rule on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property artifacts/location.

       --repository=REPOSITORY
          The repository associated with the rule. Overrides the default
          artifacts/repository property value for this command invocation. To
          configure the default repository, use the command: gcloud config set
          artifacts/repository.

          To set the repository attribute:
          + provide the argument rule on the command line with a fully
            specified name;
          + provide the argument --repository on the command line;
          + set the property artifacts/repository.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the artifactregistry/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/artifacts/docs/
```

### gcloud artifacts rules list

```text
NAME
    gcloud artifacts rules list - list Artifact Registry rules

SYNOPSIS
    gcloud artifacts rules list [--location=LOCATION --repository=REPOSITORY]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List all Artifact Registry rules for the specified repository.

    This command can fail for the following reasons:
      o The specified repository does not exist.
      o The active account does not have permission to list rules.

    To specify the maximum number of rules to list, use the --limit flag.

EXAMPLES
    The following command lists a maximum of five rules for repository my-repo:

        $ gcloud artifacts rules list --limit=5

FLAGS
     Repository resource - The parent repository for the list of rules. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --repository on the command line with a fully
        specified name;
      * set the property artifacts/repository with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --location=LOCATION
        Location of the repository. Overrides the default artifacts/location
        property value for this command invocation. To configure the default
        location, use the command: gcloud config set artifacts/location.

        To set the location attribute:
        * provide the argument --repository on the command line with a fully
          specified name;
        * set the property artifacts/repository with a fully specified name;
        * provide the argument --location on the command line;
        * set the property artifacts/location.

     --repository=REPOSITORY
        ID of the repository or fully qualified identifier for the repository.

        To set the repository attribute:
        * provide the argument --repository on the command line;
        * set the property artifacts/repository.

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

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the artifactregistry/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/artifacts/docs/
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud artifacts rules list \
    --repository=my-repo \
    --location=us \
    --limit=5
```

### gcloud artifacts rules update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`RULE_ID`), and adds `--location=LOCATION`, `--repository=REPOSITORY`, which the SYNOPSIS requires, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud artifacts rules update - update an Artifact Registry rule

SYNOPSIS
    gcloud artifacts rules update
        (RULE : --location=LOCATION --repository=REPOSITORY) [--action=ACTION]
        [--condition=CONDITION] [--operation=OPERATION] [--package=PACKAGE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update an Artifact Registry rule.

    This command can fail for the following reasons:
      o The rule does not exist.
      o A rule with the same name already exists.
      o The active account does not have permission to create repositories.
      o A rule with given package already exists.

EXAMPLES
    To create a rule with the name RULE_ID for package my-pkg with action deny
    under the current project, repository, run:

        $ gcloud artifacts rules update RULE_ID --package=my-pkg \
            --action=deny \
            --project=PROJECT_ID \
            --location=LOCATION \
            --repository=REPOSITORY

POSITIONAL ARGUMENTS
     Rule resource - The Artifact Registry rule to update. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument rule on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       RULE
          ID of the rule or fully qualified identifier for the rule.

          To set the rule attribute:
          + provide the argument rule on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location of the rule. Overrides the default artifacts/location
          property value for this command invocation. To configure the default
          location, use the command: gcloud config set artifacts/location.

          To set the location attribute:
          + provide the argument rule on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property artifacts/location.

       --repository=REPOSITORY
          The repository associated with the rule. Overrides the default
          artifacts/repository property value for this command invocation. To
          configure the default repository, use the command: gcloud config set
          artifacts/repository.

          To set the repository attribute:
          + provide the argument rule on the command line with a fully
            specified name;
          + provide the argument --repository on the command line;
          + set the property artifacts/repository.

FLAGS
     --action=ACTION
        The action the rule would make, can only be DENY or ALLOW. ACTION must
        be one of: allow, deny.

     --condition=CONDITION
        The CEL expression for the rule.

     --operation=OPERATION
        The operation the rule applies to. OPERATION must be (only one value is
        supported): download.

     --package=PACKAGE
        The package the rule applies to.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the artifactregistry/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/artifacts/docs/
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud artifacts rules create` | `RULE` | POSITIONAL ARGUMENTS | ID of the rule or fully qualified identifier for the rule. |
| `gcloud artifacts rules create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the rule. |
| `gcloud artifacts rules create` | `--repository=REPOSITORY` | POSITIONAL ARGUMENTS | The repository associated with the rule. |
| `gcloud artifacts rules create` | `--action=ACTION` | REQUIRED FLAGS | The action the rule would make, can only be DENY or ALLOW. |
| `gcloud artifacts rules create` | `--condition=CONDITION` | OPTIONAL FLAGS | The CEL expression for the rule. |
| `gcloud artifacts rules create` | `--operation=OPERATION` | OPTIONAL FLAGS | The operation the rule applies to. Default: "DOWNLOAD". |
| `gcloud artifacts rules create` | `--package=PACKAGE` | OPTIONAL FLAGS | The package the rule applies to. |
| `gcloud artifacts rules delete` | `RULE` | POSITIONAL ARGUMENTS | ID of the rule or fully qualified identifier for the rule. |
| `gcloud artifacts rules delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the rule. |
| `gcloud artifacts rules delete` | `--repository=REPOSITORY` | POSITIONAL ARGUMENTS | The repository associated with the rule. |
| `gcloud artifacts rules describe` | `RULE` | POSITIONAL ARGUMENTS | ID of the rule or fully qualified identifier for the rule. |
| `gcloud artifacts rules describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the rule. |
| `gcloud artifacts rules describe` | `--repository=REPOSITORY` | POSITIONAL ARGUMENTS | The repository associated with the rule. |
| `gcloud artifacts rules list` | `--location=LOCATION` | FLAGS | Location of the repository. |
| `gcloud artifacts rules list` | `--repository=REPOSITORY` | FLAGS | ID of the repository or fully qualified identifier for the repository. |
| `gcloud artifacts rules list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud artifacts rules list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud artifacts rules list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud artifacts rules list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud artifacts rules update` | `RULE` | POSITIONAL ARGUMENTS | ID of the rule or fully qualified identifier for the rule. |
| `gcloud artifacts rules update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the rule. |
| `gcloud artifacts rules update` | `--repository=REPOSITORY` | POSITIONAL ARGUMENTS | The repository associated with the rule. |
| `gcloud artifacts rules update` | `--action=ACTION` | FLAGS | The action the rule would make, can only be DENY or ALLOW. |
| `gcloud artifacts rules update` | `--condition=CONDITION` | FLAGS | The CEL expression for the rule. |
| `gcloud artifacts rules update` | `--operation=OPERATION` | FLAGS | The operation the rule applies to. |
| `gcloud artifacts rules update` | `--package=PACKAGE` | FLAGS | The package the rule applies to. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`REPOSITORY_ID`, `RULE_ID`), also in their descriptions. Examples that omit the `--location` / `--repository` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--location=LOCATION`, `--repository=REPOSITORY`.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it. Those that omit the `--location` / `--repository` that the SYNOPSIS requires with the short ID (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--location=LOCATION`, `--repository=REPOSITORY`.
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the example relies on a repository (and location) that is set already ("under the current project, repository, and location"); without them gcloud 593.0.0 fails ("Error parsing [repository] ... Failed to find attribute [repository]"); the runnable form passes `--repository=my-repo --location=us`, the repository and location of the paths in the examples on this page.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the example says it deletes "a rule named my-rule" but passes `my-repo` as the RULE argument, which would delete a rule named `my-repo`; the runnable form passes the placeholder `RULE_ID` (also in the description of the help text above). It also relies on a repository (and location) that is set already ("under the current project, repository, and location"); without them gcloud 593.0.0 fails ("Failed to find attribute [repository]"), so the runnable form passes `--repository=REPOSITORY_ID --location=us`, with `us` the location of the other examples on this page.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/artifacts/rules (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
