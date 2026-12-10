---
source: https://docs.cloud.google.com/sdk/gcloud/reference/storage/buckets/create
---

# gcloud storage buckets create

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud storage buckets create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud storage buckets create - create buckets for storing objects

SYNOPSIS
    gcloud storage buckets create URL [URL ...]
        [--additional-headers=HEADER=VALUE]
        [--default-encryption-key=DEFAULT_ENCRYPTION_KEY,
          -k DEFAULT_ENCRYPTION_KEY]
        [--default-storage-class=DEFAULT_STORAGE_CLASS,
          -c DEFAULT_STORAGE_CLASS, -s DEFAULT_STORAGE_CLASS]
        [--enable-hierarchical-namespace] [--enable-per-object-retention]
        [--encryption-enforcement-file=ENCRYPTION_ENFORCEMENT_FILE]
        [--ip-filter-file=IP_FILTER_FILE] [--lifecycle-file=LIFECYCLE_FILE]
        [--location=LOCATION, -l LOCATION]
        [--[no-]pap, --[no-]public-access-prevention]
        [--placement=[REGION,...]]
        [--recovery-point-objective=SETTING, --rpo=SETTING]
        [--retention-period=RETENTION_PERIOD]
        [--soft-delete-duration=SOFT_DELETE_DURATION]
        [--[no-]uniform-bucket-level-access, -b]
        [--labels=[LABEL_KEYS_AND_VALUES,...] | --labels-file=LABELS_FILE]
        [--autoclass-terminal-storage-class=AUTOCLASS_TERMINAL_STORAGE_CLASS
          --[no-]enable-autoclass] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create new buckets.

