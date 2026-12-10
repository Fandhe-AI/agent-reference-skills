---
source: https://docs.cloud.google.com/sdk/gcloud/reference/container/fleet/identity-service/delete
---

# gcloud container fleet identity-service delete

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud container fleet identity-service delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud container fleet identity-service delete - delete a resource from the
        Identity Service Feature

SYNOPSIS
    gcloud container fleet identity-service delete
        [--fleet-default-member-config]
        [--membership=MEMBERSHIP : --location=LOCATION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Deletes a resource from the Identity Service Feature.

EXAMPLES
    To delete the Identity Service configuration from a membership, run:

        $ gcloud container fleet identity-service delete \
            --membership=MEMBERSHIP_NAME \
            --project=PROJECT_ID

    To delete the fleet-level default membership configuration, run:

        $ gcloud container fleet identity-service delete \
            --fleet-default-member-config \
            --project=PROJECT_ID

FLAGS
     --fleet-default-member-config
        If specified, deletes the default membership configuration present in
        your fleet.

            To delete the default membership configuration present in your
            fleet, run:

            $ gcloud container fleet identity-service delete \
            --fleet-default-member-config

     Membership resource - The group of arguments defining a membership. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --membership on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --membership=MEMBERSHIP
        ID of the membership or fully qualified identifier for the membership.

        To set the membership attribute:
        * provide the argument --membership on the command line.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --location=LOCATION
        Location for the membership.

        To set the location attribute:
        * provide the argument --membership on the command line with a fully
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

        $ gcloud alpha container fleet identity-service delete

        $ gcloud beta container fleet identity-service delete
```

### gcloud beta container fleet identity-service delete

```text
NAME
    gcloud beta container fleet identity-service delete - delete a resource
        from the Identity Service Feature

SYNOPSIS
    gcloud beta container fleet identity-service delete
        [--fleet-default-member-config]
        [--membership=MEMBERSHIP : --location=LOCATION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container fleet identity-service delete

```text
NAME
    gcloud alpha container fleet identity-service delete - delete a resource
        from the Identity Service Feature

SYNOPSIS
    gcloud alpha container fleet identity-service delete
        [--fleet-default-member-config]
        [--membership=MEMBERSHIP : --location=LOCATION] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud container fleet identity-service delete` | `--fleet-default-member-config` | FLAGS | If specified, deletes the default membership configuration present in your fleet. |
| `gcloud container fleet identity-service delete` | `--membership=MEMBERSHIP` | FLAGS | ID of the membership or fully qualified identifier for the membership. |
| `gcloud container fleet identity-service delete` | `--location=LOCATION` | FLAGS | Location for the membership. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `delete` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/container/fleet/identity-service/delete (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
