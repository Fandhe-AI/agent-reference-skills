---
source: https://docs.cloud.google.com/sdk/gcloud/reference/workstations/start
---

# gcloud workstations start

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud workstations start

Adapted (not in the official docs): in this help text, the `start` example names the target project with the `PROJECT_ID` placeholder, and adds `--cluster=CLUSTER`, `--config=CONFIG`, `--region=REGION`, which the SYNOPSIS requires; the `--boost` example in the flag descriptions adds the arguments that the SYNOPSIS requires and the target project (`WORKSTATION_ID --cluster=CLUSTER_ID --config=CONFIG_ID --region=REGION --project=PROJECT_ID`) and writes the boost ID as the placeholder `BOOST_ID`; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud workstations start - start a workstation

SYNOPSIS
    gcloud workstations start
        (WORKSTATION : --cluster=CLUSTER --config=CONFIG --region=REGION)
        [--async] [--boost=BOOST] [--endpoint-mode=ENDPOINT_MODE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Start a workstation.

EXAMPLES
    To start (or resume) a workstation, run

        $ gcloud workstations start WORKSTATION \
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

     --boost=BOOST
        Id of a boost configuration to start a workstations with.

        Example:

            $ gcloud workstations start WORKSTATION_ID \
                --cluster=CLUSTER_ID --config=CONFIG_ID --region=REGION \
                --boost=BOOST_ID --project=PROJECT_ID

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

        $ gcloud alpha workstations start

        $ gcloud beta workstations start
```

### gcloud beta workstations start

```text
NAME
    gcloud beta workstations start - start a workstation

SYNOPSIS
    gcloud beta workstations start
        (WORKSTATION : --cluster=CLUSTER --config=CONFIG --region=REGION)
        [--async] [--boost=BOOST] [--endpoint-mode=ENDPOINT_MODE]
        [--push-oauth-credentials] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha workstations start

```text
NAME
    gcloud alpha workstations start - start a workstation

SYNOPSIS
    gcloud alpha workstations start
        (WORKSTATION : --cluster=CLUSTER --config=CONFIG --region=REGION)
        [--async] [--boost=BOOST] [--endpoint-mode=ENDPOINT_MODE]
        [--push-oauth-credentials] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud workstations start` | `WORKSTATION` | POSITIONAL ARGUMENTS | ID of the workstation or fully qualified identifier for the workstation. |
| `gcloud workstations start` | `--cluster=CLUSTER` | POSITIONAL ARGUMENTS | The cluster for the workstation. |
| `gcloud workstations start` | `--config=CONFIG` | POSITIONAL ARGUMENTS | The config for the workstation. |
| `gcloud workstations start` | `--region=REGION` | POSITIONAL ARGUMENTS | The region for the workstation. |
| `gcloud workstations start` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud workstations start` | `--boost=BOOST` | FLAGS | Id of a boost configuration to start a workstations with. |
| `gcloud workstations start` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `start` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Examples that omit the `--cluster` / `--config` / `--region` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--cluster=CLUSTER`, `--config=CONFIG`, `--region=REGION`.
- Adapted: the example commands inside the flag descriptions are part of the official `gcloud help` text; those that change resources add here (not in the official docs) the arguments that the SYNOPSIS requires and `--project=PROJECT_ID`, use placeholders for existing resources, and are written without a line break inside an argument; replace the placeholders with your values.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/workstations/start (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
