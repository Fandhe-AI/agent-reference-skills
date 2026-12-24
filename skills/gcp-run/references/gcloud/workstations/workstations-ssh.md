---
source: https://docs.cloud.google.com/sdk/gcloud/reference/workstations/ssh
---

# gcloud workstations ssh

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud workstations ssh

Adapted (not in the official docs): in this help text, the `ssh` example names the target project with the `PROJECT_ID` placeholder, and adds `--cluster=CLUSTER`, `--config=CONFIG`, `--region=REGION`, which the SYNOPSIS requires; the example starts on its own line instead of after "run:" (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud workstations ssh - SSH into a running workstation

SYNOPSIS
    gcloud workstations ssh
        (WORKSTATION : --cluster=CLUSTER --config=CONFIG --region=REGION)
        [--command=COMMAND] [--endpoint-mode=ENDPOINT_MODE]
        [--local-host-port=LOCAL_HOST_PORT; default="localhost:0"]
        [--port=PORT; default=22] [--ssh-flag=SSH_FLAG] [--start-workstation]
        [--user=USER; default="user"] [GCLOUD_WIDE_FLAG ...] [-- SSH_ARGS ...]

DESCRIPTION
    SSH into a running workstation.

    Note that arguments for the NO_PROXY environment variable must be FQDNs.

EXAMPLES
    To ssh into a running workstation, run:

        $ gcloud workstations ssh WORKSTATION \
            --project=PROJECT_ID \
            --cluster=CLUSTER \
            --config=CONFIG \
            --region=REGION

    To specify the workstation port, run:

        $ gcloud workstations ssh WORKSTATION --port=22 \
            --project=PROJECT_ID \
            --cluster=CLUSTER \
            --config=CONFIG \
            --region=REGION

    To ssh into a running workstation with a username, run:

        $ gcloud workstations ssh WORKSTATION --user=my-user \
            --project=PROJECT_ID \
            --cluster=CLUSTER \
            --config=CONFIG \
            --region=REGION

    To run a command on the workstation, such as getting a snapshot of the
    guest's process tree, run:

        $ gcloud workstations ssh WORKSTATION --command="ps -ejH" \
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

     [-- SSH_ARGS ...]
        Flags and positionals passed to the underlying ssh implementation.

        The '--' argument must be specified between gcloud specific args on the
        left and SSH_ARGS on the right.

FLAGS
     --command=COMMAND
        A command to run on the workstation.

        Runs the command on the target workstation and then exits.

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

     --local-host-port=LOCAL_HOST_PORT; default="localhost:0"
        LOCAL_HOST:LOCAL_PORT on which gcloud should bind and listen for
        connections that should be tunneled.

        LOCAL_PORT may be omitted, in which case it is treated as 0 and an
        arbitrary unused local port is chosen. The colon also may be omitted in
        that case.

        If LOCAL_PORT is 0, an arbitrary unused local port is chosen.

     --port=PORT; default=22
        The port on the workstation to which traffic should be sent.

     --ssh-flag=SSH_FLAG
        Additional flags to be passed to ssh(1). It is recommended that flags
        be passed using an assignment operator and quotes. Example:

            $ gcloud workstations ssh --ssh-flag="-vvv" \
                --ssh-flag="-L 80:localhost:80"

     --start-workstation
        If set, automatically starts the workstation if it is currently
        stopped.

     --user=USER; default="user"
        The username with which to SSH.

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

        $ gcloud alpha workstations ssh

        $ gcloud beta workstations ssh
```

### gcloud beta workstations ssh

```text
NAME
    gcloud beta workstations ssh - SSH into a running workstation

SYNOPSIS
    gcloud beta workstations ssh
        (WORKSTATION : --cluster=CLUSTER --config=CONFIG --region=REGION)
        [--command=COMMAND] [--endpoint-mode=ENDPOINT_MODE]
        [--local-host-port=LOCAL_HOST_PORT; default="localhost:0"]
        [--port=PORT; default=22] [--push-oauth-credentials]
        [--ssh-flag=SSH_FLAG] [--start-workstation]
        [--user=USER; default="user"] [GCLOUD_WIDE_FLAG ...] [-- SSH_ARGS ...]
```

### gcloud alpha workstations ssh

```text
NAME
    gcloud alpha workstations ssh - SSH into a running workstation

SYNOPSIS
    gcloud alpha workstations ssh
        (WORKSTATION : --cluster=CLUSTER --config=CONFIG --region=REGION)
        [--command=COMMAND] [--endpoint-mode=ENDPOINT_MODE]
        [--local-host-port=LOCAL_HOST_PORT; default="localhost:0"]
        [--port=PORT; default=22] [--push-oauth-credentials]
        [--ssh-flag=SSH_FLAG] [--start-workstation]
        [--user=USER; default="user"] [GCLOUD_WIDE_FLAG ...] [-- SSH_ARGS ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud workstations ssh` | `WORKSTATION` | POSITIONAL ARGUMENTS | ID of the workstation or fully qualified identifier for the workstation. |
| `gcloud workstations ssh` | `--cluster=CLUSTER` | POSITIONAL ARGUMENTS | The cluster for the workstation. |
| `gcloud workstations ssh` | `--config=CONFIG` | POSITIONAL ARGUMENTS | The config for the workstation. |
| `gcloud workstations ssh` | `--region=REGION` | POSITIONAL ARGUMENTS | The region for the workstation. |
| `gcloud workstations ssh` | `[-- SSH_ARGS ...]` | POSITIONAL ARGUMENTS | Flags and positionals passed to the underlying ssh implementation. |
| `gcloud workstations ssh` | `--command=COMMAND` | FLAGS | A command to run on the workstation. |
| `gcloud workstations ssh` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud workstations ssh` | `--local-host-port=LOCAL_HOST_PORT` | FLAGS | LOCAL\_HOST:LOCAL\_PORT on which gcloud should bind and listen for connections that should be tunneled. Default: "localhost:0". |
| `gcloud workstations ssh` | `--port=PORT` | FLAGS | The port on the workstation to which traffic should be sent. Default: 22. |
| `gcloud workstations ssh` | `--ssh-flag=SSH_FLAG` | FLAGS | Additional flags to be passed to ssh(1). |
| `gcloud workstations ssh` | `--start-workstation` | FLAGS | If set, automatically starts the workstation if it is currently stopped. |
| `gcloud workstations ssh` | `--user=USER` | FLAGS | The username with which to SSH. Default: "user". |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `ssh` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Examples that omit the `--cluster` / `--config` / `--region` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--cluster=CLUSTER`, `--config=CONFIG`, `--region=REGION`.
- Corrected from the official docs: the help puts the `gcloud workstations ssh` example on the same line as the sentence before it ("... run:        $ gcloud workstations ssh ..."); this page starts the example on its own line, so that it is shown and adapted as the other examples are (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/workstations/ssh (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
