---
source: https://docs.cloud.google.com/sdk/gcloud/reference/iam/workforce-pools/providers/scim-tenants/tokens
---

# gcloud iam workforce-pools providers scim-tenants tokens

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud iam workforce-pools providers scim-tenants tokens create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`PROVIDER_ID`, `SCIM_TENANT_ID`, `WORKFORCE_POOL_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud iam workforce-pools providers scim-tenants tokens create - create an
        IAM workforce identity pool provider SCIM tenant token

SYNOPSIS
    gcloud iam workforce-pools providers scim-tenants tokens create
        (TOKEN : --location=LOCATION --provider=PROVIDER
          --scim-tenant=SCIM_TENANT --workforce-pool=WORKFORCE_POOL)
        [--display-name=DISPLAY_NAME] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a new SCIM token associated with a specific workforce identity pool
    provider SCIM tenant.

    Upon successful creation, the command returns the created SCIM token
    resource.

EXAMPLES
    To create a SCIM token with ID my-token under tenant SCIM_TENANT_ID provider
    PROVIDER_ID in pool WORKFORCE_POOL_ID located in global:

        $ gcloud iam workforce-pools providers scim-tenants tokens create \
            my-token --location=global --workforce-pool=WORKFORCE_POOL_ID \
            --provider=PROVIDER_ID --scim-tenant=SCIM_TENANT_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Workforce pool provider scim token resource - The ID of the SCIM token to
     create. Must be 4-32 characters, alphanumeric ([a-z0-9-]), and cannot
     start with gcp-. The arguments in this group can be used to specify the
     attributes of this resource.

     This must be specified.

       TOKEN
          ID of the workforce pool provider scim token or fully qualified
          identifier for the workforce pool provider scim token.

          To set the token attribute:
          + provide the argument token on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location for the workforce pool.

          To set the location attribute:
          + provide the argument token on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --provider=PROVIDER
          The ID to use for the workforce pool provider, which becomes the
          final component of the resource name. This value must be unique
          within the workforce pool, 4-32 characters in length, and may contain
          the characters [a-z0-9-]. The prefix gcp- is reserved for use by
          Google, and may not be specified.

          To set the provider attribute:
          + provide the argument token on the command line with a fully
            specified name;
          + provide the argument --provider on the command line.

       --scim-tenant=SCIM_TENANT
          The ID for the SCIM tenant, which becomes the final component of the
          resource name. This value must be 4-32 characters, alphanumeric
          ([a-z0-9-]), and cannot start with gcp-.

          To set the scim-tenant attribute:
          + provide the argument token on the command line with a fully
            specified name;
          + provide the argument --scim-tenant on the command line.

       --workforce-pool=WORKFORCE_POOL
          The ID to use for the workforce pool, which becomes the final
          component of the resource name. This value must be a globally unique
          string of 6 to 63 lowercase letters, digits, or hyphens. It must
          start with a letter, and cannot have a trailing hyphen. The prefix
          gcp- is reserved for use by Google, and may not be specified.

          To set the workforce-pool attribute:
          + provide the argument token on the command line with a fully
            specified name;
          + provide the argument --workforce-pool on the command line.

FLAGS
     --display-name=DISPLAY_NAME
        Optional, user-specified display name for the SCIM token (max 32
        characters).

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

        $ gcloud alpha iam workforce-pools providers scim-tenants tokens \
            create

        $ gcloud beta iam workforce-pools providers scim-tenants tokens \
            create
```

### gcloud iam workforce-pools providers scim-tenants tokens delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`PROVIDER_ID`, `SCIM_TENANT_ID`, `TOKEN_ID`, `WORKFORCE_POOL_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud iam workforce-pools providers scim-tenants tokens delete - delete an
        IAM workforce identity pool provider SCIM tenant token

SYNOPSIS
    gcloud iam workforce-pools providers scim-tenants tokens delete
        (TOKEN : --location=LOCATION --provider=PROVIDER
          --scim-tenant=SCIM_TENANT --workforce-pool=WORKFORCE_POOL)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a SCIM token associated with a specific workforce identity pool
    provider SCIM tenant.

