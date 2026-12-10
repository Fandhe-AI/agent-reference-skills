---
source: https://docs.cloud.google.com/sdk/gcloud/reference/container/ai
---

# gcloud container ai

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud container ai profiles benchmarks list

```text
NAME
    gcloud container ai profiles benchmarks list - list benchmarks for a given
        model and model server

SYNOPSIS
    gcloud container ai profiles benchmarks list --model=MODEL
        --model-server=MODEL_SERVER [--format=FORMAT]
        [--instance-type=INSTANCE_TYPE]
        [--model-server-version=MODEL_SERVER_VERSION]
        [--pricing-model=PRICING_MODEL] [--serving-stack=SERVING_STACK]
        [--serving-stack-version=SERVING_STACK_VERSION] [--use-case=USE_CASE]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command lists all benchmarking data for a given model and model
    server. By default, the benchmarks are displayed in a CSV format.

    For examples of visualizing the benchmarking data, see the accompanying
    Colab notebook:
    https://colab.research.google.com/github/GoogleCloudPlatform/kubernetes-engine-samples/blob/main/ai-ml/notebooks/giq_visualizations.ipynb

REQUIRED FLAGS
     --model=MODEL
        The model.

     --model-server=MODEL_SERVER
        The model server.

FLAGS
     --format=FORMAT
        The format to print the output in. Default is csvprofile, which
        displays the profile information in a CSV format, including cost
        conversions.

     --instance-type=INSTANCE_TYPE
        The instance type. If not specified, this defaults to any instance
        type.

     --model-server-version=MODEL_SERVER_VERSION
        The model server version. If omitted, the most recently benchmarked
        version is used. Other options include the model server version of a
        profile, or 'all' to return all versions.

     --pricing-model=PRICING_MODEL
        The pricing model to use to calculate token cost. Currently, this
        supports on-demand, spot, 3-years-cud, 1-year-cud.

     --serving-stack=SERVING_STACK
        The serving stack to filter benchmarking data by. If not provided,
        benchmarking data for all serving stacks that support the given model
        and model server will be returned.

     --serving-stack-version=SERVING_STACK_VERSION
        The serving stack version. If omitted, the most recently benchmarked
        version is used. Other options include the serving stack version of a
        profile, or 'all' to return all versions.

     --use-case=USE_CASE
        If specified, results will only show profiles that match the provided
        use case. Options are: Advanced Customer Support, Code Completion, Text
        Summarization, Chatbot (ShareGPT), Code Generation, Deep Research. If
        omitted, defaults to Chatbot (ShareGPT).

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
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`.

```bash
gcloud container ai profiles benchmarks list \
    --model=MODEL \
    --model-server=MODEL_SERVER \
    --project=PROJECT_ID
```

### gcloud container ai profiles list

