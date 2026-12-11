---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instance-groups/managed/set-named-ports
---

# gcloud compute instance-groups managed set-named-ports

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute instance-groups managed set-named-ports

Adapted (not in the official docs): in this help text, the `set-named-ports` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute instance-groups managed set-named-ports - sets the list of
        named ports for an instance group

SYNOPSIS
    gcloud compute instance-groups managed set-named-ports NAME
        --named-ports=[NAME:PORT,...] [--region=REGION | --zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Named ports are key:value pairs metadata representing the service name and
    the port that it's running on. Named ports can be assigned to an instance
    group, which indicates that the service is available on all instances in
    the group. This information is used by Application Load Balancers and proxy
    Network Load Balancers.

    gcloud compute instance-groups managed set-named-ports sets the list of
    named ports for all instances in an instance group.

    Note: Running this command will clear all existing named ports.

EXAMPLES
    For example, to apply the named ports to an entire instance group:

        $ gcloud compute instance-groups managed set-named-ports \
            example-instance-group --named-ports=example-service:1111 \
            --zone=us-central1-a \
            --project=PROJECT_ID

    The above example will assign a name 'example-service' for port 1111 to the
    instance group called 'example-instance-group' in the us-central1-a zone.
    The command removes any named ports that are already set for this instance
    group.

    To clear named ports from instance group provide empty named ports list as
    parameter:

        $ gcloud compute instance-groups managed set-named-ports \
            example-instance-group --named-ports="" --zone=us-central1-a \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the instance group to operate on.

REQUIRED FLAGS
     --named-ports=[NAME:PORT,...]
        The comma-separated list of key:value pairs representing the service
        name and the port that it is running on.

        To clear the list of named ports pass empty list as flag value. For
        example:

            $ gcloud compute instance-groups managed set-named-ports \
                example-instance-group --named-ports ""

OPTIONAL FLAGS
     At most one of these can be specified:

       --region=REGION
          Region of the instance group to operate on. If not specified, you
          might be prompted to select a region (interactive mode only).

          A list of regions can be fetched by running:

              $ gcloud compute regions list

          Overrides the default compute/region property value for this command
          invocation.

       --zone=ZONE
          Zone of the instance group to operate on. If not specified, you might
          be prompted to select a zone (interactive mode only).

          A list of zones can be fetched by running:

              $ gcloud compute zones list

          Overrides the default compute/zone property value for this command
          invocation.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute instance-groups managed set-named-ports

        $ gcloud beta compute instance-groups managed set-named-ports
```

### gcloud beta compute instance-groups managed set-named-ports

```text
NAME
    gcloud beta compute instance-groups managed set-named-ports - sets the list
        of named ports for an instance group

SYNOPSIS
    gcloud beta compute instance-groups managed set-named-ports NAME
        --named-ports=[NAME:PORT,...] [--region=REGION | --zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute instance-groups managed set-named-ports

```text
NAME
    gcloud alpha compute instance-groups managed set-named-ports - sets the
        list of named ports for an instance group

SYNOPSIS
    gcloud alpha compute instance-groups managed set-named-ports NAME
        --named-ports=[NAME:PORT,...] [--region=REGION | --zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute instance-groups managed set-named-ports` | `NAME` | POSITIONAL ARGUMENTS | Name of the instance group to operate on. |
| `gcloud compute instance-groups managed set-named-ports` | `--named-ports=[NAME:PORT,...]` | REQUIRED FLAGS | The comma-separated list of key:value pairs representing the service name and the port that it is running on. |
| `gcloud compute instance-groups managed set-named-ports` | `--region=REGION` | OPTIONAL FLAGS | Region of the instance group to operate on. |
| `gcloud compute instance-groups managed set-named-ports` | `--zone=ZONE` | OPTIONAL FLAGS | Zone of the instance group to operate on. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `set-named-ports` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. The `$ gcloud` examples inside the flag descriptions and the command descriptions of the help text do not name the project (this page does not add `--project` to them); add `--project` with the ID of the target project (and your resource IDs) when you run one.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instance-groups/managed/set-named-ports (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
