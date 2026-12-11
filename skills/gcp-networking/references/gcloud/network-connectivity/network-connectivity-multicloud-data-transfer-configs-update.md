---
source: https://docs.cloud.google.com/sdk/gcloud/reference/network-connectivity/multicloud-data-transfer-configs/update
---

# gcloud network-connectivity multicloud-data-transfer-configs update

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud network-connectivity multicloud-data-transfer-configs update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud network-connectivity multicloud-data-transfer-configs update -
        update a multicloudDataTransferConfig

SYNOPSIS
    gcloud network-connectivity multicloud-data-transfer-configs update
        (MULTICLOUD_DATA_TRANSFER_CONFIG : --location=LOCATION) [--async]
        [--description=DESCRIPTION] [--etag=ETAG] [--request-id=REQUEST_ID]
        [--labels=[LABELS,...]
          | --update-labels=[UPDATE_LABELS,...] --clear-labels
          | --remove-labels=REMOVE_LABELS]
        [--services=[SERVICES,...]
          | --update-services=[UPDATE_SERVICES,...] --clear-services
          | --remove-services=REMOVE_SERVICES] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a multicloudDataTransferConfig

EXAMPLES
    To update the multicloudDataTransferConfig, run:

    $ gcloud network-connectivity multicloud-data-transfer-configs \        update config-1 --location=europe-west1 \
        --description="Multicloud Data Transfer Config description updated" --update-services=cloud-run \
        --project=PROJECT_ID

POSITIONAL ARGUMENTS
     MulticloudDataTransferConfig resource - Identifier. The name of the
     MulticloudDataTransferConfig resource. Format:
     projects/{project}/locations/{location}/multicloudDataTransferConfigs/{multicloud_data_transfer_config}.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument multicloud_data_transfer_config on the command
        line with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       MULTICLOUD_DATA_TRANSFER_CONFIG
          ID of the multicloudDataTransferConfig or fully qualified identifier
          for the multicloudDataTransferConfig.

          To set the multicloud_data_transfer_config attribute:
          + provide the argument multicloud_data_transfer_config on the
            command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the multicloudDataTransferConfig resource.

          To set the location attribute:
          + provide the argument multicloud_data_transfer_config on the
            command line with a fully specified name;
          + provide the argument --location on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --description=DESCRIPTION
        A description of this resource.

     --etag=ETAG
        The etag is computed by the server, and might be sent with update and
        delete requests so that the client has an up-to-date value before
        proceeding.

     --request-id=REQUEST_ID
        A request ID to identify requests. Specify a unique request ID so that
        if you must retry your request, the server can ignore the request if it
        has already been completed. The server waits for at least 60 minutes
        since the first request.

        For example, consider a situation where you make an initial request and
        the request times out. If you make the request again with the same
        request ID, the server can check if original operation with the same
        request ID was received, and if so, can ignore the second request. This
        prevents clients from accidentally creating duplicate
        MulticloudDataTransferConfig resources.

        The request ID must be a valid UUID with the exception that zero UUID
        (00000000-0000-0000-0000-000000000000) isn't supported.

     Update labels.

     At most one of these can be specified:

       --labels=[LABELS,...]
          Set labels to new value. User-defined labels.

           KEY
              Keys must start with a lowercase character and contain only
              hyphens (-), underscores (_), lowercase characters, and numbers.

           VALUE
              Values must contain only hyphens (-), underscores (_), lowercase
              characters, and numbers.

          Shorthand Example:

              --labels=string=string

          JSON Example:

              --labels='{"string": "string"}'

          File Example:

              --labels=path_to_file.(yaml|json)

       Or at least one of these can be specified:

         --update-labels=[UPDATE_LABELS,...]
            Update labels value or add key value pair. User-defined labels.

             KEY
                Keys must start with a lowercase character and contain only
                hyphens (-), underscores (_), lowercase characters, and
                numbers.

             VALUE
                Values must contain only hyphens (-), underscores (_),
                lowercase characters, and numbers.

            Shorthand Example:

                --update-labels=string=string

            JSON Example:

                --update-labels='{"string": "string"}'

            File Example:

                --update-labels=path_to_file.(yaml|json)

         At most one of these can be specified:

           --clear-labels
              Clear labels value and set to empty map.

           --remove-labels=REMOVE_LABELS
              Remove existing value from map labels. Sets remove_labels value.

              Shorthand Example:

                  --remove-labels=string,string

              JSON Example:

                  --remove-labels=["string"]

              File Example:

                  --remove-labels=path_to_file.(yaml|json)

     Update services.

     At most one of these can be specified:

       --services=[SERVICES,...]
          Set services to new value. Maps services to their current or planned
          states. Service names are keys, and the associated values describe
          the state of the service. If a state change is expected, the value is
          either ADDING or DELETING, depending on the actions taken.

          Sample output: "services": { "big-query": { "states": [ {
          "effectiveTime": "2024-12-12T08:00:00Z" "state": "ADDING", }, ] },
          "cloud-storage": { "states": [ { "state": "ACTIVE", } ] } }.

           KEY
              Sets KEY value.

           VALUE
              Sets VALUE value.

          Shorthand Example:

              --services=string

          JSON Example:

              --services='{"string": {}}'

          File Example:

              --services=path_to_file.(yaml|json)

       Or at least one of these can be specified:

         --update-services=[UPDATE_SERVICES,...]
            Update services value or add key value pair. Maps services to their
            current or planned states. Service names are keys, and the
            associated values describe the state of the service. If a state
            change is expected, the value is either ADDING or DELETING,
            depending on the actions taken.

            Sample output: "services": { "big-query": { "states": [ {
            "effectiveTime": "2024-12-12T08:00:00Z" "state": "ADDING", }, ] },
            "cloud-storage": { "states": [ { "state": "ACTIVE", } ] } }.

             KEY
                Sets KEY value.

             VALUE
                Sets VALUE value.

            Shorthand Example:

                --update-services=string

            JSON Example:

                --update-services='{"string": {}}'

            File Example:

                --update-services=path_to_file.(yaml|json)

         At most one of these can be specified:

           --clear-services
              Clear services value and set to empty map.

           --remove-services=REMOVE_SERVICES
              Remove existing value from map services. Sets remove_services
              value.

              Shorthand Example:

                  --remove-services=string,string

              JSON Example:

                  --remove-services=["string"]

              File Example:

                  --remove-services=path_to_file.(yaml|json)

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the networkconnectivity/v1 API. The full documentation
    for this API can be found at:
    https://cloud.google.com/network-connectivity/docs/reference/networkconnectivity/rest

