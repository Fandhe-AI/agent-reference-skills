---
source: https://docs.cloud.google.com/sdk/gcloud/reference/redis/clusters/add-cluster-endpoints
---

# gcloud redis clusters add-cluster-endpoints

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud redis clusters add-cluster-endpoints

Adapted (not in the official docs): in this help text, the `add-cluster-endpoints` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CLUSTER_ID`), and adds `--region=REGION`, which the SYNOPSIS requires; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud redis clusters add-cluster-endpoints - add more cluster endpoints

SYNOPSIS
    gcloud redis clusters add-cluster-endpoints (CLUSTER : --region=REGION)
        --cluster-endpoint=[psc-connection=PSC-CONNECTION] [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This is required to enable multi-vpc for Redis cluster.

    To add one cluster endpoint to an existing Redis cluster, two PSC
    connections MUST be added as a pair: one for the Redis cluster's discovery
    service attachment and the other for the additional service attachment.

    Multiple cluster endpoints COULD be added simultaneously.

    This command can fail for the following reasons:
      o The cluster specified does not exist.
      o The number of connections provided to a cluster endpoint are not in
        pairs.
      o One of the connections is not found.

EXAMPLES
    To connect redis cluster to one additional VPC, run:

        $ gcloud redis clusters add-cluster-endpoints CLUSTER_ID \
            add-cluster-endpoints \
            --cluster-endpoint='["psc-connection":[{"psc-connection-id":"$ID","address":"$IP","network":"projects/$PROJECT/global/networks/$NETWORK","forwarding-rule":"projects/$PROJECT/regions/us-east1/forwardingRules/$FR_NAME","service-attachment":"projects/$PROJECT/regions/$REGION/serviceAttachments/$SA_NAME"},{$ADDITIONAL_PSC_CONNECTION}]]' \
            --cluster_endpoint=$ADDITIONAL_CLUSTER_ENDPOINT \
            $PSCConnectionID SHOULD be extracted from forwarding rules. \
            E.g. 75311697652483351 \
            --project=PROJECT_ID \
            --region=REGION

POSITIONAL ARGUMENTS
     Cluster resource - Arguments and flags that specify the Memorystore Redis
     cluster you want to update. The arguments in this group can be used to
     specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument cluster on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CLUSTER
          ID of the cluster or fully qualified identifier for the cluster.

          To set the cluster attribute:
          + provide the argument cluster on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          The name of the Redis region of the cluster. Overrides the default
          redis/region property value for this command invocation.

          To set the region attribute:
          + provide the argument cluster on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + set the property redis/region.

REQUIRED FLAGS
     --cluster-endpoint=[psc-connection=PSC-CONNECTION]
        Required, Resource details of a redis cluster endpoint.

         psc-connection
            Sets psc-connection value.

             address
                Sets address value.

             forwarding-rule
                Sets forwarding-rule value.

             network
                Sets network value.

             psc-connection-id
                Sets psc-connection-id value.

             service-attachment
                Sets service-attachment value.

        Shorthand Example:

            --cluster-endpoint=psc-connection=[{address=string,forwarding-rule=string,network=string,psc-connection-id=string,service-attachment=string}] --cluster-endpoint=psc-connection=[{address=string,forwarding-rule=string,network=string,psc-connection-id=string,service-attachment=string}]

        JSON Example:

            --cluster-endpoint='[{"psc-connection": [{"address": "string", "forwarding-rule": "string", "network": "string", "psc-connection-id": "string", "service-attachment": "string"}]}]'

        File Example:

            --cluster-endpoint=path_to_file.(yaml|json)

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

API REFERENCE
    This command uses the redis/v1 API. The full documentation for this API can
    be found at: https://cloud.google.com/memorystore/docs/redis/

NOTES
    These variants are also available:

        $ gcloud alpha redis clusters add-cluster-endpoints

        $ gcloud beta redis clusters add-cluster-endpoints
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined and the corrections listed in Notes are applied.

```bash
gcloud redis clusters add-cluster-endpoints CLUSTER_ID \
    --region=us-east1 \
    --cluster-endpoint='[{"psc-connection": [{"psc-connection-id": "PSC_CONNECTION_ID", "address": "IP_ADDRESS", "network": "projects/PROJECT_ID/global/networks/NETWORK", "forwarding-rule": "projects/PROJECT_ID/regions/us-east1/forwardingRules/FORWARDING_RULE", "service-attachment": "projects/PROJECT_ID/regions/us-east1/serviceAttachments/SERVICE_ATTACHMENT"}, {"psc-connection-id": "ADDITIONAL_PSC_CONNECTION_ID", "address": "ADDITIONAL_IP_ADDRESS", "network": "projects/PROJECT_ID/global/networks/NETWORK", "forwarding-rule": "projects/PROJECT_ID/regions/us-east1/forwardingRules/ADDITIONAL_FORWARDING_RULE", "service-attachment": "projects/PROJECT_ID/regions/us-east1/serviceAttachments/ADDITIONAL_SERVICE_ATTACHMENT"}]}]' \
    --project=PROJECT_ID
```

### gcloud beta redis clusters add-cluster-endpoints

```text
NAME
    gcloud beta redis clusters add-cluster-endpoints - add more cluster
        endpoints

SYNOPSIS
    gcloud beta redis clusters add-cluster-endpoints
        (CLUSTER : --region=REGION)
        --cluster-endpoint=[psc-connection=PSC-CONNECTION] [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha redis clusters add-cluster-endpoints

```text
NAME
    gcloud alpha redis clusters add-cluster-endpoints - add more cluster
        endpoints

SYNOPSIS
    gcloud alpha redis clusters add-cluster-endpoints
        (CLUSTER : --region=REGION)
        --cluster-endpoint=[psc-connection=PSC-CONNECTION] [--async]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud redis clusters add-cluster-endpoints` | `CLUSTER` | POSITIONAL ARGUMENTS | ID of the cluster or fully qualified identifier for the cluster. |
| `gcloud redis clusters add-cluster-endpoints` | `--region=REGION` | POSITIONAL ARGUMENTS | The name of the Redis region of the cluster. |
| `gcloud redis clusters add-cluster-endpoints` | `--cluster-endpoint=[psc-connection=PSC-CONNECTION]` | REQUIRED FLAGS | Required, Resource details of a redis cluster endpoint. |
| `gcloud redis clusters add-cluster-endpoints` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `add-cluster-endpoints` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`CLUSTER_ID`), also in their descriptions. Examples that omit the `--region` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--region=REGION`.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the example repeats the subcommand (`add-cluster-endpoints my-redis-cluster add-cluster-endpoints`), passes a value that is not valid JSON (`["psc-connection":[...]]`, a key inside an array), repeats the flag as `--cluster_endpoint`, and ends with the sentence "$PSCConnectionID SHOULD be extracted from forwarding rules. E.g. 75311697652483351" inside the command; the runnable form passes one cluster endpoint in the JSON form of the flag description (`[{"psc-connection": [{...}, {...}]}]`) with the two PSC connections the DESCRIPTION requires as a pair (one for the discovery service attachment, `SERVICE_ATTACHMENT`, and one for the additional service attachment, `ADDITIONAL_SERVICE_ATTACHMENT`; the example writes the second as `{$ADDITIONAL_PSC_CONNECTION}`), upper-case placeholders and `--region=us-east1` (the region of the forwarding rule in the example). The PSC connection ID is taken from the forwarding rule, as the example says.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/redis/clusters/add-cluster-endpoints (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
