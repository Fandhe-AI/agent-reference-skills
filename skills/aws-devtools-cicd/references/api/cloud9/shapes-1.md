---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloud9/service/2017-09-23/cloud9-2017-09-23.json
---

# AWS Cloud9 data types (cloud9)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `cloud9`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloud9/service/2017-09-23/cloud9-2017-09-23.json#L1214-L1230 (shape `ConnectionType`, lines 1214-1230 of the model file, verbatim):

```json
    "com.amazonaws.cloud9#ConnectionType": {
      "type": "enum",
      "members": {
        "CONNECT_SSH": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "CONNECT_SSH"
          }
        },
        "CONNECT_SSM": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "CONNECT_SSM"
          }
        }
      }
    },
```

## Options / Props

### BadRequestException

- Kind: structure (error, client)
- The target request is invalid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |
| `className` | string | no |  |  |
| `code` | integer | no | model default `0` |  |

### ConcurrentAccessException

- Kind: structure (error, client)
- A concurrent access issue occurred.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |
| `className` | string | no |  |  |
| `code` | integer | no | model default `0` |  |

### ConflictException

- Kind: structure (error, client)
- A conflict occurred.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |
| `className` | string | no |  |  |
| `code` | integer | no | model default `0` |  |

### ConnectionType

- Kind: enum

| Value | Description |
|---|---|
| `CONNECT_SSH` |  |
| `CONNECT_SSM` |  |

### Environment

