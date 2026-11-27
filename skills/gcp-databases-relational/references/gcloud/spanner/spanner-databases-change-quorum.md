---
source: https://docs.cloud.google.com/sdk/gcloud/reference/spanner/databases/change-quorum
---

# gcloud spanner databases change-quorum

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud spanner databases change-quorum

Adapted (not in the official docs): in this help text, the `change-quorum` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`DATABASE_ID`, `INSTANCE_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud spanner databases change-quorum - change quorum of a Cloud Spanner
        database

SYNOPSIS
    gcloud spanner databases change-quorum (DATABASE : --instance=INSTANCE)
        (--dual-region | --serving-location=SERVING_LOCATION --single-region)
        [--etag=ETAG] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Change quorum of a Cloud Spanner database.

EXAMPLES
    To trigger change quorum from single-region mode to dual-region mode, run:

        $ gcloud spanner databases change-quorum DATABASE_ID \
            --instance=INSTANCE_ID --dual-region \
            --project=PROJECT_ID

    To trigger change quorum from dual-region mode to single-region mode with
    serving location as asia-south1, run:

        $ gcloud spanner databases change-quorum DATABASE_ID \
            --instance=INSTANCE_ID --single-region \
            --serving-location=asia-south1 \
            --project=PROJECT_ID

    To trigger change quorum using etag specified, run:

        $ gcloud spanner databases change-quorum DATABASE_ID \
            --instance=INSTANCE_ID --dual-region --etag=ETAG \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Database resource - The Cloud Spanner database to change quorum. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument database on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       DATABASE
          ID of the database or fully qualified identifier for the database.

          To set the database attribute:
          + provide the argument database on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --instance=INSTANCE
          The Cloud Spanner instance for the database.

          To set the instance attribute:
          + provide the argument database on the command line with a fully
            specified name;
          + provide the argument --instance on the command line;
          + set the property spanner/instance.

REQUIRED FLAGS
     Exactly one of these must be specified:

       Command-line flag for dual-region quorum change:

       --dual-region
          Switch to dual-region quorum type.

       Command-line flags for single-region quorum change:

       --serving-location=SERVING_LOCATION
          The cloud Spanner location.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --single-region
          Switch to single-region quorum type.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

OPTIONAL FLAGS
     --etag=ETAG
        Used for optimistic concurrency control.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha spanner databases change-quorum

        $ gcloud beta spanner databases change-quorum
```

### gcloud beta spanner databases change-quorum

```text
NAME
    gcloud beta spanner databases change-quorum - change quorum of a Cloud
        Spanner database

SYNOPSIS
    gcloud beta spanner databases change-quorum
        (DATABASE : --instance=INSTANCE)
        (--dual-region | --serving-location=SERVING_LOCATION --single-region)
        [--etag=ETAG] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha spanner databases change-quorum

```text
NAME
    gcloud alpha spanner databases change-quorum - change quorum of a Cloud
        Spanner database

SYNOPSIS
    gcloud alpha spanner databases change-quorum
        (DATABASE : --instance=INSTANCE)
        (--dual-region | --serving-location=SERVING_LOCATION --single-region)
        [--etag=ETAG] [GCLOUD_WIDE_FLAG ...]
```

## Notes

- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `change-quorum` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`DATABASE_ID`, `INSTANCE_ID`), also in their descriptions.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/spanner/databases/change-quorum (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
