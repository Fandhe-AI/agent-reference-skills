---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/images/deprecate
---

# gcloud compute images deprecate

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute images deprecate

Adapted (not in the official docs): in this help text, the `deprecate` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute images deprecate - manage deprecation status of Compute
        Engine images

SYNOPSIS
    gcloud compute images deprecate IMAGE_NAME --state=STATE
        [--replacement=REPLACEMENT]
        [--delete-in=DELETE_IN | --delete-on=DELETE_ON]
        [--deprecate-in=DEPRECATE_IN | --deprecate-on=DEPRECATE_ON]
        [--obsolete-in=OBSOLETE_IN | --obsolete-on=OBSOLETE_ON]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute images deprecate is used to deprecate images.

EXAMPLES
    To deprecate an image called 'IMAGE' immediately, mark it as obsolete in
    one day, and mark it as deleted in two days, use:

        $ gcloud compute images deprecate IMAGE --state=DEPRECATED \
            --obsolete-in=1d --delete-in=2d \
            --project=PROJECT_ID

    To un-deprecate an image called 'IMAGE' and clear times for deprecated,
    obsoleted, and deleted, use:

        $ gcloud compute images deprecate IMAGE --state=ACTIVE \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     IMAGE_NAME
        Name of the disk image to operate on.

REQUIRED FLAGS
     --state=STATE
        The deprecation state to set on the image. STATE must be one of:

         ACTIVE
            The image is currently supported.
         DELETED
            New uses result in an error. Setting this state will not
            automatically delete the image. You must still make a request to
            delete the image to remove it from the image list.
         DEPRECATED
            Operations which create a new DEPRECATED resource return
            successfully, but with a warning indicating that the image is
            deprecated and recommending its replacement.
         OBSOLETE
            New uses result in an error.

OPTIONAL FLAGS
     --replacement=REPLACEMENT
        Specifies a Compute Engine image as a replacement for the image being
        phased out. Users of the deprecated image will be advised to switch to
        this replacement. For example, --replacement example-image or
        --replacement projects/google/global/images/example-image.

        This flag value is purely informational and is not validated in any
        way.

     At most one of these can be specified:

       --delete-in=DELETE_IN
          Specifies a time duration in which the image should be marked as
          DELETED.

          Note: This is only informational and the image will not be deleted
          unless you manually delete it.

          For example, specifying 30d sets the planned DELETED time to 30 days
          from the current system time, but does not delete the image. You must
          manually delete the image in 30 days. See $ gcloud topic datetimes
          for information on duration formats.

          This flag is mutually exclusive with --delete-on.

       --delete-on=DELETE_ON
          Specifies a date when the image should be marked as DELETED.

          Note: This is only informational and the image will not be deleted
          unless you manually delete it.

          This flag is mutually exclusive with --delete-in.

          The date and time specified must be valid RFC 3339 full-date or
          date-time. For times in UTC, this looks like YYYY-MM-DDTHH:MM:SSZ.
          For example: 2020-01-02T00:00:00Z for midnight on January 2, 2020 in
          UTC.

     At most one of these can be specified:

       --deprecate-in=DEPRECATE_IN
          Specifies a time duration in which the image should be marked as
          DEPRECATED.

          Note: This is only informational and the image will not be deprecated
          unless you manually deprecate it.

          This flag is mutually exclusive with --deprecate-on.

          For example, specifying 30d sets the planned DEPRECATED date to 30
          days from the current system time, but does not deprecate the image.
          You must manually deprecate the image in 30 days. See $ gcloud topic
          datetimes for information on duration formats.

       --deprecate-on=DEPRECATE_ON
          Specifies a date when the image should be marked as DEPRECATED.

          Note: This is only informational and the image will not be deprecated
          unless you manually deprecate it.

          This flag is mutually exclusive with --deprecate-in.

          The date and time specified must be valid RFC 3339 full-date or
          date-time. For times in UTC, this looks like YYYY-MM-DDTHH:MM:SSZ.
          For example: 2020-01-02T00:00:00Z for midnight on January 2, 2020 in
          UTC.

     At most one of these can be specified:

       --obsolete-in=OBSOLETE_IN
          Specifies a time duration in which the image should be marked as
          OBSOLETE.

          Note: This is only informational and the image will not be obsoleted
          unless you manually obsolete it.

          This flag is mutually exclusive with --obsolete-on.

          For example, specifying 30d sets the planned OBSOLETE time to 30 days
          from the current system time, but does not obsolete the image. You
          must manually obsolete the image in 30 days. See $ gcloud topic
          datetimes for information on duration formats.

       --obsolete-on=OBSOLETE_ON
          Specifies a date when the image should be marked as OBSOLETE.

          Note: This is only informational and the image will not be obsoleted
          unless you manually obsolete it.

          This flag is mutually exclusive with --obsolete-in.

          The date and time specified must be valid RFC 3339 full-date or
          date-time. For times in UTC, this looks like YYYY-MM-DDTHH:MM:SSZ.
          For example: 2020-01-02T00:00:00Z for midnight on January 2, 2020 in
          UTC.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute images deprecate

        $ gcloud beta compute images deprecate
```

### gcloud beta compute images deprecate

```text
NAME
    gcloud beta compute images deprecate - manage deprecation status of Compute
        Engine images

SYNOPSIS
    gcloud beta compute images deprecate IMAGE_NAME --state=STATE
        [--replacement=REPLACEMENT]
        [--delete-in=DELETE_IN | --delete-on=DELETE_ON]
        [--deprecate-in=DEPRECATE_IN | --deprecate-on=DEPRECATE_ON]
        [--obsolete-in=OBSOLETE_IN | --obsolete-on=OBSOLETE_ON]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute images deprecate

```text
NAME
    gcloud alpha compute images deprecate - manage deprecation status of
        Compute Engine images

SYNOPSIS
    gcloud alpha compute images deprecate IMAGE_NAME --state=STATE
        [--replacement=REPLACEMENT]
        [--delete-in=DELETE_IN | --delete-on=DELETE_ON]
        [--deprecate-in=DEPRECATE_IN | --deprecate-on=DEPRECATE_ON]
        [--obsolete-in=OBSOLETE_IN | --obsolete-on=OBSOLETE_ON]
        [GCLOUD_WIDE_FLAG ...]
```

## Notes

- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `deprecate` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/images/deprecate (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
