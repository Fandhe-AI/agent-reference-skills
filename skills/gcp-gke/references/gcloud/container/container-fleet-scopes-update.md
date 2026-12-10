---
source: https://docs.cloud.google.com/sdk/gcloud/reference/container/fleet/scopes/update
---

# gcloud container fleet scopes update

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud container fleet scopes update

Adapted (not in the official docs): in this help text, the `--clear-labels` examples in the flag descriptions add the arguments that the SYNOPSIS requires and the target project (`SCOPE_ID --location=LOCATION --project=PROJECT_ID`); the `update` example names the target project with the `PROJECT_ID` placeholder, and adds `--location=LOCATION`, which the SYNOPSIS requires; the `update` example is removed (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud container fleet scopes update - update a scope

SYNOPSIS
    gcloud container fleet scopes update (SCOPE : --location=LOCATION)
        [--update-labels=[KEY=VALUE,...]]
        [--update-namespace-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]]
        [--clear-namespace-labels | --remove-namespace-labels=[KEY,...]]
        [--default-upgrade-soaking=DEFAULT_UPGRADE_SOAKING
          --remove-upgrade-soaking-overrides
          | --add-upgrade-soaking-override=ADD_UPGRADE_SOAKING_OVERRIDE
          --upgrade-selector=[name=NAME],[version=VERSION]
          --reset-upstream-scope | --upstream-scope=UPSTREAM_SCOPE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update an existing Fleet Scope.

EXAMPLES
    First retrieve the ID of the scope using the command below.

        $ gcloud container fleet scopes list \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Scope resource - fleet scope resource. The arguments in this group can be
     used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument scope on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       SCOPE
          ID of the scope or fully qualified identifier for the scope.

          To set the scope attribute:
          + provide the argument scope on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location name.

          To set the location attribute:
          + provide the argument scope on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + global is the only supported location.

FLAGS
     --update-labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to update. If a label exists, its value
        is modified. Otherwise, a new label is created.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     --update-namespace-labels=[KEY=VALUE,...]
        List of scope-level label KEY=VALUE pairs to update in the cluster
        namespace. If a label exists, its value is modified. Otherwise, a new
        label is' created.

     At most one of these can be specified:

       --clear-labels
          Remove all labels. If --update-labels is also specified then
          --clear-labels is applied first.

          For example, to remove all labels:

              $ gcloud container fleet scopes update SCOPE_ID --location=LOCATION --project=PROJECT_ID --clear-labels

          To remove all existing labels and create two new labels, foo and baz:

              $ gcloud container fleet scopes update SCOPE_ID --location=LOCATION --project=PROJECT_ID --clear-labels \
                --update-labels foo=bar,baz=qux

       --remove-labels=[KEY,...]
          List of label keys to remove. If a label does not exist it is
          silently ignored. If --update-labels is also specified then
          --update-labels is applied first.

     At most one of these can be specified:

       --clear-namespace-labels
          Remove all scope-level labels from the cluster namespace. If
          --update-namespace-labels is also specified then
          --clear-namespace-labels is applied first.

          For example, to remove all labels:

              $ gcloud container fleet scopes update scope_name \
                --clear-namespace-labels

          To remove all existing scope-level labels and create two new labels,
          foo and baz:

              $ gcloud container fleet scopes update scope_name \
                --clear-namespace-labels \
                --update-namespace-labels foo=bar,baz=qux

       --remove-namespace-labels=[KEY,...]
          List of scope-level label keys to remove in the cluster namespace. If
          a label does not exist it is silently ignored. If
          --update-namespace-labels is also specified then
          --update-namespace-labels is applied first.

     Rollout Sequencing

     --default-upgrade-soaking=DEFAULT_UPGRADE_SOAKING
        Configures the default soaking duration for each upgrade propagating
        through the current scope to become "COMPLETE". Soaking begins after
        all clusters in the scope are on the target version, or after 30 days
        if all cluster upgrades are not complete. Once an upgrade state becomes
        "COMPLETE", it will automatically be propagated to the downstream
        scope. Max is 30 days.

        See $ gcloud topic datetimes for information on duration formats.

        To configure Rollout Sequencing for a given scope, SCOPE_NAME, this
        attribute must be set. To do this while specifying a default soaking
        duration of 7 days, run:

            $ gcloud container fleet scopes update SCOPE_NAME \
                default-upgrade-soaking=7d

     At most one of these can be specified:

       --remove-upgrade-soaking-overrides
          Removes soaking time overrides for all upgrades propagating through
          the current scope. Consequently, all upgrades will follow the soak
          time configured by --default-upgrade-soaking until new overrides are
          configured with --add_upgrade_soaking_override and
          --upgrade_selector.

          To remove all soaking time overrides configured for SCOPE_NAME, run:

              $ gcloud container fleet scopes update SCOPE_NAME \
                  --remove-upgrade-soaking-overrides

       Or at least one of these can be specified:

         Upgrade soaking override.

         Defines a specific soaking time override for a particular upgrade
         propagating through the current scope that supercedes the default
         soaking duration configured by --default-upgrade-soaking.

         To set an upgrade soaking override of 12 hours for the upgrade with
         name, k8s_control_plane, and version, 1.23.1-gke.1000, run:

             $ gcloud container fleet scopes update SCOPE_NAME \
               --add-upgrade-soaking-override=12h \
               --upgrade-selector=name="k8s_control_plane",version="1.23.1-gke.1000"

         --add-upgrade-soaking-override=ADD_UPGRADE_SOAKING_OVERRIDE
            Overrides the soaking time for a particular upgrade name and
            version propagating through the current scope. Set soaking to 0
            days to bypass soaking and fast-forward the upgrade to the
            downstream scope.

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

       --reset-upstream-scope
          Clears the relationship between the current scope and its upstream
          scope in the rollout sequence.

          To remove the link between SCOPE_NAME and its upstream scope, run:

              $ gcloud container fleet scopes update SCOPE_NAME \
                  --reset-upstream-scope

       --upstream-scope=UPSTREAM_SCOPE
          Full resource name of the upstream scope in the format of
          projects/{project}/locations/{location}/scopes/{scope}. GKE will
          finish upgrades on the upstream scope before applying the same
          upgrades to the current scope.

          To configure the upstream scope for SCOPE_NAME, run:

              $ gcloud container fleet scopes update SCOPE_NAME \
                --upstream-scope=projects/{upstream_project}/locations/global/scopes/{upstream_scope}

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

        $ gcloud alpha container fleet scopes update

        $ gcloud beta container fleet scopes update
```

Adapted (not in the official docs): runnable form of the example(s) above: the commands are rewritten so that they run as described (see Notes) and the corrections listed in Notes are applied.

```bash
gcloud container fleet scopes update SCOPE_NAME \
    --default-upgrade-soaking=7d \
    --project=PROJECT_ID \
    --location=LOCATION
```

### gcloud beta container fleet scopes update

```text
NAME
    gcloud beta container fleet scopes update - update a scope

SYNOPSIS
    gcloud beta container fleet scopes update (SCOPE : --location=LOCATION)
        [--update-labels=[KEY=VALUE,...]]
        [--update-namespace-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]]
        [--clear-namespace-labels | --remove-namespace-labels=[KEY,...]]
        [--default-upgrade-soaking=DEFAULT_UPGRADE_SOAKING
          --remove-upgrade-soaking-overrides
          | --add-upgrade-soaking-override=ADD_UPGRADE_SOAKING_OVERRIDE
          --upgrade-selector=[name=NAME],[version=VERSION]
          --reset-upstream-scope | --upstream-scope=UPSTREAM_SCOPE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container fleet scopes update

```text
NAME
    gcloud alpha container fleet scopes update - update a scope

SYNOPSIS
    gcloud alpha container fleet scopes update (SCOPE : --location=LOCATION)
        [--update-labels=[KEY=VALUE,...]]
        [--update-namespace-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]]
        [--clear-namespace-labels | --remove-namespace-labels=[KEY,...]]
        [--default-upgrade-soaking=DEFAULT_UPGRADE_SOAKING
          --remove-upgrade-soaking-overrides
          | --add-upgrade-soaking-override=ADD_UPGRADE_SOAKING_OVERRIDE
          --upgrade-selector=[name=NAME],[version=VERSION]
          --reset-upstream-scope | --upstream-scope=UPSTREAM_SCOPE]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud container fleet scopes update` | `SCOPE` | POSITIONAL ARGUMENTS | ID of the scope or fully qualified identifier for the scope. |
| `gcloud container fleet scopes update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location name. |
| `gcloud container fleet scopes update` | `--update-labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to update. |
| `gcloud container fleet scopes update` | `--update-namespace-labels=[KEY=VALUE,...]` | FLAGS | List of scope-level label KEY=VALUE pairs to update in the cluster namespace. |
| `gcloud container fleet scopes update` | `--clear-labels` | FLAGS | Remove all labels. |
| `gcloud container fleet scopes update` | `--remove-labels=[KEY,...]` | FLAGS | List of label keys to remove. |
| `gcloud container fleet scopes update` | `--clear-namespace-labels` | FLAGS | Remove all scope-level labels from the cluster namespace. |
| `gcloud container fleet scopes update` | `--remove-namespace-labels=[KEY,...]` | FLAGS | List of scope-level label keys to remove in the cluster namespace. |
| `gcloud container fleet scopes update` | `--default-upgrade-soaking=DEFAULT_UPGRADE_SOAKING` | FLAGS | Configures the default soaking duration for each upgrade propagating through the current scope to become "COMPLETE". |
| `gcloud container fleet scopes update` | `--remove-upgrade-soaking-overrides` | FLAGS | Removes soaking time overrides for all upgrades propagating through the current scope. |
| `gcloud container fleet scopes update` | `--add-upgrade-soaking-override=ADD_UPGRADE_SOAKING_OVERRIDE` | FLAGS | Overrides the soaking time for a particular upgrade name and version propagating through the current scope. |
| `gcloud container fleet scopes update` | `--upgrade-selector=[name=NAME],[version=VERSION]` | FLAGS | Name and version of the upgrade to be overridden where version is a full GKE version. |
| `gcloud container fleet scopes update` | `--reset-upstream-scope` | FLAGS | Clears the relationship between the current scope and its upstream scope in the rollout sequence. |
| `gcloud container fleet scopes update` | `--upstream-scope=UPSTREAM_SCOPE` | FLAGS | Full resource name of the upstream scope in the format of projects/{project}/locations/{location}/scopes/{scope}. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Examples that omit the `--location` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--location=LOCATION`.
- Corrected from the official docs (labels examples in flag descriptions): the `--clear-labels` examples in the flag descriptions of `gcloud container fleet scopes update` (added: `SCOPE_ID --location=LOCATION --project=PROJECT_ID`) give only the command and the labels flags, without the resource and the arguments that the SYNOPSIS requires (they are the common labels help of gcloud); the examples here add them as the SYNOPSIS placeholders, plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property. Replace them with your values.
- Removed from the official examples: the `gcloud container fleet scopes update` example in `gcloud help` names no field to change, and its SYNOPSIS has no update flag that takes a single value to use as a placeholder; see the update flags on this page.
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the `--default-upgrade-soaking` description gives the example `gcloud container fleet scopes update SCOPE_NAME default-upgrade-soaking=7d` without the leading `--`, so `default-upgrade-soaking=7d` would be parsed as an extra positional argument; the flag in the SYNOPSIS and FLAGS is `--default-upgrade-soaking`, and the runnable form uses `--default-upgrade-soaking=7d`. The `--remove-upgrade-soaking-overrides` description also refers to `--add_upgrade_soaking_override`; the flag is `--add-upgrade-soaking-override`.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected and Removed lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected and Removed lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/container/fleet/scopes/update (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
