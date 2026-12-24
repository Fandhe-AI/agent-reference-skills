---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/zone-vm-extension-policies
---

# gcloud compute zone-vm-extension-policies

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute zone-vm-extension-policies create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute zone-vm-extension-policies create - create a Compute Engine
        zone VM extension policy

SYNOPSIS
    gcloud compute zone-vm-extension-policies create NAME
        --extensions=EXTENSION_NAME,[...] [--config=KEY=VALUE,[KEY=VALUE,...]]
        [--config-from-file=KEY=FILE_PATH,[...]] [--description=DESCRIPTION]
        [--inclusion-labels=INCLUSION_LABELS]
        [--priority=PRIORITY; default=1000]
        [--version=KEY=VALUE,[KEY=VALUE,...]] [--zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a Compute Engine zone VM extension policy.

EXAMPLES
    To create a zone VM extension policy, run:

        $ gcloud compute zone-vm-extension-policies create \
            test-policy-name --description="test policy" \
            --extensions=extension1,extension2 \
            --version=extension1=version1,extension2=version2 \
            --config=extension1="config1",extension2="config2" \
            --inclusion-labels=env=prod \
            --inclusion-labels=env=preprod,workload=load-test \
            --priority=1000 \
            --project=PROJECT_ID

        Available extensions:
          ops-agent
          google-cloud-sap-extension
          google-cloud-workload-extension

POSITIONAL ARGUMENTS
     NAME
        Name of the zone vm extension policy to create.

REQUIRED FLAGS
     --extensions=EXTENSION_NAME,[...]
        One or more extensions to be added to the policy.

OPTIONAL FLAGS
     --config=KEY=VALUE,[KEY=VALUE,...]
        Comma-separated list of KEY=VALUE pairs defining configuration settings
        for VM extensions, where each key is the extension name and each value
        is the configuration string for that extension (for example,
        --config=filestore='filestore config',ops-agent='ops agent config').
        Every extension name specified in --config must also be listed in
        --extensions.

     --config-from-file=KEY=FILE_PATH,[...]
        Comma-separated list of KEY=FILE_PATH pairs mapping VM extension names
        to local file paths containing their configuration settings (for
        example,
        --config-from-file=filestore=./filestore.json,ops-agent=./ops-agent.yaml).
        Every extension name specified in --config-from-file must also be
        listed in --extensions.

        An extension cannot be specified in both --config and
        --config-from-file.

     --description=DESCRIPTION
        An optional text description for the extension policy.

     --inclusion-labels=INCLUSION_LABELS
        A list of inclusion labels to select the target VMs.

        The expected format for a single selector is "key1=value1,key2=value2".
        A VM is selected if it has ALL the inclusion labels.

        When the option is specified multiple times, it assumes a logical OR
        between the selectors.

        For example, if the inclusion labels are ["env=prod,workload=frontend",
        "workload=backend"], the following VMs will be selected:
        * VM1: env=prod, workload=frontend, something=else
        * VM2: env=prod, workload=backend But not:
        * VM3: env=prod

        If not specified, ALL VMs in the zone will be selected.

     --priority=PRIORITY; default=1000
        The priority of the policy. Lower the number, higher the priority. When
        two policies try to apply the same extension to a VM, the policy with
        higher priority takes precedence. If the priorities are the same, the
        policy with the more recent update timestamp takes precedence. If a
        policy is deleted, the extension remains installed on the VM if a
        lower-priority policy still applies.

        Range from 0 to 65535. Default is 1000.

     --version=KEY=VALUE,[KEY=VALUE,...]
        A comma separated key:value list where the key is the extension name
        and the value is the desired version for the given extension. The
        extension name must be one of the extensions specified in the
        --extensions flag. If no version is specified for an extension, the
        latest version will be used and will be upgraded automatically.

        E.g. --version=filestore=123ABC,ops-agent=456DEF

        Raises: ArgumentTypeError: If the extension name is not specified in
        the --extensions flag.

     --zone=ZONE
        Zone of the zone vm extension policy to create. If not specified and
        the compute/zone property isn't set, you might be prompted to select a
        zone (interactive mode only).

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

        $ gcloud alpha compute zone-vm-extension-policies create

        $ gcloud beta compute zone-vm-extension-policies create
```

### gcloud compute zone-vm-extension-policies delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ZONE_VM_EXTENSION_POLICY_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute zone-vm-extension-policies delete - delete a Compute Engine
        zone VM extension policy

SYNOPSIS
    gcloud compute zone-vm-extension-policies delete NAME [--zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a Compute Engine zone VM extension policy.

EXAMPLES
    To delete a zone VM extension policy, run:

        $ gcloud compute zone-vm-extension-policies delete ZONE_VM_EXTENSION_POLICY_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the zone vm extension policy to delete.

FLAGS
     --zone=ZONE
        Zone of the zone vm extension policy to delete. If not specified and
        the compute/zone property isn't set, you might be prompted to select a
        zone (interactive mode only).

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

        $ gcloud alpha compute zone-vm-extension-policies delete

        $ gcloud beta compute zone-vm-extension-policies delete
```

### gcloud compute zone-vm-extension-policies describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ZONE_VM_EXTENSION_POLICY_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute zone-vm-extension-policies describe - describe a Compute
        Engine zone VM extension policy

SYNOPSIS
    gcloud compute zone-vm-extension-policies describe NAME [--zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a Compute Engine zone VM extension policy.

EXAMPLES
    To describe a zone VM extension policy, run:

        $ gcloud compute zone-vm-extension-policies describe ZONE_VM_EXTENSION_POLICY_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the zone vm extension policy to describe.

FLAGS
     --zone=ZONE
        Zone of the zone vm extension policy to describe. If not specified and
        the compute/zone property isn't set, you might be prompted to select a
        zone (interactive mode only).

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

        $ gcloud alpha compute zone-vm-extension-policies describe

        $ gcloud beta compute zone-vm-extension-policies describe
```

### gcloud compute zone-vm-extension-policies list

```text
NAME
    gcloud compute zone-vm-extension-policies list - list Compute Engine zone
        VM extension policies

SYNOPSIS
    gcloud compute zone-vm-extension-policies list --zone=ZONE
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List Compute Engine zone VM extension policies.

EXAMPLES
    To list all zone VM extension policy, run:

        $ gcloud compute zone-vm-extension-policies list --zone=<zone>

REQUIRED FLAGS
     --zone=ZONE
        The zone to list the extension policies from.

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

        $ gcloud alpha compute zone-vm-extension-policies list

        $ gcloud beta compute zone-vm-extension-policies list
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud compute zone-vm-extension-policies list \
    --zone=ZONE
```

### gcloud compute zone-vm-extension-policies update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ZONE_VM_EXTENSION_POLICY_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute zone-vm-extension-policies update - update a Compute Engine
        zone VM extension policy

SYNOPSIS
    gcloud compute zone-vm-extension-policies update NAME
        --extensions=EXTENSION_NAME,[...] [--config=KEY=VALUE,[KEY=VALUE,...]]
        [--config-from-file=KEY=FILE_PATH,[...]] [--description=DESCRIPTION]
        [--inclusion-labels=INCLUSION_LABELS]
        [--priority=PRIORITY; default=1000]
        [--version=KEY=VALUE,[KEY=VALUE,...]] [--zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a Compute Engine zone VM extension policy.

EXAMPLES
    To update a zone VM extension policy, run:

        $ gcloud compute zone-vm-extension-policies update \
            ZONE_VM_EXTENSION_POLICY_ID --description="test policy" \
            --extensions=extension1,extension2 \
            --version=extension1=version1,extension2=version2 \
            --config=extension1="config1",extension2="config2" \
            --inclusion-labels=env=prod \
            --inclusion-labels=env=preprod,workload=load-test \
            --priority=1000 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the zone vm extension policy to update.

REQUIRED FLAGS
     --extensions=EXTENSION_NAME,[...]
        One or more extensions to be added to the policy.

OPTIONAL FLAGS
     --config=KEY=VALUE,[KEY=VALUE,...]
        Comma-separated list of KEY=VALUE pairs defining configuration settings
        for VM extensions, where each key is the extension name and each value
        is the configuration string for that extension (for example,
        --config=filestore='filestore config',ops-agent='ops agent config').
        Every extension name specified in --config must also be listed in
        --extensions.

     --config-from-file=KEY=FILE_PATH,[...]
        Comma-separated list of KEY=FILE_PATH pairs mapping VM extension names
        to local file paths containing their configuration settings (for
        example,
        --config-from-file=filestore=./filestore.json,ops-agent=./ops-agent.yaml).
        Every extension name specified in --config-from-file must also be
        listed in --extensions.

        An extension cannot be specified in both --config and
        --config-from-file.

     --description=DESCRIPTION
        An optional text description for the extension policy.

     --inclusion-labels=INCLUSION_LABELS
        A list of inclusion labels to select the target VMs.

        The expected format for a single selector is "key1=value1,key2=value2".
        A VM is selected if it has ALL the inclusion labels.

        When the option is specified multiple times, it assumes a logical OR
        between the selectors.

        For example, if the inclusion labels are ["env=prod,workload=frontend",
        "workload=backend"], the following VMs will be selected:
        * VM1: env=prod, workload=frontend, something=else
        * VM2: env=prod, workload=backend But not:
        * VM3: env=prod

        If not specified, ALL VMs in the zone will be selected.

     --priority=PRIORITY; default=1000
        The priority of the policy. Lower the number, higher the priority. When
        two policies try to apply the same extension to a VM, the policy with
        higher priority takes precedence. If the priorities are the same, the
        policy with the more recent update timestamp takes precedence. If a
        policy is deleted, the extension remains installed on the VM if a
        lower-priority policy still applies.

        Range from 0 to 65535. Default is 1000.

     --version=KEY=VALUE,[KEY=VALUE,...]
        A comma separated key:value list where the key is the extension name
        and the value is the desired version for the given extension. The
        extension name must be one of the extensions specified in the
        --extensions flag. If no version is specified for an extension, the
        latest version will be used and will be upgraded automatically.

        E.g. --version=filestore=123ABC,ops-agent=456DEF

        Raises: ArgumentTypeError: If the extension name is not specified in
        the --extensions flag.

     --zone=ZONE
        Zone of the zone vm extension policy to update. If not specified and
        the compute/zone property isn't set, you might be prompted to select a
        zone (interactive mode only).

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

        $ gcloud alpha compute zone-vm-extension-policies update

        $ gcloud beta compute zone-vm-extension-policies update
```

### gcloud beta compute zone-vm-extension-policies create

```text
NAME
    gcloud beta compute zone-vm-extension-policies create - create a Compute
        Engine zone VM extension policy

SYNOPSIS
    gcloud beta compute zone-vm-extension-policies create NAME
        --extensions=EXTENSION_NAME,[...] [--config=KEY=VALUE,[KEY=VALUE,...]]
        [--config-from-file=KEY=FILE_PATH,[...]] [--description=DESCRIPTION]
        [--inclusion-labels=INCLUSION_LABELS]
        [--priority=PRIORITY; default=1000]
        [--version=KEY=VALUE,[KEY=VALUE,...]] [--zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute zone-vm-extension-policies delete

```text
NAME
    gcloud beta compute zone-vm-extension-policies delete - delete a Compute
        Engine zone VM extension policy

SYNOPSIS
    gcloud beta compute zone-vm-extension-policies delete NAME [--zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute zone-vm-extension-policies describe

```text
NAME
    gcloud beta compute zone-vm-extension-policies describe - describe a
        Compute Engine zone VM extension policy

SYNOPSIS
    gcloud beta compute zone-vm-extension-policies describe NAME [--zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute zone-vm-extension-policies list

```text
NAME
    gcloud beta compute zone-vm-extension-policies list - list Compute Engine
        zone VM extension policies

SYNOPSIS
    gcloud beta compute zone-vm-extension-policies list --zone=ZONE
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute zone-vm-extension-policies update

```text
NAME
    gcloud beta compute zone-vm-extension-policies update - update a Compute
        Engine zone VM extension policy

SYNOPSIS
    gcloud beta compute zone-vm-extension-policies update NAME
        --extensions=EXTENSION_NAME,[...] [--config=KEY=VALUE,[KEY=VALUE,...]]
        [--config-from-file=KEY=FILE_PATH,[...]] [--description=DESCRIPTION]
        [--inclusion-labels=INCLUSION_LABELS]
        [--priority=PRIORITY; default=1000]
        [--version=KEY=VALUE,[KEY=VALUE,...]] [--zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute zone-vm-extension-policies create

```text
NAME
    gcloud alpha compute zone-vm-extension-policies create - create a Compute
        Engine zone VM extension policy

SYNOPSIS
    gcloud alpha compute zone-vm-extension-policies create NAME
        --extensions=EXTENSION_NAME,[...] [--config=KEY=VALUE,[KEY=VALUE,...]]
        [--config-from-file=KEY=FILE_PATH,[...]] [--description=DESCRIPTION]
        [--inclusion-labels=INCLUSION_LABELS]
        [--priority=PRIORITY; default=1000]
        [--version=KEY=VALUE,[KEY=VALUE,...]] [--zone=ZONE]
        [--folder=FOLDER | --organization=ORGANIZATION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute zone-vm-extension-policies delete

```text
NAME
    gcloud alpha compute zone-vm-extension-policies delete - delete a Compute
        Engine zone VM extension policy

SYNOPSIS
    gcloud alpha compute zone-vm-extension-policies delete NAME [--zone=ZONE]
        [--folder=FOLDER | --organization=ORGANIZATION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute zone-vm-extension-policies describe

```text
NAME
    gcloud alpha compute zone-vm-extension-policies describe - describe a
        Compute Engine zone VM extension policy

SYNOPSIS
    gcloud alpha compute zone-vm-extension-policies describe NAME [--zone=ZONE]
        [--folder=FOLDER | --organization=ORGANIZATION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute zone-vm-extension-policies extensions describe

```text
NAME
    gcloud alpha compute zone-vm-extension-policies extensions describe -
        describe a vm extension for a given zone

SYNOPSIS
    gcloud alpha compute zone-vm-extension-policies extensions describe NAME
        [--zone=ZONE] [--folder=FOLDER | --organization=ORGANIZATION]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe a vm extension for a given zone, run:

        $ gcloud alpha compute zone-vm-extension-policies extensions \
            describe extension-name
```

### gcloud alpha compute zone-vm-extension-policies extensions list

```text
NAME
    gcloud alpha compute zone-vm-extension-policies extensions list - list Vm
        Extensions in a zone

SYNOPSIS
    gcloud alpha compute zone-vm-extension-policies extensions list --zone=ZONE
        [--folder=FOLDER | --organization=ORGANIZATION] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list all Vm Extensions in a zone, run:

        $ gcloud alpha compute zone-vm-extension-policies extensions list \
            --zone=<zone>
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud alpha compute zone-vm-extension-policies extensions list \
    --zone=ZONE
```

### gcloud alpha compute zone-vm-extension-policies list

```text
NAME
    gcloud alpha compute zone-vm-extension-policies list - list Compute Engine
        zone VM extension policies

SYNOPSIS
    gcloud alpha compute zone-vm-extension-policies list --zone=ZONE
        [--folder=FOLDER | --organization=ORGANIZATION] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute zone-vm-extension-policies update

```text
NAME
    gcloud alpha compute zone-vm-extension-policies update - update a Compute
        Engine zone VM extension policy

SYNOPSIS
    gcloud alpha compute zone-vm-extension-policies update NAME
        --extensions=EXTENSION_NAME,[...] [--config=KEY=VALUE,[KEY=VALUE,...]]
        [--config-from-file=KEY=FILE_PATH,[...]] [--description=DESCRIPTION]
        [--inclusion-labels=INCLUSION_LABELS]
        [--priority=PRIORITY; default=1000]
        [--version=KEY=VALUE,[KEY=VALUE,...]] [--zone=ZONE]
        [--folder=FOLDER | --organization=ORGANIZATION] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute zone-vm-extension-policies create` | `NAME` | POSITIONAL ARGUMENTS | Name of the zone vm extension policy to create. |
| `gcloud compute zone-vm-extension-policies create` | `--extensions=EXTENSION_NAME,[...]` | REQUIRED FLAGS | One or more extensions to be added to the policy. |
| `gcloud compute zone-vm-extension-policies create` | `--config=KEY=VALUE,[KEY=VALUE,...]` | OPTIONAL FLAGS | Comma-separated list of KEY=VALUE pairs defining configuration settings for VM extensions, where each key is the extension name and each value is the configuration string for that extension (for example, --config=filestore='filestore config',ops-agent='ops agent config'). |
| `gcloud compute zone-vm-extension-policies create` | `--config-from-file=KEY=FILE_PATH,[...]` | OPTIONAL FLAGS | Comma-separated list of KEY=FILE\_PATH pairs mapping VM extension names to local file paths containing their configuration settings (for example, --config-from-file=filestore=./filestore.json,ops-agent=./ops-agent.yaml). |
| `gcloud compute zone-vm-extension-policies create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | An optional text description for the extension policy. |
| `gcloud compute zone-vm-extension-policies create` | `--inclusion-labels=INCLUSION_LABELS` | OPTIONAL FLAGS | A list of inclusion labels to select the target VMs. |
| `gcloud compute zone-vm-extension-policies create` | `--priority=PRIORITY` | OPTIONAL FLAGS | The priority of the policy. Default: 1000. |
| `gcloud compute zone-vm-extension-policies create` | `--version=KEY=VALUE,[KEY=VALUE,...]` | OPTIONAL FLAGS | A comma separated key:value list where the key is the extension name and the value is the desired version for the given extension. |
| `gcloud compute zone-vm-extension-policies create` | `--zone=ZONE` | OPTIONAL FLAGS | Zone of the zone vm extension policy to create. |
| `gcloud compute zone-vm-extension-policies delete` | `NAME` | POSITIONAL ARGUMENTS | Name of the zone vm extension policy to delete. |
| `gcloud compute zone-vm-extension-policies delete` | `--zone=ZONE` | FLAGS | Zone of the zone vm extension policy to delete. |
| `gcloud compute zone-vm-extension-policies describe` | `NAME` | POSITIONAL ARGUMENTS | Name of the zone vm extension policy to describe. |
| `gcloud compute zone-vm-extension-policies describe` | `--zone=ZONE` | FLAGS | Zone of the zone vm extension policy to describe. |
| `gcloud compute zone-vm-extension-policies list` | `--zone=ZONE` | REQUIRED FLAGS | The zone to list the extension policies from. |
| `gcloud compute zone-vm-extension-policies list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud compute zone-vm-extension-policies list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud compute zone-vm-extension-policies list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud compute zone-vm-extension-policies list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud compute zone-vm-extension-policies list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud compute zone-vm-extension-policies update` | `NAME` | POSITIONAL ARGUMENTS | Name of the zone vm extension policy to update. |
| `gcloud compute zone-vm-extension-policies update` | `--extensions=EXTENSION_NAME,[...]` | REQUIRED FLAGS | One or more extensions to be added to the policy. |
| `gcloud compute zone-vm-extension-policies update` | `--config=KEY=VALUE,[KEY=VALUE,...]` | OPTIONAL FLAGS | Comma-separated list of KEY=VALUE pairs defining configuration settings for VM extensions, where each key is the extension name and each value is the configuration string for that extension (for example, --config=filestore='filestore config',ops-agent='ops agent config'). |
| `gcloud compute zone-vm-extension-policies update` | `--config-from-file=KEY=FILE_PATH,[...]` | OPTIONAL FLAGS | Comma-separated list of KEY=FILE\_PATH pairs mapping VM extension names to local file paths containing their configuration settings (for example, --config-from-file=filestore=./filestore.json,ops-agent=./ops-agent.yaml). |
| `gcloud compute zone-vm-extension-policies update` | `--description=DESCRIPTION` | OPTIONAL FLAGS | An optional text description for the extension policy. |
| `gcloud compute zone-vm-extension-policies update` | `--inclusion-labels=INCLUSION_LABELS` | OPTIONAL FLAGS | A list of inclusion labels to select the target VMs. |
| `gcloud compute zone-vm-extension-policies update` | `--priority=PRIORITY` | OPTIONAL FLAGS | The priority of the policy. Default: 1000. |
| `gcloud compute zone-vm-extension-policies update` | `--version=KEY=VALUE,[KEY=VALUE,...]` | OPTIONAL FLAGS | A comma separated key:value list where the key is the extension name and the value is the desired version for the given extension. |
| `gcloud compute zone-vm-extension-policies update` | `--zone=ZONE` | OPTIONAL FLAGS | Zone of the zone vm extension policy to update. |
| `gcloud alpha compute zone-vm-extension-policies extensions describe` | `NAME` | POSITIONAL ARGUMENTS | Name of the zone vm extension policy to describe. |
| `gcloud alpha compute zone-vm-extension-policies extensions describe` | `--zone=ZONE` | FLAGS | Zone of the zone vm extension policy to describe. |
| `gcloud alpha compute zone-vm-extension-policies extensions describe` | `--folder=FOLDER` | FLAGS | Folder that owns the policy, either as a bare ID, 123456, or as a qualified ID, folders/123456. |
| `gcloud alpha compute zone-vm-extension-policies extensions describe` | `--organization=ORGANIZATION` | FLAGS | Organization that owns the policy, either as a bare ID, 123456, or as a qualified ID, organizations/123456. |
| `gcloud alpha compute zone-vm-extension-policies extensions list` | `--zone=ZONE` | REQUIRED FLAGS | The zone to list the extension policies from. |
| `gcloud alpha compute zone-vm-extension-policies extensions list` | `--folder=FOLDER` | FLAGS | Folder that owns the policy, either as a bare ID, 123456, or as a qualified ID, folders/123456. |
| `gcloud alpha compute zone-vm-extension-policies extensions list` | `--organization=ORGANIZATION` | FLAGS | Organization that owns the policy, either as a bare ID, 123456, or as a qualified ID, organizations/123456. |
| `gcloud alpha compute zone-vm-extension-policies extensions list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha compute zone-vm-extension-policies extensions list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha compute zone-vm-extension-policies extensions list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud alpha compute zone-vm-extension-policies extensions list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud alpha compute zone-vm-extension-policies extensions list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): angle-bracket placeholders such as `<zone>` are shell redirections when pasted into bash; the runnable form writes them as upper-case placeholders (`ZONE`).
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23).
- Existing resources that the `delete` / `describe` / `update` examples name with the fixed name `test-policy-name` are written as the placeholder `ZONE_VM_EXTENSION_POLICY_ID`.
- Note on `update` (not in the help text): the `--extensions` description says "to be added to the policy", but "When you update a policy by using gcloud, the request acts as a complete replacement. Any optional fields you omit revert to their default values instead of retaining existing values from the modified policy." (https://docs.cloud.google.com/compute/docs/vm-extensions/manage-vm-extensions). Pass every setting to keep: without `--inclusion-labels`, the help says that all VMs in the zone are selected.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/zone-vm-extension-policies (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
