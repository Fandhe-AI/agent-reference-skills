---
source: https://docs.cloud.google.com/sdk/gcloud/reference/container/fleet/memberships/delete
---

# gcloud container fleet memberships delete

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud container fleet memberships delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder, and adds `--location=LOCATION`, which the SYNOPSIS requires; the `gcloud container fleet memberships list` example in EXAMPLES also adds `--project=PROJECT_ID`; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud container fleet memberships delete - delete a membership

SYNOPSIS
    gcloud container fleet memberships delete
        (MEMBERSHIP : --location=LOCATION) [--async] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command deletes the Fleet Membership resource corresponding to the
    cluster.

    This command is intended to delete stale Fleet Membership resources as
    doing so on a fully registered cluster will skip uninstalling the Connect
    Agent and and orphan in-cluster resources and agent connections to Google.
    To completely unregister the cluster, consider using the command: gcloud
    container fleet memberships unregister.

EXAMPLES
    First retrieve the ID of the membership using the command below. The output
    of this command lists all the fleet's members, with their unique IDs in the
    Names column:

        $ gcloud container fleet memberships list \
            --project=PROJECT_ID

    Delete a membership from the active project's fleet:

        $ gcloud container fleet memberships delete MEMBERSHIP_NAME \
            --project=PROJECT_ID \
            --location=LOCATION

POSITIONAL ARGUMENTS
     Membership resource - The cluster membership to delete. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument membership on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       MEMBERSHIP
          ID of the membership or fully qualified identifier for the
          membership.

          To set the membership attribute:
          + provide the argument membership on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location name.

          To set the location attribute:
          + provide the argument membership on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + global is the only supported location.

FLAGS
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
    This command uses the gkehub/v1 API. The full documentation for this API
    can be found at:
    https://cloud.google.com/anthos/multicluster-management/connect/registering-a-cluster

NOTES
    These variants are also available:

        $ gcloud alpha container fleet memberships delete

        $ gcloud beta container fleet memberships delete
```

### gcloud beta container fleet memberships delete

```text
NAME
    gcloud beta container fleet memberships delete - delete a membership

SYNOPSIS
    gcloud beta container fleet memberships delete
        (MEMBERSHIP : --location=LOCATION) [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container fleet memberships delete

```text
NAME
    gcloud alpha container fleet memberships delete - delete a membership

SYNOPSIS
    gcloud alpha container fleet memberships delete
        (MEMBERSHIP : --location=LOCATION) [--async] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud container fleet memberships delete` | `MEMBERSHIP` | POSITIONAL ARGUMENTS | ID of the membership or fully qualified identifier for the membership. |
| `gcloud container fleet memberships delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location name. |
| `gcloud container fleet memberships delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `delete` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Examples that omit the `--location` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--location=LOCATION`. The `gcloud container fleet memberships list` example in EXAMPLES also adds `--project=PROJECT_ID` for the same reason (the official example has no `--project`).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/container/fleet/memberships/delete (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
