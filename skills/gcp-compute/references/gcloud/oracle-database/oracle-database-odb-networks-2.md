---
source: https://docs.cloud.google.com/sdk/gcloud/reference/oracle-database/odb-networks
---

# gcloud oracle-database odb-networks (part 2/2)

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud oracle-database odb-networks odb-subnets update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ODB_NETWORK_ID`, `ODB_SUBNET_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud oracle-database odb-networks odb-subnets update - update labels of
        an OdbSubnet

SYNOPSIS
    gcloud oracle-database odb-networks odb-subnets update
        (ODB_SUBNET : --location=LOCATION --odb-network=ODB_NETWORK) [--async]
        [--request-id=REQUEST_ID]
        [--labels=[LABELS,...]
          | --update-labels=[UPDATE_LABELS,...] --clear-labels
          | --remove-labels=REMOVE_LABELS] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update labels of an OdbSubnet. Only labels can be updated on this resource;
    use --update-labels, --remove-labels or --clear-labels to manage them.

EXAMPLES
    To add or update labels on an OdbSubnet with id ODB_SUBNET_ID in the
    location us-east4, run:

        $ gcloud oracle-database odb-networks odb-subnets update \
            ODB_SUBNET_ID --odb-network=ODB_NETWORK_ID --location=us-east4 \
            --update-labels=env=prod,team=oasis \
            --project=PROJECT_ID

    To remove the label team from the OdbSubnet, run:

        $ gcloud oracle-database odb-networks odb-subnets update \
            ODB_SUBNET_ID --odb-network=ODB_NETWORK_ID --location=us-east4 \
            --remove-labels=team \
            --project=PROJECT_ID

    To clear all labels from the OdbSubnet, run:

        $ gcloud oracle-database odb-networks odb-subnets update \
            ODB_SUBNET_ID --odb-network=ODB_NETWORK_ID --location=us-east4 \
            --clear-labels \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     OdbSubnet resource - Identifier. The name of the OdbSubnet resource in the
     following format:
     projects/{project}/locations/{location}/odbNetworks/{odb_network}/odbSubnets/{odb_subnet}
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument odb_subnet on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ODB_SUBNET
          ID of the odbSubnet or fully qualified identifier for the odbSubnet.

          To set the odb_subnet attribute:
          + provide the argument odb_subnet on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the odbSubnet resource.

          To set the location attribute:
          + provide the argument odb_subnet on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --odb-network=ODB_NETWORK
          The odbNetwork id of the odbSubnet resource.

          To set the odb-network attribute:
          + provide the argument odb_subnet on the command line with a fully
            specified name;
          + provide the argument --odb-network on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --request-id=REQUEST_ID
        An optional ID to identify the request. This value is used to identify
        duplicate requests. If you make a request with the same request ID and
        the original request is still in progress or completed, the server
        ignores the second request. This prevents clients from accidentally
        creating duplicate commitments.

        The request ID must be a valid UUID with the exception that zero UUID
        is not supported (00000000-0000-0000-0000-000000000000).

     Update labels.

     At most one of these can be specified:

       --labels=[LABELS,...]
          Set labels to new value. Labels or tags associated with the resource.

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
            Update labels value or add key value pair. Labels or tags
            associated with the resource.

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

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the oracledatabase/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/oracle/database/docs
```

### gcloud oracle-database odb-networks update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NETWORK_ATTACHMENT_ID`, `ODB_NETWORK_ID`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud oracle-database odb-networks update - update an OdbNetwork

SYNOPSIS
    gcloud oracle-database odb-networks update
        (ODB_NETWORK : --location=LOCATION) [--async] [--request-id=REQUEST_ID]
        [--clear-service-connectivity-config
          --region=REGION --clear-psc-interface-config-network-attachment
          | --psc-interface-config-network-attachment=PSC_INTERFACE_CONFIG_NETWORK_ATTACHMENT]
        [--labels=[LABELS,...]
          | --update-labels=[UPDATE_LABELS,...] --clear-labels
          | --remove-labels=REMOVE_LABELS] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update an OdbNetwork. Only setting or clearing service_connectivity_config
    and updating labels are supported; an existing network attachment cannot be
    changed directly.

