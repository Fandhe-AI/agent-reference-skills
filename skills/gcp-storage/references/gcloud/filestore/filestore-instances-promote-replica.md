---
source: https://docs.cloud.google.com/sdk/gcloud/reference/filestore/instances/promote-replica
---

# gcloud filestore instances promote-replica

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud filestore instances promote-replica

Adapted (not in the official docs): in this help text, the `promote-replica` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`STANDBY_INSTANCE_ID`, `ACTIVE_INSTANCE_ID`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud filestore instances promote-replica - promote a Filestore standby
        replication instance

SYNOPSIS
    gcloud filestore instances promote-replica (INSTANCE : --zone=ZONE)
        [--async] [--location=LOCATION] [--peer-instance=PEER_INSTANCE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Promote a Filestore standby replication instance to a regular instance.
    This command can be called directly on the standby instance or on the
    active instance with the standby peer instance parameter. When used on the
    standby instance promotes the standby instance to a regular instance even
    if the active instance is unavailable. When used on the active instance
    detaches the standby instance from the active instance even if the standby
    instance is unavailable.

    This command can fail for the following reasons:
      o The target instance does not exist.
      o The instance is not a standby replication member.
      o The instance is an active instance and the peer instance parameter is
        missing or invalid.

EXAMPLES
    To promote a standby instance with the name STANDBY_INSTANCE_ID located in
    us-central1, run:

        $ gcloud filestore instances promote-replica STANDBY_INSTANCE_ID \
            --zone=us-central1 \
            --project=PROJECT_ID

    To promote a standby instance with the name STANDBY_INSTANCE_ID located in
    us-central1, attached to the active peer instance ACTIVE_INSTANCE_ID
    located in us-west1, run:

        $ gcloud filestore instances promote-replica ACTIVE_INSTANCE_ID \
            --zone=us-west1 \
            --peer-instance=projects/PROJECT_ID/locations/us-central1/instances/STANDBY_INSTANCE_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Instance resource - Arguments and flags that specify the Filestore
     instance to promote. The arguments in this group can be used to specify
     the attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument instance on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       INSTANCE
          ID of the instance or fully qualified identifier for the instance.

          To set the instance attribute:
          + provide the argument instance on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --zone=ZONE
          The zone of the Filestore instance.

          To set the zone attribute:
          + provide the argument instance on the command line with a fully
            specified name;
          + provide the argument --zone on the command line;
          + provide the argument --location on the command line;
          + set the property filestore/zone.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --location=LOCATION
        Location of the Filestore instance to promote.

     --peer-instance=PEER_INSTANCE
        The name of the standby peer instance to promote.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the file/v1 API. The full documentation for this API can
    be found at: https://cloud.google.com/filestore/

NOTES
    This variant is also available:

        $ gcloud beta filestore instances promote-replica
```

### gcloud beta filestore instances promote-replica

```text
NAME
    gcloud beta filestore instances promote-replica - promote a Filestore
        standby replication instance

SYNOPSIS
    gcloud beta filestore instances promote-replica (INSTANCE : --zone=ZONE)
        [--async] [--location=LOCATION] [--peer-instance=PEER_INSTANCE]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud filestore instances promote-replica` | `INSTANCE` | POSITIONAL ARGUMENTS | ID of the instance or fully qualified identifier for the instance. |
| `gcloud filestore instances promote-replica` | `--zone=ZONE` | POSITIONAL ARGUMENTS | The zone of the Filestore instance. |
| `gcloud filestore instances promote-replica` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud filestore instances promote-replica` | `--location=LOCATION` | FLAGS | Location of the Filestore instance to promote. |
| `gcloud filestore instances promote-replica` | `--peer-instance=PEER_INSTANCE` | FLAGS | The name of the standby peer instance to promote. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `promote-replica` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`STANDBY_INSTANCE_ID`, `ACTIVE_INSTANCE_ID`), also in their descriptions.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Source inconsistency: the second example's description says the standby instance is in us-central1 and the active peer in us-west1, and the command (kept as in the official help) is run on the active instance (positional argument, `--zone=us-west1`) with `--peer-instance` naming the standby instance in us-central1, as the DESCRIPTION says. Source: https://docs.cloud.google.com/sdk/gcloud/reference/filestore/instances/promote-replica (gcloud 593.0.0 help, retrieved 2026-11-14).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/filestore/instances/promote-replica (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
