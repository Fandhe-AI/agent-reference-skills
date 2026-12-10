---
source: https://docs.cloud.google.com/sdk/gcloud/reference/iap/oauth-clients
---

# gcloud iap oauth-clients

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud iap oauth-clients create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud iap oauth-clients create - create a Cloud IAP OAuth client in the
        project

SYNOPSIS
    gcloud iap oauth-clients create BRAND --display_name=DISPLAY_NAME
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    (DEPRECATED) This command is deprecated and will be non-functional after
    the IAP OAuth Admin APIs are turned down. Jan 19, 2026: Google will
    discontinue support for the IAP OAuth Admin APIs. New projects will not be
    able to use these APIs. March 19, 2026: The IAP OAuth Admin APIs will be
    permanently shut down. Access to this feature will no longer be available.

    gcloud iap oauth-clients create is used to create an OAuth client in the
    project to be used by Cloud IAP. To call this command, the Cloud OAuth
    brand for the project must exist and be set for 'internal only'. The new
    client is owned by Cloud IAP.

EXAMPLES
    To create a Cloud IAP OAuth client for the current project, run:

        $ gcloud iap oauth-clients create BRAND --display_name=DISPLAY_NAME \
            --project=PROJECT_ID

    To create a Cloud IAP OAuth client for the project PROJECT_ID, run:

        $ gcloud iap oauth-clients create BRAND \
          --display_name=DISPLAY_NAME --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Brand resource - Name of the Cloud OAuth brand to create a Cloud IAP OAuth
     client under. This represents a Cloud resource. (NOTE) Some attributes are
     not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument brand on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       BRAND
          ID of the brand or fully qualified identifier for the brand.

          To set the brand attribute:
          + provide the argument brand on the command line.

REQUIRED FLAGS
     --display_name=DISPLAY_NAME
        User friendly name for the Cloud IAP OAuth client.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the iap/v1 API. The full documentation for this API can
    be found at: https://cloud.google.com/iap

NOTES
    These variants are also available:

        $ gcloud alpha iap oauth-clients create

        $ gcloud beta iap oauth-clients create
```

### gcloud iap oauth-clients delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud iap oauth-clients delete - delete a Cloud IAP OAuth client

SYNOPSIS
    gcloud iap oauth-clients delete (NAME : --brand=BRAND)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    (DEPRECATED) This command is deprecated and will be non-functional after
    the IAP OAuth Admin APIs are turned down. Jan 19, 2026: Google will
    discontinue support for the IAP OAuth Admin APIs. New projects will not be
    able to use these APIs. March 19, 2026: The IAP OAuth Admin APIs will be
    permanently shut down. Access to this feature will no longer be available.

    gcloud iap oauth-clients delete is used to delete a Cloud IAP OAuth client.
    Note this command cannot be used to delete any other type of OAuth client
    in your project.

EXAMPLES
    To delete a Cloud IAP OAuth client named CLIENT for the current project and
    brand BRAND, run:

        $ gcloud iap oauth-clients delete CLIENT --brand=BRAND \
            --project=PROJECT_ID

    To delete a Cloud IAP OAuth client named CLIENT for a specific project
    PROJECT_ID and brand BRAND, run:

        $ gcloud iap oauth-clients delete CLIENT --brand=BRAND \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Proxy client resource - Name of the Cloud IAP OAuth client to delete. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument name on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       NAME
          ID of the proxy client or fully qualified identifier for the proxy
          client.

          To set the identity_aware_proxy_clients attribute:
          + provide the argument name on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --brand=BRAND
          The name of the OAuth brand.

          To set the brand attribute:
          + provide the argument name on the command line with a fully
            specified name;
          + provide the argument --brand on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the iap/v1 API. The full documentation for this API can
    be found at: https://cloud.google.com/iap

NOTES
    These variants are also available:

        $ gcloud alpha iap oauth-clients delete

        $ gcloud beta iap oauth-clients delete
```

