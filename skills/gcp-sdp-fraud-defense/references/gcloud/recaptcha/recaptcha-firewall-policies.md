---
source: https://docs.cloud.google.com/sdk/gcloud/reference/recaptcha/firewall-policies
---

# gcloud recaptcha firewall-policies

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud recaptcha firewall-policies create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud recaptcha firewall-policies create - create a Firewall Policy

SYNOPSIS
    gcloud recaptcha firewall-policies create [--actions=ACTIONS]
        [--condition=CONDITION] [--description=DESCRIPTION] [--path=PATH]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a reCAPTCHA Firewall Policy.

EXAMPLES
    To create a new reCAPTCHA firewall policy covering the path "/login/" for
    all requests with a reCAPTCHA Lite score of >= 0.5 to allow the requests
    and set the header 'foo' to the value 'bar':

        $ gcloud recaptcha firewall-policies create --path='/login/*' \
            --condition='recaptcha.assessment_type == AssessmentType.LITE
        && recaptcha.score >= 0.5' --actions=allow,set_header=foo=bar \
            --project=PROJECT_ID

FLAGS
     --actions=ACTIONS
        The actions that the caller should take regarding the user. There
        should be at most 1 terminal action. A terminal action is any action
        that forces a response, such as Allow, Block or Substitute. If it makes
        sense for it to happen multple times, such as SetHeader, the action is
        non-terminal.

        Examples:
        * Block and set the header with key foo to value bar
          + --actions=block,set_header=foo=bar
        * Substitute with path google.com and set two headers, one with key
          key1 to value value1 and one with key key2 to value value2
          + --actions=substitute=google.com,set_header=key1=value1,set_header=key2=value2

     --condition=CONDITION
        A CEL (Common Expression Language) conditional expression that
        specifies if this policy applies to an incoming user request. If this
        condition evaluates to true and the requested path matched the path
        pattern, the associated actions should be executed by the caller. The
        condition string is checked for CEL syntax correctness on creation. For
        more information, see the CEL spec: https://github.com/google/cel-spec
        and its language definition:
        https://github.com/google/cel-spec/blob/master/doc/langdef.md

     --description=DESCRIPTION
        A description of what this policy aims to achieve, for convenience
        purposes. The description can at most include 256 UTF-8 characters.

     --path=PATH
        The path for which this policy applies, specified as a glob pattern.
        For more information on glob, see the manual page:
        https://man7.org/linux/man-pages/man7/glob.7.html.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the recaptchaenterprise/v1 API. The full documentation
    for this API can be found at:
    https://cloud.google.com/recaptcha-enterprise/

NOTES
    This variant is also available:

        $ gcloud alpha recaptcha firewall-policies create
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined and the corrections listed in Notes are applied.

```bash
gcloud recaptcha firewall-policies create \
    --path='/login/*' \
    --condition='recaptcha.assessment_type == AssessmentType.LITE && recaptcha.score >= 0.5' \
    --actions=allow,set_header=foo=bar \
    --project=PROJECT_ID
```

### gcloud recaptcha firewall-policies delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud recaptcha firewall-policies delete - delete one or more reCAPTCHA
        Firewall Policies

SYNOPSIS
    gcloud recaptcha firewall-policies delete FIREWALL_POLICY
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete one or more reCAPTCHA Firewall Policies from a given cloud project.

EXAMPLES
    To delete a reCAPTCHA firewall policies, run:

        $ gcloud recaptcha firewall-policies delete policy-id \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Firewall policy resource - The reCAPTCHA firewall policy to delete. This
     represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument firewall_policy on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       FIREWALL_POLICY
          ID of the firewall_policy or fully qualified identifier for the
          firewall_policy.

          To set the firewall_policy attribute:
          + provide the argument firewall_policy on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the recaptchaenterprise/v1 API. The full documentation
    for this API can be found at:
    https://cloud.google.com/recaptcha-enterprise/

NOTES
    This variant is also available:

        $ gcloud alpha recaptcha firewall-policies delete
