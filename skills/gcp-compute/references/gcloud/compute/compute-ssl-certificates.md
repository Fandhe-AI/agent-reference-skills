---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/ssl-certificates
---

# gcloud compute ssl-certificates

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute ssl-certificates create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NAME_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute ssl-certificates create - create a Compute Engine SSL
        certificate

SYNOPSIS
    gcloud compute ssl-certificates create NAME
        (--domains=DOMAIN,[DOMAIN,...]
          | --certificate=LOCAL_FILE_PATH --private-key=LOCAL_FILE_PATH)
        [--description=DESCRIPTION] [--global | --region=REGION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute ssl-certificates create creates SSL certificate resources,
    which you can use in a target HTTPS or target SSL proxy. An SSL certificate
    resource consists of a certificate and private key. The private key is
    encrypted before it is stored.

    You can create either a managed or a self-managed SslCertificate resource.
    A managed SslCertificate is provisioned and renewed for you. A self-managed
    certificate is created by passing the certificate obtained from Certificate
    Authority through --certificate and --private-key flags.

EXAMPLES
    To create a self-managed certificate resource 'NAME_ID' from a certificate
    placed under path 'foo/cert' and a private key placed under path 'foo/pk',
    run:

        $ gcloud compute ssl-certificates create NAME_ID \
          --certificate=foo/cert --private-key=foo/pk \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the SSL certificate to create.

REQUIRED FLAGS
     Flags for managed or self-managed certificate.

     Exactly one of these must be specified:

       --domains=DOMAIN,[DOMAIN,...]
          List of domains to create a managed certificate for.

       Or at least one of these can be specified:

         Flags for self-managed certificate

         --certificate=LOCAL_FILE_PATH
            Path to a local certificate file to create a self-managed
            certificate. The certificate must be in PEM format. The certificate
            chain must be no greater than 5 certs long. The chain must include
            at least one intermediate cert.

            This flag argument must be specified if any of the other arguments
            in this group are specified.

         --private-key=LOCAL_FILE_PATH
            Path to a local private key file. The private key must be in PEM
            format and must use RSA or ECDSA encryption.

            This flag argument must be specified if any of the other arguments
            in this group are specified.

OPTIONAL FLAGS
     --description=DESCRIPTION
        An optional, textual description for the SSL certificate.

     At most one of these can be specified:

       --global
          If set, the SSL certificate is global.

       --region=REGION
          Region of the SSL certificate to create. If not specified, you might
          be prompted to select a region (interactive mode only).

          To avoid prompting when this flag is omitted, you can set the
          compute/region property:

              $ gcloud config set compute/region REGION

          A list of regions can be fetched by running:

              $ gcloud compute regions list

          To unset the property, run:

              $ gcloud config unset compute/region

          Alternatively, the region can be stored in the environment variable
          CLOUDSDK_COMPUTE_REGION.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute ssl-certificates create

        $ gcloud beta compute ssl-certificates create
```

### gcloud compute ssl-certificates delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NAME_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute ssl-certificates delete - delete Compute Engine SSL
        certificates

SYNOPSIS
    gcloud compute ssl-certificates delete NAME [NAME ...]
        [--global | --region=REGION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute ssl-certificates delete deletes one or more Compute Engine
    SSL certificate resources. SSL certificates can only be deleted when no
    other resources (for example, target HTTPS proxies) refer to them.

EXAMPLES
    To delete a certificate resource 'NAME_ID', run:

        $ gcloud compute ssl-certificates delete NAME_ID \
            --project=PROJECT_ID

    To delete certificate resources 'NAME_ID_1', 'NAME_ID_2' and 'NAME_ID_3', run:

        $ gcloud compute ssl-certificates delete NAME_ID_1 NAME_ID_2 NAME_ID_3 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME [NAME ...]
        Names of the SSL certificates to delete.

FLAGS
     At most one of these can be specified:

       --global
          If set, the SSL certificates are global.

       --region=REGION
          Region of the SSL certificates to delete. If not specified, you might
          be prompted to select a region (interactive mode only).

          To avoid prompting when this flag is omitted, you can set the
          compute/region property:

              $ gcloud config set compute/region REGION

          A list of regions can be fetched by running:

              $ gcloud compute regions list

          To unset the property, run:

              $ gcloud config unset compute/region

          Alternatively, the region can be stored in the environment variable
          CLOUDSDK_COMPUTE_REGION.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute ssl-certificates delete

        $ gcloud beta compute ssl-certificates delete
```

### gcloud compute ssl-certificates describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NAME_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute ssl-certificates describe - describe a Compute Engine SSL
        certificate

SYNOPSIS
    gcloud compute ssl-certificates describe NAME [--global | --region=REGION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute ssl-certificates describe displays all data (except private
    keys) associated with Compute Engine SSL certificate resources in a
    project.

EXAMPLES
    To display a description of a certificate 'NAME_ID', run:

        $ gcloud compute ssl-certificates describe NAME_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the SSL certificate to describe.

FLAGS
     At most one of these can be specified:

       --global
          (Default) If set, the SSL certificate is global.

       --region=REGION
          Region of the SSL certificate to describe. If not specified, you
          might be prompted to select a region (interactive mode only).

          To avoid prompting when this flag is omitted, you can set the
          compute/region property:

              $ gcloud config set compute/region REGION

          A list of regions can be fetched by running:

              $ gcloud compute regions list

          To unset the property, run:

              $ gcloud config unset compute/region

          Alternatively, the region can be stored in the environment variable
          CLOUDSDK_COMPUTE_REGION.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute ssl-certificates describe

        $ gcloud beta compute ssl-certificates describe
```

### gcloud compute ssl-certificates list

```text
NAME
    gcloud compute ssl-certificates list - list Google Compute Engine SSL
        certificates

SYNOPSIS
    gcloud compute ssl-certificates list [NAME ...]
        [--regexp=REGEXP, -r REGEXP] [--global | --regions=[REGION,...]]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute ssl-certificates list displays all Google Compute Engine SSL
    certificates in a project.

    By default, global SSL certificates and SSL certificates from all regions
    are listed. The results can be narrowed down by providing the --global or
    --regions flag.

EXAMPLES
    To list all SSL certificates in a project in table form, run:

        $ gcloud compute ssl-certificates list

    To list the URIs of all SSL certificates in a project, run:

        $ gcloud compute ssl-certificates list --uri

    To list all global SSL certificates in a project, run:

        $ gcloud compute ssl-certificates list --global

    To list all SSL certificates in the us-central1 and europe-west1 regions,
    given they are regional resources, run:

        $ gcloud compute ssl-certificates list \
            --filter="region:( europe-west1 us-central1 )"

POSITIONAL ARGUMENTS
     [NAME ...]
        (DEPRECATED) If provided, show details for the specified names and/or
        URIs of resources.

        Argument NAME is deprecated. Use --filter="name=( 'NAME' ... )"
        instead.

FLAGS
     --regexp=REGEXP, -r REGEXP
        (DEPRECATED) Regular expression to filter the names of the results on.
        Any names that do not match the entire regular expression will be
        filtered out.

        Flag --regexp is deprecated. Use --filter="name~'REGEXP'" instead.

     At most one of these can be specified:

       --global
          If provided, only global resources are shown.

       --regions=[REGION,...]
          If provided, only regional resources are shown. If arguments are
          provided, only resources from the given regions are shown.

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

        $ gcloud alpha compute ssl-certificates list

        $ gcloud beta compute ssl-certificates list
```

### gcloud beta compute ssl-certificates create

```text
NAME
    gcloud beta compute ssl-certificates create - create a Compute Engine SSL
        certificate

SYNOPSIS
    gcloud beta compute ssl-certificates create NAME
        (--domains=DOMAIN,[DOMAIN,...]
          | --certificate=LOCAL_FILE_PATH --private-key=LOCAL_FILE_PATH)
        [--description=DESCRIPTION] [--global | --region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute ssl-certificates delete

```text
NAME
    gcloud beta compute ssl-certificates delete - delete Compute Engine SSL
        certificates

SYNOPSIS
    gcloud beta compute ssl-certificates delete NAME [NAME ...]
        [--global | --region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute ssl-certificates describe

```text
NAME
    gcloud beta compute ssl-certificates describe - describe a Compute Engine
        SSL certificate

SYNOPSIS
    gcloud beta compute ssl-certificates describe NAME
        [--global | --region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute ssl-certificates list

```text
NAME
    gcloud beta compute ssl-certificates list - list Google Compute Engine SSL
        certificates

SYNOPSIS
    gcloud beta compute ssl-certificates list [NAME ...]
        [--regexp=REGEXP, -r REGEXP] [--global | --regions=[REGION,...]]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute ssl-certificates create

```text
NAME
    gcloud alpha compute ssl-certificates create - create a Compute Engine SSL
        certificate

SYNOPSIS
    gcloud alpha compute ssl-certificates create NAME
        (--domains=DOMAIN,[DOMAIN,...]
          | --certificate=LOCAL_FILE_PATH --private-key=LOCAL_FILE_PATH)
        [--description=DESCRIPTION] [--global | --region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute ssl-certificates delete

```text
NAME
    gcloud alpha compute ssl-certificates delete - delete Compute Engine SSL
        certificates

SYNOPSIS
    gcloud alpha compute ssl-certificates delete NAME [NAME ...]
        [--global | --region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute ssl-certificates describe

```text
NAME
    gcloud alpha compute ssl-certificates describe - describe a Compute Engine
        SSL certificate

SYNOPSIS
    gcloud alpha compute ssl-certificates describe NAME
        [--global | --region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute ssl-certificates list

```text
NAME
    gcloud alpha compute ssl-certificates list - list Google Compute Engine SSL
        certificates

SYNOPSIS
    gcloud alpha compute ssl-certificates list [NAME ...]
        [--regexp=REGEXP, -r REGEXP] [--global | --regions=[REGION,...]]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute ssl-certificates test-iam-permissions

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha compute ssl-certificates test-iam-permissions - test IAM
        permissions for a Compute Engine SSL certificate

SYNOPSIS
    gcloud alpha compute ssl-certificates test-iam-permissions NAME
        --permissions=[PERMISSION,...] [--global | --region=REGION]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To test if the caller has the compute.regionSslCertificates.get permission
    on the regional SSL certificate my-cert in region us-central1, run:

        $ gcloud alpha compute ssl-certificates test-iam-permissions \
            my-cert --region=us-central1 \
            --permissions=compute.regionSslCertificates.get \
            --project=PROJECT_ID

    To test if the caller has the compute.sslCertificates.get permission on the
    global SSL certificate my-cert, run:

        $ gcloud alpha compute ssl-certificates test-iam-permissions \
            my-cert --global --permissions=compute.sslCertificates.get \
            --project=PROJECT_ID
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute ssl-certificates create` | `NAME` | POSITIONAL ARGUMENTS | Name of the SSL certificate to create. |
| `gcloud compute ssl-certificates create` | `--domains=DOMAIN,[DOMAIN,...]` | REQUIRED FLAGS | List of domains to create a managed certificate for. |
| `gcloud compute ssl-certificates create` | `--certificate=LOCAL_FILE_PATH` | REQUIRED FLAGS | Path to a local certificate file to create a self-managed certificate. |
| `gcloud compute ssl-certificates create` | `--private-key=LOCAL_FILE_PATH` | REQUIRED FLAGS | Path to a local private key file. |
| `gcloud compute ssl-certificates create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | An optional, textual description for the SSL certificate. |
| `gcloud compute ssl-certificates create` | `--global` | OPTIONAL FLAGS | If set, the SSL certificate is global. |
| `gcloud compute ssl-certificates create` | `--region=REGION` | OPTIONAL FLAGS | Region of the SSL certificate to create. |
| `gcloud compute ssl-certificates delete` | `NAME [NAME ...]` | POSITIONAL ARGUMENTS | Names of the SSL certificates to delete. |
| `gcloud compute ssl-certificates delete` | `--global` | FLAGS | If set, the SSL certificates are global. |
| `gcloud compute ssl-certificates delete` | `--region=REGION` | FLAGS | Region of the SSL certificates to delete. |
| `gcloud compute ssl-certificates describe` | `NAME` | POSITIONAL ARGUMENTS | Name of the SSL certificate to describe. |
| `gcloud compute ssl-certificates describe` | `--global` | FLAGS | (Default) If set, the SSL certificate is global. |
| `gcloud compute ssl-certificates describe` | `--region=REGION` | FLAGS | Region of the SSL certificate to describe. |
| `gcloud compute ssl-certificates list` | `[NAME ...]` | POSITIONAL ARGUMENTS | (DEPRECATED) If provided, show details for the specified names and/or URIs of resources. |
| `gcloud compute ssl-certificates list` | `--regexp=REGEXP, -r REGEXP` | FLAGS | (DEPRECATED) Regular expression to filter the names of the results on. |
| `gcloud compute ssl-certificates list` | `--global` | FLAGS | If provided, only global resources are shown. |
| `gcloud compute ssl-certificates list` | `--regions=[REGION,...]` | FLAGS | If provided, only regional resources are shown. |
| `gcloud compute ssl-certificates list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud compute ssl-certificates list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud compute ssl-certificates list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud compute ssl-certificates list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud compute ssl-certificates list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud alpha compute ssl-certificates test-iam-permissions` | `NAME` | POSITIONAL ARGUMENTS | Name of the SSL certificate to test-iam-permissions. |
| `gcloud alpha compute ssl-certificates test-iam-permissions` | `--permissions=[PERMISSION,...]` | REQUIRED FLAGS | Permissions to be tested. |
| `gcloud alpha compute ssl-certificates test-iam-permissions` | `--global` | OPTIONAL FLAGS | (Default) If set, the SSL certificate is global. |
| `gcloud alpha compute ssl-certificates test-iam-permissions` | `--region=REGION` | OPTIONAL FLAGS | Region of the SSL certificate to test-iam-permissions. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`NAME_ID`), also in their descriptions.
- Corrected from the official docs (IAM policy examples): the `test-iam-permissions` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and could show the policy or permissions of a same-named resource in another project; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Deprecated (quoted from the 593.0.0 help; the migration target is the one the help names): `gcloud compute ssl-certificates list NAME`: "Argument NAME is deprecated. Use --filter="name=( 'NAME' ... )" instead."; `gcloud compute ssl-certificates list --regexp`: "Flag --regexp is deprecated. Use --filter="name~'REGEXP'" instead.".
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/ssl-certificates (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
