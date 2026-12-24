---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/target-ssl-proxies
---

# gcloud compute target-ssl-proxies

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute target-ssl-proxies create

```text
NAME
    gcloud compute target-ssl-proxies create - create a target SSL proxy

SYNOPSIS
    gcloud compute target-ssl-proxies create NAME
        --backend-service=BACKEND_SERVICE
        (--certificate-map=CERTIFICATE_MAP
          --ssl-certificates=SSL_CERTIFICATE,[...]) [--description=DESCRIPTION]
        [--proxy-header=PROXY_HEADER; default="NONE"] [--ssl-policy=SSL_POLICY]
        [--global-ssl-policy | --ssl-policy-region=SSL_POLICY_REGION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute target-ssl-proxies create is used to create target SSL
    proxies. A target SSL proxy is referenced by one or more forwarding rules
    which define which packets the proxy is responsible for routing. The target
    SSL proxy points to a backend service which handle the actual requests. The
    target SSL proxy also points to at most 15 SSL certificates used for
    server-side authentication or one certificate map. The target SSL proxy can
    be associated with at most one SSL policy.

POSITIONAL ARGUMENTS
     NAME
        Name of the target SSL proxy to create.

REQUIRED FLAGS
     --backend-service=BACKEND_SERVICE
        A backend service that will be used for connections to the target SSL
        proxy.

     At least one of these must be specified:

       Certificate map resource - Certificate Manager certificate map to attach
       to the target SSL proxy, specified as a short ID (for example,
       my-cert-map) or a fully qualified resource identifier (for example,
       projects/my-project/locations/global/certificateMaps/my-cert-map). This
       represents a Cloud resource. (NOTE) Some attributes are not given
       arguments in this group but can be set in other ways.

       To set the project attribute:
        + provide the argument --certificate-map on the command line with a
          fully specified name;
        + provide the argument --project on the command line;
        + set the property core/project.

       To set the location attribute:
        + provide the argument --certificate-map on the command line with a
          fully specified name;
        + default value of location is [global].

       --certificate-map=CERTIFICATE_MAP
          ID of the certificate map or fully qualified identifier for the
          certificate map.

          To set the map attribute:
          + provide the argument --certificate-map on the command line.

       --ssl-certificates=SSL_CERTIFICATE,[...]
          References to at most 15 SSL certificate resources that are used for
          server-side authentication. The first SSL certificate in this list is
          considered the primary SSL certificate associated with the load
          balancer. The SSL certificates must exist and cannot be deleted while
          referenced by a target SSL proxy.

OPTIONAL FLAGS
     --description=DESCRIPTION
        An optional, textual description for the target SSL proxy.

     --proxy-header=PROXY_HEADER; default="NONE"
        The type of proxy protocol header to be sent to the backend.
        PROXY_HEADER must be one of:

         NONE
            No proxy header is added.
         PROXY_V1
            Enables PROXY protocol (version 1) for passing client connection
            information.

     --ssl-policy=SSL_POLICY
        Name or URI of an existing SSL policy resource (for example,
        my-ssl-policy) that defines the server-side support for SSL features
        and affects the connections between clients and load balancers that are
        using the SSL proxy. The SSL policy must already exist and cannot be
        deleted while referenced by a target SSL proxy.

     At most one of these can be specified:

       --global-ssl-policy
          If set, the SSL policy specified by --ssl-policy is a global resource
          rather than a regional one.

       --ssl-policy-region=SSL_POLICY_REGION
          Google Cloud region of the regional SSL policy to operate on (for
          example, us-central1). Overrides the default compute/region property
          value for this command invocation.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute target-ssl-proxies create

        $ gcloud beta compute target-ssl-proxies create
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders; for each group of which at least one is required it uses the first flag (`--certificate-map=CERTIFICATE_MAP`); check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud compute target-ssl-proxies create NAME_ID \
    --backend-service=BACKEND_SERVICE \
    --certificate-map=CERTIFICATE_MAP
```

### gcloud compute target-ssl-proxies delete

