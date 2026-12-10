---
source: https://docs.cloud.google.com/sdk/gcloud/reference/storage/hmac
---

# gcloud storage hmac

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud storage hmac create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud storage hmac create - add a service account HMAC

SYNOPSIS
    gcloud storage hmac create SERVICE_ACCOUNT [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud storage hmac create command creates an HMAC key for the specified
    service account. The secret key material is only available upon creation,
    so be sure to store the returned secret along with the access_id.

EXAMPLES
    To create an HMAC key for
    test.service.account@test_project.iam.gserviceaccount.com:

        $ gcloud storage hmac create \
            test.service.account@test_project.iam.gserviceaccount.com \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     SERVICE_ACCOUNT
        The service account email.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha storage hmac create
```

### gcloud storage hmac delete

Adapted (not in the official docs): in this help text, the `gcloud storage hmac delete` example adds the arguments that the SYNOPSIS requires (`ACCESS_ID`) and the target project (`--project=PROJECT_ID`); the `delete` example names the target project with the `PROJECT_ID` placeholder; the introductory sentence of that second example is reworded because the command takes a required `ACCESS_ID` and has no prompt for choosing a key (the help says "To be prompted for HMAC keys to delete"); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud storage hmac delete - remove a service account HMAC

SYNOPSIS
    gcloud storage hmac delete ACCESS_ID [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud storage hmac delete permanently deletes the specified HMAC key. Note
    that keys must be updated to be in the INACTIVE state before they can be
    deleted.

EXAMPLES
    To delete a specific HMAC key:

        $ gcloud storage hmac delete GOOG56JBMFZX6PMPTQ62VD2 \
            --project=PROJECT_ID

    To delete the HMAC key with a given access ID:

        $ gcloud storage hmac delete ACCESS_ID --project=PROJECT_ID

POSITIONAL ARGUMENTS
     ACCESS_ID
        Access ID for HMAC key to delete.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha storage hmac delete
```

### gcloud storage hmac describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud storage hmac describe - describes a service account HMAC key

SYNOPSIS
    gcloud storage hmac describe ACCESS_ID [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud storage hmac describe retrieves the specified HMAC key's metadata.
    Note that there is no option to retrieve a key's secret material after it
    has been created.

EXAMPLES
    The following command retrieves the HMAC key's metadata:

        $ gcloud storage hmac describe GOOG56JBMFZX6PMPTQ62VD2 \
            --project=PROJECT_ID

    Note GOOG56JBMFZX6PMPTQ62VD2 is the ACCESS_ID of the HMAC key.

POSITIONAL ARGUMENTS
     ACCESS_ID
        The Access ID
        (https://cloud.google.com/storage/docs/authentication/hmackeys#overview)
        of the HMAC key

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha storage hmac describe
```

### gcloud storage hmac list

```text
NAME
    gcloud storage hmac list - list service account HMAC keys

SYNOPSIS
    gcloud storage hmac list [--all, -a] [--long, -l]
        [--service-account=SERVICE_ACCOUNT, -u SERVICE_ACCOUNT]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud storage hmac list lists the HMAC key metadata for keys in the
    current project.

EXAMPLES
    To show metadata for all keys, including recently deleted keys:

        $ gcloud storage hmac list --all --long

    To list only HMAC keys belonging to the service account
    test.sa@test.iam.gserviceaccount.com:

        $ gcloud storage hmac list \
            --service-account=test.sa@test.iam.gserviceaccount.com

FLAGS
     --all, -a
        Shows all keys, including recently deleted keys.

     --long, -l
        Use long listing format, showing the full metadata for each key
        excluding the secret.

     --service-account=SERVICE_ACCOUNT, -u SERVICE_ACCOUNT
        Filter keys for the provided service account email.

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
    This variant is also available:

        $ gcloud alpha storage hmac list
```

### gcloud storage hmac update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud storage hmac update - change the status of a service account HMAC

SYNOPSIS
    gcloud storage hmac update ACCESS_ID (--activate | --deactivate)
        [--etag=ETAG, -e ETAG] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud storage hmac update sets the state of the specified key. Valid state
    arguments are ACTIVE and INACTIVE. To set a key to state DELETED, use
    gcloud storage hmac delete on an INACTIVE key. If an etag is set in the
    command, it will only succeed if the provided etag matches the etag of the
    stored key.

EXAMPLES
    To activate an HMAC key:

        $ gcloud storage hmac update GOOG56JBMFZX6PMPTQ62VD2 --activate \
            --project=PROJECT_ID

    To set the state of an HMAC key to INACTIVE provided its etag is M42da=:

        $ gcloud storage hmac update GOOG56JBMFZX6PMPTQ62VD2 --deactivate \
            --etag=M42da= \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     ACCESS_ID
        Access ID for HMAC key to update.

REQUIRED FLAGS
     Exactly one of these must be specified:

       --activate
          Sets the state of the specified key to ACTIVE.

       --deactivate
          Sets the state of the specified key to INACTIVE.

OPTIONAL FLAGS
     --etag=ETAG, -e ETAG
        If provided, the update will only be performed if the specified etag
        matches the etag of the stored key.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha storage hmac update
```

### gcloud alpha storage hmac create

```text
NAME
    gcloud alpha storage hmac create - add a service account HMAC

SYNOPSIS
    gcloud alpha storage hmac create SERVICE_ACCOUNT [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha storage hmac delete

```text
NAME
    gcloud alpha storage hmac delete - remove a service account HMAC

SYNOPSIS
    gcloud alpha storage hmac delete ACCESS_ID [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha storage hmac describe

```text
NAME
    gcloud alpha storage hmac describe - describes a service account HMAC key

SYNOPSIS
    gcloud alpha storage hmac describe ACCESS_ID [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha storage hmac list

```text
NAME
    gcloud alpha storage hmac list - list service account HMAC keys

SYNOPSIS
    gcloud alpha storage hmac list [--all, -a] [--long, -l]
        [--service-account=SERVICE_ACCOUNT, -u SERVICE_ACCOUNT]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha storage hmac update

```text
NAME
    gcloud alpha storage hmac update - change the status of a service account
        HMAC

SYNOPSIS
    gcloud alpha storage hmac update ACCESS_ID (--activate | --deactivate)
        [--etag=ETAG, -e ETAG] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud storage hmac create` | `SERVICE_ACCOUNT` | POSITIONAL ARGUMENTS | The service account email. |
| `gcloud storage hmac delete` | `ACCESS_ID` | POSITIONAL ARGUMENTS | Access ID for HMAC key to delete. |
| `gcloud storage hmac describe` | `ACCESS_ID` | POSITIONAL ARGUMENTS | The Access ID (https://cloud.google.com/storage/docs/authentication/hmackeys#overview) of the HMAC key |
| `gcloud storage hmac list` | `--all, -a` | FLAGS | Shows all keys, including recently deleted keys. |
| `gcloud storage hmac list` | `--long, -l` | FLAGS | Use long listing format, showing the full metadata for each key excluding the secret. |
| `gcloud storage hmac list` | `--service-account=SERVICE_ACCOUNT, -u SERVICE_ACCOUNT` | FLAGS | Filter keys for the provided service account email. |
| `gcloud storage hmac list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud storage hmac list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud storage hmac list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud storage hmac list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud storage hmac list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud storage hmac update` | `ACCESS_ID` | POSITIONAL ARGUMENTS | Access ID for HMAC key to update. |
| `gcloud storage hmac update` | `--activate` | REQUIRED FLAGS | Sets the state of the specified key to ACTIVE. |
| `gcloud storage hmac update` | `--deactivate` | REQUIRED FLAGS | Sets the state of the specified key to INACTIVE. |
| `gcloud storage hmac update` | `--etag=ETAG, -e ETAG` | OPTIONAL FLAGS | If provided, the update will only be performed if the specified etag matches the etag of the stored key. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples that give only the command): the example of `gcloud storage hmac delete` (added: `ACCESS_ID`) in `gcloud help` gives only the command, without the arguments that the SYNOPSIS requires; the example here adds them as the SYNOPSIS placeholders, plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property. Replace them with your values. The help's sentence before that example ("To be prompted for HMAC keys to delete") is reworded to "To delete the HMAC key with a given access ID": with `ACCESS_ID` required in the SYNOPSIS there is no prompt to choose a key.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them); the examples that gave only the command add the SYNOPSIS placeholders (see the Corrected line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/storage/hmac (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
