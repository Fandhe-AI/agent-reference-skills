---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/target-instances
---

# gcloud compute target-instances

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute target-instances create

```text
NAME
    gcloud compute target-instances create - create a target instance for
        handling traffic from a forwarding rule

SYNOPSIS
    gcloud compute target-instances create NAME --instance=INSTANCE
        [--description=DESCRIPTION] [--instance-zone=INSTANCE_ZONE]
        [--network=NETWORK] [--zone=ZONE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute target-instances create is used to create a target instance
    for handling traffic from one or more forwarding rules. Target instances
    are ideal for traffic that should be managed by a single source. For more
    information on target instances, see
    https://cloud.google.com/compute/docs/protocol-forwarding/#targetinstances

POSITIONAL ARGUMENTS
     NAME
        Name of the target instance to operate on.

REQUIRED FLAGS
     --instance=INSTANCE
        The name of the virtual machine instance that will handle the traffic.

OPTIONAL FLAGS
     --description=DESCRIPTION
        An optional, textual description of the target instance.

     --instance-zone=INSTANCE_ZONE
        Zone of the instance to operate on. If not specified, it will be set to
        the same as zone. Overrides the default compute/zone property value for
        this command invocation.

     --network=NETWORK
        Network that this target instance applies to. This is only necessary if
        the corresponding instance has multiple network interfaces. If not
        specified, the default network interface will be used.

     --zone=ZONE
        Zone of the target instance to operate on. If not specified and the
        compute/zone property isn't set, you might be prompted to select a zone
        (interactive mode only).

        To avoid prompting when this flag is omitted, you can set the
        compute/zone property:

            $ gcloud config set compute/zone ZONE

        A list of zones can be fetched by running:

            $ gcloud compute zones list

        To unset the property, run:

            $ gcloud config unset compute/zone

        Alternatively, the zone can be stored in the environment variable
        CLOUDSDK_COMPUTE_ZONE.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute target-instances create

        $ gcloud beta compute target-instances create
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud compute target-instances create NAME_ID \
    --instance=INSTANCE
```

### gcloud compute target-instances delete

```text
NAME
    gcloud compute target-instances delete - delete target instances

SYNOPSIS
    gcloud compute target-instances delete NAME [NAME ...] [--zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute target-instances delete deletes one or more Compute Engine
    target instances. Target instances can be deleted only if they are not
    being used by any other resources like forwarding rules.

POSITIONAL ARGUMENTS
     NAME [NAME ...]
        Names of the target instances to delete.

FLAGS
     --zone=ZONE
        Zone of the target instances to delete. If not specified and the
        compute/zone property isn't set, you might be prompted to select a zone
        (interactive mode only).

        To avoid prompting when this flag is omitted, you can set the
        compute/zone property:

            $ gcloud config set compute/zone ZONE

        A list of zones can be fetched by running:

            $ gcloud compute zones list

        To unset the property, run:

            $ gcloud config unset compute/zone

        Alternatively, the zone can be stored in the environment variable
        CLOUDSDK_COMPUTE_ZONE.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute target-instances delete

        $ gcloud beta compute target-instances delete
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud compute target-instances delete NAME_ID
```

### gcloud compute target-instances describe

```text
NAME
    gcloud compute target-instances describe - describe a target instance

SYNOPSIS
    gcloud compute target-instances describe NAME [--zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute target-instances describe displays all data associated with
    a Compute Engine target instance in a project.

POSITIONAL ARGUMENTS
     NAME
        Name of the target instance to describe.

FLAGS
     --zone=ZONE
        Zone of the target instance to describe. If not specified and the
        compute/zone property isn't set, you might be prompted to select a zone
        (interactive mode only).

        To avoid prompting when this flag is omitted, you can set the
        compute/zone property:

            $ gcloud config set compute/zone ZONE

        A list of zones can be fetched by running:

            $ gcloud compute zones list

        To unset the property, run:

            $ gcloud config unset compute/zone

        Alternatively, the zone can be stored in the environment variable
        CLOUDSDK_COMPUTE_ZONE.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute target-instances describe

        $ gcloud beta compute target-instances describe
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders.

```bash
gcloud compute target-instances describe NAME_ID
```

### gcloud compute target-instances list

```text
NAME
    gcloud compute target-instances list - list Google Compute Engine target
        instances

