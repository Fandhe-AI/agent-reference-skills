---
source: https://docs.cloud.google.com/sdk/gcloud/reference/container/fleet/mesh/update
---

# gcloud container fleet mesh update

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud container fleet mesh update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud container fleet mesh update - update the configuration of the
        Service Mesh Feature

SYNOPSIS
    gcloud container fleet mesh update
        (--fleet-default-member-config=FLEET_DEFAULT_MEMBER_CONFIG
          | [(--origin=ORIGIN --config-api=CONFIG_API
          | --control-plane=CONTROL_PLANE | --management=MANAGEMENT)
          : [--memberships=[MEMBERSHIPS,...] : --location=LOCATION]])
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update the Service Mesh Feature Spec of a Membership.

EXAMPLES
    To update the control plane management of comma separated Memberships like
    membership1,membership2, run:

        $ gcloud container fleet mesh update \
            --memberships=membership1,membership2 \
            --control-plane=CONTROL_PLANE \
            --project=PROJECT_ID

REQUIRED FLAGS
     Exactly one of these must be specified:

       --fleet-default-member-config=FLEET_DEFAULT_MEMBER_CONFIG
          The path to a service-mesh.yaml configuration file.

              To enable the Service Mesh Feature with a fleet-level default
              membership configuration, run:

              $ gcloud container fleet mesh update \
              --fleet-default-member-config=/path/to/service-mesh.yaml

       Or at least one of these can be specified:

         At least one of these must be specified:

           --origin=ORIGIN
              Changing the origin of the membership. ORIGIN must be (only one
              value is supported): fleet.

           At most one of these can be specified:

             --config-api=CONFIG_API
                The API to use for mesh configuration. CONFIG_API must be one
                of: istio, gateway.

             --control-plane=CONTROL_PLANE
                (DEPRECATED) Control plane management to update to.

                The --control-plane flag is now deprecated. Please use
                --management instead. See
                https://cloud.google.com/service-mesh/docs/managed/provision-managed-anthos-service-mesh.
                CONTROL_PLANE must be one of: automatic, manual, unspecified.

             --management=MANAGEMENT
                The management mode to update to. MANAGEMENT must be one of:
                automatic, manual.

         Membership resource - The group of arguments defining one or more
         memberships. The arguments in this group can be used to specify the
         attributes of this resource. (NOTE) Some attributes are not given
         arguments in this group but can be set in other ways.

         To set the project attribute:
          - provide the argument --memberships on the command line with a
            fully specified name;
          - provide the argument --project on the command line;
          - set the property core/project.

         --memberships=[MEMBERSHIPS,...]
            IDs of the memberships or fully qualified identifiers for the
            memberships.

            To set the memberships attribute:
            - provide the argument --memberships on the command line.

            This flag argument must be specified if any of the other arguments
            in this group are specified.

         --location=LOCATION
            Location for the memberships.

            To set the location attribute:
            - provide the argument --memberships on the command line with a
              fully specified name;
            - provide the argument --location on the command line;
            - set the property gkehub/location.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha container fleet mesh update

        $ gcloud beta container fleet mesh update
```

### gcloud beta container fleet mesh update

```text
NAME
    gcloud beta container fleet mesh update - update the configuration of the
        Service Mesh Feature

SYNOPSIS
    gcloud beta container fleet mesh update
        (--fleet-default-member-config=FLEET_DEFAULT_MEMBER_CONFIG
          | [(--origin=ORIGIN --config-api=CONFIG_API
          | --control-plane=CONTROL_PLANE | --management=MANAGEMENT)
          : [--memberships=[MEMBERSHIPS,...] : --location=LOCATION]])
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container fleet mesh update

```text
NAME
    gcloud alpha container fleet mesh update - update the configuration of the
        Service Mesh Feature

SYNOPSIS
    gcloud alpha container fleet mesh update
        (--fleet-default-member-config=FLEET_DEFAULT_MEMBER_CONFIG
          | --modernization-compatibility=MODERNIZATION_COMPATIBILITY
          | --modernization-strategy=MODERNIZATION_STRATEGY
          | [(--origin=ORIGIN --config-api=CONFIG_API
          | --control-plane=CONTROL_PLANE
          | --management=MANAGEMENT) : --membership=MEMBERSHIP
          | [--memberships=[MEMBERSHIPS,...] : --location=LOCATION]])
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud container fleet mesh update` | `--fleet-default-member-config=FLEET_DEFAULT_MEMBER_CONFIG` | REQUIRED FLAGS | The path to a service-mesh.yaml configuration file. |
| `gcloud container fleet mesh update` | `--origin=ORIGIN` | REQUIRED FLAGS | Changing the origin of the membership. |
| `gcloud container fleet mesh update` | `--config-api=CONFIG_API` | REQUIRED FLAGS | The API to use for mesh configuration. |
| `gcloud container fleet mesh update` | `--control-plane=CONTROL_PLANE` | REQUIRED FLAGS | (DEPRECATED) Control plane management to update to. |
| `gcloud container fleet mesh update` | `--management=MANAGEMENT` | REQUIRED FLAGS | The management mode to update to. |
| `gcloud container fleet mesh update` | `--memberships=[MEMBERSHIPS,...]` | REQUIRED FLAGS | IDs of the memberships or fully qualified identifiers for the memberships. |
| `gcloud container fleet mesh update` | `--location=LOCATION` | REQUIRED FLAGS | Location for the memberships. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Deprecated (quoted from the 593.0.0 help; the migration target is the one the help names): `gcloud container fleet mesh update --control-plane`: "The --control-plane flag is now deprecated. Please use --management instead. See https://cloud.google.com/service-mesh/docs/managed/provision-managed-anthos-service-mesh.".
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/container/fleet/mesh/update (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
