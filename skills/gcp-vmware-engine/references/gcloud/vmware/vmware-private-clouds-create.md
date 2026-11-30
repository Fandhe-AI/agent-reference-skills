---
source: https://docs.cloud.google.com/sdk/gcloud/reference/vmware/private-clouds/create
---

# gcloud vmware private-clouds create

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud vmware private-clouds create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CLUSTER_ID`, `VMWARE_ENGINE_NETWORK_ID`), and adds `--location=LOCATION`, which the SYNOPSIS requires, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud vmware private-clouds create - create a VMware Engine private cloud

SYNOPSIS
    gcloud vmware private-clouds create (PRIVATE_CLOUD : --location=LOCATION)
        --cluster=CLUSTER --management-range=MANAGEMENT_RANGE
        --node-type-config=[count=COUNT],
          [custom-core-count=CUSTOM-CORE-COUNT],[type=TYPE]
        --vmware-engine-network=VMWARE_ENGINE_NETWORK [--async]
        [--description=DESCRIPTION] [--kms-key=KMS_KEY]
        [--preferred-zone=PREFERRED_ZONE] [--secondary-zone=SECONDARY_ZONE]
        [--type=TYPE; default="STANDARD"] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a VMware Engine private cloud. Private cloud creation is considered
    finished when the private cloud is in READY state. Check the progress of a
    private cloud using gcloud vmware private-clouds list.

EXAMPLES
    To create a private cloud in the us-west2-a zone using standard-72 nodes
    that connects to the VMWARE_ENGINE_NETWORK_ID VMware Engine network, run:

        $ gcloud vmware private-clouds create my-private-cloud \
          --location=us-west2-a --project=PROJECT_ID \
          --cluster=CLUSTER_ID \
          --node-type-config=type=standard-72,count=3 \
          --management-range=192.168.0.0/24 \
          --vmware-engine-network=VMWARE_ENGINE_NETWORK_ID

    Or:

        $ gcloud vmware private-clouds create my-private-cloud \
          --cluster=CLUSTER_ID \
          --node-type-config=type=standard-72,count=3 \
          --management-range=192.168.0.0/24 \
          --vmware-engine-network=VMWARE_ENGINE_NETWORK_ID \
          --project=PROJECT_ID \
          --location=LOCATION

    In the second example, the project and the location are passed with
    --project and --location. When a flag is omitted, the project and location
    are taken from gcloud properties core/project and compute/zone.

    To create a stretched private cloud in the us-west2 region using us-west2-a
    zone as preferred and us-west2-b zone as secondary:

        $ gcloud vmware private-clouds create my-private-cloud \
          --project=PROJECT_ID --location=us-west2 \
          --cluster=CLUSTER_ID \
          --node-type-config=type=standard-72,count=6 \
          --management-range=192.168.0.0/24 \
          --vmware-engine-network=VMWARE_ENGINE_NETWORK_ID --type=STRETCHED \
          --preferred-zone=projects/PROJECT_ID/locations/us-west2-a \
          --secondary-zone=projects/PROJECT_ID/locations/us-west2-b

    The project is passed with --project. When a flag is omitted, the project is
    taken from gcloud properties core/project.

POSITIONAL ARGUMENTS
     Private cloud resource - private_cloud. The arguments in this group can be
     used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument private_cloud on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       PRIVATE_CLOUD
          ID of the private cloud or fully qualified identifier for the private
          cloud.

          To set the private-cloud attribute:
          + provide the argument private_cloud on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location of the private cloud or cluster.

          To set the location attribute:
          + provide the argument private_cloud on the command line with a
            fully specified name;
          + provide the argument --location on the command line;
          + set the property compute/zone.

REQUIRED FLAGS
     Cluster resource - cluster. This represents a Cloud resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument --cluster on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the location attribute:
      * provide the argument --cluster on the command line with a fully
        specified name;
      * set the property compute/zone.

     To set the private-cloud attribute:
      * provide the argument --cluster on the command line with a fully
        specified name.

     This must be specified.

       --cluster=CLUSTER
          ID of the cluster or fully qualified identifier for the cluster.

          To set the cluster attribute:
          + provide the argument --cluster on the command line.

     --management-range=MANAGEMENT_RANGE
        IP address range in the private cloud to use for management appliances,
        in CIDR format. Use an IP address range that meets the VMware Engine
        networking requirements
        (https://cloud.google.com/vmware-engine/docs/quickstart-networking-requirements).

     --node-type-config=[count=COUNT],[custom-core-count=CUSTOM-CORE-COUNT],[type=TYPE]
        Information about the type and number of nodes associated with the
        cluster.

        type (required): canonical identifier of the node type.

        count (required): number of nodes of this type in the cluster.

        custom-core-count (optional): customized number of cores available to
        each node of the type. To get a list of valid values for your node
        type, run the gcloud vmware node-types describe command and reference
        the availableCustomCoreCounts field in the output.

     --vmware-engine-network=VMWARE_ENGINE_NETWORK
        Resource ID of the VMware Engine network attached to the private cloud.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete. The default is True. Enabled by default, use --no-async to
        disable.

     --description=DESCRIPTION
        Text describing the private cloud.

     --kms-key=KMS_KEY
        The KMS key to use for encryption of the private cloud. Must be a valid
        KMS key resource name. Format:
        projects/{project}/locations/{location}/keyRings/{key_ring}/cryptoKeys/{crypto_key}.
        Specifying this key enables CMEK.

     --preferred-zone=PREFERRED_ZONE
        Zone that will remain operational when connection between the two zones
        is lost. Specify the resource name of a zone that belongs to the region
        of the private cloud. For example:
        projects/{project}/locations/us-west2-a. Using the full resource name
        is recommended for VPC Service Controls compliance.

     --secondary-zone=SECONDARY_ZONE
        Additional zone for a higher level of availability and load balancing.
        Specify the resource name of a zone that belongs to the region of the
        private cloud. For example: projects/{project}/locations/us-west2-b.
        Using the full resource name is recommended for VPC Service Controls
        compliance.

     --type=TYPE; default="STANDARD"
        Type of the private cloud. TYPE must be one of:

         STANDARD
            Standard private is a zonal resource, with 3 or more nodes. Default
            type.
         STRETCHED
            Stretched private cloud is a regional resource with redundancy,
            with a minimum of 6 nodes, nodes count has to be even.
         TIME_LIMITED
            Time limited private cloud is a zonal resource, can have only 1
            node and has limited life span. Will be deleted after defined
            period of time, can be converted into standard private cloud by
            expanding it up to 3 or more nodes.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud vmware private-clouds create` | `PRIVATE_CLOUD` | POSITIONAL ARGUMENTS | ID of the private cloud or fully qualified identifier for the private cloud. |