```text
NAME
    gcloud container ai profiles list - list compatible accelerator profiles

SYNOPSIS
    gcloud container ai profiles list [--format=FORMAT] [--model=MODEL]
        [--model-server=MODEL_SERVER]
        [--model-server-version=MODEL_SERVER_VERSION]
        [--pricing-model=PRICING_MODEL] [--serving-stack=SERVING_STACK]
        [--serving-stack-version=SERVING_STACK_VERSION]
        [--target-cost-per-million-input-tokens=TARGET_COST_PER_MILLION_INPUT_TOKENS]
        [--target-cost-per-million-output-tokens=TARGET_COST_PER_MILLION_OUTPUT_TOKENS]
        [--target-input-length=TARGET_INPUT_LENGTH]
        [--target-itl-milliseconds=TARGET_ITL_MILLISECONDS]
        [--target-ntpot-milliseconds=TARGET_NTPOT_MILLISECONDS]
        [--target-output-length=TARGET_OUTPUT_LENGTH]
        [--target-ttft-milliseconds=TARGET_TTFT_MILLISECONDS]
        [--use-case=USE_CASE] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command lists all supported accelerators with their performance
    details. By default, the supported accelerators are displayed in a table
    format with select information for each accelerator. To see all details,
    use --format=yaml or --format=csvprofile.

    To get supported model, model servers, and model server versions, run
    gcloud container ai profiles models list, gcloud container ai profiles
    model-servers list, and gcloud container ai profiles model-server-versions
    list.

FLAGS
     --format=FORMAT
        The output format. Default is profile, which displays the profile
        information in a table format, including cost conversions. csvprofile
        displays the profile information in a CSV format.Options include
        csvprofile, profile, and yaml.

     --model=MODEL
        The model.

     --model-server=MODEL_SERVER
        The model server.

     --model-server-version=MODEL_SERVER_VERSION
        The model server version. If omitted, the most recently benchmarked
        version is used. Other options include the model server version of a
        profile, or 'all' to return all versions.

     --pricing-model=PRICING_MODEL
        The pricing model to use to calculate token cost. Currently, this
        supports on-demand, spot, 3-years-cud, 1-year-cud

     --serving-stack=SERVING_STACK
        The serving stack to filter profiles by. If not provided, profiles for
        all serving stacks that support the given model and model server will
        be returned.

     --serving-stack-version=SERVING_STACK_VERSION
        The serving stack version. If omitted, the most recently benchmarked
        version is used. Other options include the serving stack version of a
        profile, or 'all' to return all versions.

     --target-cost-per-million-input-tokens=TARGET_COST_PER_MILLION_INPUT_TOKENS
        The target cost per million input tokens to filter profiles by, unit is
        1 USD up to 5 decimal places.

     --target-cost-per-million-output-tokens=TARGET_COST_PER_MILLION_OUTPUT_TOKENS
        The target cost per million output tokens to filter profiles by, unit
        is 1 USD up to 5 decimal places.

     --target-input-length=TARGET_INPUT_LENGTH
        If specified, results will only show profiles that have an input length
        within 20% of the specified one. Only works alongside output length.

     --target-itl-milliseconds=TARGET_ITL_MILLISECONDS
        If specified, results will only show profiles with instance types that
        can meet the latency target and will show their throughput performances
        at the target inter-token latency (ITL).

     --target-ntpot-milliseconds=TARGET_NTPOT_MILLISECONDS
        The target normalized time per output token (NTPOT) in milliseconds.
        NTPOT is measured as the request_latency / output_tokens. If this field
        is set, the command will only return accelerators that can meet the
        target ntpot milliseconds and display their throughput performance at
        the target latency. Otherwise, the command will return all accelerators
        and display their highest throughput performance.

     --target-output-length=TARGET_OUTPUT_LENGTH
        If specified, results will only show profiles that have an output
        length within 20% of the specified one. Only works alongside input
        length.

     --target-ttft-milliseconds=TARGET_TTFT_MILLISECONDS
        The target time to first token (TTFT) in milliseconds. TTFT is measured
        as the request_latency / output_tokens. If this field is set, the
        command will only return profiles that can meet the target ttft
        milliseconds and display their throughput performance at the target
        latency. Otherwise, the command will return all profiles and display
        their highest throughput performance.

     --use-case=USE_CASE
        If specified, results will only show profiles that match the provided
        use case. Options are: Advanced Customer Support, Code Completion, Text
        Summarization, Chatbot (ShareGPT), Text Generation, Deep Research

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
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`.

```bash
gcloud container ai profiles list \
    --project=PROJECT_ID
```

### gcloud container ai profiles manifests create

