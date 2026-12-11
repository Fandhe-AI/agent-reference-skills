---
source: https://docs.cloud.google.com/sdk/gcloud/reference/container/fleet/policycontroller/update
---

# gcloud container fleet policycontroller update

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud container fleet policycontroller update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud container fleet policycontroller update - updates the configuration
        of Policy Controller Feature

SYNOPSIS
    gcloud container fleet policycontroller update
        [--all-memberships | [--memberships=[MEMBERSHIPS,...]
          : --location=LOCATION] --origin=ORIGIN
          | --audit-interval=AUDIT_INTERVAL
          --constraint-violation-limit=CONSTRAINT_VIOLATION_LIMIT
          --version=VERSION --clear-exemptable-namespaces
          | --exemptable-namespaces=EXEMPTABLE_NAMESPACES --log-denies
          | --no-log-denies --monitoring=MONITORING
          | --no-monitoring --mutation | --no-mutation --referential-rules
          | --no-referential-rules] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Updates the configuration of the Policy Controller installation

EXAMPLES
    To change the installed version, run:

        $ gcloud container fleet policycontroller update --version=VERSION \
            --project=PROJECT_ID

    To modify the audit interval to 120 seconds, run:

        $ gcloud container fleet policycontroller update --audit-interval=120 \
            --project=PROJECT_ID

FLAGS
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

     At most one of these can be specified:

       --origin=ORIGIN
          If --origin=FLEET will set the configuration of the membership to the
          fleet default.

          ORIGIN must be (only one value is supported): FLEET.

       Or at least one of these can be specified:

         --audit-interval=AUDIT_INTERVAL
            How often Policy Controller will audit resources, in seconds.

         --constraint-violation-limit=CONSTRAINT_VIOLATION_LIMIT
            The number of violations stored on the constraint resource. Must be
            greater than 0.

         --version=VERSION
            The version of Policy Controller to install; defaults to latest
            version.

         Exemptable Namespace flags.

         At most one of these can be specified:

           --clear-exemptable-namespaces
              Removes any namespace exemptions, enabling Policy Controller on
              all namespaces. Setting this flag will overwrite currently
              exempted namespaces, not append.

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
              Monitoring backend options Policy Controller should export
              metrics to, separated by commas if multiple are supplied. Setting
              this flag will overwrite currently enabled backends, not append.
              Options: prometheus, cloudmonitoring

           --no-monitoring
              Include this flag to disable the monitoring configuration of
              Policy Controller.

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

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha container fleet policycontroller update

        $ gcloud beta container fleet policycontroller update
```

### gcloud beta container fleet policycontroller update

```text
NAME
    gcloud beta container fleet policycontroller update - updates the
        configuration of Policy Controller Feature

SYNOPSIS
    gcloud beta container fleet policycontroller update
        [--all-memberships | [--memberships=[MEMBERSHIPS,...]
          : --location=LOCATION] --origin=ORIGIN
          | --audit-interval=AUDIT_INTERVAL
          --constraint-violation-limit=CONSTRAINT_VIOLATION_LIMIT
          --version=VERSION --clear-exemptable-namespaces
          | --exemptable-namespaces=EXEMPTABLE_NAMESPACES --log-denies
          | --no-log-denies --monitoring=MONITORING
          | --no-monitoring --mutation | --no-mutation --referential-rules
          | --no-referential-rules] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container fleet policycontroller update

```text
NAME
    gcloud alpha container fleet policycontroller update - updates the
        configuration of Policy Controller Feature

SYNOPSIS
    gcloud alpha container fleet policycontroller update
        [--all-memberships | [--memberships=[MEMBERSHIPS,...]
          : --location=LOCATION] --origin=ORIGIN
          | --audit-interval=AUDIT_INTERVAL
          --constraint-violation-limit=CONSTRAINT_VIOLATION_LIMIT
          --version=VERSION --clear-exemptable-namespaces
          | --exemptable-namespaces=EXEMPTABLE_NAMESPACES --log-denies
          | --no-log-denies --monitoring=MONITORING
          | --no-monitoring --mutation | --no-mutation --referential-rules
          | --no-referential-rules] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud container fleet policycontroller update` | `--all-memberships` | FLAGS | If supplied, apply to all Policy Controllers memberships in the fleet. |
| `gcloud container fleet policycontroller update` | `--memberships=[MEMBERSHIPS,...]` | FLAGS | IDs of the memberships or fully qualified identifiers for the memberships. |
| `gcloud container fleet policycontroller update` | `--location=LOCATION` | FLAGS | Location for the memberships. |
| `gcloud container fleet policycontroller update` | `--origin=ORIGIN` | FLAGS | If --origin=FLEET will set the configuration of the membership to the fleet default. |
| `gcloud container fleet policycontroller update` | `--audit-interval=AUDIT_INTERVAL` | FLAGS | How often Policy Controller will audit resources, in seconds. |
| `gcloud container fleet policycontroller update` | `--constraint-violation-limit=CONSTRAINT_VIOLATION_LIMIT` | FLAGS | The number of violations stored on the constraint resource. |
| `gcloud container fleet policycontroller update` | `--version=VERSION` | FLAGS | The version of Policy Controller to install; defaults to latest version. |
| `gcloud container fleet policycontroller update` | `--clear-exemptable-namespaces` | FLAGS | Removes any namespace exemptions, enabling Policy Controller on all namespaces. |
| `gcloud container fleet policycontroller update` | `--exemptable-namespaces=EXEMPTABLE_NAMESPACES` | FLAGS | Namespaces that Policy Controller should ignore, separated by commas if multiple are supplied. |
| `gcloud container fleet policycontroller update` | `--log-denies` | FLAGS | If set, log all denies and dry run failures. |
| `gcloud container fleet policycontroller update` | `--no-log-denies` | FLAGS | If set, disable all log denies. |
| `gcloud container fleet policycontroller update` | `--monitoring=MONITORING` | FLAGS | Monitoring backend options Policy Controller should export metrics to, separated by commas if multiple are supplied. |
| `gcloud container fleet policycontroller update` | `--no-monitoring` | FLAGS | Include this flag to disable the monitoring configuration of Policy Controller. |
| `gcloud container fleet policycontroller update` | `--mutation` | FLAGS | If set, enable support for mutation. |
| `gcloud container fleet policycontroller update` | `--no-mutation` | FLAGS | Disables mutation support. |
| `gcloud container fleet policycontroller update` | `--referential-rules` | FLAGS | If set, enable support for referential constraints. |
| `gcloud container fleet policycontroller update` | `--no-referential-rules` | FLAGS | Disables referential rules support. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Deprecated product: "Policy Controller is deprecated as of November 12, 2026, and reaches end of support on December 31, 2027. In version 1.39 and later, Google Kubernetes Engine (GKE) clusters don't support Policy Controller." Migrate admission policies to Kubernetes ValidatingAdmissionPolicies or self-managed OPA Gatekeeper (see `config-sync-policy/policy-controller-deprecation.md`; https://docs.cloud.google.com/kubernetes-engine/docs/deprecations/policy-controller, retrieved 2026-11-16).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/container/fleet/policycontroller/update (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
