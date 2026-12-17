---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloud9/service/2017-09-23/cloud9-2017-09-23.json
---

# AWS Cloud9 operations (cloud9)

## Signature / Usage

Operations of `cloud9` (sdkId `Cloud9`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `CreateEnvironmentEC2`

- Creates an Cloud9 development environment, launches an Amazon Elastic Compute Cloud (Amazon EC2) instance, and then connects from the instance to the environment.<br>Important:<br>Cloud9 is no longer available to new customers. Existing customers of Cloud9 can continue to use the service as normal. [Learn more"](http://aws.amazon.com/blogs/devops/how-to-migrate-from-aws-cloud9-to-aws-ide-toolkits-or-aws-cloudshell/)
- HTTP: `POST /` with `X-Amz-Target: AWSCloud9WorkspaceManagementService.CreateEnvironmentEC2`
- CLI: `aws cloud9 create-environment-ec2`
- boto3: `create_environment_ec2` (client `cloud9`)
- IAM actions: `cloud9:CreateEnvironmentEC2`, `cloud9:TagResource`
- Idempotent

Request (`CreateEnvironmentEC2Request`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..60 | The name of the environment to create.<br>This name is visible to other IAM users in the same Amazon Web Services account. |
| `description` | string | no | length 0..200; sensitive | The description of the environment to create. |
| `clientRequestToken` | string | no | pattern `^[\x20-\x7E]{10,128}$` | A unique, case-sensitive string that helps Cloud9 to ensure this operation completes no more than one time.<br>For more information, see [Client Tokens](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html) in the Amazon EC2 API Reference. |
| `instanceType` | string | yes | length 5..20; pattern `^[a-z]+[1-9][.][a-z0-9]+$` | The type of instance to connect to the environment (for example, `t2.micro`). |
| `subnetId` | string | no | length 15..24; pattern `^(subnet-[0-9a-f]{8}\|subnet-[0-9a-f]{17})$` | The ID of the subnet in Amazon VPC that Cloud9 will use to communicate with the Amazon EC2 instance. |
| `imageId` | string | yes | length 0..512 | The identifier for the Amazon Machine Image (AMI) that's used to create the EC2 instance. To choose an AMI for the instance, you must specify a valid AMI alias or a valid Amazon EC2 Systems Manager (SSM) path.<br>We recommend using Amazon Linux 2023 as the AMI to create your environment as it is fully supported.<br>From December 16, 2024, Ubuntu 18.04 will be removed from the list of available `imageIds` for Cloud9. This change is necessary as Ubuntu 18.04 has ended standard support on May 31, 2023. This change will only affect direct API consumers, and not Cloud9 console users.<br>Since Ubuntu 18.04 has ended standard support as of May 31, 2023, we recommend you choose Ubuntu 22.04.<br>AMI aliases<br>- Amazon Linux 2023 (recommended): `amazonlinux-2023-x86_64`<br>- Ubuntu 22.04: `ubuntu-22.04-x86_64`<br>SSM paths<br>- Amazon Linux 2023 (recommended): `resolve:ssm:/aws/service/cloud9/amis/amazonlinux-2023-x86_64`<br>- Ubuntu 22.04: `resolve:ssm:/aws/service/cloud9/amis/ubuntu-22.04-x86_64` |
| `automaticStopTimeMinutes` | integer | no | range 0..20160 | The number of minutes until the running instance is shut down after the environment has last been used. |
| `ownerArn` | string | no | pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-iso\|aws-iso-b):(iam\|sts)::\d+:(root\|(user\/[\w+=/:,.@-]{1,64}\|federated-user\/[\w+=/:,.@-]{2,32}\|assumed-role\/[\w+=:,.@-]{1,64}\/[\w+=,.@-]{1,64}))$` | The Amazon Resource Name (ARN) of the environment owner. This ARN can be the ARN of any IAM principal. If this value is not specified, the ARN defaults to this environment's creator. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200; sensitive | An array of key-value pairs that will be associated with the new Cloud9 development environment. |
| `connectionType` | [ConnectionType](shapes-1.md#connectiontype) | no |  | The connection type used for connecting to an Amazon EC2 environment. Valid values are `CONNECT_SSH` (default) and `CONNECT_SSM` (connected through Amazon EC2 Systems Manager).<br>For more information, see [Accessing no-ingress EC2 instances with Amazon EC2 Systems Manager](https://docs.aws.amazon.com/cloud9/latest/user-guide/ec2-ssm.html) in the Cloud9 User Guide. |
| `dryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`CreateEnvironmentEC2Result`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `environmentId` | string | pattern `^[a-zA-Z0-9]{8,32}$` | The ID of the environment that was created. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `CreateEnvironmentEC2`, lines 1265-1280 of the model file, verbatim): CreateEnvironmentEC2

```json
          {
            "title": "CreateEnvironmentEC2",
            "documentation": "",
            "input": {
              "name": "my-demo-environment",
              "description": "This is my demonstration environment.",
              "instanceType": "t2.micro",
              "imageId": "amazonlinux-2023-x86_64",
              "subnetId": "subnet-6300cd1b",
              "automaticStopTimeMinutes": 60,
              "ownerArn": "arn:aws:iam::123456789012:user/MyDemoUser"
            },
            "output": {
              "environmentId": "8d9967e2f0624182b74e7690ad69ebEX"
            }
          }
```

### `CreateEnvironmentMembership`

- Adds an environment member to an Cloud9 development environment.<br>Important:<br>Cloud9 is no longer available to new customers. Existing customers of Cloud9 can continue to use the service as normal. [Learn more"](http://aws.amazon.com/blogs/devops/how-to-migrate-from-aws-cloud9-to-aws-ide-toolkits-or-aws-cloudshell/)
- HTTP: `POST /` with `X-Amz-Target: AWSCloud9WorkspaceManagementService.CreateEnvironmentMembership`
- CLI: `aws cloud9 create-environment-membership`
- boto3: `create_environment_membership` (client `cloud9`)
- IAM actions: `cloud9:CreateEnvironmentMembership`
- Idempotent

Request (`CreateEnvironmentMembershipRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `environmentId` | string | yes | pattern `^[a-zA-Z0-9]{8,32}$` | The ID of the environment that contains the environment member you want to add. |
| `userArn` | string | yes | pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-iso\|aws-iso-b):(iam\|sts)::\d+:(root\|(user\/[\w+=/:,.@-]{1,64}\|federated-user\/[\w+=/:,.@-]{2,32}\|assumed-role\/[\w+=:,.@-]{1,64}\/[\w+=,.@-]{1,64}))$` | The Amazon Resource Name (ARN) of the environment member you want to add. |
| `permissions` | [MemberPermissions](shapes-1.md#memberpermissions) | yes |  | The type of environment member permissions you want to associate with this environment member. Available values include:<br>- `read-only`: Has read-only access to the environment.<br>- `read-write`: Has read-write access to the environment. |

Response (`CreateEnvironmentMembershipResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `membership` | [EnvironmentMember](shapes-1.md#environmentmember) |  | Information about the environment member that was added. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `CreateEnvironmentMembership`, lines 1410-1426 of the model file, verbatim): CreateEnvironmentMembership

```json
          {
            "title": "CreateEnvironmentMembership",
            "documentation": "",
            "input": {
              "environmentId": "8d9967e2f0624182b74e7690ad69ebEX",
              "userArn": "arn:aws:iam::123456789012:user/AnotherDemoUser",
              "permissions": "read-write"
            },
            "output": {
              "membership": {
                "environmentId": "8d9967e2f0624182b74e7690ad69ebEX",
                "permissions": "read-write",
                "userArn": "arn:aws:iam::123456789012:user/AnotherDemoUser",
                "userId": "AIDAJ3BA6O2FMJWCWXHEX"
              }
            }
          }
```

### `DeleteEnvironment`

- Deletes an Cloud9 development environment. If an Amazon EC2 instance is connected to the environment, also terminates the instance.<br>Important:<br>Cloud9 is no longer available to new customers. Existing customers of Cloud9 can continue to use the service as normal. [Learn more"](http://aws.amazon.com/blogs/devops/how-to-migrate-from-aws-cloud9-to-aws-ide-toolkits-or-aws-cloudshell/)
- HTTP: `POST /` with `X-Amz-Target: AWSCloud9WorkspaceManagementService.DeleteEnvironment`
- CLI: `aws cloud9 delete-environment`
- boto3: `delete_environment` (client `cloud9`)
- IAM actions: `cloud9:DeleteEnvironment`
- Idempotent

Request (`DeleteEnvironmentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `environmentId` | string | yes | pattern `^[a-zA-Z0-9]{8,32}$` | The ID of the environment to delete. |

Response (`DeleteEnvironmentResult`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `DeleteEnvironment`, lines 1509-1516 of the model file, verbatim): DeleteEnvironment

```json
          {
            "title": "DeleteEnvironment",
            "documentation": "",
            "input": {
              "environmentId": "8d9967e2f0624182b74e7690ad69ebEX"
            },
            "output": {}
          }
```

### `DeleteEnvironmentMembership`

- Deletes an environment member from a development environment.<br>Important:<br>Cloud9 is no longer available to new customers. Existing customers of Cloud9 can continue to use the service as normal. [Learn more"](http://aws.amazon.com/blogs/devops/how-to-migrate-from-aws-cloud9-to-aws-ide-toolkits-or-aws-cloudshell/)
- HTTP: `POST /` with `X-Amz-Target: AWSCloud9WorkspaceManagementService.DeleteEnvironmentMembership`
- CLI: `aws cloud9 delete-environment-membership`
- boto3: `delete_environment_membership` (client `cloud9`)
- IAM actions: `cloud9:DeleteEnvironmentMembership`
- Idempotent

Request (`DeleteEnvironmentMembershipRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `environmentId` | string | yes | pattern `^[a-zA-Z0-9]{8,32}$` | The ID of the environment to delete the environment member from. |
| `userArn` | string | yes | pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-iso\|aws-iso-b):(iam\|sts)::\d+:(root\|(user\/[\w+=/:,.@-]{1,64}\|federated-user\/[\w+=/:,.@-]{2,32}\|assumed-role\/[\w+=:,.@-]{1,64}\/[\w+=,.@-]{1,64}))$` | The Amazon Resource Name (ARN) of the environment member to delete from the environment. |

Response (`DeleteEnvironmentMembershipResult`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `DeleteEnvironmentMembership`, lines 1555-1563 of the model file, verbatim): DeleteEnvironmentMembership

```json
          {
            "title": "DeleteEnvironmentMembership",
            "documentation": "",
            "input": {
              "environmentId": "8d9967e2f0624182b74e7690ad69ebEX",
              "userArn": "arn:aws:iam::123456789012:user/AnotherDemoUser"
            },
            "output": {}
          }
```

### `DescribeEnvironmentMemberships`

- Gets information about environment members for an Cloud9 development environment.<br>Important:<br>Cloud9 is no longer available to new customers. Existing customers of Cloud9 can continue to use the service as normal. [Learn more"](http://aws.amazon.com/blogs/devops/how-to-migrate-from-aws-cloud9-to-aws-ide-toolkits-or-aws-cloudshell/)
- HTTP: `POST /` with `X-Amz-Target: AWSCloud9WorkspaceManagementService.DescribeEnvironmentMemberships`
- CLI: `aws cloud9 describe-environment-memberships`
- boto3: `describe_environment_memberships` (client `cloud9`)
- IAM actions: `cloud9:DescribeEnvironmentMemberships`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`DescribeEnvironmentMembershipsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `userArn` | string | no | pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-iso\|aws-iso-b):(iam\|sts)::\d+:(root\|(user\/[\w+=/:,.@-]{1,64}\|federated-user\/[\w+=/:,.@-]{2,32}\|assumed-role\/[\w+=:,.@-]{1,64}\/[\w+=,.@-]{1,64}))$` | The Amazon Resource Name (ARN) of an individual environment member to get information about. If no value is specified, information about all environment members are returned. |
| `environmentId` | string | no | pattern `^[a-zA-Z0-9]{8,32}$` | The ID of the environment to get environment member information about. |
| `permissions` | list<[Permissions](shapes-1.md#permissions)> | no |  | The type of environment member permissions to get information about. Available values include:<br>- `owner`: Owns the environment.<br>- `read-only`: Has read-only access to the environment.<br>- `read-write`: Has read-write access to the environment.<br>If no value is specified, information about all environment members are returned. |
| `nextToken` | string | no |  | During a previous call, if there are more than 25 items in the list, only the first 25 items are returned, along with a unique string called a next token. To get the next batch of items in the list, call this operation again, adding the next token to the call. To get all of the items in the list, keep calling this operation with each subsequent next token that is returned, until no more next tokens are returned. |
| `maxResults` | integer | no | range 0..25 | The maximum number of environment members to get information about. |

Response (`DescribeEnvironmentMembershipsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `memberships` | list<[EnvironmentMember](shapes-1.md#environmentmember)> |  | Information about the environment members for the environment. |
| `nextToken` | string |  | If there are more than 25 items in the list, only the first 25 items are returned, along with a unique string called a next token. To get the next batch of items in the list, call this operation again, adding the next token to the call. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `DescribeEnvironmentMemberships`, lines 1653-1672 of the model file, verbatim): DescribeEnvironmentMemberships2

```json
          {
            "title": "DescribeEnvironmentMemberships2",
            "documentation": "The following example gets information about the owner of the specified development environment.",
            "input": {
              "permissions": [
                "owner"
              ],
              "environmentId": "8d9967e2f0624182b74e7690ad69ebEX"
            },
            "output": {
              "memberships": [
                {
                  "environmentId": "8d9967e2f0624182b74e7690ad69ebEX",
                  "permissions": "owner",
                  "userArn": "arn:aws:iam::123456789012:user/MyDemoUser",
                  "userId": "AIDAJNUEDQAQWFELJDLEX"
                }
              ]
            }
          },
```

Example from the model (`smithy.api#examples` of `DescribeEnvironmentMemberships`, lines 1673-1697 of the model file, verbatim): DescribeEnvironmentMemberships3

```json
          {
            "title": "DescribeEnvironmentMemberships3",
            "documentation": "The following example gets development environment membership information for the specified user.",
            "input": {
              "userArn": "arn:aws:iam::123456789012:user/MyDemoUser"
            },
            "output": {
              "memberships": [
                {
                  "environmentId": "10a75714bd494714929e7f5ec4125aEX",
                  "lastAccess": "2018-01-19T11:06:13Z",
                  "permissions": "owner",
                  "userArn": "arn:aws:iam::123456789012:user/MyDemoUser",
                  "userId": "AIDAJNUEDQAQWFELJDLEX"
                },
                {
                  "environmentId": "12bfc3cd537f41cb9776f8af5525c9EX",
                  "lastAccess": "2018-01-19T11:39:19Z",
                  "permissions": "owner",
                  "userArn": "arn:aws:iam::123456789012:user/MyDemoUser",
                  "userId": "AIDAJNUEDQAQWFELJDLEX"
                }
              ]
            }
          },
```

Example from the model (`smithy.api#examples` of `DescribeEnvironmentMemberships`, lines 1698-1720 of the model file, verbatim): DescribeEnvironmentMemberships1

```json
          {
            "title": "DescribeEnvironmentMemberships1",
            "documentation": "The following example gets information about all of the environment members for the specified development environment.",
            "input": {
              "environmentId": "8d9967e2f0624182b74e7690ad69ebEX"
            },
            "output": {
              "memberships": [
                {
                  "environmentId": "8d9967e2f0624182b74e7690ad69ebEX",
                  "permissions": "read-write",
                  "userArn": "arn:aws:iam::123456789012:user/AnotherDemoUser",
                  "userId": "AIDAJ3BA6O2FMJWCWXHEX"
                },
                {
                  "environmentId": "8d9967e2f0624182b74e7690ad69ebEX",
                  "permissions": "owner",
                  "userArn": "arn:aws:iam::123456789012:user/MyDemoUser",
                  "userId": "AIDAJNUEDQAQWFELJDLEX"
                }
              ]
            }
          }
```

### `DescribeEnvironmentStatus`

- Gets status information for an Cloud9 development environment.<br>Important:<br>Cloud9 is no longer available to new customers. Existing customers of Cloud9 can continue to use the service as normal. [Learn more"](http://aws.amazon.com/blogs/devops/how-to-migrate-from-aws-cloud9-to-aws-ide-toolkits-or-aws-cloudshell/)
- HTTP: `POST /` with `X-Amz-Target: AWSCloud9WorkspaceManagementService.DescribeEnvironmentStatus`
- CLI: `aws cloud9 describe-environment-status`
- boto3: `describe_environment_status` (client `cloud9`)
- IAM actions: `cloud9:DescribeEnvironmentStatus`

Request (`DescribeEnvironmentStatusRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `environmentId` | string | yes | pattern `^[a-zA-Z0-9]{8,32}$` | The ID of the environment to get status information about. |

Response (`DescribeEnvironmentStatusResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `status` | [EnvironmentStatus](shapes-1.md#environmentstatus) |  | The status of the environment. Available values include:<br>- `connecting`: The environment is connecting.<br>- `creating`: The environment is being created.<br>- `deleting`: The environment is being deleted.<br>- `error`: The environment is in an error state.<br>- `ready`: The environment is ready.<br>- `stopped`: The environment is stopped.<br>- `stopping`: The environment is stopping. |
| `message` | string |  | Any informational message about the status of the environment. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `DescribeEnvironmentStatus`, lines 1821-1831 of the model file, verbatim): DescribeEnvironmentStatus

```json
          {
            "title": "DescribeEnvironmentStatus",
            "documentation": "",
            "input": {
              "environmentId": "8d9967e2f0624182b74e7690ad69ebEX"
            },
            "output": {
              "status": "ready",
              "message": "Environment is ready to use"
            }
          }
```

### `DescribeEnvironments`

- Gets information about Cloud9 development environments.<br>Important:<br>Cloud9 is no longer available to new customers. Existing customers of Cloud9 can continue to use the service as normal. [Learn more"](http://aws.amazon.com/blogs/devops/how-to-migrate-from-aws-cloud9-to-aws-ide-toolkits-or-aws-cloudshell/)
- HTTP: `POST /` with `X-Amz-Target: AWSCloud9WorkspaceManagementService.DescribeEnvironments`
- CLI: `aws cloud9 describe-environments`
- boto3: `describe_environments` (client `cloud9`)
- IAM actions: `cloud9:DescribeEnvironments`

Request (`DescribeEnvironmentsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `environmentIds` | list<string> | yes | length 1..25 | The IDs of individual environments to get information about. |

Response (`DescribeEnvironmentsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `environments` | list<[Environment](shapes-1.md#environment)> |  | Information about the environments that are returned. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `DescribeEnvironments`, lines 1906-1941 of the model file, verbatim): DescribeEnvironments

```json
          {
            "title": "DescribeEnvironments",
            "documentation": "",
            "input": {
              "environmentIds": [
                "8d9967e2f0624182b74e7690ad69ebEX",
                "349c86d4579e4e7298d500ff57a6b2EX"
              ]
            },
            "output": {
              "environments": [
                {
                  "arn": "arn:aws:cloud9:us-east-2:123456789012:environment:8d9967e2f0624182b74e7690ad69ebEX",
                  "description": "This is my demonstration environment.",
                  "id": "8d9967e2f0624182b74e7690ad69ebEX",
                  "name": "my-demo-environment",
                  "ownerArn": "arn:aws:iam::123456789012:user/MyDemoUser",
                  "lifecycle": {
                    "status": "CREATED"
                  },
                  "type": "ec2"
                },
                {
                  "arn": "arn:aws:cloud9:us-east-2:123456789012:environment:349c86d4579e4e7298d500ff57a6b2EX",
                  "description": "",
                  "id": "349c86d4579e4e7298d500ff57a6b2EX",
                  "name": "another-demo-environment",
                  "ownerArn": "arn:aws:sts::123456789012:assumed-role/AnotherDemoUser/AnotherDemoUser",
                  "lifecycle": {
                    "status": "CREATED"
                  },
                  "type": "ssh"
                }
              ]
            }
          }
```

### `ListEnvironments`

- Gets a list of Cloud9 development environment identifiers.<br>Important:<br>Cloud9 is no longer available to new customers. Existing customers of Cloud9 can continue to use the service as normal. [Learn more"](http://aws.amazon.com/blogs/devops/how-to-migrate-from-aws-cloud9-to-aws-ide-toolkits-or-aws-cloudshell/)<br>Important:<br>Cloud9 is no longer available to new customers. Existing customers of Cloud9 can continue to use the service as normal. [Learn more"](http://aws.amazon.com/blogs/devops/how-to-migrate-from-aws-cloud9-to-aws-ide-toolkits-or-aws-cloudshell/)
- HTTP: `POST /` with `X-Amz-Target: AWSCloud9WorkspaceManagementService.ListEnvironments`
- CLI: `aws cloud9 list-environments`
- boto3: `list_environments` (client `cloud9`)
- IAM actions: `cloud9:ListEnvironments`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`ListEnvironmentsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | no |  | During a previous call, if there are more than 25 items in the list, only the first 25 items are returned, along with a unique string called a next token. To get the next batch of items in the list, call this operation again, adding the next token to the call. To get all of the items in the list, keep calling this operation with each subsequent next token that is returned, until no more next tokens are returned. |
| `maxResults` | integer | no | range 0..25 | The maximum number of environments to get identifiers for. |

Response (`ListEnvironmentsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `nextToken` | string |  | If there are more than 25 items in the list, only the first 25 items are returned, along with a unique string called a next token. To get the next batch of items in the list, call this operation again, adding the next token to the call. |
| `environmentIds` | list<string> |  | The list of environment identifiers. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `ListEnvironments`, lines 2377-2386 of the model file, verbatim): ListEnvironments

```json
          {
            "title": "ListEnvironments",
            "documentation": "",
            "output": {
              "environmentIds": [
                "349c86d4579e4e7298d500ff57a6b2EX",
                "45a3da47af0840f2b0c0824f5ee232EX"
              ]
            }
          }
```

### `ListTagsForResource`

- Gets a list of the tags associated with an Cloud9 development environment.<br>Important:<br>Cloud9 is no longer available to new customers. Existing customers of Cloud9 can continue to use the service as normal. [Learn more"](http://aws.amazon.com/blogs/devops/how-to-migrate-from-aws-cloud9-to-aws-ide-toolkits-or-aws-cloudshell/)
- HTTP: `POST /` with `X-Amz-Target: AWSCloud9WorkspaceManagementService.ListTagsForResource`
- CLI: `aws cloud9 list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `cloud9`)
- IAM actions: `cloud9:ListTagsForResource`

Request (`ListTagsForResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-iso\|aws-iso-b):cloud9:([a-z]{2}-[a-z]+-\d{1}):[0-9]{12}:environment:[a-zA-Z0-9]{8,32}$` | The Amazon Resource Name (ARN) of the Cloud9 development environment to get the tags for. |

Response (`ListTagsForResourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Tags` | list<[Tag](shapes-1.md#tag)> | length 0..200; sensitive | The list of tags associated with the Cloud9 development environment. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `TagResource`

- Adds tags to an Cloud9 development environment.<br>Important:<br>Cloud9 is no longer available to new customers. Existing customers of Cloud9 can continue to use the service as normal. [Learn more"](http://aws.amazon.com/blogs/devops/how-to-migrate-from-aws-cloud9-to-aws-ide-toolkits-or-aws-cloudshell/)<br>Important:<br>Tags that you add to an Cloud9 environment by using this method will NOT be automatically propagated to underlying resources.
- HTTP: `POST /` with `X-Amz-Target: AWSCloud9WorkspaceManagementService.TagResource`
- CLI: `aws cloud9 tag-resource`
- boto3: `tag_resource` (client `cloud9`)
- IAM actions: `cloud9:TagResource`

Request (`TagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-iso\|aws-iso-b):cloud9:([a-z]{2}-[a-z]+-\d{1}):[0-9]{12}:environment:[a-zA-Z0-9]{8,32}$` | The Amazon Resource Name (ARN) of the Cloud9 development environment to add tags to. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | yes | length 0..200; sensitive | The list of tags to add to the given Cloud9 development environment. |

Response (`TagResourceResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConcurrentAccessException`](shapes-1.md#concurrentaccessexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `UntagResource`

- Removes tags from an Cloud9 development environment.<br>Important:<br>Cloud9 is no longer available to new customers. Existing customers of Cloud9 can continue to use the service as normal. [Learn more"](http://aws.amazon.com/blogs/devops/how-to-migrate-from-aws-cloud9-to-aws-ide-toolkits-or-aws-cloudshell/)
- HTTP: `POST /` with `X-Amz-Target: AWSCloud9WorkspaceManagementService.UntagResource`
- CLI: `aws cloud9 untag-resource`
- boto3: `untag_resource` (client `cloud9`)
- IAM actions: `cloud9:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-iso\|aws-iso-b):cloud9:([a-z]{2}-[a-z]+-\d{1}):[0-9]{12}:environment:[a-zA-Z0-9]{8,32}$` | The Amazon Resource Name (ARN) of the Cloud9 development environment to remove tags from. |
| `TagKeys` | list<string> | yes | length 0..200; sensitive | The tag names of the tags to remove from the given Cloud9 development environment. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConcurrentAccessException`](shapes-1.md#concurrentaccessexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `UpdateEnvironment`

- Changes the settings of an existing Cloud9 development environment.<br>Important:<br>Cloud9 is no longer available to new customers. Existing customers of Cloud9 can continue to use the service as normal. [Learn more"](http://aws.amazon.com/blogs/devops/how-to-migrate-from-aws-cloud9-to-aws-ide-toolkits-or-aws-cloudshell/)
- HTTP: `POST /` with `X-Amz-Target: AWSCloud9WorkspaceManagementService.UpdateEnvironment`
- CLI: `aws cloud9 update-environment`
- boto3: `update_environment` (client `cloud9`)
- IAM actions: `cloud9:UpdateEnvironment`
- Idempotent

Request (`UpdateEnvironmentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `environmentId` | string | yes | pattern `^[a-zA-Z0-9]{8,32}$` | The ID of the environment to change settings. |
| `name` | string | no | length 1..60 | A replacement name for the environment. |
| `description` | string | no | length 0..200; sensitive | Any new or replacement description for the environment. |
| `managedCredentialsAction` | [ManagedCredentialsAction](shapes-1.md#managedcredentialsaction) | no |  | Allows the environment owner to turn on or turn off the Amazon Web Services managed temporary credentials for an Cloud9 environment by using one of the following values:<br>- `ENABLE`<br>- `DISABLE`<br>Note:<br>Only the environment owner can change the status of managed temporary credentials. An `AccessDeniedException` is thrown if an attempt to turn on or turn off managed temporary credentials is made by an account that's not the environment owner. |

Response (`UpdateEnvironmentResult`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `UpdateEnvironment`, lines 2904-2913 of the model file, verbatim): UpdateEnvironment

```json
          {
            "title": "UpdateEnvironment",
            "documentation": "",
            "input": {
              "environmentId": "8d9967e2f0624182b74e7690ad69ebEX",
              "name": "my-changed-demo-environment",
              "description": "This is my changed demonstration environment."
            },
            "output": {}
          }
```

### `UpdateEnvironmentMembership`

- Changes the settings of an existing environment member for an Cloud9 development environment.<br>Important:<br>Cloud9 is no longer available to new customers. Existing customers of Cloud9 can continue to use the service as normal. [Learn more"](http://aws.amazon.com/blogs/devops/how-to-migrate-from-aws-cloud9-to-aws-ide-toolkits-or-aws-cloudshell/)
- HTTP: `POST /` with `X-Amz-Target: AWSCloud9WorkspaceManagementService.UpdateEnvironmentMembership`
- CLI: `aws cloud9 update-environment-membership`
- boto3: `update_environment_membership` (client `cloud9`)
- IAM actions: `cloud9:UpdateEnvironmentMembership`
- Idempotent

Request (`UpdateEnvironmentMembershipRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `environmentId` | string | yes | pattern `^[a-zA-Z0-9]{8,32}$` | The ID of the environment for the environment member whose settings you want to change. |
| `userArn` | string | yes | pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-iso\|aws-iso-b):(iam\|sts)::\d+:(root\|(user\/[\w+=/:,.@-]{1,64}\|federated-user\/[\w+=/:,.@-]{2,32}\|assumed-role\/[\w+=:,.@-]{1,64}\/[\w+=,.@-]{1,64}))$` | The Amazon Resource Name (ARN) of the environment member whose settings you want to change. |
| `permissions` | [MemberPermissions](shapes-1.md#memberpermissions) | yes |  | The replacement type of environment member permissions you want to associate with this environment member. Available values include:<br>- `read-only`: Has read-only access to the environment.<br>- `read-write`: Has read-write access to the environment. |

Response (`UpdateEnvironmentMembershipResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `membership` | [EnvironmentMember](shapes-1.md#environmentmember) |  | Information about the environment member whose settings were changed. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `UpdateEnvironmentMembership`, lines 2952-2968 of the model file, verbatim): UpdateEnvironmentMembership

```json
          {
            "title": "UpdateEnvironmentMembership",
            "documentation": "",
            "input": {
              "environmentId": "8d9967e2f0624182b74e7690ad69ebEX",
              "userArn": "arn:aws:iam::123456789012:user/AnotherDemoUser",
              "permissions": "read-only"
            },
            "output": {
              "membership": {
                "environmentId": "8d9967e2f0624182b74e7690ad69eb31",
                "permissions": "read-only",
                "userArn": "arn:aws:iam::123456789012:user/AnotherDemoUser",
                "userId": "AIDAJ3BA6O2FMJWCWXHEX"
              }
            }
          }
```

## Notes

- Availability: the model description of the service `AWSCloud9WorkspaceManagementService` says "Cloud9 is no longer available to new customers. Existing customers of Cloud9 can continue to use the service as normal. [Learn more"](http://aws.amazon.com/blogs/devops/how-to-migrate-from-aws-cloud9-to-aws-ide-toolkits-or-aws-cloudshell/)".
- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloud9/service/2017-09-23/cloud9-2017-09-23.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_cloud9.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/cloud9/2017-09-23/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/cloud9/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
