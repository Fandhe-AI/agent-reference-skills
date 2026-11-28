---
source: https://docs.cloud.google.com/sdk/gcloud/reference/colab/runtime-templates
---

# gcloud colab runtime-templates

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud colab runtime-templates add-iam-policy-binding

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`) and name the existing resources with placeholders (`RUNTIME_TEMPLATE_ID`), also in their descriptions; the other email addresses and domains on real email domains use the reserved `example.com` domain; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud colab runtime-templates add-iam-policy-binding - add an IAM policy
        binding to a Colab Enterprise runtime template

SYNOPSIS
    gcloud colab runtime-templates add-iam-policy-binding
        (RUNTIME_TEMPLATE : --region=REGION) --member=PRINCIPAL --role=ROLE
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Add an IAM policy binding to a Colab Enterprise runtime template.

EXAMPLES
    To set someone@example.com to have the roles/aiplatform.notebookRuntimeUser
    role for a runtime template with id RUNTIME_TEMPLATE_ID in region
    us-central1, run:

        $ gcloud colab runtime-templates add-iam-policy-binding \
            RUNTIME_TEMPLATE_ID --region=us-central1 \
            --member=user:someone@example.com \
            --role=roles/aiplatform.notebookRuntimeUser \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Runtime template resource - Unique name of the runtime template to add IAM
     policy binding to. This was optionally provided by setting
     --runtime-template-id in the create runtime-template command, or was
     system-generated if unspecified. The arguments in this group can be used
     to specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument runtime_template on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       RUNTIME_TEMPLATE
          ID of the runtime template or fully qualified identifier for the
          runtime template.

          To set the name attribute:
          + provide the argument runtime_template on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Cloud region for the runtime template.

          To set the region attribute:
          + provide the argument runtime_template on the command line with a
            fully specified name;
          + provide the argument --region on the command line;
          + set the property colab/region.

REQUIRED FLAGS
     --member=PRINCIPAL
        The principal to add the binding for. Should be of the form
        user|group|serviceAccount:email or domain:domain.

        Examples: user:test-user@example.com, group:admins@example.com,
        serviceAccount:SERVICE_ACCOUNT_NAME@PROJECT_ID.iam.gserviceaccount.com, or
        domain:example.com.

        Some resources also accept the following special values:
        * allUsers - Special identifier that represents anyone who is on the
          internet, with or without a Google account.
        * allAuthenticatedUsers - Special identifier that represents anyone
          who is authenticated with a Google account or a service account.

     --role=ROLE
        Role name to assign to the principal. The role name is the complete
        path of a predefined role, such as roles/logging.viewer, or the role ID
        for a custom role, such as
        organizations/{ORGANIZATION_ID}/roles/logging.viewer.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta colab runtime-templates add-iam-policy-binding
```

### gcloud colab runtime-templates create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud colab runtime-templates create - create a runtime template