EXAMPLES
    To delete a SCIM token with ID TOKEN_ID under tenant SCIM_TENANT_ID provider
    PROVIDER_ID in pool WORKFORCE_POOL_ID located in global:

        $ gcloud iam workforce-pools providers scim-tenants tokens delete \
            TOKEN_ID --location=global --workforce-pool=WORKFORCE_POOL_ID \
            --provider=PROVIDER_ID --scim-tenant=SCIM_TENANT_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Workforce pool provider scim token resource - The SCIM token to delete.
     The arguments in this group can be used to specify the attributes of this
     resource.

     This must be specified.

       TOKEN
          ID of the workforce pool provider scim token or fully qualified
          identifier for the workforce pool provider scim token.

          To set the token attribute:
          + provide the argument token on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location for the workforce pool.

          To set the location attribute:
          + provide the argument token on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --provider=PROVIDER
          The ID to use for the workforce pool provider, which becomes the
          final component of the resource name. This value must be unique
          within the workforce pool, 4-32 characters in length, and may contain
          the characters [a-z0-9-]. The prefix gcp- is reserved for use by
          Google, and may not be specified.

          To set the provider attribute:
          + provide the argument token on the command line with a fully
            specified name;
          + provide the argument --provider on the command line.

       --scim-tenant=SCIM_TENANT
          The ID for the SCIM tenant, which becomes the final component of the
          resource name. This value must be 4-32 characters, alphanumeric
          ([a-z0-9-]), and cannot start with gcp-.

          To set the scim-tenant attribute:
          + provide the argument token on the command line with a fully
            specified name;
          + provide the argument --scim-tenant on the command line.

       --workforce-pool=WORKFORCE_POOL
          The ID to use for the workforce pool, which becomes the final
          component of the resource name. This value must be a globally unique
          string of 6 to 63 lowercase letters, digits, or hyphens. It must
          start with a letter, and cannot have a trailing hyphen. The prefix
          gcp- is reserved for use by Google, and may not be specified.

          To set the workforce-pool attribute:
          + provide the argument token on the command line with a fully
            specified name;
          + provide the argument --workforce-pool on the command line.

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

        $ gcloud alpha iam workforce-pools providers scim-tenants tokens \
            delete

        $ gcloud beta iam workforce-pools providers scim-tenants tokens \
            delete
```

### gcloud iam workforce-pools providers scim-tenants tokens describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`PROVIDER_ID`, `SCIM_TENANT_ID`, `TOKEN_ID`, `WORKFORCE_POOL_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud iam workforce-pools providers scim-tenants tokens describe -
        describe an IAM workforce identity pool provider SCIM tenant token

SYNOPSIS
    gcloud iam workforce-pools providers scim-tenants tokens describe
        (TOKEN : --location=LOCATION --provider=PROVIDER
          --scim-tenant=SCIM_TENANT --workforce-pool=WORKFORCE_POOL)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a SCIM token associated with a specific workforce identity pool
    provider SCIM tenant.

EXAMPLES
    To describe a SCIM token with ID TOKEN_ID under tenant SCIM_TENANT_ID provider
    PROVIDER_ID in pool WORKFORCE_POOL_ID located in global:

        $ gcloud iam workforce-pools providers scim-tenants tokens \
            describe TOKEN_ID --location=global --workforce-pool=WORKFORCE_POOL_ID \
            --provider=PROVIDER_ID --scim-tenant=SCIM_TENANT_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Workforce pool provider scim token resource - The SCIM token to describe.
     The arguments in this group can be used to specify the attributes of this
     resource.

     This must be specified.

       TOKEN
          ID of the workforce pool provider scim token or fully qualified
          identifier for the workforce pool provider scim token.

          To set the token attribute:
          + provide the argument token on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location for the workforce pool.

          To set the location attribute:
          + provide the argument token on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --provider=PROVIDER
          The ID to use for the workforce pool provider, which becomes the
          final component of the resource name. This value must be unique
          within the workforce pool, 4-32 characters in length, and may contain
          the characters [a-z0-9-]. The prefix gcp- is reserved for use by
          Google, and may not be specified.

          To set the provider attribute:
          + provide the argument token on the command line with a fully
            specified name;
          + provide the argument --provider on the command line.

       --scim-tenant=SCIM_TENANT
          The ID for the SCIM tenant, which becomes the final component of the
          resource name. This value must be 4-32 characters, alphanumeric
          ([a-z0-9-]), and cannot start with gcp-.

          To set the scim-tenant attribute:
          + provide the argument token on the command line with a fully
            specified name;
          + provide the argument --scim-tenant on the command line.

       --workforce-pool=WORKFORCE_POOL
          The ID to use for the workforce pool, which becomes the final
          component of the resource name. This value must be a globally unique
          string of 6 to 63 lowercase letters, digits, or hyphens. It must
          start with a letter, and cannot have a trailing hyphen. The prefix
          gcp- is reserved for use by Google, and may not be specified.

          To set the workforce-pool attribute:
          + provide the argument token on the command line with a fully
            specified name;
          + provide the argument --workforce-pool on the command line.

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

        $ gcloud alpha iam workforce-pools providers scim-tenants tokens \
            describe

        $ gcloud beta iam workforce-pools providers scim-tenants tokens \
            describe