### gcloud iap oauth-clients describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, and adds `--brand=BRAND`, which the SYNOPSIS requires with the short ID, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud iap oauth-clients describe - describe a Cloud IAP OAuth client

SYNOPSIS
    gcloud iap oauth-clients describe (NAME : --brand=BRAND)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    (DEPRECATED) This command is deprecated and will be non-functional after
    the IAP OAuth Admin APIs are turned down. Jan 19, 2026: Google will
    discontinue support for the IAP OAuth Admin APIs. New projects will not be
    able to use these APIs. March 19, 2026: The IAP OAuth Admin APIs will be
    permanently shut down. Access to this feature will no longer be available.

    gcloud iap oauth-clients describe is used to describe a Cloud IAP OAuth
    client. Note this command cannot be used to describe any other type of
    OAuth client in your project.

EXAMPLES
    To describe a Cloud IAP OAuth client for the current project, run:

        $ gcloud iap oauth-clients describe NAME \
            --project=PROJECT_ID \
            --brand=BRAND

    To describe a Cloud IAP OAuth client for a specific brand, run:

        $ gcloud iap oauth-clients describe NAME --brand=BRAND \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Proxy client resource - Name of the Cloud IAP OAuth client to describe.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument name on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       NAME
          ID of the proxy client or fully qualified identifier for the proxy
          client.

          To set the identity_aware_proxy_clients attribute:
          + provide the argument name on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --brand=BRAND
          The name of the OAuth brand.

          To set the brand attribute:
          + provide the argument name on the command line with a fully
            specified name;
          + provide the argument --brand on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the iap/v1 API. The full documentation for this API can
    be found at: https://cloud.google.com/iap

NOTES
    These variants are also available:

        $ gcloud alpha iap oauth-clients describe

        $ gcloud beta iap oauth-clients describe
```

### gcloud iap oauth-clients list

```text
NAME
    gcloud iap oauth-clients list - list Cloud IAP OAuth clients in the Cloud
        OAuth brand