SYNOPSIS
    gcloud colab runtime-templates create --display-name=DISPLAY_NAME [--async]
        [--region=REGION] [--runtime-template-id=RUNTIME_TEMPLATE_ID]
        [--description=DESCRIPTION --no-enable-euc --enable-secure-boot
          --idle-shutdown-timeout=IDLE_SHUTDOWN_TIMEOUT; default="3h"
          --labels=[KEY=VALUE,...] --network-tags=[TAGS,...]
          --accelerator-count=ACCELERATOR_COUNT
          --accelerator-type=ACCELERATOR_TYPE --machine-type=MACHINE_TYPE;
          default="e2-standard-4" --disk-size-gb=DISK_SIZE_GB;
          default=100 --disk-type=DISK_TYPE [--kms-key=KMS_KEY
          : --kms-keyring=KMS_KEYRING --kms-location=KMS_LOCATION
          --kms-project=KMS_PROJECT] --no-enable-internet-access
          --network=NETWORK [--subnetwork=SUBNETWORK
          : --subnetwork-region=SUBNETWORK_REGION]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a Colab Enterprise runtime template, a VM configuration for your
    notebook runtimes.

EXAMPLES
    To create a runtime template in region 'us-central1' with the display name
    'my-runtime-template', run:

        $ gcloud colab runtime-templates create --region=us-central1 \
            --display-name=my-runtime-template \
            --project=PROJECT_ID

    To create a runtime template for a VM with machine type n1-standard-2 and
    one NVIDIA_TESLA_V100 accelerator, run:

        $ gcloud colab runtime-templates create \
            --machine-type=n1-standard-2 \
            --accelerator-type=NVIDIA_TESLA_V100 --accelerator-count=1 \
            --region=us-central1 --display-name=my-runtime-template \
            --project=PROJECT_ID

    To create a runtime template that disables end user credential access, run:

        $ gcloud colab runtime-templates create --no-enable-euc \
            --region=us-central1 --display-name=my-runtime-template \
            --project=PROJECT_ID

REQUIRED FLAGS
     --display-name=DISPLAY_NAME
        The display name of the runtime template.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     Region resource - Cloud region to create runtime template. Please see
     https://cloud.google.com/colab/docs/locations for a list of supported
     regions. This represents a Cloud resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --region on the command line with a fully
        specified name;
      * set the property colab/region with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --region=REGION
        ID of the region or fully qualified identifier for the region.

        To set the region attribute:
        * provide the argument --region on the command line;
        * set the property colab/region.

     --runtime-template-id=RUNTIME_TEMPLATE_ID
        The id of the runtime template. If not specified, a random id will be
        generated.

     Configuration of the runtime template

     --description=DESCRIPTION
        The description of the runtime template.

     --enable-euc
        Enable end user credential access for the runtime. Enabled by default,
        use --no-enable-euc to disable.

     --enable-secure-boot
        Enables secure boot for the runtime. Disabled by default.

     --idle-shutdown-timeout=IDLE_SHUTDOWN_TIMEOUT; default="3h"
        The duration after which the runtime is automatically shut down. An
        input of 0s disables the idle shutdown feature, and a valid range is
        [10m, 24h]. See '$ gcloud topic datetimes' for details on formatting
        the input duration.

     --labels=[KEY=VALUE,...]
        Add labels to identify and group the runtime template.

     --network-tags=[TAGS,...]
        Applies the given Compute Engine tags to the runtime.

     The machine configuration of the runtime.

     --accelerator-count=ACCELERATOR_COUNT
        The number of accelerators used by the runtime.

     --accelerator-type=ACCELERATOR_TYPE
        The type of hardware accelerator used by the runtime. If specified,
        --accelerator-count must also be specified. ACCELERATOR_TYPE must be
        one of: NVIDIA_TESLA_V100, NVIDIA_TESLA_T4, NVIDIA_TESLA_A100,
        NVIDIA_A100_80GB, NVIDIA_L4.

     --machine-type=MACHINE_TYPE; default="e2-standard-4"
        The Compute Engine machine type selected for the runtime.

     The configuration for the data disk of the runtime.

     --disk-size-gb=DISK_SIZE_GB; default=100
        The disk size of the runtime in GB. If specified, the --disk-type must
        also be specified. The minimum size is 10GB and the maximum is 65536GB.

     --disk-type=DISK_TYPE
        The type of the disk. DISK_TYPE must be one of: PD_STANDARD, PD_SSD,
        PD_BALANCED, PD_EXTREME, HYPERDISK_BALANCED.

     Key resource - The Cloud KMS encryption key (customer-managed encryption
     key) used to protect the runtime. The key must be in the same region as
     the runtime. If not specified, Google-managed encryption keys will be
     used. The arguments in this group can be used to specify the attributes of
     this resource.

     --kms-key=KMS_KEY
        ID of the key or fully qualified identifier for the key.

        To set the kms-key attribute:
        * provide the argument --kms-key on the command line.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --kms-keyring=KMS_KEYRING
        KMS keyring id of the key.

        To set the kms-keyring attribute:
        * provide the argument --kms-key on the command line with a fully
          specified name;
        * provide the argument --kms-keyring on the command line.

     --kms-location=KMS_LOCATION
        Cloud location for the key.

        To set the kms-location attribute:
        * provide the argument --kms-key on the command line with a fully
          specified name;
        * provide the argument --kms-location on the command line.

     --kms-project=KMS_PROJECT
        Cloud project id for the key.

        To set the kms-project attribute:
        * provide the argument --kms-key on the command line with a fully
          specified name;
        * provide the argument --kms-project on the command line.

     The network configuration for the runtime.

     --enable-internet-access
        Enable public internet access for the runtime. Enabled by default, use
        --no-enable-internet-access to disable.

     Network resource - The name of the VPC that this runtime is in. This
     represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --network on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --network=NETWORK
        ID of the network or fully qualified identifier for the network.

        To set the network attribute:
        * provide the argument --network on the command line.

     Subnetwork resource - The name of the subnetwork that this runtime is in.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --subnetwork on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --subnetwork=SUBNETWORK
        ID of the subnetwork or fully qualified identifier for the subnetwork.

        To set the subnetwork attribute:
        * provide the argument --subnetwork on the command line.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --subnetwork-region=SUBNETWORK_REGION
        Google Cloud region of this subnetwork
        https://cloud.google.com/compute/docs/regions-zones/#locations.

        To set the subnetwork-region attribute:
        * provide the argument --subnetwork on the command line with a fully
          specified name;
        * provide the argument --subnetwork-region on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta colab runtime-templates create
```

### gcloud colab runtime-templates delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`RUNTIME_TEMPLATE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud colab runtime-templates delete - delete a runtime template

SYNOPSIS
    gcloud colab runtime-templates delete (RUNTIME_TEMPLATE : --region=REGION)
        [--async] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a Colab Enterprise notebook runtime template.

EXAMPLES
    To delete a runtime template with id 'RUNTIME_TEMPLATE_ID' in region
    'us-central1', run:

        $ gcloud colab runtime-templates delete RUNTIME_TEMPLATE_ID \
            --region=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Runtime template resource - Unique name of the runtime template to delete.
     This was optionally provided by setting --runtime-template-id in the
     create runtime-template command, or was system-generated if unspecified.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument runtime_template on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       RUNTIME_TEMPLATE
          ID of the runtime template or fully qualified identifier for the
          runtime template.

          To set the name attribute:
          + provide the argument runtime_template on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Cloud region for the runtime template.

          To set the region attribute:
          + provide the argument runtime_template on the command line with a
            fully specified name;
          + provide the argument --region on the command line;
          + set the property colab/region.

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
    This variant is also available:

        $ gcloud beta colab runtime-templates delete
```

### gcloud colab runtime-templates describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`RUNTIME_TEMPLATE_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud colab runtime-templates describe - describe a runtime template

SYNOPSIS
    gcloud colab runtime-templates describe
        (RUNTIME_TEMPLATE : --region=REGION) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a Colab Enterprise notebook runtime template.

EXAMPLES
    To describe a runtime template with id 'RUNTIME_TEMPLATE_ID' in region
    'us-central1', run:

        $ gcloud colab runtime-templates describe RUNTIME_TEMPLATE_ID \
            --region=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Runtime template resource - Unique name of the runtime template to
     describe. This was optionally provided by setting --runtime-template-id in
     the create runtime-template command, or was system-generated if
     unspecified. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument runtime_template on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       RUNTIME_TEMPLATE
          ID of the runtime template or fully qualified identifier for the
          runtime template.

          To set the name attribute:
          + provide the argument runtime_template on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Cloud region for the runtime template.

          To set the region attribute:
          + provide the argument runtime_template on the command line with a
            fully specified name;
          + provide the argument --region on the command line;
          + set the property colab/region.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta colab runtime-templates describe
```

### gcloud colab runtime-templates get-iam-policy

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`); the `get-iam-policy` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`RUNTIME_TEMPLATE_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the `get-iam-policy` example passes the region with `--region=us-central1` instead of `--location=us-central1` and leaves out `--member` and `--role`, which are not flags of this command (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud colab runtime-templates get-iam-policy - get IAM policy for a Colab
        Enterprise runtime template

SYNOPSIS
    gcloud colab runtime-templates get-iam-policy
        (RUNTIME_TEMPLATE : --region=REGION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Get the IAM policy for a Colab Enterprise runtime template.

EXAMPLES
    To get the IAM policy for a runtime template with id RUNTIME_TEMPLATE_ID in
    region us-central1, run:

        $ gcloud colab runtime-templates get-iam-policy \
            RUNTIME_TEMPLATE_ID --region=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Runtime template resource - Unique name of the runtime template to get IAM
     policy for. This was optionally provided by setting --runtime-template-id
     in the create runtime-template command, or was system-generated if
     unspecified. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument runtime_template on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       RUNTIME_TEMPLATE
          ID of the runtime template or fully qualified identifier for the
          runtime template.

          To set the name attribute:
          + provide the argument runtime_template on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Cloud region for the runtime template.

          To set the region attribute:
          + provide the argument runtime_template on the command line with a
            fully specified name;
          + provide the argument --region on the command line;
          + set the property colab/region.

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
    This variant is also available:

        $ gcloud beta colab runtime-templates get-iam-policy
```

