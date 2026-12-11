---
source: https://docs.cloud.google.com/sdk/gcloud/reference/lustre/instances/create
---

# gcloud lustre instances create

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud lustre instances create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud lustre instances create - creates a Managed Lustre instance

SYNOPSIS
    gcloud lustre instances create INSTANCE --capacity-gib=CAPACITY_GIB
        --filesystem=FILESYSTEM --network=NETWORK [--async]
        [--description=DESCRIPTION]
        [--dynamic-tier-options-mode=DYNAMIC_TIER_OPTIONS_MODE]
        [--gke-support-enabled] [--labels=[LABELS,...]] [--location=LOCATION]
        [--per-unit-storage-throughput=PER_UNIT_STORAGE_THROUGHPUT]
        [--request-id=REQUEST_ID] [--target-version=TARGET_VERSION]
        [[--default-squash-mode=DEFAULT_SQUASH_MODE
          : --access-rules=[ipAddressRanges=IPADDRESSRANGES],
          [name=NAME],[squashMode=SQUASHMODE]
          --default-squash-gid=DEFAULT_SQUASH_GID
          --default-squash-uid=DEFAULT_SQUASH_UID]]
        [--kms-key=KMS_KEY : --key-ring=KEY_RING]
        [[--maintenance-policy-weekly-windows=[dayOfWeek=DAYOFWEEK],
          [startTime=STARTTIME]
          : --maintenance-policy-exclusion-window=[endDate=ENDDATE],
          [startDate=STARTDATE],[time=TIME]]]
        [--placement-policy=PLACEMENT_POLICY : --region=REGION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Creates a Managed Lustre instance.

EXAMPLES
    To create an instance my-instance in location us-central1-a with 18000 GiB
    capacity run:

        $ gcloud lustre instances create my-instance --capacity-gib=18000 \
            --location=us-central1-a \
            --network=projects/PROJECT_ID/global/networks/default \
            --filesystem=lustrefs --per-unit-storage-throughput=1000 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Instance resource - Identifier. The name of the instance. This represents
     a Cloud resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument instance on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the location attribute:
      * provide the argument instance on the command line with a fully
        specified name;
      * provide the argument --location on the command line.

     This must be specified.

       INSTANCE
          ID of the instance or fully qualified identifier for the instance.

          To set the instance attribute:
          + provide the argument instance on the command line.

REQUIRED FLAGS
     --capacity-gib=CAPACITY_GIB
        The storage capacity of the instance in gibibytes (GiB). Allowed values
        depend on the per_unit_storage_throughput. See Performance tiers
        (https://docs.cloud.google.com/managed-lustre/docs/performance-tiers)
        for specific minimums, maximums, and step sizes for each performance
        tier.

     --filesystem=FILESYSTEM
        The filesystem name for this instance. This name is used by client-side
        tools, including when mounting the instance. Must be eight characters
        or less and can only contain letters and numbers.

     Network resource - The full name of the VPC network to which the instance
     is connected. Must be in the format
     projects/{project_id}/global/networks/{network_name}. This represents a
     Cloud resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument --network on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --network=NETWORK
          ID of the network or fully qualified identifier for the network.

          To set the network attribute:
          + provide the argument --network on the command line.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --description=DESCRIPTION
        A user-readable description of the instance.

     Dynamic tier options for a Managed Lustre instance.

     --dynamic-tier-options-mode=DYNAMIC_TIER_OPTIONS_MODE
        The dynamic tier mode of the instance. DYNAMIC_TIER_OPTIONS_MODE must
        be one of:

         default-cache
            The dynamic tier is enabled.
         disabled
            The dynamic tier is explicitly disabled.

     --gke-support-enabled
        Deprecated: No longer required for GKE instance creation. Indicates
        whether you want to enable support for GKE clients. By default, GKE
        clients are not supported.

     --labels=[LABELS,...]
        Labels as key value pairs.

         KEY
            Keys must start with a lowercase character and contain only hyphens
            (-), underscores (_), lowercase characters, and numbers.

         VALUE
            Values must contain only hyphens (-), underscores (_), lowercase
            characters, and numbers.

        Shorthand Example:

            --labels=string=string

        JSON Example:

            --labels='{"string": "string"}'

        File Example:

            --labels=path_to_file.(yaml|json)

     --location=LOCATION
        For resources [instance, kms-key, placement-policy], provides fallback
        value for resource location attribute. When the resource's full URI
        path is not provided, location will fallback to this flag value.

     --per-unit-storage-throughput=PER_UNIT_STORAGE_THROUGHPUT
        The throughput of the instance in MBps per TiB. Valid values are 0,
        125, 250, 500, 1000. See Performance tiers
        (https://docs.cloud.google.com/managed-lustre/docs/performance-tiers)
        for more information.

        If the instance is using the Dynamic tier, this field must not be set
        or must be set to zero.

     --request-id=REQUEST_ID
        An optional request ID to identify requests. Specify a unique request
        ID so that if you must retry your request, the server will know to
        ignore the request if it has already been completed. The server will
        guarantee that for at least 60 minutes since the first request.

        For example, consider a situation where you make an initial request and
        the request times out. If you make the request again with the same
        request ID, the server can check if original operation with the same
        request ID was received, and if so, will ignore the second request.
        This prevents clients from accidentally creating duplicate commitments.

        The request ID must be a valid UUID with the exception that zero UUID
        is not supported (00000000-0000-0000-0000-000000000000).

     Arguments for the target version.

     --target-version=TARGET_VERSION
        The target version for the instance. To trigger an upgrade, specify a
        version listed in available_version, or latest for the newest version.

     IP-based access rules for the Managed Lustre instance. These options
     define the root user squash configuration.

     --default-squash-mode=DEFAULT_SQUASH_MODE
        The squash mode for the default access rule. DEFAULT_SQUASH_MODE must
        be one of:

         no-squash
            Squash is disabled.

            If set inside an AccessRule, root users matching the
            ip_address_ranges are not squashed.

            If set as the default_squash_mode, root squash is disabled for this
            instance.

            If the default squash mode is NO_SQUASH, do not set the
            default_squash_uid or default_squash_gid, or an invalid argument
            error is returned.
         root-squash
            Root user squash is enabled.

            Not supported inside an AccessRule.

            If set as the default_squash_mode, root users not matching any of
            the access_rules are squashed to the default_squash_uid and
            default_squash_gid.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --access-rules=[ipAddressRanges=IPADDRESSRANGES],[name=NAME],[squashMode=SQUASHMODE]
        The access rules for the instance.

         ipAddressRanges
            The IP address ranges to which to apply this access rule. Accepts
            non-overlapping CIDR ranges (e.g., 192.168.1.0/24) and IP addresses
            (e.g., 192.168.1.0).

         name
            The name of the access rule policy group. Must be 16 characters or
            less and include only alphanumeric characters or underscores.

         squashMode
            Squash mode for the access rule.

        Shorthand Example:

            --access-rules=ipAddressRanges=[string],name=string,squashMode=string --access-rules=ipAddressRanges=[string],name=string,squashMode=string

        JSON Example:

            --access-rules='[{"ipAddressRanges": ["string"], "name": "string", "squashMode": "string"}]'

        File Example:

            --access-rules=path_to_file.(yaml|json)

     --default-squash-gid=DEFAULT_SQUASH_GID
        The user squash GID for the default access rule. This user squash GID
        applies to all root users connecting from clients that are not matched
        by any of the access rules. If not set, the default is 0 (no GID
        squash).

     --default-squash-uid=DEFAULT_SQUASH_UID
        The user squash UID for the default access rule. This user squash UID
        applies to all root users connecting from clients that are not matched
        by any of the access rules. If not set, the default is 0 (no UID
        squash).

     CryptoKey resource - The Cloud KMS key name to use for data encryption. If
     not set, the instance will use Google-managed encryption keys. If set, the
     instance will use customer-managed encryption keys. The key must be in the
     same region as the instance. The key format is:
     projects/{project}/locations/{location}/keyRings/{key_ring}/cryptoKeys/{key}
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --kms-key on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the location attribute:
      * provide the argument --kms-key on the command line with a fully
        specified name;
      * provide the argument --location on the command line.

     --kms-key=KMS_KEY
        ID of the cryptoKey or fully qualified identifier for the cryptoKey.

        To set the crypto-key attribute:
        * provide the argument --kms-key on the command line.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --key-ring=KEY_RING
        The keyRing id of the cryptoKey resource.

        To set the key-ring attribute:
        * provide the argument --kms-key on the command line with a fully
          specified name;
        * provide the argument --key-ring on the command line.

     Defines a maintenance policy for a resource.

     --maintenance-policy-weekly-windows=[dayOfWeek=DAYOFWEEK],[startTime=STARTTIME]
        Required, The weekly maintenance windows for the instance. Currently
        limited to 1 window.

         dayOfWeek
            Day of the week for the maintenance window.

         startTime
            Start time of the maintenance window in UTC time zone.

             hours
                Hours of a day in 24 hour format. Must be greater than or equal
                to 0 and typically must be less than or equal to 23. An API may
                choose to allow the value "24:00:00" for scenarios like
                business closing time.

             minutes
                Minutes of an hour. Must be greater than or equal to 0 and less
                than or equal to 59.

             nanos
                Fractions of seconds, in nanoseconds. Must be greater than or
                equal to 0 and less than or equal to 999,999,999.

             seconds
                Seconds of a minute. Must be greater than or equal to 0 and
                typically must be less than or equal to 59. An API may allow
                the value 60 if it allows leap-seconds.

        Shorthand Example:

            --maintenance-policy-weekly-windows=dayOfWeek=string,startTime={hours=int,minutes=int,nanos=int,seconds=int} --maintenance-policy-weekly-windows=dayOfWeek=string,startTime={hours=int,minutes=int,nanos=int,seconds=int}

        JSON Example:

            --maintenance-policy-weekly-windows='[{"dayOfWeek": "string", "startTime": {"hours": int, "minutes": int, "nanos": int, "seconds": int}}]'

        File Example:

            --maintenance-policy-weekly-windows=path_to_file.(yaml|json)

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --maintenance-policy-exclusion-window=[endDate=ENDDATE],[startDate=STARTDATE],[time=TIME]
        The exclusion windows for the instance. Currently limited to 1 window.

         endDate
            End date of the exclusion period in UTC time zone. This date is
            inclusive.

             day
                Day of a month. Must be from 1 to 31 and valid for the year and
                month, or 0 to specify a year by itself or a year and month
                where the day isn't significant.

             month
                Month of a year. Must be from 1 to 12, or 0 to specify a year
                without a month and day.

             year
                Year of the date. Must be from 1 to 9999, or 0 to specify a
                date without a year.

         startDate
            Start date of the exclusion period in UTC time zone. This date is
            inclusive.

             day
                Day of a month. Must be from 1 to 31 and valid for the year and
                month, or 0 to specify a year by itself or a year and month
                where the day isn't significant.

             month
                Month of a year. Must be from 1 to 12, or 0 to specify a year
                without a month and day.

             year
                Year of the date. Must be from 1 to 9999, or 0 to specify a
                date without a year.

         time
            Time in UTC when the exclusion window starts on start_date and ends
            on end_date. This can be:
            + Full time OR
            + All zeros for 00:00:00 UTC.

             hours
                Hours of a day in 24 hour format. Must be greater than or equal
                to 0 and typically must be less than or equal to 23. An API may
                choose to allow the value "24:00:00" for scenarios like
                business closing time.

             minutes
                Minutes of an hour. Must be greater than or equal to 0 and less
                than or equal to 59.

             nanos
                Fractions of seconds, in nanoseconds. Must be greater than or
                equal to 0 and less than or equal to 999,999,999.

             seconds
                Seconds of a minute. Must be greater than or equal to 0 and
                typically must be less than or equal to 59. An API may allow
                the value 60 if it allows leap-seconds.

        Shorthand Example:

            --maintenance-policy-exclusion-window=endDate={day=int,month=int,year=int},startDate={day=int,month=int,year=int},time={hours=int,minutes=int,nanos=int,seconds=int} --maintenance-policy-exclusion-window=endDate={day=int,month=int,year=int},startDate={day=int,month=int,year=int},time={hours=int,minutes=int,nanos=int,seconds=int}

        JSON Example:

            --maintenance-policy-exclusion-window='[{"endDate": {"day": int, "month": int, "year": int}, "startDate": {"day": int, "month": int, "year": int}, "time": {"hours": int, "minutes": int, "nanos": int, "seconds": int}}]'

        File Example:

            --maintenance-policy-exclusion-window=path_to_file.(yaml|json)

     ResourcePolicy resource - The placement policy name for the instance in
     the format of
     projects/{project}/locations/{location}/resourcePolicies/{resource_policy}
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --placement-policy on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the location attribute:
      * provide the argument --placement-policy on the command line with a
        fully specified name;
      * provide the argument --location on the command line. This resource
        can be one of the following types:
        [lustre.projects.locations.resourcePolicies,
        lustre.projects.regions.resourcePolicies].

     --placement-policy=PLACEMENT_POLICY
        ID of the resourcePolicy or fully qualified identifier for the
        resourcePolicy.

        To set the resource_policy attribute:
        * provide the argument --placement-policy on the command line.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --region=REGION
        The region id of the resourcePolicy resource.

        To set the region attribute:
        * provide the argument --placement-policy on the command line with a
          fully specified name;
        * provide the argument --region on the command line. Must be
          specified for resource of type
          [lustre.projects.regions.resourcePolicies].

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the lustre/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/managed-lustre/docs

NOTES
    This variant is also available:

        $ gcloud alpha lustre instances create
```

### gcloud alpha lustre instances create

```text
NAME
    gcloud alpha lustre instances create - creates a Managed Lustre instance

SYNOPSIS
    gcloud alpha lustre instances create INSTANCE --capacity-gib=CAPACITY_GIB
        --filesystem=FILESYSTEM --network=NETWORK [--async]
        [--description=DESCRIPTION]
        [--dynamic-tier-options-mode=DYNAMIC_TIER_OPTIONS_MODE]
        [--gke-support-enabled] [--irdma-network=IRDMA_NETWORK]
        [--labels=[LABELS,...]] [--location=LOCATION]
        [--per-unit-storage-throughput=PER_UNIT_STORAGE_THROUGHPUT]
        [--request-id=REQUEST_ID] [--target-version=TARGET_VERSION]
        [[--default-squash-mode=DEFAULT_SQUASH_MODE
          : --access-rules=[ipAddressRanges=IPADDRESSRANGES],
          [name=NAME],[squashMode=SQUASHMODE]
          --default-squash-gid=DEFAULT_SQUASH_GID
          --default-squash-uid=DEFAULT_SQUASH_UID]]
        [--kms-key=KMS_KEY : --key-ring=KEY_RING]
        [[--maintenance-policy-weekly-windows=[dayOfWeek=DAYOFWEEK],
          [startTime=STARTTIME]
          : --maintenance-policy-exclusion-window=[endDate=ENDDATE],
          [startDate=STARTDATE],[time=TIME]]]
        [--placement-policy=PLACEMENT_POLICY : --region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud lustre instances create` | `INSTANCE` | POSITIONAL ARGUMENTS | ID of the instance or fully qualified identifier for the instance. |
| `gcloud lustre instances create` | `--capacity-gib=CAPACITY_GIB` | REQUIRED FLAGS | The storage capacity of the instance in gibibytes (GiB). |
| `gcloud lustre instances create` | `--filesystem=FILESYSTEM` | REQUIRED FLAGS | The filesystem name for this instance. |
| `gcloud lustre instances create` | `--network=NETWORK` | REQUIRED FLAGS | ID of the network or fully qualified identifier for the network. |
| `gcloud lustre instances create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud lustre instances create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | A user-readable description of the instance. |
| `gcloud lustre instances create` | `--dynamic-tier-options-mode=DYNAMIC_TIER_OPTIONS_MODE` | OPTIONAL FLAGS | The dynamic tier mode of the instance. |
| `gcloud lustre instances create` | `--gke-support-enabled` | OPTIONAL FLAGS | Deprecated: No longer required for GKE instance creation. |
| `gcloud lustre instances create` | `--labels=[LABELS,...]` | OPTIONAL FLAGS | Labels as key value pairs. |
| `gcloud lustre instances create` | `--location=LOCATION` | OPTIONAL FLAGS | For resources \[instance, kms-key, placement-policy\], provides fallback value for resource location attribute. |
| `gcloud lustre instances create` | `--per-unit-storage-throughput=PER_UNIT_STORAGE_THROUGHPUT` | OPTIONAL FLAGS | The throughput of the instance in MBps per TiB. |
| `gcloud lustre instances create` | `--request-id=REQUEST_ID` | OPTIONAL FLAGS | An optional request ID to identify requests. |
| `gcloud lustre instances create` | `--target-version=TARGET_VERSION` | OPTIONAL FLAGS | The target version for the instance. |
| `gcloud lustre instances create` | `--default-squash-mode=DEFAULT_SQUASH_MODE` | OPTIONAL FLAGS | The squash mode for the default access rule. |
| `gcloud lustre instances create` | `--access-rules=[ipAddressRanges=IPADDRESSRANGES],[name=NAME],[squashMode=SQUASHMODE]` | OPTIONAL FLAGS | The access rules for the instance. |
| `gcloud lustre instances create` | `--default-squash-gid=DEFAULT_SQUASH_GID` | OPTIONAL FLAGS | The user squash GID for the default access rule. |
| `gcloud lustre instances create` | `--default-squash-uid=DEFAULT_SQUASH_UID` | OPTIONAL FLAGS | The user squash UID for the default access rule. |
| `gcloud lustre instances create` | `--kms-key=KMS_KEY` | OPTIONAL FLAGS | ID of the cryptoKey or fully qualified identifier for the cryptoKey. |
| `gcloud lustre instances create` | `--key-ring=KEY_RING` | OPTIONAL FLAGS | The keyRing id of the cryptoKey resource. |
| `gcloud lustre instances create` | `--maintenance-policy-weekly-windows=[dayOfWeek=DAYOFWEEK],[startTime=STARTTIME]` | OPTIONAL FLAGS | Required, The weekly maintenance windows for the instance. |
| `gcloud lustre instances create` | `--maintenance-policy-exclusion-window=[endDate=ENDDATE],[startDate=STARTDATE],[time=TIME]` | OPTIONAL FLAGS | The exclusion windows for the instance. |
| `gcloud lustre instances create` | `--placement-policy=PLACEMENT_POLICY` | OPTIONAL FLAGS | ID of the resourcePolicy or fully qualified identifier for the resourcePolicy. |
| `gcloud lustre instances create` | `--region=REGION` | OPTIONAL FLAGS | The region id of the resourcePolicy resource. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/lustre/instances/create (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
