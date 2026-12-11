---
source: https://docs.cloud.google.com/sdk/gcloud/reference/workstations/update
---

# gcloud workstations update

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud workstations update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder, and adds `--cluster=CLUSTER`, `--config=CONFIG`, `--region=REGION`, which the SYNOPSIS requires; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud workstations update - update a workstation

SYNOPSIS
    gcloud workstations update
        (WORKSTATION : --cluster=CLUSTER --config=CONFIG --region=REGION)
        [--async] [--endpoint-mode=ENDPOINT_MODE] [--pd-disk-size=PD_DISK_SIZE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a workstation's properties, such as its persistent directory disk
    size.

EXAMPLES
    To update the persistent directory disk size to 500GB, run:

        $ gcloud workstations update WORKSTATION --pd-disk-size=500 \
            --project=PROJECT_ID \
            --cluster=CLUSTER \
            --config=CONFIG \
            --region=REGION

POSITIONAL ARGUMENTS
     Workstation resource - The group of arguments defining a workstation The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument workstation on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       WORKSTATION
          ID of the workstation or fully qualified identifier for the
          workstation.

          To set the workstation attribute:
          + provide the argument workstation on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --cluster=CLUSTER
          The cluster for the workstation.

          To set the cluster attribute:
          + provide the argument workstation on the command line with a fully
            specified name;
          + provide the argument --cluster on the command line;
          + set the property workstations/cluster.

       --config=CONFIG
          The config for the workstation.

          To set the config attribute:
          + provide the argument workstation on the command line with a fully
            specified name;
          + provide the argument --config on the command line;
          + set the property workstations/config.

       --region=REGION
          The region for the workstation.

          To set the region attribute:
          + provide the argument workstation on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + set the property workstations/region.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --endpoint-mode=ENDPOINT_MODE
        Specifies endpoint mode for a given command. Regional endpoints provide
        enhanced data residency and reliability by ensuring your request is
        handled entirely within the specified Google Cloud region. This differs
        from global endpoints, which may process parts of the request outside
        the target region. Overrides the default regional/endpoint_mode
        property value for this command invocation. ENDPOINT_MODE must be one
        of:

         global
            (Default) Use global rather than regional endpoints.
         regional
            Only use regional endpoints. An error will be raised if a regional
            endpoint is not available for a given command.
         regional-preferred
            Use regional endpoints when available, otherwise use global
            endpoints. Recommended for most users.

     Persistent directory settings.

     --pd-disk-size=PD_DISK_SIZE
        Specifies the desired size in GB of the persistent directory mounted at
        /home.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

REGIONAL ENDPOINTS
    This command supports regional endpoints. To use regional endpoints for
    this command, use the --endpoint-mode=regional-preferred flag. To use
    regional endpoints by default, run $ gcloud config set
    regional/endpoint_mode regional-preferred.

NOTES
    These variants are also available:

        $ gcloud alpha workstations update

        $ gcloud beta workstations update
```

### gcloud beta workstations update

```text
NAME
    gcloud beta workstations update - update a workstation

SYNOPSIS
    gcloud beta workstations update
        (WORKSTATION : --cluster=CLUSTER --config=CONFIG --region=REGION)
        [--async] [--endpoint-mode=ENDPOINT_MODE] [--pd-disk-size=PD_DISK_SIZE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha workstations update

```text
NAME
    gcloud alpha workstations update - update a workstation

SYNOPSIS
    gcloud alpha workstations update
        (WORKSTATION : --cluster=CLUSTER --config=CONFIG --region=REGION)
        [--async] [--endpoint-mode=ENDPOINT_MODE] [--pd-disk-size=PD_DISK_SIZE]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud workstations update` | `WORKSTATION` | POSITIONAL ARGUMENTS | ID of the workstation or fully qualified identifier for the workstation. |
| `gcloud workstations update` | `--cluster=CLUSTER` | POSITIONAL ARGUMENTS | The cluster for the workstation. |
| `gcloud workstations update` | `--config=CONFIG` | POSITIONAL ARGUMENTS | The config for the workstation. |
| `gcloud workstations update` | `--region=REGION` | POSITIONAL ARGUMENTS | The region for the workstation. |
| `gcloud workstations update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud workstations update` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud workstations update` | `--pd-disk-size=PD_DISK_SIZE` | FLAGS | Specifies the desired size in GB of the persistent directory mounted at /home. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Examples that omit the `--cluster` / `--config` / `--region` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--cluster=CLUSTER`, `--config=CONFIG`, `--region=REGION`.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/workstations/update (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