SYNOPSIS
    gcloud iap oauth-clients list NAME [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    (DEPRECATED) This command is deprecated and will be non-functional after
    the IAP OAuth Admin APIs are turned down. Jan 19, 2026: Google will
    discontinue support for the IAP OAuth Admin APIs. New projects will not be
    able to use these APIs. March 19, 2026: The IAP OAuth Admin APIs will be
    permanently shut down. Access to this feature will no longer be available.

    gcloud iap oauth-clients list is used to list Cloud IAP OAuth clients in a
    Cloud OAuth brand. Note this command will not list any other type of OAuth
    client in your project.

EXAMPLES
    To list the Cloud IAP OAuth clients for the current project, run:

        $ gcloud iap oauth-clients list BRAND

POSITIONAL ARGUMENTS
     Brand resource - Name of the Cloud OAuth brand to list Cloud IAP OAuth
     clients under. This represents a Cloud resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument name on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       NAME
          ID of the brand or fully qualified identifier for the brand.

          To set the brand attribute:
          + provide the argument name on the command line.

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
    This command uses the iap/v1 API. The full documentation for this API can
    be found at: https://cloud.google.com/iap

NOTES
    These variants are also available:

        $ gcloud alpha iap oauth-clients list

        $ gcloud beta iap oauth-clients list
```

### gcloud iap oauth-clients reset-secret

Adapted (not in the official docs): in this help text, the `reset-secret` example names the target project with the `PROJECT_ID` placeholder, and adds `--brand=BRAND`, which the SYNOPSIS requires; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud iap oauth-clients reset-secret - reset a Cloud IAP OAuth client
        secret

SYNOPSIS
    gcloud iap oauth-clients reset-secret (NAME : --brand=BRAND)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    (DEPRECATED) This command is deprecated and will be non-functional after
    the IAP OAuth Admin APIs are turned down. Jan 19, 2026: Google will
    discontinue support for the IAP OAuth Admin APIs. New projects will not be
    able to use these APIs. March 19, 2026: The IAP OAuth Admin APIs will be
    permanently shut down. Access to this feature will no longer be available.

    gcloud iap oauth-clients reset-secret is used to reset a Cloud IAP OAuth
    client secret. Note this command cannot be used to reset the secret for any
    other type of OAuth client in your project.

EXAMPLES
    To reset a Cloud IAP OAuth client secret, run:

        $ gcloud iap oauth-clients reset-secret NAME \
            --project=PROJECT_ID \
            --brand=BRAND

    To reset a Cloud IAP OAuth client secret for a specific brand, run:

        $ gcloud iap oauth-clients reset-secret NAME --brand=BRAND \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Proxy client resource - Name of the Cloud IAP OAuth client whose secret
     will be reset. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument name on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       NAME
          ID of the proxy client or fully qualified identifier for the proxy
          client.

          To set the identity_aware_proxy_clients attribute:
          + provide the argument name on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --brand=BRAND
          The name of the OAuth brand.

          To set the brand attribute:
          + provide the argument name on the command line with a fully
            specified name;
          + provide the argument --brand on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the iap/v1 API. The full documentation for this API can
    be found at: https://cloud.google.com/iap

NOTES
    These variants are also available:

        $ gcloud alpha iap oauth-clients reset-secret

        $ gcloud beta iap oauth-clients reset-secret
```

### gcloud beta iap oauth-clients create

```text
NAME
    gcloud beta iap oauth-clients create - create a Cloud IAP OAuth client in
        the project

SYNOPSIS
    gcloud beta iap oauth-clients create BRAND --display_name=DISPLAY_NAME
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta iap oauth-clients delete

```text
NAME
    gcloud beta iap oauth-clients delete - delete a Cloud IAP OAuth client

SYNOPSIS
    gcloud beta iap oauth-clients delete (NAME : --brand=BRAND)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta iap oauth-clients describe

```text
NAME
    gcloud beta iap oauth-clients describe - describe a Cloud IAP OAuth client

SYNOPSIS
    gcloud beta iap oauth-clients describe (NAME : --brand=BRAND)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta iap oauth-clients list

```text
NAME
    gcloud beta iap oauth-clients list - list Cloud IAP OAuth clients in the
        Cloud OAuth brand

SYNOPSIS
    gcloud beta iap oauth-clients list NAME [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta iap oauth-clients reset-secret

```text
NAME
    gcloud beta iap oauth-clients reset-secret - reset a Cloud IAP OAuth client
        secret

SYNOPSIS
    gcloud beta iap oauth-clients reset-secret (NAME : --brand=BRAND)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha iap oauth-clients create

```text
NAME
    gcloud alpha iap oauth-clients create - create a Cloud IAP OAuth client in
        the project

SYNOPSIS
    gcloud alpha iap oauth-clients create BRAND --display_name=DISPLAY_NAME
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha iap oauth-clients delete

```text
NAME
    gcloud alpha iap oauth-clients delete - delete a Cloud IAP OAuth client

SYNOPSIS
    gcloud alpha iap oauth-clients delete (NAME : --brand=BRAND)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha iap oauth-clients describe

```text
NAME
    gcloud alpha iap oauth-clients describe - describe a Cloud IAP OAuth client

SYNOPSIS
    gcloud alpha iap oauth-clients describe (NAME : --brand=BRAND)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha iap oauth-clients list

```text
NAME
    gcloud alpha iap oauth-clients list - list Cloud IAP OAuth clients in the
        Cloud OAuth brand

SYNOPSIS
    gcloud alpha iap oauth-clients list NAME [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha iap oauth-clients reset-secret

```text
NAME
    gcloud alpha iap oauth-clients reset-secret - reset a Cloud IAP OAuth
        client secret

SYNOPSIS
    gcloud alpha iap oauth-clients reset-secret (NAME : --brand=BRAND)
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud iap oauth-clients create` | `BRAND` | POSITIONAL ARGUMENTS | ID of the brand or fully qualified identifier for the brand. |
| `gcloud iap oauth-clients create` | `--display_name=DISPLAY_NAME` | REQUIRED FLAGS | User friendly name for the Cloud IAP OAuth client. |
| `gcloud iap oauth-clients delete` | `NAME` | POSITIONAL ARGUMENTS | ID of the proxy client or fully qualified identifier for the proxy client. |
| `gcloud iap oauth-clients delete` | `--brand=BRAND` | POSITIONAL ARGUMENTS | The name of the OAuth brand. |
| `gcloud iap oauth-clients describe` | `NAME` | POSITIONAL ARGUMENTS | ID of the proxy client or fully qualified identifier for the proxy client. |
| `gcloud iap oauth-clients describe` | `--brand=BRAND` | POSITIONAL ARGUMENTS | The name of the OAuth brand. |
| `gcloud iap oauth-clients list` | `NAME` | POSITIONAL ARGUMENTS | ID of the brand or fully qualified identifier for the brand. |
| `gcloud iap oauth-clients list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud iap oauth-clients list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud iap oauth-clients list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud iap oauth-clients list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud iap oauth-clients reset-secret` | `NAME` | POSITIONAL ARGUMENTS | ID of the proxy client or fully qualified identifier for the proxy client. |
| `gcloud iap oauth-clients reset-secret` | `--brand=BRAND` | POSITIONAL ARGUMENTS | The name of the OAuth brand. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `reset-secret` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Examples that omit the `--brand` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--brand=BRAND`.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it. Those that omit the `--brand` that the SYNOPSIS requires with the short ID (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--brand=BRAND`.
- Deprecated (quoted from the 593.0.0 help; the migration target is the one the help names): `gcloud iap oauth-clients create`: "This command is deprecated and will be non-functional after the IAP OAuth Admin APIs are turned down. Jan 19, 2026: Google will discontinue support for the IAP OAuth Admin APIs. New projects will not be able to use these APIs. March 19, 2026: The IAP OAuth Admin APIs will be permanently shut down. Access to this feature will no longer be available."; `gcloud iap oauth-clients delete`: "This command is deprecated and will be non-functional after the IAP OAuth Admin APIs are turned down. Jan 19, 2026: Google will discontinue support for the IAP OAuth Admin APIs. New projects will not be able to use these APIs. March 19, 2026: The IAP OAuth Admin APIs will be permanently shut down. Access to this feature will no longer be available."; `gcloud iap oauth-clients describe`: "This command is deprecated and will be non-functional after the IAP OAuth Admin APIs are turned down. Jan 19, 2026: Google will discontinue support for the IAP OAuth Admin APIs. New projects will not be able to use these APIs. March 19, 2026: The IAP OAuth Admin APIs will be permanently shut down. Access to this feature will no longer be available."; `gcloud iap oauth-clients list`: "This command is deprecated and will be non-functional after the IAP OAuth Admin APIs are turned down. Jan 19, 2026: Google will discontinue support for the IAP OAuth Admin APIs. New projects will not be able to use these APIs. March 19, 2026: The IAP OAuth Admin APIs will be permanently shut down. Access to this feature will no longer be available."; `gcloud iap oauth-clients reset-secret`: "This command is deprecated and will be non-functional after the IAP OAuth Admin APIs are turned down. Jan 19, 2026: Google will discontinue support for the IAP OAuth Admin APIs. New projects will not be able to use these APIs. March 19, 2026: The IAP OAuth Admin APIs will be permanently shut down. Access to this feature will no longer be available.".
- Incomplete example (completed in this page): the help text's first `describe` and `reset-secret` examples pass only `NAME`; the brand is set only by "the argument `name` on the command line with a fully specified name" or `--brand` (no property sets it), and gcloud 593.0.0 fails with "Failed to find attribute [brand]" when `NAME` is an ID, so the first examples on this page add `--brand=BRAND`.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Deprecated alpha / beta commands (the 593.0.0 help marks them `(DEPRECATED)` at the start of the DESCRIPTION, which this page leaves out for alpha and beta commands; quoted verbatim): `gcloud beta iap oauth-clients create`: "This command is deprecated and will be non-functional after the IAP OAuth Admin APIs are turned down. Jan 19, 2026: Google will discontinue support for the IAP OAuth Admin APIs. New projects will not be able to use these APIs. March 19, 2026: The IAP OAuth Admin APIs will be permanently shut down. Access to this feature will no longer be available."; `gcloud beta iap oauth-clients delete`: "This command is deprecated and will be non-functional after the IAP OAuth Admin APIs are turned down. Jan 19, 2026: Google will discontinue support for the IAP OAuth Admin APIs. New projects will not be able to use these APIs. March 19, 2026: The IAP OAuth Admin APIs will be permanently shut down. Access to this feature will no longer be available."; `gcloud beta iap oauth-clients describe`: "This command is deprecated and will be non-functional after the IAP OAuth Admin APIs are turned down. Jan 19, 2026: Google will discontinue support for the IAP OAuth Admin APIs. New projects will not be able to use these APIs. March 19, 2026: The IAP OAuth Admin APIs will be permanently shut down. Access to this feature will no longer be available."; `gcloud beta iap oauth-clients list`: "This command is deprecated and will be non-functional after the IAP OAuth Admin APIs are turned down. Jan 19, 2026: Google will discontinue support for the IAP OAuth Admin APIs. New projects will not be able to use these APIs. March 19, 2026: The IAP OAuth Admin APIs will be permanently shut down. Access to this feature will no longer be available."; `gcloud beta iap oauth-clients reset-secret`: "This command is deprecated and will be non-functional after the IAP OAuth Admin APIs are turned down. Jan 19, 2026: Google will discontinue support for the IAP OAuth Admin APIs. New projects will not be able to use these APIs. March 19, 2026: The IAP OAuth Admin APIs will be permanently shut down. Access to this feature will no longer be available."; `gcloud alpha iap oauth-clients create`: "This command is deprecated and will be non-functional after the IAP OAuth Admin APIs are turned down. Jan 19, 2026: Google will discontinue support for the IAP OAuth Admin APIs. New projects will not be able to use these APIs. March 19, 2026: The IAP OAuth Admin APIs will be permanently shut down. Access to this feature will no longer be available."; `gcloud alpha iap oauth-clients delete`: "This command is deprecated and will be non-functional after the IAP OAuth Admin APIs are turned down. Jan 19, 2026: Google will discontinue support for the IAP OAuth Admin APIs. New projects will not be able to use these APIs. March 19, 2026: The IAP OAuth Admin APIs will be permanently shut down. Access to this feature will no longer be available."; `gcloud alpha iap oauth-clients describe`: "This command is deprecated and will be non-functional after the IAP OAuth Admin APIs are turned down. Jan 19, 2026: Google will discontinue support for the IAP OAuth Admin APIs. New projects will not be able to use these APIs. March 19, 2026: The IAP OAuth Admin APIs will be permanently shut down. Access to this feature will no longer be available."; `gcloud alpha iap oauth-clients list`: "This command is deprecated and will be non-functional after the IAP OAuth Admin APIs are turned down. Jan 19, 2026: Google will discontinue support for the IAP OAuth Admin APIs. New projects will not be able to use these APIs. March 19, 2026: The IAP OAuth Admin APIs will be permanently shut down. Access to this feature will no longer be available."; `gcloud alpha iap oauth-clients reset-secret`: "This command is deprecated and will be non-functional after the IAP OAuth Admin APIs are turned down. Jan 19, 2026: Google will discontinue support for the IAP OAuth Admin APIs. New projects will not be able to use these APIs. March 19, 2026: The IAP OAuth Admin APIs will be permanently shut down. Access to this feature will no longer be available.". Do not start new work with them; use the command that the quote names, where it names one.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/iap/oauth-clients (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
