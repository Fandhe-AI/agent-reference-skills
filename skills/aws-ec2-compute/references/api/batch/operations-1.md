---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/batch/service/2016-08-10/batch-2016-08-10.json
---

# AWS Batch operations (batch) (part 1/2)

## Signature / Usage

Operations of `batch` (sdkId `Batch`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `CancelJob`

- Cancels a job in an Batch job queue. Jobs that are in a `SUBMITTED`, `PENDING`, or `RUNNABLE` state are cancelled and the job status is updated to `FAILED`.<br>Note:<br>A `PENDING` job is cancelled after all dependency jobs are completed. Therefore, it might take longer than expected to cancel a job in `PENDING` status.<br>When you try to cancel an array parent job in `PENDING`, Batch attempts to cancel all child jobs. The array parent job is cancelled when all child jobs are completed.<br>Jobs that progressed to the `STARTING` or `RUNNING` state aren't cancelled. However, the API operation still succeeds, even if no job is cancelled. These jobs must be terminated with the TerminateJob or TerminateJobs operation.
- HTTP: `POST /v1/canceljob` (success 200)
- CLI: `aws batch cancel-job`
- boto3: `cancel_job` (client `batch`)
- IAM actions: `batch:CancelJob`

Request (`CancelJobRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `jobId` | string | body | yes |  | The Batch job ID of the job to cancel. |
| `reason` | string | body | yes |  | A message to attach to the job that explains the reason for cancelling it. This message is returned by future DescribeJobs operations on the job. It is also recorded in the Batch activity logs.<br>This parameter has a limit of 1024 characters. |

Response (`CancelJobResponse`):

(no members)

Errors: [`ClientException`](shapes-1.md#clientexception), [`ServerException`](shapes-2.md#serverexception)

Example from the model (`smithy.api#examples` of `CancelJob`, lines 1902-1910 of the model file, verbatim): To cancel a job

```json
          {
            "title": "To cancel a job",
            "documentation": "This example cancels a job with the specified job ID.",
            "input": {
              "reason": "Cancelling job.",
              "jobId": "1d828f65-7a4d-42e8-996d-3b900ed59dc4"
            },
            "output": {}
          }
```

### `CancelJobs`

- Cancels up to 50 jobs in an Batch job queue. This is a bulk version of CancelJob. Jobs that are in a `SUBMITTED`, `PENDING`, or `RUNNABLE` state are cancelled and the job status is updated to `FAILED`.<br>Note:<br>A `PENDING` job is cancelled after all dependency jobs are completed. Therefore, it might take longer than expected to cancel a job in `PENDING` status.<br>When you try to cancel an array parent job in `PENDING`, Batch attempts to cancel all child jobs. The array parent job is cancelled when all child jobs are completed.<br>Jobs that progressed to the `STARTING` or `RUNNING` state aren't cancelled. These jobs must be terminated with the TerminateJob or TerminateJobs operation.<br>Batch reports the result for each job individually in the response. Jobs that were processed successfully are reported in the `successful` list. Jobs that encountered errors are reported in the `errors` list. The response returns an HTTP status code of `200` even when some jobs encountered errors, so check the `errors` list. Jobs that can't be found are treated as successfully processed.<br>Important:<br>This operation requires `batch:CancelJob` permission for each job in the request. There is no separate `batch:CancelJobs` IAM action. If a caller's IAM policy grants `batch:CancelJob`, they can use both the singular CancelJob and bulk `CancelJobs` operations.
- HTTP: `POST /v1/canceljobs` (success 200)
- CLI: `aws batch cancel-jobs`
- boto3: `cancel_jobs` (client `batch`)
- IAM actions: `batch:CancelJob`

Request (`CancelJobsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `jobs` | list<string> | body | yes |  | An array of up to 50 Batch job IDs of the jobs to cancel. |
| `reason` | string | body | yes |  | A message to attach to the job that explains the reason for cancelling it. This message is returned by future DescribeJobs operations on the job. It is also recorded in the Batch activity logs.<br>This parameter has a limit of 1024 characters. |

Response (`CancelJobsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `successful` | list<string> | body |  | A list of the job IDs whose cancellation request was accepted. |
| `errors` | list<[CancelJobsErrorDetail](shapes-1.md#canceljobserrordetail)> | body |  | A list of `CancelJobsErrorDetail` items, one for each job that couldn't be cancelled. Each item includes the job ID along with a code and message that describe why the job wasn't cancelled. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`ServerException`](shapes-2.md#serverexception)

Example from the model (`smithy.api#examples` of `CancelJobs`, lines 1970-1992 of the model file, verbatim): To cancel multiple jobs

```json
          {
            "title": "To cancel multiple jobs",
            "documentation": "This example cancels the jobs with the specified job IDs.",
            "input": {
              "jobs": [
                "1d828f65-7a4d-42e8-996d-3b900ed59dc4",
                "b3d0f26e-6d3a-4a5b-9c2e-7f4a1b2c3d4e"
              ],
              "reason": "Cancelling jobs."
            },
            "output": {
              "successful": [
                "1d828f65-7a4d-42e8-996d-3b900ed59dc4"
              ],
              "errors": [
                {
                  "job": "b3d0f26e-6d3a-4a5b-9c2e-7f4a1b2c3d4e",
                  "code": "ServerException",
                  "message": "Failed to read job state. Please retry this job."
                }
              ]
            }
          }
```

### `CreateComputeEnvironment`

- Creates an Batch compute environment. You can create `MANAGED` or `UNMANAGED` compute environments. `MANAGED` compute environments can use Amazon EC2 or Fargate resources. `UNMANAGED` compute environments can only use EC2 resources.<br>In a managed compute environment, Batch manages the capacity and instance types of the compute resources within the environment. This is based on the compute resource specification that you define or the [launch template](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-launch-templates.html) that you specify when you create the compute environment. Either, you can choose to use EC2 On-Demand Instances and EC2 Spot Instances. Or, you can use Fargate and Fargate Spot capacity in your managed compute environment. You can optionally set a maximum price so that Spot Instances only launch when the Spot Instance price is less than a specified percentage of the On-Demand price.<br>In an unmanaged compute environment, you can manage your own EC2 compute resources and have flexibility with how you configure your compute resources. For example, you can use custom AMIs. However, you must verify that each of your AMIs meet the Amazon ECS container instance AMI specification. For more information, see [container instance AMIs](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/container_instance_AMIs.html) in the Amazon Elastic Container Service Developer Guide. After you created your unmanaged compute environment, you can use the DescribeComputeEnvironments operation to find the Amazon ECS cluster that's associated with it. Then, launch your container instances into that Amazon ECS cluster. For more information, see [Launching an Amazon ECS container instance](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/launch_container_instance.html) in the Amazon Elastic Container Service Developer Guide.<br>Note:<br>Batch doesn't automatically upgrade the AMIs in a compute environment after it's created. For more information on how to update a compute environment's AMI, see [Updating compute environments](https://docs.aws.amazon.com/batch/latest/userguide/updating-compute-environments.html) in the Batch User Guide.
- HTTP: `POST /v1/createcomputeenvironment` (success 200)
- CLI: `aws batch create-compute-environment`
- boto3: `create_compute_environment` (client `batch`)
- IAM actions: `batch:CreateComputeEnvironment`, `batch:SetCapacityTags`, `batch:TagResource`, `iam:PassRole`

Request (`CreateComputeEnvironmentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `computeEnvironmentName` | string | body | yes |  | The name for your compute environment. It can be up to 128 characters long. It can contain uppercase and lowercase letters, numbers, hyphens (-), and underscores (\_). |
| `type` | [CEType](shapes-1.md#cetype) | body | yes |  | The type of the compute environment: `MANAGED` or `UNMANAGED`. For more information, see [Compute Environments](https://docs.aws.amazon.com/batch/latest/userguide/compute_environments.html) in the Batch User Guide. |
| `state` | [CEState](shapes-1.md#cestate) | body | no |  | The state of the compute environment. A compute environment must be created in the `ENABLED` state.<br>If the state is `ENABLED`, then the compute environment accepts jobs from a queue and can scale out automatically based on queues.<br>If the state is `ENABLED`, then the Batch scheduler can attempt to place jobs from an associated job queue on the compute resources within the environment. If the compute environment is managed, then it can scale its instances out or in automatically, based on the job queue demand.<br>If the state is `DISABLED`, then the Batch scheduler doesn't attempt to place jobs within the environment. Jobs in a `STARTING` or `RUNNING` state continue to progress normally. Managed compute environments in the `DISABLED` state don't scale out.<br>Note:<br>Compute environments in a `DISABLED` state may continue to incur billing charges, for example, if they have running instances due to jobs that are still executing or a non-zero `minvCpus` setting. To prevent additional charges, disable and delete the compute environment.<br>When an instance is idle, the instance scales down to the `minvCpus` value. However, the instance size doesn't change. For example, consider a `c5.8xlarge` instance with a `minvCpus` value of `4` and a `desiredvCpus` value of `36`. This instance doesn't scale down to a `c5.large` instance. |
| `unmanagedvCpus` | integer | body | no |  | The maximum number of vCPUs for an unmanaged compute environment. This parameter is only used for fair-share scheduling to reserve vCPU capacity for new share identifiers. If this parameter isn't provided for a fair-share job queue, no vCPU capacity is reserved.<br>Note:<br>This parameter is only supported when the `type` parameter is set to `UNMANAGED`. |
| `computeResources` | [ComputeResource](shapes-2.md#computeresource) | body | no |  | Details about the compute resources managed by the compute environment. This parameter is required for managed compute environments. For more information, see [Compute Environments](https://docs.aws.amazon.com/batch/latest/userguide/compute_environments.html) in the Batch User Guide. |
| `serviceRole` | string | body | no |  | The full Amazon Resource Name (ARN) of the IAM role that allows Batch to make calls to other Amazon Web Services services on your behalf. For more information, see [Batch service IAM role](https://docs.aws.amazon.com/batch/latest/userguide/service_IAM_role.html) in the Batch User Guide.<br>Important:<br>If your account already created the Batch service-linked role, that role is used by default for your compute environment unless you specify a different role here. If the Batch service-linked role doesn't exist in your account, and no role is specified here, the service attempts to create the Batch service-linked role in your account.<br>This automatic service-linked role creation only applies to `MANAGED` compute environments. For `UNMANAGED` compute environments, you must explicitly specify a `serviceRole`.<br>If your specified role has a path other than `/`, then you must specify either the full role ARN (recommended) or prefix the role name with the path. For example, if a role with the name `bar` has a path of `/foo/`, specify `/foo/bar` as the role name. For more information, see [Friendly names and paths](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_identifiers.html#identifiers-friendly-names) in the IAM User Guide.<br>Note:<br>Depending on how you created your Batch service role, its ARN might contain the `service-role` path prefix. When you only specify the name of the service role, Batch assumes that your ARN doesn't use the `service-role` path prefix. Because of this, we recommend that you specify the full ARN of your service role when you create compute environments. |
| `tags` | map<string, string> | body | no | length 1..50 | The tags that you apply to the compute environment to help you categorize and organize your resources. Each tag consists of a key and an optional value. For more information, see [Tagging Amazon Web Services Resources](https://docs.aws.amazon.com/general/latest/gr/aws_tagging.html) in Amazon Web Services General Reference.<br>These tags can be updated or removed using the [TagResource](https://docs.aws.amazon.com/batch/latest/APIReference/API_TagResource.html) and [UntagResource](https://docs.aws.amazon.com/batch/latest/APIReference/API_UntagResource.html) API operations. These tags don't propagate to the underlying compute resources. |
| `eksConfiguration` | [EksConfiguration](shapes-1.md#eksconfiguration) | body | no |  | The details for the Amazon EKS cluster that supports the compute environment.<br>Note:<br>To create a compute environment that uses EKS resources, the caller must have permissions to call `eks:DescribeCluster`. Additional Amazon EKS permissions are required for Batch to manage an access entry on the cluster; see [Amazon EKS access entry authentication](https://docs.aws.amazon.com/batch/latest/userguide/eks-access-entries.html) in the Batch User Guide. |
| `context` | string | body | no |  | Reserved. |
| `ecsSettings` | [EcsSettings](shapes-1.md#ecssettings) | body | no |  | The Amazon ECS settings for the compute environment. These settings control CloudWatch Container Insights collection for the compute environment. |

Response (`CreateComputeEnvironmentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `computeEnvironmentName` | string | body |  | The name of the compute environment. It can be up to 128 characters long. It can contain uppercase and lowercase letters, numbers, hyphens (-), and underscores (\_). |
| `computeEnvironmentArn` | string | body |  | The Amazon Resource Name (ARN) of the compute environment. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`ServerException`](shapes-2.md#serverexception)

Example from the model (`smithy.api#examples` of `CreateComputeEnvironment`, lines 3133-3172 of the model file, verbatim): To create a managed EC2 compute environment

```json
          {
            "title": "To create a managed EC2 compute environment",
            "documentation": "This example creates a managed compute environment with specific C4 instance types that are launched on demand. The compute environment is called C4OnDemand.",
            "input": {
              "computeEnvironmentName": "C4OnDemand",
              "state": "ENABLED",
              "type": "MANAGED",
              "computeResources": {
                "subnets": [
                  "subnet-220c0e0a",
                  "subnet-1a95556d",
                  "subnet-978f6dce"
                ],
                "tags": {
                  "Name": "Batch Instance - C4OnDemand"
                },
                "desiredvCpus": 48,
                "minvCpus": 0,
                "instanceTypes": [
                  "c4.large",
                  "c4.xlarge",
                  "c4.2xlarge",
                  "c4.4xlarge",
                  "c4.8xlarge"
                ],
                "securityGroupIds": [
                  "sg-cf5093b2"
                ],
                "instanceRole": "ecsInstanceRole",
                "maxvCpus": 128,
                "type": "EC2",
                "ec2KeyPair": "id_rsa"
              },
              "serviceRole": "arn:aws:iam::012345678910:role/AWSBatchServiceRole"
            },
            "output": {
              "computeEnvironmentName": "C4OnDemand",
              "computeEnvironmentArn": "arn:aws:batch:us-east-1:012345678910:compute-environment/C4OnDemand"
            }
          },
```

Example from the model (`smithy.api#examples` of `CreateComputeEnvironment`, lines 3173-3210 of the model file, verbatim): To create a managed EC2 Spot compute environment

```json
          {
            "title": "To create a managed EC2 Spot compute environment",
            "documentation": "This example creates a managed compute environment with the M4 instance type that is launched when the Spot bid price is at or below 20% of the On-Demand price for the instance type. The compute environment is called M4Spot.",
            "input": {
              "computeEnvironmentName": "M4Spot",
              "state": "ENABLED",
              "type": "MANAGED",
              "computeResources": {
                "subnets": [
                  "subnet-220c0e0a",
                  "subnet-1a95556d",
                  "subnet-978f6dce"
                ],
                "type": "SPOT",
                "spotIamFleetRole": "arn:aws:iam::012345678910:role/aws-ec2-spot-fleet-role",
                "tags": {
                  "Name": "Batch Instance - M4Spot"
                },
                "desiredvCpus": 4,
                "minvCpus": 0,
                "instanceTypes": [
                  "m4"
                ],
                "securityGroupIds": [
                  "sg-cf5093b2"
                ],
                "instanceRole": "ecsInstanceRole",
                "maxvCpus": 128,
                "bidPercentage": 20,
                "ec2KeyPair": "id_rsa"
              },
              "serviceRole": "arn:aws:iam::012345678910:role/AWSBatchServiceRole"
            },
            "output": {
              "computeEnvironmentName": "M4Spot",
              "computeEnvironmentArn": "arn:aws:batch:us-east-1:012345678910:compute-environment/M4Spot"
            }
          },
```

Example from the model (`smithy.api#examples` of `CreateComputeEnvironment`, lines 3211-3252 of the model file, verbatim): To create an ECS Managed Instances compute environment with capacity reservations

```json
          {
            "title": "To create an ECS Managed Instances compute environment with capacity reservations",
            "documentation": "This example creates an ECS Managed Instances compute environment that targets On-Demand Capacity Reservations for predictable capacity.",
            "input": {
              "computeEnvironmentName": "my-reserved-managed-instances-ce",
              "state": "ENABLED",
              "type": "MANAGED",
              "computeResources": {
                "type": "ECS_MANAGED_INSTANCES",
                "maxvCpus": 512,
                "managedInstancesProvider": {
                  "infrastructureRoleArn": "arn:aws:iam::123456789012:role/ecsInfrastructureRole",
                  "instanceLaunchTemplate": {
                    "ec2InstanceProfileArn": "arn:aws:iam::123456789012:instance-profile/ecsInstanceProfile",
                    "networkConfiguration": {
                      "subnets": [
                        "subnet-abcde012",
                        "subnet-bcde012a"
                      ],
                      "securityGroups": [
                        "sg-abcde012"
                      ]
                    },
                    "instanceRequirements": {
                      "allowedInstanceTypes": [
                        "m5.xlarge",
                        "m5.2xlarge"
                      ]
                    },
                    "capacityReservations": {
                      "reservationGroupArn": "arn:aws:ec2:us-east-1:123456789012:capacity-reservation-group/my-reservation-group",
                      "reservationPreference": "RESERVATIONS_FIRST"
                    }
                  }
                }
              }
            },
            "output": {
              "computeEnvironmentName": "my-reserved-managed-instances-ce",
              "computeEnvironmentArn": "arn:aws:batch:us-east-1:123456789012:compute-environment/my-reserved-managed-instances-ce"
            }
          },
```

Example from the model (`smithy.api#examples` of `CreateComputeEnvironment`, lines 3253-3284 of the model file, verbatim): To create an ECS Managed Instances compute environment

```json
          {
            "title": "To create an ECS Managed Instances compute environment",
            "documentation": "This example creates a managed compute environment that uses ECS Managed Instances.",
            "input": {
              "computeEnvironmentName": "my-managed-instances-ce",
              "state": "ENABLED",
              "type": "MANAGED",
              "computeResources": {
                "type": "ECS_MANAGED_INSTANCES",
                "maxvCpus": 256,
                "managedInstancesProvider": {
                  "infrastructureRoleArn": "arn:aws:iam::123456789012:role/ecsInfrastructureRole",
                  "instanceLaunchTemplate": {
                    "ec2InstanceProfileArn": "arn:aws:iam::123456789012:instance-profile/ecsInstanceProfile",
                    "networkConfiguration": {
                      "subnets": [
                        "subnet-abcde012",
                        "subnet-bcde012a"
                      ],
                      "securityGroups": [
                        "sg-abcde012"
                      ]
                    }
                  }
                }
              }
            },
            "output": {
              "computeEnvironmentName": "my-managed-instances-ce",
              "computeEnvironmentArn": "arn:aws:batch:us-east-1:123456789012:compute-environment/my-managed-instances-ce"
            }
          },
```

Example from the model (`smithy.api#examples` of `CreateComputeEnvironment`, lines 3285-3325 of the model file, verbatim): To create an ECS Managed Instances Spot compute environment

```json
          {
            "title": "To create an ECS Managed Instances Spot compute environment",
            "documentation": "This example creates a Spot-backed ECS Managed Instances compute environment constrained to specific instance types.",
            "input": {
              "computeEnvironmentName": "my-spot-managed-instances-ce",
              "state": "ENABLED",
              "type": "MANAGED",
              "computeResources": {
                "type": "ECS_MANAGED_INSTANCES",
                "maxvCpus": 1000,
                "managedInstancesProvider": {
                  "infrastructureRoleArn": "arn:aws:iam::123456789012:role/ecsInfrastructureRole",
                  "instanceLaunchTemplate": {
                    "ec2InstanceProfileArn": "arn:aws:iam::123456789012:instance-profile/ecsInstanceProfile",
                    "networkConfiguration": {
                      "subnets": [
                        "subnet-abcde012",
                        "subnet-bcde012a"
                      ],
                      "securityGroups": [
                        "sg-abcde012"
                      ]
                    },
                    "instanceRequirements": {
                      "allowedInstanceTypes": [
                        "m5.large",
                        "m5.xlarge",
                        "m6i.large",
                        "m6i.xlarge"
                      ]
                    },
                    "capacityOptionType": "SPOT"
                  }
                }
              }
            },
            "output": {
              "computeEnvironmentName": "my-spot-managed-instances-ce",
              "computeEnvironmentArn": "arn:aws:batch:us-east-1:123456789012:compute-environment/my-spot-managed-instances-ce"
            }
          }
```

### `CreateConsumableResource`

- Creates an Batch consumable resource.
- HTTP: `POST /v1/createconsumableresource` (success 200)
- CLI: `aws batch create-consumable-resource`
- boto3: `create_consumable_resource` (client `batch`)
- IAM actions: `batch:CreateConsumableResource`, `batch:TagResource`

Request (`CreateConsumableResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `consumableResourceName` | string | body | yes |  | The name of the consumable resource. Must be unique. |
| `totalQuantity` | long | body | no |  | The total amount of the consumable resource that is available. Must be non-negative. |
| `resourceType` | string | body | no |  | Indicates whether the resource is available to be re-used after a job completes. Can be one of:<br>- `REPLENISHABLE` (default)<br>- `NON_REPLENISHABLE` |
| `tags` | map<string, string> | body | no | length 1..50 | The tags that you apply to the consumable resource to help you categorize and organize your resources. Each tag consists of a key and an optional value. For more information, see [Tagging your Batch resources](https://docs.aws.amazon.com/batch/latest/userguide/using-tags.html). |

Response (`CreateConsumableResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `consumableResourceName` | string | body |  | The name of the consumable resource. |
| `consumableResourceArn` | string | body |  | The Amazon Resource Name (ARN) of the consumable resource. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`ServerException`](shapes-2.md#serverexception)

Example from the model (`smithy.api#examples` of `CreateConsumableResource`, lines 3446-3462 of the model file, verbatim): To create a consumable resource

```json
          {
            "title": "To create a consumable resource",
            "documentation": "Creates a Batch consumable resource.",
            "input": {
              "consumableResourceName": "myConsumableResource",
              "totalQuantity": 123,
              "resourceType": "REPLENISHABLE",
              "tags": {
                "Department": "Engineering",
                "User": "JaneDoe"
              }
            },
            "output": {
              "consumableResourceName": "myConsumableResource",
              "consumableResourceArn": "arn:aws:batch:us-east-1:012345678910:consumable-resource/myConsumableResource"
            }
          }
```

### `CreateJobQueue`

- Creates an Batch job queue. When you create a job queue, you associate one or more compute environments to the queue and assign an order of preference for the compute environments.<br>You also set a priority to the job queue that determines the order that the Batch scheduler places jobs onto its associated compute environments. For example, if a compute environment is associated with more than one job queue, the job queue with a higher priority is given preference for scheduling jobs to that compute environment.
- HTTP: `POST /v1/createjobqueue` (success 200)
- CLI: `aws batch create-job-queue`
- boto3: `create_job_queue` (client `batch`)
- IAM actions: `batch:CreateJobQueue`, `batch:TagResource`

Request (`CreateJobQueueRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `jobQueueName` | string | body | yes |  | The name of the job queue. It can be up to 128 letters long. It can contain uppercase and lowercase letters, numbers, hyphens (-), and underscores (\_). |
| `state` | [JQState](shapes-1.md#jqstate) | body | no |  | The state of the job queue. If the job queue state is `ENABLED`, it is able to accept jobs. If the job queue state is `DISABLED`, new jobs can't be added to the queue, but jobs already in the queue can finish. |
| `schedulingPolicyArn` | string | body | no |  | The Amazon Resource Name (ARN) of the fair-share scheduling policy. Job queues that don't have a fair-share scheduling policy are scheduled in a first-in, first-out (FIFO) model. After a job queue has a fair-share scheduling policy, it can be replaced but can't be removed.<br>The format is `aws:Partition:batch:Region:Account:scheduling-policy/Name`.<br>An example is `aws:aws:batch:us-west-2:123456789012:scheduling-policy/MySchedulingPolicy`.<br>A job queue without a fair-share scheduling policy is scheduled as a FIFO job queue and can't have a fair-share scheduling policy added. Jobs queues with a fair-share scheduling policy can have a maximum of 500 active share identifiers. When the limit has been reached, submissions of any jobs that add a new share identifier fail. |
| `priority` | integer | body | yes |  | The priority of the job queue. Job queues with a higher priority (or a higher integer value for the `priority` parameter) are evaluated first when associated with the same compute environment. Priority is determined in descending order. For example, a job queue with a priority value of `10` is given scheduling preference over a job queue with a priority value of `1`. All of the compute environments must be either EC2 (`EC2` or `SPOT`) or Fargate (`FARGATE` or `FARGATE_SPOT`); EC2 and Fargate compute environments can't be mixed. |
| `computeEnvironmentOrder` | list<[ComputeEnvironmentOrder](shapes-1.md#computeenvironmentorder)> | body | no |  | The set of compute environments mapped to a job queue and their order relative to each other. The job scheduler uses this parameter to determine which compute environment runs a specific job. Compute environments must be in the `VALID` state before you can associate them with a job queue. You can associate up to three compute environments with a job queue. All of the compute environments must be either EC2 (`EC2` or `SPOT`) or Fargate (`FARGATE` or `FARGATE_SPOT`); EC2 and Fargate compute environments can't be mixed.<br>Note:<br>All compute environments that are associated with a job queue must share the same architecture. Batch doesn't support mixing compute environment architecture types in a single job queue. |
| `serviceEnvironmentOrder` | list<[ServiceEnvironmentOrder](shapes-2.md#serviceenvironmentorder)> | body | no |  | A list of service environments that this job queue can use to allocate jobs. All serviceEnvironments must have the same type. A job queue can't have both a serviceEnvironmentOrder and a computeEnvironmentOrder field. |
| `jobQueueType` | [JobQueueType](shapes-1.md#jobqueuetype) | body | no |  | The type of job queue. For service jobs that run on SageMaker Training, this value is `SAGEMAKER_TRAINING`. For regular container jobs, this value is `EKS`, `ECS`, or `ECS_FARGATE` depending on the compute environment. |
| `tags` | map<string, string> | body | no | length 1..50 | The tags that you apply to the job queue to help you categorize and organize your resources. Each tag consists of a key and an optional value. For more information, see [Tagging your Batch resources](https://docs.aws.amazon.com/batch/latest/userguide/using-tags.html) in Batch User Guide. |
| `jobStateTimeLimitActions` | list<[JobStateTimeLimitAction](shapes-1.md#jobstatetimelimitaction)> | body | no |  | The set of actions that Batch performs on jobs that remain at the head of the job queue in the specified state longer than specified times. Batch will perform each action after `maxTimeSeconds` has passed. (Note: The minimum value for maxTimeSeconds is 600 (10 minutes) and its maximum value is 86,400 (24 hours).) |

Response (`CreateJobQueueResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `jobQueueName` | string | body |  | The name of the job queue. |
| `jobQueueArn` | string | body |  | The Amazon Resource Name (ARN) of the job queue. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`ServerException`](shapes-2.md#serverexception)

Example from the model (`smithy.api#examples` of `CreateJobQueue`, lines 3548-3566 of the model file, verbatim): To create a job queue with a single compute environment

```json
          {
            "title": "To create a job queue with a single compute environment",
            "documentation": "This example creates a job queue called LowPriority that uses the M4Spot compute environment.",
            "input": {
              "priority": 1,
              "state": "ENABLED",
              "computeEnvironmentOrder": [
                {
                  "computeEnvironment": "M4Spot",
                  "order": 1
                }
              ],
              "jobQueueName": "LowPriority"
            },
            "output": {
              "jobQueueName": "LowPriority",
              "jobQueueArn": "arn:aws:batch:us-east-1:012345678910:job-queue/LowPriority"
            }
          },
```

Example from the model (`smithy.api#examples` of `CreateJobQueue`, lines 3567-3585 of the model file, verbatim): To create a job queue with an ECS Managed Instances compute environment

```json
          {
            "title": "To create a job queue with an ECS Managed Instances compute environment",
            "documentation": "This example creates a job queue called ManagedInstancesQueue that uses an ECS Managed Instances compute environment.",
            "input": {
              "priority": 10,
              "state": "ENABLED",
              "computeEnvironmentOrder": [
                {
                  "computeEnvironment": "my-managed-instances-ce",
                  "order": 1
                }
              ],
              "jobQueueName": "ManagedInstancesQueue"
            },
            "output": {
              "jobQueueName": "ManagedInstancesQueue",
              "jobQueueArn": "arn:aws:batch:us-east-1:123456789012:job-queue/ManagedInstancesQueue"
            }
          },
```

Example from the model (`smithy.api#examples` of `CreateJobQueue`, lines 3586-3608 of the model file, verbatim): To create a job queue with multiple compute environments

```json
          {
            "title": "To create a job queue with multiple compute environments",
            "documentation": "This example creates a job queue called HighPriority that uses the C4OnDemand compute environment with an order of 1 and the M4Spot compute environment with an order of 2.",
            "input": {
              "priority": 10,
              "state": "ENABLED",
              "computeEnvironmentOrder": [
                {
                  "computeEnvironment": "C4OnDemand",
                  "order": 1
                },
                {
                  "computeEnvironment": "M4Spot",
                  "order": 2
                }
              ],
              "jobQueueName": "HighPriority"
            },
            "output": {
              "jobQueueName": "HighPriority",
              "jobQueueArn": "arn:aws:batch:us-east-1:012345678910:job-queue/HighPriority"
            }
          },
```

Example from the model (`smithy.api#examples` of `CreateJobQueue`, lines 3609-3631 of the model file, verbatim): To create a job queue with On-Demand and Spot ECS Managed Instances compute environments

```json
          {
            "title": "To create a job queue with On-Demand and Spot ECS Managed Instances compute environments",
            "documentation": "This example creates a job queue that uses both On-Demand and Spot ECS Managed Instances compute environments. On-Demand environments must be ordered before Spot environments.",
            "input": {
              "priority": 5,
              "state": "ENABLED",
              "computeEnvironmentOrder": [
                {
                  "computeEnvironment": "my-managed-instances-ce",
                  "order": 1
                },
                {
                  "computeEnvironment": "my-spot-managed-instances-ce",
                  "order": 2
                }
              ],
              "jobQueueName": "ManagedInstancesMixedQueue"
            },
            "output": {
              "jobQueueName": "ManagedInstancesMixedQueue",
              "jobQueueArn": "arn:aws:batch:us-east-1:123456789012:job-queue/ManagedInstancesMixedQueue"
            }
          }
```

### `CreateQuotaShare`

- Creates an Batch quota share. Each quota share operates as a virtual queue with a configured compute capacity, resource sharing strategy, and borrow limits.
- HTTP: `POST /v1/createquotashare` (success 200)
- CLI: `aws batch create-quota-share`
- boto3: `create_quota_share` (client `batch`)
- IAM actions: `batch:CreateQuotaShare`, `batch:TagResource`

Request (`CreateQuotaShareRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `quotaShareName` | string | body | yes |  | The name of the quota share. It can be up to 128 characters long. It can contain uppercase and lowercase letters, numbers, hyphens (-), and underscores (\_). |
| `jobQueue` | string | body | yes |  | The Batch job queue associated with the quota share. This can be the job queue name or ARN. A job queue must be in the `VALID` state before you can associate it with a quota share. |
| `capacityLimits` | list<[QuotaShareCapacityLimit](shapes-1.md#quotasharecapacitylimit)> | body | yes |  | A list that specifies the quantity and type of compute capacity allocated to the quota share. |
| `resourceSharingConfiguration` | [QuotaShareResourceSharingConfiguration](shapes-1.md#quotashareresourcesharingconfiguration) | body | yes |  | Specifies whether a quota share reserves, lends, or both lends and borrows idle compute capacity. |
| `preemptionConfiguration` | [QuotaSharePreemptionConfiguration](shapes-1.md#quotasharepreemptionconfiguration) | body | yes |  | Specifies the preemption behavior for jobs in a quota share. |
| `state` | [QuotaShareState](shapes-1.md#quotasharestate) | body | no |  | The state of the quota share. If the quota share is `ENABLED`, it is able to accept jobs. If the quota share is `DISABLED`, new jobs won't be accepted but jobs already submitted can finish. The default state is `ENABLED`. |
| `tags` | map<string, string> | body | no | length 1..50 | The tags that you apply to the quota share to help you categorize and organize your resources. Each tag consists of a key and an optional value. For more information, see [Tagging your Batch resources](https://docs.aws.amazon.com/batch/latest/userguide/using-tags.html) in Batch User Guide. |

Response (`CreateQuotaShareResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `quotaShareName` | string | body |  | The name of the quota share. |
| `quotaShareArn` | string | body |  | The Amazon Resource Name (ARN) of the quota share. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`ServerException`](shapes-2.md#serverexception)

### `CreateSchedulingPolicy`

- Creates an Batch scheduling policy.
- HTTP: `POST /v1/createschedulingpolicy` (success 200)
- CLI: `aws batch create-scheduling-policy`
- boto3: `create_scheduling_policy` (client `batch`)
- IAM actions: `batch:CreateSchedulingPolicy`, `batch:TagResource`

Request (`CreateSchedulingPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes |  | The name of the fair-share scheduling policy. It can be up to 128 letters long. It can contain uppercase and lowercase letters, numbers, hyphens (-), and underscores (\_). |
| `quotaSharePolicy` | [QuotaSharePolicy](shapes-1.md#quotasharepolicy) | body | no |  | The quota share scheduling policy details. Only one of fairsharePolicy or quotaSharePolicy can be set. Once set, this policy type cannot be removed or changed to a fairSharePolicy. |
| `fairsharePolicy` | [FairsharePolicy](shapes-2.md#fairsharepolicy) | body | no |  | The fair-share scheduling policy details. Only one of fairsharePolicy or quotaSharePolicy can be set. Once set, this policy type cannot be removed or changed to a quotaSharePolicy. |
| `tags` | map<string, string> | body | no | length 1..50 | The tags that you apply to the scheduling policy to help you categorize and organize your resources. Each tag consists of a key and an optional value. For more information, see [Tagging Amazon Web Services Resources](https://docs.aws.amazon.com/general/latest/gr/aws_tagging.html) in Amazon Web Services General Reference.<br>These tags can be updated or removed using the [TagResource](https://docs.aws.amazon.com/batch/latest/APIReference/API_TagResource.html) and [UntagResource](https://docs.aws.amazon.com/batch/latest/APIReference/API_UntagResource.html) API operations. |

Response (`CreateSchedulingPolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `name` | string | body |  | The name of the scheduling policy. |
| `arn` | string | body |  | The Amazon Resource Name (ARN) of the scheduling policy. The format is `aws:Partition:batch:Region:Account:scheduling-policy/Name`. For example, `aws:aws:batch:us-west-2:123456789012:scheduling-policy/MySchedulingPolicy`. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`ServerException`](shapes-2.md#serverexception)

### `CreateServiceEnvironment`

- Creates a service environment for running service jobs. Service environments define capacity limits for specific service types such as SageMaker Training jobs.
- HTTP: `POST /v1/createserviceenvironment` (success 200)
- CLI: `aws batch create-service-environment`
- boto3: `create_service_environment` (client `batch`)
- IAM actions: `batch:CreateServiceEnvironment`, `batch:TagResource`

Request (`CreateServiceEnvironmentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `serviceEnvironmentName` | string | body | yes |  | The name for the service environment. It can be up to 128 characters long and can contain letters, numbers, hyphens (-), and underscores (\_). |
| `serviceEnvironmentType` | [ServiceEnvironmentType](shapes-2.md#serviceenvironmenttype) | body | yes |  | The type of service environment. For SageMaker Training jobs, specify `SAGEMAKER_TRAINING`. |
| `state` | [ServiceEnvironmentState](shapes-2.md#serviceenvironmentstate) | body | no |  | The state of the service environment. Valid values are `ENABLED` and `DISABLED`. The default value is `ENABLED`. |
| `capacityLimits` | list<[CapacityLimit](shapes-1.md#capacitylimit)> | body | yes |  | The capacity limits for the service environment. The number of instances a job consumes is the total number of instances requested in the submit training job request resource configuration. |
| `tags` | map<string, string> | body | no | length 1..50 | The tags that you apply to the service environment to help you categorize and organize your resources. Each tag consists of a key and an optional value. For more information, see [Tagging your Batch resources](https://docs.aws.amazon.com/batch/latest/userguide/using-tags.html). |

Response (`CreateServiceEnvironmentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `serviceEnvironmentName` | string | body |  | The name of the service environment. |
| `serviceEnvironmentArn` | string | body |  | The Amazon Resource Name (ARN) of the service environment. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`ServerException`](shapes-2.md#serverexception)

### `DeleteComputeEnvironment`

- Deletes an Batch compute environment.<br>Before you can delete a compute environment, you must set its state to `DISABLED` with the UpdateComputeEnvironment API operation and disassociate it from any job queues with the UpdateJobQueue API operation. Compute environments that use Fargate resources must terminate all active jobs on that compute environment before deleting the compute environment. If this isn't done, the compute environment enters an invalid state.
- HTTP: `POST /v1/deletecomputeenvironment` (success 200)
- CLI: `aws batch delete-compute-environment`
- boto3: `delete_compute_environment` (client `batch`)
- IAM actions: `batch:DeleteComputeEnvironment`

Request (`DeleteComputeEnvironmentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `computeEnvironment` | string | body | yes |  | The name or Amazon Resource Name (ARN) of the compute environment to delete. |

Response (`DeleteComputeEnvironmentResponse`):

(no members)

Errors: [`ClientException`](shapes-1.md#clientexception), [`ServerException`](shapes-2.md#serverexception)

Example from the model (`smithy.api#examples` of `DeleteComputeEnvironment`, lines 4032-4039 of the model file, verbatim): To delete a compute environment

```json
          {
            "title": "To delete a compute environment",
            "documentation": "This example deletes the P2OnDemand compute environment.",
            "input": {
              "computeEnvironment": "P2OnDemand"
            },
            "output": {}
          }
```

### `DeleteConsumableResource`

- Deletes the specified consumable resource.
- HTTP: `POST /v1/deleteconsumableresource` (success 200)
- CLI: `aws batch delete-consumable-resource`
- boto3: `delete_consumable_resource` (client `batch`)
- IAM actions: `batch:DeleteConsumableResource`

Request (`DeleteConsumableResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `consumableResource` | string | body | yes |  | The name or ARN of the consumable resource that will be deleted. |

Response (`DeleteConsumableResourceResponse`):

(no members)

Errors: [`ClientException`](shapes-1.md#clientexception), [`ServerException`](shapes-2.md#serverexception)

Example from the model (`smithy.api#examples` of `DeleteConsumableResource`, lines 4091-4098 of the model file, verbatim): To delete a consumable resource

```json
          {
            "title": "To delete a consumable resource",
            "documentation": "Deletes the specified consumable resource.",
            "input": {
              "consumableResource": "myConsumableResource"
            },
            "output": {}
          }
```

### `DeleteJobQueue`

- Deletes the specified job queue. You must first disable submissions for a queue with the UpdateJobQueue operation. All jobs in the queue are eventually terminated when you delete a job queue.<br>It's not necessary to disassociate compute environments from a queue before submitting a `DeleteJobQueue` request.
- HTTP: `POST /v1/deletejobqueue` (success 200)
- CLI: `aws batch delete-job-queue`
- boto3: `delete_job_queue` (client `batch`)
- IAM actions: `batch:DeleteJobQueue`

Request (`DeleteJobQueueRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `jobQueue` | string | body | yes |  | The short name or full Amazon Resource Name (ARN) of the queue to delete. |

Response (`DeleteJobQueueResponse`):

(no members)

Errors: [`ClientException`](shapes-1.md#clientexception), [`ServerException`](shapes-2.md#serverexception)

Example from the model (`smithy.api#examples` of `DeleteJobQueue`, lines 4149-4156 of the model file, verbatim): To delete a job queue

```json
          {
            "title": "To delete a job queue",
            "documentation": "This example deletes the GPGPU job queue.",
            "input": {
              "jobQueue": "GPGPU"
            },
            "output": {}
          }
```

### `DeleteQuotaShare`

- Deletes the specified quota share. You must first disable submissions for the share by updating the state to `DISABLED` using the UpdateQuotaShare operation. All jobs in the share are eventually terminated when you delete a quota share.
- HTTP: `POST /v1/deletequotashare` (success 200)
- CLI: `aws batch delete-quota-share`
- boto3: `delete_quota_share` (client `batch`)
- IAM actions: `batch:DeleteQuotaShare`

Request (`DeleteQuotaShareRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `quotaShareArn` | string | body | yes |  | The Amazon Resource Name (ARN) of the quota share. |

Response (`DeleteQuotaShareResponse`):

(no members)

Errors: [`ClientException`](shapes-1.md#clientexception), [`ServerException`](shapes-2.md#serverexception)

### `DeleteSchedulingPolicy`

- Deletes the specified scheduling policy.<br>You can't delete a scheduling policy that's used in any job queues.
- HTTP: `POST /v1/deleteschedulingpolicy` (success 200)
- CLI: `aws batch delete-scheduling-policy`
- boto3: `delete_scheduling_policy` (client `batch`)
- IAM actions: `batch:DeleteSchedulingPolicy`

Request (`DeleteSchedulingPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `arn` | string | body | yes |  | The Amazon Resource Name (ARN) of the scheduling policy to delete. |

Response (`DeleteSchedulingPolicyResponse`):

(no members)

Errors: [`ClientException`](shapes-1.md#clientexception), [`ServerException`](shapes-2.md#serverexception)

### `DeleteServiceEnvironment`

- Deletes a Service environment. Before you can delete a service environment, you must first set its state to `DISABLED` with the `UpdateServiceEnvironment` API operation and disassociate it from any job queues with the `UpdateJobQueue` API operation.
- HTTP: `POST /v1/deleteserviceenvironment` (success 200)
- CLI: `aws batch delete-service-environment`
- boto3: `delete_service_environment` (client `batch`)
- IAM actions: `batch:DeleteServiceEnvironment`

Request (`DeleteServiceEnvironmentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `serviceEnvironment` | string | body | yes |  | The name or ARN of the service environment to delete. |

Response (`DeleteServiceEnvironmentResponse`):

(no members)

Errors: [`ClientException`](shapes-1.md#clientexception), [`ServerException`](shapes-2.md#serverexception)

### `DeregisterJobDefinition`

- Deregisters an Batch job definition. Job definitions are permanently deleted after 180 days.
- HTTP: `POST /v1/deregisterjobdefinition` (success 200)
- CLI: `aws batch deregister-job-definition`
- boto3: `deregister_job_definition` (client `batch`)
- IAM actions: `batch:DeregisterJobDefinition`

Request (`DeregisterJobDefinitionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `jobDefinition` | string | body | yes |  | The name and revision (`name:revision`) or full Amazon Resource Name (ARN) of the job definition to deregister. |

Response (`DeregisterJobDefinitionResponse`):

(no members)

Errors: [`ClientException`](shapes-1.md#clientexception), [`ServerException`](shapes-2.md#serverexception)

Example from the model (`smithy.api#examples` of `DeregisterJobDefinition`, lines 4353-4360 of the model file, verbatim): To deregister a job definition

```json
          {
            "title": "To deregister a job definition",
            "documentation": "This example deregisters a job definition called sleep10.",
            "input": {
              "jobDefinition": "sleep10"
            },
            "output": {}
          }
```

### `DescribeComputeEnvironments`

- Describes one or more of your compute environments.<br>If you're using an unmanaged compute environment, you can use the `DescribeComputeEnvironment` operation to determine the `ecsClusterArn` that you launch your Amazon ECS container instances into.
- HTTP: `POST /v1/describecomputeenvironments` (success 200)
- CLI: `aws batch describe-compute-environments`
- boto3: `describe_compute_environments` (client `batch`)
- IAM actions: `batch:DescribeComputeEnvironments`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `computeEnvironments`, pageSize `maxResults`

Request (`DescribeComputeEnvironmentsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `computeEnvironments` | list<string> | body | no |  | A list of up to 100 compute environment names or full Amazon Resource Name (ARN) entries. |
| `maxResults` | integer | body | no |  | The maximum number of cluster results returned by `DescribeComputeEnvironments` in paginated output. When this parameter is used, `DescribeComputeEnvironments` only returns `maxResults` results in a single page along with a `nextToken` response element. The remaining results of the initial request can be seen by sending another `DescribeComputeEnvironments` request with the returned `nextToken` value. This value can be between 1 and 100. If this parameter isn't used, then `DescribeComputeEnvironments` returns up to 100 results and a `nextToken` value if applicable. |
| `nextToken` | string | body | no |  | The `nextToken` value returned from a previous paginated `DescribeComputeEnvironments` request where `maxResults` was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the `nextToken` value. This value is `null` when there are no more results to return.<br>Note:<br>Treat this token as an opaque identifier that's only used to retrieve the next items in a list and not for other programmatic purposes. |

Response (`DescribeComputeEnvironmentsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `computeEnvironments` | list<[ComputeEnvironmentDetail](shapes-2.md#computeenvironmentdetail)> | body |  | The list of compute environments. |
| `nextToken` | string | body |  | The `nextToken` value to include in a future `DescribeComputeEnvironments` request. When the results of a `DescribeComputeEnvironments` request exceed `maxResults`, this value can be used to retrieve the next page of results. This value is `null` when there are no more results to return. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`ServerException`](shapes-2.md#serverexception)

Example from the model (`smithy.api#examples` of `DescribeComputeEnvironments`, lines 4411-4455 of the model file, verbatim): To describe a compute environment

```json
          {
            "title": "To describe a compute environment",
            "documentation": "This example describes the P2OnDemand compute environment.",
            "input": {
              "computeEnvironments": [
                "P2OnDemand"
              ]
            },
            "output": {
              "computeEnvironments": [
                {
                  "computeEnvironmentName": "P2OnDemand",
                  "computeEnvironmentArn": "arn:aws:batch:us-east-1:012345678910:compute-environment/P2OnDemand",
                  "ecsClusterArn": "arn:aws:ecs:us-east-1:012345678910:cluster/P2OnDemand_Batch_2c06f29d-d1fe-3a49-879d-42394c86effc",
                  "type": "MANAGED",
                  "state": "ENABLED",
                  "status": "VALID",
                  "statusReason": "ComputeEnvironment Healthy",
                  "computeResources": {
                    "type": "EC2",
                    "minvCpus": 0,
                    "maxvCpus": 128,
                    "desiredvCpus": 48,
                    "instanceTypes": [
                      "p2"
                    ],
                    "subnets": [
                      "subnet-220c0e0a",
                      "subnet-1a95556d",
                      "subnet-978f6dce"
                    ],
                    "securityGroupIds": [
                      "sg-cf5093b2"
                    ],
                    "ec2KeyPair": "id_rsa",
                    "instanceRole": "ecsInstanceRole",
                    "tags": {
                      "Name": "Batch Instance - P2OnDemand"
                    }
                  },
                  "serviceRole": "arn:aws:iam::012345678910:role/AWSBatchServiceRole"
                }
              ]
            }
          }
```

### `DescribeConsumableResource`

- Returns a description of the specified consumable resource.
- HTTP: `POST /v1/describeconsumableresource` (success 200)
- CLI: `aws batch describe-consumable-resource`
- boto3: `describe_consumable_resource` (client `batch`)
- IAM actions: `batch:DescribeConsumableResource`

Request (`DescribeConsumableResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `consumableResource` | string | body | yes |  | The name or ARN of the consumable resource whose description will be returned. |

Response (`DescribeConsumableResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `consumableResourceName` | string | body |  | The name of the consumable resource. |
| `consumableResourceArn` | string | body |  | The Amazon Resource Name (ARN) of the consumable resource. |
| `totalQuantity` | long | body |  | The total amount of the consumable resource that is available. |
| `inUseQuantity` | long | body |  | The amount of the consumable resource that is currently in use. |
| `availableQuantity` | long | body |  | The amount of the consumable resource that is currently available to use. |
| `resourceType` | string | body |  | Indicates whether the resource is available to be re-used after a job completes. Can be one of:<br>- `REPLENISHABLE`<br>- `NON_REPLENISHABLE` |
| `createdAt` | long | body |  | The Unix timestamp (in milliseconds) for when the consumable resource was created. |
| `tags` | map<string, string> | body | length 1..50 | The tags that you apply to the consumable resource to help you categorize and organize your resources. Each tag consists of a key and an optional value. For more information, see [Tagging your Batch resources](https://docs.aws.amazon.com/batch/latest/userguide/using-tags.html). |

Errors: [`ClientException`](shapes-1.md#clientexception), [`ServerException`](shapes-2.md#serverexception)

Example from the model (`smithy.api#examples` of `DescribeConsumableResource`, lines 4549-4568 of the model file, verbatim): To get a description of a consumable resource

```json
          {
            "title": "To get a description of a consumable resource",
            "documentation": "Returns a description of the specified consumable resource.",
            "input": {
              "consumableResource": "myConsumableResource"
            },
            "output": {
              "consumableResourceName": "myConsumableResource",
              "consumableResourceArn": "arn:aws:batch:us-east-1:012345678910:consumable-resource/myConsumableResource",
              "totalQuantity": 123,
              "inUseQuantity": 123,
              "availableQuantity": 123,
              "resourceType": "REPLENISHABLE",
              "createdAt": 123,
              "tags": {
                "Department": "Engineering",
                "User": "JaneDoe"
              }
            }
          }
```

### `DescribeJobDefinitions`

- Describes a list of job definitions. You can specify a `status` (such as `ACTIVE`) to only return job definitions that match that status.
- HTTP: `POST /v1/describejobdefinitions` (success 200)
- CLI: `aws batch describe-job-definitions`
- boto3: `describe_job_definitions` (client `batch`)
- IAM actions: `batch:DescribeJobDefinitions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `jobDefinitions`, pageSize `maxResults`

Request (`DescribeJobDefinitionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `jobDefinitions` | list<string> | body | no |  | A list of up to 100 job definitions. Each entry in the list can either be an ARN in the format `arn:aws:batch:${Region}:${Account}:job-definition/${JobDefinitionName}:${Revision}` or a short version using the form `${JobDefinitionName}:${Revision}`. This parameter can't be used with other parameters. |
| `maxResults` | integer | body | no |  | The maximum number of results returned by `DescribeJobDefinitions` in paginated output. When this parameter is used, `DescribeJobDefinitions` only returns `maxResults` results in a single page and a `nextToken` response element. The remaining results of the initial request can be seen by sending another `DescribeJobDefinitions` request with the returned `nextToken` value. This value can be between 1 and 100. If this parameter isn't used, then `DescribeJobDefinitions` returns up to 100 results and a `nextToken` value if applicable. |
| `jobDefinitionName` | string | body | no |  | The name of the job definition to describe. |
| `status` | string | body | no |  | The status used to filter job definitions. |
| `nextToken` | string | body | no |  | The `nextToken` value returned from a previous paginated `DescribeJobDefinitions` request where `maxResults` was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the `nextToken` value. This value is `null` when there are no more results to return.<br>Note:<br>Treat this token as an opaque identifier that's only used to retrieve the next items in a list and not for other programmatic purposes. |

Response (`DescribeJobDefinitionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `jobDefinitions` | list<[JobDefinition](shapes-2.md#jobdefinition)> | body |  | The list of job definitions. |
| `nextToken` | string | body |  | The `nextToken` value to include in a future `DescribeJobDefinitions` request. When the results of a `DescribeJobDefinitions` request exceed `maxResults`, this value can be used to retrieve the next page of results. This value is `null` when there are no more results to return. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`ServerException`](shapes-2.md#serverexception)

Example from the model (`smithy.api#examples` of `DescribeJobDefinitions`, lines 4672-4710 of the model file, verbatim): To describe active job definitions

```json
          {
            "title": "To describe active job definitions",
            "documentation": "This example describes all of your active job definitions.",
            "input": {
              "status": "ACTIVE"
            },
            "output": {
              "jobDefinitions": [
                {
                  "jobDefinitionName": "sleep60",
                  "jobDefinitionArn": "arn:aws:batch:us-east-1:012345678910:job-definition/sleep60:1",
                  "revision": 1,
                  "status": "ACTIVE",
                  "type": "container",
                  "containerProperties": {
                    "image": "busybox",
                    "resourceRequirements": [
                      {
                        "type": "MEMORY",
                        "value": "128"
                      },
                      {
                        "type": "VCPU",
                        "value": "1"
                      }
                    ],
                    "command": [
                      "sleep",
                      "60"
                    ],
                    "volumes": [],
                    "environment": [],
                    "mountPoints": [],
                    "ulimits": []
                  }
                }
              ]
            }
          }
```

### `DescribeJobQueues`

- Describes one or more of your job queues.
- HTTP: `POST /v1/describejobqueues` (success 200)
- CLI: `aws batch describe-job-queues`
- boto3: `describe_job_queues` (client `batch`)
- IAM actions: `batch:DescribeJobQueues`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `jobQueues`, pageSize `maxResults`

Request (`DescribeJobQueuesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `jobQueues` | list<string> | body | no |  | A list of up to 100 queue names or full queue Amazon Resource Name (ARN) entries. |
| `maxResults` | integer | body | no |  | The maximum number of results returned by `DescribeJobQueues` in paginated output. When this parameter is used, `DescribeJobQueues` only returns `maxResults` results in a single page and a `nextToken` response element. The remaining results of the initial request can be seen by sending another `DescribeJobQueues` request with the returned `nextToken` value. This value can be between 1 and 100. If this parameter isn't used, then `DescribeJobQueues` returns up to 100 results and a `nextToken` value if applicable. |
| `nextToken` | string | body | no |  | The `nextToken` value returned from a previous paginated `DescribeJobQueues` request where `maxResults` was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the `nextToken` value. This value is `null` when there are no more results to return.<br>Note:<br>Treat this token as an opaque identifier that's only used to retrieve the next items in a list and not for other programmatic purposes. |

Response (`DescribeJobQueuesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `jobQueues` | list<[JobQueueDetail](shapes-2.md#jobqueuedetail)> | body |  | The list of job queues. |
| `nextToken` | string | body |  | The `nextToken` value to include in a future `DescribeJobQueues` request. When the results of a `DescribeJobQueues` request exceed `maxResults`, this value can be used to retrieve the next page of results. This value is `null` when there are no more results to return. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`ServerException`](shapes-2.md#serverexception)

Example from the model (`smithy.api#examples` of `DescribeJobQueues`, lines 4803-4829 of the model file, verbatim): To describe a job queue

```json
          {
            "title": "To describe a job queue",
            "documentation": "This example describes the HighPriority job queue.",
            "input": {
              "jobQueues": [
                "HighPriority"
              ]
            },
            "output": {
              "jobQueues": [
                {
                  "jobQueueName": "HighPriority",
                  "jobQueueArn": "arn:aws:batch:us-east-1:012345678910:job-queue/HighPriority",
                  "state": "ENABLED",
                  "status": "VALID",
                  "statusReason": "JobQueue Healthy",
                  "priority": 1,
                  "computeEnvironmentOrder": [
                    {
                      "order": 1,
                      "computeEnvironment": "arn:aws:batch:us-east-1:012345678910:compute-environment/C4OnDemand"
                    }
                  ]
                }
              ]
            }
          }
```

### `DescribeJobs`

- Describes a list of Batch jobs.
- HTTP: `POST /v1/describejobs` (success 200)
- CLI: `aws batch describe-jobs`
- boto3: `describe_jobs` (client `batch`)
- IAM actions: `batch:DescribeJobs`

Request (`DescribeJobsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `jobs` | list<string> | body | yes |  | A list of up to 100 job IDs. |

Response (`DescribeJobsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `jobs` | list<[JobDetail](shapes-2.md#jobdetail)> | body |  | The list of jobs. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`ServerException`](shapes-2.md#serverexception)

Example from the model (`smithy.api#examples` of `DescribeJobs`, lines 4910-4949 of the model file, verbatim): To describe a specific job

```json
          {
            "title": "To describe a specific job",
            "documentation": "This example describes a job with the specified job ID.",
            "input": {
              "jobs": [
                "24fa2d7a-64c4-49d2-8b47-f8da4fbde8e9"
              ]
            },
            "output": {
              "jobs": [
                {
                  "jobName": "example",
                  "jobId": "24fa2d7a-64c4-49d2-8b47-f8da4fbde8e9",
                  "jobQueue": "arn:aws:batch:us-east-1:012345678910:job-queue/HighPriority",
                  "status": "SUCCEEDED",
                  "createdAt": 1480460782010,
                  "startedAt": 1480460816500,
                  "stoppedAt": 1480460880699,
                  "dependsOn": [],
                  "jobDefinition": "sleep60",
                  "parameters": {},
                  "container": {
                    "image": "busybox",
                    "vcpus": 1,
                    "memory": 128,
                    "command": [
                      "sleep",
                      "60"
                    ],
                    "volumes": [],
                    "environment": [],
                    "mountPoints": [],
                    "ulimits": [],
                    "exitCode": 0,
                    "containerInstanceArn": "arn:aws:ecs:us-east-1:012345678910:container-instance/5406d7cd-58bd-4b8f-9936-48d7c6b1526c"
                  }
                }
              ]
            }
          }
```

### `DescribeQuotaShare`

- Returns a description of the specified quota share.
- HTTP: `POST /v1/describequotashare` (success 200)
- CLI: `aws batch describe-quota-share`
- boto3: `describe_quota_share` (client `batch`)
- IAM actions: `batch:DescribeQuotaShare`

Request (`DescribeQuotaShareRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `quotaShareArn` | string | body | yes |  | The Amazon Resource Name (ARN) of the quota share. |

Response (`DescribeQuotaShareResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `quotaShareName` | string | body |  | The name of the quota share. |
| `quotaShareArn` | string | body |  | The Amazon Resource Name (ARN) of the quota share. |
| `jobQueueArn` | string | body |  | The ARN of the job queue associated with the quota share. |
| `capacityLimits` | list<[QuotaShareCapacityLimit](shapes-1.md#quotasharecapacitylimit)> | body |  | A list that specifies the quantity and type of compute capacity allocated to the quota share. |
| `resourceSharingConfiguration` | [QuotaShareResourceSharingConfiguration](shapes-1.md#quotashareresourcesharingconfiguration) | body |  | Specifies whether a quota share reserves, lends, or both lends and borrows idle compute capacity. |
| `preemptionConfiguration` | [QuotaSharePreemptionConfiguration](shapes-1.md#quotasharepreemptionconfiguration) | body |  | Specifies the preemption behavior for jobs in a quota share. |
| `state` | [QuotaShareState](shapes-1.md#quotasharestate) | body |  | The state of the quota share. |
| `status` | [QuotaShareStatus](shapes-1.md#quotasharestatus) | body |  | The current status of the quota share. |
| `tags` | map<string, string> | body | length 1..50 | The tags applied to the quota share. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`ServerException`](shapes-2.md#serverexception)

### `DescribeSchedulingPolicies`

- Describes one or more of your scheduling policies.
- HTTP: `POST /v1/describeschedulingpolicies` (success 200)
- CLI: `aws batch describe-scheduling-policies`
- boto3: `describe_scheduling_policies` (client `batch`)
- IAM actions: `batch:DescribeSchedulingPolicies`

Request (`DescribeSchedulingPoliciesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `arns` | list<string> | body | yes |  | A list of up to 100 scheduling policy Amazon Resource Name (ARN) entries. |

Response (`DescribeSchedulingPoliciesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `schedulingPolicies` | list<[SchedulingPolicyDetail](shapes-2.md#schedulingpolicydetail)> | body |  | The list of scheduling policies. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`ServerException`](shapes-2.md#serverexception)

### `DescribeServiceEnvironments`

- Describes one or more of your service environments.
- HTTP: `POST /v1/describeserviceenvironments` (success 200)
- CLI: `aws batch describe-service-environments`
- boto3: `describe_service_environments` (client `batch`)
- IAM actions: `batch:DescribeServiceEnvironments`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `serviceEnvironments`, pageSize `maxResults`

Request (`DescribeServiceEnvironmentsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `serviceEnvironments` | list<string> | body | no |  | An array of service environment names or ARN entries. |
| `maxResults` | integer | body | no |  | The maximum number of results returned by `DescribeServiceEnvironments` in paginated output. When this parameter is used, `DescribeServiceEnvironments` only returns `maxResults` results in a single page and a `nextToken` response element. The remaining results of the initial request can be seen by sending another `DescribeServiceEnvironments` request with the returned `nextToken` value. This value can be between 1 and 100. If this parameter isn't used, then `DescribeServiceEnvironments` returns up to 100 results and a `nextToken` value if applicable. |
| `nextToken` | string | body | no |  | The `nextToken` value returned from a previous paginated `DescribeServiceEnvironments` request where `maxResults` was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the `nextToken` value. This value is `null` when there are no more results to return.<br>Note:<br>Treat this token as an opaque identifier that's only used to retrieve the next items in a list and not for other programmatic purposes. |

Response (`DescribeServiceEnvironmentsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `serviceEnvironments` | list<[ServiceEnvironmentDetail](shapes-2.md#serviceenvironmentdetail)> | body |  | The list of service environments that match the request. |
| `nextToken` | string | body |  | The `nextToken` value to include in a future `DescribeServiceEnvironments` request. When the results of a `DescribeServiceEnvironments` request exceed `maxResults`, this value can be used to retrieve the next page of results. This value is `null` when there are no more results to return. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`ServerException`](shapes-2.md#serverexception)

### `DescribeServiceJob`

- The details of a service job.
- HTTP: `POST /v1/describeservicejob` (success 200)
- CLI: `aws batch describe-service-job`
- boto3: `describe_service_job` (client `batch`)
- IAM actions: `batch:DescribeServiceJob`

Request (`DescribeServiceJobRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `jobId` | string | body | yes |  | The job ID for the service job to describe. |

Response (`DescribeServiceJobResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `attempts` | list<[ServiceJobAttemptDetail](shapes-2.md#servicejobattemptdetail)> | body |  | A list of job attempts associated with the service job. |
| `capacityUsage` | list<[ServiceJobCapacityUsageDetail](shapes-2.md#servicejobcapacityusagedetail)> | body |  | The configured capacity for the service job, such as the number of instances. The number of instances should be the same value as the `serviceRequestPayload.InstanceCount` field. |
| `createdAt` | long | body |  | The Unix timestamp (in milliseconds) for when the service job was created. |
| `isTerminated` | boolean | body |  | Indicates whether the service job has been terminated. |
| `jobArn` | string | body |  | The Amazon Resource Name (ARN) of the service job. |
| `jobId` | string | body |  | The job ID for the service job. |
| `jobName` | string | body |  | The name of the service job. |
| `jobQueue` | string | body |  | The ARN of the job queue that the service job is associated with. |
| `latestAttempt` | [LatestServiceJobAttempt](shapes-2.md#latestservicejobattempt) | body |  | The latest attempt associated with the service job. |
| `retryStrategy` | [ServiceJobRetryStrategy](shapes-2.md#servicejobretrystrategy) | body |  | The retry strategy to use for failed service jobs that are submitted with this service job. |
| `scheduledAt` | long | body |  | The Unix timestamp (in milliseconds) for when the service job was scheduled. This represents when the service job was dispatched to SageMaker and the service job transitioned to the `SCHEDULED` state. |
| `schedulingPriority` | integer | body |  | The scheduling priority of the service job. |
| `serviceRequestPayload` | string | body |  | The request, in JSON, for the service that the `SubmitServiceJob` operation is queueing. |
| `serviceJobType` | [ServiceJobType](shapes-2.md#servicejobtype) | body |  | The type of service job. For SageMaker Training jobs, this value is `SAGEMAKER_TRAINING`. |
| `shareIdentifier` | string | body |  | The share identifier for the service job. This is used for fair-share scheduling. |
| `quotaShareName` | string | body |  | The name of the quota share that the service job is associated with. |
| `preemptionConfiguration` | [ServiceJobPreemptionConfiguration](shapes-2.md#servicejobpreemptionconfiguration) | body |  | Specifies the service job behavior when preempted. |
| `preemptionSummary` | [ServiceJobPreemptionSummary](shapes-2.md#servicejobpreemptionsummary) | body |  | Summarizes the preemptions of the service job. This field appears on a service job when it has been preempted. |
| `startedAt` | long | body |  | The Unix timestamp (in milliseconds) for when the service job was started. |
| `status` | [ServiceJobStatus](shapes-2.md#servicejobstatus) | body |  | The current status of the service job. |
| `statusReason` | string | body |  | A short, human-readable string to provide more details for the current status of the service job. |
| `stoppedAt` | long | body |  | The Unix timestamp (in milliseconds) for when the service job stopped running. |
| `tags` | map<string, string> | body | length 1..50 | The tags that are associated with the service job. Each tag consists of a key and an optional value. For more information, see [Tagging your Batch resources](https://docs.aws.amazon.com/batch/latest/userguide/using-tags.html). |
| `timeoutConfig` | [ServiceJobTimeout](shapes-2.md#servicejobtimeout) | body |  | The timeout configuration for the service job. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`ServerException`](shapes-2.md#serverexception)

### `GetJobQueueSnapshot`

- Provides a snapshot of job queue state, including ordering of `RUNNABLE` jobs, as well as capacity utilization for already dispatched jobs. The first 100 `RUNNABLE` jobs in the job queue are listed in order of dispatch. For job queues with an attached quota-share policy, the first `RUNNABLE` job in each quota share is also listed. Capacity utilization for the job queue is provided, as well as break downs by share for job queues with attached fair-share or quota-share scheduling policies.
- HTTP: `POST /v1/getjobqueuesnapshot` (success 200)
- CLI: `aws batch get-job-queue-snapshot`
- boto3: `get_job_queue_snapshot` (client `batch`)
- IAM actions: `batch:GetJobQueueSnapshot`

Request (`GetJobQueueSnapshotRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `jobQueue` | string | body | yes |  | The job queue’s name or full queue Amazon Resource Name (ARN). |

Response (`GetJobQueueSnapshotResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `frontOfQueue` | [FrontOfQueueDetail](shapes-1.md#frontofqueuedetail) | body |  | The list of the first 100 `RUNNABLE` jobs in each job queue. For first-in-first-out (FIFO) job queues, jobs are ordered based on their submission time. For job queues with an attached fair-share scheduling (FSS) or quota-share policy, jobs are ordered based on their job priority and share usage. |
| `frontOfQuotaShares` | [FrontOfQuotaSharesDetail](shapes-1.md#frontofquotasharesdetail) | body |  | The first `RUNNABLE` job in each quota share. Jobs are ordered based on their job priority and share usage. |
| `queueUtilization` | [QueueSnapshotUtilizationDetail](shapes-1.md#queuesnapshotutilizationdetail) | body |  | The job queue's capacity utilization, including total usage and breakdown per given share. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`ServerException`](shapes-2.md#serverexception)

### `ListConsumableResources`

- Returns a list of Batch consumable resources.
- HTTP: `POST /v1/listconsumableresources` (success 200)
- CLI: `aws batch list-consumable-resources`
- boto3: `list_consumable_resources` (client `batch`)
- IAM actions: `batch:ListConsumableResources`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `consumableResources`, pageSize `maxResults`

Request (`ListConsumableResourcesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `filters` | list<[KeyValuesPair](shapes-1.md#keyvaluespair)> | body | no |  | The filters to apply to the consumable resource list query. If used, only those consumable resources that match the filter are listed. Filter names and values can be:<br>- name: `CONSUMABLE_RESOURCE_NAME`<br>values: case-insensitive matches for the consumable resource name. If a filter value ends with an asterisk (\*), it matches any consumable resource name that begins with the string before the '\*'. |
| `maxResults` | integer | body | no |  | The maximum number of results returned by `ListConsumableResources` in paginated output. When this parameter is used, `ListConsumableResources` only returns `maxResults` results in a single page and a `nextToken` response element. The remaining results of the initial request can be seen by sending another `ListConsumableResources` request with the returned `nextToken` value. This value can be between 1 and 100. If this parameter isn't used, then `ListConsumableResources` returns up to 100 results and a `nextToken` value if applicable. |
| `nextToken` | string | body | no |  | The `nextToken` value returned from a previous paginated `ListConsumableResources` request where `maxResults` was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the `nextToken` value. This value is `null` when there are no more results to return.<br>Note:<br>Treat this token as an opaque identifier that's only used to retrieve the next items in a list and not for other programmatic purposes. |

Response (`ListConsumableResourcesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `consumableResources` | list<[ConsumableResourceSummary](shapes-1.md#consumableresourcesummary)> | body |  | A list of consumable resources that match the request. |
| `nextToken` | string | body |  | The `nextToken` value to include in a future `ListConsumableResources` request. When the results of a `ListConsumableResources` request exceed `maxResults`, this value can be used to retrieve the next page of results. This value is `null` when there are no more results to return. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`ServerException`](shapes-2.md#serverexception)

Example from the model (`smithy.api#examples` of `ListConsumableResources`, lines 8641-8666 of the model file, verbatim): To get a list of a consumable resources

```json
          {
            "title": "To get a list of a consumable resources",
            "documentation": "Returns a list of the consumable resources for your account.",
            "input": {
              "filters": [
                {
                  "name": "CONSUMABLE_RESOURCE_NAME",
                  "values": [
                    "my*"
                  ]
                }
              ],
              "maxResults": 123
            },
            "output": {
              "consumableResources": [
                {
                  "consumableResourceArn": "arn:aws:batch:us-east-1:012345678910:consumable-resource/myConsumableResource",
                  "consumableResourceName": "myConsumableResource",
                  "inUseQuantity": 12,
                  "resourceType": "REPLENISHABLE",
                  "totalQuantity": 123
                }
              ]
            }
          }
```

### `ListJobs`

- Returns a list of Batch jobs.<br>You must specify only one of the following items:<br>- A job queue ID to return a list of jobs in that job queue<br>- A multi-node parallel job ID to return a list of nodes for that job<br>- An array job ID to return a list of the children for that job
- HTTP: `POST /v1/listjobs` (success 200)
- CLI: `aws batch list-jobs`
- boto3: `list_jobs` (client `batch`)
- IAM actions: `batch:ListJobs`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `jobSummaryList`, pageSize `maxResults`

Request (`ListJobsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `jobQueue` | string | body | no |  | The name or full Amazon Resource Name (ARN) of the job queue used to list jobs. |
| `arrayJobId` | string | body | no |  | The job ID for an array job. Specifying an array job ID with this parameter lists all child jobs from within the specified array. |
| `multiNodeJobId` | string | body | no |  | The job ID for a multi-node parallel job. Specifying a multi-node parallel job ID with this parameter lists all nodes that are associated with the specified job. |
| `jobStatus` | [JobStatus](shapes-1.md#jobstatus) | body | no |  | The job status used to filter jobs in the specified queue. If the `filters` parameter is specified, the `jobStatus` parameter is ignored and jobs with any status are returned. The exception is the `SHARE_IDENTIFIER` filter and `jobStatus` can be used together. If you don't specify a status, only `RUNNING` jobs are returned.<br>Note:<br>Array job parents are updated to `PENDING` when any child job is updated to `RUNNABLE` and remain in `PENDING` status while child jobs are running. To view these jobs, filter by `PENDING` status until all child jobs reach a terminal state. |
| `maxResults` | integer | body | no |  | The maximum number of results returned by `ListJobs` in a paginated output. When this parameter is used, `ListJobs` returns up to `maxResults` results in a single page and a `nextToken` response element, if applicable. The remaining results of the initial request can be seen by sending another `ListJobs` request with the returned `nextToken` value.<br>The following outlines key parameters and limitations:<br>- The minimum value is 1.<br>- When `--job-status` is used, Batch returns up to 1000 values.<br>- When `--filters` is used, Batch returns up to 100 values.<br>- If neither parameter is used, then `ListJobs` returns up to 1000 results (jobs that are in the `RUNNING` status) and a `nextToken` value, if applicable. |
| `nextToken` | string | body | no |  | The `nextToken` value returned from a previous paginated `ListJobs` request where `maxResults` was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the `nextToken` value. This value is `null` when there are no more results to return.<br>Note:<br>Treat this token as an opaque identifier that's only used to retrieve the next items in a list and not for other programmatic purposes. |
| `filters` | list<[KeyValuesPair](shapes-1.md#keyvaluespair)> | body | no |  | The filter to apply to the query. Only one filter can be used at a time. When the filter is used, `jobStatus` is ignored with the exception that `SHARE_IDENTIFIER` and `jobStatus` can be used together. The filter doesn't apply to child jobs in an array or multi-node parallel (MNP) jobs. The results are sorted by the `createdAt` field, with the most recent jobs being first.<br>Note:<br>The `SHARE_IDENTIFIER` filter and the `jobStatus` field can be used together to filter results.<br>JOB_NAME<br>The value of the filter is a case-insensitive match for the job name. If the value ends with an asterisk (\*), the filter matches any job name that begins with the string before the '\*'. This corresponds to the `jobName` value. For example, `test1` matches both `Test1` and `test1`, and `test1*` matches both `test1` and `Test10`. When the `JOB_NAME` filter is used, the results are grouped by the job name and version.<br>JOB_DEFINITION<br>The value for the filter is the name or Amazon Resource Name (ARN) of the job definition. This corresponds to the `jobDefinition` value. The value is case sensitive. When the value for the filter is the job definition name, the results include all the jobs that used any revision of that job definition name. If the value ends with an asterisk (\*), the filter matches any job definition name that begins with the string before the '\*'. For example, `jd1` matches only `jd1`, and `jd1*` matches both `jd1` and `jd1A`. The version of the job definition that's used doesn't affect the sort order. When the `JOB_DEFINITION` filter is used and the ARN is used (which is in the form `arn:${Partition}:batch:${Region}:${Account}:job-definition/${JobDefinitionName}:${Revision}`), the results include jobs that used the specified revision of the job definition. Asterisk (\*) isn't supported when the ARN is used.<br>BEFORE_CREATED_AT<br>The value for the filter is the time that's before the job was created. This corresponds to the `createdAt` value. The value is a string representation of the number of milliseconds since 00:00:00 UTC (midnight) on January 1, 1970.<br>AFTER_CREATED_AT<br>The value for the filter is the time that's after the job was created. This corresponds to the `createdAt` value. The value is a string representation of the number of milliseconds since 00:00:00 UTC (midnight) on January 1, 1970.<br>SHARE_IDENTIFIER<br>The value for the filter is the fairshare scheduling share identifier. |

Response (`ListJobsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `jobSummaryList` | list<[JobSummary](shapes-1.md#jobsummary)> | body |  | A list of job summaries that match the request. |
| `nextToken` | string | body |  | The `nextToken` value to include in a future `ListJobs` request. When the results of a `ListJobs` request exceed `maxResults`, this value can be used to retrieve the next page of results. This value is `null` when there are no more results to return. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`ServerException`](shapes-2.md#serverexception)

Example from the model (`smithy.api#examples` of `ListJobs`, lines 8766-8780 of the model file, verbatim): To list running jobs

```json
          {
            "title": "To list running jobs",
            "documentation": "This example lists the running jobs in the HighPriority job queue.",
            "input": {
              "jobQueue": "HighPriority"
            },
            "output": {
              "jobSummaryList": [
                {
                  "jobId": "e66ff5fd-a1ff-4640-b1a2-0b0a142f49bb",
                  "jobName": "example"
                }
              ]
            }
          },
```

Example from the model (`smithy.api#examples` of `ListJobs`, lines 8781-8796 of the model file, verbatim): To list submitted jobs

```json
          {
            "title": "To list submitted jobs",
            "documentation": "This example lists jobs in the HighPriority job queue that are in the SUBMITTED job status.",
            "input": {
              "jobQueue": "HighPriority",
              "jobStatus": "SUBMITTED"
            },
            "output": {
              "jobSummaryList": [
                {
                  "jobId": "68f0c163-fbd4-44e6-9fd1-25b14a434786",
                  "jobName": "example"
                }
              ]
            }
          }
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/batch/service/2016-08-10/batch-2016-08-10.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_batch.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/batch/2016-08-10/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/batch/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
