---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/batch/service/2016-08-10/batch-2016-08-10.json
---

# AWS Batch operations (batch) (part 2/2)

## Signature / Usage

Operations of `batch` (sdkId `Batch`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `ListJobsByConsumableResource`

- Returns a list of Batch jobs that require a specific consumable resource.
- HTTP: `POST /v1/listjobsbyconsumableresource` (success 200)
- CLI: `aws batch list-jobs-by-consumable-resource`
- boto3: `list_jobs_by_consumable_resource` (client `batch`)
- IAM actions: `batch:ListJobsByConsumableResource`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `jobs`, pageSize `maxResults`

Request (`ListJobsByConsumableResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `consumableResource` | string | body | yes |  | The name or ARN of the consumable resource. |
| `filters` | list<[KeyValuesPair](shapes-1.md#keyvaluespair)> | body | no |  | The filters to apply to the job list query. If used, only those jobs requiring the specified consumable resource (`consumableResource`) and that match the value of the filters are listed. The filter names and values can be:<br>- name: `JOB_STATUS`<br>values: `SUBMITTED \| PENDING \| RUNNABLE \| STARTING \| RUNNING \| SUCCEEDED \| FAILED`<br>- name: `JOB_NAME`<br>The values are case-insensitive matches for the job name. If a filter value ends with an asterisk (\*), it matches any job name that begins with the string before the '\*'. |
| `maxResults` | integer | body | no |  | The maximum number of results returned by `ListJobsByConsumableResource` in paginated output. When this parameter is used, `ListJobsByConsumableResource` only returns `maxResults` results in a single page and a `nextToken` response element. The remaining results of the initial request can be seen by sending another `ListJobsByConsumableResource` request with the returned `nextToken` value. This value can be between 1 and 100. If this parameter isn't used, then `ListJobsByConsumableResource` returns up to 100 results and a `nextToken` value if applicable. |
| `nextToken` | string | body | no |  | The `nextToken` value returned from a previous paginated `ListJobsByConsumableResource` request where `maxResults` was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the `nextToken` value. This value is `null` when there are no more results to return.<br>Note:<br>Treat this token as an opaque identifier that's only used to retrieve the next items in a list and not for other programmatic purposes. |

Response (`ListJobsByConsumableResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `jobs` | list<[ListJobsByConsumableResourceSummary](shapes-1.md#listjobsbyconsumableresourcesummary)> | body |  | The list of jobs that require the specified consumable resources. |
| `nextToken` | string | body |  | The `nextToken` value to include in a future `ListJobsByConsumableResource` request. When the results of a `ListJobsByConsumableResource` request exceed `maxResults`, this value can be used to retrieve the next page of results. This value is `null` when there are no more results to return. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`ServerException`](shapes-2.md#serverexception)

Example from the model (`smithy.api#examples` of `ListJobsByConsumableResource`, lines 8830-8866 of the model file, verbatim): To get a list of Batch jobs by consumable resource

```json
          {
            "title": "To get a list of Batch jobs by consumable resource",
            "documentation": "Returns a list of Batch jobs that require a specific consumable resource.",
            "input": {
              "consumableResource": "myConsumableResource",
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
              "jobs": [
                {
                  "consumableResourceProperties": {
                    "consumableResourceList": [
                      {
                        "consumableResource": "myConsumableResource",
                        "quantity": 123
                      }
                    ]
                  },
                  "createdAt": 1480460782010,
                  "jobArn": "arn:aws:batch:us-east-1:012345678910:job/myJob",
                  "jobDefinitionArn": "arn:aws:batch:us-east-1:012345678910:job-definition/myJobDef",
                  "jobName": "myJob",
                  "jobQueueArn": "arn:aws:batch:us-east-1:012345678910:job-queue/myJobQueue",
                  "jobStatus": "PENDING",
                  "quantity": 123
                }
              ]
            }
          }
```

### `ListQuotaShares`

- Returns a list of Batch quota shares associated with a job queue.
- HTTP: `POST /v1/listquotashares` (success 200)
- CLI: `aws batch list-quota-shares`
- boto3: `list_quota_shares` (client `batch`)
- IAM actions: `batch:ListQuotaShares`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `quotaShares`, pageSize `maxResults`

Request (`ListQuotaSharesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `jobQueue` | string | body | yes |  | The name or full Amazon Resource Name (ARN) of the job queue used to list quota shares. |
| `maxResults` | integer | body | no |  | The maximum number of results returned by `ListQuotaShares` in paginated output. When this parameter is used, `ListQuotaShares` only returns `maxResults` results in a single page and a `nextToken` response element. You can see the remaining results of the initial request by sending another `ListQuotaShares` request with the returned `nextToken` value. This value can be between 1 and 100. If this parameter isn't used, `ListQuotaShares` returns up to 100 results and a `nextToken` value if applicable. |
| `nextToken` | string | body | no |  | The `nextToken` value that's returned from a previous paginated `ListQuotaShares` request where `maxResults` was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the `nextToken` value. This value is `null` when there are no more results to return.<br>Note:<br>Treat this token as an opaque identifier that's only used to retrieve the next items in a list and not for other programmatic purposes. |

Response (`ListQuotaSharesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `quotaShares` | list<[QuotaShareDetail](shapes-1.md#quotasharedetail)> | body |  | A list of quota shares that match the request. |
| `nextToken` | string | body |  | The `nextToken` value to include in a future `ListQuotaShares` request. When the results of a `ListQuotaShares` request exceed `maxResults`, this value can be used to retrieve the next page of results. This value is `null` when there are no more results to return. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`ServerException`](shapes-2.md#serverexception)

### `ListSchedulingPolicies`

- Returns a list of Batch scheduling policies.
- HTTP: `POST /v1/listschedulingpolicies` (success 200)
- CLI: `aws batch list-scheduling-policies`
- boto3: `list_scheduling_policies` (client `batch`)
- IAM actions: `batch:ListSchedulingPolicies`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `schedulingPolicies`, pageSize `maxResults`

Request (`ListSchedulingPoliciesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | body | no |  | The maximum number of results that's returned by `ListSchedulingPolicies` in paginated output. When this parameter is used, `ListSchedulingPolicies` only returns `maxResults` results in a single page and a `nextToken` response element. You can see the remaining results of the initial request by sending another `ListSchedulingPolicies` request with the returned `nextToken` value. This value can be between 1 and 100. If this parameter isn't used, `ListSchedulingPolicies` returns up to 100 results and a `nextToken` value if applicable. |
| `nextToken` | string | body | no |  | The `nextToken` value that's returned from a previous paginated `ListSchedulingPolicies` request where `maxResults` was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the `nextToken` value. This value is `null` when there are no more results to return.<br>Note:<br>Treat this token as an opaque identifier that's only used to retrieve the next items in a list and not for other programmatic purposes. |

Response (`ListSchedulingPoliciesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `schedulingPolicies` | list<[SchedulingPolicyListingDetail](shapes-2.md#schedulingpolicylistingdetail)> | body |  | A list of scheduling policies that match the request. |
| `nextToken` | string | body |  | The `nextToken` value to include in a future `ListSchedulingPolicies` request. When the results of a `ListSchedulingPolicies` request exceed `maxResults`, this value can be used to retrieve the next page of results. This value is `null` when there are no more results to return. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`ServerException`](shapes-2.md#serverexception)

### `ListServiceJobs`

- Returns a list of service jobs for a specified job queue.
- HTTP: `POST /v1/listservicejobs` (success 200)
- CLI: `aws batch list-service-jobs`
- boto3: `list_service_jobs` (client `batch`)
- IAM actions: `batch:ListServiceJobs`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `jobSummaryList`, pageSize `maxResults`

Request (`ListServiceJobsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `jobQueue` | string | body | no |  | The name or ARN of the job queue with which to list service jobs. |
| `jobStatus` | [ServiceJobStatus](shapes-2.md#servicejobstatus) | body | no |  | The job status used to filter service jobs in the specified queue. If the `filters` parameter is specified, the `jobStatus` parameter is ignored and jobs with any status are returned. The exceptions are the `SHARE_IDENTIFIER` filter and `QUOTA_SHARE_NAME` filter, which can be used with `jobStatus`. If you don't specify a status, only `RUNNING` jobs are returned.<br>Note:<br>The `SHARE_IDENTIFIER` filter or `QUOTA_SHARE_NAME` filter can be used with the `jobStatus` field to filter results. |
| `maxResults` | integer | body | no |  | The maximum number of results returned by `ListServiceJobs` in paginated output. When this parameter is used, `ListServiceJobs` only returns `maxResults` results in a single page and a `nextToken` response element. The remaining results of the initial request can be seen by sending another `ListServiceJobs` request with the returned `nextToken` value. This value can be between 1 and 100. If this parameter isn't used, then `ListServiceJobs` returns up to 100 results and a `nextToken` value if applicable. |
| `nextToken` | string | body | no |  | The `nextToken` value returned from a previous paginated `ListServiceJobs` request where `maxResults` was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the `nextToken` value. This value is `null` when there are no more results to return.<br>Note:<br>Treat this token as an opaque identifier that's only used to retrieve the next items in a list and not for other programmatic purposes. |
| `filters` | list<[KeyValuesPair](shapes-1.md#keyvaluespair)> | body | no |  | The filter to apply to the query. Only one filter can be used at a time. When the filter is used, `jobStatus` is ignored with the exception that `SHARE_IDENTIFIER` or `QUOTA_SHARE_NAME` and `jobStatus` can be used together. The results are sorted by the `createdAt` field, with the most recent jobs being first.<br>Note:<br>The `SHARE_IDENTIFIER` or `QUOTA_SHARE_NAME` filter and the `jobStatus` field can be used together to filter results.<br>JOB_NAME<br>The value of the filter is a case-insensitive match for the job name. If the value ends with an asterisk (\*), the filter matches any job name that begins with the string before the '\*'. This corresponds to the `jobName` value. For example, `test1` matches both `Test1` and `test1`, and `test1*` matches both `test1` and `Test10`. When the `JOB_NAME` filter is used, the results are grouped by the job name and version.<br>BEFORE_CREATED_AT<br>The value for the filter is the time that's before the job was created. This corresponds to the `createdAt` value. The value is a string representation of the number of milliseconds since 00:00:00 UTC (midnight) on January 1, 1970.<br>AFTER_CREATED_AT<br>The value for the filter is the time that's after the job was created. This corresponds to the `createdAt` value. The value is a string representation of the number of milliseconds since 00:00:00 UTC (midnight) on January 1, 1970.<br>SHARE_IDENTIFIER<br>The value for the filter is the fairshare scheduling share identifier.<br>QUOTA_SHARE_NAME<br>The value for the filter is the quota management share name. |

Response (`ListServiceJobsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `jobSummaryList` | list<[ServiceJobSummary](shapes-2.md#servicejobsummary)> | body |  | A list of service job summaries. |
| `nextToken` | string | body |  | The `nextToken` value to include in a future `ListServiceJobs` request. When the results of a `ListServiceJobs` request exceed `maxResults`, this value can be used to retrieve the next page of results. This value is `null` when there are no more results to return. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`ServerException`](shapes-2.md#serverexception)

### `ListTagsForResource`

- Lists the tags for an Batch resource. Batch resources that support tags are compute environments, jobs, job definitions, job queues, and scheduling policies. ARNs for child jobs of array and multi-node parallel (MNP) jobs aren't supported.
- HTTP: `GET /v1/tags/{resourceArn}` (success 200)
- CLI: `aws batch list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `batch`)
- IAM actions: `batch:ListTagsForResource`

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes |  | The Amazon Resource Name (ARN) that identifies the resource that tags are listed for. Batch resources that support tags are compute environments, jobs, job definitions, job queues, and scheduling policies. ARNs for child jobs of array and multi-node parallel (MNP) jobs aren't supported. |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tags` | map<string, string> | body | length 1..50 | The tags for the resource. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`ServerException`](shapes-2.md#serverexception)

Example from the model (`smithy.api#examples` of `ListTagsForResource`, lines 9377-9390 of the model file, verbatim): ListTagsForResource Example

```json
          {
            "title": "ListTagsForResource Example",
            "documentation": "This demonstrates calling the ListTagsForResource action.",
            "input": {
              "resourceArn": "arn:aws:batch:us-east-1:123456789012:job-definition/sleep30:1"
            },
            "output": {
              "tags": {
                "Stage": "Alpha",
                "Department": "Engineering",
                "User": "JaneDoe"
              }
            }
          }
```

### `RegisterJobDefinition`

- Registers an Batch job definition.
- HTTP: `POST /v1/registerjobdefinition` (success 200)
- CLI: `aws batch register-job-definition`
- boto3: `register_job_definition` (client `batch`)
- IAM actions: `batch:RegisterJobDefinition`, `batch:TagResource`, `iam:PassRole`

Request (`RegisterJobDefinitionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `jobDefinitionName` | string | body | yes |  | The name of the job definition to register. It can be up to 128 letters long. It can contain uppercase and lowercase letters, numbers, hyphens (-), and underscores (\_). |
| `type` | [JobDefinitionType](shapes-1.md#jobdefinitiontype) | body | yes |  | The type of job definition. For more information about multi-node parallel jobs, see [Creating a multi-node parallel job definition](https://docs.aws.amazon.com/batch/latest/userguide/multi-node-job-def.html) in the Batch User Guide.<br>- If the value is `container`, then one of the following is required: `containerProperties`, `ecsProperties`, or `eksProperties`.<br>- If the value is `multinode`, then `nodeProperties` is required.<br>Note:<br>If the job is run on Fargate resources, then `multinode` isn't supported. |
| `parameters` | map<string, string> | body | no |  | Default parameter substitution placeholders to set in the job definition. Parameters are specified as a key-value pair mapping. Parameters in a `SubmitJob` request override any corresponding parameter defaults from the job definition. |
| `schedulingPriority` | integer | body | no |  | The scheduling priority for jobs that are submitted with this job definition. This only affects jobs in job queues with a fair-share policy. Jobs with a higher scheduling priority are scheduled before jobs with a lower scheduling priority.<br>The minimum supported value is 0 and the maximum supported value is 9999. |
| `containerProperties` | [ContainerProperties](shapes-2.md#containerproperties) | body | no |  | An object with properties specific to Amazon ECS-based single-node container-based jobs. If the job definition's `type` parameter is `container`, then you must specify either `containerProperties` or `nodeProperties`. This must not be specified for Amazon EKS-based job definitions.<br>Note:<br>If the job runs on Fargate resources, then you must not specify `nodeProperties`. We recommend `ecsProperties`, which supports both single-container and multi-container jobs. `containerProperties` is also supported for single-container jobs. For more information, see [Multi-container jobs](https://docs.aws.amazon.com/batch/latest/userguide/multi-container-jobs.html) in the Batch User Guide. |
| `nodeProperties` | [NodeProperties](shapes-2.md#nodeproperties) | body | no |  | An object with properties specific to multi-node parallel jobs. If you specify node properties for a job, it becomes a multi-node parallel job. For more information, see [Multi-node Parallel Jobs](https://docs.aws.amazon.com/batch/latest/userguide/multi-node-parallel-jobs.html) in the Batch User Guide.<br>Note:<br>If the job runs on Fargate resources, then you must not specify `nodeProperties`. We recommend `ecsProperties`, which supports both single-container and multi-container jobs. `containerProperties` is also supported for single-container jobs.<br>Note:<br>If the job runs on Amazon EKS resources, then you must not specify `nodeProperties`. |
| `retryStrategy` | [RetryStrategy](shapes-1.md#retrystrategy) | body | no |  | The retry strategy to use for failed jobs that are submitted with this job definition. Any retry strategy that's specified during a SubmitJob operation overrides the retry strategy defined here. If a job is terminated due to a timeout, it isn't retried. |
| `propagateTags` | boolean | body | no |  | Specifies whether to propagate the tags from the job or job definition to the corresponding Amazon ECS task. If no value is specified, the tags are not propagated. Tags can only be propagated to the tasks during task creation. For tags with the same name, job tags are given priority over job definitions tags. If the total number of combined tags from the job and job definition is over 50, the job is moved to the `FAILED` state.<br>Note:<br>If the job runs on Amazon EKS resources, then you must not specify `propagateTags`. |
| `timeout` | [JobTimeout](shapes-1.md#jobtimeout) | body | no |  | The timeout configuration for jobs that are submitted with this job definition, after which Batch terminates your jobs if they have not finished. If a job is terminated due to a timeout, it isn't retried. The minimum value for the timeout is 60 seconds. Any timeout configuration that's specified during a SubmitJob operation overrides the timeout configuration defined here. For more information, see [Job Timeouts](https://docs.aws.amazon.com/batch/latest/userguide/job_timeouts.html) in the Batch User Guide. |
| `tags` | map<string, string> | body | no | length 1..50 | The tags that you apply to the job definition to help you categorize and organize your resources. Each tag consists of a key and an optional value. For more information, see [Tagging Amazon Web Services Resources](https://docs.aws.amazon.com/batch/latest/userguide/using-tags.html) in Batch User Guide. |
| `platformCapabilities` | list<[PlatformCapability](shapes-1.md#platformcapability)> | body | no |  | The platform capabilities required by the job definition. If no value is specified, it defaults to `EC2`. To run the job on Fargate resources, specify `FARGATE`. To run the job on Amazon ECS Managed Instances, specify `MANAGED_INSTANCES`.<br>Jobs with the `MANAGED_INSTANCES` platform capability must use `ecsProperties` (not `containerProperties`) and do not support multi-node parallel jobs.<br>Note:<br>If the job runs on Amazon EKS resources, then you must not specify `platformCapabilities`. |
| `eksProperties` | [EksProperties](shapes-1.md#eksproperties) | body | no |  | An object with properties that are specific to Amazon EKS-based jobs. This must not be specified for Amazon ECS based job definitions. |
| `ecsProperties` | [EcsProperties](shapes-2.md#ecsproperties) | body | no |  | An object with properties that are specific to Amazon ECS-based jobs. This must not be specified for Amazon EKS-based job definitions. |
| `consumableResourceProperties` | [ConsumableResourceProperties](shapes-1.md#consumableresourceproperties) | body | no |  | Contains a list of consumable resources required by the job. |

Response (`RegisterJobDefinitionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `jobDefinitionName` | string | body |  | The name of the job definition. |
| `jobDefinitionArn` | string | body |  | The Amazon Resource Name (ARN) of the job definition. |
| `revision` | integer | body |  | The revision of the job definition. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`ServerException`](shapes-2.md#serverexception)

Example from the model (`smithy.api#examples` of `RegisterJobDefinition`, lines 10371-10404 of the model file, verbatim): RegisterJobDefinition with tags

```json
          {
            "title": "RegisterJobDefinition with tags",
            "documentation": "This demonstrates calling the RegisterJobDefinition action, including tags.",
            "input": {
              "jobDefinitionName": "sleep30",
              "type": "container",
              "containerProperties": {
                "image": "busybox",
                "command": [
                  "sleep",
                  "30"
                ],
                "resourceRequirements": [
                  {
                    "type": "MEMORY",
                    "value": "128"
                  },
                  {
                    "type": "VCPU",
                    "value": "1"
                  }
                ]
              },
              "tags": {
                "Department": "Engineering",
                "User": "JaneDoe"
              }
            },
            "output": {
              "jobDefinitionName": "sleep30",
              "jobDefinitionArn": "arn:aws:batch:us-east-1:012345678910:job-definition/sleep30:1",
              "revision": 1
            }
          },
```

Example from the model (`smithy.api#examples` of `RegisterJobDefinition`, lines 10405-10450 of the model file, verbatim): To register a GPU job definition on ECS Managed Instances

```json
          {
            "title": "To register a GPU job definition on ECS Managed Instances",
            "documentation": "This example registers a job definition that requests GPU resources on ECS Managed Instances.",
            "input": {
              "jobDefinitionName": "my-gpu-managed-instances-job-def",
              "type": "container",
              "platformCapabilities": [
                "MANAGED_INSTANCES"
              ],
              "ecsProperties": {
                "taskProperties": [
                  {
                    "containers": [
                      {
                        "image": "123456789012.dkr.ecr.us-east-1.amazonaws.com/my-gpu-image:latest",
                        "name": "main",
                        "command": [
                          "nvidia-smi"
                        ],
                        "resourceRequirements": [
                          {
                            "type": "VCPU",
                            "value": "4"
                          },
                          {
                            "type": "MEMORY",
                            "value": "16384"
                          },
                          {
                            "type": "GPU",
                            "value": "1"
                          }
                        ]
                      }
                    ],
                    "executionRoleArn": "arn:aws:iam::123456789012:role/ecsTaskExecutionRole"
                  }
                ]
              }
            },
            "output": {
              "jobDefinitionName": "my-gpu-managed-instances-job-def",
              "jobDefinitionArn": "arn:aws:batch:us-east-1:123456789012:job-definition/my-gpu-managed-instances-job-def:1",
              "revision": 1
            }
          },
```

Example from the model (`smithy.api#examples` of `RegisterJobDefinition`, lines 10451-10480 of the model file, verbatim): To register a job definition

```json
          {
            "title": "To register a job definition",
            "documentation": "This example registers a job definition for a simple container job.",
            "input": {
              "containerProperties": {
                "image": "busybox",
                "command": [
                  "sleep",
                  "10"
                ],
                "resourceRequirements": [
                  {
                    "type": "MEMORY",
                    "value": "128"
                  },
                  {
                    "type": "VCPU",
                    "value": "1"
                  }
                ]
              },
              "type": "container",
              "jobDefinitionName": "sleep10"
            },
            "output": {
              "jobDefinitionName": "sleep10",
              "jobDefinitionArn": "arn:aws:batch:us-east-1:012345678910:job-definition/sleep10:1",
              "revision": 1
            }
          },
```

Example from the model (`smithy.api#examples` of `RegisterJobDefinition`, lines 10481-10523 of the model file, verbatim): To register a job definition on ECS Managed Instances

```json
          {
            "title": "To register a job definition on ECS Managed Instances",
            "documentation": "This example registers a job definition that runs on ECS Managed Instances using ecsProperties with the MANAGED_INSTANCES platform capability.",
            "input": {
              "jobDefinitionName": "my-managed-instances-job-def",
              "type": "container",
              "platformCapabilities": [
                "MANAGED_INSTANCES"
              ],
              "ecsProperties": {
                "taskProperties": [
                  {
                    "containers": [
                      {
                        "image": "public.ecr.aws/amazonlinux/amazonlinux:2023",
                        "name": "main",
                        "command": [
                          "echo",
                          "hello managed instances"
                        ],
                        "resourceRequirements": [
                          {
                            "type": "VCPU",
                            "value": "1"
                          },
                          {
                            "type": "MEMORY",
                            "value": "1024"
                          }
                        ]
                      }
                    ],
                    "executionRoleArn": "arn:aws:iam::123456789012:role/ecsTaskExecutionRole"
                  }
                ]
              }
            },
            "output": {
              "jobDefinitionName": "my-managed-instances-job-def",
              "jobDefinitionArn": "arn:aws:batch:us-east-1:123456789012:job-definition/my-managed-instances-job-def:1",
              "revision": 1
            }
          },
```

Example from the model (`smithy.api#examples` of `RegisterJobDefinition`, lines 10524-10586 of the model file, verbatim): To register a multi-container job definition on ECS Managed Instances

```json
          {
            "title": "To register a multi-container job definition on ECS Managed Instances",
            "documentation": "This example registers a job definition with a main container and a sidecar logging container on ECS Managed Instances.",
            "input": {
              "jobDefinitionName": "my-sidecar-managed-instances-job-def",
              "type": "container",
              "platformCapabilities": [
                "MANAGED_INSTANCES"
              ],
              "ecsProperties": {
                "taskProperties": [
                  {
                    "containers": [
                      {
                        "image": "public.ecr.aws/amazonlinux/amazonlinux:2023",
                        "name": "main",
                        "command": [
                          "echo",
                          "processing data"
                        ],
                        "essential": true,
                        "resourceRequirements": [
                          {
                            "type": "VCPU",
                            "value": "2"
                          },
                          {
                            "type": "MEMORY",
                            "value": "4096"
                          }
                        ]
                      },
                      {
                        "image": "public.ecr.aws/amazonlinux/amazonlinux:2023",
                        "name": "sidecar",
                        "command": [
                          "echo",
                          "logging sidecar"
                        ],
                        "essential": false,
                        "resourceRequirements": [
                          {
                            "type": "VCPU",
                            "value": "1"
                          },
                          {
                            "type": "MEMORY",
                            "value": "512"
                          }
                        ]
                      }
                    ],
                    "executionRoleArn": "arn:aws:iam::123456789012:role/ecsTaskExecutionRole"
                  }
                ]
              }
            },
            "output": {
              "jobDefinitionName": "my-sidecar-managed-instances-job-def",
              "jobDefinitionArn": "arn:aws:batch:us-east-1:123456789012:job-definition/my-sidecar-managed-instances-job-def:1",
              "revision": 1
            }
          }
```

### `SubmitJob`

- Submits an Batch job from a job definition. Parameters that are specified during SubmitJob override parameters defined in the job definition. vCPU and memory requirements that are specified in the `resourceRequirements` objects in the job definition are the exception. They can't be overridden this way using the `memory` and `vcpus` parameters. Rather, you must specify updates to job definition parameters in a `resourceRequirements` object that's included in the `containerOverrides` parameter.<br>Note:<br>Job queues with a scheduling policy are limited to 500 active share identifiers at a time.<br>Important:<br>Jobs that run on Fargate resources can't be guaranteed to run for more than 14 days. This is because, after 14 days, Fargate resources might become unavailable and job might be terminated.
- HTTP: `POST /v1/submitjob` (success 200)
- CLI: `aws batch submit-job`
- boto3: `submit_job` (client `batch`)
- IAM actions: `batch:SubmitJob`, `batch:TagResource`

Request (`SubmitJobRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `jobName` | string | body | yes |  | The name of the job. It can be up to 128 letters long. The first character must be alphanumeric, can contain uppercase and lowercase letters, numbers, hyphens (-), and underscores (\_). |
| `jobQueue` | string | body | yes |  | The job queue where the job is submitted. You can specify either the name or the Amazon Resource Name (ARN) of the queue. |
| `shareIdentifier` | string | body | no |  | The share identifier for the job. Don't specify this parameter if the job queue doesn't have a fair-share scheduling policy. If the job queue has a fair-share scheduling policy, then this parameter must be specified.<br>This string is limited to 255 alphanumeric characters, and can be followed by an asterisk (\*). |
| `schedulingPriorityOverride` | integer | body | no |  | The scheduling priority for the job. This only affects jobs in job queues with a fair-share policy. Jobs with a higher scheduling priority are scheduled before jobs with a lower scheduling priority. This overrides any scheduling priority in the job definition and works only within a single share identifier.<br>The minimum supported value is 0 and the maximum supported value is 9999. |
| `arrayProperties` | [ArrayProperties](shapes-1.md#arrayproperties) | body | no |  | The array properties for the submitted job, such as the size of the array. The array size can be between 2 and 10,000. If you specify array properties for a job, it becomes an array job. For more information, see [Array Jobs](https://docs.aws.amazon.com/batch/latest/userguide/array_jobs.html) in the Batch User Guide. |
| `dependsOn` | list<[JobDependency](shapes-1.md#jobdependency)> | body | no |  | A list of dependencies for the job. A job can depend upon a maximum of 20 jobs. You can specify a `SEQUENTIAL` type dependency without specifying a job ID for array jobs so that each child array job completes sequentially, starting at index 0. You can also specify an `N_TO_N` type dependency with a job ID for array jobs. In that case, each index child of this job must wait for the corresponding index child of each dependency to complete before it can begin. |
| `jobDefinition` | string | body | yes |  | The job definition used by this job. This value can be one of `definition-name`, `definition-name:revision`, or the Amazon Resource Name (ARN) for the job definition, with or without the revision (`arn:aws:batch:region:account:job-definition/definition-name:revision`, or `arn:aws:batch:region:account:job-definition/definition-name`).<br>If the revision is not specified, then the latest active revision is used. |
| `parameters` | map<string, string> | body | no |  | Additional parameters passed to the job that replace parameter substitution placeholders that are set in the job definition. Parameters are specified as a key and value pair mapping. Parameters in a `SubmitJob` request override any corresponding parameter defaults from the job definition. |
| `containerOverrides` | [ContainerOverrides](shapes-1.md#containeroverrides) | body | no |  | An object with properties that override the defaults for the job definition that specify the name of a container in the specified job definition and the overrides it should receive. You can override the default command for a container, which is specified in the job definition or the Docker image, with a `command` override. You can also override existing environment variables on a container or add new environment variables to it with an `environment` override. |
| `nodeOverrides` | [NodeOverrides](shapes-2.md#nodeoverrides) | body | no |  | A list of node overrides in JSON format that specify the node range to target and the container overrides for that node range.<br>Note:<br>This parameter isn't applicable to jobs that are running on Fargate resources; use `containerOverrides` instead. |
| `retryStrategy` | [RetryStrategy](shapes-1.md#retrystrategy) | body | no |  | The retry strategy to use for failed jobs from this SubmitJob operation. When a retry strategy is specified here, it overrides the retry strategy defined in the job definition. |
| `propagateTags` | boolean | body | no |  | Specifies whether to propagate the tags from the job or job definition to the corresponding Amazon ECS task. If no value is specified, the tags aren't propagated. Tags can only be propagated to the tasks during task creation. For tags with the same name, job tags are given priority over job definitions tags. If the total number of combined tags from the job and job definition is over 50, the job is moved to the `FAILED` state. When specified, this overrides the tag propagation setting in the job definition. |
| `timeout` | [JobTimeout](shapes-1.md#jobtimeout) | body | no |  | The timeout configuration for this SubmitJob operation. You can specify a timeout duration after which Batch terminates your jobs if they haven't finished. If a job is terminated due to a timeout, it isn't retried. The minimum value for the timeout is 60 seconds. This configuration overrides any timeout configuration specified in the job definition. For array jobs, child jobs have the same timeout configuration as the parent job. For more information, see [Job Timeouts](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/job_timeouts.html) in the Amazon Elastic Container Service Developer Guide. |
| `tags` | map<string, string> | body | no | length 1..50 | The tags that you apply to the job request to help you categorize and organize your resources. Each tag consists of a key and an optional value. For more information, see [Tagging Amazon Web Services Resources](https://docs.aws.amazon.com/general/latest/gr/aws_tagging.html) in Amazon Web Services General Reference. |
| `eksPropertiesOverride` | [EksPropertiesOverride](shapes-1.md#ekspropertiesoverride) | body | no |  | An object, with properties that override defaults for the job definition, can only be specified for jobs that are run on Amazon EKS resources. |
| `ecsPropertiesOverride` | [EcsPropertiesOverride](shapes-2.md#ecspropertiesoverride) | body | no |  | An object, with properties that override defaults for the job definition, can only be specified for jobs that are run on Amazon ECS resources. |
| `consumableResourcePropertiesOverride` | [ConsumableResourceProperties](shapes-1.md#consumableresourceproperties) | body | no |  | An object that contains overrides for the consumable resources of a job. |

Response (`SubmitJobResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `jobArn` | string | body |  | The Amazon Resource Name (ARN) for the job. |
| `jobName` | string | body |  | The name of the job. |
| `jobId` | string | body |  | The unique identifier for the job. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`ServerException`](shapes-2.md#serverexception)

Example from the model (`smithy.api#examples` of `SubmitJob`, lines 11666-11678 of the model file, verbatim): To submit a job to a queue

```json
          {
            "title": "To submit a job to a queue",
            "documentation": "This example submits a simple container job called example to the HighPriority job queue.",
            "input": {
              "jobName": "example",
              "jobQueue": "HighPriority",
              "jobDefinition": "sleep60"
            },
            "output": {
              "jobName": "example",
              "jobId": "876da822-4198-45f2-a252-6cea32512ea8"
            }
          }
```

### `SubmitServiceJob`

- Submits a service job to a specified job queue to run on SageMaker AI. A service job is a unit of work that you submit to Batch for execution on SageMaker AI.
- HTTP: `POST /v1/submitservicejob` (success 200)
- CLI: `aws batch submit-service-job`
- boto3: `submit_service_job` (client `batch`)
- IAM actions: `batch:SubmitServiceJob`, `batch:TagResource`, `iam:PassRole`

Request (`SubmitServiceJobRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `jobName` | string | body | yes |  | The name of the service job. It can be up to 128 characters long. It can contain uppercase and lowercase letters, numbers, hyphens (-), and underscores (\_). |
| `jobQueue` | string | body | yes |  | The job queue into which the service job is submitted. You can specify either the name or the ARN of the queue. The job queue must have the type `SAGEMAKER_TRAINING`. |
| `retryStrategy` | [ServiceJobRetryStrategy](shapes-2.md#servicejobretrystrategy) | body | no |  | The retry strategy to use for failed service jobs that are submitted with this service job request. |
| `schedulingPriority` | integer | body | no |  | The scheduling priority of the service job. Valid values are integers between 0 and 9999. |
| `serviceRequestPayload` | string | body | yes |  | The request, in JSON, for the service that the SubmitServiceJob operation is queueing. |
| `serviceJobType` | [ServiceJobType](shapes-2.md#servicejobtype) | body | yes |  | The type of service job. For SageMaker Training jobs, specify `SAGEMAKER_TRAINING`. |
| `shareIdentifier` | string | body | no |  | The share identifier for the service job. Don't specify this parameter if the job queue doesn't have a fair-share scheduling policy. If the job queue has a fair-share scheduling policy, then this parameter must be specified. |
| `quotaShareName` | string | body | no |  | The quota share for the service job. Don't specify this parameter if the job queue doesn't have a quota share scheduling policy. If the job queue has a quota share scheduling policy, then this parameter must be specified. |
| `preemptionConfiguration` | [ServiceJobPreemptionConfiguration](shapes-2.md#servicejobpreemptionconfiguration) | body | no |  | Specifies the service job behavior when preempted. |
| `timeoutConfig` | [ServiceJobTimeout](shapes-2.md#servicejobtimeout) | body | no |  | The timeout configuration for the service job. If none is specified, Batch defers to the default timeout of the underlying service handling the job. |
| `tags` | map<string, string> | body | no | length 1..50 | The tags that you apply to the service job request. Each tag consists of a key and an optional value. For more information, see [Tagging your Batch resources](https://docs.aws.amazon.com/batch/latest/userguide/using-tags.html). |
| `clientToken` | string | body | no | length 1..64 | A unique identifier for the request. This token is used to ensure idempotency of requests. If this parameter is specified and two submit requests with identical payloads and `clientToken`s are received, these requests are considered the same request and the second request is rejected. |

Response (`SubmitServiceJobResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `jobArn` | string | body |  | The Amazon Resource Name (ARN) for the service job. |
| `jobName` | string | body |  | The name of the service job. |
| `jobId` | string | body |  | The unique identifier for the service job. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`ServerException`](shapes-2.md#serverexception)

### `TagResource`

- Associates the specified tags to a resource with the specified `resourceArn`. If existing tags on a resource aren't specified in the request parameters, they aren't changed. When a resource is deleted, the tags that are associated with that resource are deleted as well. Batch resources that support tags are compute environments, jobs, job definitions, job queues, and scheduling policies. ARNs for child jobs of array and multi-node parallel (MNP) jobs aren't supported.
- HTTP: `POST /v1/tags/{resourceArn}` (success 200)
- CLI: `aws batch tag-resource`
- boto3: `tag_resource` (client `batch`)
- IAM actions: `batch:TagResource`

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the resource that tags are added to. Batch resources that support tags are compute environments, jobs, job definitions, job queues, and scheduling policies. ARNs for child jobs of array and multi-node parallel (MNP) jobs aren't supported. |
| `tags` | map<string, string> | body | yes | length 1..50 | The tags that you apply to the resource to help you categorize and organize your resources. Each tag consists of a key and an optional value. For more information, see [Tagging Amazon Web Services Resources](https://docs.aws.amazon.com/general/latest/gr/aws_tagging.html) in Amazon Web Services General Reference. |

Response (`TagResourceResponse`):

(no members)

Errors: [`ClientException`](shapes-1.md#clientexception), [`ServerException`](shapes-2.md#serverexception)

Example from the model (`smithy.api#examples` of `TagResource`, lines 12018-12028 of the model file, verbatim): TagResource Example

```json
          {
            "title": "TagResource Example",
            "documentation": "This demonstrates calling the TagResource action.",
            "input": {
              "resourceArn": "arn:aws:batch:us-east-1:123456789012:job-definition/sleep30:1",
              "tags": {
                "Stage": "Alpha"
              }
            },
            "output": {}
          }
```

### `TerminateJob`

- Terminates a job in a job queue. Jobs that are in the `STARTING` or `RUNNING` state are terminated, which causes them to transition to `FAILED`. Jobs that have not progressed to the `STARTING` state are cancelled.
- HTTP: `POST /v1/terminatejob` (success 200)
- CLI: `aws batch terminate-job`
- boto3: `terminate_job` (client `batch`)
- IAM actions: `batch:TerminateJob`

Request (`TerminateJobRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `jobId` | string | body | yes |  | The Batch job ID of the job to terminate. |
| `reason` | string | body | yes |  | A message to attach to the job that explains the reason for terminating it. This message is returned by future DescribeJobs operations on the job. It is also recorded in the Batch activity logs.<br>This parameter has a limit of 1024 characters. |

Response (`TerminateJobResponse`):

(no members)

Errors: [`ClientException`](shapes-1.md#clientexception), [`ServerException`](shapes-2.md#serverexception)

Example from the model (`smithy.api#examples` of `TerminateJob`, lines 12463-12471 of the model file, verbatim): To terminate a job

```json
          {
            "title": "To terminate a job",
            "documentation": "This example terminates a job with the specified job ID.",
            "input": {
              "reason": "Terminating job.",
              "jobId": "61e743ed-35e4-48da-b2de-5c8333821c84"
            },
            "output": {}
          }
```

### `TerminateJobs`

- Terminates up to 50 jobs in a job queue. This is a bulk version of TerminateJob. Jobs that are in the `STARTING` or `RUNNING` state are terminated, which causes them to transition to `FAILED`. Jobs that have not progressed to the `STARTING` state are cancelled.<br>Batch reports the result for each job individually in the response. Jobs that were processed successfully are reported in the `successful` list. Jobs that encountered errors are reported in the `errors` list. The response returns an HTTP status code of `200` even when some jobs encountered errors, so check the `errors` list. Jobs that can't be found are treated as successfully processed.<br>Important:<br>This operation requires `batch:TerminateJob` permission for each job in the request. There is no separate `batch:TerminateJobs` IAM action. If a caller's IAM policy grants `batch:TerminateJob`, they can use both the singular TerminateJob and bulk `TerminateJobs` operations.
- HTTP: `POST /v1/terminatejobs` (success 200)
- CLI: `aws batch terminate-jobs`
- boto3: `terminate_jobs` (client `batch`)
- IAM actions: `batch:TerminateJob`

Request (`TerminateJobsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `jobs` | list<string> | body | yes |  | An array of up to 50 Batch job IDs of the jobs to terminate. |
| `reason` | string | body | yes |  | A message to attach to the job that explains the reason for terminating it. This message is returned by future DescribeJobs operations on the job. It is also recorded in the Batch activity logs.<br>This parameter has a limit of 1024 characters. |

Response (`TerminateJobsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `successful` | list<string> | body |  | A list of the job IDs whose termination request was accepted. |
| `errors` | list<[TerminateJobsErrorDetail](shapes-2.md#terminatejobserrordetail)> | body |  | A list of `TerminateJobsErrorDetail` items, one for each job that couldn't be terminated. Each item includes the job ID along with a code and message that describe why the job wasn't terminated. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`ServerException`](shapes-2.md#serverexception)

Example from the model (`smithy.api#examples` of `TerminateJobs`, lines 12531-12553 of the model file, verbatim): To terminate multiple jobs

```json
          {
            "title": "To terminate multiple jobs",
            "documentation": "This example terminates the jobs with the specified job IDs.",
            "input": {
              "jobs": [
                "61e743ed-35e4-48da-b2de-5c8333821c84",
                "b3d0f26e-6d3a-4a5b-9c2e-7f4a1b2c3d4e"
              ],
              "reason": "Terminating jobs."
            },
            "output": {
              "successful": [
                "61e743ed-35e4-48da-b2de-5c8333821c84"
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

### `TerminateServiceJob`

- Terminates a service job in a job queue.
- HTTP: `POST /v1/terminateservicejob` (success 200)
- CLI: `aws batch terminate-service-job`
- boto3: `terminate_service_job` (client `batch`)
- IAM actions: `batch:TerminateServiceJob`

Request (`TerminateServiceJobRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `jobId` | string | body | yes |  | The service job ID of the service job to terminate. |
| `reason` | string | body | yes |  | A message to attach to the service job that explains the reason for terminating it. This message is returned by `DescribeServiceJob` operations on the service job. |

Response (`TerminateServiceJobResponse`):

(no members)

Errors: [`ClientException`](shapes-1.md#clientexception), [`ServerException`](shapes-2.md#serverexception)

### `TerminateServiceJobs`

- Terminates up to 50 service jobs in a job queue. This is a bulk version of TerminateServiceJob.<br>Batch reports the result for each service job individually in the response. Service jobs that were processed successfully are reported in the `successful` list. Service jobs that encountered errors are reported in the `errors` list. The response returns an HTTP status code of `200` even when some service jobs encountered errors, so check the `errors` list. Service jobs that can't be found are treated as successfully processed.<br>Important:<br>This operation requires `batch:TerminateServiceJob` permission for each service job in the request. There is no separate `batch:TerminateServiceJobs` IAM action. If a caller's IAM policy grants `batch:TerminateServiceJob`, they can use both the singular `TerminateServiceJob` and bulk `TerminateServiceJobs` operations.
- HTTP: `POST /v1/terminateservicejobs` (success 200)
- CLI: `aws batch terminate-service-jobs`
- boto3: `terminate_service_jobs` (client `batch`)
- IAM actions: `batch:TerminateServiceJob`

Request (`TerminateServiceJobsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `jobs` | list<string> | body | yes |  | An array of up to 50 service job IDs of the service jobs to terminate. |
| `reason` | string | body | yes |  | A message to attach to the service job that explains the reason for terminating it. This message is returned by `DescribeServiceJob` operations on the service job. |

Response (`TerminateServiceJobsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `successful` | list<string> | body |  | A list of the service job IDs whose termination request was accepted. |
| `errors` | list<[TerminateServiceJobsErrorDetail](shapes-2.md#terminateservicejobserrordetail)> | body |  | A list of `TerminateServiceJobsErrorDetail` items, one for each service job that couldn't be terminated. Each item includes the service job ID along with a code and message that describe why the service job wasn't terminated. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`ServerException`](shapes-2.md#serverexception)

Example from the model (`smithy.api#examples` of `TerminateServiceJobs`, lines 12725-12747 of the model file, verbatim): To terminate multiple service jobs

```json
          {
            "title": "To terminate multiple service jobs",
            "documentation": "This example terminates the specified service jobs with a reason.",
            "input": {
              "jobs": [
                "a4d6c728-8ee8-4c65-8e2a-9a5e8f4b7c3d",
                "b3d0f26e-6d3a-4a5b-9c2e-7f4a1b2c3d4e"
              ],
              "reason": "Job terminated by user request"
            },
            "output": {
              "successful": [
                "a4d6c728-8ee8-4c65-8e2a-9a5e8f4b7c3d"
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

### `UntagResource`

- Deletes specified tags from an Batch resource.
- HTTP: `DELETE /v1/tags/{resourceArn}` (success 200)
- CLI: `aws batch untag-resource`
- boto3: `untag_resource` (client `batch`)
- IAM actions: `batch:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the resource from which to delete tags. Batch resources that support tags are compute environments, jobs, job definitions, job queues, and scheduling policies. ARNs for child jobs of array and multi-node parallel (MNP) jobs aren't supported. |
| `tagKeys` | list<string> | query `tagKeys` | yes | length 1..50 | The keys of the tags to be removed. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`ClientException`](shapes-1.md#clientexception), [`ServerException`](shapes-2.md#serverexception)

Example from the model (`smithy.api#examples` of `UntagResource`, lines 12937-12947 of the model file, verbatim): UntagResource Example

```json
          {
            "title": "UntagResource Example",
            "documentation": "This demonstrates calling the UntagResource action.",
            "input": {
              "resourceArn": "arn:aws:batch:us-east-1:123456789012:job-definition/sleep30:1",
              "tagKeys": [
                "Stage"
              ]
            },
            "output": {}
          }
```

### `UpdateComputeEnvironment`

- Updates an Batch compute environment.
- HTTP: `POST /v1/updatecomputeenvironment` (success 200)
- CLI: `aws batch update-compute-environment`
- boto3: `update_compute_environment` (client `batch`)
- IAM actions: `batch:SetCapacityTags`, `batch:UpdateComputeEnvironment`, `iam:PassRole`

Request (`UpdateComputeEnvironmentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `computeEnvironment` | string | body | yes |  | The name or full Amazon Resource Name (ARN) of the compute environment to update. |
| `state` | [CEState](shapes-1.md#cestate) | body | no |  | The state of the compute environment. Compute environments in the `ENABLED` state can accept jobs from a queue and scale in or out automatically based on the workload demand of its associated queues.<br>If the state is `ENABLED`, then the Batch scheduler can attempt to place jobs from an associated job queue on the compute resources within the environment. If the compute environment is managed, then it can scale its instances out or in automatically, based on the job queue demand.<br>If the state is `DISABLED`, then the Batch scheduler doesn't attempt to place jobs within the environment. Jobs in a `STARTING` or `RUNNING` state continue to progress normally. Managed compute environments in the `DISABLED` state don't scale out.<br>Note:<br>Compute environments in a `DISABLED` state may continue to incur billing charges, for example, if they have running instances due to jobs that are still executing or a non-zero `minvCpus` setting. To prevent additional charges, disable and delete the compute environment.<br>When an instance is idle, the instance scales down to the `minvCpus` value. However, the instance size doesn't change. For example, consider a `c5.8xlarge` instance with a `minvCpus` value of `4` and a `desiredvCpus` value of `36`. This instance doesn't scale down to a `c5.large` instance. |
| `unmanagedvCpus` | integer | body | no |  | The maximum number of vCPUs expected to be used for an unmanaged compute environment. Don't specify this parameter for a managed compute environment. This parameter is only used for fair-share scheduling to reserve vCPU capacity for new share identifiers. If this parameter isn't provided for a fair-share job queue, no vCPU capacity is reserved. |
| `computeResources` | [ComputeResourceUpdate](shapes-2.md#computeresourceupdate) | body | no |  | Details of the compute resources managed by the compute environment. Required for a managed compute environment. For more information, see [Compute Environments](https://docs.aws.amazon.com/batch/latest/userguide/compute_environments.html) in the Batch User Guide. |
| `serviceRole` | string | body | no |  | The full Amazon Resource Name (ARN) of the IAM role that allows Batch to make calls to other Amazon Web Services services on your behalf. For more information, see [Batch service IAM role](https://docs.aws.amazon.com/batch/latest/userguide/service_IAM_role.html) in the Batch User Guide.<br>Important:<br>If the compute environment has a service-linked role, it can't be changed to use a regular IAM role. Likewise, if the compute environment has a regular IAM role, it can't be changed to use a service-linked role. To update the parameters for the compute environment that require an infrastructure update to change, the AWSServiceRoleForBatch service-linked role must be used. For more information, see [Updating compute environments](https://docs.aws.amazon.com/batch/latest/userguide/updating-compute-environments.html) in the Batch User Guide.<br>If your specified role has a path other than `/`, then you must either specify the full role ARN (recommended) or prefix the role name with the path.<br>Note:<br>Depending on how you created your Batch service role, its ARN might contain the `service-role` path prefix. When you only specify the name of the service role, Batch assumes that your ARN doesn't use the `service-role` path prefix. Because of this, we recommend that you specify the full ARN of your service role when you create compute environments. |
| `updatePolicy` | [UpdatePolicy](shapes-2.md#updatepolicy) | body | no |  | Specifies the updated infrastructure update policy for the compute environment. For more information about infrastructure updates, see [Updating compute environments](https://docs.aws.amazon.com/batch/latest/userguide/updating-compute-environments.html) in the Batch User Guide. |
| `context` | string | body | no |  | Reserved. |
| `ecsSettings` | [EcsSettings](shapes-1.md#ecssettings) | body | no |  | The Amazon ECS settings for the compute environment. These settings control CloudWatch Container Insights collection for the compute environment. |
| `eksConfiguration` | [EksConfigurationUpdate](shapes-1.md#eksconfigurationupdate) | body | no |  | Updates the Amazon EKS configuration for the compute environment. Only specify this parameter if the compute environment's `containerOrchestrationType` is `EKS`. Currently, the `accessEntry` setting is the only Amazon EKS configuration that you can change after the compute environment is created. For more information, see [Amazon EKS access entry authentication](https://docs.aws.amazon.com/batch/latest/userguide/eks-access-entries.html) in the Batch User Guide. |

Response (`UpdateComputeEnvironmentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `computeEnvironmentName` | string | body |  | The name of the compute environment. It can be up to 128 characters long. It can contain uppercase and lowercase letters, numbers, hyphens (-), and underscores (\_). |
| `computeEnvironmentArn` | string | body |  | The Amazon Resource Name (ARN) of the compute environment. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`ServerException`](shapes-2.md#serverexception)

Example from the model (`smithy.api#examples` of `UpdateComputeEnvironment`, lines 13008-13019 of the model file, verbatim): To update a compute environment

```json
          {
            "title": "To update a compute environment",
            "documentation": "This example disables the P2OnDemand compute environment so it can be deleted.",
            "input": {
              "computeEnvironment": "P2OnDemand",
              "state": "DISABLED"
            },
            "output": {
              "computeEnvironmentName": "P2OnDemand",
              "computeEnvironmentArn": "arn:aws:batch:us-east-1:012345678910:compute-environment/P2OnDemand"
            }
          }
```

### `UpdateConsumableResource`

- Updates a consumable resource.
- HTTP: `POST /v1/updateconsumableresource` (success 200)
- CLI: `aws batch update-consumable-resource`
- boto3: `update_consumable_resource` (client `batch`)
- IAM actions: `batch:UpdateConsumableResource`

Request (`UpdateConsumableResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `consumableResource` | string | body | yes |  | The name or ARN of the consumable resource to be updated. |
| `operation` | string | body | no |  | Indicates how the quantity of the consumable resource will be updated. Must be one of:<br>- `SET`<br>Sets the quantity of the resource to the value specified by the `quantity` parameter.<br>- `ADD`<br>Increases the quantity of the resource by the value specified by the `quantity` parameter.<br>- `REMOVE`<br>Reduces the quantity of the resource by the value specified by the `quantity` parameter. |
| `quantity` | long | body | no |  | The change in the total quantity of the consumable resource. The `operation` parameter determines whether the value specified here will be the new total quantity, or the amount by which the total quantity will be increased or reduced. Must be a non-negative value. |
| `clientToken` | string | body | no | length 1..64 | If this parameter is specified and two update requests with identical payloads and `clientToken`s are received, these requests are considered the same request. Both requests will succeed, but the update will only happen once. A `clientToken` is valid for 8 hours. |

Response (`UpdateConsumableResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `consumableResourceName` | string | body |  | The name of the consumable resource to be updated. |
| `consumableResourceArn` | string | body |  | The Amazon Resource Name (ARN) of the consumable resource. |
| `totalQuantity` | long | body |  | The total amount of the consumable resource that is available. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`ServerException`](shapes-2.md#serverexception)

Example from the model (`smithy.api#examples` of `UpdateConsumableResource`, lines 13132-13145 of the model file, verbatim): To update a consumable resource

```json
          {
            "title": "To update a consumable resource",
            "documentation": "Updates a consumable resource.",
            "input": {
              "consumableResource": "myConsumableResource",
              "operation": "ADD",
              "quantity": 12
            },
            "output": {
              "consumableResourceName": "myConsumableResource",
              "consumableResourceArn": "arn:aws:batch:us-east-1:012345678910:consumable-resource/myConsumableResource",
              "totalQuantity": 135
            }
          }
```

### `UpdateJobQueue`

- Updates a job queue.
- HTTP: `POST /v1/updatejobqueue` (success 200)
- CLI: `aws batch update-job-queue`
- boto3: `update_job_queue` (client `batch`)
- IAM actions: `batch:UpdateJobQueue`

Request (`UpdateJobQueueRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `jobQueue` | string | body | yes |  | The name or the Amazon Resource Name (ARN) of the job queue. |
| `state` | [JQState](shapes-1.md#jqstate) | body | no |  | Describes the queue's ability to accept new jobs. If the job queue state is `ENABLED`, it can accept jobs. If the job queue state is `DISABLED`, new jobs can't be added to the queue, but jobs already in the queue can finish. |
| `schedulingPolicyArn` | string | body | no |  | Amazon Resource Name (ARN) of the fair-share scheduling policy. Once a job queue is created, the fair-share scheduling policy can be replaced but not removed. The format is `aws:Partition:batch:Region:Account:scheduling-policy/Name`. For example, `aws:aws:batch:us-west-2:123456789012:scheduling-policy/MySchedulingPolicy`. |
| `priority` | integer | body | no |  | The priority of the job queue. Job queues with a higher priority (or a higher integer value for the `priority` parameter) are evaluated first when associated with the same compute environment. Priority is determined in descending order. For example, a job queue with a priority value of `10` is given scheduling preference over a job queue with a priority value of `1`. All of the compute environments must be either EC2 (`EC2` or `SPOT`) or Fargate (`FARGATE` or `FARGATE_SPOT`). EC2 and Fargate compute environments can't be mixed. |
| `computeEnvironmentOrder` | list<[ComputeEnvironmentOrder](shapes-1.md#computeenvironmentorder)> | body | no |  | Details the set of compute environments mapped to a job queue and their order relative to each other. This is one of the parameters used by the job scheduler to determine which compute environment runs a given job. Compute environments must be in the `VALID` state before you can associate them with a job queue. All of the compute environments must be either EC2 (`EC2` or `SPOT`) or Fargate (`FARGATE` or `FARGATE_SPOT`). EC2 and Fargate compute environments can't be mixed.<br>Note:<br>All compute environments that are associated with a job queue must share the same architecture. Batch doesn't support mixing compute environment architecture types in a single job queue. |
| `serviceEnvironmentOrder` | list<[ServiceEnvironmentOrder](shapes-2.md#serviceenvironmentorder)> | body | no |  | The order of the service environment associated with the job queue. Job queues with a higher priority are evaluated first when associated with the same service environment. |
| `jobStateTimeLimitActions` | list<[JobStateTimeLimitAction](shapes-1.md#jobstatetimelimitaction)> | body | no |  | The set of actions that Batch perform on jobs that remain at the head of the job queue in the specified state longer than specified times. Batch will perform each action after `maxTimeSeconds` has passed. (Note: The minimum value for maxTimeSeconds is 600 (10 minutes) and its maximum value is 86,400 (24 hours).) |

Response (`UpdateJobQueueResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `jobQueueName` | string | body |  | The name of the job queue. |
| `jobQueueArn` | string | body |  | The Amazon Resource Name (ARN) of the job queue. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`ServerException`](shapes-2.md#serverexception)

Example from the model (`smithy.api#examples` of `UpdateJobQueue`, lines 13238-13249 of the model file, verbatim): To update a job queue

```json
          {
            "title": "To update a job queue",
            "documentation": "This example disables a job queue so that it can be deleted.",
            "input": {
              "state": "DISABLED",
              "jobQueue": "GPGPU"
            },
            "output": {
              "jobQueueName": "GPGPU",
              "jobQueueArn": "arn:aws:batch:us-east-1:012345678910:job-queue/GPGPU"
            }
          }
```

### `UpdateQuotaShare`

- Updates a quota share.
- HTTP: `POST /v1/updatequotashare` (success 200)
- CLI: `aws batch update-quota-share`
- boto3: `update_quota_share` (client `batch`)
- IAM actions: `batch:UpdateQuotaShare`

Request (`UpdateQuotaShareRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `quotaShareArn` | string | body | yes |  | The Amazon Resource Name (ARN) of the quota share to update. |
| `capacityLimits` | list<[QuotaShareCapacityLimit](shapes-1.md#quotasharecapacitylimit)> | body | no |  | A list that specifies the quantity and type of compute capacity allocated to the quota share. |
| `resourceSharingConfiguration` | [QuotaShareResourceSharingConfiguration](shapes-1.md#quotashareresourcesharingconfiguration) | body | no |  | Specifies whether a quota share reserves, lends, or both lends and borrows idle compute capacity. |
| `preemptionConfiguration` | [QuotaSharePreemptionConfiguration](shapes-1.md#quotasharepreemptionconfiguration) | body | no |  | Specifies the preemption behavior for jobs in a quota share. |
| `state` | [QuotaShareState](shapes-1.md#quotasharestate) | body | no |  | The state of the quota share. If the quota share is `ENABLED`, it is able to accept jobs. If the quota share is `DISABLED`, new jobs won't be accepted but jobs already submitted can finish. |

Response (`UpdateQuotaShareResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `quotaShareName` | string | body |  | The name of the quota share. |
| `quotaShareArn` | string | body |  | The Amazon Resource Name (ARN) of the quota share. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`ServerException`](shapes-2.md#serverexception)

### `UpdateSchedulingPolicy`

- Updates a scheduling policy.
- HTTP: `POST /v1/updateschedulingpolicy` (success 200)
- CLI: `aws batch update-scheduling-policy`
- boto3: `update_scheduling_policy` (client `batch`)
- IAM actions: `batch:UpdateSchedulingPolicy`

Request (`UpdateSchedulingPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `arn` | string | body | yes |  | The Amazon Resource Name (ARN) of the scheduling policy to update. |
| `quotaSharePolicy` | [QuotaSharePolicy](shapes-1.md#quotasharepolicy) | body | no |  | The quota share scheduling policy details. Once set during creation, a quotaSharePolicy cannot be removed or changed to a fairsharePolicy. |
| `fairsharePolicy` | [FairsharePolicy](shapes-2.md#fairsharepolicy) | body | no |  | The fair-share policy scheduling details. Once set during creation, a fairsharePolicy cannot be removed or changed to a quotaSharePolicy. |

Response (`UpdateSchedulingPolicyResponse`):

(no members)

Errors: [`ClientException`](shapes-1.md#clientexception), [`ServerException`](shapes-2.md#serverexception)

### `UpdateServiceEnvironment`

- Updates a service environment. You can update the state of a service environment from `ENABLED` to `DISABLED` to prevent new service jobs from being placed in the service environment.
- HTTP: `POST /v1/updateserviceenvironment` (success 200)
- CLI: `aws batch update-service-environment`
- boto3: `update_service_environment` (client `batch`)
- IAM actions: `batch:UpdateServiceEnvironment`

Request (`UpdateServiceEnvironmentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `serviceEnvironment` | string | body | yes |  | The name or ARN of the service environment to update. |
| `state` | [ServiceEnvironmentState](shapes-2.md#serviceenvironmentstate) | body | no |  | The state of the service environment. |
| `capacityLimits` | list<[CapacityLimit](shapes-1.md#capacitylimit)> | body | no |  | The capacity limits for the service environment. This defines the maximum resources that can be used by service jobs in this environment. |

Response (`UpdateServiceEnvironmentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `serviceEnvironmentName` | string | body |  | The name of the service environment that was updated. |
| `serviceEnvironmentArn` | string | body |  | The Amazon Resource Name (ARN) of the service environment that was updated. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`ServerException`](shapes-2.md#serverexception)

### `UpdateServiceJob`

- Updates the priority of a specified service job in an Batch job queue.
- HTTP: `POST /v1/updateservicejob` (success 200)
- CLI: `aws batch update-service-job`
- boto3: `update_service_job` (client `batch`)
- IAM actions: `batch:UpdateServiceJob`

Request (`UpdateServiceJobRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `jobId` | string | body | yes |  | The Batch job ID of the job to update. |
| `schedulingPriority` | integer | body | yes |  | The scheduling priority for the job. This only affects jobs in job queues with a quota-share or fair-share scheduling policy. Jobs with a higher scheduling priority are scheduled before jobs with a lower scheduling priority within a share.<br>The minimum supported value is 0 and the maximum supported value is 9999. |

Response (`UpdateServiceJobResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `jobArn` | string | body |  | The Amazon Resource Name (ARN) for the job. |
| `jobName` | string | body |  | The name of the job. |
| `jobId` | string | body |  | The unique identifier for the job. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`ServerException`](shapes-2.md#serverexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/batch/service/2016-08-10/batch-2016-08-10.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_batch.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/batch/2016-08-10/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/batch/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