```text
NAME
    gcloud compute target-ssl-proxies delete - delete target SSL proxies

SYNOPSIS
    gcloud compute target-ssl-proxies delete NAME [NAME ...]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute target-ssl-proxies delete deletes one or more target SSL
    proxies.

POSITIONAL ARGUMENTS
     NAME [NAME ...]
        Names of the target SSL proxies to delete.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute target-ssl-proxies delete

        $ gcloud beta compute target-ssl-proxies delete
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud compute target-ssl-proxies delete NAME_ID
```

### gcloud compute target-ssl-proxies describe

```text
NAME
    gcloud compute target-ssl-proxies describe - display detailed information
        about a target SSL proxy

SYNOPSIS
    gcloud compute target-ssl-proxies describe NAME [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute target-ssl-proxies describe displays all data associated
    with a target SSL proxy in a project.

POSITIONAL ARGUMENTS
     NAME
        Name of the target SSL proxy to describe.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute target-ssl-proxies describe

        $ gcloud beta compute target-ssl-proxies describe
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders.

```bash
gcloud compute target-ssl-proxies describe NAME_ID
```

### gcloud compute target-ssl-proxies list

```text
NAME
    gcloud compute target-ssl-proxies list - list Google Compute Engine target
        SSL proxies

SYNOPSIS
    gcloud compute target-ssl-proxies list [NAME ...]
        [--regexp=REGEXP, -r REGEXP] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute target-ssl-proxies list displays all Google Compute Engine
    target SSL proxies in a project.

EXAMPLES
    To list all target SSL proxies in a project in table form, run:

        $ gcloud compute target-ssl-proxies list

    To list the URIs of all target SSL proxies in a project, run:

        $ gcloud compute target-ssl-proxies list --uri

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

        $ gcloud alpha compute target-ssl-proxies list

        $ gcloud beta compute target-ssl-proxies list
```

### gcloud compute target-ssl-proxies test-iam-permissions

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute target-ssl-proxies test-iam-permissions - test IAM
        permissions for a Compute Engine target SSL proxy

SYNOPSIS
    gcloud compute target-ssl-proxies test-iam-permissions TARGET_SSL_PROXY
        --permissions=[PERMISSIONS,...] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Returns permissions that a caller has on the specified target SSL proxy.

EXAMPLES
    To test if the caller has the 'compute.targetSslProxies.get' permission on
    a target SSL proxy my-target-ssl-proxy, run:

        $ gcloud compute target-ssl-proxies test-iam-permissions \
            my-target-ssl-proxy --permissions=compute.targetSslProxies.get \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Target SSL proxy resource - The target SSL proxy for which to test
     permissions. This represents a Cloud resource. (NOTE) Some attributes are
     not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument target_ssl_proxy on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       TARGET_SSL_PROXY
          ID of the target SSL proxy or fully qualified identifier for the
          target SSL proxy.

          To set the target_ssl_proxy attribute:
          + provide the argument target_ssl_proxy on the command line.

REQUIRED FLAGS
     --permissions=[PERMISSIONS,...]
        Permissions to test.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the compute/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/compute/

NOTES
    These variants are also available:

        $ gcloud alpha compute target-ssl-proxies test-iam-permissions

        $ gcloud beta compute target-ssl-proxies test-iam-permissions
```

### gcloud compute target-ssl-proxies update