### gcloud colab runtime-templates list

```text
NAME
    gcloud colab runtime-templates list - list your runtime templates

SYNOPSIS
    gcloud colab runtime-templates list [--region=REGION] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List your project's Colab Enterprise notebook runtime templates in a given
    region.

EXAMPLES
    To list your runtime templates in region 'us-central1', run:

        $ gcloud colab runtime-templates list --region=us-central1

FLAGS
     Region resource - Cloud region for which to list all runtime templates.
     Please see https://cloud.google.com/colab/docs/locations for a list of
     supported regions. This represents a Cloud resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument --region on the command line with a fully
        specified name;
      * set the property colab/region with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --region=REGION
        ID of the region or fully qualified identifier for the region.

        To set the region attribute:
        * provide the argument --region on the command line;
        * set the property colab/region.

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

        $ gcloud beta colab runtime-templates list
```

### gcloud colab runtime-templates remove-iam-policy-binding

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`) and name the existing resources with placeholders (`RUNTIME_TEMPLATE_ID`), also in their descriptions; the other email addresses and domains on real email domains use the reserved `example.com` domain; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud colab runtime-templates remove-iam-policy-binding - remove an IAM
        policy binding from a Colab Enterprise runtime template

SYNOPSIS
    gcloud colab runtime-templates remove-iam-policy-binding
        (RUNTIME_TEMPLATE : --region=REGION) --member=PRINCIPAL --role=ROLE
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Remove an IAM policy binding from a Colab Enterprise runtime template.

EXAMPLES
    To remove an IAM policy binding of roles/aiplatform.notebookRuntimeUser for
    someone@example.com, from the runtime template with id RUNTIME_TEMPLATE_ID
    in region us-central1, run:

        $ gcloud colab runtime-templates remove-iam-policy-binding \
            RUNTIME_TEMPLATE_ID --region=us-central1 \
            --member=user:someone@example.com \
            --role=roles/aiplatform.notebookRuntimeUser \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Runtime template resource - Unique name of the runtime template to remove
     IAM policy from. This was optionally provided by setting
     --runtime-template-id in the create runtime-template command, or was
     system-generated if unspecified. The arguments in this group can be used
     to specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument runtime_template on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       RUNTIME_TEMPLATE
          ID of the runtime template or fully qualified identifier for the
          runtime template.

          To set the name attribute:
          + provide the argument runtime_template on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Cloud region for the runtime template.

          To set the region attribute:
          + provide the argument runtime_template on the command line with a
            fully specified name;
          + provide the argument --region on the command line;
          + set the property colab/region.

REQUIRED FLAGS
     --member=PRINCIPAL
        The principal to remove the binding for. Should be of the form
        user|group|serviceAccount:email or domain:domain.

        Examples: user:test-user@example.com, group:admins@example.com,
        serviceAccount:SERVICE_ACCOUNT_NAME@PROJECT_ID.iam.gserviceaccount.com, or
        domain:example.com.

        Deleted principals have an additional deleted: prefix and a ?uid=UID
        suffix, where UID is a unique identifier for the principal. Example:
        deleted:user:test-user@example.com?uid=123456789012345678901.

        Some resources also accept the following special values:
        * allUsers - Special identifier that represents anyone who is on the
          internet, with or without a Google account.
        * allAuthenticatedUsers - Special identifier that represents anyone
          who is authenticated with a Google account or a service account.

     --role=ROLE
        The role to remove the principal from.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta colab runtime-templates remove-iam-policy-binding
```