```

### gcloud iam workforce-pools providers scim-tenants tokens list

```text
NAME
    gcloud iam workforce-pools providers scim-tenants tokens list - list IAM
        workforce identity pool provider SCIM tenant tokens

SYNOPSIS
    gcloud iam workforce-pools providers scim-tenants tokens list
        (--scim-tenant=SCIM_TENANT : --location=LOCATION
          --provider=PROVIDER --workforce-pool=WORKFORCE_POOL) [--show-deleted]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List all SCIM tokens associated with a specific workforce identity pool
    provider SCIM tenant.

EXAMPLES
    To list all SCIM tokens under tenant my-tenant provider my-provider in pool
    my-pool located in global:

        $ gcloud iam workforce-pools providers scim-tenants tokens list \
            --location=global --workforce-pool=my-pool \
            --provider=my-provider --scim-tenant=my-tenant

    To list deleted SCIM tokens as well:

        $ gcloud iam workforce-pools providers scim-tenants tokens list \
            --location=global --workforce-pool=my-pool \
            --provider=my-provider --scim-tenant=my-tenant --show-deleted

REQUIRED FLAGS
     Workforce pool provider scim tenant resource - The SCIM tenant to list
     tokens for. The arguments in this group can be used to specify the
     attributes of this resource.

     This must be specified.

       --scim-tenant=SCIM_TENANT
          ID of the workforce pool provider scim tenant or fully qualified
          identifier for the workforce pool provider scim tenant.

          To set the scim-tenant attribute:
          + provide the argument --scim-tenant on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --location=LOCATION
          The location for the workforce pool.

          To set the location attribute:
          + provide the argument --scim-tenant on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

       --provider=PROVIDER
          The ID to use for the workforce pool provider, which becomes the
          final component of the resource name. This value must be unique
          within the workforce pool, 4-32 characters in length, and may contain
          the characters [a-z0-9-]. The prefix gcp- is reserved for use by
          Google, and may not be specified.

          To set the provider attribute:
          + provide the argument --scim-tenant on the command line with a
            fully specified name;
          + provide the argument --provider on the command line.

       --workforce-pool=WORKFORCE_POOL
          The ID to use for the workforce pool, which becomes the final
          component of the resource name. This value must be a globally unique
          string of 6 to 63 lowercase letters, digits, or hyphens. It must
          start with a letter, and cannot have a trailing hyphen. The prefix
          gcp- is reserved for use by Google, and may not be specified.

          To set the workforce-pool attribute:
          + provide the argument --scim-tenant on the command line with a
            fully specified name;
          + provide the argument --workforce-pool on the command line.

FLAGS
     --show-deleted
        Include soft-deleted tokens in the results.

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
    This command uses the iam/v1 API. The full documentation for this API can
    be found at: https://cloud.google.com/iam/

NOTES
    These variants are also available:

        $ gcloud alpha iam workforce-pools providers scim-tenants tokens list

        $ gcloud beta iam workforce-pools providers scim-tenants tokens list
```

### gcloud iam workforce-pools providers scim-tenants tokens update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`PROVIDER_ID`, `SCIM_TENANT_ID`, `TOKEN_ID`, `WORKFORCE_POOL_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud iam workforce-pools providers scim-tenants tokens update - update an
        IAM workforce identity pool provider SCIM tenant token