```text
NAME
    gcloud compute target-ssl-proxies update - update a target SSL proxy

SYNOPSIS
    gcloud compute target-ssl-proxies update NAME
        [--backend-service=BACKEND_SERVICE] [--proxy-header=PROXY_HEADER]
        [--clear-ssl-policy | --ssl-policy=SSL_POLICY --global-ssl-policy
          | --ssl-policy-region=SSL_POLICY_REGION]
        [--ssl-certificates=SSL_CERTIFICATE,[...] | --clear-ssl-certificates
          | --certificate-map=CERTIFICATE_MAP | --clear-certificate-map]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute target-ssl-proxies update is used to replace the SSL
    certificate, backend service, proxy header or SSL policy of existing target
    SSL proxies. A target SSL proxy is referenced by one or more forwarding
    rules which define which packets the proxy is responsible for routing. The
    target SSL proxy in turn points to a backend service which will handle the
    requests. The target SSL proxy also points to at most 15 SSL certificates
    used for server-side authentication or one certificate map. The target SSL
    proxy can be associated with at most one SSL policy.

POSITIONAL ARGUMENTS
     NAME
        Name of the target SSL proxy to update.

FLAGS
     --backend-service=BACKEND_SERVICE
        A backend service that will be used for connections to the target SSL
        proxy.

     --proxy-header=PROXY_HEADER
        The type of proxy protocol header to be sent to the backend.
        PROXY_HEADER must be one of:

         NONE
            No proxy header is added.
         PROXY_V1
            Enables PROXY protocol (version 1) for passing client connection
            information.

     At most one of these can be specified:

       --clear-ssl-policy
          If set, removes any attached SSL policy from the target SSL proxy and
          reverts the proxy to the default Google Cloud SSL policy settings.

       Or at least one of these can be specified:

         --ssl-policy=SSL_POLICY
            Name or URI of an existing SSL policy resource (for example,
            my-ssl-policy) that defines the server-side support for SSL
            features and affects the connections between clients and load
            balancers that are using the SSL proxy. The SSL policy must already
            exist and cannot be deleted while referenced by a target SSL proxy.

         At most one of these can be specified:

           --global-ssl-policy
              If set, the SSL policy specified by --ssl-policy is a global
              resource rather than a regional one.

           --ssl-policy-region=SSL_POLICY_REGION
              Google Cloud region of the regional SSL policy to operate on (for
              example, us-central1). Overrides the default compute/region
              property value for this command invocation.

     At most one of these can be specified:

       --ssl-certificates=SSL_CERTIFICATE,[...]
          References to at most 15 SSL certificate resources that are used for
          server-side authentication. The first SSL certificate in this list is
          considered the primary SSL certificate associated with the load
          balancer. The SSL certificates must exist and cannot be deleted while
          referenced by a target SSL proxy.

       --clear-ssl-certificates
          Remove any attached SSL certificates from the SSL proxy.

       Or at least one of these can be specified:

         Certificate map resource - The certificate map to attach to the target
         SSL proxy. Accepts either the certificate map ID (for example,
         frontend-cert-map) or the full resource URI (for example,
         projects/my-project/locations/global/certificateMaps/frontend-cert-map).
         This represents a Cloud resource. (NOTE) Some attributes are not given
         arguments in this group but can be set in other ways.

         To set the project attribute:
          - provide the argument --certificate-map on the command line with a
            fully specified name;
          - provide the argument --project on the command line;
          - set the property core/project.

         To set the location attribute:
          - provide the argument --certificate-map on the command line with a
            fully specified name;
          - default value of location is [global].

         --certificate-map=CERTIFICATE_MAP
            ID of the certificate map or fully qualified identifier for the
            certificate map.

            To set the map attribute:
            - provide the argument --certificate-map on the command line.

       --clear-certificate-map
          If set, removes any attached Certificate Manager certificate map from
          the target SSL proxy.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute target-ssl-proxies update

        $ gcloud beta compute target-ssl-proxies update
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders; the SYNOPSIS marks every update flag as optional, so add the flag for the field you want to change before running it, since the command needs at least one; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud compute target-ssl-proxies update NAME_ID
```

### gcloud beta compute target-ssl-proxies create

```text
NAME
    gcloud beta compute target-ssl-proxies create - create a target SSL proxy

SYNOPSIS
    gcloud beta compute target-ssl-proxies create NAME
        --backend-service=BACKEND_SERVICE
        (--certificate-map=CERTIFICATE_MAP
          --ssl-certificates=SSL_CERTIFICATE,[...]) [--description=DESCRIPTION]
        [--proxy-header=PROXY_HEADER; default="NONE"] [--ssl-policy=SSL_POLICY]
        [--global-ssl-policy | --ssl-policy-region=SSL_POLICY_REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute target-ssl-proxies delete

```text
NAME
    gcloud beta compute target-ssl-proxies delete - delete target SSL proxies

SYNOPSIS
    gcloud beta compute target-ssl-proxies delete NAME [NAME ...]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute target-ssl-proxies describe

