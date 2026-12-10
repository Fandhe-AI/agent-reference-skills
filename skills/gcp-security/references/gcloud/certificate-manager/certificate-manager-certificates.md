---
source: https://docs.cloud.google.com/sdk/gcloud/reference/certificate-manager/certificates
---

# gcloud certificate-manager certificates

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud certificate-manager certificates create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder, and adds `--location=LOCATION`, which the SYNOPSIS requires; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud certificate-manager certificates create - create a certificate

SYNOPSIS
    gcloud certificate-manager certificates create
        (CERTIFICATE : --location=LOCATION)
        (--certificate-file=PATH_TO_FILE --private-key-file=PATH_TO_FILE
          | [--domains=[DOMAINS,...]
          : --dns-authorizations=[DNS_AUTHORIZATIONS,...]
          | --issuance-config=ISSUANCE_CONFIG]) [--description=DESCRIPTION]
        [--async] [--labels=[KEY=VALUE,...]] [--scope=SCOPE; default="DEFAULT"]
        [--tags=[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a new certificate.

      o Managed certificates can be created by supplying one or more domain
        names and an (optional) list of DNS authorizations for those domain
        names.
      o Self-managed certificates can be created by uploading a certificate
        and its corresponding private key (both in PEM format).

EXAMPLES
    To create (upload) a self-managed certificate called www-example-com, run:

        $ gcloud certificate-manager certificates create www-example-com \
            --private-key-file=key.pem --certificate-file=cert.pem \
            --project=PROJECT_ID \
            --location=LOCATION

    To create a certificate managed by Certificate Manager called
    api-example-com, run:

        $ gcloud certificate-manager certificates create api-example-com \
            --domains="api.example.com" \
            --project=PROJECT_ID \
            --location=LOCATION

    To create a certificate managed by Certificate Manager called
    api-example-com, using an existing DNS authorization, run:

        $ gcloud certificate-manager certificates create api-example-com \
            --dns-authorizations=api-example-com --domains="api.example.com" \
            --project=PROJECT_ID \
            --location=LOCATION

POSITIONAL ARGUMENTS
     Certificate resource - The certificate to create. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument certificate on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CERTIFICATE
          ID of the certificate or fully qualified identifier for the
          certificate.

          To set the certificate attribute:
          + provide the argument certificate on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The Cloud location for the certificate.

          To set the location attribute:
          + provide the argument certificate on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + default value of location is [global].

REQUIRED FLAGS
     Configuration for creating and uploading certificates to Cloud Certificate
     Manager.

     Exactly one of these must be specified:

       Configuration for uploading self-managed certificates and keys.

       --certificate-file=PATH_TO_FILE
          Certificate data in PEM-encoded form. Use a full or relative path to
          a local file containing the value of certificate_file.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --private-key-file=PATH_TO_FILE
          Private key data in PEM-encoded form. Use a full or relative path to
          a local file containing the value of private_key_file.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       Configuration for creating new managed certificates.

       --domains=[DOMAINS,...]
          Public domain name(s) to create a certificate for.

          + If a DNS authorization is provided for the domain, the
            certificate will be validated against the DNS record you added as
            part of the authorization flow.
          + If no DNS authorization is provided, Certificate Manager will
            attempt to validate the domain against the serving endpoint
            directly.

          You may list multiple, comma-separated domain names to include
          multiple names as Subject Alternative Names on the issued
          certificate.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       At most one of these can be specified:

         --dns-authorizations=[DNS_AUTHORIZATIONS,...]
            Name(s) of the DNS authorizations for each listed domain.

            Note that each domain requires a matching authorization, and any
            domain that fails authorization will prevent issuance and/or
            renewal of the certificate.

            To reference multiple DNS authorizations, provide a list of comma
            separated DNS authorization resource names or URLs. For example:

                $ gcloud certificate-manager certificates create \
                     --dns-authorizations=api-example-com,www-example-com

         --issuance-config=ISSUANCE_CONFIG
            Name of the Certificate Issuance Config to use for issuance.

COMMONLY USED FLAGS
     --description=DESCRIPTION
        Text description of a certificate.

OTHER FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     --scope=SCOPE; default="DEFAULT"
        Scope of the managed certificate. This determines which services the
        certificate can be attached to/associated with. Defaults to DEFAULT.
        SCOPE must be one of:

         all-regions
            Certificates with scope ALL_REGIONS are currently used for
            Cross-region Internal Application Load Balancer only.

         client-auth
            Certificates with scope CLIENT_AUTH are used for client
            authentication.

         default
            Certificates with DEFAULT scope are used for Load Balancing and
            Cloud CDN.

            If unsure, choose this option.

         edge-cache
            Certificates with scope EDGE_CACHE are special-purposed
            certificates, scoped for use with Media Edge services only.

     --tags=[KEY=VALUE,...]
        List of tags KEY=VALUE pairs to bind. Each item must be expressed as
        <tag-key-namespaced-name>=<tag-value-short-name>.

        Example: 123/environment=production,123/costCenter=marketing

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the certificatemanager/v1 API. The full documentation for
    this API can be found at:
    https://docs.cloud.google.com/certificate-manager/docs/overview

NOTES
    These variants are also available:

        $ gcloud alpha certificate-manager certificates create

        $ gcloud beta certificate-manager certificates create
```

### gcloud certificate-manager certificates delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder, and adds `--location=LOCATION`, which the SYNOPSIS requires; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud certificate-manager certificates delete - delete a certificate

SYNOPSIS
    gcloud certificate-manager certificates delete
        (CERTIFICATE : --location=LOCATION) [--async] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a certificate resource.

EXAMPLES
    To delete the certificate with name simple-cert, run:

        $ gcloud certificate-manager certificates delete simple-cert \
            --project=PROJECT_ID \
            --location=LOCATION

POSITIONAL ARGUMENTS
     Certificate resource - The certificate to delete. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument certificate on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CERTIFICATE
          ID of the certificate or fully qualified identifier for the
          certificate.

          To set the certificate attribute:
          + provide the argument certificate on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The Cloud location for the certificate.

          To set the location attribute:
          + provide the argument certificate on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + default value of location is [global].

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

NOTES
    These variants are also available:

        $ gcloud alpha certificate-manager certificates delete

        $ gcloud beta certificate-manager certificates delete
```

### gcloud certificate-manager certificates describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CERTIFICATE_ID`), and adds `--location=LOCATION`, which the SYNOPSIS requires with the short ID, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud certificate-manager certificates describe - describe an existing
        certificate

SYNOPSIS
    gcloud certificate-manager certificates describe
        (CERTIFICATE : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command fetches and prints information about an existing certificate.

EXAMPLES
    To describe a certificate with name CERTIFICATE_ID, run:

        $ gcloud certificate-manager certificates describe CERTIFICATE_ID \
            --project=PROJECT_ID \
            --location=LOCATION

POSITIONAL ARGUMENTS
     Certificate resource - The certificate you want to describe. The arguments
     in this group can be used to specify the attributes of this resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

     To set the project attribute:
      * provide the argument certificate on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CERTIFICATE
          ID of the certificate or fully qualified identifier for the
          certificate.

          To set the certificate attribute:
          + provide the argument certificate on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Certificate Manager location.

          To set the location attribute:
          + provide the argument certificate on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + default value of location is [global].

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the certificatemanager/v1 API. The full documentation for
    this API can be found at:
    https://docs.cloud.google.com/certificate-manager/docs/overview

NOTES
    These variants are also available:

        $ gcloud alpha certificate-manager certificates describe

        $ gcloud beta certificate-manager certificates describe
```

### gcloud certificate-manager certificates list

```text
NAME
    gcloud certificate-manager certificates list - list certificates

SYNOPSIS
    gcloud certificate-manager certificates list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List Certificate Manager certificates in the project.

EXAMPLES
    To list all certificates in the project, run:

        $ gcloud certificate-manager certificates list

FLAGS
     Location resource - The Cloud location to list certificates for. This
     represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * if left empty, will use the wildcard '-' to list all locations with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --location=LOCATION
        ID of the location or fully qualified identifier for the location.

        To set the location attribute:
        * provide the argument --location on the command line;
        * if left empty, will use the wildcard '-' to list all locations.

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

        $ gcloud alpha certificate-manager certificates list

        $ gcloud beta certificate-manager certificates list
```

### gcloud certificate-manager certificates update

Adapted (not in the official docs): in this help text, the `--clear-labels` examples in the flag descriptions add the arguments that the SYNOPSIS requires and the target project (`CERTIFICATE_ID --location=LOCATION --project=PROJECT_ID`); the `update` example names the target project with the `PROJECT_ID` placeholder, and adds `--location=LOCATION`, which the SYNOPSIS requires; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud certificate-manager certificates update - update a certificate

SYNOPSIS
    gcloud certificate-manager certificates update
        (CERTIFICATE : --location=LOCATION) [--description=DESCRIPTION]
        [--certificate-file=PATH_TO_FILE --private-key-file=PATH_TO_FILE]
        [--async] [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command updates existing certificate.

EXAMPLES
    To update a certificate with name simple-cert, run:

        $ gcloud certificate-manager certificates update simple-cert \
            --description="desc" --update-labels="key=value" \
            --certificate-file=cert.pem --private-key-file=key.pem \
            --project=PROJECT_ID \
            --location=LOCATION

POSITIONAL ARGUMENTS
     Certificate resource - The certificate to update. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument certificate on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CERTIFICATE
          ID of the certificate or fully qualified identifier for the
          certificate.

          To set the certificate attribute:
          + provide the argument certificate on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The Cloud location for the certificate.

          To set the location attribute:
          + provide the argument certificate on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + default value of location is [global].

COMMONLY USED FLAGS
     --description=DESCRIPTION
        Text description of a certificate.

     Arguments to configure self-managed certificate data.

     --certificate-file=PATH_TO_FILE
        The certificate data in PEM-encoded form. Use a full or relative path
        to a local file containing the value of certificate_file.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --private-key-file=PATH_TO_FILE
        The private key data in PEM-encoded form. Use a full or relative path
        to a local file containing the value of private_key_file.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

OTHER FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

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

              $ gcloud certificate-manager certificates update CERTIFICATE_ID --location=LOCATION --project=PROJECT_ID --clear-labels

          To remove all existing labels and create two new labels, foo and baz:

              $ gcloud certificate-manager certificates update CERTIFICATE_ID --location=LOCATION --project=PROJECT_ID --clear-labels \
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

        $ gcloud alpha certificate-manager certificates update

        $ gcloud beta certificate-manager certificates update
```

### gcloud beta certificate-manager certificates create

```text
NAME
    gcloud beta certificate-manager certificates create - create a certificate

SYNOPSIS
    gcloud beta certificate-manager certificates create
        (CERTIFICATE : --location=LOCATION)
        (--certificate-file=PATH_TO_FILE --private-key-file=PATH_TO_FILE
          | [--domains=[DOMAINS,...]
          : --dns-authorizations=[DNS_AUTHORIZATIONS,...]
          | --issuance-config=ISSUANCE_CONFIG]) [--description=DESCRIPTION]
        [--async] [--labels=[KEY=VALUE,...]] [--scope=SCOPE; default="DEFAULT"]
        [--tags=[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta certificate-manager certificates delete

```text
NAME
    gcloud beta certificate-manager certificates delete - delete a certificate

SYNOPSIS
    gcloud beta certificate-manager certificates delete
        (CERTIFICATE : --location=LOCATION) [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta certificate-manager certificates describe

```text
NAME
    gcloud beta certificate-manager certificates describe - describe an
        existing certificate

SYNOPSIS
    gcloud beta certificate-manager certificates describe
        (CERTIFICATE : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta certificate-manager certificates list

```text
NAME
    gcloud beta certificate-manager certificates list - list certificates

SYNOPSIS
    gcloud beta certificate-manager certificates list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta certificate-manager certificates update

```text
NAME
    gcloud beta certificate-manager certificates update - update a certificate

SYNOPSIS
    gcloud beta certificate-manager certificates update
        (CERTIFICATE : --location=LOCATION) [--description=DESCRIPTION]
        [--certificate-file=PATH_TO_FILE --private-key-file=PATH_TO_FILE]
        [--async] [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha certificate-manager certificates create

```text
NAME
    gcloud alpha certificate-manager certificates create - create a certificate

SYNOPSIS
    gcloud alpha certificate-manager certificates create
        (CERTIFICATE : --location=LOCATION)
        (--certificate-file=PATH_TO_FILE --private-key-file=PATH_TO_FILE
          | [--domains=[DOMAINS,...]
          : --dns-authorizations=[DNS_AUTHORIZATIONS,...]
          | --issuance-config=ISSUANCE_CONFIG]) [--description=DESCRIPTION]
        [--async] [--labels=[KEY=VALUE,...]] [--scope=SCOPE; default="DEFAULT"]
        [--tags=[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha certificate-manager certificates delete

```text
NAME
    gcloud alpha certificate-manager certificates delete - delete a certificate

SYNOPSIS
    gcloud alpha certificate-manager certificates delete
        (CERTIFICATE : --location=LOCATION) [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha certificate-manager certificates describe

```text
NAME
    gcloud alpha certificate-manager certificates describe - describe an
        existing certificate

SYNOPSIS
    gcloud alpha certificate-manager certificates describe
        (CERTIFICATE : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha certificate-manager certificates list

```text
NAME
    gcloud alpha certificate-manager certificates list - list certificates

SYNOPSIS
    gcloud alpha certificate-manager certificates list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha certificate-manager certificates update

```text
NAME
    gcloud alpha certificate-manager certificates update - update a certificate

SYNOPSIS
    gcloud alpha certificate-manager certificates update
        (CERTIFICATE : --location=LOCATION) [--description=DESCRIPTION]
        [--certificate-file=PATH_TO_FILE --private-key-file=PATH_TO_FILE]
        [--async] [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud certificate-manager certificates create` | `CERTIFICATE` | POSITIONAL ARGUMENTS | ID of the certificate or fully qualified identifier for the certificate. |
| `gcloud certificate-manager certificates create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The Cloud location for the certificate. |
| `gcloud certificate-manager certificates create` | `--certificate-file=PATH_TO_FILE` | REQUIRED FLAGS | Certificate data in PEM-encoded form. |
| `gcloud certificate-manager certificates create` | `--private-key-file=PATH_TO_FILE` | REQUIRED FLAGS | Private key data in PEM-encoded form. |
| `gcloud certificate-manager certificates create` | `--domains=[DOMAINS,...]` | REQUIRED FLAGS | Public domain name(s) to create a certificate for. |
| `gcloud certificate-manager certificates create` | `--dns-authorizations=[DNS_AUTHORIZATIONS,...]` | REQUIRED FLAGS | Name(s) of the DNS authorizations for each listed domain. |
| `gcloud certificate-manager certificates create` | `--issuance-config=ISSUANCE_CONFIG` | REQUIRED FLAGS | Name of the Certificate Issuance Config to use for issuance. |
| `gcloud certificate-manager certificates create` | `--description=DESCRIPTION` | COMMONLY USED FLAGS | Text description of a certificate. |
| `gcloud certificate-manager certificates create` | `--async` | OTHER FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud certificate-manager certificates create` | `--labels=[KEY=VALUE,...]` | OTHER FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud certificate-manager certificates create` | `--scope=SCOPE` | OTHER FLAGS | Scope of the managed certificate. Default: "DEFAULT". |
| `gcloud certificate-manager certificates create` | `--tags=[KEY=VALUE,...]` | OTHER FLAGS | List of tags KEY=VALUE pairs to bind. |
| `gcloud certificate-manager certificates delete` | `CERTIFICATE` | POSITIONAL ARGUMENTS | ID of the certificate or fully qualified identifier for the certificate. |
| `gcloud certificate-manager certificates delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The Cloud location for the certificate. |
| `gcloud certificate-manager certificates delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud certificate-manager certificates describe` | `CERTIFICATE` | POSITIONAL ARGUMENTS | ID of the certificate or fully qualified identifier for the certificate. |
| `gcloud certificate-manager certificates describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Certificate Manager location. |
| `gcloud certificate-manager certificates list` | `--location=LOCATION` | FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud certificate-manager certificates list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud certificate-manager certificates list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud certificate-manager certificates list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud certificate-manager certificates list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud certificate-manager certificates list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud certificate-manager certificates update` | `CERTIFICATE` | POSITIONAL ARGUMENTS | ID of the certificate or fully qualified identifier for the certificate. |
| `gcloud certificate-manager certificates update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The Cloud location for the certificate. |
| `gcloud certificate-manager certificates update` | `--description=DESCRIPTION` | COMMONLY USED FLAGS | Text description of a certificate. |
| `gcloud certificate-manager certificates update` | `--certificate-file=PATH_TO_FILE` | COMMONLY USED FLAGS | The certificate data in PEM-encoded form. |
| `gcloud certificate-manager certificates update` | `--private-key-file=PATH_TO_FILE` | COMMONLY USED FLAGS | The private key data in PEM-encoded form. |
| `gcloud certificate-manager certificates update` | `--async` | OTHER FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud certificate-manager certificates update` | `--update-labels=[KEY=VALUE,...]` | OTHER FLAGS | List of label KEY=VALUE pairs to update. |
| `gcloud certificate-manager certificates update` | `--clear-labels` | OTHER FLAGS | Remove all labels. |
| `gcloud certificate-manager certificates update` | `--remove-labels=[KEY,...]` | OTHER FLAGS | List of label keys to remove. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Examples that omit the `--location` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--location=LOCATION`.
- Corrected from the official docs (labels examples in flag descriptions): the `--clear-labels` examples in the flag descriptions of `gcloud certificate-manager certificates update` (added: `CERTIFICATE_ID --location=LOCATION --project=PROJECT_ID`) give only the command and the labels flags, without the resource and the arguments that the SYNOPSIS requires (they are the common labels help of gcloud); the examples here add them as the SYNOPSIS placeholders, plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property. Replace them with your values.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it. Those that omit the `--location` that the SYNOPSIS requires with the short ID (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--location=LOCATION`.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/certificate-manager/certificates (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
