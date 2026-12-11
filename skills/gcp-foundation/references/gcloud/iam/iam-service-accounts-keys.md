---
source: https://docs.cloud.google.com/sdk/gcloud/reference/iam/service-accounts/keys
---

# gcloud iam service-accounts keys

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud iam service-accounts keys create

Adapted (not in the official docs): in this help text, the `create` example adds the `--project=PROJECT_ID` placeholder, which does not select the target service account (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud iam service-accounts keys create - create a service account key

SYNOPSIS
    gcloud iam service-accounts keys create OUTPUT-FILE
        --iam-account=IAM_ACCOUNT
        [--key-file-type=KEY_FILE_TYPE; default="json"] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    If the service account does not exist, this command returns a
    PERMISSION_DENIED error.

EXAMPLES
    To create a new service account key and save the private portion of the key
    locally, run:

        $ gcloud iam service-accounts keys create key.json \
            --iam-account=my-iam-account@my-project.iam.gserviceaccount.com \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     OUTPUT-FILE
        The path where the resulting private key should be written. File system
        write permission will be checked on the specified path prior to the key
        creation.

REQUIRED FLAGS
     --iam-account=IAM_ACCOUNT
        The service account for which to create a key.

        To list all service accounts in the project, run:

            $ gcloud iam service-accounts list

OPTIONAL FLAGS
     --key-file-type=KEY_FILE_TYPE; default="json"
        The type of key to create. KEY_FILE_TYPE must be one of: json, p12.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    The option --key-file-type=p12 is available here only for legacy reasons;
    all new use cases are encouraged to use the default 'json' format.

    These variants are also available:

        $ gcloud alpha iam service-accounts keys create

        $ gcloud beta iam service-accounts keys create
```

### gcloud iam service-accounts keys delete

Adapted (not in the official docs): in this help text, the `delete` example adds the `--project=PROJECT_ID` placeholder, which does not select the target service account (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud iam service-accounts keys delete - delete a service account key

SYNOPSIS
    gcloud iam service-accounts keys delete KEY-ID --iam-account=IAM_ACCOUNT
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    If the service account does not exist, this command returns a
    PERMISSION_DENIED error.

EXAMPLES
    To delete a key with ID b4f1037aeef9ab37deee9 for the service account
    my-iam-account@my-project.iam.gserviceaccount.com, run:

        $ gcloud iam service-accounts keys delete b4f1037aeef9ab37deee9 \
            --iam-account=my-iam-account@my-project.iam.gserviceaccount.com \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     KEY-ID
        The key to delete.

REQUIRED FLAGS
     --iam-account=IAM_ACCOUNT
        The service account from which to delete a key.

        To list all service accounts in the project, run:

            $ gcloud iam service-accounts list

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha iam service-accounts keys delete

        $ gcloud beta iam service-accounts keys delete
```

### gcloud iam service-accounts keys disable

```text
NAME
    gcloud iam service-accounts keys disable - disable a service account key

SYNOPSIS
    gcloud iam service-accounts keys disable
        (IAM_KEY : --iam-account=IAM_ACCOUNT) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Disable a service account key.

    If the service account does not exist, this command returns a
    PERMISSION_DENIED error.

EXAMPLES
    To disable a key with ID b4f1037aeef9ab37deee9 for the service account
    my-iam-account@my-project.iam.gserviceaccount.com, run:

        gcloud iam service-accounts keys disable b4f1037aeef9ab37deee9 --iam-account=my-iam-account@my-project.iam.gserviceaccount.com

POSITIONAL ARGUMENTS
     IamKey resource - The id of the key to disable. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument iam_key on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       IAM_KEY
          ID of the iamKey or fully qualified identifier for the iamKey.

          To set the iam_key attribute:
          + provide the argument iam_key on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --iam-account=IAM_ACCOUNT
          The name of the IAM ServiceAccount.

          To set the iam-account attribute:
          + provide the argument iam_key on the command line with a fully
            specified name;
          + provide the argument --iam-account on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the iam/v1 API. The full documentation for this API can
    be found at: https://cloud.google.com/iam/

NOTES
    These variants are also available:

        $ gcloud alpha iam service-accounts keys disable

        $ gcloud beta iam service-accounts keys disable
```

### gcloud iam service-accounts keys enable

```text
NAME
    gcloud iam service-accounts keys enable - enable a service account key

SYNOPSIS
    gcloud iam service-accounts keys enable
        (IAM_KEY : --iam-account=IAM_ACCOUNT) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Enable a service account key.

    If the service account does not exist, this command returns a
    PERMISSION_DENIED error.

EXAMPLES
    To enable a key with ID b4f1037aeef9ab37deee9 for the service account
    my-iam-account@my-project.iam.gserviceaccount.com, run:

        gcloud iam service-accounts keys enable b4f1037aeef9ab37deee9 --iam-account=my-iam-account@my-project.iam.gserviceaccount.com

POSITIONAL ARGUMENTS
     IamKey resource - The id of the key to disable. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument iam_key on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       IAM_KEY
          ID of the iamKey or fully qualified identifier for the iamKey.

          To set the iam_key attribute:
          + provide the argument iam_key on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --iam-account=IAM_ACCOUNT
          The name of the IAM ServiceAccount.

          To set the iam-account attribute:
          + provide the argument iam_key on the command line with a fully
            specified name;
          + provide the argument --iam-account on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the iam/v1 API. The full documentation for this API can
    be found at: https://cloud.google.com/iam/

NOTES
    These variants are also available:

        $ gcloud alpha iam service-accounts keys enable

        $ gcloud beta iam service-accounts keys enable
```

### gcloud iam service-accounts keys list

```text
NAME
    gcloud iam service-accounts keys list - list the keys for a service account

SYNOPSIS
    gcloud iam service-accounts keys list --iam-account=IAM_ACCOUNT
        [--created-before=CREATED_BEFORE]
        [--managed-by=MANAGED_BY; default="any"] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    If the service account does not exist, this command returns a
    PERMISSION_DENIED error.

EXAMPLES
    To list all user-managed keys created before noon on July 19th, 2015 (to
    perform key rotation, for example), run:

        $ gcloud iam service-accounts keys list \
            --iam-account=my-iam-account@my-project.iam.gserviceaccount.com \
        --managed-by=user --created-before=2015-07-19T12:00:00Z

REQUIRED FLAGS
     --iam-account=IAM_ACCOUNT
        A textual name to display for the account.

FLAGS
     --created-before=CREATED_BEFORE
        Return only keys created before the specified time. Common time formats
        are accepted. This is equivalent to
        --filter="validAfterTime<DATE_TIME". See $ gcloud topic datetimes for
        information on time formats.

     --managed-by=MANAGED_BY; default="any"
        The types of keys to list. MANAGED_BY must be one of: user, system,
        any.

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

NOTES
    These variants are also available:

        $ gcloud alpha iam service-accounts keys list

        $ gcloud beta iam service-accounts keys list
```

### gcloud iam service-accounts keys upload

```text
NAME
    gcloud iam service-accounts keys upload - upload a public key for an IAM
        service account

SYNOPSIS
    gcloud iam service-accounts keys upload PUBLIC_KEY_FILE
        --iam-account=IAM_ACCOUNT [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Upload a public key for an IAM service account.

    If the service account does not exist, this command returns a
    PERMISSION_DENIED error.

EXAMPLES
    The following command uploads a public key certificate to a service
    account:        gcloud iam service-accounts keys upload test_data/public_key.cert --iam-account=my-iam-account@my-project.iam.gserviceaccount.com

POSITIONAL ARGUMENTS
     PUBLIC_KEY_FILE
        Path of the file containing the public key. Note that only public key
        data in the format of RSA_X509_PEM is supported. See
        https://cloud.google.com/iot/docs/concepts/device-security#public_key_format
        for more information.

REQUIRED FLAGS
     IamAccount resource - The service account for which to upload a key. This
     represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --iam-account on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --iam-account=IAM_ACCOUNT
          ID of the iamAccount or fully qualified identifier for the
          iamAccount.

          To set the iam-account attribute:
          + provide the argument --iam-account on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the iam/v1 API. The full documentation for this API can
    be found at: https://cloud.google.com/iam/

NOTES
    These variants are also available:

        $ gcloud alpha iam service-accounts keys upload

        $ gcloud beta iam service-accounts keys upload
```

### gcloud beta iam service-accounts keys create

```text
NAME
    gcloud beta iam service-accounts keys create - create a service account key

SYNOPSIS
    gcloud beta iam service-accounts keys create OUTPUT-FILE
        --iam-account=IAM_ACCOUNT
        [--key-file-type=KEY_FILE_TYPE; default="json"] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta iam service-accounts keys delete

```text
NAME
    gcloud beta iam service-accounts keys delete - delete a service account key

SYNOPSIS
    gcloud beta iam service-accounts keys delete KEY-ID
        --iam-account=IAM_ACCOUNT [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta iam service-accounts keys disable

```text
NAME
    gcloud beta iam service-accounts keys disable - disable a service account
        key

SYNOPSIS
    gcloud beta iam service-accounts keys disable
        (IAM_KEY : --iam-account=IAM_ACCOUNT) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta iam service-accounts keys enable

```text
NAME
    gcloud beta iam service-accounts keys enable - enable a service account key

SYNOPSIS
    gcloud beta iam service-accounts keys enable
        (IAM_KEY : --iam-account=IAM_ACCOUNT) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta iam service-accounts keys get-public-key

```text
NAME
    gcloud beta iam service-accounts keys get-public-key - get the public key
        for a service account key pair

SYNOPSIS
    gcloud beta iam service-accounts keys get-public-key KEY-ID
        --iam-account=IAM_ACCOUNT --output-file=OUTPUT_FILE
        [--type=TYPE; default="pem"] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To get the public key for some key ID for some service account (to validate
    a blob or JWT signature, for example), run:

        $ gcloud beta iam service-accounts keys get-public-key keyid \
            --output-file=key-file \
            --iam-account=my-iam-account@my-project.iam.gserviceaccount.com
```

### gcloud beta iam service-accounts keys list

```text
NAME
    gcloud beta iam service-accounts keys list - list the keys for a service
        account

SYNOPSIS
    gcloud beta iam service-accounts keys list --iam-account=IAM_ACCOUNT
        [--created-before=CREATED_BEFORE]
        [--managed-by=MANAGED_BY; default="any"] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta iam service-accounts keys upload

```text
NAME
    gcloud beta iam service-accounts keys upload - upload a public key for an
        IAM service account

SYNOPSIS
    gcloud beta iam service-accounts keys upload PUBLIC_KEY_FILE
        --iam-account=IAM_ACCOUNT [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha iam service-accounts keys config export

Adapted (not in the official docs): in this help text, the `export` examples add the `--project=PROJECT_ID` placeholder (for a single key it does not select the target service account; with `--all` it selects the project; see Notes), and add `--iam-account=IAM_ACCOUNT`, which the SYNOPSIS requires; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha iam service-accounts keys config export - export the
        configuration for a Iam key

SYNOPSIS
    gcloud alpha iam service-accounts keys config export
        ([IAM_KEY : --iam-account=IAM_ACCOUNT] --all)
        [--path=PATH; default="-"] [--resource-format=RESOURCE_FORMAT]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To export the configuration for a key, run:

        $ gcloud alpha iam service-accounts keys config export my-key \
            --project=PROJECT_ID \
            --iam-account=IAM_ACCOUNT

    To export the configuration for a key to a file, run:

        $ gcloud alpha iam service-accounts keys config export my-key \
            --path=/path/to/dir/ \
            --project=PROJECT_ID \
            --iam-account=IAM_ACCOUNT

    To export the configuration for a key in Terraform HCL format, run:

        $ gcloud alpha iam service-accounts keys config export my-key \
            --resource-format=terraform \
            --project=PROJECT_ID \
            --iam-account=IAM_ACCOUNT

    To export the configurations for all keys within a project, run:

        $ gcloud alpha iam service-accounts keys config export --all \
            --project=PROJECT_ID
```

### gcloud alpha iam service-accounts keys create

```text
NAME
    gcloud alpha iam service-accounts keys create - create a service account
        key

SYNOPSIS
    gcloud alpha iam service-accounts keys create OUTPUT-FILE
        --iam-account=IAM_ACCOUNT
        [--key-file-type=KEY_FILE_TYPE; default="json"] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha iam service-accounts keys delete

```text
NAME
    gcloud alpha iam service-accounts keys delete - delete a service account
        key

SYNOPSIS
    gcloud alpha iam service-accounts keys delete KEY-ID
        --iam-account=IAM_ACCOUNT [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha iam service-accounts keys disable

```text
NAME
    gcloud alpha iam service-accounts keys disable - disable a service account
        key

SYNOPSIS
    gcloud alpha iam service-accounts keys disable
        (IAM_KEY : --iam-account=IAM_ACCOUNT) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha iam service-accounts keys enable

```text
NAME
    gcloud alpha iam service-accounts keys enable - enable a service account
        key

SYNOPSIS
    gcloud alpha iam service-accounts keys enable
        (IAM_KEY : --iam-account=IAM_ACCOUNT) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha iam service-accounts keys get-public-key

```text
NAME
    gcloud alpha iam service-accounts keys get-public-key - get the public key
        for a service account key pair

SYNOPSIS
    gcloud alpha iam service-accounts keys get-public-key KEY-ID
        --iam-account=IAM_ACCOUNT --output-file=OUTPUT_FILE
        [--type=TYPE; default="pem"] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha iam service-accounts keys list

```text
NAME
    gcloud alpha iam service-accounts keys list - list the keys for a service
        account

SYNOPSIS
    gcloud alpha iam service-accounts keys list --iam-account=IAM_ACCOUNT
        [--created-before=CREATED_BEFORE]
        [--managed-by=MANAGED_BY; default="any"] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha iam service-accounts keys upload

```text
NAME
    gcloud alpha iam service-accounts keys upload - upload a public key for an
        IAM service account

SYNOPSIS
    gcloud alpha iam service-accounts keys upload PUBLIC_KEY_FILE
        --iam-account=IAM_ACCOUNT [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud iam service-accounts keys create` | `OUTPUT-FILE` | POSITIONAL ARGUMENTS | The path where the resulting private key should be written. |
| `gcloud iam service-accounts keys create` | `--iam-account=IAM_ACCOUNT` | REQUIRED FLAGS | The service account for which to create a key. |
| `gcloud iam service-accounts keys create` | `--key-file-type=KEY_FILE_TYPE` | OPTIONAL FLAGS | The type of key to create. Default: "json". |
| `gcloud iam service-accounts keys delete` | `KEY-ID` | POSITIONAL ARGUMENTS | The key to delete. |
| `gcloud iam service-accounts keys delete` | `--iam-account=IAM_ACCOUNT` | REQUIRED FLAGS | The service account from which to delete a key. |
| `gcloud iam service-accounts keys disable` | `IAM_KEY` | POSITIONAL ARGUMENTS | ID of the iamKey or fully qualified identifier for the iamKey. |
| `gcloud iam service-accounts keys disable` | `--iam-account=IAM_ACCOUNT` | POSITIONAL ARGUMENTS | The name of the IAM ServiceAccount. |
| `gcloud iam service-accounts keys enable` | `IAM_KEY` | POSITIONAL ARGUMENTS | ID of the iamKey or fully qualified identifier for the iamKey. |
| `gcloud iam service-accounts keys enable` | `--iam-account=IAM_ACCOUNT` | POSITIONAL ARGUMENTS | The name of the IAM ServiceAccount. |
| `gcloud iam service-accounts keys list` | `--iam-account=IAM_ACCOUNT` | REQUIRED FLAGS | A textual name to display for the account. |
| `gcloud iam service-accounts keys list` | `--created-before=CREATED_BEFORE` | FLAGS | Return only keys created before the specified time. |
| `gcloud iam service-accounts keys list` | `--managed-by=MANAGED_BY` | FLAGS | The types of keys to list. Default: "any". |
| `gcloud iam service-accounts keys list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud iam service-accounts keys list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud iam service-accounts keys list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud iam service-accounts keys list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud iam service-accounts keys upload` | `PUBLIC_KEY_FILE` | POSITIONAL ARGUMENTS | Path of the file containing the public key. |
| `gcloud iam service-accounts keys upload` | `--iam-account=IAM_ACCOUNT` | REQUIRED FLAGS | ID of the iamAccount or fully qualified identifier for the iamAccount. |
| `gcloud beta iam service-accounts keys get-public-key` | `KEY-ID` | POSITIONAL ARGUMENTS | The key to get. |
| `gcloud beta iam service-accounts keys get-public-key` | `--iam-account=IAM_ACCOUNT` | REQUIRED FLAGS | A textual name to display for the account. |
| `gcloud beta iam service-accounts keys get-public-key` | `--output-file=OUTPUT_FILE` | REQUIRED FLAGS | The output file to write the public key. |
| `gcloud beta iam service-accounts keys get-public-key` | `--type=TYPE` | OPTIONAL FLAGS | The type of the public key to get. Default: "pem". |
| `gcloud alpha iam service-accounts keys config export` | `IAM_KEY` | POSITIONAL ARGUMENTS | ID of the iamKey or fully qualified identifier for the iamKey. |
| `gcloud alpha iam service-accounts keys config export` | `--iam-account=IAM_ACCOUNT` | POSITIONAL ARGUMENTS | The name of the IAM ServiceAccount. |
| `gcloud alpha iam service-accounts keys config export` | `--all` | POSITIONAL ARGUMENTS | Retrieve all resources within the project. |
| `gcloud alpha iam service-accounts keys config export` | `--path=PATH` | FLAGS | Path of the directory or file to output configuration(s). Default: "-". |
| `gcloud alpha iam service-accounts keys config export` | `--resource-format=RESOURCE_FORMAT` | FLAGS | Format of the configuration to export. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `export` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property; the examples here use `--project=PROJECT_ID`. For a single key (`create` / `delete` / `export` with `IAM_KEY`), `--project` does not select the target service account: the POSITIONAL ARGUMENTS of the command's help have no project attribute (for `keys config export`, see `gcloud alpha iam service-accounts keys config export --help`; that section is not reproduced on this page), so the account is determined by `--iam-account` (the email or numeric unique ID). With `keys config export --all`, which retrieves all resources within the project, `--project=PROJECT_ID` is the project whose keys are exported. Replace the values in the example with your own, and check the account itself (for example with `describe`) before changing it. Examples that omit the `--iam-account` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--iam-account=IAM_ACCOUNT`.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/iam/service-accounts/keys (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