SYNOPSIS
    gcloud compute target-instances list [NAME ...]
        [--regexp=REGEXP, -r REGEXP] [--zones=ZONE,[ZONE,...]]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute target-instances list displays all Google Compute Engine
    target instances in a project.

    By default, target instances from all zones are listed. The results can be
    narrowed down using a filter: --filter="zone:( ZONE ... )".

EXAMPLES
    To list all target instances in a project in table form, run:

        $ gcloud compute target-instances list

    To list the URIs of all target instances in a project, run:

        $ gcloud compute target-instances list --uri

    To list all target instances in the us-central1-b and europe-west1-d zones,
    run:

        $ gcloud compute target-instances list \
            --filter="zone:( us-central1-b europe-west1-d )"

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

     --zones=ZONE,[ZONE,...]
        If provided, only resources from the given zones are queried.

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

        $ gcloud alpha compute target-instances list

        $ gcloud beta compute target-instances list
```

### gcloud compute target-instances update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute target-instances update - update a Compute Engine target
        instance

SYNOPSIS
    gcloud compute target-instances update NAME
        [--security-policy=SECURITY_POLICY]
        [--security-policy-region=SECURITY_POLICY_REGION] [--zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute target-instances update updates a Compute Engine target
    instance.

EXAMPLES
    To update the security policy run this:

        $ gcloud compute target-instances update TARGET_INSTANCE \
            --security-policy='my-policy' \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the target instance to update.

FLAGS
     --security-policy=SECURITY_POLICY
        Name or URI of the Google Cloud Armor security policy to attach to this
        target instance. To remove the currently attached policy from this
        target instance, set the value to an empty string ("").

     --security-policy-region=SECURITY_POLICY_REGION
        Google Cloud region of the security policy to be operated on, specified
        as a standard region name (for example, us-central1). Overrides the
        default compute/region property value for this command invocation.

     --zone=ZONE
        Zone of the target instance to update. If not specified and the
        compute/zone property isn't set, you might be prompted to select a zone
        (interactive mode only).

        To avoid prompting when this flag is omitted, you can set the
        compute/zone property:

            $ gcloud config set compute/zone ZONE

        A list of zones can be fetched by running:

            $ gcloud compute zones list

        To unset the property, run:

            $ gcloud config unset compute/zone

        Alternatively, the zone can be stored in the environment variable
        CLOUDSDK_COMPUTE_ZONE.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute target-instances update

        $ gcloud beta compute target-instances update
```

### gcloud beta compute target-instances create

```text
NAME
    gcloud beta compute target-instances create - create a target instance for
        handling traffic from a forwarding rule

SYNOPSIS
    gcloud beta compute target-instances create NAME --instance=INSTANCE
        [--description=DESCRIPTION] [--instance-zone=INSTANCE_ZONE]
        [--network=NETWORK] [--zone=ZONE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute target-instances delete

```text
NAME
    gcloud beta compute target-instances delete - delete target instances