EXAMPLES
    To set the Private Service Connect interface network attachment on an
    OdbNetwork with id ODB_NETWORK_ID in the location us-east4, run:

        $ gcloud oracle-database odb-networks update ODB_NETWORK_ID \
            --location=us-east4 \
            --psc-interface-config-network-attachment=projects/PROJECT_ID/regions/us-east4/networkAttachments/NETWORK_ATTACHMENT_ID \
            --project=PROJECT_ID

    To remove the service connectivity configuration from an OdbNetwork with id
    ODB_NETWORK_ID in the location us-east4, run:

        $ gcloud oracle-database odb-networks update ODB_NETWORK_ID \
            --location=us-east4 --clear-service-connectivity-config \
            --project=PROJECT_ID

    To add or update labels on an OdbNetwork with id ODB_NETWORK_ID in the
    location us-east4, run:

        $ gcloud oracle-database odb-networks update ODB_NETWORK_ID \
            --location=us-east4 --update-labels=env=prod,team=oasis \
            --project=PROJECT_ID

    To remove the label team from the OdbNetwork, run:

        $ gcloud oracle-database odb-networks update ODB_NETWORK_ID \
            --location=us-east4 --remove-labels=team \
            --project=PROJECT_ID

    To clear all labels from the OdbNetwork, run:

        $ gcloud oracle-database odb-networks update ODB_NETWORK_ID \
            --location=us-east4 --clear-labels \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     OdbNetwork resource - Identifier. The name of the OdbNetwork resource in
     the following format:
     projects/{project}/locations/{region}/odbNetworks/{odb_network} The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument odb_network on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ODB_NETWORK
          ID of the odbNetwork or fully qualified identifier for the
          odbNetwork.

          To set the odb_network attribute:
          + provide the argument odb_network on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the odbNetwork resource.

          To set the location attribute:
          + provide the argument odb_network on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --request-id=REQUEST_ID
        An optional ID to identify the request. This value is used to identify
        duplicate requests. If you make a request with the same request ID and
        the original request is still in progress or completed, the server
        ignores the second request. This prevents clients from accidentally
        creating duplicate commitments.

        The request ID must be a valid UUID with the exception that zero UUID
        is not supported (00000000-0000-0000-0000-000000000000).

     Configuration to enable the service (Oracledatabase@Google Cloud) to
     establish connectivity to the database.

     This should be specified if you intend to associate this OdbNetwork with a
     DatabaseConnection resource to ExecuteSQL on the database, or to create a
     ServiceIntegration with the Database.

     Please don't specify it otherwise to avoid complicating the network setup.

     --clear-service-connectivity-config
        Set odbNetwork.serviceConnectivityConfig back to default value.

     Configuration for a Private Service Connect (PSC) interface used by
     Oracledatabase@Google Cloud to establish private connectivity to the
     database.

     All arguments needed to update psc_interface_config_network_attachment.

     --region=REGION
        The region id of the networkAttachment resource.

        To set the region attribute:
        * provide the argument --current on the command line with a fully
          specified name;
        * provide the argument --region on the command line.

     Update psc_interface_config_network_attachment.

     At most one of these can be specified:

       --clear-psc-interface-config-network-attachment
          Clear psc_interface_config_network_attachment value and set to null.

       NetworkAttachment resource - Set psc_interface_config_network_attachment
       to new value.

       The resource name of the Network Attachment that Oracledatabase@Google
       Cloud will use to establish private connectivity to the database via a
       Private Service Connect Interface (PSC-I). Format:
       projects/{project}/regions/{region}/networkAttachments/{network_attachment}
       This represents a Cloud resource. (NOTE) Some attributes are not given
       arguments in this group but can be set in other ways.

       To set the project attribute:
        + provide the argument --psc-interface-config-network-attachment on
          the command line with a fully specified name;
        + provide the argument --project on the command line;
        + set the property core/project.

       To set the region attribute:
        + provide the argument --psc-interface-config-network-attachment on
          the command line with a fully specified name;
        + provide the argument --region on the command line.

       --psc-interface-config-network-attachment=PSC_INTERFACE_CONFIG_NETWORK_ATTACHMENT
          ID of the networkAttachment or fully qualified identifier for the
          networkAttachment.

          To set the network-attachment attribute:
          + provide the argument --psc-interface-config-network-attachment on
            the command line.

     Update labels.

     At most one of these can be specified:

       --labels=[LABELS,...]
          Set labels to new value. Labels or tags associated with the resource.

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
            Update labels value or add key value pair. Labels or tags
            associated with the resource.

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

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the oracledatabase/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/oracle/database/docs
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud oracle-database odb-networks odb-subnets update` | `ODB_SUBNET` | POSITIONAL ARGUMENTS | ID of the odbSubnet or fully qualified identifier for the odbSubnet. |
| `gcloud oracle-database odb-networks odb-subnets update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the odbSubnet resource. |
| `gcloud oracle-database odb-networks odb-subnets update` | `--odb-network=ODB_NETWORK` | POSITIONAL ARGUMENTS | The odbNetwork id of the odbSubnet resource. |
| `gcloud oracle-database odb-networks odb-subnets update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud oracle-database odb-networks odb-subnets update` | `--request-id=REQUEST_ID` | FLAGS | An optional ID to identify the request. |
| `gcloud oracle-database odb-networks odb-subnets update` | `--labels=[LABELS,...]` | FLAGS | Set labels to new value. |
| `gcloud oracle-database odb-networks odb-subnets update` | `--update-labels=[UPDATE_LABELS,...]` | FLAGS | Update labels value or add key value pair. |
| `gcloud oracle-database odb-networks odb-subnets update` | `--clear-labels` | FLAGS | Clear labels value and set to empty map. |
| `gcloud oracle-database odb-networks odb-subnets update` | `--remove-labels=REMOVE_LABELS` | FLAGS | Remove existing value from map labels. |
| `gcloud oracle-database odb-networks update` | `ODB_NETWORK` | POSITIONAL ARGUMENTS | ID of the odbNetwork or fully qualified identifier for the odbNetwork. |
| `gcloud oracle-database odb-networks update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the odbNetwork resource. |
| `gcloud oracle-database odb-networks update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud oracle-database odb-networks update` | `--request-id=REQUEST_ID` | FLAGS | An optional ID to identify the request. |
| `gcloud oracle-database odb-networks update` | `--clear-service-connectivity-config` | FLAGS | Set odbNetwork.serviceConnectivityConfig back to default value. |
| `gcloud oracle-database odb-networks update` | `--region=REGION` | FLAGS | The region id of the networkAttachment resource. |
| `gcloud oracle-database odb-networks update` | `--clear-psc-interface-config-network-attachment` | FLAGS | Clear psc\_interface\_config\_network\_attachment value and set to null. |
| `gcloud oracle-database odb-networks update` | `--psc-interface-config-network-attachment=PSC_INTERFACE_CONFIG_NETWORK_ATTACHMENT` | FLAGS | ID of the networkAttachment or fully qualified identifier for the networkAttachment. |
| `gcloud oracle-database odb-networks update` | `--labels=[LABELS,...]` | FLAGS | Set labels to new value. |
| `gcloud oracle-database odb-networks update` | `--update-labels=[UPDATE_LABELS,...]` | FLAGS | Update labels value or add key value pair. |
| `gcloud oracle-database odb-networks update` | `--clear-labels` | FLAGS | Clear labels value and set to empty map. |
| `gcloud oracle-database odb-networks update` | `--remove-labels=REMOVE_LABELS` | FLAGS | Remove existing value from map labels. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`NETWORK_ATTACHMENT_ID`, `ODB_NETWORK_ID`, `ODB_SUBNET_ID`), also in their descriptions.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/oracle-database/odb-networks (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
