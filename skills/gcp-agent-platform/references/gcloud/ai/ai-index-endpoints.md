---
source: https://docs.cloud.google.com/sdk/gcloud/reference/ai/index-endpoints
---

# gcloud ai index-endpoints

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud ai index-endpoints create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder, also in its description; the `create` example and its description write the peered network as `projects/PROJECT_NUMBER/global/networks/NETWORK`, the format of the `network` field in the API (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud ai index-endpoints create - create a new Vertex AI index endpoint

SYNOPSIS
    gcloud ai index-endpoints create --display-name=DISPLAY_NAME
        [--description=DESCRIPTION] [--enable-private-service-connect]
        [--encryption-kms-key-name=ENCRYPTION_KMS_KEY_NAME]
        [--labels=[KEY=VALUE,...]] [--network=NETWORK]
        [--project-allowlist=[PROJECTS,...]] [--public-endpoint-enabled]
        [--region=REGION] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create an index endpoint under project PROJECT_ID with network
    projects/PROJECT_NUMBER/global/networks/NETWORK in region us-central1, run:

        $ gcloud ai index-endpoints create --display-name=index-endpoint \
            --description=test \
            --network=projects/PROJECT_NUMBER/global/networks/NETWORK \
            --project=PROJECT_ID --region=us-central1

REQUIRED FLAGS
     --display-name=DISPLAY_NAME
        Display name of the index endpoint.

OPTIONAL FLAGS
     --description=DESCRIPTION
        Description of the index endpoint.

     --enable-private-service-connect
        If true, expose the index endpoint via private service connect.

     --encryption-kms-key-name=ENCRYPTION_KMS_KEY_NAME
        The Cloud KMS resource identifier of the customer managed encryption
        key used to protect a resource. Has the form:
        projects/my-project/locations/my-region/keyRings/my-kr/cryptoKeys/my-key.

        The key needs to be in the same region as where the compute resource is
        created.

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     --network=NETWORK
        The Google Compute Engine network name to which the IndexEndpoint
        should be peered.

     --project-allowlist=[PROJECTS,...]
        List of projects from which the forwarding rule will target the service
        attachment.

     --public-endpoint-enabled
        If true, the deployed index will be accessible through public endpoint.

     Region resource - Cloud region to create index endpoint. This represents a
     Cloud resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument --region on the command line with a fully
        specified name;
      * set the property ai/region with a fully specified name;
      * choose one from the prompted list of available regions with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --region=REGION
        ID of the region or fully qualified identifier for the region.

        To set the region attribute:
        * provide the argument --region on the command line;
        * set the property ai/region;
        * choose one from the prompted list of available regions.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha ai index-endpoints create

        $ gcloud beta ai index-endpoints create
```

### gcloud ai index-endpoints delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`INDEX_ENDPOINT_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud ai index-endpoints delete - delete an existing Vertex AI index
        endpoint

SYNOPSIS
    gcloud ai index-endpoints delete (INDEX_ENDPOINT : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete an index endpoint INDEX_ENDPOINT_ID of project PROJECT_ID in region us-central1,
    run:

        $ gcloud ai index-endpoints delete INDEX_ENDPOINT_ID --project=PROJECT_ID \
            --region=us-central1

POSITIONAL ARGUMENTS
     Index endpoint resource - The index endpoint to delete. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument index_endpoint on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       INDEX_ENDPOINT
          ID of the index_endpoint or fully qualified identifier for the
          index_endpoint.

          To set the name attribute:
          + provide the argument index_endpoint on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Cloud region for the index_endpoint.

          To set the region attribute:
          + provide the argument index_endpoint on the command line with a
            fully specified name;
          + provide the argument --region on the command line;
          + set the property ai/region;
          + choose one from the prompted list of available regions.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha ai index-endpoints delete

        $ gcloud beta ai index-endpoints delete
```

### gcloud ai index-endpoints deploy-index

Adapted (not in the official docs): in this help text, the `deploy-index` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`INDEX_ENDPOINT_ID`, `INDEX_ID`), also in its description; the deployed index ID uses underscores instead of hyphens, as the API requires (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud ai index-endpoints deploy-index - deploy an index to a Vertex AI
        index endpoint

SYNOPSIS
    gcloud ai index-endpoints deploy-index (INDEX_ENDPOINT : --region=REGION)
        --deployed-index-id=DEPLOYED_INDEX_ID --display-name=DISPLAY_NAME
        --index=INDEX [--allowed-issuers=[ALLOWED_ISSUERS,...]]
        [--audiences=[AUDIENCES,...]] [--deployment-group=DEPLOYMENT_GROUP]
        [--deployment-tier=DEPLOYMENT_TIER] [--enable-access-logging]
        [--machine-type=MACHINE_TYPE] [--max-replica-count=MAX_REPLICA_COUNT]
        [--min-replica-count=MIN_REPLICA_COUNT]
        [--psc-automation-configs=[network=NETWORK],[project-id=PROJECT-ID]]
        [--reserved-ip-ranges=[RESERVED_IP_RANGES,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Deploy an index to a Vertex AI index endpoint.

EXAMPLES
    To deploy index INDEX_ID to an index endpoint INDEX_ENDPOINT_ID with 2 min replica count and
    10 max replica count under project PROJECT_ID in region us-central1, within
    reserved ip ranges vertex-ai-ip-range-1 and vertex-ai-ip-range-2 run:

        $ gcloud ai index-endpoints deploy-index INDEX_ENDPOINT_ID --project=PROJECT_ID \
            --region=us-central1 --index=INDEX_ID \
            --deployed-index-id=deployed_index_345 \
            --display-name=deployed-index-345 --min-replica-count=2 \
            --max-replica-count=10 \
            --reserved-ip-ranges=vertex-ai-ip-range-1,vertex-ai-ip-range-2

POSITIONAL ARGUMENTS
     Index endpoint resource - The index endpoint to deploy an index. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument index_endpoint on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       INDEX_ENDPOINT
          ID of the index_endpoint or fully qualified identifier for the
          index_endpoint.

          To set the name attribute:
          + provide the argument index_endpoint on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Cloud region for the index_endpoint.

          To set the region attribute:
          + provide the argument index_endpoint on the command line with a
            fully specified name;
          + provide the argument --region on the command line;
          + set the property ai/region;
          + choose one from the prompted list of available regions.

REQUIRED FLAGS
     --deployed-index-id=DEPLOYED_INDEX_ID
        Id of the deployed index.

     --display-name=DISPLAY_NAME
        Display name of the deployed index.

     --index=INDEX
        ID of the index.

OPTIONAL FLAGS
     --allowed-issuers=[ALLOWED_ISSUERS,...]
        List of allowed JWT issuers for a deployed index.

        Each entry must be a valid Google service account, in the following
        format: service-account-name@project-id.iam.gserviceaccount.com

     --audiences=[AUDIENCES,...]
        List of JWT audiences that are allowed to access a deployed index.

        JWT containing any of these audiences
        (https://tools.ietf.org/html/draft-ietf-oauth-json-web-token-32#section
        -4.1.3) will be accepted.

     --deployment-group=DEPLOYMENT_GROUP
        Deployment group can be no longer than 64 characters (eg:test, prod).
        If not set, we will use the default deployment group.

        Creating deployment_groups with reserved_ip_ranges is a recommended
        practice when the peered network has multiple peering ranges.This
        creates your deployments from predictable IP spaces for easier traffic
        administration.

     --deployment-tier=DEPLOYMENT_TIER
        The deployment tier that the deployed index is deployed to. If not
        specified, a system-chosen default tier is used. DEPLOYMENT_TIER must
        be (only one value is supported): storage.

     --enable-access-logging
        If true, online prediction access logs are sent to Cloud Logging.

        These logs are standard server access logs, containing information like
        timestamp and latency for each prediction request.

     --machine-type=MACHINE_TYPE
        The machine resources to be used for each node of this deployment. For
        available machine types, see
        https://cloud.google.com/ai-platform-unified/docs/predictions/machine-types.

     --max-replica-count=MAX_REPLICA_COUNT
        Maximum number of machine replicas the deployed index will be always
        deployed on.

     --min-replica-count=MIN_REPLICA_COUNT
        Minimum number of machine replicas the deployed index will be always
        deployed on. If specified, the value must be equal to or larger than 1.

     --psc-automation-configs=[network=NETWORK],[project-id=PROJECT-ID]
        A pair of project-id and network the PSC index will be deployed to. For
        example:
        --psc-automation-configs=project-id=my-project,network=my-network. For
        multiple networks, this flag can be repeated:
        --psc-automation-configs=project-id=my-project,network=my-network
        --psc-automation-configs=project-id=my-project2,network=my-network2

     --reserved-ip-ranges=[RESERVED_IP_RANGES,...]
        List of reserved IP ranges deployed index will be deployed to.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha ai index-endpoints deploy-index

        $ gcloud beta ai index-endpoints deploy-index
```

### gcloud ai index-endpoints describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`INDEX_ENDPOINT_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud ai index-endpoints describe - gets detailed index endpoint
        information about the given index endpoint id

SYNOPSIS
    gcloud ai index-endpoints describe (INDEX_ENDPOINT : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    Describe an index endpoint INDEX_ENDPOINT_ID of project PROJECT_ID in region us-central1,
    run:

        $ gcloud ai index-endpoints describe INDEX_ENDPOINT_ID --project=PROJECT_ID \
            --region=us-central1

POSITIONAL ARGUMENTS
     Index endpoint resource - The index endpoint to describe. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument index_endpoint on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       INDEX_ENDPOINT
          ID of the index_endpoint or fully qualified identifier for the
          index_endpoint.

          To set the name attribute:
          + provide the argument index_endpoint on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Cloud region for the index_endpoint.

          To set the region attribute:
          + provide the argument index_endpoint on the command line with a
            fully specified name;
          + provide the argument --region on the command line;
          + set the property ai/region;
          + choose one from the prompted list of available regions.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha ai index-endpoints describe

        $ gcloud beta ai index-endpoints describe
```

### gcloud ai index-endpoints list

```text
NAME
    gcloud ai index-endpoints list - lists the index endpoints of the given
        project and region

SYNOPSIS
    gcloud ai index-endpoints list [--region=REGION] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    Lists the index endpoints of project example in region us-central1, run:

        $ gcloud ai index-endpoints list --project=example \
            --region=us-central1

FLAGS
     Region resource - Cloud region to list index endpoints. This represents a
     Cloud resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument --region on the command line with a fully
        specified name;
      * set the property ai/region with a fully specified name;
      * choose one from the prompted list of available regions with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --region=REGION
        ID of the region or fully qualified identifier for the region.

        To set the region attribute:
        * provide the argument --region on the command line;
        * set the property ai/region;
        * choose one from the prompted list of available regions.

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

        $ gcloud alpha ai index-endpoints list

        $ gcloud beta ai index-endpoints list
```

### gcloud ai index-endpoints mutate-deployed-index

Adapted (not in the official docs): in this help text, the `mutate-deployed-index` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`INDEX_ENDPOINT_ID`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the `mutate-deployed-index` example names the existing deployed index with the `DEPLOYED_INDEX_ID` placeholder, also in its description (Notes); the `mutate-deployed-index` example passes service accounts to `--allowed-issuers`, the format that the flag description requires, also in its description (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud ai index-endpoints mutate-deployed-index - mutate an existing
        deployed index from a Vertex AI index endpoint

SYNOPSIS
    gcloud ai index-endpoints mutate-deployed-index
        (INDEX_ENDPOINT : --region=REGION)
        --deployed-index-id=DEPLOYED_INDEX_ID
        [--allowed-issuers=[ALLOWED_ISSUERS,...]] [--audiences=[AUDIENCES,...]]
        [--deployment-group=DEPLOYMENT_GROUP] [--enable-access-logging]
        [--machine-type=MACHINE_TYPE] [--max-replica-count=MAX_REPLICA_COUNT]
        [--min-replica-count=MIN_REPLICA_COUNT]
        [--reserved-ip-ranges=[RESERVED_IP_RANGES,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Mutate an existing deployed index from a Vertex AI index endpoint.

EXAMPLES
    To mutated a deployed index DEPLOYED_INDEX_ID from an index endpoint INDEX_ENDPOINT_ID
    with 2 min replica count and 10 max replica count under project PROJECT_ID in
    region us-central1, within vertex-ai-ip-ranges-1 and vertex-ai-ip-ranges-2,
    within deployment group test, enabling access logging, with JWT audiences
    aud1 and aud2, JWT issuers SERVICE_ACCOUNT_NAME_1@PROJECT_ID.iam.gserviceaccount.com and SERVICE_ACCOUNT_NAME_2@PROJECT_ID.iam.gserviceaccount.com run:

        $ gcloud ai index-endpoints mutate-deployed-index INDEX_ENDPOINT_ID \
            --project=PROJECT_ID --region=us-central1 \
            --deployed-index-id=DEPLOYED_INDEX_ID --min-replica-count=2 \
            --max-replica-count=10 \
            --reserved-ip-ranges=vertex-ai-ip-ranges-1,vertex-ai-ip-ranges-2 --enable-access-logging \
            --audiences=aud1,aud2 --allowed-issuers=SERVICE_ACCOUNT_NAME_1@PROJECT_ID.iam.gserviceaccount.com,SERVICE_ACCOUNT_NAME_2@PROJECT_ID.iam.gserviceaccount.com \
            --deployment-group=test

POSITIONAL ARGUMENTS
     Index endpoint resource - The index endpoint ID of the index endpoint..
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument index_endpoint on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       INDEX_ENDPOINT
          ID of the index_endpoint or fully qualified identifier for the
          index_endpoint.

          To set the name attribute:
          + provide the argument index_endpoint on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Cloud region for the index_endpoint.

          To set the region attribute:
          + provide the argument index_endpoint on the command line with a
            fully specified name;
          + provide the argument --region on the command line;
          + set the property ai/region;
          + choose one from the prompted list of available regions.

REQUIRED FLAGS
     --deployed-index-id=DEPLOYED_INDEX_ID
        Id of the deployed index.

OPTIONAL FLAGS
     --allowed-issuers=[ALLOWED_ISSUERS,...]
        List of allowed JWT issuers for a deployed index.

        Each entry must be a valid Google service account, in the following
        format: service-account-name@project-id.iam.gserviceaccount.com

     --audiences=[AUDIENCES,...]
        List of JWT audiences that are allowed to access a deployed index.

        JWT containing any of these audiences
        (https://tools.ietf.org/html/draft-ietf-oauth-json-web-token-32#section
        -4.1.3) will be accepted.

     --deployment-group=DEPLOYMENT_GROUP
        Deployment group can be no longer than 64 characters (eg:test, prod).
        If not set, we will use the default deployment group.

        Creating deployment_groups with reserved_ip_ranges is a recommended
        practice when the peered network has multiple peering ranges.This
        creates your deployments from predictable IP spaces for easier traffic
        administration.

     --enable-access-logging
        If true, online prediction access logs are sent to Cloud Logging.

        These logs are standard server access logs, containing information like
        timestamp and latency for each prediction request.

     --machine-type=MACHINE_TYPE
        The machine resources to be used for each node of this deployment. For
        available machine types, see
        https://cloud.google.com/ai-platform-unified/docs/predictions/machine-types.

     --max-replica-count=MAX_REPLICA_COUNT
        Maximum number of machine replicas the deployed index will be always
        deployed on.

     --min-replica-count=MIN_REPLICA_COUNT
        Minimum number of machine replicas the deployed index will be always
        deployed on. If specified, the value must be equal to or larger than 1.

     --reserved-ip-ranges=[RESERVED_IP_RANGES,...]
        List of reserved IP ranges deployed index will be deployed to.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha ai index-endpoints mutate-deployed-index

        $ gcloud beta ai index-endpoints mutate-deployed-index
```

### gcloud ai index-endpoints undeploy-index

Adapted (not in the official docs): in this help text, the `undeploy-index` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`INDEX_ENDPOINT_ID`), also in its description; the `undeploy-index` example names the existing deployed index with the `DEPLOYED_INDEX_ID` placeholder, also in its description (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud ai index-endpoints undeploy-index - undeploy an index from a Vertex
        AI index endpoint

SYNOPSIS
    gcloud ai index-endpoints undeploy-index (INDEX_ENDPOINT : --region=REGION)
        --deployed-index-id=DEPLOYED_INDEX_ID [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To undeploy the deployed-index DEPLOYED_INDEX_ID from an index endpoint
    INDEX_ENDPOINT_ID under project PROJECT_ID in region us-central1, run:

        $ gcloud ai index-endpoints undeploy-index INDEX_ENDPOINT_ID --project=PROJECT_ID \
            --region=us-central1 --deployed-index-id=DEPLOYED_INDEX_ID

POSITIONAL ARGUMENTS
     Index endpoint resource - The index endpoint to undeploy an index. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument index_endpoint on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       INDEX_ENDPOINT
          ID of the index_endpoint or fully qualified identifier for the
          index_endpoint.

          To set the name attribute:
          + provide the argument index_endpoint on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Cloud region for the index_endpoint.

          To set the region attribute:
          + provide the argument index_endpoint on the command line with a
            fully specified name;
          + provide the argument --region on the command line;
          + set the property ai/region;
          + choose one from the prompted list of available regions.

REQUIRED FLAGS
     --deployed-index-id=DEPLOYED_INDEX_ID
        Id of the deployed index.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha ai index-endpoints undeploy-index

        $ gcloud beta ai index-endpoints undeploy-index
```

### gcloud ai index-endpoints update

Adapted (not in the official docs): in this help text, the `--clear-labels` examples in the flag descriptions add the arguments that the SYNOPSIS requires and the target project (`INDEX_ENDPOINT_ID --region=REGION --project=PROJECT_ID`); the `update` example names the target project with the `PROJECT_ID` placeholder, also in its description; the `update` example passes the `INDEX_ENDPOINT` positional argument that the SYNOPSIS requires (as `INDEX_ENDPOINT_ID`), also in its description (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud ai index-endpoints update - update an Vertex AI index endpoint

SYNOPSIS
    gcloud ai index-endpoints update (INDEX_ENDPOINT : --region=REGION)
        [--description=DESCRIPTION] [--display-name=DISPLAY_NAME]
        [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To update display name of index endpoint INDEX_ENDPOINT_ID under project PROJECT_ID in
    region us-central1, run:

        $ gcloud ai index-endpoints update INDEX_ENDPOINT_ID --display-name=new-name \
            --project=PROJECT_ID --region=us-central1

POSITIONAL ARGUMENTS
     Index endpoint resource - The index endpoint to update. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument index_endpoint on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       INDEX_ENDPOINT
          ID of the index_endpoint or fully qualified identifier for the
          index_endpoint.

          To set the name attribute:
          + provide the argument index_endpoint on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Cloud region for the index_endpoint.

          To set the region attribute:
          + provide the argument index_endpoint on the command line with a
            fully specified name;
          + provide the argument --region on the command line;
          + set the property ai/region;
          + choose one from the prompted list of available regions.

FLAGS
     --description=DESCRIPTION
        Description of the index endpoint.

     --display-name=DISPLAY_NAME
        Display name of the index endpoint.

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

              $ gcloud ai index-endpoints update INDEX_ENDPOINT_ID --region=REGION --project=PROJECT_ID --clear-labels

          To remove all existing labels and create two new labels, foo and baz:

              $ gcloud ai index-endpoints update INDEX_ENDPOINT_ID --region=REGION --project=PROJECT_ID --clear-labels \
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

        $ gcloud alpha ai index-endpoints update

        $ gcloud beta ai index-endpoints update
```

### gcloud beta ai index-endpoints create

```text
NAME
    gcloud beta ai index-endpoints create - create a new Vertex AI index
        endpoint

SYNOPSIS
    gcloud beta ai index-endpoints create --display-name=DISPLAY_NAME
        [--description=DESCRIPTION] [--enable-private-service-connect]
        [--encryption-kms-key-name=ENCRYPTION_KMS_KEY_NAME]
        [--labels=[KEY=VALUE,...]] [--network=NETWORK]
        [--project-allowlist=[PROJECTS,...]] [--public-endpoint-enabled]
        [--region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta ai index-endpoints delete

```text
NAME
    gcloud beta ai index-endpoints delete - delete an existing Vertex AI index
        endpoint

SYNOPSIS
    gcloud beta ai index-endpoints delete (INDEX_ENDPOINT : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta ai index-endpoints deploy-index

```text
NAME
    gcloud beta ai index-endpoints deploy-index - deploy an index to a Vertex
        AI index endpoint

SYNOPSIS
    gcloud beta ai index-endpoints deploy-index
        (INDEX_ENDPOINT : --region=REGION)
        --deployed-index-id=DEPLOYED_INDEX_ID --display-name=DISPLAY_NAME
        --index=INDEX [--allowed-issuers=[ALLOWED_ISSUERS,...]]
        [--audiences=[AUDIENCES,...]] [--deployment-group=DEPLOYMENT_GROUP]
        [--deployment-tier=DEPLOYMENT_TIER] [--enable-access-logging]
        [--machine-type=MACHINE_TYPE] [--max-replica-count=MAX_REPLICA_COUNT]
        [--min-replica-count=MIN_REPLICA_COUNT]
        [--psc-automation-configs=[network=NETWORK],[project-id=PROJECT-ID]]
        [--reserved-ip-ranges=[RESERVED_IP_RANGES,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta ai index-endpoints describe

```text
NAME
    gcloud beta ai index-endpoints describe - gets detailed index endpoint
        information about the given index endpoint id

SYNOPSIS
    gcloud beta ai index-endpoints describe (INDEX_ENDPOINT : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta ai index-endpoints list

```text
NAME
    gcloud beta ai index-endpoints list - lists the index endpoints of the
        given project and region

SYNOPSIS
    gcloud beta ai index-endpoints list [--region=REGION] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta ai index-endpoints mutate-deployed-index

```text
NAME
    gcloud beta ai index-endpoints mutate-deployed-index - mutate an existing
        deployed index from a Vertex AI index endpoint

SYNOPSIS
    gcloud beta ai index-endpoints mutate-deployed-index
        (INDEX_ENDPOINT : --region=REGION)
        --deployed-index-id=DEPLOYED_INDEX_ID
        [--allowed-issuers=[ALLOWED_ISSUERS,...]] [--audiences=[AUDIENCES,...]]
        [--deployment-group=DEPLOYMENT_GROUP] [--enable-access-logging]
        [--machine-type=MACHINE_TYPE] [--max-replica-count=MAX_REPLICA_COUNT]
        [--min-replica-count=MIN_REPLICA_COUNT]
        [--reserved-ip-ranges=[RESERVED_IP_RANGES,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta ai index-endpoints undeploy-index

```text
NAME
    gcloud beta ai index-endpoints undeploy-index - undeploy an index from a
        Vertex AI index endpoint

SYNOPSIS
    gcloud beta ai index-endpoints undeploy-index
        (INDEX_ENDPOINT : --region=REGION)
        --deployed-index-id=DEPLOYED_INDEX_ID [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta ai index-endpoints update

```text
NAME
    gcloud beta ai index-endpoints update - update an Vertex AI index endpoint

SYNOPSIS
    gcloud beta ai index-endpoints update (INDEX_ENDPOINT : --region=REGION)
        [--description=DESCRIPTION] [--display-name=DISPLAY_NAME]
        [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai index-endpoints create

```text
NAME
    gcloud alpha ai index-endpoints create - create a new Vertex AI index
        endpoint

SYNOPSIS
    gcloud alpha ai index-endpoints create --display-name=DISPLAY_NAME
        [--description=DESCRIPTION] [--enable-private-service-connect]
        [--encryption-kms-key-name=ENCRYPTION_KMS_KEY_NAME]
        [--labels=[KEY=VALUE,...]] [--network=NETWORK]
        [--project-allowlist=[PROJECTS,...]] [--public-endpoint-enabled]
        [--region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai index-endpoints delete

```text
NAME
    gcloud alpha ai index-endpoints delete - delete an existing Vertex AI index
        endpoint

SYNOPSIS
    gcloud alpha ai index-endpoints delete (INDEX_ENDPOINT : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai index-endpoints deploy-index

```text
NAME
    gcloud alpha ai index-endpoints deploy-index - deploy an index to a Vertex
        AI index endpoint

SYNOPSIS
    gcloud alpha ai index-endpoints deploy-index
        (INDEX_ENDPOINT : --region=REGION)
        --deployed-index-id=DEPLOYED_INDEX_ID --display-name=DISPLAY_NAME
        --index=INDEX [--allowed-issuers=[ALLOWED_ISSUERS,...]]
        [--audiences=[AUDIENCES,...]] [--deployment-group=DEPLOYMENT_GROUP]
        [--deployment-tier=DEPLOYMENT_TIER] [--enable-access-logging]
        [--machine-type=MACHINE_TYPE] [--max-replica-count=MAX_REPLICA_COUNT]
        [--min-replica-count=MIN_REPLICA_COUNT]
        [--psc-automation-configs=[network=NETWORK],[project-id=PROJECT-ID]]
        [--reserved-ip-ranges=[RESERVED_IP_RANGES,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai index-endpoints describe

```text
NAME
    gcloud alpha ai index-endpoints describe - gets detailed index endpoint
        information about the given index endpoint id

SYNOPSIS
    gcloud alpha ai index-endpoints describe (INDEX_ENDPOINT : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai index-endpoints list

```text
NAME
    gcloud alpha ai index-endpoints list - lists the index endpoints of the
        given project and region

SYNOPSIS
    gcloud alpha ai index-endpoints list [--region=REGION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai index-endpoints mutate-deployed-index

```text
NAME
    gcloud alpha ai index-endpoints mutate-deployed-index - mutate an existing
        deployed index from a Vertex AI index endpoint

SYNOPSIS
    gcloud alpha ai index-endpoints mutate-deployed-index
        (INDEX_ENDPOINT : --region=REGION)
        --deployed-index-id=DEPLOYED_INDEX_ID
        [--allowed-issuers=[ALLOWED_ISSUERS,...]] [--audiences=[AUDIENCES,...]]
        [--deployment-group=DEPLOYMENT_GROUP] [--enable-access-logging]
        [--machine-type=MACHINE_TYPE] [--max-replica-count=MAX_REPLICA_COUNT]
        [--min-replica-count=MIN_REPLICA_COUNT]
        [--reserved-ip-ranges=[RESERVED_IP_RANGES,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai index-endpoints undeploy-index

```text
NAME
    gcloud alpha ai index-endpoints undeploy-index - undeploy an index from a
        Vertex AI index endpoint

SYNOPSIS
    gcloud alpha ai index-endpoints undeploy-index
        (INDEX_ENDPOINT : --region=REGION)
        --deployed-index-id=DEPLOYED_INDEX_ID [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai index-endpoints update

```text
NAME
    gcloud alpha ai index-endpoints update - update an Vertex AI index endpoint

SYNOPSIS
    gcloud alpha ai index-endpoints update (INDEX_ENDPOINT : --region=REGION)
        [--description=DESCRIPTION] [--display-name=DISPLAY_NAME]
        [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud ai index-endpoints create` | `--display-name=DISPLAY_NAME` | REQUIRED FLAGS | Display name of the index endpoint. |
| `gcloud ai index-endpoints create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | Description of the index endpoint. |
| `gcloud ai index-endpoints create` | `--enable-private-service-connect` | OPTIONAL FLAGS | If true, expose the index endpoint via private service connect. |
| `gcloud ai index-endpoints create` | `--encryption-kms-key-name=ENCRYPTION_KMS_KEY_NAME` | OPTIONAL FLAGS | The Cloud KMS resource identifier of the customer managed encryption key used to protect a resource. |
| `gcloud ai index-endpoints create` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud ai index-endpoints create` | `--network=NETWORK` | OPTIONAL FLAGS | The Google Compute Engine network name to which the IndexEndpoint should be peered. |
| `gcloud ai index-endpoints create` | `--project-allowlist=[PROJECTS,...]` | OPTIONAL FLAGS | List of projects from which the forwarding rule will target the service attachment. |
| `gcloud ai index-endpoints create` | `--public-endpoint-enabled` | OPTIONAL FLAGS | If true, the deployed index will be accessible through public endpoint. |
| `gcloud ai index-endpoints create` | `--region=REGION` | OPTIONAL FLAGS | ID of the region or fully qualified identifier for the region. |
| `gcloud ai index-endpoints delete` | `INDEX_ENDPOINT` | POSITIONAL ARGUMENTS | ID of the index\_endpoint or fully qualified identifier for the index\_endpoint. |
| `gcloud ai index-endpoints delete` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the index\_endpoint. |
| `gcloud ai index-endpoints deploy-index` | `INDEX_ENDPOINT` | POSITIONAL ARGUMENTS | ID of the index\_endpoint or fully qualified identifier for the index\_endpoint. |
| `gcloud ai index-endpoints deploy-index` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the index\_endpoint. |
| `gcloud ai index-endpoints deploy-index` | `--deployed-index-id=DEPLOYED_INDEX_ID` | REQUIRED FLAGS | Id of the deployed index. |
| `gcloud ai index-endpoints deploy-index` | `--display-name=DISPLAY_NAME` | REQUIRED FLAGS | Display name of the deployed index. |
| `gcloud ai index-endpoints deploy-index` | `--index=INDEX` | REQUIRED FLAGS | ID of the index. |
| `gcloud ai index-endpoints deploy-index` | `--allowed-issuers=[ALLOWED_ISSUERS,...]` | OPTIONAL FLAGS | List of allowed JWT issuers for a deployed index. |
| `gcloud ai index-endpoints deploy-index` | `--audiences=[AUDIENCES,...]` | OPTIONAL FLAGS | List of JWT audiences that are allowed to access a deployed index. |
| `gcloud ai index-endpoints deploy-index` | `--deployment-group=DEPLOYMENT_GROUP` | OPTIONAL FLAGS | Deployment group can be no longer than 64 characters (eg:test, prod). |
| `gcloud ai index-endpoints deploy-index` | `--deployment-tier=DEPLOYMENT_TIER` | OPTIONAL FLAGS | The deployment tier that the deployed index is deployed to. |
| `gcloud ai index-endpoints deploy-index` | `--enable-access-logging` | OPTIONAL FLAGS | If true, online prediction access logs are sent to Cloud Logging. |
| `gcloud ai index-endpoints deploy-index` | `--machine-type=MACHINE_TYPE` | OPTIONAL FLAGS | The machine resources to be used for each node of this deployment. |
| `gcloud ai index-endpoints deploy-index` | `--max-replica-count=MAX_REPLICA_COUNT` | OPTIONAL FLAGS | Maximum number of machine replicas the deployed index will be always deployed on. |
| `gcloud ai index-endpoints deploy-index` | `--min-replica-count=MIN_REPLICA_COUNT` | OPTIONAL FLAGS | Minimum number of machine replicas the deployed index will be always deployed on. |
| `gcloud ai index-endpoints deploy-index` | `--psc-automation-configs=[network=NETWORK],[project-id=PROJECT-ID]` | OPTIONAL FLAGS | A pair of project-id and network the PSC index will be deployed to. |
| `gcloud ai index-endpoints deploy-index` | `--reserved-ip-ranges=[RESERVED_IP_RANGES,...]` | OPTIONAL FLAGS | List of reserved IP ranges deployed index will be deployed to. |
| `gcloud ai index-endpoints describe` | `INDEX_ENDPOINT` | POSITIONAL ARGUMENTS | ID of the index\_endpoint or fully qualified identifier for the index\_endpoint. |
| `gcloud ai index-endpoints describe` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the index\_endpoint. |
| `gcloud ai index-endpoints list` | `--region=REGION` | FLAGS | ID of the region or fully qualified identifier for the region. |
| `gcloud ai index-endpoints list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud ai index-endpoints list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud ai index-endpoints list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud ai index-endpoints list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud ai index-endpoints list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud ai index-endpoints mutate-deployed-index` | `INDEX_ENDPOINT` | POSITIONAL ARGUMENTS | ID of the index\_endpoint or fully qualified identifier for the index\_endpoint. |
| `gcloud ai index-endpoints mutate-deployed-index` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the index\_endpoint. |
| `gcloud ai index-endpoints mutate-deployed-index` | `--deployed-index-id=DEPLOYED_INDEX_ID` | REQUIRED FLAGS | Id of the deployed index. |
| `gcloud ai index-endpoints mutate-deployed-index` | `--allowed-issuers=[ALLOWED_ISSUERS,...]` | OPTIONAL FLAGS | List of allowed JWT issuers for a deployed index. |
| `gcloud ai index-endpoints mutate-deployed-index` | `--audiences=[AUDIENCES,...]` | OPTIONAL FLAGS | List of JWT audiences that are allowed to access a deployed index. |
| `gcloud ai index-endpoints mutate-deployed-index` | `--deployment-group=DEPLOYMENT_GROUP` | OPTIONAL FLAGS | Deployment group can be no longer than 64 characters (eg:test, prod). |
| `gcloud ai index-endpoints mutate-deployed-index` | `--enable-access-logging` | OPTIONAL FLAGS | If true, online prediction access logs are sent to Cloud Logging. |
| `gcloud ai index-endpoints mutate-deployed-index` | `--machine-type=MACHINE_TYPE` | OPTIONAL FLAGS | The machine resources to be used for each node of this deployment. |
| `gcloud ai index-endpoints mutate-deployed-index` | `--max-replica-count=MAX_REPLICA_COUNT` | OPTIONAL FLAGS | Maximum number of machine replicas the deployed index will be always deployed on. |
| `gcloud ai index-endpoints mutate-deployed-index` | `--min-replica-count=MIN_REPLICA_COUNT` | OPTIONAL FLAGS | Minimum number of machine replicas the deployed index will be always deployed on. |
| `gcloud ai index-endpoints mutate-deployed-index` | `--reserved-ip-ranges=[RESERVED_IP_RANGES,...]` | OPTIONAL FLAGS | List of reserved IP ranges deployed index will be deployed to. |
| `gcloud ai index-endpoints undeploy-index` | `INDEX_ENDPOINT` | POSITIONAL ARGUMENTS | ID of the index\_endpoint or fully qualified identifier for the index\_endpoint. |
| `gcloud ai index-endpoints undeploy-index` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the index\_endpoint. |
| `gcloud ai index-endpoints undeploy-index` | `--deployed-index-id=DEPLOYED_INDEX_ID` | REQUIRED FLAGS | Id of the deployed index. |
| `gcloud ai index-endpoints update` | `INDEX_ENDPOINT` | POSITIONAL ARGUMENTS | ID of the index\_endpoint or fully qualified identifier for the index\_endpoint. |
| `gcloud ai index-endpoints update` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the index\_endpoint. |
| `gcloud ai index-endpoints update` | `--description=DESCRIPTION` | FLAGS | Description of the index endpoint. |
| `gcloud ai index-endpoints update` | `--display-name=DISPLAY_NAME` | FLAGS | Display name of the index endpoint. |
| `gcloud ai index-endpoints update` | `--update-labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to update. |
| `gcloud ai index-endpoints update` | `--clear-labels` | FLAGS | Remove all labels. |
| `gcloud ai index-endpoints update` | `--remove-labels=[KEY,...]` | FLAGS | List of label keys to remove. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-26) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `deploy-index` / `mutate-deployed-index` / `undeploy-index` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) are written as placeholders (`INDEX_ENDPOINT_ID`, `INDEX_ID`), also in their descriptions.
- Corrected from the official docs (labels examples in flag descriptions): the `--clear-labels` examples in the flag descriptions of `gcloud ai index-endpoints update` (added: `INDEX_ENDPOINT_ID --region=REGION --project=PROJECT_ID`) give only the command and the labels flags, without the resource and the arguments that the SYNOPSIS requires (they are the common labels help of gcloud); the examples here add them as the SYNOPSIS placeholders, plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property. Replace them with your values.
- Corrected from the official docs: the `create` example in `gcloud help` passes `--network=projects/123/global/networks/test-network`, a fixed project number and network name that `--project=PROJECT_ID` does not change (it sets where the index endpoint is created), so this page writes `projects/PROJECT_NUMBER/global/networks/NETWORK` in the example and its description (Adapted). The `--network` description on this page gives no format; the `network` field of `GoogleCloudAiplatformV1IndexEndpoint` in the Discovery document of the Agent Platform API (`aiplatform` v1, https://aiplatform.googleapis.com/$discovery/rest?version=v1, retrieved 2026-11-14) gives "Format (https://cloud.google.com/compute/docs/reference/rest/v1/networks/insert): `projects/{project}/global/networks/{network}`. Where {project} is a project number, as in '12345', and {network} is network name." Replace `PROJECT_NUMBER` with the number of the project that has the VPC network and `NETWORK` with its name.
- Corrected from the official docs: the `deploy-index`, `mutate-deployed-index` and `undeploy-index` examples pass `--deployed-index-id=deployed-index-345` and `--deployed-index-id=deployed-index-123`, but the `id` field of `GoogleCloudAiplatformV1DeployedIndex` in the Discovery document of the Agent Platform API (`aiplatform` v1, https://aiplatform.googleapis.com/$discovery/rest?version=v1, retrieved 2026-11-14) says "The ID can be up to 128 characters long and must start with a letter and only contain letters, numbers, and underscores."; this page writes `deployed_index_345` in the `deploy-index` example (the ID that it creates) and the placeholder `DEPLOYED_INDEX_ID` in the `mutate-deployed-index` and `undeploy-index` examples (an existing deployed index), in the examples and their descriptions (Adapted). The value of `DEPLOYED_INDEX_ID` is the `deployedIndexes[].id` in the output of `gcloud ai index-endpoints describe`. The `--display-name` value is left as it is.
- Corrected from the official docs: the `mutate-deployed-index` example passes `--allowed-issuers=issuer1,issuer2`, while the `--allowed-issuers` description on this page says "Each entry must be a valid Google service account, in the following format: service-account-name@project-id.iam.gserviceaccount.com"; this page writes `--allowed-issuers=SERVICE_ACCOUNT_NAME_1@PROJECT_ID.iam.gserviceaccount.com,SERVICE_ACCOUNT_NAME_2@PROJECT_ID.iam.gserviceaccount.com` in the example, and the same two service accounts in its description (Adapted). Replace them with the service accounts whose JWTs the deployed index accepts.
- Corrected from the official docs: the `update` example ("To update display name of index endpoint 123 under project example in region us-central1") omits the `INDEX_ENDPOINT` positional argument, which the SYNOPSIS requires (`(INDEX_ENDPOINT : --region=REGION)`; gcloud 593.0.0: "argument --region: INDEX_ENDPOINT must be specified."). This page writes `gcloud ai index-endpoints update INDEX_ENDPOINT_ID --display-name=new-name --project=PROJECT_ID --region=us-central1` in the example, and "index endpoint INDEX_ENDPOINT_ID under project PROJECT_ID" in its description (Adapted); the example already passes `--region` and `--project`.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/ai/index-endpoints (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
