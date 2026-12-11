---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instances/update-container
---

# gcloud compute instances update-container

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute instances update-container

Adapted (not in the official docs): in this help text, the `update-container` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute instances update-container - updates Compute Engine virtual
        machine instances running container images

SYNOPSIS
    gcloud compute instances update-container INSTANCE_NAME
        [--container-image=CONTAINER_IMAGE]
        [--container-mount-disk=[mode=MODE],
          [mount-path=MOUNT-PATH],[name=NAME],[partition=PARTITION]]
        [--container-privileged] [--container-restart-policy=POLICY]
        [--container-stdin] [--container-tty]
        [--[no-]shielded-integrity-monitoring]
        [--shielded-learn-integrity-policy] [--[no-]shielded-secure-boot]
        [--[no-]shielded-vtpm] [--zone=ZONE]
        [--clear-container-args | --container-arg=CONTAINER_ARG]
        [--clear-container-command | --container-command=CONTAINER_COMMAND]
        [--container-env=[KEY=VALUE, ...,...]
          --container-env-file=CONTAINER_ENV_FILE
          --remove-container-env=[KEY,...]]
        [--container-mount-host-path=[host-path=HOSTPATH,
          mount-path=MOUNTPATH[,mode=MODE],...]
          --container-mount-tmpfs=[mount-path=MOUNTPATH,...]
          --remove-container-mounts=[MOUNTPATH[,MOUNTPATH,...],...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    (DEPRECATED) The option to deploy a container during VM creation using the
    container startup agent is deprecated. Use alternative services to run
    containers on your VMs. Learn more at
    https://cloud.google.com/compute/docs/containers/migrate-containers.

    gcloud compute instances update-container updates Compute Engine virtual
    machines that runs a Docker image. For example:

        $ gcloud compute instances update-container instance-1 \
            --zone us-central1-a         \
            --container-image=gcr.io/google-containers/busybox

    updates an instance called instance-1, in the us-central1-a zone, to run
    the 'busybox' image.

    For more examples, refer to the EXAMPLES section below.

EXAMPLES
    To run the gcr.io/google-containers/busybox image on an instance named
    'instance-1' that executes 'echo "Hello world"' as a run command, run:

        $ gcloud compute instances update-container instance-1 \
            --container-image=gcr.io/google-containers/busybox \
            --container-command='echo "Hello world"' \
            --project=PROJECT_ID

    To run the gcr.io/google-containers/busybox image in privileged mode, run:

        $ gcloud compute instances update-container instance-1 \
            --container-image=gcr.io/google-containers/busybox \
            --container-privileged \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     INSTANCE_NAME
        Name of the instance to update. For details on valid instance names,
        refer to the criteria documented under the field 'name' at:
        https://cloud.google.com/compute/docs/reference/rest/v1/instances

FLAGS
     --container-image=CONTAINER_IMAGE
        Sets container image in the declaration to the specified value.

        Empty string is not allowed.

     --container-mount-disk=[mode=MODE],[mount-path=MOUNT-PATH],[name=NAME],[partition=PARTITION]
        Mounts a disk to the container by using mount-path or updates how the
        volume is mounted if the same mount path has already been declared. The
        disk must already be attached to the instance with a device-name that
        matches the disk name. Multiple flags are allowed.

         name
            Name of the disk. Can be omitted if exactly one additional disk is
            attached to the instance. The name of the single additional disk
            will be used by default.

         mount-path
            Path on container to mount to. Mount paths with spaces and commas
            (and other special characters) are not supported by this command.

         partition
            Optional. The partition of the disk to mount. Multiple partitions
            of a disk can be mounted.

         mode
            Volume mount mode: rw (read/write) or ro (read-only). Defaults to
            rw. Fails if the disk mode is ro and volume mount mode is rw.

     --container-privileged
        Sets permission to run container to the specified value.

     --container-restart-policy=POLICY
        Sets container restart policy to the specified value. POLICY must be
        one of: never, on-failure, always.

     --container-stdin
        Sets configuration whether to keep container STDIN always open to the
        specified value.

     --container-tty
        Sets configuration whether to allocate a pseudo-TTY for the container
        to the specified value.

     --[no-]shielded-integrity-monitoring
        Enables monitoring and attestation of the boot integrity of the
        instance. The attestation is performed against the integrity policy
        baseline. This baseline is initially derived from the implicitly
        trusted boot image when the instance is created. This baseline can be
        updated by using gcloud compute instances update-container
        --shielded-learn-integrity-policy. On Shielded VM instances, integrity
        monitoring is enabled by default. For information about how to modify
        Shielded VM options, see
        https://cloud.google.com/compute/docs/instances/modifying-shielded-vm.
        For information about monitoring integrity on Shielded VM instances,
        see
        https://cloud.google.com/compute/docs/instances/integrity-monitoring."
        Changes to this setting with the update command only take effect after
        stopping and starting the instance. Use --shielded-integrity-monitoring
        to enable and --no-shielded-integrity-monitoring to disable.

     --shielded-learn-integrity-policy
        Causes the instance to re-learn the integrity policy baseline using the
        current instance configuration. Use this flag after any planned
        boot-specific changes in the instance configuration, like kernel
        updates or kernel driver installation.

     --[no-]shielded-secure-boot
        The instance boots with secure boot enabled. On Shielded VM instances,
        Secure Boot is not enabled by default. For information about how to
        modify Shielded VM options, see
        https://cloud.google.com/compute/docs/instances/modifying-shielded-vm.
        Changes to this setting with the update command only take effect after
        stopping and starting the instance. Use --shielded-secure-boot to
        enable and --no-shielded-secure-boot to disable.

     --[no-]shielded-vtpm
        The instance boots with the TPM (Trusted Platform Module) enabled. A
        TPM is a hardware module that can be used for different security
        operations such as remote attestation, encryption, and sealing of keys.
        On Shielded VM instances, vTPM is enabled by default. For information
        about how to modify Shielded VM options, see
        https://cloud.google.com/compute/docs/instances/modifying-shielded-vm.
        Changes to this setting with the update command only take effect after
        stopping and starting the instance. Use --shielded-vtpm to enable and
        --no-shielded-vtpm to disable.

     --zone=ZONE
        Zone of the instance to update. If not specified, you might be prompted
        to select a zone (interactive mode only). gcloud attempts to identify
        the appropriate zone by searching for resources in your currently
        active project. If the zone cannot be determined, gcloud prompts you
        for a selection with all available Google Cloud Platform zones.

        To avoid prompting when this flag is omitted, the user can set the
        compute/zone property:

            $ gcloud config set compute/zone ZONE

        A list of zones can be fetched by running:

            $ gcloud compute zones list

        To unset the property, run:

            $ gcloud config unset compute/zone

        Alternatively, the zone can be stored in the environment variable
        CLOUDSDK_COMPUTE_ZONE.

     At most one of these can be specified:

       --clear-container-args
          Removes the list of arguments from container declaration.

          Cannot be used in the same command with --container-arg.

       --container-arg=CONTAINER_ARG
          Completely replaces the list of arguments with the new list. Each
          argument must have a separate --container-arg flag. Arguments are
          appended the new list in the order of flags.

          Cannot be used in the same command with --clear-container-arg.

     At most one of these can be specified:

       --clear-container-command
          Removes command from container declaration.

          Cannot be used in the same command with --container-command.

       --container-command=CONTAINER_COMMAND
          Sets command in the declaration to the specified value. Empty string
          is not allowed.

          Cannot be used in the same command with --clear-container-command.

     --container-env=[KEY=VALUE, ...,...]
        Update environment variables KEY with value VALUE passed to container.
        * Sets KEY to the specified value.
        * Adds KEY = VALUE, if KEY is not yet declared.
        * Only the last value of KEY is taken when KEY is repeated more than
          once.

        Values, declared with --container-env flag override those with the same
        KEY from file, provided in --container-env-file.

     --container-env-file=CONTAINER_ENV_FILE
        Update environment variables from a file. Same update rules as for
        --container-env apply. Values, declared with --container-env flag
        override those with the same KEY from file.

        File with environment variables declarations in format used by docker
        (almost). This means:
        * Lines are in format KEY=VALUE
        * Values must contain equality signs.
        * Variables without values are not supported (this is different from
          docker format).
        * If # is first non-whitespace character in a line the line is
          ignored as a comment.

     --remove-container-env=[KEY,...]
        Removes environment variables KEY from container declaration Does
        nothing, if a variable is not present.

     --container-mount-host-path=[host-path=HOSTPATH,mount-path=MOUNTPATH[,mode=MODE],...]
        Mounts a volume by using host-path.
        * Adds a volume, if mount-path is not yet declared.
        * Replaces a volume, if mount-path is declared. All parameters
          (host-path, mount-path, mode) are completely replaced.

         host-path
            Path on host to mount from.

         mount-path
            Path on container to mount to. Mount paths with spaces and commas
            (and other special characters) are not supported by this command.

         mode
            Volume mount mode: rw (read/write) or ro (read-only).

            Default: rw.

     --container-mount-tmpfs=[mount-path=MOUNTPATH,...]
        Mounts empty tmpfs into container at MOUNTPATH.

         mount-path
            Path on container to mount to. Mount paths with spaces and commas
            (and other special characters) are not supported by this command.

     --remove-container-mounts=[MOUNTPATH[,MOUNTPATH,...],...]
        Removes volume mounts (host-path, tmpfs, disk) with mountPath:
        MOUNTPATH from container declaration.

        Does nothing, if a volume mount is not declared.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute instances update-container

        $ gcloud beta compute instances update-container
```

### gcloud beta compute instances update-container

```text
NAME
    gcloud beta compute instances update-container - updates Compute Engine
        virtual machine instances running container images

SYNOPSIS
    gcloud beta compute instances update-container INSTANCE_NAME
        [--container-image=CONTAINER_IMAGE]
        [--container-mount-disk=[mode=MODE],
          [mount-path=MOUNT-PATH],[name=NAME],[partition=PARTITION]]
        [--container-privileged] [--container-restart-policy=POLICY]
        [--container-stdin] [--container-tty]
        [--[no-]shielded-integrity-monitoring]
        [--shielded-learn-integrity-policy] [--[no-]shielded-secure-boot]
        [--[no-]shielded-vtpm] [--zone=ZONE]
        [--clear-container-args | --container-arg=CONTAINER_ARG]
        [--clear-container-command | --container-command=CONTAINER_COMMAND]
        [--container-env=[KEY=VALUE, ...,...]
          --container-env-file=CONTAINER_ENV_FILE
          --remove-container-env=[KEY,...]]
        [--container-mount-host-path=[host-path=HOSTPATH,
          mount-path=MOUNTPATH[,mode=MODE],...]
          --container-mount-tmpfs=[mount-path=MOUNTPATH,...]
          --remove-container-mounts=[MOUNTPATH[,MOUNTPATH,...],...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute instances update-container

```text
NAME
    gcloud alpha compute instances update-container - updates Compute Engine
        virtual machine instances running container images

SYNOPSIS
    gcloud alpha compute instances update-container INSTANCE_NAME
        [--container-image=CONTAINER_IMAGE]
        [--container-mount-disk=[mode=MODE],
          [mount-path=MOUNT-PATH],[name=NAME],[partition=PARTITION]]
        [--container-privileged] [--container-restart-policy=POLICY]
        [--container-stdin] [--container-tty]
        [--[no-]shielded-integrity-monitoring]
        [--shielded-learn-integrity-policy] [--[no-]shielded-secure-boot]
        [--[no-]shielded-vtpm] [--zone=ZONE]
        [--clear-container-args | --container-arg=CONTAINER_ARG]
        [--clear-container-command | --container-command=CONTAINER_COMMAND]
        [--container-env=[KEY=VALUE, ...,...]
          --container-env-file=CONTAINER_ENV_FILE
          --remove-container-env=[KEY,...]]
        [--container-mount-host-path=[host-path=HOSTPATH,
          mount-path=MOUNTPATH[,mode=MODE],...]
          --container-mount-tmpfs=[mount-path=MOUNTPATH,...]
          --remove-container-mounts=[MOUNTPATH[,MOUNTPATH,...],...]]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute instances update-container` | `INSTANCE_NAME` | POSITIONAL ARGUMENTS | Name of the instance to update. |
| `gcloud compute instances update-container` | `--container-image=CONTAINER_IMAGE` | FLAGS | Sets container image in the declaration to the specified value. |
| `gcloud compute instances update-container` | `--container-mount-disk=[mode=MODE],[mount-path=MOUNT-PATH],[name=NAME],[partition=PARTITION]` | FLAGS | Mounts a disk to the container by using mount-path or updates how the volume is mounted if the same mount path has already been declared. |
| `gcloud compute instances update-container` | `--container-privileged` | FLAGS | Sets permission to run container to the specified value. |
| `gcloud compute instances update-container` | `--container-restart-policy=POLICY` | FLAGS | Sets container restart policy to the specified value. |
| `gcloud compute instances update-container` | `--container-stdin` | FLAGS | Sets configuration whether to keep container STDIN always open to the specified value. |
| `gcloud compute instances update-container` | `--container-tty` | FLAGS | Sets configuration whether to allocate a pseudo-TTY for the container to the specified value. |
| `gcloud compute instances update-container` | `--[no-]shielded-integrity-monitoring` | FLAGS | Enables monitoring and attestation of the boot integrity of the instance. |
| `gcloud compute instances update-container` | `--shielded-learn-integrity-policy` | FLAGS | Causes the instance to re-learn the integrity policy baseline using the current instance configuration. |
| `gcloud compute instances update-container` | `--[no-]shielded-secure-boot` | FLAGS | The instance boots with secure boot enabled. |
| `gcloud compute instances update-container` | `--[no-]shielded-vtpm` | FLAGS | The instance boots with the TPM (Trusted Platform Module) enabled. |
| `gcloud compute instances update-container` | `--zone=ZONE` | FLAGS | Zone of the instance to update. |
| `gcloud compute instances update-container` | `--clear-container-args` | FLAGS | Removes the list of arguments from container declaration. |
| `gcloud compute instances update-container` | `--container-arg=CONTAINER_ARG` | FLAGS | Completely replaces the list of arguments with the new list. |
| `gcloud compute instances update-container` | `--clear-container-command` | FLAGS | Removes command from container declaration. |
| `gcloud compute instances update-container` | `--container-command=CONTAINER_COMMAND` | FLAGS | Sets command in the declaration to the specified value. |
| `gcloud compute instances update-container` | `--container-env=[KEY=VALUE, ...,...]` | FLAGS | Update environment variables KEY with value VALUE passed to container. \* Sets KEY to the specified value. \* Adds KEY = VALUE, if KEY is not yet declared. \* Only the last value of KEY is taken when KEY is repeated more than once. |
| `gcloud compute instances update-container` | `--container-env-file=CONTAINER_ENV_FILE` | FLAGS | Update environment variables from a file. |
| `gcloud compute instances update-container` | `--remove-container-env=[KEY,...]` | FLAGS | Removes environment variables KEY from container declaration Does nothing, if a variable is not present. |
| `gcloud compute instances update-container` | `--container-mount-host-path=[host-path=HOSTPATH,mount-path=MOUNTPATH[,mode=MODE],...]` | FLAGS | Mounts a volume by using host-path. \* Adds a volume, if mount-path is not yet declared. \* Replaces a volume, if mount-path is declared. |
| `gcloud compute instances update-container` | `--container-mount-tmpfs=[mount-path=MOUNTPATH,...]` | FLAGS | Mounts empty tmpfs into container at MOUNTPATH. |
| `gcloud compute instances update-container` | `--remove-container-mounts=[MOUNTPATH[,MOUNTPATH,...],...]` | FLAGS | Removes volume mounts (host-path, tmpfs, disk) with mountPath: MOUNTPATH from container declaration. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update-container` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. The `$ gcloud` examples inside the flag descriptions and the command descriptions of the help text do not name the project (this page does not add `--project` to them); add `--project` with the ID of the target project (and your resource IDs) when you run one.
- Deprecated (quoted from the 593.0.0 help; the migration target is the one the help names): `gcloud compute instances update-container`: "The option to deploy a container during VM creation using the container startup agent is deprecated. Use alternative services to run containers on your VMs. Learn more at https://cloud.google.com/compute/docs/containers/migrate-containers.".
- Corrected from the official docs (the help text above is verbatim): the `--container-arg` description says it "Cannot be used in the same command with --clear-container-arg"; the flag in the SYNOPSIS is `--clear-container-args` (gcloud 593.0.0 rejects `--clear-container-arg`: "did you mean '--clear-container-args'?").
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Deprecated alpha / beta commands (the 593.0.0 help marks them `(DEPRECATED)` at the start of the DESCRIPTION, which this page leaves out for alpha and beta commands; quoted verbatim): `gcloud beta compute instances update-container`: "The option to deploy a container during VM creation using the container startup agent is deprecated. Use alternative services to run containers on your VMs. Learn more at https://cloud.google.com/compute/docs/containers/migrate-containers."; `gcloud alpha compute instances update-container`: "The option to deploy a container during VM creation using the container startup agent is deprecated. Use alternative services to run containers on your VMs. Learn more at https://cloud.google.com/compute/docs/containers/migrate-containers.". Do not start new work with them; use the command that the quote names, where it names one.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instances/update-container (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
