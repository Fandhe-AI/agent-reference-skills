---
source: https://docs.cloud.google.com/sdk/gcloud/reference/container/fleet/clusterupgrade/update
---

# gcloud container fleet clusterupgrade update

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud container fleet clusterupgrade update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud container fleet clusterupgrade update - update the clusterupgrade
        feature for a fleet within a given project

SYNOPSIS
    gcloud container fleet clusterupgrade update
        [--default-upgrade-soaking=DEFAULT_UPGRADE_SOAKING]
        [--remove-upgrade-soaking-overrides
          | --add-upgrade-soaking-override=ADD_UPGRADE_SOAKING_OVERRIDE
          --upgrade-selector=[name=NAME],[version=VERSION]]
        [--reset-upstream-fleet | --upstream-fleet=UPSTREAM_FLEET]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update the clusterupgrade feature for a fleet within a given project.

EXAMPLES
    To update the clusterupgrade feature for the current fleet, run:

        $ gcloud container fleet clusterupgrade update \
            --default-upgrade-soaking=DEFAULT_UPGRADE_SOAKING \
            --project=PROJECT_ID

FLAGS
     --default-upgrade-soaking=DEFAULT_UPGRADE_SOAKING
        Note: This flag only applies to Rollout Sequencing v1, not Rollout
        Sequencing v2 (which uses custom stages). If using Rollout Sequencing
        v1 and this flag is not provided, a default value of 7 days will be
        used.

        Configures the default soaking duration for each upgrade propagating
        through the current fleet to become "COMPLETE". Soaking begins after
        all clusters in the fleet are on the target version, or after 30 days
        if all cluster upgrades are not complete. Once an upgrade state becomes
        "COMPLETE", it will automatically be propagated to the downstream
        fleet. Max is 30 days.

        To configure Rollout Sequencing for a fleet, this attribute must be
        set. To do this while specifying a default soaking duration of 7 days,
        run:

            $ gcloud container fleet clusterupgrade update \
                --default-upgrade-soaking=7d

     At most one of these can be specified:

       --remove-upgrade-soaking-overrides
          Removes soaking time overrides for all upgrades propagating through
          the current fleet. Consequently, all upgrades will follow the soak
          time configured by --default-upgrade-soaking until new overrides are
          configured with --add_upgrade_soaking_override and
          --upgrade_selector.

          To remove all configured soaking time overrides, run:

              $ gcloud container fleet clusterupgrade update \
                  --remove-upgrade-soaking-overrides

       Or at least one of these can be specified:

         Upgrade soaking override.

         Defines a specific soaking time override for a particular upgrade
         propagating through the current fleet that supercedes the default
         soaking duration configured by --default-upgrade-soaking.

         To set an upgrade soaking override of 12 hours for the upgrade with
         name, k8s_control_plane, and version, 1.23.1-gke.1000, run:

             $ gcloud container fleet clusterupgrade update               \
                 --add-upgrade-soaking-override=12h               \
                 --upgrade-selector=name="k8s_control_plane",\
             version="1.23.1-gke.1000"

         --add-upgrade-soaking-override=ADD_UPGRADE_SOAKING_OVERRIDE
            Overrides the soaking time for a particular upgrade name and
            version propagating through the current fleet. Set soaking to 0
            days to bypass soaking and fast-forward the upgrade to the
            downstream fleet.

            See $ gcloud topic datetimes for information on duration formats.

            This flag argument must be specified if any of the other arguments
            in this group are specified.

         --upgrade-selector=[name=NAME],[version=VERSION]
            Name and version of the upgrade to be overridden where version is a
            full GKE version. Currently, name can be either k8s_control_plane
            or k8s_node.

            This flag argument must be specified if any of the other arguments
            in this group are specified.

     At most one of these can be specified:

       --reset-upstream-fleet
          Clears the relationship between the current fleet and its upstream
          fleet in the rollout sequence.

          To remove the link between the current fleet and its upstream fleet,
          run:

              $ gcloud container fleet clusterupgrade update --reset-upstream-fleet

       --upstream-fleet=UPSTREAM_FLEET
          The upstream fleet. GKE will finish upgrades on the upstream fleet
          before applying the same upgrades to the current fleet.

          To configure the upstream fleet, run:

              $ gcloud container fleet clusterupgrade update             \
                  --upstream-fleet={upstream_fleet}

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha container fleet clusterupgrade update

        $ gcloud beta container fleet clusterupgrade update
```

### gcloud beta container fleet clusterupgrade update

```text
NAME
    gcloud beta container fleet clusterupgrade update - update the
        clusterupgrade feature for a fleet within a given project

SYNOPSIS
    gcloud beta container fleet clusterupgrade update
        [--default-upgrade-soaking=DEFAULT_UPGRADE_SOAKING]
        [--remove-upgrade-soaking-overrides
          | --add-upgrade-soaking-override=ADD_UPGRADE_SOAKING_OVERRIDE
          --upgrade-selector=[name=NAME],[version=VERSION]]
        [--reset-upstream-fleet | --upstream-fleet=UPSTREAM_FLEET]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container fleet clusterupgrade update

```text
NAME
    gcloud alpha container fleet clusterupgrade update - update the
        clusterupgrade feature for a fleet within a given project

SYNOPSIS
    gcloud alpha container fleet clusterupgrade update
        [--default-upgrade-soaking=DEFAULT_UPGRADE_SOAKING]
        [--remove-upgrade-soaking-overrides
          | --add-upgrade-soaking-override=ADD_UPGRADE_SOAKING_OVERRIDE
          --upgrade-selector=[name=NAME],[version=VERSION]]
        [--reset-upstream-fleet | --upstream-fleet=UPSTREAM_FLEET]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud container fleet clusterupgrade update` | `--default-upgrade-soaking=DEFAULT_UPGRADE_SOAKING` | FLAGS | Note: This flag only applies to Rollout Sequencing v1, not Rollout Sequencing v2 (which uses custom stages). |
| `gcloud container fleet clusterupgrade update` | `--remove-upgrade-soaking-overrides` | FLAGS | Removes soaking time overrides for all upgrades propagating through the current fleet. |
| `gcloud container fleet clusterupgrade update` | `--add-upgrade-soaking-override=ADD_UPGRADE_SOAKING_OVERRIDE` | FLAGS | Overrides the soaking time for a particular upgrade name and version propagating through the current fleet. |
| `gcloud container fleet clusterupgrade update` | `--upgrade-selector=[name=NAME],[version=VERSION]` | FLAGS | Name and version of the upgrade to be overridden where version is a full GKE version. |
| `gcloud container fleet clusterupgrade update` | `--reset-upstream-fleet` | FLAGS | Clears the relationship between the current fleet and its upstream fleet in the rollout sequence. |
| `gcloud container fleet clusterupgrade update` | `--upstream-fleet=UPSTREAM_FLEET` | FLAGS | The upstream fleet. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (the help text above is verbatim): the `--remove-upgrade-soaking-overrides` description refers to `--add_upgrade_soaking_override`; the flag in the SYNOPSIS and FLAGS is `--add-upgrade-soaking-override`.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/container/fleet/clusterupgrade/update (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