NOTES
    This variant is also available:

        $ gcloud beta network-connectivity \
            multicloud-data-transfer-configs update
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined and the corrections listed in Notes are applied.

```bash
gcloud network-connectivity multicloud-data-transfer-configs update config-1 \
    --location=europe-west1 \
    --description="Multicloud Data Transfer Config description updated" \
    --update-services=cloud-run \
    --project=PROJECT_ID
```

### gcloud beta network-connectivity multicloud-data-transfer-configs update

```text
NAME
    gcloud beta network-connectivity multicloud-data-transfer-configs update -
        update multicloudDataTransferConfigs

SYNOPSIS
    gcloud beta network-connectivity multicloud-data-transfer-configs update
        (MULTICLOUD_DATA_TRANSFER_CONFIG : --location=LOCATION) [--async]
        [--description=DESCRIPTION] [--etag=ETAG] [--request-id=REQUEST_ID]
        [--labels=[LABELS,...]
          | --update-labels=[UPDATE_LABELS,...] --clear-labels
          | --remove-labels=REMOVE_LABELS]
        [--services=[SERVICES,...]
          | --update-services=[UPDATE_SERVICES,...] --clear-services
          | --remove-services=REMOVE_SERVICES] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud network-connectivity multicloud-data-transfer-configs update` | `MULTICLOUD_DATA_TRANSFER_CONFIG` | POSITIONAL ARGUMENTS | ID of the multicloudDataTransferConfig or fully qualified identifier for the multicloudDataTransferConfig. |
| `gcloud network-connectivity multicloud-data-transfer-configs update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the multicloudDataTransferConfig resource. |
| `gcloud network-connectivity multicloud-data-transfer-configs update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud network-connectivity multicloud-data-transfer-configs update` | `--description=DESCRIPTION` | FLAGS | A description of this resource. |
| `gcloud network-connectivity multicloud-data-transfer-configs update` | `--etag=ETAG` | FLAGS | The etag is computed by the server, and might be sent with update and delete requests so that the client has an up-to-date value before proceeding. |
| `gcloud network-connectivity multicloud-data-transfer-configs update` | `--request-id=REQUEST_ID` | FLAGS | A request ID to identify requests. |
| `gcloud network-connectivity multicloud-data-transfer-configs update` | `--labels=[LABELS,...]` | FLAGS | Set labels to new value. |
| `gcloud network-connectivity multicloud-data-transfer-configs update` | `--update-labels=[UPDATE_LABELS,...]` | FLAGS | Update labels value or add key value pair. |
| `gcloud network-connectivity multicloud-data-transfer-configs update` | `--clear-labels` | FLAGS | Clear labels value and set to empty map. |
| `gcloud network-connectivity multicloud-data-transfer-configs update` | `--remove-labels=REMOVE_LABELS` | FLAGS | Remove existing value from map labels. |
| `gcloud network-connectivity multicloud-data-transfer-configs update` | `--services=[SERVICES,...]` | FLAGS | Set services to new value. |
| `gcloud network-connectivity multicloud-data-transfer-configs update` | `--update-services=[UPDATE_SERVICES,...]` | FLAGS | Update services value or add key value pair. |
| `gcloud network-connectivity multicloud-data-transfer-configs update` | `--clear-services` | FLAGS | Clear services value and set to empty map. |
| `gcloud network-connectivity multicloud-data-transfer-configs update` | `--remove-services=REMOVE_SERVICES` | FLAGS | Remove existing value from map services. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/network-connectivity/multicloud-data-transfer-configs/update (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