EXAMPLES
    The following command creates 2 Cloud Storage buckets, one named my-bucket
    and a second bucket named my-other-bucket:

        $ gcloud storage buckets create gs://my-bucket gs://my-other-bucket \
            --project=PROJECT_ID

    The following command creates a bucket with the nearline default storage
    class (https://cloud.google.com/storage/docs/storage-classes) in the asia
    location (https://cloud.google.com/storage/docs/locations):

        $ gcloud storage buckets create gs://my-bucket \
            --default-storage-class=nearline --location=asia \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     URL [URL ...]
        The URLs of the buckets to create.

FLAGS
     --additional-headers=HEADER=VALUE
        Includes arbitrary headers in storage API calls. Accepts a comma
        separated list of key=value pairs, e.g. header1=value1,header2=value2.
        Overrides the default storage/additional_headers property value for
        this command invocation.

     --default-encryption-key=DEFAULT_ENCRYPTION_KEY, -k DEFAULT_ENCRYPTION_KEY
        Set the default KMS key using the full path to the key, which has the
        following form:
        projects/[project-id]/locations/[location]/keyRings/[key-ring]/cryptoKeys/[my-key].

     --default-storage-class=DEFAULT_STORAGE_CLASS, -c DEFAULT_STORAGE_CLASS, -s DEFAULT_STORAGE_CLASS
        Default storage class
        (https://cloud.google.com/storage/docs/storage-classes) for the bucket.
        If not specified, the default storage class used by Cloud Storage is
        "Standard".

     --enable-hierarchical-namespace
        Enable hierarchical namespace for the bucket. To use this flag, you
        must also use --uniform-bucket-level-access

     --enable-per-object-retention
        Enables each object in the bucket to have its own retention settings,
        which prevents deletion until stored for a specific length of time.

     --encryption-enforcement-file=ENCRYPTION_ENFORCEMENT_FILE
        Sets the encryption enforcement configuration for the bucket from a
        JSON file. This configuration determines restrictions on the types of
        encryption (GMEK, CMEK, CSEK) allowed for new objects created in the
        bucket.

        The JSON file should contain an object with keys among
        "gmekEnforcement", "cmekEnforcement", and "csekEnforcement". Each of
        these keys, if present, should have a "restrictionMode" key,
        determining whether the corresponding encryption type should be allowed
        or restricted for new objects.

        Valid values for "restrictionMode" are:
        * "NotRestricted": The encryption type is allowed for new objects.
        * "FullyRestricted": The encryption type is not allowed for new
          objects.

        Example JSON file content, to enforce only CMEK for new objects:

            {
              "gmekEnforcement": {
                "restrictionMode": "FullyRestricted"
              },
              "cmekEnforcement": {
                "restrictionMode": "NotRestricted"
              },
              "csekEnforcement": {
                "restrictionMode": "FullyRestricted"
              }
            }

        Omitted keys will not be sent in the API request. To clear restrictions
        for a specific encryption-type during an update, set its
        "restrictionMode" to "NotRestricted". For example, to clear any
        restrictions on GMEK: { "gmekEnforcement": { "restrictionMode":
        "NotRestricted" } }

     --ip-filter-file=IP_FILTER_FILE
        Sets the IP filter for the bucket. The IP filter is a list of ip ranges
        that are allowed to access the bucket. For example, The following JSON
        document shows the IP filter configuration with mode enabled and list
        of public network sources and vpc network sources:

            {
              "mode": "Enabled",
              "publicNetworkSource": { "allowedIpCidrRanges": ["0.0.0.0/0"] },
              "vpcNetworkSources": [
                  {
                      "network": "projects/PROJECT_NAME/global/networks/NETWORK_NAME",
                      "allowedIpCidrRanges": ["0.0.0.0/0"]
                  },
              ]
            }

        For more information about supported configurations, see Cloud Storage
        bucket IP filtering configurations
        (https://cloud.google.com/storage/docs/create-ip-filter#ip-filtering-configurations)

     --lifecycle-file=LIFECYCLE_FILE
        Sets the lifecycle management configuration on a bucket. For example,
        The following lifecycle management configuration JSON document
        specifies that all objects in this bucket that are more than 365 days
        old are deleted automatically:

            {
              "rule":
              [
                {
                  "action": {"type": "Delete"},
                  "condition": {"age": 365}
                }
              ]
            }

     --location=LOCATION, -l LOCATION
        Location (https://cloud.google.com/storage/docs/locations) for the
        bucket. If not specified, the location used by Cloud Storage is us. A
        bucket's location cannot be changed after creation.

     --[no-]pap, --[no-]public-access-prevention
        Sets public access prevention to "enforced". For details on how exactly
        public access is blocked, see:
        http://cloud.google.com/storage/docs/public-access-prevention. Use
        --public-access-prevention to enable and --no-public-access-prevention
        to disable.

     --placement=[REGION,...]
        A comma-separated list of regions that form the custom dual-region
        (https://cloud.google.com/storage/docs/locations#location-dr). Only
        regions within the same continent are or will ever be valid. Invalid
        location pairs (such as mixed-continent, or with unsupported regions)
        will return an error.

     --recovery-point-objective=SETTING, --rpo=SETTING
        Sets the recovery point objective
        (https://cloud.google.com/architecture/dr-scenarios-planning-guide#basics_of_dr_planning)
        of a bucket. This flag can only be used with multi-region and
        dual-region buckets. DEFAULT option is valid for multi-region and
        dual-regions buckets. ASYNC_TURBO option is only valid for dual-region
        buckets. If unspecified when the bucket is created, it defaults to
        DEFAULT for dual-region and multi-region buckets. For more information,
        see replication in Cloud Storage
        (https://cloud.google.com/storage/docs/availability-durability#cross-region-redundancy).
        SETTING must be one of: ASYNC_TURBO, DEFAULT.

     --retention-period=RETENTION_PERIOD
        Minimum retention period
        (https://cloud.google.com/storage/docs/bucket-lock#retention-periods)
        for objects stored in the bucket, for example
        --retention-period=P1Y1M1DT5S. Objects added to the bucket cannot be
        deleted until they've been stored for the specified length of time.
        Default is no retention period. Only available for Cloud Storage using
        the JSON API.

     --soft-delete-duration=SOFT_DELETE_DURATION
        Duration to retain soft-deleted objects. For example, "2w1d" is two
        weeks and one day. See gcloud topic datetimes for more information on
        the duration format. Setting 0 will disable soft delete policy on the
        bucket. Default is 7 days.

     --[no-]uniform-bucket-level-access, -b
        Turns on uniform bucket-level access setting. Default is False. Use
        --uniform-bucket-level-access to enable and
        --no-uniform-bucket-level-access to disable.

     At most one of these can be specified:

       --labels=[LABEL_KEYS_AND_VALUES,...]
          Sets the label configuration for the bucket. Accepts a
          comma-separated list of key=value pairs. Example:
          --labels=key1=value1,key2=value2

       --labels-file=LABELS_FILE
          Sets the label configuration for the bucket. An example label JSON
          document looks like the following:

              {
                "your_label_key": "your_label_value",
                "your_other_label_key": "your_other_label_value"
              }

AUTOCLASS FLAGS
     --autoclass-terminal-storage-class=AUTOCLASS_TERMINAL_STORAGE_CLASS
        The storage class that objects in the bucket eventually transition to
        if they are not read for a certain length of time. Only valid if
        Autoclass is enabled.

     --[no-]enable-autoclass
        The Autoclass feature automatically selects the best storage class for
        objects based on access patterns. Use --enable-autoclass to enable and
        --no-enable-autoclass to disable.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha storage buckets create
```

Adapted (not in the official docs): runnable form of the example(s) above: the commands are rewritten so that they run as described (see Notes).

```bash
cat > ip-filter.json <<'EOF'
{
  "mode": "Enabled",
  "publicNetworkSource": { "allowedIpCidrRanges": ["203.0.113.0/24"] },
  "vpcNetworkSources": [
    {
      "network": "projects/PROJECT_NAME/global/networks/NETWORK_NAME",
      "allowedIpCidrRanges": ["10.0.0.0/24"]
    }
  ]
}
EOF
gcloud storage buckets create gs://my-bucket --ip-filter-file=ip-filter.json --project=PROJECT_ID
```

### gcloud alpha storage buckets create

```text
NAME
    gcloud alpha storage buckets create - create buckets for storing objects

SYNOPSIS
    gcloud alpha storage buckets create URL [URL ...]
        [--additional-headers=HEADER=VALUE]
        [--default-encryption-key=DEFAULT_ENCRYPTION_KEY,
          -k DEFAULT_ENCRYPTION_KEY]
        [--default-storage-class=DEFAULT_STORAGE_CLASS,
          -c DEFAULT_STORAGE_CLASS, -s DEFAULT_STORAGE_CLASS]
        [--enable-hierarchical-namespace] [--enable-per-object-retention]
        [--encryption-enforcement-file=ENCRYPTION_ENFORCEMENT_FILE]
        [--ip-filter-file=IP_FILTER_FILE] [--lifecycle-file=LIFECYCLE_FILE]
        [--location=LOCATION, -l LOCATION]
        [--[no-]pap, --[no-]public-access-prevention]
        [--placement=[REGION,...]]
        [--recovery-point-objective=SETTING, --rpo=SETTING]
        [--retention-period=RETENTION_PERIOD]
        [--soft-delete-duration=SOFT_DELETE_DURATION]
        [--[no-]uniform-bucket-level-access, -b]
        [--labels=[LABEL_KEYS_AND_VALUES,...] | --labels-file=LABELS_FILE]
        [--autoclass-terminal-storage-class=AUTOCLASS_TERMINAL_STORAGE_CLASS
          --[no-]enable-autoclass] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud storage buckets create` | `URL [URL ...]` | POSITIONAL ARGUMENTS | The URLs of the buckets to create. |
| `gcloud storage buckets create` | `--additional-headers=HEADER=VALUE` | FLAGS | Includes arbitrary headers in storage API calls. |
| `gcloud storage buckets create` | `--default-encryption-key=DEFAULT_ENCRYPTION_KEY, -k DEFAULT_ENCRYPTION_KEY` | FLAGS | Set the default KMS key using the full path to the key, which has the following form: projects/\[project-id\]/locations/\[location\]/keyRings/\[key-ring\]/cryptoKeys/\[my-key\]. |
| `gcloud storage buckets create` | `--default-storage-class=DEFAULT_STORAGE_CLASS, -c DEFAULT_STORAGE_CLASS, -s DEFAULT_STORAGE_CLASS` | FLAGS | Default storage class (https://cloud.google.com/storage/docs/storage-classes) for the bucket. |
| `gcloud storage buckets create` | `--enable-hierarchical-namespace` | FLAGS | Enable hierarchical namespace for the bucket. |
| `gcloud storage buckets create` | `--enable-per-object-retention` | FLAGS | Enables each object in the bucket to have its own retention settings, which prevents deletion until stored for a specific length of time. |
| `gcloud storage buckets create` | `--encryption-enforcement-file=ENCRYPTION_ENFORCEMENT_FILE` | FLAGS | Sets the encryption enforcement configuration for the bucket from a JSON file. |
| `gcloud storage buckets create` | `--ip-filter-file=IP_FILTER_FILE` | FLAGS | Sets the IP filter for the bucket. |
| `gcloud storage buckets create` | `--lifecycle-file=LIFECYCLE_FILE` | FLAGS | Sets the lifecycle management configuration on a bucket. |
| `gcloud storage buckets create` | `--location=LOCATION, -l LOCATION` | FLAGS | Location (https://cloud.google.com/storage/docs/locations) for the bucket. |
| `gcloud storage buckets create` | `--[no-]pap, --[no-]public-access-prevention` | FLAGS | Sets public access prevention to "enforced". |
| `gcloud storage buckets create` | `--placement=[REGION,...]` | FLAGS | A comma-separated list of regions that form the custom dual-region (https://cloud.google.com/storage/docs/locations#location-dr). |
| `gcloud storage buckets create` | `--recovery-point-objective=SETTING, --rpo=SETTING` | FLAGS | Sets the recovery point objective (https://cloud.google.com/architecture/dr-scenarios-planning-guide#basics\_of\_dr\_planning) of a bucket. |
| `gcloud storage buckets create` | `--retention-period=RETENTION_PERIOD` | FLAGS | Minimum retention period (https://cloud.google.com/storage/docs/bucket-lock#retention-periods) for objects stored in the bucket, for example --retention-period=P1Y1M1DT5S. |
| `gcloud storage buckets create` | `--soft-delete-duration=SOFT_DELETE_DURATION` | FLAGS | Duration to retain soft-deleted objects. |
| `gcloud storage buckets create` | `--[no-]uniform-bucket-level-access, -b` | FLAGS | Turns on uniform bucket-level access setting. |
| `gcloud storage buckets create` | `--labels=[LABEL_KEYS_AND_VALUES,...]` | FLAGS | Sets the label configuration for the bucket. |
| `gcloud storage buckets create` | `--labels-file=LABELS_FILE` | FLAGS | Sets the label configuration for the bucket. |
| `gcloud storage buckets create` | `--autoclass-terminal-storage-class=AUTOCLASS_TERMINAL_STORAGE_CLASS` | AUTOCLASS FLAGS | The storage class that objects in the bucket eventually transition to if they are not read for a certain length of time. |
| `gcloud storage buckets create` | `--[no-]enable-autoclass` | AUTOCLASS FLAGS | The Autoclass feature automatically selects the best storage class for objects based on access patterns. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could create a bucket in a project you did not intend; the examples here use `--project=PROJECT_ID`; bucket names are global across projects, so confirm that the name is free and that `--project` is the project that should own the new bucket. Replace it and the bucket name in the example with your values.
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Relocation: the `--location` description says a bucket's location cannot be changed after creation; Cloud Storage bucket relocation (`gcloud storage buckets relocate`, see `storage-buckets-relocate.md`) can move an existing bucket to another location, and it is available only when Storage Intelligence is configured (see `cloud-storage-basics/locations.md`); otherwise copy the data to a new bucket in the other location.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the `--ip-filter-file` JSON example ends the `vpcNetworkSources` array with a trailing comma after the last element, which is not valid JSON; the runnable form writes the file without it. It also replaces the allow-all range `0.0.0.0/0` with example ranges (`203.0.113.0/24`, a documentation range, and `10.0.0.0/24`); list the ranges that must reach the bucket, since an enabled IP filter blocks requests from every other address.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/storage/buckets/create (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
