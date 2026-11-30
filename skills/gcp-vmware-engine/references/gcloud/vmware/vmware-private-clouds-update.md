---
source: https://docs.cloud.google.com/sdk/gcloud/reference/vmware/private-clouds/update
---

# gcloud vmware private-clouds update

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud vmware private-clouds update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`PRIVATE_CLOUD_ID`), and adds `--location=LOCATION`, which the SYNOPSIS requires, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud vmware private-clouds update - update a Google Cloud VMware Engine
        private cloud

SYNOPSIS
    gcloud vmware private-clouds update (PRIVATE_CLOUD : --location=LOCATION)
        [--async] [--description=DESCRIPTION]
        [--encryption-type=ENCRYPTION_TYPE] [--kms-key=KMS_KEY]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a VMware Engine private cloud.

EXAMPLES
    To update a private cloud named PRIVATE_CLOUD_ID by changing its
    description to Example description run:

        $ gcloud vmware private-clouds update PRIVATE_CLOUD_ID \
            --location=us-west2-a --project=PROJECT_ID \
            --description='Example description'

    Or:

        $ gcloud vmware private-clouds update PRIVATE_CLOUD_ID \
            --description='Example description' \
            --project=PROJECT_ID \
            --location=LOCATION

    In the second example, the project and the location are passed with
    --project and --location. When a flag is omitted, the project and location
    are taken from gcloud properties core/project and compute/zone.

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

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete. The default is True. Enabled by default, use --no-async to
        disable.

     --description=DESCRIPTION
        Text describing the private cloud

     --encryption-type=ENCRYPTION_TYPE
        The encryption type to use for the private cloud. CMEK requires
        --kms-key to be set. ENCRYPTION_TYPE must be one of:

         CMEK
            Customer managed encryption key.
         GMEK
            Google managed encryption key.

     --kms-key=KMS_KEY
        The Cloud KMS key resource name to use for encryption. Format:
        projects/{project}/locations/{location}/keyRings/{key_ring}/cryptoKeys/{crypto_key}.
        Required and only applicable when --encryption-type is CMEK.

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
| `gcloud vmware private-clouds update` | `PRIVATE_CLOUD` | POSITIONAL ARGUMENTS | ID of the private cloud or fully qualified identifier for the private cloud. |
| `gcloud vmware private-clouds update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the private cloud or cluster. |
| `gcloud vmware private-clouds update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud vmware private-clouds update` | `--description=DESCRIPTION` | FLAGS | Text describing the private cloud |
| `gcloud vmware private-clouds update` | `--encryption-type=ENCRYPTION_TYPE` | FLAGS | The encryption type to use for the private cloud. |
| `gcloud vmware private-clouds update` | `--kms-key=KMS_KEY` | FLAGS | The Cloud KMS key resource name to use for encryption. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-30); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-30) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`PRIVATE_CLOUD_ID`), also in their descriptions. Examples that omit the `--location` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--location=LOCATION`.
- Adapted from the official docs: in EXAMPLES, a sentence that says the project or location "is taken from gcloud properties" (or that the location "is taken as global") now first says which of --project / --location the example passes, because the example on this page passes those flags; the original sentence follows verbatim after "When a flag is omitted," and describes the behavior when the flag is not given.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-30). Release tracks on this page: ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/vmware/private-clouds/update (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
