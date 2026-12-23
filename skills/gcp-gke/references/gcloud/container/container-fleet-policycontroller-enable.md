---
source: https://docs.cloud.google.com/sdk/gcloud/reference/container/fleet/policycontroller/enable
---

# gcloud container fleet policycontroller enable

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud container fleet policycontroller enable

Adapted (not in the official docs): in this help text, the `enable` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud container fleet policycontroller enable - enable Policy Controller
        Feature

SYNOPSIS
    gcloud container fleet policycontroller enable
        [--all-memberships | [--memberships=[MEMBERSHIPS,...]
          : --location=LOCATION] --audit-interval=AUDIT_INTERVAL
          --constraint-violation-limit=CONSTRAINT_VIOLATION_LIMIT --no-content
          --no-default-bundles --version=VERSION --clear-exemptable-namespaces
          | --exemptable-namespaces=EXEMPTABLE_NAMESPACES --log-denies
          | --no-log-denies --monitoring=MONITORING
          | --no-monitoring --mutation | --no-mutation --referential-rules
          | --no-referential-rules
          | --fleet-default-member-config=FLEET_DEFAULT_MEMBER_CONFIG
          | --no-fleet-default-member-config] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Enables the Policy Controller Feature in a fleet.

    (DEPRECATED) Policy Controller is deprecated as of November 12, 2026, and
    reaches end of support on December 31, 2027. Starting January 31, 2027, you
    can't enable Policy Controller in fleet host projects that don't already
    have Policy Controller enabled. Google Kubernetes Engine (GKE) blocks
    upgrades to version 1.39 and later for clusters that have Policy Controller
    installed, and clusters that run GKE version 1.39 and later don't support
    Policy Controller.

    To keep enforcing admission policies, migrate to Kubernetes
    ValidatingAdmissionPolicies, Pod Security Admission, or self-managed Open
    Policy Agent (OPA) Gatekeeper. For migration steps, see
    https://cloud.google.com/kubernetes-engine/docs/deprecations/policy-controller.
    For more information, see
    https://cloud.google.com/kubernetes-engine/docs/deprecations.

EXAMPLES
    To enable the Policy Controller Feature, run:

        $ gcloud container fleet policycontroller enable \
            --project=PROJECT_ID

FLAGS
     At most one of these can be specified:

       Membership flags.

       At most one of these can be specified:

         --all-memberships
            If supplied, apply to all Policy Controllers memberships in the
            fleet.

         Or at least one of these can be specified:

           Membership resource - The group of arguments defining one or more
           memberships. The arguments in this group can be used to specify the
           attributes of this resource. (NOTE) Some attributes are not given
           arguments in this group but can be set in other ways.

           To set the project attribute:
            o provide the argument --memberships on the command line with a
              fully specified name;
            o provide the argument --project on the command line;
            o set the property core/project.

           --memberships=[MEMBERSHIPS,...]
              IDs of the memberships or fully qualified identifiers for the
              memberships.

              To set the memberships attribute:
              o provide the argument --memberships on the command line.

              This flag argument must be specified if any of the other
              arguments in this group are specified.

           --location=LOCATION
              Location for the memberships.

              To set the location attribute:
              o provide the argument --memberships on the command line with a
                fully specified name;
              o provide the argument --location on the command line;
              o set the property gkehub/location.

       --audit-interval=AUDIT_INTERVAL
          How often Policy Controller will audit resources, in seconds.

       --constraint-violation-limit=CONSTRAINT_VIOLATION_LIMIT
          The number of violations stored on the constraint resource. Must be
          greater than 0.

       --no-content
          If set, Policy content, including the template library and policy
          bundles, will not be installed.

       --no-default-bundles
          If set, skip installing the default bundle of policy-essentials.

       --version=VERSION
          The version of Policy Controller to install; defaults to latest
          version.

       Exemptable Namespace flags.

       At most one of these can be specified:

         --clear-exemptable-namespaces
            Removes any namespace exemptions, enabling Policy Controller on all
            namespaces. Setting this flag will overwrite currently exempted
            namespaces, not append.

         --exemptable-namespaces=EXEMPTABLE_NAMESPACES
            Namespaces that Policy Controller should ignore, separated by
            commas if multiple are supplied.

       Log Denies flags.

       At most one of these can be specified:

         --log-denies
            If set, log all denies and dry run failures. (To disable, use
            --no-log-denies)

         --no-log-denies
            If set, disable all log denies.

       Monitoring flags.

       At most one of these can be specified:

         --monitoring=MONITORING
            Monitoring backend options Policy Controller should export metrics
            to, separated by commas if multiple are supplied. Setting this flag
            will overwrite currently enabled backends, not append. Options:
            prometheus, cloudmonitoring

         --no-monitoring
            Include this flag to disable the monitoring configuration of Policy
            Controller.

       Mutation flags.

       At most one of these can be specified:

         --mutation
            If set, enable support for mutation. (To disable, use
            --no-mutation)

         --no-mutation
            Disables mutation support.

       Referential Rules flags.

       At most one of these can be specified:

         --referential-rules
            If set, enable support for referential constraints. (To disable,
            use --no-referential-rules)

         --no-referential-rules
            Disables referential rules support.

       Flags for setting Fleet Default Configuration files.

       At most one of these can be specified:

         --fleet-default-member-config=FLEET_DEFAULT_MEMBER_CONFIG
            The path to a policy-controller.yaml configuration file. If
            specified, this configuration will become the default Policy
            Controller configuration for all memberships in your fleet. It can
            be overridden with a membership-specific configuration by using the
            the Update command.

                To enable the Policy Controller Feature with a fleet-level default
                membership configuration, run:

                $ gcloud container fleet policycontroller enable \
                --fleet-default-member-config=/path/to/policy-controller.yaml

         --no-fleet-default-member-config
            Removes the fleet default configuration for policy controller.
            Memberships configured with the fleet default will maintain their
            current configuration.

                $ gcloud container fleet policycontroller enable \
                --no-fleet-default-member-config

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha container fleet policycontroller enable

        $ gcloud beta container fleet policycontroller enable
