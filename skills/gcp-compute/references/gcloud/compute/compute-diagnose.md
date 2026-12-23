---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/diagnose
---

# gcloud compute diagnose

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute diagnose export-logs

Adapted (not in the official docs): in this help text, the `export-logs` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute diagnose export-logs - triggers instance to gather logs and
        upload them to a Cloud Storage Bucket

SYNOPSIS
    gcloud compute diagnose export-logs INSTANCE_NAME
        [--collect-process-traces] [--zone=ZONE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Gathers logs from a running Compute Engine VM and exports them to a Google
    Cloud Storage Bucket. Outputs a path to the logs within the Bucket.

EXAMPLES
    To export logs and upload them to a Cloud Storage Bucket, run:

        $ gcloud compute diagnose export-logs example-instance \
            --zone=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     INSTANCE_NAME
        Name of the instance to operate on. For details on valid instance
        names, refer to the criteria documented under the field 'name' at:
        https://cloud.google.com/compute/docs/reference/rest/v1/instances

FLAGS
     --collect-process-traces
        Collect a 10 minute trace of the running system. On Windows, this
        utilizes Windows Performance Recorder. It records CPU, disk, file, and
        network activity during that time.

     --zone=ZONE
        Zone of the instance to operate on. If not specified, you might be
        prompted to select a zone (interactive mode only). gcloud attempts to
        identify the appropriate zone by searching for resources in your
        currently active project. If the zone cannot be determined, gcloud
        prompts you for a selection with all available Google Cloud Platform
        zones.

        To avoid prompting when this flag is omitted, the user can set the
        compute/zone property:

            $ gcloud config set compute/zone ZONE

        A list of zones can be fetched by running:

            $ gcloud compute zones list

        To unset the property, run:

            $ gcloud config unset compute/zone

        Alternatively, the zone can be stored in the environment variable
        CLOUDSDK_COMPUTE_ZONE.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute diagnose export-logs

        $ gcloud beta compute diagnose export-logs
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud compute diagnose export-logs example-instance \
    --zone=us-central1-a \
    --project=PROJECT_ID
```

### gcloud compute diagnose routes

Adapted (not in the official docs): in this help text, the `routes` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute diagnose routes - routes to/from Compute Engine virtual
        machine instances

SYNOPSIS
    gcloud compute diagnose routes [NAME ...] [--container=CONTAINER]
        [--dry-run] [--external-route-ip=EXTERNAL_ROUTE_IP]
        [--force-key-file-overwrite] [--plain] [--regexp=REGEXP, -r REGEXP]
        [--reverse-traceroute] [--ssh-flag=SSH_FLAG]
        [--ssh-key-file=SSH_KEY_FILE]
        [--strict-host-key-checking=STRICT_HOST_KEY_CHECKING] [--user=USER]
        [--zones=ZONE,[ZONE,...]]
        [--ssh-key-expiration=SSH_KEY_EXPIRATION
          | --ssh-key-expire-after=SSH_KEY_EXPIRE_AFTER] [GCLOUD_WIDE_FLAG ...]
        [-- TRACEROUTE_ARGS ...]

DESCRIPTION
    Routes to/from Compute Engine virtual machine instances.

    NOTE: The name filtering will cycle through all the VMs in the project.
    Depending on the size of the project, this could be a considerable amount
    of work.

    If that is the case, use the --regexp flag to filter down the amount of VMs
    considered in the filtering.

EXAMPLES
    To route to/from Compute Engine virtual machine instances, run:

        $ gcloud compute diagnose routes \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     [NAME ...]
        If provided, show details for the specified names and/or URIs of
        resources.

     [-- TRACEROUTE_ARGS ...]
        Flags and positionals passed to the underlying traceroute call.

        The '--' argument must be specified between gcloud specific args on the
        left and TRACEROUTE_ARGS on the right. Example:

            $ gcloud compute diagnose routes example-instance -- -w 0.5 -q 5 42

FLAGS
     --container=CONTAINER
        The name or ID of a container inside of the virtual machine instance to
        connect to. This only applies to virtual machines that are using a
        Container-Optimized OS virtual machine image. For more information, see
        https://cloud.google.com/compute/docs/containers

     --dry-run
        Print the equivalent scp/ssh command that would be run to stdout,
        instead of executing it.

     --external-route-ip=EXTERNAL_ROUTE_IP
        For reverse traceroute, this will be the ip given to the VM instance to
        traceroute to. This will override all obtained ips.

     --force-key-file-overwrite
        If set, regenerates and overwrites the files associated with a broken
        SSH key without asking for confirmation in both interactive and
        non-interactive environments.

        If disabled using --no-force-key-file-overwrite, the files associated
        with a broken SSH key are not regenerated and the command fails in both
        interactive and non-interactive environments.

     --plain
        Suppress the automatic addition of ssh(1)/scp(1) flags. This flag is
        useful if you want to take care of authentication yourself or use
        specific ssh/scp features.

     --regexp=REGEXP, -r REGEXP
        Regular expression to filter the names of the results on. Any names
        that do not match the entire regular expression will be filtered out.

     --reverse-traceroute
        If enabled, will also run traceroute from the VM to the host

     --ssh-flag=SSH_FLAG
        Additional flags to be passed to ssh(1). It is recommended that flags
        be passed using an assignment operator and quotes. This flag will
        replace occurences of %USER% and %INSTANCE% with their dereferenced
        values. Example:

            $ gcloud compute diagnose routes example-instance \
                --zone us-central1-a           --ssh-flag="-vvv" \
                --ssh-flag="-L 80:%INSTANCE%:80"

        is equivalent to passing the flags --vvv and -L 80:162.222.181.197:80
        to ssh(1) if the external IP address of 'example-instance' is
        162.222.181.197.

     --ssh-key-file=SSH_KEY_FILE
        The path to the SSH key file. By default, this is
        ~/.ssh/google_compute_engine.

     --strict-host-key-checking=STRICT_HOST_KEY_CHECKING
        Override the default behavior of StrictHostKeyChecking for the
        connection. By default, StrictHostKeyChecking is set to 'no' the first
        time you connect to an instance, and will be set to 'yes' for all
        subsequent connections. STRICT_HOST_KEY_CHECKING must be one of: yes,
        no, ask.

     --user=USER
        User for login to the selected VMs. If not specified, the default user
        will be used.

     --zones=ZONE,[ZONE,...]
        If provided, only resources from the given zones are queried.

     At most one of these can be specified:

       --ssh-key-expiration=SSH_KEY_EXPIRATION
          The time when the ssh key will be valid until, such as
          "2017-08-29T18:52:51.142Z." This is only valid if the instance is not
          using OS Login. See $ gcloud topic datetimes for information on time
          formats.

       --ssh-key-expire-after=SSH_KEY_EXPIRE_AFTER
          The maximum length of time an SSH key is valid for once created and
          installed, e.g. 2m for 2 minutes. See $ gcloud topic datetimes for
          information on duration formats.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute diagnose routes

        $ gcloud beta compute diagnose routes
```

### gcloud beta compute diagnose export-logs

```text
NAME
    gcloud beta compute diagnose export-logs - triggers instance to gather logs
        and upload them to a Cloud Storage Bucket

SYNOPSIS
    gcloud beta compute diagnose export-logs INSTANCE_NAME
        [--collect-process-traces] [--zone=ZONE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute diagnose routes

```text
NAME
    gcloud beta compute diagnose routes - routes to/from Compute Engine virtual
        machine instances

SYNOPSIS
    gcloud beta compute diagnose routes [NAME ...] [--container=CONTAINER]
        [--dry-run] [--external-route-ip=EXTERNAL_ROUTE_IP]
        [--force-key-file-overwrite] [--plain] [--regexp=REGEXP, -r REGEXP]
        [--reverse-traceroute] [--ssh-flag=SSH_FLAG]
        [--ssh-key-file=SSH_KEY_FILE]
        [--strict-host-key-checking=STRICT_HOST_KEY_CHECKING] [--user=USER]
        [--zones=ZONE,[ZONE,...]]
        [--ssh-key-expiration=SSH_KEY_EXPIRATION
          | --ssh-key-expire-after=SSH_KEY_EXPIRE_AFTER] [GCLOUD_WIDE_FLAG ...]
        [-- TRACEROUTE_ARGS ...]
```

### gcloud alpha compute diagnose boot

Adapted (not in the official docs): in this help text, the `boot` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`INSTANCE_NAME_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha compute diagnose boot - analyze a VM's serial console output
        for boot issues

SYNOPSIS
    gcloud alpha compute diagnose boot INSTANCE_NAME [--zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To analyze the boot logs of an instance named 'INSTANCE_NAME_ID' in zone
    'us-central1-a', run:

        $ gcloud alpha compute diagnose boot INSTANCE_NAME_ID --zone=us-central1-a \
            --project=PROJECT_ID
```

### gcloud alpha compute diagnose export-logs

```text
NAME
    gcloud alpha compute diagnose export-logs - triggers instance to gather
        logs and upload them to a Cloud Storage Bucket

SYNOPSIS
    gcloud alpha compute diagnose export-logs INSTANCE_NAME
        [--collect-process-traces] [--support-case=CASE] [--zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute diagnose restarts

Adapted (not in the official docs): in this help text, the `restarts` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`INSTANCE_NAME_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha compute diagnose restarts - list the stops, resets and
        terminations of a VM with their causes

SYNOPSIS
    gcloud alpha compute diagnose restarts INSTANCE_NAME
        [--endpoint-mode=ENDPOINT_MODE] [--freshness=FRESHNESS; default="7d"]
        [--zone=ZONE] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list the stops, resets and terminations of an instance named 'INSTANCE_NAME_ID' in
    zone 'us-central1-a' over the default window of the last 7 days, run:

        $ gcloud alpha compute diagnose restarts INSTANCE_NAME_ID --zone=us-central1-a \
            --project=PROJECT_ID

    To list the events of the last 30 days as JSON, including the user agent,
    insert ID and confidence of each event, run:

        $ gcloud alpha compute diagnose restarts INSTANCE_NAME_ID \
            --zone=us-central1-a --freshness=30d --format=json \
            --project=PROJECT_ID
```

### gcloud alpha compute diagnose routes

```text
NAME
    gcloud alpha compute diagnose routes - routes to/from Compute Engine
        virtual machine instances

SYNOPSIS
    gcloud alpha compute diagnose routes [NAME ...] [--container=CONTAINER]
        [--dry-run] [--external-route-ip=EXTERNAL_ROUTE_IP]
        [--force-key-file-overwrite] [--plain] [--regexp=REGEXP, -r REGEXP]
        [--reverse-traceroute] [--ssh-flag=SSH_FLAG]
        [--ssh-key-file=SSH_KEY_FILE]
        [--strict-host-key-checking=STRICT_HOST_KEY_CHECKING] [--user=USER]
        [--zones=ZONE,[ZONE,...]]
        [--ssh-key-expiration=SSH_KEY_EXPIRATION
          | --ssh-key-expire-after=SSH_KEY_EXPIRE_AFTER] [GCLOUD_WIDE_FLAG ...]
        [-- TRACEROUTE_ARGS ...]
```

### gcloud alpha compute diagnose ssh

Adapted (not in the official docs): in this help text, the `ssh` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`INSTANCE_NAME_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha compute diagnose ssh - diagnose SSH access issues for a VM
        without connecting

SYNOPSIS
    gcloud alpha compute diagnose ssh INSTANCE_NAME [--tunnel-through-iap]
        [--zone=ZONE] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To diagnose SSH access issues for an instance named INSTANCE_NAME_ID in zone
    us-central1-a, run:

        $ gcloud alpha compute diagnose ssh INSTANCE_NAME_ID --zone=us-central1-a \
            --project=PROJECT_ID

    To view the diagnostic findings in JSON format, run:

        $ gcloud alpha compute diagnose ssh INSTANCE_NAME_ID \
            --zone=us-central1-a --format=json \
            --project=PROJECT_ID

    To check IAP permissions and firewall rules as if connecting through
    Identity-Aware Proxy TCP forwarding, run:

        $ gcloud alpha compute diagnose ssh INSTANCE_NAME_ID \
            --zone=us-central1-a --tunnel-through-iap \
            --project=PROJECT_ID
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute diagnose export-logs` | `INSTANCE_NAME` | POSITIONAL ARGUMENTS | Name of the instance to operate on. |
| `gcloud compute diagnose export-logs` | `--collect-process-traces` | FLAGS | Collect a 10 minute trace of the running system. |
| `gcloud compute diagnose export-logs` | `--zone=ZONE` | FLAGS | Zone of the instance to operate on. |
| `gcloud compute diagnose routes` | `[NAME ...]` | POSITIONAL ARGUMENTS | If provided, show details for the specified names and/or URIs of resources. |
| `gcloud compute diagnose routes` | `[-- TRACEROUTE_ARGS ...]` | POSITIONAL ARGUMENTS | Flags and positionals passed to the underlying traceroute call. |
| `gcloud compute diagnose routes` | `--container=CONTAINER` | FLAGS | The name or ID of a container inside of the virtual machine instance to connect to. |
| `gcloud compute diagnose routes` | `--dry-run` | FLAGS | Print the equivalent scp/ssh command that would be run to stdout, instead of executing it. |
| `gcloud compute diagnose routes` | `--external-route-ip=EXTERNAL_ROUTE_IP` | FLAGS | For reverse traceroute, this will be the ip given to the VM instance to traceroute to. |
| `gcloud compute diagnose routes` | `--force-key-file-overwrite` | FLAGS | If set, regenerates and overwrites the files associated with a broken SSH key without asking for confirmation in both interactive and non-interactive environments. |
| `gcloud compute diagnose routes` | `--plain` | FLAGS | Suppress the automatic addition of ssh(1)/scp(1) flags. |
| `gcloud compute diagnose routes` | `--regexp=REGEXP, -r REGEXP` | FLAGS | Regular expression to filter the names of the results on. |
| `gcloud compute diagnose routes` | `--reverse-traceroute` | FLAGS | If enabled, will also run traceroute from the VM to the host |
| `gcloud compute diagnose routes` | `--ssh-flag=SSH_FLAG` | FLAGS | Additional flags to be passed to ssh(1). |
| `gcloud compute diagnose routes` | `--ssh-key-file=SSH_KEY_FILE` | FLAGS | The path to the SSH key file. |
| `gcloud compute diagnose routes` | `--strict-host-key-checking=STRICT_HOST_KEY_CHECKING` | FLAGS | Override the default behavior of StrictHostKeyChecking for the connection. |
| `gcloud compute diagnose routes` | `--user=USER` | FLAGS | User for login to the selected VMs. |
| `gcloud compute diagnose routes` | `--zones=ZONE,[ZONE,...]` | FLAGS | If provided, only resources from the given zones are queried. |
| `gcloud compute diagnose routes` | `--ssh-key-expiration=SSH_KEY_EXPIRATION` | FLAGS | The time when the ssh key will be valid until, such as "2017-08-29T18:52:51.142Z." This is only valid if the instance is not using OS Login. |
| `gcloud compute diagnose routes` | `--ssh-key-expire-after=SSH_KEY_EXPIRE_AFTER` | FLAGS | The maximum length of time an SSH key is valid for once created and installed, e.g. 2m for 2 minutes. |
| `gcloud alpha compute diagnose boot` | `INSTANCE_NAME` | POSITIONAL ARGUMENTS | Name of the instance to operate on. |
| `gcloud alpha compute diagnose boot` | `--zone=ZONE` | FLAGS | Zone of the instance to operate on. |
| `gcloud alpha compute diagnose restarts` | `INSTANCE_NAME` | POSITIONAL ARGUMENTS | Name of the instance to operate on. |
| `gcloud alpha compute diagnose restarts` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud alpha compute diagnose restarts` | `--freshness=FRESHNESS` | FLAGS | Return events that are not older than this value. Default: "7d". |
| `gcloud alpha compute diagnose restarts` | `--zone=ZONE` | FLAGS | Zone of the instance to operate on. |
| `gcloud alpha compute diagnose ssh` | `INSTANCE_NAME` | POSITIONAL ARGUMENTS | Name of the instance to operate on. |
| `gcloud alpha compute diagnose ssh` | `--tunnel-through-iap` | FLAGS | Check the IAP permission and firewall rule as if connecting through IAP; this is also assumed when the instance has no external IP address. |
| `gcloud alpha compute diagnose ssh` | `--zone=ZONE` | FLAGS | Zone of the instance to operate on. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `boot` / `export-logs` / `restarts` / `routes` / `ssh` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`INSTANCE_NAME_ID`), also in their descriptions. The `$ gcloud` examples inside the flag descriptions and the command descriptions of the help text do not name the project (this page does not add `--project` to them); add `--project` with the ID of the target project (and your resource IDs) when you run one.
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the `export-logs` example passes `--zone=us-central1`, which is a region, not a zone (`--zone=ZONE` is the zone of the instance); the runnable form uses `--zone=us-central1-a` (use the zone of your VM).
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/diagnose (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
