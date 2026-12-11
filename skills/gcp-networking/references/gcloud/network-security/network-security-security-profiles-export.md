---
source: https://docs.cloud.google.com/sdk/gcloud/reference/network-security/security-profiles/export
---

# gcloud network-security security-profiles export

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud network-security security-profiles export

```text
NAME
    gcloud network-security security-profiles export - export Security Profile

SYNOPSIS
    gcloud network-security security-profiles export
        (SECURITY_PROFILE : --location=LOCATION --organization=ORGANIZATION)
        [--destination=DESTINATION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Export a Security Profile.

EXAMPLES
    To export a Security Profile, run:

        $ gcloud network-security security-profiles export \
          my-security-profile --organization=1234 --location=global \
          --destination=my-security-profile.yaml

POSITIONAL ARGUMENTS
     Security profile resource - Security Profile Name. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument security_profile on the command line with a
        fully specified name;
      * set the property core/project. This resource can be one of the
        following types:
        [networksecurity.organizations.locations.securityProfiles,
        networksecurity.projects.locations.securityProfiles].

     This must be specified.

       SECURITY_PROFILE
          ID of the security_profile or fully qualified identifier for the
          security_profile.

          To set the security_profile attribute:
          + provide the argument security_profile on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location of the security profile.

          To set the location attribute:
          + provide the argument security_profile on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

       --organization=ORGANIZATION
          Organization ID to which the changes should apply.

          To set the organization attribute:
          + provide the argument security_profile on the command line with a
            fully specified name;
          + provide the argument --organization on the command line. Must be
            specified for resource of type
            [networksecurity.organizations.locations.securityProfiles].

FLAGS
     --destination=DESTINATION
        Path to a YAML file where the configuration will be exported.
        Alternatively, you may omit this flag to write to standard output. For
        a schema describing the export/import format, see:
        $CLOUDSDKROOT/lib/googlecloudsdk/schemas/networksecurity/v1/SecurityProfile.yaml.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha network-security security-profiles export

        $ gcloud beta network-security security-profiles export
```

### gcloud beta network-security security-profiles export

```text
NAME
    gcloud beta network-security security-profiles export - export Security
        Profile

SYNOPSIS
    gcloud beta network-security security-profiles export
        (SECURITY_PROFILE : --location=LOCATION --organization=ORGANIZATION)
        [--destination=DESTINATION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-security security-profiles export

```text
NAME
    gcloud alpha network-security security-profiles export - export Security
        Profile

SYNOPSIS
    gcloud alpha network-security security-profiles export
        (SECURITY_PROFILE : --location=LOCATION --organization=ORGANIZATION)
        [--destination=DESTINATION] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud network-security security-profiles export` | `SECURITY_PROFILE` | POSITIONAL ARGUMENTS | ID of the security\_profile or fully qualified identifier for the security\_profile. |
| `gcloud network-security security-profiles export` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the security profile. |
| `gcloud network-security security-profiles export` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | Organization ID to which the changes should apply. |
| `gcloud network-security security-profiles export` | `--destination=DESTINATION` | FLAGS | Path to a YAML file where the configuration will be exported. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/network-security/security-profiles/export (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