| `gcloud vmware private-clouds create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the private cloud or cluster. |
| `gcloud vmware private-clouds create` | `--cluster=CLUSTER` | REQUIRED FLAGS | ID of the cluster or fully qualified identifier for the cluster. |
| `gcloud vmware private-clouds create` | `--management-range=MANAGEMENT_RANGE` | REQUIRED FLAGS | IP address range in the private cloud to use for management appliances, in CIDR format. |
| `gcloud vmware private-clouds create` | `--node-type-config=[count=COUNT],[custom-core-count=CUSTOM-CORE-COUNT],[type=TYPE]` | REQUIRED FLAGS | Information about the type and number of nodes associated with the cluster. |
| `gcloud vmware private-clouds create` | `--vmware-engine-network=VMWARE_ENGINE_NETWORK` | REQUIRED FLAGS | Resource ID of the VMware Engine network attached to the private cloud. |
| `gcloud vmware private-clouds create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud vmware private-clouds create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | Text describing the private cloud. |
| `gcloud vmware private-clouds create` | `--kms-key=KMS_KEY` | OPTIONAL FLAGS | The KMS key to use for encryption of the private cloud. |
| `gcloud vmware private-clouds create` | `--preferred-zone=PREFERRED_ZONE` | OPTIONAL FLAGS | Zone that will remain operational when connection between the two zones is lost. |
| `gcloud vmware private-clouds create` | `--secondary-zone=SECONDARY_ZONE` | OPTIONAL FLAGS | Additional zone for a higher level of availability and load balancing. |
| `gcloud vmware private-clouds create` | `--type=TYPE` | OPTIONAL FLAGS | Type of the private cloud. Default: "STANDARD". |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-30); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-30) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`CLUSTER_ID`, `VMWARE_ENGINE_NETWORK_ID`), also in their descriptions. Examples that omit the `--location` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--location=LOCATION`.
- Adapted from the official docs: in EXAMPLES, a sentence that says the project or location "is taken from gcloud properties" (or that the location "is taken as global") now first says which of --project / --location the example passes, because the example on this page passes those flags; the original sentence follows verbatim after "When a flag is omitted," and describes the behavior when the flag is not given.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-30). Release tracks on this page: ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/vmware/private-clouds/create (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
