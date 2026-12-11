---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/interconnects/update
---

# gcloud compute interconnects update

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute interconnects update

```text
NAME
    gcloud compute interconnects update - update a Compute Engine interconnect

SYNOPSIS
    gcloud compute interconnects update NAME [--admin-enabled]
        [--description=DESCRIPTION] [--location=LOCATION]
        [--noc-contact-email=NOC_CONTACT_EMAIL]
        [--requested-link-count=REQUESTED_LINK_COUNT] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute interconnects update is used to update interconnects. An
    interconnect represents a single specific connection between Google and the
    customer.

POSITIONAL ARGUMENTS
     NAME
        Name of the interconnect to update.

FLAGS
     --admin-enabled
        Administrative status of the interconnect. When this is enabled, the
        interconnect is operational and will carry traffic across any
        functioning linked interconnect attachments. Use --no-admin-enabled to
        disable it.

     --description=DESCRIPTION
        An optional, textual description for the interconnect.

     --location=LOCATION
        The location for the interconnect. The locations can be listed by using
        the gcloud compute interconnects locations list command to find the
        appropriate location to use when creating an interconnect.

     --noc-contact-email=NOC_CONTACT_EMAIL
        Email address to contact the customer NOC for operations and
        maintenance notifications regarding this interconnect.

     --requested-link-count=REQUESTED_LINK_COUNT
        Target number of physical links in the link bundle.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute interconnects update

        $ gcloud beta compute interconnects update
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders; it also passes `--description=DESCRIPTION`, the first update flag in the SYNOPSIS that takes a single value, as the field to change; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud compute interconnects update NAME_ID \
    --description=DESCRIPTION
```

### gcloud beta compute interconnects update

```text
NAME
    gcloud beta compute interconnects update - update a Compute Engine
        interconnect

SYNOPSIS
    gcloud beta compute interconnects update NAME [--admin-enabled]
        [--description=DESCRIPTION] [--location=LOCATION]
        [--noc-contact-email=NOC_CONTACT_EMAIL]
        [--requested-link-count=REQUESTED_LINK_COUNT]
        [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute interconnects update

```text
NAME
    gcloud alpha compute interconnects update - update a Compute Engine
        interconnect

SYNOPSIS
    gcloud alpha compute interconnects update NAME [--admin-enabled]
        [--description=DESCRIPTION] [--location=LOCATION]
        [--noc-contact-email=NOC_CONTACT_EMAIL]
        [--requested-link-count=REQUESTED_LINK_COUNT]
        [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute interconnects update` | `NAME` | POSITIONAL ARGUMENTS | Name of the interconnect to update. |
| `gcloud compute interconnects update` | `--admin-enabled` | FLAGS | Administrative status of the interconnect. |
| `gcloud compute interconnects update` | `--description=DESCRIPTION` | FLAGS | An optional, textual description for the interconnect. |
| `gcloud compute interconnects update` | `--location=LOCATION` | FLAGS | The location for the interconnect. |
| `gcloud compute interconnects update` | `--noc-contact-email=NOC_CONTACT_EMAIL` | FLAGS | Email address to contact the customer NOC for operations and maintenance notifications regarding this interconnect. |
| `gcloud compute interconnects update` | `--requested-link-count=REQUESTED_LINK_COUNT` | FLAGS | Target number of physical links in the link bundle. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud compute interconnects update` has no EXAMPLES in any release track on this page; this page adds a minimal example after its help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values); optional arguments are left out. Before running `gcloud compute interconnects update`, which change resources or send a request, check the target with the `describe` command of the same group where it exists, with the same project, location and ID as the change. The minimal example of `gcloud compute interconnects update` also passes `--description=DESCRIPTION`, the first update flag in the SYNOPSIS that takes a single value, as the field to change; use the update flags on this page for other fields.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/interconnects/update (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
