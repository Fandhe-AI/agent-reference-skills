---
source: https://docs.cloud.google.com/sdk/gcloud/reference/container/vmware/admin-clusters
---

# gcloud container vmware admin-clusters

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud container vmware admin-clusters describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ADMIN_CLUSTER_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud container vmware admin-clusters describe - describe an Anthos on
        VMware admin cluster

SYNOPSIS
    gcloud container vmware admin-clusters describe
        (ADMIN_CLUSTER : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe an Anthos on VMware admin cluster.

EXAMPLES
    To describe an admin cluster named ADMIN_CLUSTER_ID managed in location us-west1,
    run:

        $ gcloud container vmware admin-clusters describe ADMIN_CLUSTER_ID \
            --location=us-west1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Admin cluster resource - admin cluster to describe The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument admin_cluster on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ADMIN_CLUSTER
          ID of the admin_cluster or fully qualified identifier for the
          admin_cluster.

          To set the admin_cluster attribute:
          + provide the argument admin_cluster on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Google Cloud location for the admin_cluster.

          To set the location attribute:
          + provide the argument admin_cluster on the command line with a
            fully specified name;
          + provide the argument --location on the command line;
          + set the property container_vmware/location.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha container vmware admin-clusters describe

        $ gcloud beta container vmware admin-clusters describe
```

### gcloud container vmware admin-clusters enroll

Adapted (not in the official docs): in this help text, the `enroll` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ADMIN_CLUSTER_ID`, `MEMBERSHIP_ID`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud container vmware admin-clusters enroll - enroll an Anthos on VMware
        admin cluster

SYNOPSIS
    gcloud container vmware admin-clusters enroll
        (ADMIN_CLUSTER : --location=LOCATION)
        (--admin-cluster-membership=ADMIN_CLUSTER_MEMBERSHIP
          : --admin-cluster-membership-location=ADMIN_CLUSTER_MEMBERSHIP_LOCATION; default="global")
        [--async] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Enroll an Anthos on VMware admin cluster.

EXAMPLES
    To enroll a cluster named ADMIN_CLUSTER_ID managed in location us-west1 with
    admin cluster membership of
    projects/PROJECT_ID/locations/us-west1/memberships/MEMBERSHIP_ID,
    run:

        $ gcloud container vmware admin-clusters enroll ADMIN_CLUSTER_ID \
            --location=us-west1 \
            --admin-cluster-membership=projects/PROJECT_ID/locations/us-west1/memberships/MEMBERSHIP_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Admin cluster resource - admin cluster to enroll The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument admin_cluster on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ADMIN_CLUSTER
          ID of the admin_cluster or fully qualified identifier for the
          admin_cluster.

          To set the admin_cluster attribute:
          + provide the argument admin_cluster on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Google Cloud location for the admin_cluster.

          To set the location attribute:
          + provide the argument admin_cluster on the command line with a
            fully specified name;
          + provide the argument --location on the command line;
          + set the property container_vmware/location.

REQUIRED FLAGS
     Admin cluster membership resource - membership of the admin cluster.
     Membership can be the membership ID or the full resource name. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --admin-cluster-membership on the command line
        with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --admin-cluster-membership=ADMIN_CLUSTER_MEMBERSHIP
          ID of the admin_cluster_membership or fully qualified identifier for
          the admin_cluster_membership.

          To set the admin_cluster_membership attribute:
          + provide the argument --admin-cluster-membership on the command
            line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --admin-cluster-membership-location=ADMIN_CLUSTER_MEMBERSHIP_LOCATION; default="global"
          Google Cloud location for the admin_cluster_membership.

          To set the location attribute:
          + provide the argument --admin-cluster-membership on the command
            line with a fully specified name;
          + provide the argument --admin-cluster-membership-location on the
            command line.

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

NOTES
    These variants are also available:

        $ gcloud alpha container vmware admin-clusters enroll

        $ gcloud beta container vmware admin-clusters enroll
```

### gcloud container vmware admin-clusters list

```text
NAME
    gcloud container vmware admin-clusters list - list Anthos on VMware admin
        clusters

SYNOPSIS
    gcloud container vmware admin-clusters list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List Anthos on VMware admin clusters.

EXAMPLES
    To list all admin clusters managed in location us-west1, run:

        $ gcloud container vmware admin-clusters list --location=us-west1

FLAGS
     Location resource - Google Cloud location to list Anthos on VMware admin
     clusters. This represents a Cloud resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * set the property container_vmware/location with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --location=LOCATION
        ID of the location or fully qualified identifier for the location.

        To set the location attribute:
        * provide the argument --location on the command line;
        * set the property container_vmware/location.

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

        $ gcloud alpha container vmware admin-clusters list

        $ gcloud beta container vmware admin-clusters list
```

### gcloud container vmware admin-clusters unenroll

Adapted (not in the official docs): in this help text, the `unenroll` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ADMIN_CLUSTER_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud container vmware admin-clusters unenroll - unenroll an Anthos on
        VMware admin cluster

SYNOPSIS
    gcloud container vmware admin-clusters unenroll
        (ADMIN_CLUSTER : --location=LOCATION) [--allow-missing] [--async]
        [--ignore-errors] [--validate-only] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Unenroll an Anthos on VMware admin cluster.

EXAMPLES
    To unenroll an admin cluster named ADMIN_CLUSTER_ID managed in location us-west1,
    run:

        $ gcloud container vmware admin-clusters unenroll ADMIN_CLUSTER_ID \
            --location=us-west1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Admin cluster resource - admin cluster to unenroll The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument admin_cluster on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ADMIN_CLUSTER
          ID of the admin_cluster or fully qualified identifier for the
          admin_cluster.

          To set the admin_cluster attribute:
          + provide the argument admin_cluster on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Google Cloud location for the admin_cluster.

          To set the location attribute:
          + provide the argument admin_cluster on the command line with a
            fully specified name;
          + provide the argument --location on the command line;
          + set the property container_vmware/location.

FLAGS
     --allow-missing
        If set, and the VMware Cluster is not found, the request will succeed
        but no action will be taken on the server and return a completed LRO.

     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --ignore-errors
        If set, the unenrollment of a VMware admin cluster resource will
        succeed even if errors occur during deletion.

     --validate-only
        If set, only validate the request, but do not actually perform the
        operation.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha container vmware admin-clusters unenroll

        $ gcloud beta container vmware admin-clusters unenroll
```

### gcloud container vmware admin-clusters update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ADMIN_CLUSTER_ID`), also in its description; the `update` example adds a field to change (`--required-platform-version=REQUIRED_PLATFORM_VERSION`) (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud container vmware admin-clusters update - update an Anthos on VMware
        admin cluster

SYNOPSIS
    gcloud container vmware admin-clusters update
        (ADMIN_CLUSTER : --location=LOCATION) [--async]
        [--required-platform-version=REQUIRED_PLATFORM_VERSION]
        [--version=VERSION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update an Anthos on VMware admin cluster.

EXAMPLES
    To update a cluster named ADMIN_CLUSTER_ID managed in location us-west1, run:

        $ gcloud container vmware admin-clusters update ADMIN_CLUSTER_ID \
            --location=us-west1 \
            --project=PROJECT_ID --required-platform-version=REQUIRED_PLATFORM_VERSION

POSITIONAL ARGUMENTS
     Admin cluster resource - admin cluster to update The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument admin_cluster on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ADMIN_CLUSTER
          ID of the admin_cluster or fully qualified identifier for the
          admin_cluster.

          To set the admin_cluster attribute:
          + provide the argument admin_cluster on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Google Cloud location for the admin_cluster.

          To set the location attribute:
          + provide the argument admin_cluster on the command line with a
            fully specified name;
          + provide the argument --location on the command line;
          + set the property container_vmware/location.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --required-platform-version=REQUIRED_PLATFORM_VERSION
        Platform version required for upgrading an admin cluster or a user
        cluster. If the current platform version is lower than the required
        version, the platform version will be updated to the required version.
        If it is not installed in the platform, download the required version
        bundle.

     --version=VERSION
        Anthos Cluster on VMware version for the cluster resource

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha container vmware admin-clusters update

        $ gcloud beta container vmware admin-clusters update
```

### gcloud beta container vmware admin-clusters describe

```text
NAME
    gcloud beta container vmware admin-clusters describe - describe an Anthos
        on VMware admin cluster

SYNOPSIS
    gcloud beta container vmware admin-clusters describe
        (ADMIN_CLUSTER : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta container vmware admin-clusters enroll

```text
NAME
    gcloud beta container vmware admin-clusters enroll - enroll an Anthos on
        VMware admin cluster

SYNOPSIS
    gcloud beta container vmware admin-clusters enroll
        (ADMIN_CLUSTER : --location=LOCATION)
        (--admin-cluster-membership=ADMIN_CLUSTER_MEMBERSHIP
          : --admin-cluster-membership-location=ADMIN_CLUSTER_MEMBERSHIP_LOCATION; default="global")
        [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta container vmware admin-clusters list

```text
NAME
    gcloud beta container vmware admin-clusters list - list Anthos on VMware
        admin clusters

SYNOPSIS
    gcloud beta container vmware admin-clusters list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta container vmware admin-clusters unenroll

```text
NAME
    gcloud beta container vmware admin-clusters unenroll - unenroll an Anthos
        on VMware admin cluster

SYNOPSIS
    gcloud beta container vmware admin-clusters unenroll
        (ADMIN_CLUSTER : --location=LOCATION) [--allow-missing] [--async]
        [--ignore-errors] [--validate-only] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta container vmware admin-clusters update

```text
NAME
    gcloud beta container vmware admin-clusters update - update an Anthos on
        VMware admin cluster

SYNOPSIS
    gcloud beta container vmware admin-clusters update
        (ADMIN_CLUSTER : --location=LOCATION) [--async]
        [--required-platform-version=REQUIRED_PLATFORM_VERSION]
        [--version=VERSION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container vmware admin-clusters describe

```text
NAME
    gcloud alpha container vmware admin-clusters describe - describe an Anthos
        on VMware admin cluster

SYNOPSIS
    gcloud alpha container vmware admin-clusters describe
        (ADMIN_CLUSTER : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container vmware admin-clusters enroll

```text
NAME
    gcloud alpha container vmware admin-clusters enroll - enroll an Anthos on
        VMware admin cluster

SYNOPSIS
    gcloud alpha container vmware admin-clusters enroll
        (ADMIN_CLUSTER : --location=LOCATION)
        (--admin-cluster-membership=ADMIN_CLUSTER_MEMBERSHIP
          : --admin-cluster-membership-location=ADMIN_CLUSTER_MEMBERSHIP_LOCATION; default="global")
        [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container vmware admin-clusters list

```text
NAME
    gcloud alpha container vmware admin-clusters list - list Anthos on VMware
        admin clusters

SYNOPSIS
    gcloud alpha container vmware admin-clusters list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container vmware admin-clusters unenroll

```text
NAME
    gcloud alpha container vmware admin-clusters unenroll - unenroll an Anthos
        on VMware admin cluster

SYNOPSIS
    gcloud alpha container vmware admin-clusters unenroll
        (ADMIN_CLUSTER : --location=LOCATION) [--allow-missing] [--async]
        [--ignore-errors] [--validate-only] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container vmware admin-clusters update

```text
NAME
    gcloud alpha container vmware admin-clusters update - update an Anthos on
        VMware admin cluster

SYNOPSIS
    gcloud alpha container vmware admin-clusters update
        (ADMIN_CLUSTER : --location=LOCATION) [--async]
        [--required-platform-version=REQUIRED_PLATFORM_VERSION]
        [--version=VERSION] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud container vmware admin-clusters describe` | `ADMIN_CLUSTER` | POSITIONAL ARGUMENTS | ID of the admin\_cluster or fully qualified identifier for the admin\_cluster. |
| `gcloud container vmware admin-clusters describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location for the admin\_cluster. |
| `gcloud container vmware admin-clusters enroll` | `ADMIN_CLUSTER` | POSITIONAL ARGUMENTS | ID of the admin\_cluster or fully qualified identifier for the admin\_cluster. |
| `gcloud container vmware admin-clusters enroll` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location for the admin\_cluster. |
| `gcloud container vmware admin-clusters enroll` | `--admin-cluster-membership=ADMIN_CLUSTER_MEMBERSHIP` | REQUIRED FLAGS | ID of the admin\_cluster\_membership or fully qualified identifier for the admin\_cluster\_membership. |
| `gcloud container vmware admin-clusters enroll` | `--admin-cluster-membership-location=ADMIN_CLUSTER_MEMBERSHIP_LOCATION` | REQUIRED FLAGS | Google Cloud location for the admin\_cluster\_membership. Default: "global". |
| `gcloud container vmware admin-clusters enroll` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud container vmware admin-clusters list` | `--location=LOCATION` | FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud container vmware admin-clusters list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud container vmware admin-clusters list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud container vmware admin-clusters list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud container vmware admin-clusters list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud container vmware admin-clusters list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud container vmware admin-clusters unenroll` | `ADMIN_CLUSTER` | POSITIONAL ARGUMENTS | ID of the admin\_cluster or fully qualified identifier for the admin\_cluster. |
| `gcloud container vmware admin-clusters unenroll` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location for the admin\_cluster. |
| `gcloud container vmware admin-clusters unenroll` | `--allow-missing` | FLAGS | If set, and the VMware Cluster is not found, the request will succeed but no action will be taken on the server and return a completed LRO. |
| `gcloud container vmware admin-clusters unenroll` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud container vmware admin-clusters unenroll` | `--ignore-errors` | FLAGS | If set, the unenrollment of a VMware admin cluster resource will succeed even if errors occur during deletion. |
| `gcloud container vmware admin-clusters unenroll` | `--validate-only` | FLAGS | If set, only validate the request, but do not actually perform the operation. |
| `gcloud container vmware admin-clusters update` | `ADMIN_CLUSTER` | POSITIONAL ARGUMENTS | ID of the admin\_cluster or fully qualified identifier for the admin\_cluster. |
| `gcloud container vmware admin-clusters update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location for the admin\_cluster. |
| `gcloud container vmware admin-clusters update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud container vmware admin-clusters update` | `--required-platform-version=REQUIRED_PLATFORM_VERSION` | FLAGS | Platform version required for upgrading an admin cluster or a user cluster. |
| `gcloud container vmware admin-clusters update` | `--version=VERSION` | FLAGS | Anthos Cluster on VMware version for the cluster resource |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `enroll` / `unenroll` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`ADMIN_CLUSTER_ID`, `MEMBERSHIP_ID`), also in their descriptions.
- Corrected from the official docs (update example): the `gcloud container vmware admin-clusters update` example in `gcloud help` names no field to change (it passes only the resource to change and its location); the example here adds `--required-platform-version=REQUIRED_PLATFORM_VERSION`, the first update flag in the SYNOPSIS that takes a single value, and its description says which field it changes. Use the update flags on this page for other fields.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/container/vmware/admin-clusters (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