```text
NAME
    gcloud container ai profiles manifests create - generate ready-to-deploy
        Kubernetes manifests with compute, load balancing, and autoscaling
        capabilities

SYNOPSIS
    gcloud container ai profiles manifests create
        --accelerator-type=ACCELERATOR_TYPE --model=MODEL
        --model-server=MODEL_SERVER [--model-bucket-uri=MODEL_BUCKET_URI]
        [--model-server-version=MODEL_SERVER_VERSION] [--namespace=NAMESPACE]
        [--output=OUTPUT; default="all"] [--output-path=OUTPUT_PATH]
        [--serving-stack=SERVING_STACK]
        [--serving-stack-version=SERVING_STACK_VERSION]
        [--target-itl-milliseconds=TARGET_ITL_MILLISECONDS]
        [--target-ntpot-milliseconds=TARGET_NTPOT_MILLISECONDS]
        [--target-ttft-milliseconds=TARGET_TTFT_MILLISECONDS]
        [--use-case=USE_CASE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    To get supported model, model servers, and model server versions, run
    gcloud alpha container ai profiles model-and-server-combinations list. To
    get supported accelerators with their performance metrics, run gcloud alpha
    container ai profiles accelerators list.

REQUIRED FLAGS
     --accelerator-type=ACCELERATOR_TYPE
        The accelerator type.

     --model=MODEL
        The model.

     --model-server=MODEL_SERVER
        The model server.

OPTIONAL FLAGS
     --model-bucket-uri=MODEL_BUCKET_URI
        The Google Cloud Storage bucket URI to load the model from. This URI
        must point to the directory containing the model's config file
        (config.json) and model weights. If unspecified, defaults to loading
        the model from Hugging Face.

     --model-server-version=MODEL_SERVER_VERSION
        The model server version. If omitted, the most recently benchmarked
        version is used.

     --namespace=NAMESPACE
        The namespace to deploy the manifests in. Default namespace is
        'default'.

     --output=OUTPUT; default="all"
        The output to display. Default is all. OUTPUT must be one of: manifest,
        comments, all.

     --output-path=OUTPUT_PATH
        The path to save the output to. If not specified, output to the
        terminal.

     --serving-stack=SERVING_STACK
        The serving stack to filter manifests by. If not provided, will default
        to none.

     --serving-stack-version=SERVING_STACK_VERSION
        The serving stack version. If omitted, the most recently benchmarked
        version is used.

     --target-itl-milliseconds=TARGET_ITL_MILLISECONDS
        The target inter-token latency (ITL) in milliseconds. If this is set,
        the manifest will include Horizontal Pod Autoscaler (HPA) resources
        which automatically adjust the model server replica count in response
        to changes in model server load to keep p50 ITL below the specified
        threshold. If the provided target-itl-milliseconds is too low to
        achieve, the HPA manifest will not be generated.

     --target-ntpot-milliseconds=TARGET_NTPOT_MILLISECONDS
        The maximum normalized time per output token (NTPOT) in milliseconds.
        NTPOT is measured as the request_latency / output_tokens. If this is
        set, the manifests will include Horizontal Pod Autoscaler (HPA)
        resources which automatically adjust the model server replica count in
        response to changes in model server load to keep p50 NTPOT below the
        specified threshold. If the provided target-ntpot-milliseconds is too
        low to achieve, the HPA manifest will not be generated.

     --target-ttft-milliseconds=TARGET_TTFT_MILLISECONDS
        If specified, results will only show accelerators that can meet the
        latency target and will show their throughput performances at the
        target ttft target to achieve, the HPA manifest will not be generated.

     --use-case=USE_CASE
        The manifest will be optimized for this use case. Options are: Advanced
        Customer Support, Code Completion, Text Summarization, Chatbot
        (ShareGPT), Code Generation, Deep Research. If omitted, defaults to
        Chatbot (ShareGPT).

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha container ai profiles manifests create
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud container ai profiles manifests create \
    --accelerator-type=ACCELERATOR_TYPE \
    --model=MODEL \
    --model-server=MODEL_SERVER \
    --project=PROJECT_ID
```

### gcloud container ai profiles model-server-versions list

```text
NAME
    gcloud container ai profiles model-server-versions list - list supported
        model server versions

SYNOPSIS
    gcloud container ai profiles model-server-versions list --model=MODEL
        --model-server=MODEL_SERVER [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    To get supported model and model servers, run gcloud container ai profiles
    models list and gcloud container ai profiles model-servers list.

REQUIRED FLAGS
     --model=MODEL
        The model.

     --model-server=MODEL_SERVER
        The model server. If not specified, this defaults to any model server.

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

        $ gcloud alpha container ai profiles model-server-versions list
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`.

```bash
gcloud container ai profiles model-server-versions list \
    --model=MODEL \
    --model-server=MODEL_SERVER \
    --project=PROJECT_ID
```