```text
NAME
    gcloud beta compute target-ssl-proxies describe - display detailed
        information about a target SSL proxy

SYNOPSIS
    gcloud beta compute target-ssl-proxies describe NAME [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute target-ssl-proxies list

```text
NAME
    gcloud beta compute target-ssl-proxies list - list Google Compute Engine
        target SSL proxies

SYNOPSIS
    gcloud beta compute target-ssl-proxies list [NAME ...]
        [--regexp=REGEXP, -r REGEXP] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute target-ssl-proxies test-iam-permissions

```text
NAME
    gcloud beta compute target-ssl-proxies test-iam-permissions - test IAM
        permissions for a Compute Engine target SSL proxy

SYNOPSIS
    gcloud beta compute target-ssl-proxies test-iam-permissions
        TARGET_SSL_PROXY --permissions=[PERMISSIONS,...] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute target-ssl-proxies update

```text
NAME
    gcloud beta compute target-ssl-proxies update - update a target SSL proxy

SYNOPSIS
    gcloud beta compute target-ssl-proxies update NAME
        [--backend-service=BACKEND_SERVICE] [--proxy-header=PROXY_HEADER]
        [--clear-ssl-policy | --ssl-policy=SSL_POLICY --global-ssl-policy
          | --ssl-policy-region=SSL_POLICY_REGION]
        [--ssl-certificates=SSL_CERTIFICATE,[...] | --clear-ssl-certificates
          | --certificate-map=CERTIFICATE_MAP | --clear-certificate-map]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute target-ssl-proxies config export

Adapted (not in the official docs): in this help text, the `export` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha compute target-ssl-proxies config export - export the
        configuration for a Compute Engine target ssl proxy

SYNOPSIS
    gcloud alpha compute target-ssl-proxies config export ([TARGET_SSL_PROXY]]
        --all) [--path=PATH; default="-"] [--resource-format=RESOURCE_FORMAT]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To export the configuration for a target ssl proxy, run:

        $ gcloud alpha compute target-ssl-proxies config export \
            my-target-ssl-proxy \
            --project=PROJECT_ID

    To export the configuration for a target ssl proxy to a file, run:

        $ gcloud alpha compute target-ssl-proxies config export \
            my-target-ssl-proxy --path=/path/to/dir/ \
            --project=PROJECT_ID

    To export the configuration for a target ssl proxy in Terraform HCL format,
    run:

        $ gcloud alpha compute target-ssl-proxies config export \
            my-target-ssl-proxy --resource-format=terraform \
            --project=PROJECT_ID

    To export the configurations for all target ssl proxies within a project,
    run:

        $ gcloud alpha compute target-ssl-proxies config export --all \
            --project=PROJECT_ID
```

### gcloud alpha compute target-ssl-proxies create

```text
NAME
    gcloud alpha compute target-ssl-proxies create - create a target SSL proxy