```

### gcloud recaptcha firewall-policies describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud recaptcha firewall-policies describe - describe reCAPTCHA Firewall
        Policy

SYNOPSIS
    gcloud recaptcha firewall-policies describe FIREWALL_POLICY
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Get the details of a reCAPTCHA Firewall Policy.

EXAMPLES
    To get details on a reCAPTCHA firewall policy, run:

        $ gcloud recaptcha firewall-policies describe policy-id \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Firewall policy resource - The reCAPTCHA firewall policy to describe. This
     represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument firewall_policy on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       FIREWALL_POLICY
          ID of the firewall_policy or fully qualified identifier for the
          firewall_policy.

          To set the firewall_policy attribute:
          + provide the argument firewall_policy on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the recaptchaenterprise/v1 API. The full documentation
    for this API can be found at:
    https://cloud.google.com/recaptcha-enterprise/

NOTES
    This variant is also available:

        $ gcloud alpha recaptcha firewall-policies describe
```

### gcloud recaptcha firewall-policies list

```text
NAME
    gcloud recaptcha firewall-policies list - list reCAPTCHA Firewall Policies

SYNOPSIS
    gcloud recaptcha firewall-policies list [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List all of the reCAPTCHA Firewall Policies that exist in a given project.

EXAMPLES
    To list all the reCAPTCHA firewall policies existing for your project, run:

        $ gcloud recaptcha firewall-policies list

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
    This command uses the recaptchaenterprise/v1 API. The full documentation
    for this API can be found at:
    https://cloud.google.com/recaptcha-enterprise/

NOTES
    This variant is also available:

        $ gcloud alpha recaptcha firewall-policies list
```

### gcloud recaptcha firewall-policies reorder

Adapted (not in the official docs): in this help text, the `reorder` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud recaptcha firewall-policies reorder - reorder all Firewall Policies

SYNOPSIS
    gcloud recaptcha firewall-policies reorder --names=[NAMES,...]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Reorder all reCAPTCHA Firewall Policies.

EXAMPLES
    To reorder the list of reCAPTCHA firewall policies, run:

        $ gcloud recaptcha firewall-policies reorder \
            --names=policy-name,policy-name,policy-name \
            --project=PROJECT_ID

REQUIRED FLAGS
     --names=[NAMES,...]
        Names of all firewall policies in desired order.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the recaptchaenterprise/v1 API. The full documentation
    for this API can be found at:
    https://cloud.google.com/recaptcha-enterprise/

NOTES
    This variant is also available:

        $ gcloud alpha recaptcha firewall-policies reorder
```

### gcloud recaptcha firewall-policies update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud recaptcha firewall-policies update - update a Firewall Policy

SYNOPSIS
    gcloud recaptcha firewall-policies update FIREWALL_POLICY
        [--actions=ACTIONS] [--condition=CONDITION] [--description=DESCRIPTION]
        [--path=PATH] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a reCAPTCHA Firewall Policy.

EXAMPLES
    To update the information of a reCAPTCHA firewall policy, run:

        $ gcloud recaptcha firewall-policies update policy-id \
            --description='updated description' --actions=block \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Firewall policy resource - The reCAPTCHA firewall policy to update. This
     represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument firewall_policy on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       FIREWALL_POLICY
          ID of the firewall_policy or fully qualified identifier for the
          firewall_policy.

          To set the firewall_policy attribute:
          + provide the argument firewall_policy on the command line.

FLAGS
     --actions=ACTIONS
        The actions that the caller should take regarding the user. There
        should be at most 1 terminal action. A terminal action is any action
        that forces a response, such as Allow, Block or Substitute. If it makes
        sense for it to happen multple times, such as SetHeader, the action is
        non-terminal.

        Examples:
        * Block and set the header with key foo to value bar
          + --actions=block,set_header=foo=bar
        * Substitute with path google.com and set two headers, one with key
          key1 to value value1 and one with key key2 to value value2
          + --actions=substitute=google.com,set_header=key1=value1,set_header=key2=value2

     --condition=CONDITION
        A CEL (Common Expression Language) conditional expression that
        specifies if this policy applies to an incoming user request. If this
        condition evaluates to true and the requested path matched the path
        pattern, the associated actions should be executed by the caller. The
        condition string is checked for CEL syntax correctness on creation. For
        more information, see the CEL spec: https://github.com/google/cel-spec
        and its language definition:
        https://github.com/google/cel-spec/blob/master/doc/langdef.md

     --description=DESCRIPTION
        A description of what this policy aims to achieve, for convenience
        purposes. The description can at most include 256 UTF-8 characters.

     --path=PATH
        The path for which this policy applies, specified as a glob pattern.
        For more information on glob, see the manual page:
        https://man7.org/linux/man-pages/man7/glob.7.html.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the recaptchaenterprise/v1 API. The full documentation
    for this API can be found at:
    https://cloud.google.com/recaptcha-enterprise/

NOTES
    This variant is also available:

        $ gcloud alpha recaptcha firewall-policies update
```

