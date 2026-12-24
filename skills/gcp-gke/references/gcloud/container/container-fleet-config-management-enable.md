---
source: https://docs.cloud.google.com/sdk/gcloud/reference/container/fleet/config-management/enable
---

# gcloud container fleet config-management enable

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud container fleet config-management enable

Adapted (not in the official docs): in this help text, the `enable` examples (in EXAMPLES and in the `--fleet-default-member-config` description) name the target project with the `PROJECT_ID` placeholder; in the example that copies from another project, `${PROJECT_ID}` stays the source project that `describe` reads and `TARGET_PROJECT_ID` names the project that `enable` changes. The rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud container fleet config-management enable - enable the Config
        Management feature

SYNOPSIS
    gcloud container fleet config-management enable
        [--fleet-default-member-config=FLEET_DEFAULT_MEMBER_CONFIG]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Enable the Config Management feature in a fleet.

    gcloud container fleet config-management enable without flags creates the
    Config Management feature or no-ops if the feature already exists.

EXAMPLES
    To enable the Config Management feature, run:

        $ gcloud container fleet config-management enable \
            --project=PROJECT_ID

FLAGS
     --fleet-default-member-config=FLEET_DEFAULT_MEMBER_CONFIG
        Path to YAML file, or - to read from stdin, that specifies the
        fleet-default membership configuration
        (https://docs.cloud.google.com/kubernetes-engine/fleet-management/docs/manage-features)
        to create the feature with. Errors if the feature already exists.
        Accepts the same schema as the MembershipSpec API field
        (https://docs.cloud.google.com/kubernetes-engine/fleet-management/docs/reference/rpc/google.cloud.gkehub.configmanagement.v1#google.cloud.gkehub.configmanagement.v1.MembershipSpec).
        Provides the additional field-handling documented at
        https://docs.cloud.google.com/kubernetes-engine/config-sync/docs/reference/gcloud-configuration-field-behavior.
        Use the update command to update the fleet-default membership
        configuration or sync a membership to the fleet-default membership
        configuration.

        Unlike in the beta and alpha release tracks, this flag does not support
        the apply spec schema
        (https://docs.cloud.google.com/kubernetes-engine/config-sync/docs/reference/gcloud-apply-fields).

        To create a Config Management feature with a fleet-default membership
        configuration, populate a config.yaml file and run:

            $ gcloud container fleet config-management enable \
                --fleet-default-member-config=config.yaml \
                --project=PROJECT_ID

        To create a Config Management feature in the current project with the
        same fleet-default membership configuration as another project
        ${PROJECT_ID}, run:

            $ gcloud container fleet config-management describe \
                --view=fleet-default-member-config --project="${PROJECT_ID}" | \
                gcloud container fleet config-management enable \
                --fleet-default-member-config="-" \
                --project=TARGET_PROJECT_ID

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha container fleet config-management enable

        $ gcloud beta container fleet config-management enable
```

### gcloud beta container fleet config-management enable

```text
NAME
    gcloud beta container fleet config-management enable - enable the Config
        Management feature

SYNOPSIS
    gcloud beta container fleet config-management enable
        [--fleet-default-member-config=FLEET_DEFAULT_MEMBER_CONFIG]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container fleet config-management enable

```text
NAME
    gcloud alpha container fleet config-management enable - enable the Config
        Management feature

SYNOPSIS
    gcloud alpha container fleet config-management enable
        [--fleet-default-member-config=FLEET_DEFAULT_MEMBER_CONFIG]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud container fleet config-management enable` | `--fleet-default-member-config=FLEET_DEFAULT_MEMBER_CONFIG` | FLAGS | Path to YAML file, or - to read from stdin, that specifies the fleet-default membership configuration (https://docs.cloud.google.com/kubernetes-engine/fleet-management/docs/manage-features) to create the feature with. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `enable` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/container/fleet/config-management/enable (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
