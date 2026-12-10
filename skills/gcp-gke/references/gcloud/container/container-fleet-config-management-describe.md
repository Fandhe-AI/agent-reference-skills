---
source: https://docs.cloud.google.com/sdk/gcloud/reference/container/fleet/config-management/describe
---

# gcloud container fleet config-management describe

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud container fleet config-management describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud container fleet config-management describe - describe the Config
        Management feature

SYNOPSIS
    gcloud container fleet config-management describe
        [--view=VIEW : --filter=EXPRESSION --sort-by=[FIELD,...]]
        [--memberships=[MEMBERSHIPS,...] : --location=LOCATION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe the Config Management feature.

EXAMPLES
    To describe the entire Config Management feature, run:

        $ gcloud container fleet config-management describe \
            --project=PROJECT_ID

    To describe select membership configurations, run:

        $ gcloud container fleet config-management describe \
            --memberships=example-membership-1,example-membership-2 \
            --project=PROJECT_ID

    To list the membership configurations, run:

        $ gcloud container fleet config-management describe --view=list \
            --project=PROJECT_ID

      MEMBERSHIP            LOCATION     STATUS  INSTALL_STATE              STOP_STATE   SYNC_STATE     VERSION  SYNCED_TO_FLEET_DEFAULT
      example-membership-1  asia-east1   OK      CONFIG_SYNC_NOT_INSTALLED               NOT_INSTALLED           FLEET_DEFAULT_NOT_CONFIGURED
      example-membership-2  us-central1  OK      CONFIG_SYNC_INSTALLED      NOT_STOPPED  SYNCED         1.22.0   FLEET_DEFAULT_NOT_CONFIGURED
      example-membership-3  us-central1  ERROR   CONFIG_SYNC_INSTALLED      NOT_STOPPED  ERROR          1.21.3   FLEET_DEFAULT_NOT_CONFIGURED

FLAGS
     --view=VIEW
        View of the feature. VIEW must be one of:

         config
            Membership configuration in a format that is passable to the
            --config flag on the update command. Note that the configuration
            includes any deprecated fields that are set. Errors if
            --memberships does not specify exactly one membership.

            To describe the configuration for a given membership, run:

                $ gcloud container fleet config-management describe --view=config \
                    --memberships=example-membership-1

         fleet-default-member-config
            Fleet-default membership configuration
            (https://docs.cloud.google.com/kubernetes-engine/fleet-management/docs/manage-features)
            in a format that is passable to the --fleet-default-member-config
            flag on the enable and update commands. Note that the configuration
            includes any deprecated fields that are set. Errors if the
            fleet-default membership configuration is not set on the feature.
            Errors if specified with the --memberships flag. Tab to
            auto-complete this flag value.
         full
            Default view. Prints the entire feature.
         list
            List of membership configurations. Default format is a table
            summary.

            The SYNCED_TO_FLEET_DEFAULT column may display UNKNOWN for any
            membership whose configuration has not been updated since the
            fleet-default membership configuration
            (https://docs.cloud.google.com/kubernetes-engine/fleet-management/docs/manage-features)
            enablement.

            To view the underlying configurations instead of the table summary
            for select memberships, run:

                $ gcloud container fleet config-management describe --view=list \
                    --format=yaml \
                    --memberships=example-membership-1,example-membership-2

     List command flags. Only specify when --view=list. Does not include
     support for --limit.

     --filter=EXPRESSION
        Apply a Boolean filter EXPRESSION to each resource item to be listed.
        If the expression evaluates True, then that item is listed. For more
        details and examples of filter expressions, run $ gcloud topic filters.
        This flag interacts with other flags that are applied in this order:
        --flatten, --sort-by, --filter, --limit.

        To filter for memberships with an overall status of ERROR, use the
        COLUMN~VALUE pattern and run:

            $ gcloud container fleet config-management describe --view=list \
                --filter=STATUS~ERROR

        To filter for memberships that are synced to the fleet-default
        membership configuration, run:

            $ gcloud container fleet config-management describe --view=list \
                --filter="spec.origin.type.synced_to_fleet_default()~YES"

        SYNCED_TO_FLEET_DEFAULT is the only column that requires filtering on
        the underlying configuration field instead of the column name. An
        alternative is to --sort-by=SYNCED_TO_FLEET_DEFAULT and filter by eye.

        To filter on a configuration field not in the table summary, in this
        case the Config Sync repo, run:

            $ gcloud container fleet config-management describe --view=list \
                --format=yaml \
                --filter="spec.configmanagement.configSync.git.syncRepo~https://\
            github.com/GoogleCloudPlatform/anthos-config-management-samples.git"

     --sort-by=[FIELD,...]
        Comma-separated list of resource field key names to sort by. The
        default order is ascending. Prefix a field with ``~'' for descending
        order on that field. This flag interacts with other flags that are
        applied in this order: --flatten, --sort-by, --filter, --limit.

        The default sort order is by the LOCATION, then MEMBERSHIP table
        columns.

        To sort the table by VERSION instead, run:

            $ gcloud container fleet config-management describe --view=list \
                --sort-by=VERSION

        To sort by a configuration field not in the table summary, in this case
        the Config Sync repo, and print its values in a table, run:

            $ gcloud container fleet config-management describe --view=list \
                --sort-by="spec.configmanagement.configSync.git.syncRepo" \
                --format="table(MEMBERSHIP,LOCATION,spec.configmanagement.config\
            Sync.git.syncRepo:label=REPO)"

MEMBERSHIP FLAGS
     Memberships to print configurations for. Errors if a specified membership
     does not have a configuration for this feature.

     Membership resource - The group of arguments defining one or more
     memberships. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --memberships on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --memberships=[MEMBERSHIPS,...]
        IDs of the memberships or fully qualified identifiers for the
        memberships.

        To set the memberships attribute:
        * provide the argument --memberships on the command line.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --location=LOCATION
        Location for the memberships.

        To set the location attribute:
        * provide the argument --memberships on the command line with a fully
          specified name;
        * provide the argument --location on the command line;
        * set the property gkehub/location.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha container fleet config-management describe

        $ gcloud beta container fleet config-management describe
```

### gcloud beta container fleet config-management describe

```text
NAME
    gcloud beta container fleet config-management describe - describe the
        Config Management feature

SYNOPSIS
    gcloud beta container fleet config-management describe
        [--view=VIEW : --filter=EXPRESSION --sort-by=[FIELD,...]]
        [--memberships=[MEMBERSHIPS,...] : --location=LOCATION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container fleet config-management describe

```text
NAME
    gcloud alpha container fleet config-management describe - describe the
        Config Management feature

SYNOPSIS
    gcloud alpha container fleet config-management describe
        [--view=VIEW : --filter=EXPRESSION --sort-by=[FIELD,...]]
        [--memberships=[MEMBERSHIPS,...] : --location=LOCATION]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud container fleet config-management describe` | `--view=VIEW` | FLAGS | View of the feature. |
| `gcloud container fleet config-management describe` | `--filter=EXPRESSION` | FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud container fleet config-management describe` | `--sort-by=[FIELD,...]` | FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud container fleet config-management describe` | `--memberships=[MEMBERSHIPS,...]` | MEMBERSHIP FLAGS | IDs of the memberships or fully qualified identifiers for the memberships. |
| `gcloud container fleet config-management describe` | `--location=LOCATION` | MEMBERSHIP FLAGS | Location for the memberships. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/container/fleet/config-management/describe (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
