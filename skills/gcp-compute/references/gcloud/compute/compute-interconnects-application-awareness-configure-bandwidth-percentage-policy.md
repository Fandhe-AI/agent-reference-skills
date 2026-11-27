---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/interconnects/application-awareness/configure-bandwidth-percentage-policy
---

# gcloud compute interconnects application-awareness configure-bandwidth-percentage-policy

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute interconnects application-awareness configure-bandwidth-percentage-policy

Adapted (not in the official docs): in this help text, the `configure-bandwidth-percentage-policy` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute interconnects application-awareness
        configure-bandwidth-percentage-policy - configure bandwidth percentage
        policy for application awareness configuration of a Compute Engine
        interconnect

SYNOPSIS
    gcloud compute interconnects application-awareness
        configure-bandwidth-percentage-policy NAME
        --bandwidth-percentages=[TC1=TC1],
          [TC2=TC2],[TC3=TC3],[TC4=TC4],[TC5=TC5],[TC6=TC6] [--enabled]
        [--profile-description=PROFILE_DESCRIPTION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute interconnects application-awareness
    configure-bandwidth-percentage-policy is used to configure bandwidth
    percentage policy for using application awareness on interconnect.

    For an example, refer to the EXAMPLES section below.

EXAMPLES
    To configure bandwidth percentage policy for an interconnect
    example-interconnect, run:

        $ gcloud compute interconnects application-awareness \
            configure-bandwidth-percentage-policy example-interconnect \
            --bandwidth-percentages="TC1=5,TC2=5,TC3=75,TC4=5,TC5=5,TC6=5" \
            --enabled --profile-description="some string" \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the interconnect to patch.

REQUIRED FLAGS
     --bandwidth-percentages=[TC1=TC1],[TC2=TC2],[TC3=TC3],[TC4=TC4],[TC5=TC5],[TC6=TC6]
        A list of bandwidth percentages, for configuring the bandwidth
        percentage policy or traffic shaping.

        For configuring bandwidth percentages for the bandwidth percentage
        policy:

        1. Each bandwidth percentage value must be an integer between 1-100. 2.
        It is required to provide a percentage value for each class. 3. The sum
        of all bandwidth percentages must be 100.

        For configuring bandwidth percentages for traffic shaping:

        1. Each bandwidth percentage value must be an integer between 1-100. 2.
        It is not required to provide a percentage value for each class. 3. The
        sum of all bandwidth percentages does not need to be 100.

OPTIONAL FLAGS
     --enabled
        Enable or disable application awareness on the interconnect.
        Application awareness enablement will fail if the application awareness
        configuration is not specified. Use --no-enabled to disable it.

     --profile-description=PROFILE_DESCRIPTION
        Add profile description for application awareness.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute interconnects application-awareness \
            configure-bandwidth-percentage-policy

        $ gcloud beta compute interconnects application-awareness \
            configure-bandwidth-percentage-policy
```

### gcloud beta compute interconnects application-awareness configure-bandwidth-percentage-policy

```text
NAME
    gcloud beta compute interconnects application-awareness
        configure-bandwidth-percentage-policy - configure bandwidth percentage
        policy for application awareness configuration of a Compute Engine
        interconnect

SYNOPSIS
    gcloud beta compute interconnects application-awareness
        configure-bandwidth-percentage-policy NAME
        --bandwidth-percentages=[TC1=TC1],
          [TC2=TC2],[TC3=TC3],[TC4=TC4],[TC5=TC5],[TC6=TC6] [--enabled]
        [--profile-description=PROFILE_DESCRIPTION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute interconnects application-awareness configure-bandwidth-percentage-policy

```text
NAME
    gcloud alpha compute interconnects application-awareness
        configure-bandwidth-percentage-policy - configure bandwidth percentage
        policy for application awareness configuration of a Compute Engine
        interconnect

SYNOPSIS
    gcloud alpha compute interconnects application-awareness
        configure-bandwidth-percentage-policy NAME
        --bandwidth-percentages=[TC1=TC1],
          [TC2=TC2],[TC3=TC3],[TC4=TC4],[TC5=TC5],[TC6=TC6] [--enabled]
        [--profile-description=PROFILE_DESCRIPTION] [GCLOUD_WIDE_FLAG ...]
```

## Notes

- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `configure-bandwidth-percentage-policy` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/interconnects/application-awareness/configure-bandwidth-percentage-policy (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