### gcloud alpha recaptcha firewall-policies create

```text
NAME
    gcloud alpha recaptcha firewall-policies create - create a Firewall Policy

SYNOPSIS
    gcloud alpha recaptcha firewall-policies create [--actions=ACTIONS]
        [--condition=CONDITION] [--description=DESCRIPTION] [--path=PATH]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha recaptcha firewall-policies delete

```text
NAME
    gcloud alpha recaptcha firewall-policies delete - delete one or more
        reCAPTCHA Firewall Policies

SYNOPSIS
    gcloud alpha recaptcha firewall-policies delete FIREWALL_POLICY
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha recaptcha firewall-policies describe

```text
NAME
    gcloud alpha recaptcha firewall-policies describe - describe reCAPTCHA
        Firewall Policy

SYNOPSIS
    gcloud alpha recaptcha firewall-policies describe FIREWALL_POLICY
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha recaptcha firewall-policies list

```text
NAME
    gcloud alpha recaptcha firewall-policies list - list reCAPTCHA Firewall
        Policies

SYNOPSIS
    gcloud alpha recaptcha firewall-policies list [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha recaptcha firewall-policies reorder

```text
NAME
    gcloud alpha recaptcha firewall-policies reorder - reorder all Firewall
        Policies

SYNOPSIS
    gcloud alpha recaptcha firewall-policies reorder --names=[NAMES,...]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha recaptcha firewall-policies update

```text
NAME
    gcloud alpha recaptcha firewall-policies update - update a Firewall Policy

SYNOPSIS
    gcloud alpha recaptcha firewall-policies update FIREWALL_POLICY
        [--actions=ACTIONS] [--condition=CONDITION] [--description=DESCRIPTION]
        [--path=PATH] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud recaptcha firewall-policies create` | `--actions=ACTIONS` | FLAGS | The actions that the caller should take regarding the user. |
| `gcloud recaptcha firewall-policies create` | `--condition=CONDITION` | FLAGS | A CEL (Common Expression Language) conditional expression that specifies if this policy applies to an incoming user request. |
| `gcloud recaptcha firewall-policies create` | `--description=DESCRIPTION` | FLAGS | A description of what this policy aims to achieve, for convenience purposes. |
| `gcloud recaptcha firewall-policies create` | `--path=PATH` | FLAGS | The path for which this policy applies, specified as a glob pattern. |
| `gcloud recaptcha firewall-policies delete` | `FIREWALL_POLICY` | POSITIONAL ARGUMENTS | ID of the firewall\_policy or fully qualified identifier for the firewall\_policy. |
| `gcloud recaptcha firewall-policies describe` | `FIREWALL_POLICY` | POSITIONAL ARGUMENTS | ID of the firewall\_policy or fully qualified identifier for the firewall\_policy. |
| `gcloud recaptcha firewall-policies list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud recaptcha firewall-policies list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud recaptcha firewall-policies list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud recaptcha firewall-policies list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud recaptcha firewall-policies list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud recaptcha firewall-policies reorder` | `--names=[NAMES,...]` | REQUIRED FLAGS | Names of all firewall policies in desired order. |
| `gcloud recaptcha firewall-policies update` | `FIREWALL_POLICY` | POSITIONAL ARGUMENTS | ID of the firewall\_policy or fully qualified identifier for the firewall\_policy. |
| `gcloud recaptcha firewall-policies update` | `--actions=ACTIONS` | FLAGS | The actions that the caller should take regarding the user. |
| `gcloud recaptcha firewall-policies update` | `--condition=CONDITION` | FLAGS | A CEL (Common Expression Language) conditional expression that specifies if this policy applies to an incoming user request. |
| `gcloud recaptcha firewall-policies update` | `--description=DESCRIPTION` | FLAGS | A description of what this policy aims to achieve, for convenience purposes. |
| `gcloud recaptcha firewall-policies update` | `--path=PATH` | FLAGS | The path for which this policy applies, specified as a glob pattern. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-28); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-28) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `reorder` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/recaptcha/firewall-policies (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
