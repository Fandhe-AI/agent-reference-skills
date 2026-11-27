---
source: https://docs.cloud.google.com/sdk/gcloud/reference/container/fleet/memberships/update
---

# gcloud container fleet memberships update

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud container fleet memberships update

Adapted (not in the official docs): in this help text, the `--clear-labels` examples in the flag descriptions add the arguments that the SYNOPSIS requires (`MEMBERSHIP --location=LOCATION`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud container fleet memberships update - update a membership

SYNOPSIS
    gcloud container fleet memberships update
        (MEMBERSHIP : --location=LOCATION) [--async]
        [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update an existing membership in a fleet.

EXAMPLES
    First retrieve the ID of the membership using the command below. The output
    of this command lists all the fleet's members, with their unique IDs in the
    NAME column:

        $ gcloud container fleet memberships list

    Update a membership for a cluster:

        $ gcloud container fleet memberships update MEMBERSHIP_ID

POSITIONAL ARGUMENTS
     Membership resource - membership resource representing a cluster in Fleet.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument membership on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       MEMBERSHIP
          ID of the membership or fully qualified identifier for the
          membership.

          To set the membership attribute:
          + provide the argument membership on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location name.

          To set the location attribute:
          + provide the argument membership on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + global is the only supported location.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --update-labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to update. If a label exists, its value
        is modified. Otherwise, a new label is created.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     At most one of these can be specified:

       --clear-labels
          Remove all labels. If --update-labels is also specified then
          --clear-labels is applied first.

          For example, to remove all labels:

              $ gcloud container fleet memberships update MEMBERSHIP --location=LOCATION --clear-labels

          To remove all existing labels and create two new labels, foo and baz:

              $ gcloud container fleet memberships update MEMBERSHIP --location=LOCATION --clear-labels \
                --update-labels foo=bar,baz=qux

       --remove-labels=[KEY,...]
          List of label keys to remove. If a label does not exist it is
          silently ignored. If --update-labels is also specified then
          --update-labels is applied first.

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

        $ gcloud alpha container fleet memberships update

        $ gcloud beta container fleet memberships update
```

### gcloud beta container fleet memberships update

```text
NAME
    gcloud beta container fleet memberships update - update a membership

SYNOPSIS
    gcloud beta container fleet memberships update
        (MEMBERSHIP : --location=LOCATION) [--async]
        [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container fleet memberships update

```text
NAME
    gcloud alpha container fleet memberships update - update a membership

SYNOPSIS
    gcloud alpha container fleet memberships update
        (MEMBERSHIP : --location=LOCATION) [--async]
        [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

## Notes

- Corrected from the official docs (labels examples in flag descriptions): the `--clear-labels` examples in the flag descriptions of `gcloud container fleet memberships update` (added: `MEMBERSHIP --location=LOCATION`) give only the command and the labels flags, without the resource and the arguments that the SYNOPSIS requires (they are the common labels help of gcloud); the examples here add them as the SYNOPSIS placeholders. Replace them with your values.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/container/fleet/memberships/update (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
