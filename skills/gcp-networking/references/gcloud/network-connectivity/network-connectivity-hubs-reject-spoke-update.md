---
source: https://docs.cloud.google.com/sdk/gcloud/reference/network-connectivity/hubs/reject-spoke-update
---

# gcloud network-connectivity hubs reject-spoke-update

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud network-connectivity hubs reject-spoke-update

Adapted (not in the official docs): in this help text, the `reject-spoke-update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`HUB_ID`, `SPOKE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud network-connectivity hubs reject-spoke-update - reject a proposal to
        update a spoke in a hub

SYNOPSIS
    gcloud network-connectivity hubs reject-spoke-update HUB --spoke=SPOKE
        --spoke-etag=SPOKE_ETAG [--async] [--details=DETAILS]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Reject a VPC spoke update proposal. By rejecting a spoke update, you
    prevent updating the connectivity between the associated VPC network and
    any other VPC networks that are attached to the same hub.

EXAMPLES
    To reject updating a spoke named SPOKE_ID with etag in a hub named HUB_ID
    with reason my-reason, run:

        $ gcloud network-connectivity hubs reject-spoke-update HUB_ID \
             --spoke="projects/PROJECT_ID/locations/global/hubs/SPOKE_ID" \
         --spoke-etag=etag --details=my-reason \
         --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Hub resource - Name of the hub to reject the spoke update. This represents
     a Cloud resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument hub on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       HUB
          ID of the hub or fully qualified identifier for the hub.

          To set the hub attribute:
          + provide the argument hub on the command line.

REQUIRED FLAGS
     --spoke=SPOKE
        URI of the spoke to reject update

     --spoke-etag=SPOKE_ETAG
        Etag of the spoke to reject update

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --details=DETAILS
        Additional details behind the rejection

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

        $ gcloud beta network-connectivity hubs reject-spoke-update
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud network-connectivity hubs reject-spoke-update HUB_ID \
    --spoke="projects/PROJECT_ID/locations/global/spokes/SPOKE_ID" \
    --spoke-etag=etag \
    --details=my-reason \
    --project=PROJECT_ID
```

### gcloud beta network-connectivity hubs reject-spoke-update

```text
NAME
    gcloud beta network-connectivity hubs reject-spoke-update - reject a
        proposal to update a spoke in a hub

SYNOPSIS
    gcloud beta network-connectivity hubs reject-spoke-update HUB --spoke=SPOKE
        --spoke-etag=SPOKE_ETAG [--async] [--details=DETAILS]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud network-connectivity hubs reject-spoke-update` | `HUB` | POSITIONAL ARGUMENTS | ID of the hub or fully qualified identifier for the hub. |
| `gcloud network-connectivity hubs reject-spoke-update` | `--spoke=SPOKE` | REQUIRED FLAGS | URI of the spoke to reject update |
| `gcloud network-connectivity hubs reject-spoke-update` | `--spoke-etag=SPOKE_ETAG` | REQUIRED FLAGS | Etag of the spoke to reject update |
| `gcloud network-connectivity hubs reject-spoke-update` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud network-connectivity hubs reject-spoke-update` | `--details=DETAILS` | OPTIONAL FLAGS | Additional details behind the rejection |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `reject-spoke-update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`HUB_ID`, `SPOKE_ID`), also in their descriptions.
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the example passes `--spoke="projects/spoke-project/locations/global/hubs/my-spoke"` (shown in the help text as `.../hubs/SPOKE_ID` after the placeholder adaptation), a hub path, although `--spoke` is the "URI of the spoke" (`projects/PROJECT/locations/LOCATION/spokes/SPOKE`, the form the `accept-spoke` / `reject-spoke` examples use); the runnable form uses `projects/PROJECT_ID/locations/global/spokes/SPOKE_ID`.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/network-connectivity/hubs/reject-spoke-update (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
