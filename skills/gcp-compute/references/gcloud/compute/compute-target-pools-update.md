---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/target-pools/update
---

# gcloud compute target-pools update

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute target-pools update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute target-pools update - update a Compute Engine target pool

SYNOPSIS
    gcloud compute target-pools update NAME [--region=REGION]
        [--security-policy=SECURITY_POLICY]
        [--security-policy-region=SECURITY_POLICY_REGION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute target-pools update updates a Compute Engine target pool.

EXAMPLES
    To update the security policy run this:

        $ gcloud compute target-pools update TARGET_POOL \
            --security-policy='my-policy' \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        The name of the target pool.

FLAGS
     --region=REGION
        Region of the target pool to update. If not specified, you might be
        prompted to select a region (interactive mode only).

        To avoid prompting when this flag is omitted, you can set the
        compute/region property:

            $ gcloud config set compute/region REGION

        A list of regions can be fetched by running:

            $ gcloud compute regions list

        To unset the property, run:

            $ gcloud config unset compute/region

        Alternatively, the region can be stored in the environment variable
        CLOUDSDK_COMPUTE_REGION.

     --security-policy=SECURITY_POLICY
        Name or URI of the Google Cloud Armor security policy to attach to this
        target pool. To remove the currently attached policy from this target
        pool, set the value to an empty string ("").

     --security-policy-region=SECURITY_POLICY_REGION
        Google Cloud region of the security policy to be operated on, specified
        as a standard region name (for example, us-central1). Overrides the
        default compute/region property value for this command invocation.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute target-pools update

        $ gcloud beta compute target-pools update
```

### gcloud beta compute target-pools update

```text
NAME
    gcloud beta compute target-pools update - update a Compute Engine target
        pool

SYNOPSIS
    gcloud beta compute target-pools update NAME [--region=REGION]
        [--security-policy=SECURITY_POLICY]
        [--security-policy-region=SECURITY_POLICY_REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute target-pools update

```text
NAME
    gcloud alpha compute target-pools update - update a Compute Engine target
        pool

SYNOPSIS
    gcloud alpha compute target-pools update NAME [--region=REGION]
        [--security-policy=SECURITY_POLICY]
        [--security-policy-region=SECURITY_POLICY_REGION]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute target-pools update` | `NAME` | POSITIONAL ARGUMENTS | The name of the target pool. |
| `gcloud compute target-pools update` | `--region=REGION` | FLAGS | Region of the target pool to update. |
| `gcloud compute target-pools update` | `--security-policy=SECURITY_POLICY` | FLAGS | Name or URI of the Google Cloud Armor security policy to attach to this target pool. |
| `gcloud compute target-pools update` | `--security-policy-region=SECURITY_POLICY_REGION` | FLAGS | Google Cloud region of the security policy to be operated on, specified as a standard region name (for example, us-central1). |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/target-pools/update (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