### gcloud colab runtime-templates set-iam-policy

Adapted (not in the official docs): in this help text, the `set-iam-policy` example is removed because it replaces the whole IAM policy; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud colab runtime-templates set-iam-policy - set IAM policy for a Colab
        Enterprise runtime template as defined in a JSON or YAML file

SYNOPSIS
    gcloud colab runtime-templates set-iam-policy
        (RUNTIME_TEMPLATE : --region=REGION) POLICY_FILE [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Set the IAM policy for a Colab Enterprise runtime template as defined in a
    JSON or YAML file.

    See https://cloud.google.com/iam/docs/managing-policies for details of the
    policy file format and contents.

POSITIONAL ARGUMENTS
     Runtime template resource - Unique name of the runtime template to set IAM
     policy for. This was optionally provided by setting --runtime-template-id
     in the create runtime-template command, or was system-generated if
     unspecified. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument runtime_template on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       RUNTIME_TEMPLATE
          ID of the runtime template or fully qualified identifier for the
          runtime template.

          To set the name attribute:
          + provide the argument runtime_template on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Cloud region for the runtime template.

          To set the region attribute:
          + provide the argument runtime_template on the command line with a
            fully specified name;
          + provide the argument --region on the command line;
          + set the property colab/region.

     POLICY_FILE
        Path to a local JSON or YAML formatted file containing a valid policy.

        The output of the get-iam-policy command is a valid file, as is any
        JSON or YAML file conforming to the structure of a Policy
        (https://cloud.google.com/iam/reference/rest/v1/Policy).

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta colab runtime-templates set-iam-policy
```

Adapted (not in the official docs): read-only example in place of the removed `set-iam-policy` example; it shows the current IAM policy of the same resource and changes nothing (see Notes).

```bash
gcloud colab runtime-templates get-iam-policy RUNTIME_TEMPLATE_ID \
    --region=us-central1 \
    --project=PROJECT_ID
```

### gcloud beta colab runtime-templates add-iam-policy-binding

```text
NAME
    gcloud beta colab runtime-templates add-iam-policy-binding - add an IAM
        policy binding to a Colab Enterprise runtime template

SYNOPSIS
    gcloud beta colab runtime-templates add-iam-policy-binding
        (RUNTIME_TEMPLATE : --region=REGION) --member=PRINCIPAL --role=ROLE
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta colab runtime-templates create

```text
NAME
    gcloud beta colab runtime-templates create - create a runtime template

SYNOPSIS
    gcloud beta colab runtime-templates create --display-name=DISPLAY_NAME
        [--async] [--region=REGION] [--runtime-template-id=RUNTIME_TEMPLATE_ID]
        [--description=DESCRIPTION --no-enable-euc --enable-secure-boot
          --idle-shutdown-timeout=IDLE_SHUTDOWN_TIMEOUT; default="3h"
          --labels=[KEY=VALUE,...] --network-tags=[TAGS,...]
          --accelerator-count=ACCELERATOR_COUNT
          --accelerator-type=ACCELERATOR_TYPE --machine-type=MACHINE_TYPE;
          default="e2-standard-4" --disk-size-gb=DISK_SIZE_GB;
          default=100 --disk-type=DISK_TYPE [--kms-key=KMS_KEY
          : --kms-keyring=KMS_KEYRING --kms-location=KMS_LOCATION
          --kms-project=KMS_PROJECT] --no-enable-internet-access
          --network=NETWORK [--subnetwork=SUBNETWORK
          : --subnetwork-region=SUBNETWORK_REGION]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta colab runtime-templates delete

```text
NAME
    gcloud beta colab runtime-templates delete - delete a runtime template

SYNOPSIS
    gcloud beta colab runtime-templates delete
        (RUNTIME_TEMPLATE : --region=REGION) [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta colab runtime-templates describe

```text
NAME
    gcloud beta colab runtime-templates describe - describe a runtime template

SYNOPSIS
    gcloud beta colab runtime-templates describe
        (RUNTIME_TEMPLATE : --region=REGION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta colab runtime-templates get-iam-policy

```text
NAME
    gcloud beta colab runtime-templates get-iam-policy - get IAM policy for a
        Colab Enterprise runtime template

SYNOPSIS
    gcloud beta colab runtime-templates get-iam-policy
        (RUNTIME_TEMPLATE : --region=REGION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta colab runtime-templates list

```text
NAME
    gcloud beta colab runtime-templates list - list your runtime templates

SYNOPSIS
    gcloud beta colab runtime-templates list [--region=REGION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta colab runtime-templates remove-iam-policy-binding

```text
NAME
    gcloud beta colab runtime-templates remove-iam-policy-binding - remove an
        IAM policy binding from a Colab Enterprise runtime template

SYNOPSIS
    gcloud beta colab runtime-templates remove-iam-policy-binding
        (RUNTIME_TEMPLATE : --region=REGION) --member=PRINCIPAL --role=ROLE
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta colab runtime-templates set-iam-policy

```text
NAME
    gcloud beta colab runtime-templates set-iam-policy - set IAM policy for a
        Colab Enterprise runtime template as defined in a JSON or YAML file

SYNOPSIS
    gcloud beta colab runtime-templates set-iam-policy
        (RUNTIME_TEMPLATE : --region=REGION) POLICY_FILE [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud colab runtime-templates add-iam-policy-binding` | `RUNTIME_TEMPLATE` | POSITIONAL ARGUMENTS | ID of the runtime template or fully qualified identifier for the runtime template. |
| `gcloud colab runtime-templates add-iam-policy-binding` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the runtime template. |
| `gcloud colab runtime-templates add-iam-policy-binding` | `--member=PRINCIPAL` | REQUIRED FLAGS | The principal to add the binding for. |
| `gcloud colab runtime-templates add-iam-policy-binding` | `--role=ROLE` | REQUIRED FLAGS | Role name to assign to the principal. |
| `gcloud colab runtime-templates create` | `--display-name=DISPLAY_NAME` | REQUIRED FLAGS | The display name of the runtime template. |
| `gcloud colab runtime-templates create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud colab runtime-templates create` | `--region=REGION` | OPTIONAL FLAGS | ID of the region or fully qualified identifier for the region. |
| `gcloud colab runtime-templates create` | `--runtime-template-id=RUNTIME_TEMPLATE_ID` | OPTIONAL FLAGS | The id of the runtime template. |
| `gcloud colab runtime-templates create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | The description of the runtime template. |
| `gcloud colab runtime-templates create` | `--enable-euc` | OPTIONAL FLAGS | Enable end user credential access for the runtime. |
| `gcloud colab runtime-templates create` | `--enable-secure-boot` | OPTIONAL FLAGS | Enables secure boot for the runtime. |
| `gcloud colab runtime-templates create` | `--idle-shutdown-timeout=IDLE_SHUTDOWN_TIMEOUT` | OPTIONAL FLAGS | The duration after which the runtime is automatically shut down. Default: "3h". |
| `gcloud colab runtime-templates create` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | Add labels to identify and group the runtime template. |
| `gcloud colab runtime-templates create` | `--network-tags=[TAGS,...]` | OPTIONAL FLAGS | Applies the given Compute Engine tags to the runtime. |
| `gcloud colab runtime-templates create` | `--accelerator-count=ACCELERATOR_COUNT` | OPTIONAL FLAGS | The number of accelerators used by the runtime. |
| `gcloud colab runtime-templates create` | `--accelerator-type=ACCELERATOR_TYPE` | OPTIONAL FLAGS | The type of hardware accelerator used by the runtime. |
| `gcloud colab runtime-templates create` | `--machine-type=MACHINE_TYPE` | OPTIONAL FLAGS | The Compute Engine machine type selected for the runtime. Default: "e2-standard-4". |
| `gcloud colab runtime-templates create` | `--disk-size-gb=DISK_SIZE_GB` | OPTIONAL FLAGS | The disk size of the runtime in GB. Default: 100. |
| `gcloud colab runtime-templates create` | `--disk-type=DISK_TYPE` | OPTIONAL FLAGS | The type of the disk. |
| `gcloud colab runtime-templates create` | `--kms-key=KMS_KEY` | OPTIONAL FLAGS | ID of the key or fully qualified identifier for the key. |
| `gcloud colab runtime-templates create` | `--kms-keyring=KMS_KEYRING` | OPTIONAL FLAGS | KMS keyring id of the key. |
| `gcloud colab runtime-templates create` | `--kms-location=KMS_LOCATION` | OPTIONAL FLAGS | Cloud location for the key. |
| `gcloud colab runtime-templates create` | `--kms-project=KMS_PROJECT` | OPTIONAL FLAGS | Cloud project id for the key. |
| `gcloud colab runtime-templates create` | `--enable-internet-access` | OPTIONAL FLAGS | Enable public internet access for the runtime. |
| `gcloud colab runtime-templates create` | `--network=NETWORK` | OPTIONAL FLAGS | ID of the network or fully qualified identifier for the network. |
| `gcloud colab runtime-templates create` | `--subnetwork=SUBNETWORK` | OPTIONAL FLAGS | ID of the subnetwork or fully qualified identifier for the subnetwork. |
| `gcloud colab runtime-templates create` | `--subnetwork-region=SUBNETWORK_REGION` | OPTIONAL FLAGS | Google Cloud region of this subnetwork https://cloud.google.com/compute/docs/regions-zones/#locations. |
| `gcloud colab runtime-templates delete` | `RUNTIME_TEMPLATE` | POSITIONAL ARGUMENTS | ID of the runtime template or fully qualified identifier for the runtime template. |
| `gcloud colab runtime-templates delete` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the runtime template. |
| `gcloud colab runtime-templates delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud colab runtime-templates describe` | `RUNTIME_TEMPLATE` | POSITIONAL ARGUMENTS | ID of the runtime template or fully qualified identifier for the runtime template. |
| `gcloud colab runtime-templates describe` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the runtime template. |
| `gcloud colab runtime-templates get-iam-policy` | `RUNTIME_TEMPLATE` | POSITIONAL ARGUMENTS | ID of the runtime template or fully qualified identifier for the runtime template. |
| `gcloud colab runtime-templates get-iam-policy` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the runtime template. |
| `gcloud colab runtime-templates get-iam-policy` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud colab runtime-templates get-iam-policy` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud colab runtime-templates get-iam-policy` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud colab runtime-templates get-iam-policy` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud colab runtime-templates list` | `--region=REGION` | FLAGS | ID of the region or fully qualified identifier for the region. |
| `gcloud colab runtime-templates list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud colab runtime-templates list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud colab runtime-templates list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud colab runtime-templates list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud colab runtime-templates list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud colab runtime-templates remove-iam-policy-binding` | `RUNTIME_TEMPLATE` | POSITIONAL ARGUMENTS | ID of the runtime template or fully qualified identifier for the runtime template. |
| `gcloud colab runtime-templates remove-iam-policy-binding` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the runtime template. |
| `gcloud colab runtime-templates remove-iam-policy-binding` | `--member=PRINCIPAL` | REQUIRED FLAGS | The principal to remove the binding for. |
| `gcloud colab runtime-templates remove-iam-policy-binding` | `--role=ROLE` | REQUIRED FLAGS | The role to remove the principal from. |
| `gcloud colab runtime-templates set-iam-policy` | `RUNTIME_TEMPLATE` | POSITIONAL ARGUMENTS | ID of the runtime template or fully qualified identifier for the runtime template. |
| `gcloud colab runtime-templates set-iam-policy` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the runtime template. |
| `gcloud colab runtime-templates set-iam-policy` | `POLICY_FILE` | POSITIONAL ARGUMENTS | Path to a local JSON or YAML formatted file containing a valid policy. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-28); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-28) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (IAM policy examples): the `add-iam-policy-binding` / `remove-iam-policy-binding` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and a same-named resource in another project could get the binding changed; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name). Existing resources that these examples name with fixed names (such as `my-auth-provider`) are written as placeholders (`RUNTIME_TEMPLATE_ID`), also in their descriptions.
- Removed from the official examples: the `set-iam-policy` example in `gcloud help` replaces the whole IAM policy of the resource with a local file, so running it with a file that lacks the existing bindings revokes them. To grant or revoke one role, use the `add-iam-policy-binding` / `remove-iam-policy-binding` commands of the same group where they exist; to replace a whole policy, follow the official IAM guide (https://cloud.google.com/iam/docs/managing-policies), which covers policy versions, conditions and the `etag`. The read-only `get-iam-policy` example after the help text shows the current policy of the same resource.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`RUNTIME_TEMPLATE_ID`), also in their descriptions.
- Corrected from the official docs (IAM policy examples): the `get-iam-policy` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and could show the policy or permissions of a same-named resource in another project; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name).
- Corrected from the official docs (email addresses in examples and flag descriptions): the help text uses `test-user@gmail.com`, `test123@example.domain.com`, `domain:example.domain.com` (in flag descriptions or examples), on real email domains rather than a reserved example domain; copying one into a command could change access for, or send mail to, a real account, so this page writes `test-user@example.com` for `test-user@gmail.com`, `SERVICE_ACCOUNT_NAME@PROJECT_ID.iam.gserviceaccount.com` for `test123@example.domain.com`, `domain:example.com` for `domain:example.domain.com`.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` / `get-iam-policy` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: the `get-iam-policy` example of `gcloud colab runtime-templates get-iam-policy` in `gcloud help` is "gcloud colab runtime-templates get-iam-policy my-runtime-template --location=us-central1 --member=user:someone@example.com --role=roles/aiplatform.notebookRuntimeUser". The SYNOPSIS is `(RUNTIME_TEMPLATE : --region=REGION) [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]`, and gcloud 593.0.0 rejects `--location`, `--member` and `--role` ("unrecognized arguments"). This page passes the region of the example (`us-central1`) with `--region` and leaves out `--member` and `--role`; reading a policy takes no principal or role (Adapted).
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected and Removed lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28). Release tracks on this page: beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected and Removed lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/colab/runtime-templates (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