SYNOPSIS
    gcloud iam workforce-pools providers scim-tenants tokens update
        (TOKEN : --location=LOCATION --provider=PROVIDER
          --scim-tenant=SCIM_TENANT --workforce-pool=WORKFORCE_POOL)
        --display-name=DISPLAY_NAME [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update an existing SCIM token associated with a specific workforce identity
    pool provider SCIM tenant.

EXAMPLES
    To update the display name of a SCIM token with ID TOKEN_ID under tenant
    SCIM_TENANT_ID provider PROVIDER_ID in pool WORKFORCE_POOL_ID located in global:

        $ gcloud iam workforce-pools providers scim-tenants tokens update \
            TOKEN_ID --location=global --workforce-pool=WORKFORCE_POOL_ID \
            --provider=PROVIDER_ID --scim-tenant=SCIM_TENANT_ID \
            --display-name="New display name" \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Workforce pool provider scim token resource - The SCIM token to update.
     The arguments in this group can be used to specify the attributes of this
     resource.

     This must be specified.

       TOKEN
          ID of the workforce pool provider scim token or fully qualified
          identifier for the workforce pool provider scim token.

          To set the token attribute:
          + provide the argument token on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location for the workforce pool.

          To set the location attribute:
          + provide the argument token on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --provider=PROVIDER
          The ID to use for the workforce pool provider, which becomes the
          final component of the resource name. This value must be unique
          within the workforce pool, 4-32 characters in length, and may contain
          the characters [a-z0-9-]. The prefix gcp- is reserved for use by
          Google, and may not be specified.

          To set the provider attribute:
          + provide the argument token on the command line with a fully
            specified name;
          + provide the argument --provider on the command line.

       --scim-tenant=SCIM_TENANT
          The ID for the SCIM tenant, which becomes the final component of the
          resource name. This value must be 4-32 characters, alphanumeric
          ([a-z0-9-]), and cannot start with gcp-.

          To set the scim-tenant attribute:
          + provide the argument token on the command line with a fully
            specified name;
          + provide the argument --scim-tenant on the command line.

       --workforce-pool=WORKFORCE_POOL
          The ID to use for the workforce pool, which becomes the final
          component of the resource name. This value must be a globally unique
          string of 6 to 63 lowercase letters, digits, or hyphens. It must
          start with a letter, and cannot have a trailing hyphen. The prefix
          gcp- is reserved for use by Google, and may not be specified.

          To set the workforce-pool attribute:
          + provide the argument token on the command line with a fully
            specified name;
          + provide the argument --workforce-pool on the command line.

REQUIRED FLAGS
     --display-name=DISPLAY_NAME
        Optional, user-specified display name for the SCIM token (max 32
        characters).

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

        $ gcloud alpha iam workforce-pools providers scim-tenants tokens \
            update

        $ gcloud beta iam workforce-pools providers scim-tenants tokens \
            update
```

### gcloud beta iam workforce-pools providers scim-tenants tokens create

```text
NAME
    gcloud beta iam workforce-pools providers scim-tenants tokens create -
        create an IAM workforce identity pool provider SCIM tenant token

SYNOPSIS
    gcloud beta iam workforce-pools providers scim-tenants tokens create
        (TOKEN : --location=LOCATION --provider=PROVIDER
          --scim-tenant=SCIM_TENANT --workforce-pool=WORKFORCE_POOL)
        [--display-name=DISPLAY_NAME] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta iam workforce-pools providers scim-tenants tokens delete

```text
NAME
    gcloud beta iam workforce-pools providers scim-tenants tokens delete -
        delete an IAM workforce identity pool provider SCIM tenant token

SYNOPSIS
    gcloud beta iam workforce-pools providers scim-tenants tokens delete
        (TOKEN : --location=LOCATION --provider=PROVIDER
          --scim-tenant=SCIM_TENANT --workforce-pool=WORKFORCE_POOL)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta iam workforce-pools providers scim-tenants tokens describe

```text
NAME
    gcloud beta iam workforce-pools providers scim-tenants tokens describe -
        describe an IAM workforce identity pool provider SCIM tenant token

SYNOPSIS
    gcloud beta iam workforce-pools providers scim-tenants tokens describe
        (TOKEN : --location=LOCATION --provider=PROVIDER
          --scim-tenant=SCIM_TENANT --workforce-pool=WORKFORCE_POOL)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta iam workforce-pools providers scim-tenants tokens list

```text
NAME
    gcloud beta iam workforce-pools providers scim-tenants tokens list - list
        IAM workforce identity pool provider SCIM tenant tokens

SYNOPSIS
    gcloud beta iam workforce-pools providers scim-tenants tokens list
        (--scim-tenant=SCIM_TENANT : --location=LOCATION
          --provider=PROVIDER --workforce-pool=WORKFORCE_POOL) [--show-deleted]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta iam workforce-pools providers scim-tenants tokens update

```text
NAME
    gcloud beta iam workforce-pools providers scim-tenants tokens update -
        update an IAM workforce identity pool provider SCIM tenant token

SYNOPSIS
    gcloud beta iam workforce-pools providers scim-tenants tokens update
        (TOKEN : --location=LOCATION --provider=PROVIDER
          --scim-tenant=SCIM_TENANT --workforce-pool=WORKFORCE_POOL)
        --display-name=DISPLAY_NAME [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha iam workforce-pools providers scim-tenants tokens create

```text
NAME
    gcloud alpha iam workforce-pools providers scim-tenants tokens create -
        create an IAM workforce identity pool provider SCIM tenant token

SYNOPSIS
    gcloud alpha iam workforce-pools providers scim-tenants tokens create
        (TOKEN : --location=LOCATION --provider=PROVIDER
          --scim-tenant=SCIM_TENANT --workforce-pool=WORKFORCE_POOL)
        [--display-name=DISPLAY_NAME] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha iam workforce-pools providers scim-tenants tokens delete

```text
NAME
    gcloud alpha iam workforce-pools providers scim-tenants tokens delete -
        delete an IAM workforce identity pool provider SCIM tenant token

SYNOPSIS
    gcloud alpha iam workforce-pools providers scim-tenants tokens delete
        (TOKEN : --location=LOCATION --provider=PROVIDER
          --scim-tenant=SCIM_TENANT --workforce-pool=WORKFORCE_POOL)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha iam workforce-pools providers scim-tenants tokens describe

```text
NAME
    gcloud alpha iam workforce-pools providers scim-tenants tokens describe -
        describe an IAM workforce identity pool provider SCIM tenant token

SYNOPSIS
    gcloud alpha iam workforce-pools providers scim-tenants tokens describe
        (TOKEN : --location=LOCATION --provider=PROVIDER
          --scim-tenant=SCIM_TENANT --workforce-pool=WORKFORCE_POOL)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha iam workforce-pools providers scim-tenants tokens list

```text
NAME
    gcloud alpha iam workforce-pools providers scim-tenants tokens list - list
        IAM workforce identity pool provider SCIM tenant tokens

SYNOPSIS
    gcloud alpha iam workforce-pools providers scim-tenants tokens list
        (--scim-tenant=SCIM_TENANT : --location=LOCATION
          --provider=PROVIDER --workforce-pool=WORKFORCE_POOL) [--show-deleted]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha iam workforce-pools providers scim-tenants tokens update

```text
NAME
    gcloud alpha iam workforce-pools providers scim-tenants tokens update -
        update an IAM workforce identity pool provider SCIM tenant token

SYNOPSIS
    gcloud alpha iam workforce-pools providers scim-tenants tokens update
        (TOKEN : --location=LOCATION --provider=PROVIDER
          --scim-tenant=SCIM_TENANT --workforce-pool=WORKFORCE_POOL)
        --display-name=DISPLAY_NAME [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud iam workforce-pools providers scim-tenants tokens create` | `TOKEN` | POSITIONAL ARGUMENTS | ID of the workforce pool provider scim token or fully qualified identifier for the workforce pool provider scim token. |
| `gcloud iam workforce-pools providers scim-tenants tokens create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location for the workforce pool. |
| `gcloud iam workforce-pools providers scim-tenants tokens create` | `--provider=PROVIDER` | POSITIONAL ARGUMENTS | The ID to use for the workforce pool provider, which becomes the final component of the resource name. |
| `gcloud iam workforce-pools providers scim-tenants tokens create` | `--scim-tenant=SCIM_TENANT` | POSITIONAL ARGUMENTS | The ID for the SCIM tenant, which becomes the final component of the resource name. |
| `gcloud iam workforce-pools providers scim-tenants tokens create` | `--workforce-pool=WORKFORCE_POOL` | POSITIONAL ARGUMENTS | The ID to use for the workforce pool, which becomes the final component of the resource name. |
| `gcloud iam workforce-pools providers scim-tenants tokens create` | `--display-name=DISPLAY_NAME` | FLAGS | Optional, user-specified display name for the SCIM token (max 32 characters). |
| `gcloud iam workforce-pools providers scim-tenants tokens delete` | `TOKEN` | POSITIONAL ARGUMENTS | ID of the workforce pool provider scim token or fully qualified identifier for the workforce pool provider scim token. |
| `gcloud iam workforce-pools providers scim-tenants tokens delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location for the workforce pool. |
| `gcloud iam workforce-pools providers scim-tenants tokens delete` | `--provider=PROVIDER` | POSITIONAL ARGUMENTS | The ID to use for the workforce pool provider, which becomes the final component of the resource name. |
| `gcloud iam workforce-pools providers scim-tenants tokens delete` | `--scim-tenant=SCIM_TENANT` | POSITIONAL ARGUMENTS | The ID for the SCIM tenant, which becomes the final component of the resource name. |
| `gcloud iam workforce-pools providers scim-tenants tokens delete` | `--workforce-pool=WORKFORCE_POOL` | POSITIONAL ARGUMENTS | The ID to use for the workforce pool, which becomes the final component of the resource name. |
| `gcloud iam workforce-pools providers scim-tenants tokens describe` | `TOKEN` | POSITIONAL ARGUMENTS | ID of the workforce pool provider scim token or fully qualified identifier for the workforce pool provider scim token. |
| `gcloud iam workforce-pools providers scim-tenants tokens describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location for the workforce pool. |
| `gcloud iam workforce-pools providers scim-tenants tokens describe` | `--provider=PROVIDER` | POSITIONAL ARGUMENTS | The ID to use for the workforce pool provider, which becomes the final component of the resource name. |
| `gcloud iam workforce-pools providers scim-tenants tokens describe` | `--scim-tenant=SCIM_TENANT` | POSITIONAL ARGUMENTS | The ID for the SCIM tenant, which becomes the final component of the resource name. |
| `gcloud iam workforce-pools providers scim-tenants tokens describe` | `--workforce-pool=WORKFORCE_POOL` | POSITIONAL ARGUMENTS | The ID to use for the workforce pool, which becomes the final component of the resource name. |
| `gcloud iam workforce-pools providers scim-tenants tokens list` | `--scim-tenant=SCIM_TENANT` | REQUIRED FLAGS | ID of the workforce pool provider scim tenant or fully qualified identifier for the workforce pool provider scim tenant. |
| `gcloud iam workforce-pools providers scim-tenants tokens list` | `--location=LOCATION` | REQUIRED FLAGS | The location for the workforce pool. |
| `gcloud iam workforce-pools providers scim-tenants tokens list` | `--provider=PROVIDER` | REQUIRED FLAGS | The ID to use for the workforce pool provider, which becomes the final component of the resource name. |
| `gcloud iam workforce-pools providers scim-tenants tokens list` | `--workforce-pool=WORKFORCE_POOL` | REQUIRED FLAGS | The ID to use for the workforce pool, which becomes the final component of the resource name. |
| `gcloud iam workforce-pools providers scim-tenants tokens list` | `--show-deleted` | FLAGS | Include soft-deleted tokens in the results. |
| `gcloud iam workforce-pools providers scim-tenants tokens list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud iam workforce-pools providers scim-tenants tokens list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud iam workforce-pools providers scim-tenants tokens list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud iam workforce-pools providers scim-tenants tokens list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud iam workforce-pools providers scim-tenants tokens update` | `TOKEN` | POSITIONAL ARGUMENTS | ID of the workforce pool provider scim token or fully qualified identifier for the workforce pool provider scim token. |
| `gcloud iam workforce-pools providers scim-tenants tokens update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location for the workforce pool. |
| `gcloud iam workforce-pools providers scim-tenants tokens update` | `--provider=PROVIDER` | POSITIONAL ARGUMENTS | The ID to use for the workforce pool provider, which becomes the final component of the resource name. |
| `gcloud iam workforce-pools providers scim-tenants tokens update` | `--scim-tenant=SCIM_TENANT` | POSITIONAL ARGUMENTS | The ID for the SCIM tenant, which becomes the final component of the resource name. |
| `gcloud iam workforce-pools providers scim-tenants tokens update` | `--workforce-pool=WORKFORCE_POOL` | POSITIONAL ARGUMENTS | The ID to use for the workforce pool, which becomes the final component of the resource name. |
| `gcloud iam workforce-pools providers scim-tenants tokens update` | `--display-name=DISPLAY_NAME` | REQUIRED FLAGS | Optional, user-specified display name for the SCIM token (max 32 characters). |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`PROVIDER_ID`, `SCIM_TENANT_ID`, `TOKEN_ID`, `WORKFORCE_POOL_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/iam/workforce-pools/providers/scim-tenants/tokens (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