- Kind: structure
- Information about an Cloud9 development environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | pattern `^[a-zA-Z0-9]{8,32}$` | The ID of the environment. |
| `name` | string | no | length 1..60 | The name of the environment. |
| `description` | string | no | length 0..200; sensitive | The description for the environment. |
| `type` | [EnvironmentType](shapes-1.md#environmenttype) | yes |  | The type of environment. Valid values include the following:<br>- `ec2`: An Amazon Elastic Compute Cloud (Amazon EC2) instance connects to the environment.<br>- `ssh`: Your own server connects to the environment. |
| `connectionType` | [ConnectionType](shapes-1.md#connectiontype) | no |  | The connection type used for connecting to an Amazon EC2 environment. `CONNECT_SSH` is selected by default. |
| `arn` | string | yes |  | The Amazon Resource Name (ARN) of the environment. |
| `ownerArn` | string | yes |  | The Amazon Resource Name (ARN) of the environment owner. |
| `lifecycle` | [EnvironmentLifecycle](shapes-1.md#environmentlifecycle) | no |  | The state of the environment in its creation or deletion lifecycle. |
| `managedCredentialsStatus` | [ManagedCredentialsStatus](shapes-1.md#managedcredentialsstatus) | no |  | Describes the status of Amazon Web Services managed temporary credentials for the Cloud9 environment. Available values are:<br>- `ENABLED_ON_CREATE`<br>- `ENABLED_BY_OWNER`<br>- `DISABLED_BY_DEFAULT`<br>- `DISABLED_BY_OWNER`<br>- `DISABLED_BY_COLLABORATOR`<br>- `PENDING_REMOVAL_BY_COLLABORATOR`<br>- `PENDING_REMOVAL_BY_OWNER`<br>- `FAILED_REMOVAL_BY_COLLABORATOR`<br>- `ENABLED_BY_OWNER`<br>- `DISABLED_BY_DEFAULT` |

### EnvironmentLifecycle

- Kind: structure
- Information about the current creation or deletion lifecycle state of an Cloud9 development environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | [EnvironmentLifecycleStatus](shapes-1.md#environmentlifecyclestatus) | no |  | The current creation or deletion lifecycle state of the environment.<br>- `CREATING`: The environment is in the process of being created.<br>- `CREATED`: The environment was successfully created.<br>- `CREATE_FAILED`: The environment failed to be created.<br>- `DELETING`: The environment is in the process of being deleted.<br>- `DELETE_FAILED`: The environment failed to delete. |
| `reason` | string | no |  | Any informational message about the lifecycle state of the environment. |
| `failureResource` | string | no |  | If the environment failed to delete, the Amazon Resource Name (ARN) of the related Amazon Web Services resource. |

### EnvironmentLifecycleStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `CREATED` |  |
| `CREATE_FAILED` |  |
| `DELETING` |  |
| `DELETE_FAILED` |  |

### EnvironmentMember

- Kind: structure
- Information about an environment member for an Cloud9 development environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `permissions` | [Permissions](shapes-1.md#permissions) | yes |  | The type of environment member permissions associated with this environment member. Available values include:<br>- `owner`: Owns the environment.<br>- `read-only`: Has read-only access to the environment.<br>- `read-write`: Has read-write access to the environment. |
| `userId` | string | yes |  | The user ID in Identity and Access Management (IAM) of the environment member. |
| `userArn` | string | yes | pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-iso\|aws-iso-b):(iam\|sts)::\d+:(root\|(user\/[\w+=/:,.@-]{1,64}\|federated-user\/[\w+=/:,.@-]{2,32}\|assumed-role\/[\w+=:,.@-]{1,64}\/[\w+=,.@-]{1,64}))$` | The Amazon Resource Name (ARN) of the environment member. |
| `environmentId` | string | yes | pattern `^[a-zA-Z0-9]{8,32}$` | The ID of the environment for the environment member. |
| `lastAccess` | timestamp | no |  | The time, expressed in epoch time format, when the environment member last opened the environment. |

### EnvironmentStatus

- Kind: enum

| Value | Description |
|---|---|
| `error` |  |
| `creating` |  |
| `connecting` |  |
| `ready` |  |
| `stopping` |  |
| `stopped` |  |
| `deleting` |  |

### EnvironmentType

- Kind: enum

| Value | Description |
|---|---|
| `ssh` |  |
| `ec2` |  |

### ForbiddenException

- Kind: structure (error, client)
- An access permissions issue occurred.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |
| `className` | string | no |  |  |
| `code` | integer | no | model default `0` |  |

### InternalServerErrorException

- Kind: structure (error, server)
- An internal server error occurred.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |
| `className` | string | no |  |  |
| `code` | integer | no | model default `0` |  |

### LimitExceededException

- Kind: structure (error, client)
- A service limit was exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |
| `className` | string | no |  |  |
| `code` | integer | no | model default `0` |  |

### ManagedCredentialsAction

- Kind: enum

| Value | Description |
|---|---|
| `ENABLE` |  |
| `DISABLE` |  |

### ManagedCredentialsStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED_ON_CREATE` |  |
| `ENABLED_BY_OWNER` |  |
| `DISABLED_BY_DEFAULT` |  |
| `DISABLED_BY_OWNER` |  |
| `DISABLED_BY_COLLABORATOR` |  |
| `PENDING_REMOVAL_BY_COLLABORATOR` |  |
| `PENDING_START_REMOVAL_BY_COLLABORATOR` |  |
| `PENDING_REMOVAL_BY_OWNER` |  |
| `PENDING_START_REMOVAL_BY_OWNER` |  |
| `FAILED_REMOVAL_BY_COLLABORATOR` |  |
| `FAILED_REMOVAL_BY_OWNER` |  |

### MemberPermissions

- Kind: enum

| Value | Description |
|---|---|
| `read-write` |  |
| `read-only` |  |

### NotFoundException

- Kind: structure (error, client)
- The target resource cannot be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |
| `className` | string | no |  |  |
| `code` | integer | no | model default `0` |  |

### Permissions

- Kind: enum

| Value | Description |
|---|---|
| `owner` |  |
| `read-write` |  |
| `read-only` |  |

### Tag

- Kind: structure
- Metadata that is associated with Amazon Web Services resources. In particular, a name-value pair that can be associated with an Cloud9 development environment. There are two types of tags: user tags and system tags. A user tag is created by the user. A system tag is automatically created by Amazon Web Services services. A system tag is prefixed with `"aws:"` and cannot be modified by the user.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128; sensitive | The name part of a tag. |
| `Value` | string | yes | length 0..256; sensitive | The value part of a tag. |

### TooManyRequestsException

- Kind: structure (error, client)
- Too many service requests were made over the given time period.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |
| `className` | string | no |  |  |
| `code` | integer | no | model default `0` |  |

## Notes

- Availability: the model description of the service `AWSCloud9WorkspaceManagementService` says "Cloud9 is no longer available to new customers. Existing customers of Cloud9 can continue to use the service as normal. [Learn more"](http://aws.amazon.com/blogs/devops/how-to-migrate-from-aws-cloud9-to-aws-ide-toolkits-or-aws-cloudshell/)".
- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloud9/service/2017-09-23/cloud9-2017-09-23.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