### gcloud container ai profiles model-servers list

```text
NAME
    gcloud container ai profiles model-servers list - list supported model
        servers for a given model

SYNOPSIS
    gcloud container ai profiles model-servers list --model=MODEL
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    To get supported models, run gcloud container ai profiles models list.

REQUIRED FLAGS
     --model=MODEL
        The model.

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

        $ gcloud alpha container ai profiles model-servers list
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`.

```bash
gcloud container ai profiles model-servers list \
    --model=MODEL \
    --project=PROJECT_ID
```

### gcloud container ai profiles models list

```text
NAME
    gcloud container ai profiles models list - list supported models

SYNOPSIS
    gcloud container ai profiles models list [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List supported models.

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

        $ gcloud alpha container ai profiles models list
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`.

```bash
gcloud container ai profiles models list \
    --project=PROJECT_ID
```

### gcloud container ai profiles serving-stack-versions list

```text
NAME
    gcloud container ai profiles serving-stack-versions list - list supported
        serving stack versions that were used to generate the inference
        profiles

SYNOPSIS
    gcloud container ai profiles serving-stack-versions list
        --serving-stack=SERVING_STACK [--model=MODEL]
        [--model-server=MODEL_SERVER] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List supported serving stack versions that were used to generate the
    inference profiles.

REQUIRED FLAGS
     --serving-stack=SERVING_STACK
        The serving stack to filter serving stack versions by.

FLAGS
     --model=MODEL
        The model to filter serving stack versions by.

     --model-server=MODEL_SERVER
        The model server to filter serving stack versions by.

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
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`.

```bash
gcloud container ai profiles serving-stack-versions list \
    --serving-stack=SERVING_STACK \
    --project=PROJECT_ID
```

### gcloud container ai profiles serving-stacks list

```text
NAME
    gcloud container ai profiles serving-stacks list - list supported serving
        stacks that were used to generate the inference profiles

SYNOPSIS
    gcloud container ai profiles serving-stacks list [--model=MODEL]
        [--model-server=MODEL_SERVER] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List supported serving stacks that were used to generate the inference
    profiles.

FLAGS
     --model=MODEL
        The model to filter serving stacks by.

     --model-server=MODEL_SERVER
        The model server to filter serving stacks by.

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
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`.

```bash
gcloud container ai profiles serving-stacks list \
    --project=PROJECT_ID
```

### gcloud container ai profiles use-case list

```text
NAME
    gcloud container ai profiles use-case list - list supported use cases that
        were used to generate the inference profiles

SYNOPSIS
    gcloud container ai profiles use-case list [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List supported use cases that were used to generate the inference profiles.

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
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`.

```bash
gcloud container ai profiles use-case list \
    --project=PROJECT_ID
```

### gcloud alpha container ai profiles accelerators list

```text
NAME
    gcloud alpha container ai profiles accelerators list - list compatible
        accelerator profiles

SYNOPSIS
    gcloud alpha container ai profiles accelerators list --model=MODEL
        [--format=FORMAT] [--max-ntpot-milliseconds=MAX_NTPOT_MILLISECONDS]
        [--model-server=MODEL_SERVER]
        [--model-server-version=MODEL_SERVER_VERSION] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`.

```bash
gcloud alpha container ai profiles accelerators list \
    --model=MODEL \
    --project=PROJECT_ID
```

### gcloud alpha container ai profiles manifests create

```text
NAME
    gcloud alpha container ai profiles manifests create - generate
        ready-to-deploy Kubernetes manifests with compute, load balancing, and
        autoscaling capabilities

SYNOPSIS
    gcloud alpha container ai profiles manifests create
        --accelerator-type=ACCELERATOR_TYPE --model=MODEL
        --model-server=MODEL_SERVER
        [--model-server-version=MODEL_SERVER_VERSION] [--namespace=NAMESPACE]
        [--output=OUTPUT; default="all"] [--output-path=OUTPUT_PATH]
        [--target-ntpot-milliseconds=TARGET_NTPOT_MILLISECONDS]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container ai profiles model-and-server-combinations list

```text
NAME
    gcloud alpha container ai profiles model-and-server-combinations list -
        list supported model and server combinations

