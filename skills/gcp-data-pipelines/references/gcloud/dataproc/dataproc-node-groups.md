---
source: https://docs.cloud.google.com/sdk/gcloud/reference/dataproc/node-groups
---

# gcloud dataproc node-groups

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud dataproc node-groups describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CLUSTER_ID`, `NODE_GROUP_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataproc node-groups describe - describe the node group

SYNOPSIS
    gcloud dataproc node-groups describe
        (NODE_GROUP : --cluster=CLUSTER --region=REGION) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe the node group.

EXAMPLES
    To describe a node group, run:

        $ gcloud dataproc node-groups describe NODE_GROUP_ID \
            --region=us-central1 --cluster=CLUSTER_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Node group resource - ID of the node group to describe. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument node_group on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       NODE_GROUP
          ID of the node_group or fully qualified identifier for the
          node_group.

          To set the node_group attribute:
          + provide the argument node_group on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --cluster=CLUSTER
          The Cluster name.

          To set the cluster attribute:
          + provide the argument node_group on the command line with a fully
            specified name;
          + provide the argument --cluster on the command line.

       --region=REGION
          Dataproc region for the node_group. Each Dataproc region constitutes
          an independent resource namespace constrained to deploying instances
          into Compute Engine zones inside the region. Overrides the default
          dataproc/region property value for this command invocation.

          To set the region attribute:
          + provide the argument node_group on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + set the property dataproc/region.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha dataproc node-groups describe

        $ gcloud beta dataproc node-groups describe
```

### gcloud dataproc node-groups resize

Adapted (not in the official docs): in this help text, the `resize` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CLUSTER_ID`, `NODE_GROUP_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataproc node-groups resize - resize the number of nodes in the node
        group

SYNOPSIS
    gcloud dataproc node-groups resize
        (NODE_GROUP : --cluster=CLUSTER --region=REGION) --size=SIZE
        [--graceful-decommission-timeout=GRACEFUL_DECOMMISSION_TIMEOUT]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Resize the number of nodes in the node group.

EXAMPLES
    To resize a node group, run:

        $ gcloud dataproc node-groups resize NODE_GROUP_ID \
            --region=us-central1 --cluster=CLUSTER_ID --size=5 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Node group resource - ID of the node group to resize. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument node_group on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       NODE_GROUP
          ID of the node_group or fully qualified identifier for the
          node_group.

          To set the node_group attribute:
          + provide the argument node_group on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --cluster=CLUSTER
          The Cluster name.

          To set the cluster attribute:
          + provide the argument node_group on the command line with a fully
            specified name;
          + provide the argument --cluster on the command line.

       --region=REGION
          Dataproc region for the node_group. Each Dataproc region constitutes
          an independent resource namespace constrained to deploying instances
          into Compute Engine zones inside the region. Overrides the default
          dataproc/region property value for this command invocation.

          To set the region attribute:
          + provide the argument node_group on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + set the property dataproc/region.

REQUIRED FLAGS
     --size=SIZE
        New size for a node group.

OPTIONAL FLAGS
     --graceful-decommission-timeout=GRACEFUL_DECOMMISSION_TIMEOUT
        Graceful decommission timeout for a node group scale-down resize.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha dataproc node-groups resize

        $ gcloud beta dataproc node-groups resize
```

### gcloud beta dataproc node-groups describe

```text
NAME
    gcloud beta dataproc node-groups describe - describe the node group

SYNOPSIS
    gcloud beta dataproc node-groups describe
        (NODE_GROUP : --cluster=CLUSTER --region=REGION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta dataproc node-groups resize

```text
NAME
    gcloud beta dataproc node-groups resize - resize the number of nodes in the
        node group

SYNOPSIS
    gcloud beta dataproc node-groups resize
        (NODE_GROUP : --cluster=CLUSTER --region=REGION) --size=SIZE
        [--graceful-decommission-timeout=GRACEFUL_DECOMMISSION_TIMEOUT]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dataproc node-groups describe

```text
NAME
    gcloud alpha dataproc node-groups describe - describe the node group

SYNOPSIS
    gcloud alpha dataproc node-groups describe
        (NODE_GROUP : --cluster=CLUSTER --region=REGION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dataproc node-groups resize

```text
NAME
    gcloud alpha dataproc node-groups resize - resize the number of nodes in
        the node group

SYNOPSIS
    gcloud alpha dataproc node-groups resize
        (NODE_GROUP : --cluster=CLUSTER --region=REGION) --size=SIZE
        [--graceful-decommission-timeout=GRACEFUL_DECOMMISSION_TIMEOUT]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud dataproc node-groups describe` | `NODE_GROUP` | POSITIONAL ARGUMENTS | ID of the node\_group or fully qualified identifier for the node\_group. |
| `gcloud dataproc node-groups describe` | `--cluster=CLUSTER` | POSITIONAL ARGUMENTS | The Cluster name. |
| `gcloud dataproc node-groups describe` | `--region=REGION` | POSITIONAL ARGUMENTS | Dataproc region for the node\_group. |
| `gcloud dataproc node-groups resize` | `NODE_GROUP` | POSITIONAL ARGUMENTS | ID of the node\_group or fully qualified identifier for the node\_group. |
| `gcloud dataproc node-groups resize` | `--cluster=CLUSTER` | POSITIONAL ARGUMENTS | The Cluster name. |
| `gcloud dataproc node-groups resize` | `--region=REGION` | POSITIONAL ARGUMENTS | Dataproc region for the node\_group. |
| `gcloud dataproc node-groups resize` | `--size=SIZE` | REQUIRED FLAGS | New size for a node group. |
| `gcloud dataproc node-groups resize` | `--graceful-decommission-timeout=GRACEFUL_DECOMMISSION_TIMEOUT` | OPTIONAL FLAGS | Graceful decommission timeout for a node group scale-down resize. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-28); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-28) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `resize` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`CLUSTER_ID`, `NODE_GROUP_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/dataproc/node-groups (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