SYNOPSIS
    gcloud beta compute target-instances delete NAME [NAME ...] [--zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute target-instances describe

```text
NAME
    gcloud beta compute target-instances describe - describe a target instance

SYNOPSIS
    gcloud beta compute target-instances describe NAME [--zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute target-instances list

```text
NAME
    gcloud beta compute target-instances list - list Google Compute Engine
        target instances

SYNOPSIS
    gcloud beta compute target-instances list [NAME ...]
        [--regexp=REGEXP, -r REGEXP] [--zones=ZONE,[ZONE,...]]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute target-instances update

```text
NAME
    gcloud beta compute target-instances update - update a Compute Engine
        target instance

SYNOPSIS
    gcloud beta compute target-instances update NAME
        [--security-policy=SECURITY_POLICY]
        [--security-policy-region=SECURITY_POLICY_REGION] [--zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute target-instances config export

Adapted (not in the official docs): in this help text, the `export` example names the target project with the `PROJECT_ID` placeholder, and adds `--zone=ZONE`, which the SYNOPSIS requires; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha compute target-instances config export - export the
        configuration for a Compute Engine target instance

SYNOPSIS
    gcloud alpha compute target-instances config export
        ([TARGET_INSTANCE : --zone=ZONE] --all) [--path=PATH; default="-"]
        [--resource-format=RESOURCE_FORMAT] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To export the configuration for a target instance, run:

        $ gcloud alpha compute target-instances config export \
            my-target-instance \
            --project=PROJECT_ID \
            --zone=ZONE

    To export the configuration for a target instance to a file, run:

        $ gcloud alpha compute target-instances config export \
            my-target-instance --path=/path/to/dir/ \
            --project=PROJECT_ID \
            --zone=ZONE

    To export the configuration for a target instance in Terraform HCL format,
    run:

        $ gcloud alpha compute target-instances config export \
            my-target-instance --resource-format=terraform \
            --project=PROJECT_ID \
            --zone=ZONE

    To export the configurations for all target instances within a project,
    run:

        $ gcloud alpha compute target-instances config export --all \
            --project=PROJECT_ID
```

### gcloud alpha compute target-instances create

```text
NAME
    gcloud alpha compute target-instances create - create a target instance for
        handling traffic from a forwarding rule

SYNOPSIS
    gcloud alpha compute target-instances create NAME --instance=INSTANCE
        [--description=DESCRIPTION] [--instance-zone=INSTANCE_ZONE]
        [--network=NETWORK] [--zone=ZONE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute target-instances delete

```text
NAME
    gcloud alpha compute target-instances delete - delete target instances

SYNOPSIS
    gcloud alpha compute target-instances delete NAME [NAME ...] [--zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute target-instances describe

```text
NAME
    gcloud alpha compute target-instances describe - describe a target instance

SYNOPSIS
    gcloud alpha compute target-instances describe NAME [--zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute target-instances list

```text
NAME
    gcloud alpha compute target-instances list - list Google Compute Engine
        target instances

SYNOPSIS
    gcloud alpha compute target-instances list [NAME ...]
        [--regexp=REGEXP, -r REGEXP] [--zones=ZONE,[ZONE,...]]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute target-instances test-iam-permissions

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha compute target-instances test-iam-permissions - test IAM
        permissions for a Compute Engine target instance

SYNOPSIS
    gcloud alpha compute target-instances test-iam-permissions
        (TARGET_INSTANCE : --zone=ZONE) --permissions=[PERMISSIONS,...]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To test if the caller has 'compute.targetInstances.get' permission on a
    target instance my-instance, run:

        $ gcloud alpha compute target-instances test-iam-permissions \
            my-instance --zone=ZONE \
            --permissions=compute.targetInstances.get \
            --project=PROJECT_ID
```

### gcloud alpha compute target-instances update

```text
NAME
    gcloud alpha compute target-instances update - update a Compute Engine
        target instance

SYNOPSIS
    gcloud alpha compute target-instances update NAME
        [--security-policy=SECURITY_POLICY]
        [--security-policy-region=SECURITY_POLICY_REGION] [--zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute target-instances create` | `NAME` | POSITIONAL ARGUMENTS | Name of the target instance to operate on. |
| `gcloud compute target-instances create` | `--instance=INSTANCE` | REQUIRED FLAGS | The name of the virtual machine instance that will handle the traffic. |
| `gcloud compute target-instances create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | An optional, textual description of the target instance. |
| `gcloud compute target-instances create` | `--instance-zone=INSTANCE_ZONE` | OPTIONAL FLAGS | Zone of the instance to operate on. |
| `gcloud compute target-instances create` | `--network=NETWORK` | OPTIONAL FLAGS | Network that this target instance applies to. |
| `gcloud compute target-instances create` | `--zone=ZONE` | OPTIONAL FLAGS | Zone of the target instance to operate on. |
| `gcloud compute target-instances delete` | `NAME [NAME ...]` | POSITIONAL ARGUMENTS | Names of the target instances to delete. |
| `gcloud compute target-instances delete` | `--zone=ZONE` | FLAGS | Zone of the target instances to delete. |
| `gcloud compute target-instances describe` | `NAME` | POSITIONAL ARGUMENTS | Name of the target instance to describe. |
| `gcloud compute target-instances describe` | `--zone=ZONE` | FLAGS | Zone of the target instance to describe. |
| `gcloud compute target-instances list` | `[NAME ...]` | POSITIONAL ARGUMENTS | (DEPRECATED) If provided, show details for the specified names and/or URIs of resources. |
| `gcloud compute target-instances list` | `--regexp=REGEXP, -r REGEXP` | FLAGS | (DEPRECATED) Regular expression to filter the names of the results on. |
| `gcloud compute target-instances list` | `--zones=ZONE,[ZONE,...]` | FLAGS | If provided, only resources from the given zones are queried. |
| `gcloud compute target-instances list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud compute target-instances list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud compute target-instances list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud compute target-instances list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud compute target-instances list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud compute target-instances update` | `NAME` | POSITIONAL ARGUMENTS | Name of the target instance to update. |
| `gcloud compute target-instances update` | `--security-policy=SECURITY_POLICY` | FLAGS | Name or URI of the Google Cloud Armor security policy to attach to this target instance. |
| `gcloud compute target-instances update` | `--security-policy-region=SECURITY_POLICY_REGION` | FLAGS | Google Cloud region of the security policy to be operated on, specified as a standard region name (for example, us-central1). |
| `gcloud compute target-instances update` | `--zone=ZONE` | FLAGS | Zone of the target instance to update. |
| `gcloud alpha compute target-instances config export` | `TARGET_INSTANCE` | POSITIONAL ARGUMENTS | ID of the target instance or fully qualified identifier for the target instance. |
| `gcloud alpha compute target-instances config export` | `--zone=ZONE` | POSITIONAL ARGUMENTS | The name of the Google Compute Engine zone. |
| `gcloud alpha compute target-instances config export` | `--all` | POSITIONAL ARGUMENTS | Retrieve all resources within the project. |
| `gcloud alpha compute target-instances config export` | `--path=PATH` | FLAGS | Path of the directory or file to output configuration(s). Default: "-". |
| `gcloud alpha compute target-instances config export` | `--resource-format=RESOURCE_FORMAT` | FLAGS | Format of the configuration to export. |
| `gcloud alpha compute target-instances test-iam-permissions` | `TARGET_INSTANCE` | POSITIONAL ARGUMENTS | ID of the target instance or fully qualified identifier for the target instance. |
| `gcloud alpha compute target-instances test-iam-permissions` | `--zone=ZONE` | POSITIONAL ARGUMENTS | The name of the Google Compute Engine zone. |
| `gcloud alpha compute target-instances test-iam-permissions` | `--permissions=[PERMISSIONS,...]` | REQUIRED FLAGS | The permissions to test. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud compute target-instances create` / `gcloud compute target-instances delete` / `gcloud compute target-instances describe` have no EXAMPLES in any release track on this page; this page adds a minimal example after each help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values); optional arguments are left out. Before running `gcloud compute target-instances create` / `gcloud compute target-instances delete`, which change resources or send a request, check the target with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `export` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Examples that omit the `--zone` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--zone=ZONE`.
- Corrected from the official docs (IAM policy examples): the `test-iam-permissions` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and could show the policy or permissions of a same-named resource in another project; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name).
- Deprecated (quoted from the 596.0.1 help; the migration target is the one the help names): `gcloud compute target-instances list NAME`: "Argument NAME is deprecated. Use --filter="name=( 'NAME' ... )" instead."; `gcloud compute target-instances list --regexp`: "Flag --regexp is deprecated. Use --filter="name~'REGEXP'" instead.".
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/target-instances (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
