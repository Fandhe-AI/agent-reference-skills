---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/routers/update-route-policy-term
---

# gcloud compute routers update-route-policy-term

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute routers update-route-policy-term

Adapted (not in the official docs): in this help text, the `update-route-policy-term` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute routers update-route-policy-term - updates a term of an
        existing route policy of a Comute Engine router

SYNOPSIS
    gcloud compute routers update-route-policy-term NAME --actions=[ACTION;...]
        --match=MATCH --policy-name=POLICY_NAME --priority=PRIORITY
        [--region=REGION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute routers update-route-policy-term updates a term of a route
    policy.

EXAMPLES
    To update a term with priority 128 with match destination ==
    '192.168.0.0/24' and actions med.set(12345);asPath.prependSequence([1, 2])
    of a route policy example-policy-name of a router example-router in region
    router-region, run:

        $ gcloud compute routers update-route-policy-term example-router \
            --region=router-region --policy-name=example-policy-name \
            --priority=128 --match="destination == '192.168.0.0/24'" \
            --actions="med.set(12345);asPath.prependSequence([1, 2])" \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the router to update.

REQUIRED FLAGS
     --actions=[ACTION;...]
        Semicolon separated CEL expressions for the actions to take when the
        rule matches.

     --match=MATCH
        CEL expression for matching a route.

     --policy-name=POLICY_NAME
        Name of the route policy to which the term should be updated.

     --priority=PRIORITY
        Order of the term within the policy.

OPTIONAL FLAGS
     --region=REGION
        Region of the router to update. If not specified, you might be prompted
        to select a region (interactive mode only).

        To avoid prompting when this flag is omitted, you can set the
        compute/region property:

            $ gcloud config set compute/region REGION

        A list of regions can be fetched by running:

            $ gcloud compute regions list

        To unset the property, run:

            $ gcloud config unset compute/region

        Alternatively, the region can be stored in the environment variable
        CLOUDSDK_COMPUTE_REGION.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute routers update-route-policy-term

        $ gcloud beta compute routers update-route-policy-term
```

### gcloud beta compute routers update-route-policy-term

```text
NAME
    gcloud beta compute routers update-route-policy-term - updates a term of an
        existing route policy of a Comute Engine router

SYNOPSIS
    gcloud beta compute routers update-route-policy-term NAME
        --actions=[ACTION;...] --match=MATCH --policy-name=POLICY_NAME
        --priority=PRIORITY [--region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute routers update-route-policy-term

```text
NAME
    gcloud alpha compute routers update-route-policy-term - updates a term of
        an existing route policy of a Comute Engine router

SYNOPSIS
    gcloud alpha compute routers update-route-policy-term NAME
        --actions=[ACTION;...] --match=MATCH --policy-name=POLICY_NAME
        --priority=PRIORITY [--region=REGION] [GCLOUD_WIDE_FLAG ...]
```

## Notes

- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update-route-policy-term` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/routers/update-route-policy-term (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