```

### gcloud beta container fleet policycontroller enable

```text
NAME
    gcloud beta container fleet policycontroller enable - enable Policy
        Controller Feature

SYNOPSIS
    gcloud beta container fleet policycontroller enable
        [--all-memberships | [--memberships=[MEMBERSHIPS,...]
          : --location=LOCATION] --audit-interval=AUDIT_INTERVAL
          --constraint-violation-limit=CONSTRAINT_VIOLATION_LIMIT --no-content
          --no-default-bundles --version=VERSION --clear-exemptable-namespaces
          | --exemptable-namespaces=EXEMPTABLE_NAMESPACES --log-denies
          | --no-log-denies --monitoring=MONITORING
          | --no-monitoring --mutation | --no-mutation --referential-rules
          | --no-referential-rules
          | --fleet-default-member-config=FLEET_DEFAULT_MEMBER_CONFIG
          | --no-fleet-default-member-config] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container fleet policycontroller enable

```text
NAME
    gcloud alpha container fleet policycontroller enable - enable Policy
        Controller Feature

SYNOPSIS
    gcloud alpha container fleet policycontroller enable
        [--all-memberships | [--memberships=[MEMBERSHIPS,...]
          : --location=LOCATION] --audit-interval=AUDIT_INTERVAL
          --constraint-violation-limit=CONSTRAINT_VIOLATION_LIMIT --no-content
          --no-default-bundles --version=VERSION --clear-exemptable-namespaces
          | --exemptable-namespaces=EXEMPTABLE_NAMESPACES --log-denies
          | --no-log-denies --monitoring=MONITORING
          | --no-monitoring --mutation | --no-mutation --referential-rules
          | --no-referential-rules
          | --fleet-default-member-config=FLEET_DEFAULT_MEMBER_CONFIG
          | --no-fleet-default-member-config] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud container fleet policycontroller enable` | `--all-memberships` | FLAGS | If supplied, apply to all Policy Controllers memberships in the fleet. |
| `gcloud container fleet policycontroller enable` | `--memberships=[MEMBERSHIPS,...]` | FLAGS | IDs of the memberships or fully qualified identifiers for the memberships. |
| `gcloud container fleet policycontroller enable` | `--location=LOCATION` | FLAGS | Location for the memberships. |
| `gcloud container fleet policycontroller enable` | `--audit-interval=AUDIT_INTERVAL` | FLAGS | How often Policy Controller will audit resources, in seconds. |
| `gcloud container fleet policycontroller enable` | `--constraint-violation-limit=CONSTRAINT_VIOLATION_LIMIT` | FLAGS | The number of violations stored on the constraint resource. |
| `gcloud container fleet policycontroller enable` | `--no-content` | FLAGS | If set, Policy content, including the template library and policy bundles, will not be installed. |
| `gcloud container fleet policycontroller enable` | `--no-default-bundles` | FLAGS | If set, skip installing the default bundle of policy-essentials. |
| `gcloud container fleet policycontroller enable` | `--version=VERSION` | FLAGS | The version of Policy Controller to install; defaults to latest version. |
| `gcloud container fleet policycontroller enable` | `--clear-exemptable-namespaces` | FLAGS | Removes any namespace exemptions, enabling Policy Controller on all namespaces. |
| `gcloud container fleet policycontroller enable` | `--exemptable-namespaces=EXEMPTABLE_NAMESPACES` | FLAGS | Namespaces that Policy Controller should ignore, separated by commas if multiple are supplied. |
| `gcloud container fleet policycontroller enable` | `--log-denies` | FLAGS | If set, log all denies and dry run failures. |
| `gcloud container fleet policycontroller enable` | `--no-log-denies` | FLAGS | If set, disable all log denies. |
| `gcloud container fleet policycontroller enable` | `--monitoring=MONITORING` | FLAGS | Monitoring backend options Policy Controller should export metrics to, separated by commas if multiple are supplied. |
| `gcloud container fleet policycontroller enable` | `--no-monitoring` | FLAGS | Include this flag to disable the monitoring configuration of Policy Controller. |
| `gcloud container fleet policycontroller enable` | `--mutation` | FLAGS | If set, enable support for mutation. |
| `gcloud container fleet policycontroller enable` | `--no-mutation` | FLAGS | Disables mutation support. |
| `gcloud container fleet policycontroller enable` | `--referential-rules` | FLAGS | If set, enable support for referential constraints. |
| `gcloud container fleet policycontroller enable` | `--no-referential-rules` | FLAGS | Disables referential rules support. |
| `gcloud container fleet policycontroller enable` | `--fleet-default-member-config=FLEET_DEFAULT_MEMBER_CONFIG` | FLAGS | The path to a policy-controller.yaml configuration file. |
| `gcloud container fleet policycontroller enable` | `--no-fleet-default-member-config` | FLAGS | Removes the fleet default configuration for policy controller. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `enable` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Deprecated product: "Policy Controller is deprecated as of November 12, 2026, and reaches end of support on December 31, 2027. In version 1.39 and later, Google Kubernetes Engine (GKE) clusters don't support Policy Controller." Migrate admission policies to Kubernetes ValidatingAdmissionPolicies or self-managed OPA Gatekeeper (see `config-sync-policy/policy-controller-deprecation.md`; https://docs.cloud.google.com/kubernetes-engine/docs/deprecations/policy-controller, retrieved 2026-11-16).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/container/fleet/policycontroller/enable (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