SYNOPSIS
    gcloud alpha container ai profiles model-and-server-combinations list
        [--model=MODEL] [--model-server=MODEL_SERVER]
        [--model-server-version=MODEL_SERVER_VERSION] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`.

```bash
gcloud alpha container ai profiles model-and-server-combinations list \
    --project=PROJECT_ID
```

### gcloud alpha container ai profiles model-server-versions list

```text
NAME
    gcloud alpha container ai profiles model-server-versions list - list
        supported model server versions

SYNOPSIS
    gcloud alpha container ai profiles model-server-versions list --model=MODEL
        --model-server=MODEL_SERVER [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container ai profiles model-servers list

```text
NAME
    gcloud alpha container ai profiles model-servers list - list supported
        model servers for a given model

SYNOPSIS
    gcloud alpha container ai profiles model-servers list --model=MODEL
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container ai profiles models list

```text
NAME
    gcloud alpha container ai profiles models list - list supported models

SYNOPSIS
    gcloud alpha container ai profiles models list [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud container ai profiles benchmarks list` | `--model=MODEL` | REQUIRED FLAGS | The model. |
| `gcloud container ai profiles benchmarks list` | `--model-server=MODEL_SERVER` | REQUIRED FLAGS | The model server. |
| `gcloud container ai profiles benchmarks list` | `--format=FORMAT` | FLAGS | The format to print the output in. |
| `gcloud container ai profiles benchmarks list` | `--instance-type=INSTANCE_TYPE` | FLAGS | The instance type. |
| `gcloud container ai profiles benchmarks list` | `--model-server-version=MODEL_SERVER_VERSION` | FLAGS | The model server version. |
| `gcloud container ai profiles benchmarks list` | `--pricing-model=PRICING_MODEL` | FLAGS | The pricing model to use to calculate token cost. |
| `gcloud container ai profiles benchmarks list` | `--serving-stack=SERVING_STACK` | FLAGS | The serving stack to filter benchmarking data by. |
| `gcloud container ai profiles benchmarks list` | `--serving-stack-version=SERVING_STACK_VERSION` | FLAGS | The serving stack version. |
| `gcloud container ai profiles benchmarks list` | `--use-case=USE_CASE` | FLAGS | If specified, results will only show profiles that match the provided use case. |
| `gcloud container ai profiles benchmarks list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud container ai profiles benchmarks list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud container ai profiles benchmarks list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud container ai profiles benchmarks list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud container ai profiles benchmarks list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud container ai profiles list` | `--format=FORMAT` | FLAGS | The output format. |
| `gcloud container ai profiles list` | `--model=MODEL` | FLAGS | The model. |
| `gcloud container ai profiles list` | `--model-server=MODEL_SERVER` | FLAGS | The model server. |
| `gcloud container ai profiles list` | `--model-server-version=MODEL_SERVER_VERSION` | FLAGS | The model server version. |
| `gcloud container ai profiles list` | `--pricing-model=PRICING_MODEL` | FLAGS | The pricing model to use to calculate token cost. |
| `gcloud container ai profiles list` | `--serving-stack=SERVING_STACK` | FLAGS | The serving stack to filter profiles by. |
| `gcloud container ai profiles list` | `--serving-stack-version=SERVING_STACK_VERSION` | FLAGS | The serving stack version. |
| `gcloud container ai profiles list` | `--target-cost-per-million-input-tokens=TARGET_COST_PER_MILLION_INPUT_TOKENS` | FLAGS | The target cost per million input tokens to filter profiles by, unit is 1 USD up to 5 decimal places. |
| `gcloud container ai profiles list` | `--target-cost-per-million-output-tokens=TARGET_COST_PER_MILLION_OUTPUT_TOKENS` | FLAGS | The target cost per million output tokens to filter profiles by, unit is 1 USD up to 5 decimal places. |
| `gcloud container ai profiles list` | `--target-input-length=TARGET_INPUT_LENGTH` | FLAGS | If specified, results will only show profiles that have an input length within 20% of the specified one. |
| `gcloud container ai profiles list` | `--target-itl-milliseconds=TARGET_ITL_MILLISECONDS` | FLAGS | If specified, results will only show profiles with instance types that can meet the latency target and will show their throughput performances at the target inter-token latency (ITL). |
| `gcloud container ai profiles list` | `--target-ntpot-milliseconds=TARGET_NTPOT_MILLISECONDS` | FLAGS | The target normalized time per output token (NTPOT) in milliseconds. |
| `gcloud container ai profiles list` | `--target-output-length=TARGET_OUTPUT_LENGTH` | FLAGS | If specified, results will only show profiles that have an output length within 20% of the specified one. |
| `gcloud container ai profiles list` | `--target-ttft-milliseconds=TARGET_TTFT_MILLISECONDS` | FLAGS | The target time to first token (TTFT) in milliseconds. |
| `gcloud container ai profiles list` | `--use-case=USE_CASE` | FLAGS | If specified, results will only show profiles that match the provided use case. |
| `gcloud container ai profiles list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud container ai profiles list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud container ai profiles list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud container ai profiles list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud container ai profiles list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud container ai profiles manifests create` | `--accelerator-type=ACCELERATOR_TYPE` | REQUIRED FLAGS | The accelerator type. |
| `gcloud container ai profiles manifests create` | `--model=MODEL` | REQUIRED FLAGS | The model. |
| `gcloud container ai profiles manifests create` | `--model-server=MODEL_SERVER` | REQUIRED FLAGS | The model server. |
| `gcloud container ai profiles manifests create` | `--model-bucket-uri=MODEL_BUCKET_URI` | OPTIONAL FLAGS | The Google Cloud Storage bucket URI to load the model from. |
| `gcloud container ai profiles manifests create` | `--model-server-version=MODEL_SERVER_VERSION` | OPTIONAL FLAGS | The model server version. |
| `gcloud container ai profiles manifests create` | `--namespace=NAMESPACE` | OPTIONAL FLAGS | The namespace to deploy the manifests in. |
| `gcloud container ai profiles manifests create` | `--output=OUTPUT` | OPTIONAL FLAGS | The output to display. Default: "all". |
| `gcloud container ai profiles manifests create` | `--output-path=OUTPUT_PATH` | OPTIONAL FLAGS | The path to save the output to. |
| `gcloud container ai profiles manifests create` | `--serving-stack=SERVING_STACK` | OPTIONAL FLAGS | The serving stack to filter manifests by. |
| `gcloud container ai profiles manifests create` | `--serving-stack-version=SERVING_STACK_VERSION` | OPTIONAL FLAGS | The serving stack version. |
| `gcloud container ai profiles manifests create` | `--target-itl-milliseconds=TARGET_ITL_MILLISECONDS` | OPTIONAL FLAGS | The target inter-token latency (ITL) in milliseconds. |
| `gcloud container ai profiles manifests create` | `--target-ntpot-milliseconds=TARGET_NTPOT_MILLISECONDS` | OPTIONAL FLAGS | The maximum normalized time per output token (NTPOT) in milliseconds. |
| `gcloud container ai profiles manifests create` | `--target-ttft-milliseconds=TARGET_TTFT_MILLISECONDS` | OPTIONAL FLAGS | If specified, results will only show accelerators that can meet the latency target and will show their throughput performances at the target ttft target to achieve, the HPA manifest will not be generated. |
| `gcloud container ai profiles manifests create` | `--use-case=USE_CASE` | OPTIONAL FLAGS | The manifest will be optimized for this use case. |
| `gcloud container ai profiles model-server-versions list` | `--model=MODEL` | REQUIRED FLAGS | The model. |
| `gcloud container ai profiles model-server-versions list` | `--model-server=MODEL_SERVER` | REQUIRED FLAGS | The model server. |
| `gcloud container ai profiles model-server-versions list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud container ai profiles model-server-versions list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud container ai profiles model-server-versions list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud container ai profiles model-server-versions list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud container ai profiles model-server-versions list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud container ai profiles model-servers list` | `--model=MODEL` | REQUIRED FLAGS | The model. |
| `gcloud container ai profiles model-servers list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud container ai profiles model-servers list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud container ai profiles model-servers list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud container ai profiles model-servers list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud container ai profiles model-servers list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud container ai profiles models list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud container ai profiles models list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud container ai profiles models list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud container ai profiles models list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud container ai profiles models list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud container ai profiles serving-stack-versions list` | `--serving-stack=SERVING_STACK` | REQUIRED FLAGS | The serving stack to filter serving stack versions by. |
| `gcloud container ai profiles serving-stack-versions list` | `--model=MODEL` | FLAGS | The model to filter serving stack versions by. |
| `gcloud container ai profiles serving-stack-versions list` | `--model-server=MODEL_SERVER` | FLAGS | The model server to filter serving stack versions by. |
| `gcloud container ai profiles serving-stack-versions list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud container ai profiles serving-stack-versions list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud container ai profiles serving-stack-versions list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud container ai profiles serving-stack-versions list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud container ai profiles serving-stack-versions list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud container ai profiles serving-stacks list` | `--model=MODEL` | FLAGS | The model to filter serving stacks by. |
| `gcloud container ai profiles serving-stacks list` | `--model-server=MODEL_SERVER` | FLAGS | The model server to filter serving stacks by. |
| `gcloud container ai profiles serving-stacks list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud container ai profiles serving-stacks list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud container ai profiles serving-stacks list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud container ai profiles serving-stacks list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud container ai profiles serving-stacks list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud container ai profiles use-case list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud container ai profiles use-case list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud container ai profiles use-case list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud container ai profiles use-case list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud container ai profiles use-case list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud alpha container ai profiles accelerators list` | `--model=MODEL` | REQUIRED FLAGS | The model. |
| `gcloud alpha container ai profiles accelerators list` | `--format=FORMAT` | FLAGS | The format to use for the output. |
| `gcloud alpha container ai profiles accelerators list` | `--max-ntpot-milliseconds=MAX_NTPOT_MILLISECONDS` | FLAGS | The maximum normalized time per output token (NTPOT) in milliseconds. |
| `gcloud alpha container ai profiles accelerators list` | `--model-server=MODEL_SERVER` | FLAGS | The model server. |
| `gcloud alpha container ai profiles accelerators list` | `--model-server-version=MODEL_SERVER_VERSION` | FLAGS | The model server version. |
| `gcloud alpha container ai profiles accelerators list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha container ai profiles accelerators list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha container ai profiles accelerators list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud alpha container ai profiles accelerators list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud alpha container ai profiles accelerators list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud alpha container ai profiles model-and-server-combinations list` | `--model=MODEL` | FLAGS | The model. |
| `gcloud alpha container ai profiles model-and-server-combinations list` | `--model-server=MODEL_SERVER` | FLAGS | The model server. |
| `gcloud alpha container ai profiles model-and-server-combinations list` | `--model-server-version=MODEL_SERVER_VERSION` | FLAGS | The model server version. |
| `gcloud alpha container ai profiles model-and-server-combinations list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha container ai profiles model-and-server-combinations list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha container ai profiles model-and-server-combinations list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud alpha container ai profiles model-and-server-combinations list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud alpha container ai profiles model-and-server-combinations list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud alpha container ai profiles accelerators list` / `gcloud alpha container ai profiles model-and-server-combinations list` / `gcloud container ai profiles benchmarks list` / `gcloud container ai profiles list` / `gcloud container ai profiles manifests create` / `gcloud container ai profiles model-server-versions list` / `gcloud container ai profiles model-servers list` / `gcloud container ai profiles models list` / `gcloud container ai profiles serving-stack-versions list` / `gcloud container ai profiles serving-stacks list` / `gcloud container ai profiles use-case list` have no EXAMPLES in any release track on this page; this page adds a minimal example after each help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values), and `--project=PROJECT_ID`; optional arguments are left out. Before running `gcloud container ai profiles manifests create`, which change resources or send a request, check the target with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/container/ai (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