SYNOPSIS
    gcloud alpha compute target-ssl-proxies create NAME
        --backend-service=BACKEND_SERVICE
        (--certificate-map=CERTIFICATE_MAP
          --ssl-certificates=SSL_CERTIFICATE,[...]) [--description=DESCRIPTION]
        [--proxy-header=PROXY_HEADER; default="NONE"] [--ssl-policy=SSL_POLICY]
        [--global-ssl-policy | --ssl-policy-region=SSL_POLICY_REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute target-ssl-proxies delete

```text
NAME
    gcloud alpha compute target-ssl-proxies delete - delete target SSL proxies

SYNOPSIS
    gcloud alpha compute target-ssl-proxies delete NAME [NAME ...]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute target-ssl-proxies describe

```text
NAME
    gcloud alpha compute target-ssl-proxies describe - display detailed
        information about a target SSL proxy

SYNOPSIS
    gcloud alpha compute target-ssl-proxies describe NAME
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute target-ssl-proxies list

```text
NAME
    gcloud alpha compute target-ssl-proxies list - list Google Compute Engine
        target SSL proxies

SYNOPSIS
    gcloud alpha compute target-ssl-proxies list [NAME ...]
        [--regexp=REGEXP, -r REGEXP] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute target-ssl-proxies test-iam-permissions

```text
NAME
    gcloud alpha compute target-ssl-proxies test-iam-permissions - test IAM
        permissions for a Compute Engine target SSL proxy

SYNOPSIS
    gcloud alpha compute target-ssl-proxies test-iam-permissions
        TARGET_SSL_PROXY --permissions=[PERMISSIONS,...] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute target-ssl-proxies update

```text
NAME
    gcloud alpha compute target-ssl-proxies update - update a target SSL proxy

SYNOPSIS
    gcloud alpha compute target-ssl-proxies update NAME
        [--backend-service=BACKEND_SERVICE] [--proxy-header=PROXY_HEADER]
        [--clear-ssl-policy | --ssl-policy=SSL_POLICY --global-ssl-policy
          | --ssl-policy-region=SSL_POLICY_REGION]
        [--ssl-certificates=SSL_CERTIFICATE,[...] | --clear-ssl-certificates
          | --certificate-map=CERTIFICATE_MAP | --clear-certificate-map]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute target-ssl-proxies create` | `NAME` | POSITIONAL ARGUMENTS | Name of the target SSL proxy to create. |
| `gcloud compute target-ssl-proxies create` | `--backend-service=BACKEND_SERVICE` | REQUIRED FLAGS | A backend service that will be used for connections to the target SSL proxy. |
| `gcloud compute target-ssl-proxies create` | `--certificate-map=CERTIFICATE_MAP` | REQUIRED FLAGS | ID of the certificate map or fully qualified identifier for the certificate map. |
| `gcloud compute target-ssl-proxies create` | `--ssl-certificates=SSL_CERTIFICATE,[...]` | REQUIRED FLAGS | References to at most 15 SSL certificate resources that are used for server-side authentication. |
| `gcloud compute target-ssl-proxies create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | An optional, textual description for the target SSL proxy. |
| `gcloud compute target-ssl-proxies create` | `--proxy-header=PROXY_HEADER` | OPTIONAL FLAGS | The type of proxy protocol header to be sent to the backend. Default: "NONE". |
| `gcloud compute target-ssl-proxies create` | `--ssl-policy=SSL_POLICY` | OPTIONAL FLAGS | Name or URI of an existing SSL policy resource (for example, my-ssl-policy) that defines the server-side support for SSL features and affects the connections between clients and load balancers that are using the SSL proxy. |
| `gcloud compute target-ssl-proxies create` | `--global-ssl-policy` | OPTIONAL FLAGS | If set, the SSL policy specified by --ssl-policy is a global resource rather than a regional one. |
| `gcloud compute target-ssl-proxies create` | `--ssl-policy-region=SSL_POLICY_REGION` | OPTIONAL FLAGS | Google Cloud region of the regional SSL policy to operate on (for example, us-central1). |
| `gcloud compute target-ssl-proxies delete` | `NAME [NAME ...]` | POSITIONAL ARGUMENTS | Names of the target SSL proxies to delete. |
| `gcloud compute target-ssl-proxies describe` | `NAME` | POSITIONAL ARGUMENTS | Name of the target SSL proxy to describe. |
| `gcloud compute target-ssl-proxies list` | `[NAME ...]` | POSITIONAL ARGUMENTS | (DEPRECATED) If provided, show details for the specified names and/or URIs of resources. |
| `gcloud compute target-ssl-proxies list` | `--regexp=REGEXP, -r REGEXP` | FLAGS | (DEPRECATED) Regular expression to filter the names of the results on. |
| `gcloud compute target-ssl-proxies list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud compute target-ssl-proxies list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud compute target-ssl-proxies list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud compute target-ssl-proxies list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud compute target-ssl-proxies list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud compute target-ssl-proxies test-iam-permissions` | `TARGET_SSL_PROXY` | POSITIONAL ARGUMENTS | ID of the target SSL proxy or fully qualified identifier for the target SSL proxy. |
| `gcloud compute target-ssl-proxies test-iam-permissions` | `--permissions=[PERMISSIONS,...]` | REQUIRED FLAGS | Permissions to test. |
| `gcloud compute target-ssl-proxies update` | `NAME` | POSITIONAL ARGUMENTS | Name of the target SSL proxy to update. |
| `gcloud compute target-ssl-proxies update` | `--backend-service=BACKEND_SERVICE` | FLAGS | A backend service that will be used for connections to the target SSL proxy. |
| `gcloud compute target-ssl-proxies update` | `--proxy-header=PROXY_HEADER` | FLAGS | The type of proxy protocol header to be sent to the backend. |
| `gcloud compute target-ssl-proxies update` | `--clear-ssl-policy` | FLAGS | If set, removes any attached SSL policy from the target SSL proxy and reverts the proxy to the default Google Cloud SSL policy settings. |
| `gcloud compute target-ssl-proxies update` | `--ssl-policy=SSL_POLICY` | FLAGS | Name or URI of an existing SSL policy resource (for example, my-ssl-policy) that defines the server-side support for SSL features and affects the connections between clients and load balancers that are using the SSL proxy. |
| `gcloud compute target-ssl-proxies update` | `--global-ssl-policy` | FLAGS | If set, the SSL policy specified by --ssl-policy is a global resource rather than a regional one. |
| `gcloud compute target-ssl-proxies update` | `--ssl-policy-region=SSL_POLICY_REGION` | FLAGS | Google Cloud region of the regional SSL policy to operate on (for example, us-central1). |
| `gcloud compute target-ssl-proxies update` | `--ssl-certificates=SSL_CERTIFICATE,[...]` | FLAGS | References to at most 15 SSL certificate resources that are used for server-side authentication. |
| `gcloud compute target-ssl-proxies update` | `--clear-ssl-certificates` | FLAGS | Remove any attached SSL certificates from the SSL proxy. |
| `gcloud compute target-ssl-proxies update` | `--certificate-map=CERTIFICATE_MAP` | FLAGS | ID of the certificate map or fully qualified identifier for the certificate map. |
| `gcloud compute target-ssl-proxies update` | `--clear-certificate-map` | FLAGS | If set, removes any attached Certificate Manager certificate map from the target SSL proxy. |
| `gcloud alpha compute target-ssl-proxies config export` | `TARGET_SSL_PROXY` | POSITIONAL ARGUMENTS | ID of the target SSL proxy or fully qualified identifier for the target SSL proxy. |
| `gcloud alpha compute target-ssl-proxies config export` | `--all` | POSITIONAL ARGUMENTS | Retrieve all resources within the project. |
| `gcloud alpha compute target-ssl-proxies config export` | `--path=PATH` | FLAGS | Path of the directory or file to output configuration(s). Default: "-". |
| `gcloud alpha compute target-ssl-proxies config export` | `--resource-format=RESOURCE_FORMAT` | FLAGS | Format of the configuration to export. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud compute target-ssl-proxies create` / `gcloud compute target-ssl-proxies delete` / `gcloud compute target-ssl-proxies describe` / `gcloud compute target-ssl-proxies update` have no EXAMPLES in any release track on this page; this page adds a minimal example after each help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values); optional arguments are left out. Before running `gcloud compute target-ssl-proxies create` / `gcloud compute target-ssl-proxies delete` / `gcloud compute target-ssl-proxies update`, which change resources or send a request, check the target with the `describe` command of the same group where it exists, with the same project, location and ID as the change. The minimal example of `gcloud compute target-ssl-proxies update` has no update flag, because the SYNOPSIS marks every update flag as optional: add the flag for the field to change (see the update flags on this page) before running it.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `export` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (IAM policy examples): the `test-iam-permissions` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and could show the policy or permissions of a same-named resource in another project; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name).
- Deprecated (quoted from the 596.0.1 help; the migration target is the one the help names): `gcloud compute target-ssl-proxies list NAME`: "Argument NAME is deprecated. Use --filter="name=( 'NAME' ... )" instead."; `gcloud compute target-ssl-proxies list --regexp`: "Flag --regexp is deprecated. Use --filter="name~'REGEXP'" instead.".
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/target-ssl-proxies (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
