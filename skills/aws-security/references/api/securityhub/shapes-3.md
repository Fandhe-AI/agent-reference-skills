---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/securityhub/service/2018-10-26/securityhub-2018-10-26.json
---

# AWS SecurityHub data types (securityhub) (part 3/9)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `securityhub`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/securityhub/service/2018-10-26/securityhub-2018-10-26.json#L10800-L10813 (shape `AwsEcsTaskDefinitionContainerDefinitionsRepositoryCredentialsDetails`, lines 10800-10813 of the model file, verbatim):

```json
    "com.amazonaws.securityhub#AwsEcsTaskDefinitionContainerDefinitionsRepositoryCredentialsDetails": {
      "type": "structure",
      "members": {
        "CredentialsParameter": {
          "target": "com.amazonaws.securityhub#NonEmptyString",
          "traits": {
            "smithy.api#documentation": "<p>The ARN of the secret that contains the private repository credentials.</p>"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>The private repository authentication credentials to use.</p>"
      }
    },
```

## Options / Props

### AwsEcsTaskDefinitionContainerDefinitionsDependsOnDetails

- Kind: structure
- A dependency that is defined for container startup and shutdown.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Condition` | string | no | pattern `\S` | The dependency condition of the dependent container. Indicates the required status of the dependent container before the current container can start. Valid values are as follows:<br>- `COMPLETE`<br>- `HEALTHY`<br>- `SUCCESS`<br>- `START` |
| `ContainerName` | string | no | pattern `\S` | The name of the dependent container. |

### AwsEcsTaskDefinitionContainerDefinitionsDetails

- Kind: structure
- A container definition that describes a container in the task.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Command` | list<string> | no |  | The command that is passed to the container. |
| `Cpu` | integer | no |  | The number of CPU units reserved for the container. |
| `DependsOn` | list<[AwsEcsTaskDefinitionContainerDefinitionsDependsOnDetails](shapes-3.md#awsecstaskdefinitioncontainerdefinitionsdependsondetails)> | no |  | The dependencies that are defined for container startup and shutdown. |
| `DisableNetworking` | boolean | no |  | Whether to disable networking within the container. |
| `DnsSearchDomains` | list<string> | no |  | A list of DNS search domains that are presented to the container. |
| `DnsServers` | list<string> | no |  | A list of DNS servers that are presented to the container. |
| `DockerLabels` | map<string, string> | no |  | A key-value map of labels to add to the container. |
| `DockerSecurityOptions` | list<string> | no |  | A list of strings to provide custom labels for SELinux and AppArmor multi-level security systems. |
| `EntryPoint` | list<string> | no |  | The entry point that is passed to the container. |
| `Environment` | list<[AwsEcsTaskDefinitionContainerDefinitionsEnvironmentDetails](shapes-3.md#awsecstaskdefinitioncontainerdefinitionsenvironmentdetails)> | no |  | The environment variables to pass to a container. |
| `EnvironmentFiles` | list<[AwsEcsTaskDefinitionContainerDefinitionsEnvironmentFilesDetails](shapes-3.md#awsecstaskdefinitioncontainerdefinitionsenvironmentfilesdetails)> | no |  | A list of files containing the environment variables to pass to a container. |
| `Essential` | boolean | no |  | Whether the container is essential. All tasks must have at least one essential container. |
| `ExtraHosts` | list<[AwsEcsTaskDefinitionContainerDefinitionsExtraHostsDetails](shapes-3.md#awsecstaskdefinitioncontainerdefinitionsextrahostsdetails)> | no |  | A list of hostnames and IP address mappings to append to the /etc/hosts file on the container. |
| `FirelensConfiguration` | [AwsEcsTaskDefinitionContainerDefinitionsFirelensConfigurationDetails](shapes-3.md#awsecstaskdefinitioncontainerdefinitionsfirelensconfigurationdetails) | no |  | The FireLens configuration for the container. Specifies and configures a log router for container logs. |
| `HealthCheck` | [AwsEcsTaskDefinitionContainerDefinitionsHealthCheckDetails](shapes-3.md#awsecstaskdefinitioncontainerdefinitionshealthcheckdetails) | no |  | The container health check command and associated configuration parameters for the container. |
| `Hostname` | string | no | pattern `\S` | The hostname to use for the container. |
| `Image` | string | no | pattern `\S` | The image used to start the container. |
| `Interactive` | boolean | no |  | If set to true, then containerized applications can be deployed that require `stdin` or a `tty` to be allocated. |
| `Links` | list<string> | no |  | A list of links for the container in the form `container_name:alias`. Allows containers to communicate with each other without the need for port mappings. |
| `LinuxParameters` | [AwsEcsTaskDefinitionContainerDefinitionsLinuxParametersDetails](shapes-3.md#awsecstaskdefinitioncontainerdefinitionslinuxparametersdetails) | no |  | Linux-specific modifications that are applied to the container, such as Linux kernel capabilities. |
| `LogConfiguration` | [AwsEcsTaskDefinitionContainerDefinitionsLogConfigurationDetails](shapes-3.md#awsecstaskdefinitioncontainerdefinitionslogconfigurationdetails) | no |  | The log configuration specification for the container. |
| `Memory` | integer | no |  | The amount (in MiB) of memory to present to the container. If the container attempts to exceed the memory specified here, the container is shut down. The total amount of memory reserved for all containers within a task must be lower than the task memory value, if one is specified. |
| `MemoryReservation` | integer | no |  | The soft limit (in MiB) of memory to reserve for the container. |
| `MountPoints` | list<[AwsEcsTaskDefinitionContainerDefinitionsMountPointsDetails](shapes-3.md#awsecstaskdefinitioncontainerdefinitionsmountpointsdetails)> | no |  | The mount points for the data volumes in the container. |
| `Name` | string | no | pattern `\S` | The name of the container. |
| `PortMappings` | list<[AwsEcsTaskDefinitionContainerDefinitionsPortMappingsDetails](shapes-3.md#awsecstaskdefinitioncontainerdefinitionsportmappingsdetails)> | no |  | The list of port mappings for the container. |
| `Privileged` | boolean | no |  | Whether the container is given elevated privileges on the host container instance. The elevated privileges are similar to the root user. |
| `PseudoTerminal` | boolean | no |  | Whether to allocate a TTY to the container. |
| `ReadonlyRootFilesystem` | boolean | no |  | Whether the container is given read-only access to its root file system. |
| `RepositoryCredentials` | [AwsEcsTaskDefinitionContainerDefinitionsRepositoryCredentialsDetails](shapes-3.md#awsecstaskdefinitioncontainerdefinitionsrepositorycredentialsdetails) | no |  | The private repository authentication credentials to use. |
| `ResourceRequirements` | list<[AwsEcsTaskDefinitionContainerDefinitionsResourceRequirementsDetails](shapes-3.md#awsecstaskdefinitioncontainerdefinitionsresourcerequirementsdetails)> | no |  | The type and amount of a resource to assign to a container. The only supported resource is a GPU. |
| `Secrets` | list<[AwsEcsTaskDefinitionContainerDefinitionsSecretsDetails](shapes-3.md#awsecstaskdefinitioncontainerdefinitionssecretsdetails)> | no |  | The secrets to pass to the container. |
| `StartTimeout` | integer | no |  | The number of seconds to wait before giving up on resolving dependencies for a container. |
| `StopTimeout` | integer | no |  | The number of seconds to wait before the container is stopped if it doesn't shut down normally on its own. |
| `SystemControls` | list<[AwsEcsTaskDefinitionContainerDefinitionsSystemControlsDetails](shapes-3.md#awsecstaskdefinitioncontainerdefinitionssystemcontrolsdetails)> | no |  | A list of namespaced kernel parameters to set in the container. |
| `Ulimits` | list<[AwsEcsTaskDefinitionContainerDefinitionsUlimitsDetails](shapes-3.md#awsecstaskdefinitioncontainerdefinitionsulimitsdetails)> | no |  | A list of ulimits to set in the container. |
| `User` | string | no | pattern `\S` | The user to use inside the container.<br>The value can use one of the following formats.<br>- `user`<br>- `user`:`group`<br>- `uid`<br>- `uid`:`gid`<br>- `user`:`gid`<br>- `uid`:`group` |
| `VolumesFrom` | list<[AwsEcsTaskDefinitionContainerDefinitionsVolumesFromDetails](shapes-3.md#awsecstaskdefinitioncontainerdefinitionsvolumesfromdetails)> | no |  | Data volumes to mount from another container. |
| `WorkingDirectory` | string | no | pattern `\S` | The working directory in which to run commands inside the container. |

### AwsEcsTaskDefinitionContainerDefinitionsEnvironmentDetails

- Kind: structure
- An environment variable to pass to the container.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | pattern `\S` | The name of the environment variable. |
| `Value` | string | no | pattern `\S` | The value of the environment variable. |

### AwsEcsTaskDefinitionContainerDefinitionsEnvironmentFilesDetails

- Kind: structure
- A file that contain environment variables to pass to a container.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no | pattern `\S` | The type of environment file. The valid value is `s3`. |
| `Value` | string | no | pattern `\S` | The ARN of the S3 object that contains the environment variable file. |

### AwsEcsTaskDefinitionContainerDefinitionsExtraHostsDetails

- Kind: structure
- A hostname and IP address mapping to append to the /etc/hosts file on the container.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Hostname` | string | no | pattern `\S` | The hostname to use in the /etc/hosts entry. |
| `IpAddress` | string | no | pattern `\S` | The IP address to use in the /etc/hosts entry. |

### AwsEcsTaskDefinitionContainerDefinitionsFirelensConfigurationDetails

- Kind: structure
- The FireLens configuration for the container. The configuration specifies and configures a log router for container logs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Options` | map<string, string> | no |  | The options to use to configure the log router.<br>The valid option keys are as follows:<br>- `enable-ecs-log-metadata`. The value can be `true` or `false`.<br>- `config-file-type`. The value can be `s3` or `file`.<br>- `config-file-value`. The value is either an S3 ARN or a file path. |
| `Type` | string | no | pattern `\S` | The log router to use. Valid values are `fluentbit` or `fluentd`. |

### AwsEcsTaskDefinitionContainerDefinitionsHealthCheckDetails

- Kind: structure
- The container health check command and associated configuration parameters for the container.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Command` | list<string> | no |  | The command that the container runs to determine whether it is healthy. |
| `Interval` | integer | no |  | The time period in seconds between each health check execution. The default value is 30 seconds. |
| `Retries` | integer | no |  | The number of times to retry a failed health check before the container is considered unhealthy. The default value is 3. |
| `StartPeriod` | integer | no |  | The optional grace period in seconds that allows containers time to bootstrap before failed health checks count towards the maximum number of retries. |
| `Timeout` | integer | no |  | The time period in seconds to wait for a health check to succeed before it is considered a failure. The default value is 5. |

### AwsEcsTaskDefinitionContainerDefinitionsLinuxParametersCapabilitiesDetails

- Kind: structure
- The Linux capabilities for the container that are added to or dropped from the default configuration provided by Docker.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Add` | list<string> | no |  | The Linux capabilities for the container that are added to the default configuration provided by Docker. Valid values are as follows:<br>Valid values: `"ALL"` \| `"AUDIT_CONTROL"` \|`"AUDIT_WRITE"` \| `"BLOCK_SUSPEND"` \| `"CHOWN"` \| `"DAC_OVERRIDE"` \| `"DAC_READ_SEARCH"` \| `"FOWNER"` \| `"FSETID"` \| `"IPC_LOCK"` \| `"IPC_OWNER"` \| `"KILL"` \| `"LEASE"` \| `"LINUX_IMMUTABLE"` \| `"MAC_ADMIN"` \|`"MAC_OVERRIDE"` \| `"MKNOD"` \| `"NET_ADMIN"` \| `"NET_BIND_SERVICE"` \| `"NET_BROADCAST"` \| `"NET_RAW"` \| `"SETFCAP"` \| `"SETGID"` \| `"SETPCAP"` \| `"SETUID"` \| `"SYS_ADMIN"` \| `"SYS_BOOT"` \| `"SYS_CHROOT"` \| `"SYS_MODULE"` \| `"SYS_NICE"` \| `"SYS_PACCT"` \| `"SYS_PTRACE"` \| `"SYS_RAWIO"` \| `"SYS_RESOURCE"` \| `"SYS_TIME"` \| `"SYS_TTY_CONFIG"` \| `"SYSLOG"` \| `"WAKE_ALARM"` |
| `Drop` | list<string> | no |  | The Linux capabilities for the container that are dropped from the default configuration provided by Docker.<br>Valid values: `"ALL"` \| `"AUDIT_CONTROL"` \|`"AUDIT_WRITE"` \| `"BLOCK_SUSPEND"` \| `"CHOWN"` \| `"DAC_OVERRIDE"` \| `"DAC_READ_SEARCH"` \| `"FOWNER"` \| `"FSETID"` \| `"IPC_LOCK"` \| `"IPC_OWNER"` \| `"KILL"` \| `"LEASE"` \| `"LINUX_IMMUTABLE"` \| `"MAC_ADMIN"` \|`"MAC_OVERRIDE"` \| `"MKNOD"` \| `"NET_ADMIN"` \| `"NET_BIND_SERVICE"` \| `"NET_BROADCAST"` \| `"NET_RAW"` \| `"SETFCAP"` \| `"SETGID"` \| `"SETPCAP"` \| `"SETUID"` \| `"SYS_ADMIN"` \| `"SYS_BOOT"` \| `"SYS_CHROOT"` \| `"SYS_MODULE"` \| `"SYS_NICE"` \| `"SYS_PACCT"` \| `"SYS_PTRACE"` \| `"SYS_RAWIO"` \| `"SYS_RESOURCE"` \| `"SYS_TIME"` \| `"SYS_TTY_CONFIG"` \| `"SYSLOG"` \| `"WAKE_ALARM"` |

### AwsEcsTaskDefinitionContainerDefinitionsLinuxParametersDetails

- Kind: structure
- >Linux-specific modifications that are applied to the container, such as Linux kernel capabilities.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Capabilities` | [AwsEcsTaskDefinitionContainerDefinitionsLinuxParametersCapabilitiesDetails](shapes-3.md#awsecstaskdefinitioncontainerdefinitionslinuxparameterscapabilitiesdetails) | no |  | The Linux capabilities for the container that are added to or dropped from the default configuration provided by Docker. |
| `Devices` | list<[AwsEcsTaskDefinitionContainerDefinitionsLinuxParametersDevicesDetails](shapes-3.md#awsecstaskdefinitioncontainerdefinitionslinuxparametersdevicesdetails)> | no |  | The host devices to expose to the container. |
| `InitProcessEnabled` | boolean | no |  | Whether to run an `init` process inside the container that forwards signals and reaps processes. |
| `MaxSwap` | integer | no |  | The total amount of swap memory (in MiB) that a container can use. |
| `SharedMemorySize` | integer | no |  | The value for the size (in MiB) of the /dev/shm volume. |
| `Swappiness` | integer | no |  | Configures the container's memory swappiness behavior. Determines how aggressively pages are swapped. The higher the value, the more aggressive the swappiness. The default is 60. |
| `Tmpfs` | list<[AwsEcsTaskDefinitionContainerDefinitionsLinuxParametersTmpfsDetails](shapes-3.md#awsecstaskdefinitioncontainerdefinitionslinuxparameterstmpfsdetails)> | no |  | The container path, mount options, and size (in MiB) of the tmpfs mount. |

### AwsEcsTaskDefinitionContainerDefinitionsLinuxParametersDevicesDetails

- Kind: structure
- A host device to expose to the container.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ContainerPath` | string | no | pattern `\S` | The path inside the container at which to expose the host device. |
| `HostPath` | string | no | pattern `\S` | The path for the device on the host container instance. |
| `Permissions` | list<string> | no |  | The explicit permissions to provide to the container for the device. By default, the container has permissions for read, write, and `mknod` for the device. |

### AwsEcsTaskDefinitionContainerDefinitionsLinuxParametersTmpfsDetails

- Kind: structure
- The container path, mount options, and size (in MiB) of a tmpfs mount.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ContainerPath` | string | no | pattern `\S` | The absolute file path where the tmpfs volume is to be mounted. |
| `MountOptions` | list<string> | no |  | The list of tmpfs volume mount options.<br>Valid values: `"defaults"` \| `"ro"` \| `"rw"` \| `"suid"` \| `"nosuid"` \| `"dev"` \| `"nodev"` \|`"exec"` \| `"noexec"` \| `"sync"` \| `"async"` \| `"dirsync"` \| `"remount"` \| `"mand"` \| `"nomand"` \| `"atime"` \| `"noatime"` \| `"diratime"` \| `"nodiratime"` \| `"bind"` \| `"rbind"` \| `"unbindable"` \| `"runbindable"` \| `"private"` \| `"rprivate"` \| `"shared"` \| `"rshared"` \| `"slave"` \| `"rslave"` \| `"relatime"` \| `"norelatime"` \| `"strictatime"` \| `"nostrictatime"` \|`"mode"` \| `"uid"` \| `"gid"` \| `"nr_inodes"` \|`"nr_blocks"` \| `"mpol"` |
| `Size` | integer | no |  | The maximum size (in MiB) of the tmpfs volume. |

### AwsEcsTaskDefinitionContainerDefinitionsLogConfigurationDetails

- Kind: structure
- The log configuration specification for the container.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LogDriver` | string | no | pattern `\S` | The log driver to use for the container.<br>Valid values on Fargate are as follows:<br>- `awsfirelens`<br>- `awslogs`<br>- `splunk`<br>Valid values on Amazon EC2 are as follows:<br>- `awsfirelens`<br>- `awslogs`<br>- `fluentd`<br>- `gelf`<br>- `journald`<br>- `json-file`<br>- `logentries`<br>- `splunk`<br>- `syslog` |
| `Options` | map<string, string> | no |  | The configuration options to send to the log driver. Requires version 1.19 of the Docker Remote API or greater on your container instance. |
| `SecretOptions` | list<[AwsEcsTaskDefinitionContainerDefinitionsLogConfigurationSecretOptionsDetails](shapes-3.md#awsecstaskdefinitioncontainerdefinitionslogconfigurationsecretoptionsdetails)> | no |  | The secrets to pass to the log configuration. |

### AwsEcsTaskDefinitionContainerDefinitionsLogConfigurationSecretOptionsDetails

- Kind: structure
- A secret to pass to the log configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | pattern `\S` | The name of the secret. |
| `ValueFrom` | string | no | pattern `\S` | The secret to expose to the container.<br>The value is either the full ARN of the Secrets Manager secret or the full ARN of the parameter in the Systems Manager Parameter Store. |

### AwsEcsTaskDefinitionContainerDefinitionsMountPointsDetails

- Kind: structure
- A mount point for the data volumes in the container.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ContainerPath` | string | no | pattern `\S` | The path on the container to mount the host volume at. |
| `ReadOnly` | boolean | no |  | Whether the container has read-only access to the volume. |
| `SourceVolume` | string | no | pattern `\S` | The name of the volume to mount. Must match the name of a volume listed in `VolumeDetails` for the task definition. |

### AwsEcsTaskDefinitionContainerDefinitionsPortMappingsDetails

- Kind: structure
- A port mapping for the container.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ContainerPort` | integer | no |  | The port number on the container that is bound to the user-specified or automatically assigned host port. |
| `HostPort` | integer | no |  | The port number on the container instance to reserve for the container. |
| `Protocol` | string | no | pattern `\S` | The protocol used for the port mapping. The default is `tcp`. |

### AwsEcsTaskDefinitionContainerDefinitionsRepositoryCredentialsDetails

- Kind: structure
- The private repository authentication credentials to use.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CredentialsParameter` | string | no | pattern `\S` | The ARN of the secret that contains the private repository credentials. |

### AwsEcsTaskDefinitionContainerDefinitionsResourceRequirementsDetails

- Kind: structure
- A resource to assign to a container.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no | pattern `\S` | The type of resource to assign to a container. Valid values are `GPU` or `InferenceAccelerator`. |
| `Value` | string | no | pattern `\S` | The value for the specified resource type.<br>For `GPU`, the value is the number of physical GPUs the Amazon ECS container agent reserves for the container.<br>For `InferenceAccelerator`, the value should match the `DeviceName` attribute of an entry in `InferenceAccelerators`. |

### AwsEcsTaskDefinitionContainerDefinitionsSecretsDetails

- Kind: structure
- A secret to pass to the container.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | pattern `\S` | The name of the secret. |
| `ValueFrom` | string | no | pattern `\S` | The secret to expose to the container. The value is either the full ARN of the Secrets Manager secret or the full ARN of the parameter in the Systems Manager Parameter Store. |

### AwsEcsTaskDefinitionContainerDefinitionsSystemControlsDetails

- Kind: structure
- A namespaced kernel parameter to set in the container.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Namespace` | string | no | pattern `\S` | The namespaced kernel parameter for which to set a value. |
| `Value` | string | no | pattern `\S` | The value of the parameter. |

### AwsEcsTaskDefinitionContainerDefinitionsUlimitsDetails

- Kind: structure
- A ulimit to set in the container.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HardLimit` | integer | no |  | The hard limit for the ulimit type. |
| `Name` | string | no | pattern `\S` | The type of the ulimit. Valid values are as follows:<br>- `core`<br>- `cpu`<br>- `data`<br>- `fsize`<br>- `locks`<br>- `memlock`<br>- `msgqueue`<br>- `nice`<br>- `nofile`<br>- `nproc`<br>- `rss`<br>- `rtprio`<br>- `rttime`<br>- `sigpending`<br>- `stack` |
| `SoftLimit` | integer | no |  | The soft limit for the ulimit type. |

### AwsEcsTaskDefinitionContainerDefinitionsVolumesFromDetails

- Kind: structure
- A data volume to mount from another container.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReadOnly` | boolean | no |  | Whether the container has read-only access to the volume. |
| `SourceContainer` | string | no | pattern `\S` | The name of another container within the same task definition from which to mount volumes. |

### AwsEcsTaskDefinitionDetails

- Kind: structure
- Details about a task definition. A task definition describes the container and volume definitions of an Amazon Elastic Container Service task.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ContainerDefinitions` | list<[AwsEcsTaskDefinitionContainerDefinitionsDetails](shapes-3.md#awsecstaskdefinitioncontainerdefinitionsdetails)> | no |  | The container definitions that describe the containers that make up the task. |
| `Cpu` | string | no | pattern `\S` | The number of CPU units used by the task.Valid values are as follows:<br>- `256 (.25 vCPU)`<br>- `512 (.5 vCPU)`<br>- `1024 (1 vCPU)`<br>- `2048 (2 vCPU)`<br>- `4096 (4 vCPU)` |
| `ExecutionRoleArn` | string | no | pattern `\S` | The ARN of the task execution role that grants the container agent permission to make API calls on behalf of the container user. |
| `Family` | string | no | pattern `\S` | The name of a family that this task definition is registered to. |
| `InferenceAccelerators` | list<[AwsEcsTaskDefinitionInferenceAcceleratorsDetails](shapes-3.md#awsecstaskdefinitioninferenceacceleratorsdetails)> | no |  | The Elastic Inference accelerators to use for the containers in the task. |
| `IpcMode` | string | no | pattern `\S` | The inter-process communication (IPC) resource namespace to use for the containers in the task. Valid values are as follows:<br>- `host`<br>- `none`<br>- `task` |
| `Memory` | string | no | pattern `\S` | The amount (in MiB) of memory used by the task.<br>For tasks that are hosted on Amazon EC2, you can provide a task-level memory value or a container-level memory value. For tasks that are hosted on Fargate, you must use one of the [specified values](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/task_definition_parameters.html#task_size) in the Amazon Elastic Container Service Developer Guide , which determines your range of supported values for the `Cpu` and `Memory` parameters. |
| `NetworkMode` | string | no | pattern `\S` | The Docker networking mode to use for the containers in the task. Valid values are as follows:<br>- `awsvpc`<br>- `bridge`<br>- `host`<br>- `none` |
| `PidMode` | string | no | pattern `\S` | The process namespace to use for the containers in the task. Valid values are `host` or `task`. |
| `PlacementConstraints` | list<[AwsEcsTaskDefinitionPlacementConstraintsDetails](shapes-3.md#awsecstaskdefinitionplacementconstraintsdetails)> | no |  | The placement constraint objects to use for tasks. |
| `ProxyConfiguration` | [AwsEcsTaskDefinitionProxyConfigurationDetails](shapes-3.md#awsecstaskdefinitionproxyconfigurationdetails) | no |  | The configuration details for the App Mesh proxy. |
| `RequiresCompatibilities` | list<string> | no |  | The task launch types that the task definition was validated against. |
| `TaskRoleArn` | string | no | pattern `\S` | The short name or ARN of the IAM role that grants containers in the task permission to call Amazon Web Services API operations on your behalf. |
| `Volumes` | list<[AwsEcsTaskDefinitionVolumesDetails](shapes-3.md#awsecstaskdefinitionvolumesdetails)> | no |  | The data volume definitions for the task. |
| `Status` | string | no | pattern `\S` | The status of the task definition. |

### AwsEcsTaskDefinitionInferenceAcceleratorsDetails

- Kind: structure
- An Elastic Inference accelerator to use for the containers in the task.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeviceName` | string | no | pattern `\S` | The Elastic Inference accelerator device name. |
| `DeviceType` | string | no | pattern `\S` | The Elastic Inference accelerator type to use. |

### AwsEcsTaskDefinitionPlacementConstraintsDetails

- Kind: structure
- A placement constraint object to use for tasks.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Expression` | string | no | pattern `\S` | A cluster query language expression to apply to the constraint. |
| `Type` | string | no | pattern `\S` | The type of constraint. |

### AwsEcsTaskDefinitionProxyConfigurationDetails

- Kind: structure
- The configuration details for the App Mesh proxy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ContainerName` | string | no | pattern `\S` | The name of the container that will serve as the App Mesh proxy. |
| `ProxyConfigurationProperties` | list<[AwsEcsTaskDefinitionProxyConfigurationProxyConfigurationPropertiesDetails](shapes-3.md#awsecstaskdefinitionproxyconfigurationproxyconfigurationpropertiesdetails)> | no |  | The set of network configuration parameters to provide to the Container Network Interface (CNI) plugin, specified as key-value pairs. |
| `Type` | string | no | pattern `\S` | The proxy type. |

### AwsEcsTaskDefinitionProxyConfigurationProxyConfigurationPropertiesDetails

- Kind: structure
- A network configuration parameter to provide to the Container Network Interface (CNI) plugin.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | pattern `\S` | The name of the property. |
| `Value` | string | no | pattern `\S` | The value of the property. |

### AwsEcsTaskDefinitionVolumesDetails

- Kind: structure
- A data volume to mount from another container.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DockerVolumeConfiguration` | [AwsEcsTaskDefinitionVolumesDockerVolumeConfigurationDetails](shapes-3.md#awsecstaskdefinitionvolumesdockervolumeconfigurationdetails) | no |  | Information about a Docker volume. |
| `EfsVolumeConfiguration` | [AwsEcsTaskDefinitionVolumesEfsVolumeConfigurationDetails](shapes-3.md#awsecstaskdefinitionvolumesefsvolumeconfigurationdetails) | no |  | Information about the Amazon Elastic File System file system that is used for task storage. |
| `Host` | [AwsEcsTaskDefinitionVolumesHostDetails](shapes-3.md#awsecstaskdefinitionvolumeshostdetails) | no |  | Information about a bind mount host volume. |
| `Name` | string | no | pattern `\S` | The name of the data volume. |

### AwsEcsTaskDefinitionVolumesDockerVolumeConfigurationDetails

- Kind: structure
- Information about a Docker volume.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Autoprovision` | boolean | no |  | Whether to create the Docker volume automatically if it does not already exist. |
| `Driver` | string | no | pattern `\S` | The Docker volume driver to use. |
| `DriverOpts` | map<string, string> | no |  | A map of Docker driver-specific options that are passed through. |
| `Labels` | map<string, string> | no |  | Custom metadata to add to the Docker volume. |
| `Scope` | string | no | pattern `\S` | The scope for the Docker volume that determines its lifecycle. Docker volumes that are scoped to a task are provisioned automatically when the task starts and destroyed when the task stops. Docker volumes that are shared persist after the task stops. Valid values are `shared` or `task`. |

### AwsEcsTaskDefinitionVolumesEfsVolumeConfigurationAuthorizationConfigDetails

- Kind: structure
- 

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccessPointId` | string | no | pattern `\S` | The Amazon EFS access point identifier to use. |
| `Iam` | string | no | pattern `\S` | Whether to use the Amazon ECS task IAM role defined in a task definition when mounting the Amazon EFS file system. |

### AwsEcsTaskDefinitionVolumesEfsVolumeConfigurationDetails

- Kind: structure
- Information about the Amazon Elastic File System file system that is used for task storage.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AuthorizationConfig` | [AwsEcsTaskDefinitionVolumesEfsVolumeConfigurationAuthorizationConfigDetails](shapes-3.md#awsecstaskdefinitionvolumesefsvolumeconfigurationauthorizationconfigdetails) | no |  | The authorization configuration details for the Amazon EFS file system. |
| `FilesystemId` | string | no | pattern `\S` | The Amazon EFS file system identifier to use. |
| `RootDirectory` | string | no | pattern `\S` | The directory within the Amazon EFS file system to mount as the root directory inside the host. |
| `TransitEncryption` | string | no | pattern `\S` | Whether to enable encryption for Amazon EFS data in transit between the Amazon ECS host and the Amazon EFS server. |
| `TransitEncryptionPort` | integer | no |  | The port to use when sending encrypted data between the Amazon ECS host and the Amazon EFS server. |

### AwsEcsTaskDefinitionVolumesHostDetails

- Kind: structure
- Information about a bind mount host volume.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourcePath` | string | no | pattern `\S` | The path on the host container instance that is presented to the container. |

### AwsEcsTaskVolumeDetails

- Kind: structure
- Provides information about a data volume that's used in a task definition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | pattern `\S` | The name of the volume. Up to 255 letters (uppercase and lowercase), numbers, underscores, and hyphens are allowed. This name is referenced in the `sourceVolume` parameter of container definition `mountPoints`. |
| `Host` | [AwsEcsTaskVolumeHostDetails](shapes-3.md#awsecstaskvolumehostdetails) | no |  | This parameter is specified when you use bind mount host volumes. The contents of the `host` parameter determine whether your bind mount host volume persists on the host container instance and where it's stored. |

### AwsEcsTaskVolumeHostDetails

- Kind: structure
- Provides details on a container instance bind mount host volume.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourcePath` | string | no | pattern `\S` | When the `host` parameter is used, specify a `sourcePath` to declare the path on the host container instance that's presented to the container. |

### AwsEfsAccessPointDetails

- Kind: structure
- Provides information about an Amazon EFS access point.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccessPointId` | string | no | pattern `\S` | The ID of the Amazon EFS access point. |
| `Arn` | string | no | pattern `\S` | The Amazon Resource Name (ARN) of the Amazon EFS access point. |
| `ClientToken` | string | no | pattern `\S` | The opaque string specified in the request to ensure idempotent creation. |
| `FileSystemId` | string | no | pattern `\S` | The ID of the Amazon EFS file system that the access point applies to. |
| `PosixUser` | [AwsEfsAccessPointPosixUserDetails](shapes-3.md#awsefsaccesspointposixuserdetails) | no |  | The full POSIX identity, including the user ID, group ID, and secondary group IDs on the access point, that is used for all file operations by NFS clients using the access point. |
| `RootDirectory` | [AwsEfsAccessPointRootDirectoryDetails](shapes-3.md#awsefsaccesspointrootdirectorydetails) | no |  | The directory on the Amazon EFS file system that the access point exposes as the root directory to NFS clients using the access point. |

### AwsEfsAccessPointPosixUserDetails

- Kind: structure
- Provides details for all file system operations using this Amazon EFS access point.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Gid` | string | no | pattern `\S` | The POSIX group ID used for all file system operations using this access point. |
| `SecondaryGids` | list<string> | no |  | Secondary POSIX group IDs used for all file system operations using this access point. |
| `Uid` | string | no | pattern `\S` | The POSIX user ID used for all file system operations using this access point. |

### AwsEfsAccessPointRootDirectoryCreationInfoDetails

- Kind: structure
- Provides information about the settings that Amazon EFS uses to create the root directory when a client connects to an access point.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OwnerGid` | string | no | pattern `\S` | Specifies the POSIX group ID to apply to the root directory. |
| `OwnerUid` | string | no | pattern `\S` | Specifies the POSIX user ID to apply to the root directory. |
| `Permissions` | string | no | pattern `\S` | Specifies the POSIX permissions to apply to the root directory, in the format of an octal number representing the file's mode bits. |

### AwsEfsAccessPointRootDirectoryDetails

- Kind: structure
- Provides information about the directory on the Amazon EFS file system that the access point exposes as the root directory to NFS clients using the access point.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreationInfo` | [AwsEfsAccessPointRootDirectoryCreationInfoDetails](shapes-3.md#awsefsaccesspointrootdirectorycreationinfodetails) | no |  | Specifies the POSIX IDs and permissions to apply to the access point's root directory. |
| `Path` | string | no | pattern `\S` | Specifies the path on the Amazon EFS file system to expose as the root directory to NFS clients using the access point to access the EFS file system. A path can have up to four subdirectories. If the specified path does not exist, you are required to provide `CreationInfo`. |

### AwsEksClusterDetails

- Kind: structure
- Provides details about an Amazon EKS cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | pattern `\S` | The ARN of the cluster. |
| `CertificateAuthorityData` | string | no | pattern `\S` | The certificate authority data for the cluster. |
| `ClusterStatus` | string | no | pattern `\S` | The status of the cluster. Valid values are as follows:<br>- `ACTIVE`<br>- `CREATING`<br>- `DELETING`<br>- `FAILED`<br>- `PENDING`<br>- `UPDATING` |
| `Endpoint` | string | no | pattern `\S` | The endpoint for the Amazon EKS API server. |
| `Name` | string | no | pattern `\S` | The name of the cluster. |
| `ResourcesVpcConfig` | [AwsEksClusterResourcesVpcConfigDetails](shapes-3.md#awseksclusterresourcesvpcconfigdetails) | no |  | The VPC configuration used by the cluster control plane. |
| `RoleArn` | string | no | pattern `\S` | The ARN of the IAM role that provides permissions for the Amazon EKS control plane to make calls to Amazon Web Services API operations on your behalf. |
| `Version` | string | no | pattern `\S` | The Amazon EKS server version for the cluster. |
| `Logging` | [AwsEksClusterLoggingDetails](shapes-3.md#awseksclusterloggingdetails) | no |  | The logging configuration for the cluster. |

### AwsEksClusterLoggingClusterLoggingDetails

- Kind: structure
- Details for a cluster logging configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no |  | Whether the logging types that are listed in `Types` are enabled. |
| `Types` | list<string> | no |  | A list of logging types. Valid values are as follows:<br>- `api`<br>- `audit`<br>- `authenticator`<br>- `controllerManager`<br>- `scheduler` |

### AwsEksClusterLoggingDetails

- Kind: structure
- The logging configuration for an Amazon EKS cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterLogging` | list<[AwsEksClusterLoggingClusterLoggingDetails](shapes-3.md#awseksclusterloggingclusterloggingdetails)> | no |  | Cluster logging configurations. |

### AwsEksClusterResourcesVpcConfigDetails

- Kind: structure
- Information about the VPC configuration used by the cluster control plane.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SecurityGroupIds` | list<string> | no |  | The security groups that are associated with the cross-account elastic network interfaces that are used to allow communication between your nodes and the Amazon EKS control plane. |
| `SubnetIds` | list<string> | no |  | The subnets that are associated with the cluster. |
| `EndpointPublicAccess` | boolean | no |  | Indicates whether the Amazon EKS public API server endpoint is turned on. If the Amazon EKS public API server endpoint is turned off, your cluster's Kubernetes API server can only receive requests that originate from within the cluster VPC. |

### AwsElasticBeanstalkEnvironmentDetails

- Kind: structure
- Contains details about an Elastic Beanstalk environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationName` | string | no | pattern `\S` | The name of the application that is associated with the environment. |
| `Cname` | string | no | pattern `\S` | The URL to the CNAME for this environment. |
| `DateCreated` | string | no | pattern `\S` | The creation date for this environment. |
| `DateUpdated` | string | no | pattern `\S` | The date when this environment was last modified. |
| `Description` | string | no | pattern `\S` | A description of the environment. |
| `EndpointUrl` | string | no | pattern `\S` | For load-balanced, autoscaling environments, the URL to the load balancer. For single-instance environments, the IP address of the instance. |
| `EnvironmentArn` | string | no | pattern `\S` | The ARN of the environment. |
| `EnvironmentId` | string | no | pattern `\S` | The identifier of the environment. |
| `EnvironmentLinks` | list<[AwsElasticBeanstalkEnvironmentEnvironmentLink](shapes-3.md#awselasticbeanstalkenvironmentenvironmentlink)> | no |  | Links to other environments in the same group. |
| `EnvironmentName` | string | no | pattern `\S` | The name of the environment. |
| `OptionSettings` | list<[AwsElasticBeanstalkEnvironmentOptionSetting](shapes-3.md#awselasticbeanstalkenvironmentoptionsetting)> | no |  | The configuration setting for the environment. |
| `PlatformArn` | string | no | pattern `\S` | The ARN of the platform version for the environment. |
| `SolutionStackName` | string | no | pattern `\S` | The name of the solution stack that is deployed with the environment. |
| `Status` | string | no | pattern `\S` | The current operational status of the environment. Valid values are as follows:<br>- `Aborting`<br>- `Launching`<br>- `LinkingFrom`<br>- `LinkingTo`<br>- `Ready`<br>- `Terminated`<br>- `Terminating`<br>- `Updating` |
| `Tier` | [AwsElasticBeanstalkEnvironmentTier](shapes-3.md#awselasticbeanstalkenvironmenttier) | no |  | The tier of the environment. |
| `VersionLabel` | string | no | pattern `\S` | The application version of the environment. |

### AwsElasticBeanstalkEnvironmentEnvironmentLink

- Kind: structure
- Contains information about a link to another environment that is in the same group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EnvironmentName` | string | no | pattern `\S` | The name of the linked environment. |
| `LinkName` | string | no | pattern `\S` | The name of the environment link. |

### AwsElasticBeanstalkEnvironmentOptionSetting

- Kind: structure
- A configuration option setting for the environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Namespace` | string | no | pattern `\S` | The type of resource that the configuration option is associated with. |
| `OptionName` | string | no | pattern `\S` | The name of the option. |
| `ResourceName` | string | no | pattern `\S` | The name of the resource. |
| `Value` | string | no | pattern `\S` | The value of the configuration setting. |

### AwsElasticBeanstalkEnvironmentTier

- Kind: structure
- Contains information about the tier of the environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | pattern `\S` | The name of the environment tier. Valid values are `WebServer` or `Worker`. |
| `Type` | string | no | pattern `\S` | The type of environment tier. Valid values are `Standard` or `SQS/HTTP`. |
| `Version` | string | no | pattern `\S` | The version of the environment tier. |

### AwsElasticsearchDomainDetails

- Kind: structure
- Information about an Elasticsearch domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccessPolicies` | string | no | pattern `\S` | IAM policy document specifying the access policies for the new Elasticsearch domain. |
| `DomainEndpointOptions` | [AwsElasticsearchDomainDomainEndpointOptions](shapes-3.md#awselasticsearchdomaindomainendpointoptions) | no |  | Additional options for the domain endpoint. |
| `DomainId` | string | no | pattern `\S` | Unique identifier for an Elasticsearch domain. |
| `DomainName` | string | no | pattern `\S` | Name of an Elasticsearch domain.<br>Domain names are unique across all domains owned by the same account within an Amazon Web Services Region.<br>Domain names must start with a lowercase letter and must be between 3 and 28 characters.<br>Valid characters are a-z (lowercase only), 0-9, and – (hyphen). |
| `Endpoint` | string | no | pattern `\S` | Domain-specific endpoint used to submit index, search, and data upload requests to an Elasticsearch domain.<br>The endpoint is a service URL. |
| `Endpoints` | map<string, string> | no |  | The key-value pair that exists if the Elasticsearch domain uses VPC endpoints. |
| `ElasticsearchVersion` | string | no | pattern `\S` | OpenSearch version. |
| `ElasticsearchClusterConfig` | [AwsElasticsearchDomainElasticsearchClusterConfigDetails](shapes-3.md#awselasticsearchdomainelasticsearchclusterconfigdetails) | no |  | Information about an OpenSearch cluster configuration. |
| `EncryptionAtRestOptions` | [AwsElasticsearchDomainEncryptionAtRestOptions](shapes-3.md#awselasticsearchdomainencryptionatrestoptions) | no |  | Details about the configuration for encryption at rest. |
| `LogPublishingOptions` | [AwsElasticsearchDomainLogPublishingOptions](shapes-3.md#awselasticsearchdomainlogpublishingoptions) | no |  | Configures the CloudWatch Logs to publish for the Elasticsearch domain. |
| `NodeToNodeEncryptionOptions` | [AwsElasticsearchDomainNodeToNodeEncryptionOptions](shapes-3.md#awselasticsearchdomainnodetonodeencryptionoptions) | no |  | Details about the configuration for node-to-node encryption. |
| `ServiceSoftwareOptions` | [AwsElasticsearchDomainServiceSoftwareOptions](shapes-3.md#awselasticsearchdomainservicesoftwareoptions) | no |  | Information about the status of a domain relative to the latest service software. |
| `VPCOptions` | [AwsElasticsearchDomainVPCOptions](shapes-3.md#awselasticsearchdomainvpcoptions) | no |  | Information that OpenSearch derives based on `VPCOptions` for the domain. |

### AwsElasticsearchDomainDomainEndpointOptions

- Kind: structure
- Additional options for the domain endpoint, such as whether to require HTTPS for all traffic.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EnforceHTTPS` | boolean | no |  | Whether to require that all traffic to the domain arrive over HTTPS. |
| `TLSSecurityPolicy` | string | no | pattern `\S` | The TLS security policy to apply to the HTTPS endpoint of the OpenSearch domain.<br>Valid values:<br>- `Policy-Min-TLS-1-0-2019-07`, which supports TLSv1.0 and higher<br>- `Policy-Min-TLS-1-2-2019-07`, which only supports TLSv1.2 |

### AwsElasticsearchDomainElasticsearchClusterConfigDetails

- Kind: structure
- details about the configuration of an OpenSearch cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DedicatedMasterCount` | integer | no |  | The number of instances to use for the master node. If this attribute is specified, then `DedicatedMasterEnabled` must be `true`. |
| `DedicatedMasterEnabled` | boolean | no |  | Whether to use a dedicated master node for the Elasticsearch domain. A dedicated master node performs cluster management tasks, but doesn't hold data or respond to data upload requests. |
| `DedicatedMasterType` | string | no | pattern `\S` | The hardware configuration of the computer that hosts the dedicated master node. A sample value is `m3.medium.elasticsearch`. If this attribute is specified, then `DedicatedMasterEnabled` must be `true`.<br>For a list of valid values, see [Supported instance types in Amazon OpenSearch Service](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/supported-instance-types.html) in the Amazon OpenSearch Service Developer Guide. |
| `InstanceCount` | integer | no |  | The number of data nodes to use in the Elasticsearch domain. |
| `InstanceType` | string | no | pattern `\S` | The instance type for your data nodes. For example, `m3.medium.elasticsearch`.<br>For a list of valid values, see [Supported instance types in Amazon OpenSearch Service](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/supported-instance-types.html) in the Amazon OpenSearch Service Developer Guide. |
| `ZoneAwarenessConfig` | [AwsElasticsearchDomainElasticsearchClusterConfigZoneAwarenessConfigDetails](shapes-3.md#awselasticsearchdomainelasticsearchclusterconfigzoneawarenessconfigdetails) | no |  | Configuration options for zone awareness. Provided if `ZoneAwarenessEnabled` is `true`. |
| `ZoneAwarenessEnabled` | boolean | no |  | Whether to enable zone awareness for the Elasticsearch domain. When zone awareness is enabled, OpenSearch allocates the cluster's nodes and replica index shards across Availability Zones in the same Region. This prevents data loss and minimizes downtime if a node or data center fails. |

### AwsElasticsearchDomainElasticsearchClusterConfigZoneAwarenessConfigDetails

- Kind: structure
- Configuration options for zone awareness.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AvailabilityZoneCount` | integer | no |  | he number of Availability Zones that the domain uses. Valid values are 2 and 3. The default is 2. |

### AwsElasticsearchDomainEncryptionAtRestOptions

- Kind: structure
- Details about the configuration for encryption at rest.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no |  | Whether encryption at rest is enabled. |
| `KmsKeyId` | string | no | pattern `\S` | The KMS key ID. Takes the form `1a2a3a4-1a2a-3a4a-5a6a-1a2a3a4a5a6a`. |

### AwsElasticsearchDomainLogPublishingOptions

- Kind: structure
- configures the CloudWatch Logs to publish for the Elasticsearch domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IndexSlowLogs` | [AwsElasticsearchDomainLogPublishingOptionsLogConfig](shapes-3.md#awselasticsearchdomainlogpublishingoptionslogconfig) | no |  | Configures the OpenSearch index logs publishing. |
| `SearchSlowLogs` | [AwsElasticsearchDomainLogPublishingOptionsLogConfig](shapes-3.md#awselasticsearchdomainlogpublishingoptionslogconfig) | no |  | Configures the OpenSearch search slow log publishing. |
| `AuditLogs` | [AwsElasticsearchDomainLogPublishingOptionsLogConfig](shapes-3.md#awselasticsearchdomainlogpublishingoptionslogconfig) | no |  |  |

### AwsElasticsearchDomainLogPublishingOptionsLogConfig

- Kind: structure
- The log configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CloudWatchLogsLogGroupArn` | string | no | pattern `\S` | The ARN of the CloudWatch Logs group to publish the logs to. |
| `Enabled` | boolean | no |  | Whether the log publishing is enabled. |

### AwsElasticsearchDomainNodeToNodeEncryptionOptions

- Kind: structure
- Details about the configuration for node-to-node encryption.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no |  | Whether node-to-node encryption is enabled. |

### AwsElasticsearchDomainServiceSoftwareOptions

- Kind: structure
- Information about the state of the domain relative to the latest service software.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutomatedUpdateDate` | string | no | pattern `\S` | The epoch time when the deployment window closes for required updates. After this time, Amazon OpenSearch Service schedules the software upgrade automatically. |
| `Cancellable` | boolean | no |  | Whether a request to update the domain can be canceled. |
| `CurrentVersion` | string | no | pattern `\S` | The version of the service software that is currently installed on the domain. |
| `Description` | string | no | pattern `\S` | A more detailed description of the service software status. |
| `NewVersion` | string | no | pattern `\S` | The most recent version of the service software. |
| `UpdateAvailable` | boolean | no |  | Whether a service software update is available for the domain. |
| `UpdateStatus` | string | no | pattern `\S` | The status of the service software update. Valid values are as follows:<br>- `COMPLETED`<br>- `ELIGIBLE`<br>- `IN_PROGRESS`<br>- `NOT_ELIGIBLE`<br>- `PENDING_UPDATE` |

### AwsElasticsearchDomainVPCOptions

- Kind: structure
- Information that OpenSearch derives based on `VPCOptions` for the domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AvailabilityZones` | list<string> | no |  | The list of Availability Zones associated with the VPC subnets. |
| `SecurityGroupIds` | list<string> | no |  | The list of security group IDs associated with the VPC endpoints for the domain. |
| `SubnetIds` | list<string> | no |  | A list of subnet IDs associated with the VPC endpoints for the domain. |
| `VPCId` | string | no | pattern `\S` | ID for the VPC. |

### AwsElbAppCookieStickinessPolicy

- Kind: structure
- Contains information about a stickiness policy that was created using `CreateAppCookieStickinessPolicy`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CookieName` | string | no | pattern `\S` | The name of the application cookie used for stickiness. |
| `PolicyName` | string | no | pattern `\S` | The mnemonic name for the policy being created. The name must be unique within the set of policies for the load balancer. |

### AwsElbLbCookieStickinessPolicy

- Kind: structure
- Contains information about a stickiness policy that was created using `CreateLBCookieStickinessPolicy`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CookieExpirationPeriod` | long | no |  | The amount of time, in seconds, after which the cookie is considered stale. If an expiration period is not specified, the stickiness session lasts for the duration of the browser session. |
| `PolicyName` | string | no | pattern `\S` | The name of the policy. The name must be unique within the set of policies for the load balancer. |

### AwsElbLoadBalancerAccessLog

- Kind: structure
- Contains information about the access log configuration for the load balancer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EmitInterval` | integer | no |  | The interval in minutes for publishing the access logs.<br>You can publish access logs either every 5 minutes or every 60 minutes. |
| `Enabled` | boolean | no |  | Indicates whether access logs are enabled for the load balancer. |
| `S3BucketName` | string | no | pattern `\S` | The name of the S3 bucket where the access logs are stored. |
| `S3BucketPrefix` | string | no | pattern `\S` | The logical hierarchy that was created for the S3 bucket.<br>If a prefix is not provided, the log is placed at the root level of the bucket. |

### AwsElbLoadBalancerAdditionalAttribute

- Kind: structure
- Provides information about additional attributes for the load balancer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no | pattern `\S` | The name of the attribute. |
| `Value` | string | no | pattern `\S` | The value of the attribute. |

### AwsElbLoadBalancerAttributes

- Kind: structure
- Contains attributes for the load balancer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccessLog` | [AwsElbLoadBalancerAccessLog](shapes-3.md#awselbloadbalanceraccesslog) | no |  | Information about the access log configuration for the load balancer.<br>If the access log is enabled, the load balancer captures detailed information about all requests. It delivers the information to a specified S3 bucket. |
| `ConnectionDraining` | [AwsElbLoadBalancerConnectionDraining](shapes-3.md#awselbloadbalancerconnectiondraining) | no |  | Information about the connection draining configuration for the load balancer.<br>If connection draining is enabled, the load balancer allows existing requests to complete before it shifts traffic away from a deregistered or unhealthy instance. |
| `ConnectionSettings` | [AwsElbLoadBalancerConnectionSettings](shapes-3.md#awselbloadbalancerconnectionsettings) | no |  | Connection settings for the load balancer.<br>If an idle timeout is configured, the load balancer allows connections to remain idle for the specified duration. When a connection is idle, no data is sent over the connection. |
| `CrossZoneLoadBalancing` | [AwsElbLoadBalancerCrossZoneLoadBalancing](shapes-3.md#awselbloadbalancercrosszoneloadbalancing) | no |  | Cross-zone load balancing settings for the load balancer.<br>If cross-zone load balancing is enabled, the load balancer routes the request traffic evenly across all instances regardless of the Availability Zones. |
| `AdditionalAttributes` | list<[AwsElbLoadBalancerAdditionalAttribute](shapes-3.md#awselbloadbalanceradditionalattribute)> | no |  | Any additional attributes for a load balancer. |

### AwsElbLoadBalancerBackendServerDescription

- Kind: structure
- Provides information about the configuration of an EC2 instance for the load balancer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstancePort` | integer | no |  | The port on which the EC2 instance is listening. |
| `PolicyNames` | list<string> | no |  | The names of the policies that are enabled for the EC2 instance. |

### AwsElbLoadBalancerConnectionDraining

- Kind: structure
- Contains information about the connection draining configuration for the load balancer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no |  | Indicates whether connection draining is enabled for the load balancer. |
| `Timeout` | integer | no |  | The maximum time, in seconds, to keep the existing connections open before deregistering the instances. |

### AwsElbLoadBalancerConnectionSettings

- Kind: structure
- Contains connection settings for the load balancer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IdleTimeout` | integer | no |  | The time, in seconds, that the connection can be idle (no data is sent over the connection) before it is closed by the load balancer. |

### AwsElbLoadBalancerCrossZoneLoadBalancing

- Kind: structure
- Contains cross-zone load balancing settings for the load balancer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no |  | Indicates whether cross-zone load balancing is enabled for the load balancer. |

### AwsElbLoadBalancerDetails

- Kind: structure
- Contains details about a Classic Load Balancer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AvailabilityZones` | list<string> | no |  | The list of Availability Zones for the load balancer. |
| `BackendServerDescriptions` | list<[AwsElbLoadBalancerBackendServerDescription](shapes-3.md#awselbloadbalancerbackendserverdescription)> | no |  | Information about the configuration of the EC2 instances. |
| `CanonicalHostedZoneName` | string | no | pattern `\S` | The name of the Amazon Route 53 hosted zone for the load balancer. |
| `CanonicalHostedZoneNameID` | string | no | pattern `\S` | The ID of the Amazon Route 53 hosted zone for the load balancer. |
| `CreatedTime` | string | no | pattern `\S` | Indicates when the load balancer was created.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `DnsName` | string | no | pattern `\S` | The DNS name of the load balancer. |
| `HealthCheck` | [AwsElbLoadBalancerHealthCheck](shapes-3.md#awselbloadbalancerhealthcheck) | no |  | Information about the health checks that are conducted on the load balancer. |
| `Instances` | list<[AwsElbLoadBalancerInstance](shapes-3.md#awselbloadbalancerinstance)> | no |  | List of EC2 instances for the load balancer. |
| `ListenerDescriptions` | list<[AwsElbLoadBalancerListenerDescription](shapes-3.md#awselbloadbalancerlistenerdescription)> | no |  | The policies that are enabled for the load balancer listeners. |
| `LoadBalancerAttributes` | [AwsElbLoadBalancerAttributes](shapes-3.md#awselbloadbalancerattributes) | no |  | The attributes for a load balancer. |
| `LoadBalancerName` | string | no | pattern `\S` | The name of the load balancer. |
| `Policies` | [AwsElbLoadBalancerPolicies](shapes-3.md#awselbloadbalancerpolicies) | no |  | The policies for a load balancer. |
| `Scheme` | string | no | pattern `\S` | The type of load balancer. Only provided if the load balancer is in a VPC.<br>If `Scheme` is `internet-facing`, the load balancer has a public DNS name that resolves to a public IP address.<br>If `Scheme` is `internal`, the load balancer has a public DNS name that resolves to a private IP address. |
| `SecurityGroups` | list<string> | no |  | The security groups for the load balancer. Only provided if the load balancer is in a VPC. |
| `SourceSecurityGroup` | [AwsElbLoadBalancerSourceSecurityGroup](shapes-3.md#awselbloadbalancersourcesecuritygroup) | no |  | Information about the security group for the load balancer. This is the security group that is used for inbound rules. |
| `Subnets` | list<string> | no |  | The list of subnet identifiers for the load balancer. |
| `VpcId` | string | no | pattern `\S` | The identifier of the VPC for the load balancer. |

### AwsElbLoadBalancerHealthCheck

- Kind: structure
- Contains information about the health checks that are conducted on the load balancer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HealthyThreshold` | integer | no |  | The number of consecutive health check successes required before the instance is moved to the Healthy state. |
| `Interval` | integer | no |  | The approximate interval, in seconds, between health checks of an individual instance. |
| `Target` | string | no | pattern `\S` | The instance that is being checked. The target specifies the protocol and port. The available protocols are TCP, SSL, HTTP, and HTTPS. The range of valid ports is 1 through 65535.<br>For the HTTP and HTTPS protocols, the target also specifies the ping path.<br>For the TCP protocol, the target is specified as `TCP: <port>`.<br>For the SSL protocol, the target is specified as `SSL.<port>`.<br>For the HTTP and HTTPS protocols, the target is specified as `<protocol>:<port>/<path to ping>`. |
| `Timeout` | integer | no |  | The amount of time, in seconds, during which no response means a failed health check. |
| `UnhealthyThreshold` | integer | no |  | The number of consecutive health check failures that must occur before the instance is moved to the Unhealthy state. |

### AwsElbLoadBalancerInstance

- Kind: structure
- Provides information about an EC2 instance for a load balancer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceId` | string | no | pattern `\S` | The instance identifier. |

### AwsElbLoadBalancerListener

- Kind: structure
- Information about a load balancer listener.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstancePort` | integer | no |  | The port on which the instance is listening. |
| `InstanceProtocol` | string | no | pattern `\S` | The protocol to use to route traffic to instances.<br>Valid values: `HTTP` \| `HTTPS` \| `TCP` \| `SSL` |
| `LoadBalancerPort` | integer | no |  | The port on which the load balancer is listening.<br>On EC2-VPC, you can specify any port from the range 1-65535.<br>On EC2-Classic, you can specify any port from the following list: 25, 80, 443, 465, 587, 1024-65535. |
| `Protocol` | string | no | pattern `\S` | The load balancer transport protocol to use for routing.<br>Valid values: `HTTP` \| `HTTPS` \| `TCP` \| `SSL` |
| `SslCertificateId` | string | no | pattern `\S` | The ARN of the server certificate. |

### AwsElbLoadBalancerListenerDescription

- Kind: structure
- Lists the policies that are enabled for a load balancer listener.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Listener` | [AwsElbLoadBalancerListener](shapes-3.md#awselbloadbalancerlistener) | no |  | Information about the listener. |
| `PolicyNames` | list<string> | no |  | The policies enabled for the listener. |

### AwsElbLoadBalancerPolicies

- Kind: structure
- Contains information about the policies for a load balancer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AppCookieStickinessPolicies` | list<[AwsElbAppCookieStickinessPolicy](shapes-3.md#awselbappcookiestickinesspolicy)> | no |  | The stickiness policies that are created using `CreateAppCookieStickinessPolicy`. |
| `LbCookieStickinessPolicies` | list<[AwsElbLbCookieStickinessPolicy](shapes-3.md#awselblbcookiestickinesspolicy)> | no |  | The stickiness policies that are created using `CreateLBCookieStickinessPolicy`. |
| `OtherPolicies` | list<string> | no |  | The policies other than the stickiness policies. |

### AwsElbLoadBalancerSourceSecurityGroup

- Kind: structure
- Contains information about the security group for the load balancer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GroupName` | string | no | pattern `\S` | The name of the security group. |
| `OwnerAlias` | string | no | pattern `\S` | The owner of the security group. |

### AwsElbv2LoadBalancerAttribute

- Kind: structure
- A load balancer attribute.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no | pattern `\S` | The name of the load balancer attribute. |
| `Value` | string | no | pattern `\S` | The value of the load balancer attribute. |

### AwsEventSchemasRegistryDetails

- Kind: structure
- A schema defines the structure of events that are sent to Amazon EventBridge. Schema registries are containers for schemas. They collect and organize schemas so that your schemas are in logical groups.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | no | pattern `\S` | A description of the registry to be created. |
| `RegistryArn` | string | no | pattern `\S` | The Amazon Resource Name (ARN) of the registry. |
| `RegistryName` | string | no | pattern `\S` | The name of the schema registry. |

### AwsEventsEndpointDetails

- Kind: structure
- Provides details about an Amazon EventBridge global endpoint. The endpoint can improve your application’s availability by making it Regional-fault tolerant.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | pattern `\S` | The Amazon Resource Name (ARN) of the endpoint. |
| `Description` | string | no | pattern `\S` | A description of the endpoint. |
| `EndpointId` | string | no | pattern `\S` | The URL subdomain of the endpoint. For example, if `EndpointUrl` is `https://abcde.veo.endpoints.event.amazonaws.com`, then the `EndpointId` is `abcde.veo`. |
| `EndpointUrl` | string | no | pattern `\S` | The URL of the endpoint. |
| `EventBuses` | list<[AwsEventsEndpointEventBusesDetails](shapes-3.md#awseventsendpointeventbusesdetails)> | no |  | The event buses being used by the endpoint. |
| `Name` | string | no | pattern `\S` | The name of the endpoint. |
| `ReplicationConfig` | [AwsEventsEndpointReplicationConfigDetails](shapes-3.md#awseventsendpointreplicationconfigdetails) | no |  | Whether event replication was enabled or disabled for this endpoint. The default state is `ENABLED`, which means you must supply a `RoleArn`. If you don't have a `RoleArn` or you don't want event replication enabled, set the state to `DISABLED`. |
| `RoleArn` | string | no | pattern `\S` | The ARN of the role used by event replication for the endpoint. |
| `RoutingConfig` | [AwsEventsEndpointRoutingConfigDetails](shapes-3.md#awseventsendpointroutingconfigdetails) | no |  | The routing configuration of the endpoint. |
| `State` | string | no | pattern `\S` | The current state of the endpoint. |
| `StateReason` | string | no | pattern `\S` | The reason the endpoint is in its current state. |

### AwsEventsEndpointEventBusesDetails

- Kind: structure
- Provides details about the Amazon EventBridge event buses that the endpoint is associated with.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EventBusArn` | string | no | pattern `\S` | The Amazon Resource Name (ARN) of the event bus that the endpoint is associated with. |

### AwsEventsEndpointReplicationConfigDetails

- Kind: structure
- Indicates whether replication is enabled or disabled for the endpoint. If enabled, the endpoint can replicate all events to a secondary Amazon Web Services Region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `State` | string | no | pattern `\S` | The state of event replication. |

### AwsEventsEndpointRoutingConfigDetails

- Kind: structure
- Provides details about the routing configuration of the endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FailoverConfig` | [AwsEventsEndpointRoutingConfigFailoverConfigDetails](shapes-3.md#awseventsendpointroutingconfigfailoverconfigdetails) | no |  | The failover configuration for an endpoint. This includes what triggers failover and what happens when it's triggered. |

### AwsEventsEndpointRoutingConfigFailoverConfigDetails

- Kind: structure
- The failover configuration for an endpoint. This includes what triggers failover and what happens when it's triggered.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Primary` | [AwsEventsEndpointRoutingConfigFailoverConfigPrimaryDetails](shapes-3.md#awseventsendpointroutingconfigfailoverconfigprimarydetails) | no |  | The main Region of the endpoint. |
| `Secondary` | [AwsEventsEndpointRoutingConfigFailoverConfigSecondaryDetails](shapes-3.md#awseventsendpointroutingconfigfailoverconfigsecondarydetails) | no |  | The Region that events are routed to when failover is triggered or event replication is enabled. |

### AwsEventsEndpointRoutingConfigFailoverConfigPrimaryDetails

- Kind: structure
- Provides details about the primary Amazon Web Services Region of the endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HealthCheck` | string | no | pattern `\S` | The Amazon Resource Name (ARN) of the health check used by the endpoint to determine whether failover is triggered. |

### AwsEventsEndpointRoutingConfigFailoverConfigSecondaryDetails

- Kind: structure
- The Amazon Web Services Region that events are routed to when failover is triggered or event replication is enabled.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Route` | string | no | pattern `\S` | Defines the secondary Region. |

### AwsEventsEventbusDetails

- Kind: structure
- Provides details about Amazon EventBridge event bus. An event bus is a router that receives events and delivers them to zero or more destinations, or targets. This can be a custom event bus which you can use to receive events from your custom applications and services, or it can be a partner event bus which can be matched to a partner event source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | pattern `\S` | The Amazon Resource Name (ARN) of the account permitted to write events to the current account. |
| `Name` | string | no | pattern `\S` | The name of the event bus. |
| `Policy` | string | no | pattern `\S` | The policy that enables the external account to send events to your account. |

### AwsGuardDutyDetectorDataSourcesCloudTrailDetails

- Kind: structure
- An object that contains information on the status of CloudTrail as a data source for the detector.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | string | no | pattern `\S` | Specifies whether CloudTrail is activated as a data source for the detector. |

### AwsGuardDutyDetectorDataSourcesDetails

- Kind: structure
- Describes which data sources are activated for the detector.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CloudTrail` | [AwsGuardDutyDetectorDataSourcesCloudTrailDetails](shapes-3.md#awsguarddutydetectordatasourcescloudtraildetails) | no |  | An object that contains information on the status of CloudTrail as a data source for the detector. |
| `DnsLogs` | [AwsGuardDutyDetectorDataSourcesDnsLogsDetails](shapes-3.md#awsguarddutydetectordatasourcesdnslogsdetails) | no |  | An object that contains information on the status of DNS logs as a data source for the detector. |
| `FlowLogs` | [AwsGuardDutyDetectorDataSourcesFlowLogsDetails](shapes-3.md#awsguarddutydetectordatasourcesflowlogsdetails) | no |  | An object that contains information on the status of VPC Flow Logs as a data source for the detector. |
| `Kubernetes` | [AwsGuardDutyDetectorDataSourcesKubernetesDetails](shapes-3.md#awsguarddutydetectordatasourceskubernetesdetails) | no |  | An object that contains information on the status of Kubernetes data sources for the detector. |
| `MalwareProtection` | [AwsGuardDutyDetectorDataSourcesMalwareProtectionDetails](shapes-3.md#awsguarddutydetectordatasourcesmalwareprotectiondetails) | no |  | An object that contains information on the status of Malware Protection as a data source for the detector. |
| `S3Logs` | [AwsGuardDutyDetectorDataSourcesS3LogsDetails](shapes-3.md#awsguarddutydetectordatasourcess3logsdetails) | no |  | An object that contains information on the status of S3 Data event logs as a data source for the detector. |

### AwsGuardDutyDetectorDataSourcesDnsLogsDetails

- Kind: structure
- An object that contains information on the status of DNS logs as a data source for the detector.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | string | no | pattern `\S` | Describes whether DNS logs is enabled as a data source for the detector. |

### AwsGuardDutyDetectorDataSourcesFlowLogsDetails

- Kind: structure
- An object that contains information on the status of VPC Flow Logs as a data source for the detector.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | string | no | pattern `\S` | Describes whether VPC Flow Logs are activated as a data source for the detector. |

### AwsGuardDutyDetectorDataSourcesKubernetesAuditLogsDetails

- Kind: structure
- An object that contains information on the status of Kubernetes audit logs as a data source for the detector.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | string | no | pattern `\S` | Describes whether Kubernetes audit logs are activated as a data source for the detector. |

### AwsGuardDutyDetectorDataSourcesKubernetesDetails

- Kind: structure
- An object that contains information on the status of Kubernetes data sources for the detector.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AuditLogs` | [AwsGuardDutyDetectorDataSourcesKubernetesAuditLogsDetails](shapes-3.md#awsguarddutydetectordatasourceskubernetesauditlogsdetails) | no |  | Describes whether Kubernetes audit logs are activated as a data source for the detector. |

### AwsGuardDutyDetectorDataSourcesMalwareProtectionDetails

- Kind: structure
- An object that contains information on the status of Malware Protection as a data source for the detector.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ScanEc2InstanceWithFindings` | [AwsGuardDutyDetectorDataSourcesMalwareProtectionScanEc2InstanceWithFindingsDetails](shapes-3.md#awsguarddutydetectordatasourcesmalwareprotectionscanec2instancewithfindingsdetails) | no |  | Describes the configuration of Malware Protection for EC2 instances with findings. |
| `ServiceRole` | string | no | pattern `\S` | The GuardDuty Malware Protection service role. |

### AwsGuardDutyDetectorDataSourcesMalwareProtectionScanEc2InstanceWithFindingsDetails

- Kind: structure
- Describes the configuration of Malware Protection for EC2 instances with findings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EbsVolumes` | [AwsGuardDutyDetectorDataSourcesMalwareProtectionScanEc2InstanceWithFindingsEbsVolumesDetails](shapes-3.md#awsguarddutydetectordatasourcesmalwareprotectionscanec2instancewithfindingsebsvolumesdetails) | no |  | Describes the configuration of scanning EBS volumes (Malware Protection) as a data source. |

### AwsGuardDutyDetectorDataSourcesMalwareProtectionScanEc2InstanceWithFindingsEbsVolumesDetails

- Kind: structure
- Describes the configuration of scanning EBS volumes (Malware Protection) as a data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Reason` | string | no | pattern `\S` | Specifies the reason why scanning EBS volumes (Malware Protection) isn’t activated as a data source. |
| `Status` | string | no | pattern `\S` | Describes whether scanning EBS volumes is activated as a data source for the detector. |

### AwsGuardDutyDetectorDataSourcesS3LogsDetails

- Kind: structure
- An object that contains information on the status of S3 data event logs as a data source for the detector.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | string | no | pattern `\S` | A value that describes whether S3 data event logs are automatically enabled for new members of an organization. |

### AwsGuardDutyDetectorDetails

- Kind: structure
- Provides details about an Amazon GuardDuty detector. A detector is an object that represents the GuardDuty service. A detector is required for GuardDuty to become operational.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataSources` | [AwsGuardDutyDetectorDataSourcesDetails](shapes-3.md#awsguarddutydetectordatasourcesdetails) | no |  | Describes which data sources are activated for the detector. |
| `Features` | list<[AwsGuardDutyDetectorFeaturesDetails](shapes-3.md#awsguarddutydetectorfeaturesdetails)> | no |  | Describes which features are activated for the detector. |
| `FindingPublishingFrequency` | string | no | pattern `\S` | The publishing frequency of the finding. |
| `ServiceRole` | string | no | pattern `\S` | The GuardDuty service role. |
| `Status` | string | no | pattern `\S` | The activation status of the detector. |

### AwsGuardDutyDetectorFeaturesDetails

- Kind: structure
- Describes which features are activated for the detector.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | pattern `\S` | Indicates the name of the feature that is activated for the detector. |
| `Status` | string | no | pattern `\S` | Indicates the status of the feature that is activated for the detector. |

### AwsIamAccessKeyDetails

- Kind: structure
- IAM access key details related to a finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserName` | string | no | pattern `\S`; deprecated: This filter is deprecated. Instead, use PrincipalName. | The user associated with the IAM access key related to a finding.<br>The `UserName` parameter has been replaced with the `PrincipalName` parameter because access keys can also be assigned to principals that are not IAM users. |
| `Status` | [AwsIamAccessKeyStatus](shapes-3.md#awsiamaccesskeystatus) | no |  | The status of the IAM access key related to a finding. |
| `CreatedAt` | string | no | pattern `\S` | Indicates when the IAM access key was created.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `PrincipalId` | string | no | pattern `\S` | The ID of the principal associated with an access key. |
| `PrincipalType` | string | no | pattern `\S` | The type of principal associated with an access key. |
| `PrincipalName` | string | no | pattern `\S` | The name of the principal. |
| `AccountId` | string | no | pattern `\S` | The Amazon Web Services account ID of the account for the key. |
| `AccessKeyId` | string | no | pattern `\S` | The identifier of the access key. |
| `SessionContext` | [AwsIamAccessKeySessionContext](shapes-3.md#awsiamaccesskeysessioncontext) | no |  | Information about the session that the key was used for. |

### AwsIamAccessKeySessionContext

- Kind: structure
- Provides information about the session that the key was used for.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Attributes` | [AwsIamAccessKeySessionContextAttributes](shapes-3.md#awsiamaccesskeysessioncontextattributes) | no |  | Attributes of the session that the key was used for. |
| `SessionIssuer` | [AwsIamAccessKeySessionContextSessionIssuer](shapes-3.md#awsiamaccesskeysessioncontextsessionissuer) | no |  | Information about the entity that created the session. |

### AwsIamAccessKeySessionContextAttributes

- Kind: structure
- Attributes of the session that the key was used for.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MfaAuthenticated` | boolean | no |  | Indicates whether the session used multi-factor authentication (MFA). |
| `CreationDate` | string | no | pattern `\S` | Indicates when the session was created.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |

### AwsIamAccessKeySessionContextSessionIssuer

- Kind: structure
- Information about the entity that created the session.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no | pattern `\S` | The type of principal (user, role, or group) that created the session. |
| `PrincipalId` | string | no | pattern `\S` | The principal ID of the principal (user, role, or group) that created the session. |
| `Arn` | string | no | pattern `\S` | The ARN of the session. |
| `AccountId` | string | no | pattern `\S` | The identifier of the Amazon Web Services account that created the session. |
| `UserName` | string | no | pattern `\S` | The name of the principal that created the session. |

### AwsIamAccessKeyStatus

- Kind: enum

| Value | Description |
|---|---|
| `Active` |  |
| `Inactive` |  |

### AwsIamAttachedManagedPolicy

- Kind: structure
- A managed policy that is attached to an IAM principal.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicyName` | string | no | pattern `\S` | The name of the policy. |
| `PolicyArn` | string | no | pattern `\S` | The ARN of the policy. |

### AwsIamGroupDetails

- Kind: structure
- Contains details about an IAM group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AttachedManagedPolicies` | list<[AwsIamAttachedManagedPolicy](shapes-3.md#awsiamattachedmanagedpolicy)> | no |  | A list of the managed policies that are attached to the IAM group. |
| `CreateDate` | string | no | pattern `\S` | Indicates when the IAM group was created.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `GroupId` | string | no | pattern `\S` | The identifier of the IAM group. |
| `GroupName` | string | no | pattern `\S` | The name of the IAM group. |
| `GroupPolicyList` | list<[AwsIamGroupPolicy](shapes-3.md#awsiamgrouppolicy)> | no |  | The list of inline policies that are embedded in the group. |
| `Path` | string | no | pattern `\S` | The path to the group. |

### AwsIamGroupPolicy

- Kind: structure
- A managed policy that is attached to the IAM group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicyName` | string | no | pattern `\S` | The name of the policy. |

### AwsIamInstanceProfile

- Kind: structure
- Information about an instance profile.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | pattern `\S` | The ARN of the instance profile. |
| `CreateDate` | string | no | pattern `\S` | Indicates when the instance profile was created.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `InstanceProfileId` | string | no | pattern `\S` | The identifier of the instance profile. |
| `InstanceProfileName` | string | no | pattern `\S` | The name of the instance profile. |
| `Path` | string | no | pattern `\S` | The path to the instance profile. |
| `Roles` | list<[AwsIamInstanceProfileRole](shapes-3.md#awsiaminstanceprofilerole)> | no |  | The roles associated with the instance profile. |

### AwsIamInstanceProfileRole

- Kind: structure
- Information about a role associated with an instance profile.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | pattern `\S` | The ARN of the role. |
| `AssumeRolePolicyDocument` | string | no | length 1..131072; pattern `^[\u0009\u000A\u000D\u0020-\u007E\u00A1-\u00FF]+$` | The policy that grants an entity permission to assume the role. |
| `CreateDate` | string | no | pattern `\S` | Indicates when the role was created.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `Path` | string | no | pattern `\S` | The path to the role. |
| `RoleId` | string | no | pattern `\S` | The identifier of the role. |
| `RoleName` | string | no | pattern `\S` | The name of the role. |

### AwsIamPermissionsBoundary

- Kind: structure
- Information about the policy used to set the permissions boundary for an IAM principal.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PermissionsBoundaryArn` | string | no | pattern `\S` | The ARN of the policy used to set the permissions boundary. |
| `PermissionsBoundaryType` | string | no | pattern `\S` | The usage type for the permissions boundary. |

### AwsIamPolicyDetails

- Kind: structure
- Represents an IAM permissions policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AttachmentCount` | integer | no |  | The number of users, groups, and roles that the policy is attached to. |
| `CreateDate` | string | no | pattern `\S` | When the policy was created.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `DefaultVersionId` | string | no | pattern `\S` | The identifier of the default version of the policy. |
| `Description` | string | no | pattern `\S` | A description of the policy. |
| `IsAttachable` | boolean | no |  | Whether the policy can be attached to a user, group, or role. |
| `Path` | string | no | pattern `\S` | The path to the policy. |
| `PermissionsBoundaryUsageCount` | integer | no |  | The number of users and roles that use the policy to set the permissions boundary. |
| `PolicyId` | string | no | pattern `\S` | The unique identifier of the policy. |
| `PolicyName` | string | no | pattern `\S` | The name of the policy. |
| `PolicyVersionList` | list<[AwsIamPolicyVersion](shapes-3.md#awsiampolicyversion)> | no |  | List of versions of the policy. |
| `UpdateDate` | string | no | pattern `\S` | When the policy was most recently updated.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |

### AwsIamPolicyVersion

- Kind: structure
- A version of an IAM policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VersionId` | string | no | pattern `\S` | The identifier of the policy version. |
| `IsDefaultVersion` | boolean | no |  | Whether the version is the default version. |
| `CreateDate` | string | no | pattern `\S` | Indicates when the version was created.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |

### AwsIamRoleDetails

- Kind: structure
- Contains information about an IAM role, including all of the role's policies.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssumeRolePolicyDocument` | string | no | length 1..131072; pattern `^[\u0009\u000A\u000D\u0020-\u007E\u00A1-\u00FF]+$` | The trust policy that grants permission to assume the role. |
| `AttachedManagedPolicies` | list<[AwsIamAttachedManagedPolicy](shapes-3.md#awsiamattachedmanagedpolicy)> | no |  | The list of the managed policies that are attached to the role. |
| `CreateDate` | string | no | pattern `\S` | Indicates when the role was created.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `InstanceProfileList` | list<[AwsIamInstanceProfile](shapes-3.md#awsiaminstanceprofile)> | no |  | The list of instance profiles that contain this role. |
| `PermissionsBoundary` | [AwsIamPermissionsBoundary](shapes-3.md#awsiampermissionsboundary) | no |  |  |
| `RoleId` | string | no | pattern `\S` | The stable and unique string identifying the role. |
| `RoleName` | string | no | pattern `\S` | The friendly name that identifies the role. |
| `RolePolicyList` | list<[AwsIamRolePolicy](shapes-3.md#awsiamrolepolicy)> | no |  | The list of inline policies that are embedded in the role. |
| `MaxSessionDuration` | integer | no |  | The maximum session duration (in seconds) that you want to set for the specified role. |
| `Path` | string | no | pattern `\S` | The path to the role. |

### AwsIamRolePolicy

- Kind: structure
- An inline policy that is embedded in the role.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicyName` | string | no | pattern `\S` | The name of the policy. |

### AwsIamUserDetails

- Kind: structure
- Information about an IAM user.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AttachedManagedPolicies` | list<[AwsIamAttachedManagedPolicy](shapes-3.md#awsiamattachedmanagedpolicy)> | no |  | A list of the managed policies that are attached to the user. |
| `CreateDate` | string | no | pattern `\S` | Indicates when the user was created.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `GroupList` | list<string> | no |  | A list of IAM groups that the user belongs to. |
| `Path` | string | no | pattern `\S` | The path to the user. |
| `PermissionsBoundary` | [AwsIamPermissionsBoundary](shapes-3.md#awsiampermissionsboundary) | no |  | The permissions boundary for the user. |
| `UserId` | string | no | pattern `\S` | The unique identifier for the user. |
| `UserName` | string | no | pattern `\S` | The name of the user. |
| `UserPolicyList` | list<[AwsIamUserPolicy](shapes-3.md#awsiamuserpolicy)> | no |  | The list of inline policies that are embedded in the user. |

### AwsIamUserPolicy

- Kind: structure
- Information about an inline policy that is embedded in the user.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicyName` | string | no | pattern `\S` | The name of the policy. |

### AwsKinesisStreamDetails

- Kind: structure
- Provides information about an Amazon Kinesis data stream.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | pattern `\S` | The name of the Kinesis stream. If you don't specify a name, CloudFront generates a unique physical ID and uses that ID for the stream name. |
| `Arn` | string | no | pattern `\S` | The Amazon Resource Name (ARN) of the Kinesis data stream. |
| `StreamEncryption` | [AwsKinesisStreamStreamEncryptionDetails](shapes-3.md#awskinesisstreamstreamencryptiondetails) | no |  | When specified, enables or updates server-side encryption using an KMS key for a specified stream. Removing this property from your stack template and updating your stack disables encryption. |
| `ShardCount` | integer | no |  | The number of shards that the stream uses. |
| `RetentionPeriodHours` | integer | no |  | The number of hours for the data records that are stored in shards to remain accessible. |

### AwsKinesisStreamStreamEncryptionDetails

- Kind: structure
- Provides information about stream encryption.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EncryptionType` | string | no | pattern `\S` | The encryption type to use. |
| `KeyId` | string | no | pattern `\S` | The globally unique identifier for the customer-managed KMS key to use for encryption. |

### AwsKmsKeyDetails

- Kind: structure
- Contains metadata about an KMS key.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AWSAccountId` | string | no | pattern `\S` | The twelve-digit account ID of the Amazon Web Services account that owns the KMS key. |
| `CreationDate` | double | no |  | Indicates when the KMS key was created.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `KeyId` | string | no | pattern `\S` | The globally unique identifier for the KMS key. |
| `KeyManager` | string | no | pattern `\S` | The manager of the KMS key. KMS keys in your Amazon Web Services account are either customer managed or Amazon Web Services managed. |
| `KeyState` | string | no | pattern `\S` | The state of the KMS key. Valid values are as follows:<br>- `Disabled`<br>- `Enabled`<br>- `PendingDeletion`<br>- `PendingImport`<br>- `Unavailable` |
| `Origin` | string | no | pattern `\S` | The source of the KMS key material.<br>When this value is `AWS_KMS`, KMS created the key material.<br>When this value is `EXTERNAL`, the key material was imported from your existing key management infrastructure or the KMS key lacks key material.<br>When this value is `AWS_CLOUDHSM`, the key material was created in the CloudHSM cluster associated with a custom key store. |
| `Description` | string | no | pattern `\S` | A description of the KMS key. |
| `KeyRotationStatus` | boolean | no |  | Whether the key has key rotation enabled. |

### AwsLambdaFunctionCode

- Kind: structure
- The code for the Lambda function. You can specify either an object in Amazon S3, or upload a deployment package directly.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Bucket` | string | no | pattern `\S` | An Amazon S3 bucket in the same Amazon Web Services Region as your function. The bucket can be in a different Amazon Web Services account. |
| `S3Key` | string | no | pattern `\S` | The Amazon S3 key of the deployment package. |
| `S3ObjectVersion` | string | no | pattern `\S` | For versioned objects, the version of the deployment package object to use. |
| `ZipFile` | string | no | pattern `\S` | The base64-encoded contents of the deployment package. Amazon Web Services SDK and Amazon Web Services CLI clients handle the encoding for you. |

### AwsLambdaFunctionDeadLetterConfig

- Kind: structure
- The dead-letter queue for failed asynchronous invocations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TargetArn` | string | no | pattern `\S` | The ARN of an SQS queue or SNS topic. |

### AwsLambdaFunctionDetails

- Kind: structure
- Details about an Lambda function's configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | [AwsLambdaFunctionCode](shapes-3.md#awslambdafunctioncode) | no |  | An `AwsLambdaFunctionCode` object. |
| `CodeSha256` | string | no | pattern `\S` | The SHA256 hash of the function's deployment package. |
| `DeadLetterConfig` | [AwsLambdaFunctionDeadLetterConfig](shapes-3.md#awslambdafunctiondeadletterconfig) | no |  | The function's dead letter queue. |
| `Environment` | [AwsLambdaFunctionEnvironment](shapes-3.md#awslambdafunctionenvironment) | no |  | The function's environment variables. |
| `FunctionName` | string | no | pattern `\S` | The name of the function. |
| `Handler` | string | no | pattern `\S` | The function that Lambda calls to begin executing your function. |
| `KmsKeyArn` | string | no | pattern `\S` | The KMS key that is used to encrypt the function's environment variables. This key is only returned if you've configured a customer managed customer managed key. |
| `LastModified` | string | no | pattern `\S` | Indicates when the function was last updated.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `Layers` | list<[AwsLambdaFunctionLayer](shapes-3.md#awslambdafunctionlayer)> | no |  | The function's layers. |
| `MasterArn` | string | no | pattern `\S` | For Lambda@Edge functions, the ARN of the master function. |
| `MemorySize` | integer | no |  | The memory that is allocated to the function. |
| `RevisionId` | string | no | pattern `\S` | The latest updated revision of the function or alias. |
| `Role` | string | no | pattern `\S` | The function's execution role. |
| `Runtime` | string | no | pattern `\S` | The runtime environment for the Lambda function. |
| `Timeout` | integer | no |  | The amount of time that Lambda allows a function to run before stopping it. |
| `TracingConfig` | [AwsLambdaFunctionTracingConfig](shapes-3.md#awslambdafunctiontracingconfig) | no |  | The function's X-Ray tracing configuration. |
| `VpcConfig` | [AwsLambdaFunctionVpcConfig](shapes-3.md#awslambdafunctionvpcconfig) | no |  | The function's networking configuration. |
| `Version` | string | no | pattern `\S` | The version of the Lambda function. |
| `Architectures` | list<string> | no |  | The instruction set architecture that the function uses. Valid values are `x86_64` or `arm64`. |
| `PackageType` | string | no | pattern `\S` | The type of deployment package that's used to deploy the function code to Lambda. Set to `Image` for a container image and `Zip` for a .zip file archive. |

### AwsLambdaFunctionEnvironment

- Kind: structure
- A function's environment variable settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Variables` | map<string, string> | no |  | Environment variable key-value pairs. |
| `Error` | [AwsLambdaFunctionEnvironmentError](shapes-3.md#awslambdafunctionenvironmenterror) | no |  | An `AwsLambdaFunctionEnvironmentError` object. |

### AwsLambdaFunctionEnvironmentError

- Kind: structure
- Error messages for environment variables that could not be applied.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorCode` | string | no | pattern `\S` | The error code. |
| `Message` | string | no | pattern `\S` | The error message. |

### AwsLambdaFunctionLayer

- Kind: structure
- An Lambda layer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | pattern `\S` | The ARN of the function layer. |
| `CodeSize` | integer | no |  | The size of the layer archive in bytes. |

### AwsLambdaFunctionTracingConfig

- Kind: structure
- The function's X-Ray tracing configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Mode` | string | no | pattern `\S` | The tracing mode. |

### AwsLambdaFunctionVpcConfig

- Kind: structure
- The VPC security groups and subnets that are attached to a Lambda function.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SecurityGroupIds` | list<string> | no |  | A list of VPC security groups IDs. |
| `SubnetIds` | list<string> | no |  | A list of VPC subnet IDs. |
| `VpcId` | string | no | pattern `\S` | The ID of the VPC. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/securityhub/service/2018-10-26/securityhub-2018-10-26.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).
- Deprecated: members of the data type `AwsIamAccessKeyDetails`: `UserName` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This filter is deprecated. Instead, use PrincipalName.").

## Related

- [README](README.md)
