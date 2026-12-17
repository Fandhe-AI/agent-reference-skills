---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/device-farm/service/2015-06-23/device-farm-2015-06-23.json
---

# AWS Device Farm operations (device-farm) (part 2/2)

## Signature / Usage

Operations of `device-farm` (sdkId `Device Farm`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `ListOfferings`

- Returns a list of products or offerings that the user can manage through the API. Each offering record indicates the recurring price per unit and the frequency for that offering. The API returns a `NotEligible` error if the user is not permitted to invoke the operation. If you must be able to invoke this operation, contact aws-devicefarm-support@amazon.com.
- HTTP: `POST /` with `X-Amz-Target: DeviceFarm_20150623.ListOfferings`
- CLI: `aws devicefarm list-offerings`
- boto3: `list_offerings` (client `devicefarm`)
- IAM actions: `devicefarm:ListOfferings`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `offerings`

Request (`ListOfferingsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | no | length 4..1024 | An identifier that was returned from the previous call to this operation, which can be used to return the next set of items in the list. |

Response (`ListOfferingsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `offerings` | list<[Offering](shapes-1.md#offering)> |  | A value that represents the list offering results. |
| `nextToken` | string | length 4..1024 | An identifier that was returned from the previous call to this operation, which can be used to return the next set of items in the list. |

Errors: [`ArgumentException`](shapes-1.md#argumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotEligibleException`](shapes-1.md#noteligibleexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceAccountException`](shapes-1.md#serviceaccountexception)

Example from the model (`smithy.api#examples` of `ListOfferings`, lines 6358-6428 of the model file, verbatim): To get information about device offerings

```json
          {
            "title": "To get information about device offerings",
            "documentation": "The following example returns information about available device offerings.",
            "input": {
              "nextToken": "RW5DdDJkMWYwZjM2MzM2VHVpOHJIUXlDUXlhc2QzRGViYnc9SEXAMPLE="
            },
            "output": {
              "offerings": [
                {
                  "recurringCharges": [
                    {
                      "cost": {
                        "amount": 250,
                        "currencyCode": "USD"
                      },
                      "frequency": "MONTHLY"
                    }
                  ],
                  "platform": "IOS",
                  "type": "RECURRING",
                  "id": "A53D4D73-A6F6-4B82-A0B0-12345EXAMPLE",
                  "description": "iOS Unmetered Device Slot"
                },
                {
                  "recurringCharges": [
                    {
                      "cost": {
                        "amount": 250,
                        "currencyCode": "USD"
                      },
                      "frequency": "MONTHLY"
                    }
                  ],
                  "platform": "ANDROID",
                  "type": "RECURRING",
                  "id": "8980F81C-00D7-469D-8EC6-12345EXAMPLE",
                  "description": "Android Unmetered Device Slot"
                },
                {
                  "recurringCharges": [
                    {
                      "cost": {
                        "amount": 250,
                        "currencyCode": "USD"
                      },
                      "frequency": "MONTHLY"
                    }
                  ],
                  "platform": "ANDROID",
                  "type": "RECURRING",
                  "id": "D68B3C05-1BA6-4360-BC69-12345EXAMPLE",
                  "description": "Android Remote Access Unmetered Device Slot"
                },
                {
                  "recurringCharges": [
                    {
                      "cost": {
                        "amount": 250,
                        "currencyCode": "USD"
                      },
                      "frequency": "MONTHLY"
                    }
                  ],
                  "platform": "IOS",
                  "type": "RECURRING",
                  "id": "552B4DAD-A6C9-45C4-94FB-12345EXAMPLE",
                  "description": "iOS Remote Access Unmetered Device Slot"
                }
              ]
            }
          }
```

### `ListProjects`

- Gets information about projects.
- HTTP: `POST /` with `X-Amz-Target: DeviceFarm_20150623.ListProjects`
- CLI: `aws devicefarm list-projects`
- boto3: `list_projects` (client `devicefarm`)
- IAM actions: `devicefarm:ListProjects`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `projects`

Request (`ListProjectsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no | length 32..1011; pattern `^arn:aws:devicefarm:.+$` | Optional. If no Amazon Resource Name (ARN) is specified, then AWS Device Farm returns a list of all projects for the AWS account. You can also specify a project ARN. |
| `nextToken` | string | no | length 4..1024 | An identifier that was returned from the previous call to this operation, which can be used to return the next set of items in the list. |

Response (`ListProjectsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `projects` | list<[Project](shapes-1.md#project)> |  | Information about the projects. |
| `nextToken` | string | length 4..1024 | If the number of items that are returned is significantly large, this is an identifier that is also returned. It can be used in a subsequent call to this operation to return the next set of items in the list. |

Errors: [`ArgumentException`](shapes-1.md#argumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceAccountException`](shapes-1.md#serviceaccountexception)

### `ListRemoteAccessSessions`

- Returns a list of all currently running remote access sessions.
- HTTP: `POST /` with `X-Amz-Target: DeviceFarm_20150623.ListRemoteAccessSessions`
- CLI: `aws devicefarm list-remote-access-sessions`
- boto3: `list_remote_access_sessions` (client `devicefarm`)
- IAM actions: `devicefarm:ListRemoteAccessSessions`

Request (`ListRemoteAccessSessionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 32..1011; pattern `^arn:aws:devicefarm:.+$` | The Amazon Resource Name (ARN) of the project about which you are requesting information. |
| `nextToken` | string | no | length 4..1024 | An identifier that was returned from the previous call to this operation, which can be used to return the next set of items in the list. |

Response (`ListRemoteAccessSessionsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `remoteAccessSessions` | list<[RemoteAccessSession](shapes-1.md#remoteaccesssession)> |  | A container that represents the metadata from the service about each remote access session you are requesting. |
| `nextToken` | string | length 4..1024 | An identifier that was returned from the previous call to this operation, which can be used to return the next set of items in the list. |

Errors: [`ArgumentException`](shapes-1.md#argumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceAccountException`](shapes-1.md#serviceaccountexception)

Example from the model (`smithy.api#examples` of `ListRemoteAccessSessions`, lines 6571-6581 of the model file, verbatim): To get information about a remote access session

```json
          {
            "title": "To get information about a remote access session",
            "documentation": "The following example returns information about a specific Device Farm remote access session.",
            "input": {
              "arn": "arn:aws:devicefarm:us-west-2:123456789101:session:EXAMPLE-GUID-123-456",
              "nextToken": "RW5DdDJkMWYwZjM2MzM2VHVpOHJIUXlDUXlhc2QzRGViYnc9SEXAMPLE="
            },
            "output": {
              "remoteAccessSessions": []
            }
          }
```

### `ListRuns`

- Gets information about runs, given an AWS Device Farm project ARN.
- HTTP: `POST /` with `X-Amz-Target: DeviceFarm_20150623.ListRuns`
- CLI: `aws devicefarm list-runs`
- boto3: `list_runs` (client `devicefarm`)
- IAM actions: `devicefarm:ListRuns`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `runs`

Request (`ListRunsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 32..1011; pattern `^arn:aws:devicefarm:.+$` | The Amazon Resource Name (ARN) of the project for which you want to list runs. |
| `nextToken` | string | no | length 4..1024 | An identifier that was returned from the previous call to this operation, which can be used to return the next set of items in the list. |

Response (`ListRunsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `runs` | list<[Run](shapes-1.md#run)> |  | Information about the runs. |
| `nextToken` | string | length 4..1024 | If the number of items that are returned is significantly large, this is an identifier that is also returned. It can be used in a subsequent call to this operation to return the next set of items in the list. |

Errors: [`ArgumentException`](shapes-1.md#argumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceAccountException`](shapes-1.md#serviceaccountexception)

### `ListSamples`

- Gets information about samples, given an AWS Device Farm job ARN.<br>Important:<br>Device Farm does not support performance data samples during test executions.
- HTTP: `POST /` with `X-Amz-Target: DeviceFarm_20150623.ListSamples`
- CLI: `aws devicefarm list-samples`
- boto3: `list_samples` (client `devicefarm`)
- IAM actions: `devicefarm:ListSamples`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `samples`

Request (`ListSamplesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 32..1011; pattern `^arn:aws:devicefarm:.+$` | The Amazon Resource Name (ARN) of the job used to list samples. |
| `nextToken` | string | no | length 4..1024 | An identifier that was returned from the previous call to this operation, which can be used to return the next set of items in the list. |

Response (`ListSamplesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `samples` | list<[Sample](shapes-1.md#sample)> |  | Information about the samples. |
| `nextToken` | string | length 4..1024 | If the number of items that are returned is significantly large, this is an identifier that is also returned. It can be used in a subsequent call to this operation to return the next set of items in the list. |

Errors: [`ArgumentException`](shapes-1.md#argumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceAccountException`](shapes-1.md#serviceaccountexception)

Example from the model (`smithy.api#examples` of `ListSamples`, lines 6727-6737 of the model file, verbatim): To get information about samples

```json
          {
            "title": "To get information about samples",
            "documentation": "The following example returns information about samples, given a specific Device Farm project.",
            "input": {
              "arn": "arn:aws:devicefarm:us-west-2:123456789101:project:EXAMPLE-GUID-123-456",
              "nextToken": "RW5DdDJkMWYwZjM2MzM2VHVpOHJIUXlDUXlhc2QzRGViYnc9SEXAMPLE"
            },
            "output": {
              "samples": []
            }
          }
```

### `ListSuites`

- Gets information about test suites for a given job.
- HTTP: `POST /` with `X-Amz-Target: DeviceFarm_20150623.ListSuites`
- CLI: `aws devicefarm list-suites`
- boto3: `list_suites` (client `devicefarm`)
- IAM actions: `devicefarm:ListSuites`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `suites`

Request (`ListSuitesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 32..1011; pattern `^arn:aws:devicefarm:.+$` | The job's Amazon Resource Name (ARN). |
| `nextToken` | string | no | length 4..1024 | An identifier that was returned from the previous call to this operation, which can be used to return the next set of items in the list. |

Response (`ListSuitesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `suites` | list<[Suite](shapes-1.md#suite)> |  | Information about the suites. |
| `nextToken` | string | length 4..1024 | If the number of items that are returned is significantly large, this is an identifier that is also returned. It can be used in a subsequent call to this operation to return the next set of items in the list. |

Errors: [`ArgumentException`](shapes-1.md#argumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceAccountException`](shapes-1.md#serviceaccountexception)

Example from the model (`smithy.api#examples` of `ListSuites`, lines 6814-6824 of the model file, verbatim): To get information about suites

```json
          {
            "title": "To get information about suites",
            "documentation": "The following example returns information about suites, given a specific Device Farm job.",
            "input": {
              "arn": "arn:aws:devicefarm:us-west-2:123456789101:job:EXAMPLE-GUID-123-456",
              "nextToken": "RW5DdDJkMWYwZjM2MzM2VHVpOHJIUXlDUXlhc2QzRGViYnc9SEXAMPLE"
            },
            "output": {
              "suites": []
            }
          }
```

### `ListTagsForResource`

- List the tags for an AWS Device Farm resource.
- HTTP: `POST /` with `X-Amz-Target: DeviceFarm_20150623.ListTagsForResource`
- CLI: `aws devicefarm list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `devicefarm`)
- IAM actions: `devicefarm:ListTagsForResource`

Request (`ListTagsForResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 32..1011; pattern `^arn:aws:devicefarm:.+$` | The Amazon Resource Name (ARN) of the resource or resources for which to list tags. You can associate tags with the following Device Farm resources: `PROJECT`, `TESTGRID_PROJECT`, `RUN`, `NETWORK_PROFILE`, `INSTANCE_PROFILE`, `DEVICE_INSTANCE`, `SESSION`, `DEVICE_POOL`, `DEVICE`, and `VPCE_CONFIGURATION`. |

Response (`ListTagsForResourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Tags` | list<[Tag](shapes-1.md#tag)> | length 0..150 | The tags to add to the resource. A tag is an array of key-value pairs. Tag keys can have a maximum character length of 128 characters. Tag values can have a maximum length of 256 characters. |

Errors: [`ArgumentException`](shapes-1.md#argumentexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TagOperationException`](shapes-1.md#tagoperationexception)

### `ListTestGridProjects`

- Gets a list of all Selenium testing projects in your account.
- HTTP: `POST /` with `X-Amz-Target: DeviceFarm_20150623.ListTestGridProjects`
- CLI: `aws devicefarm list-test-grid-projects`
- boto3: `list_test_grid_projects` (client `devicefarm`)
- IAM actions: `devicefarm:ListTestGridProjects`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResult`

Request (`ListTestGridProjectsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `maxResult` | integer | no | range 1..1000 | Return no more than this number of results. |
| `nextToken` | string | no | length 4..1024 | From a response, used to continue a paginated listing. |

Response (`ListTestGridProjectsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `testGridProjects` | list<[TestGridProject](shapes-1.md#testgridproject)> |  | The list of TestGridProjects, based on a ListTestGridProjectsRequest. |
| `nextToken` | string | length 4..1024 | Used for pagination. Pass into ListTestGridProjects to get more results in a paginated request. |

Errors: [`ArgumentException`](shapes-1.md#argumentexception), [`InternalServiceException`](shapes-1.md#internalserviceexception)

### `ListTestGridSessionActions`

- Returns a list of the actions taken in a TestGridSession.
- HTTP: `POST /` with `X-Amz-Target: DeviceFarm_20150623.ListTestGridSessionActions`
- CLI: `aws devicefarm list-test-grid-session-actions`
- boto3: `list_test_grid_session_actions` (client `devicefarm`)
- IAM actions: `devicefarm:ListTestGridSessionActions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResult`

Request (`ListTestGridSessionActionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sessionArn` | string | yes | length 32..1011; pattern `^arn:aws:devicefarm:.+$` | The ARN of the session to retrieve. |
| `maxResult` | integer | no | range 1..1000 | The maximum number of sessions to return per response. |
| `nextToken` | string | no | length 4..1024 | Pagination token. |

Response (`ListTestGridSessionActionsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `actions` | list<[TestGridSessionAction](shapes-1.md#testgridsessionaction)> |  | The action taken by the session. |
| `nextToken` | string | length 4..1024 | Pagination token. |

Errors: [`ArgumentException`](shapes-1.md#argumentexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `ListTestGridSessionArtifacts`

- Retrieves a list of artifacts created during the session.
- HTTP: `POST /` with `X-Amz-Target: DeviceFarm_20150623.ListTestGridSessionArtifacts`
- CLI: `aws devicefarm list-test-grid-session-artifacts`
- boto3: `list_test_grid_session_artifacts` (client `devicefarm`)
- IAM actions: `devicefarm:ListTestGridSessionArtifacts`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResult`

Request (`ListTestGridSessionArtifactsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sessionArn` | string | yes | length 32..1011; pattern `^arn:aws:devicefarm:.+$` | The ARN of a TestGridSession. |
| `type` | [TestGridSessionArtifactCategory](shapes-1.md#testgridsessionartifactcategory) | no |  | Limit results to a specified type of artifact. |
| `maxResult` | integer | no | range 1..1000 | The maximum number of results to be returned by a request. |
| `nextToken` | string | no | length 4..1024 | Pagination token. |

Response (`ListTestGridSessionArtifactsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `artifacts` | list<[TestGridSessionArtifact](shapes-1.md#testgridsessionartifact)> |  | A list of test grid session artifacts for a TestGridSession. |
| `nextToken` | string | length 4..1024 | Pagination token. |

Errors: [`ArgumentException`](shapes-1.md#argumentexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `ListTestGridSessions`

- Retrieves a list of sessions for a TestGridProject.
- HTTP: `POST /` with `X-Amz-Target: DeviceFarm_20150623.ListTestGridSessions`
- CLI: `aws devicefarm list-test-grid-sessions`
- boto3: `list_test_grid_sessions` (client `devicefarm`)
- IAM actions: `devicefarm:ListTestGridSessions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResult`

Request (`ListTestGridSessionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `projectArn` | string | yes | length 32..1011; pattern `^arn:aws:devicefarm:.+$` | ARN of a TestGridProject. |
| `status` | [TestGridSessionStatus](shapes-1.md#testgridsessionstatus) | no |  | Return only sessions in this state. |
| `creationTimeAfter` | timestamp | no |  | Return only sessions created after this time. |
| `creationTimeBefore` | timestamp | no |  | Return only sessions created before this time. |
| `endTimeAfter` | timestamp | no |  | Return only sessions that ended after this time. |
| `endTimeBefore` | timestamp | no |  | Return only sessions that ended before this time. |
| `maxResult` | integer | no | range 1..1000 | Return only this many results at a time. |
| `nextToken` | string | no | length 4..1024 | Pagination token. |

Response (`ListTestGridSessionsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `testGridSessions` | list<[TestGridSession](shapes-1.md#testgridsession)> |  | The sessions that match the criteria in a ListTestGridSessionsRequest. |
| `nextToken` | string | length 4..1024 | Pagination token. |

Errors: [`ArgumentException`](shapes-1.md#argumentexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `ListTests`

- Gets information about tests in a given test suite.
- HTTP: `POST /` with `X-Amz-Target: DeviceFarm_20150623.ListTests`
- CLI: `aws devicefarm list-tests`
- boto3: `list_tests` (client `devicefarm`)
- IAM actions: `devicefarm:ListTests`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `tests`

Request (`ListTestsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 32..1011; pattern `^arn:aws:devicefarm:.+$` | The test suite's Amazon Resource Name (ARN). |
| `nextToken` | string | no | length 4..1024 | An identifier that was returned from the previous call to this operation, which can be used to return the next set of items in the list. |

Response (`ListTestsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `tests` | list<[Test](shapes-1.md#test)> |  | Information about the tests. |
| `nextToken` | string | length 4..1024 | If the number of items that are returned is significantly large, this is an identifier that is also returned. It can be used in a subsequent call to this operation to return the next set of items in the list. |

Errors: [`ArgumentException`](shapes-1.md#argumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceAccountException`](shapes-1.md#serviceaccountexception)

Example from the model (`smithy.api#examples` of `ListTests`, lines 7279-7289 of the model file, verbatim): To get information about tests

```json
          {
            "title": "To get information about tests",
            "documentation": "The following example returns information about tests, given a specific Device Farm project.",
            "input": {
              "arn": "arn:aws:devicefarm:us-west-2:123456789101:project:EXAMPLE-GUID-123-456",
              "nextToken": "RW5DdDJkMWYwZjM2MzM2VHVpOHJIUXlDUXlhc2QzRGViYnc9SEXAMPLE"
            },
            "output": {
              "tests": []
            }
          }
```

### `ListUniqueProblems`

- Gets information about unique problems, such as exceptions or crashes.<br>Unique problems are defined as a single instance of an error across a run, job, or suite. For example, if a call in your application consistently raises an exception (`OutOfBoundsException in MyActivity.java:386`), `ListUniqueProblems` returns a single entry instead of many individual entries for that exception.
- HTTP: `POST /` with `X-Amz-Target: DeviceFarm_20150623.ListUniqueProblems`
- CLI: `aws devicefarm list-unique-problems`
- boto3: `list_unique_problems` (client `devicefarm`)
- IAM actions: `devicefarm:ListUniqueProblems`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `uniqueProblems`

Request (`ListUniqueProblemsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 32..1011; pattern `^arn:aws:devicefarm:.+$` | The unique problems' ARNs. |
| `nextToken` | string | no | length 4..1024 | An identifier that was returned from the previous call to this operation, which can be used to return the next set of items in the list. |

Response (`ListUniqueProblemsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `uniqueProblems` | map<[ExecutionResult](shapes-1.md#executionresult), list<[UniqueProblem](shapes-1.md#uniqueproblem)>> |  | Information about the unique problems.<br>Allowed values include:<br>- PENDING<br>- PASSED<br>- WARNED<br>- FAILED<br>- SKIPPED<br>- ERRORED<br>- STOPPED |
| `nextToken` | string | length 4..1024 | If the number of items that are returned is significantly large, this is an identifier that is also returned. It can be used in a subsequent call to this operation to return the next set of items in the list. |

Errors: [`ArgumentException`](shapes-1.md#argumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceAccountException`](shapes-1.md#serviceaccountexception)

Example from the model (`smithy.api#examples` of `ListUniqueProblems`, lines 7366-7376 of the model file, verbatim): To get information about unique problems

```json
          {
            "title": "To get information about unique problems",
            "documentation": "The following example returns information about unique problems, given a specific Device Farm project.",
            "input": {
              "arn": "arn:aws:devicefarm:us-west-2:123456789101:project:EXAMPLE-GUID-123-456",
              "nextToken": "RW5DdDJkMWYwZjM2MzM2VHVpOHJIUXlDUXlhc2QzRGViYnc9SEXAMPLE"
            },
            "output": {
              "uniqueProblems": {}
            }
          }
```

### `ListUploads`

- Gets information about uploads, given an AWS Device Farm project ARN.
- HTTP: `POST /` with `X-Amz-Target: DeviceFarm_20150623.ListUploads`
- CLI: `aws devicefarm list-uploads`
- boto3: `list_uploads` (client `devicefarm`)
- IAM actions: `devicefarm:ListUploads`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `uploads`

Request (`ListUploadsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 32..1011; pattern `^arn:aws:devicefarm:.+$` | The Amazon Resource Name (ARN) of the project for which you want to list uploads. |
| `type` | [UploadType](shapes-1.md#uploadtype) | no |  | The type of upload.<br>Must be one of the following values:<br>- ANDROID_APP<br>- IOS_APP<br>- WEB_APP<br>- EXTERNAL_DATA<br>- APPIUM_JAVA_JUNIT_TEST_PACKAGE<br>- APPIUM_JAVA_TESTNG_TEST_PACKAGE<br>- APPIUM_PYTHON_TEST_PACKAGE<br>- APPIUM_NODE_TEST_PACKAGE<br>- APPIUM_RUBY_TEST_PACKAGE<br>- APPIUM_WEB_JAVA_JUNIT_TEST_PACKAGE<br>- APPIUM_WEB_JAVA_TESTNG_TEST_PACKAGE<br>- APPIUM_WEB_PYTHON_TEST_PACKAGE<br>- APPIUM_WEB_NODE_TEST_PACKAGE<br>- APPIUM_WEB_RUBY_TEST_PACKAGE<br>- INSTRUMENTATION_TEST_PACKAGE<br>- XCTEST_TEST_PACKAGE<br>- XCTEST_UI_TEST_PACKAGE<br>- APPIUM_JAVA_JUNIT_TEST_SPEC<br>- APPIUM_JAVA_TESTNG_TEST_SPEC<br>- APPIUM_PYTHON_TEST_SPEC<br>- APPIUM_NODE_TEST_SPEC<br>- APPIUM_RUBY_TEST_SPEC<br>- APPIUM_WEB_JAVA_JUNIT_TEST_SPEC<br>- APPIUM_WEB_JAVA_TESTNG_TEST_SPEC<br>- APPIUM_WEB_PYTHON_TEST_SPEC<br>- APPIUM_WEB_NODE_TEST_SPEC<br>- APPIUM_WEB_RUBY_TEST_SPEC<br>- INSTRUMENTATION_TEST_SPEC<br>- XCTEST_UI_TEST_SPEC |
| `nextToken` | string | no | length 4..1024 | An identifier that was returned from the previous call to this operation, which can be used to return the next set of items in the list. |

Response (`ListUploadsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `uploads` | list<[Upload](shapes-1.md#upload)> |  | Information about the uploads. |
| `nextToken` | string | length 4..1024 | If the number of items that are returned is significantly large, this is an identifier that is also returned. It can be used in a subsequent call to this operation to return the next set of items in the list. |

Errors: [`ArgumentException`](shapes-1.md#argumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceAccountException`](shapes-1.md#serviceaccountexception)

Example from the model (`smithy.api#examples` of `ListUploads`, lines 7453-7463 of the model file, verbatim): To get information about uploads

```json
          {
            "title": "To get information about uploads",
            "documentation": "The following example returns information about uploads, given a specific Device Farm project.",
            "input": {
              "arn": "arn:aws:devicefarm:us-west-2:123456789101:project:EXAMPLE-GUID-123-456",
              "nextToken": "RW5DdDJkMWYwZjM2MzM2VHVpOHJIUXlDUXlhc2QzRGViYnc9SEXAMPLE"
            },
            "output": {
              "uploads": []
            }
          }
```

### `ListVPCEConfigurations`

- Returns information about all Amazon Virtual Private Cloud (VPC) endpoint configurations in the AWS account.
- HTTP: `POST /` with `X-Amz-Target: DeviceFarm_20150623.ListVPCEConfigurations`
- CLI: `aws devicefarm list-vpce-configurations`
- boto3: `list_vpce_configurations` (client `devicefarm`)
- IAM actions: `devicefarm:ListVPCEConfigurations`

Request (`ListVPCEConfigurationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `maxResults` | integer | no |  | An integer that specifies the maximum number of items you want to return in the API response. |
| `nextToken` | string | no | length 4..1024 | An identifier that was returned from the previous call to this operation, which can be used to return the next set of items in the list. |

Response (`ListVPCEConfigurationsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `vpceConfigurations` | list<[VPCEConfiguration](shapes-1.md#vpceconfiguration)> |  | An array of `VPCEConfiguration` objects that contain information about your VPC endpoint configuration. |
| `nextToken` | string | length 4..1024 | An identifier that was returned from the previous call to this operation, which can be used to return the next set of items in the list. |

Errors: [`ArgumentException`](shapes-1.md#argumentexception), [`ServiceAccountException`](shapes-1.md#serviceaccountexception)

### `PurchaseOffering`

- Immediately purchases offerings for an AWS account. Offerings renew with the latest total purchased quantity for an offering, unless the renewal was overridden. The API returns a `NotEligible` error if the user is not permitted to invoke the operation. If you must be able to invoke this operation, contact aws-devicefarm-support@amazon.com.
- HTTP: `POST /` with `X-Amz-Target: DeviceFarm_20150623.PurchaseOffering`
- CLI: `aws devicefarm purchase-offering`
- boto3: `purchase_offering` (client `devicefarm`)
- IAM actions: `devicefarm:PurchaseOffering`

Request (`PurchaseOfferingRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `offeringId` | string | yes | length 32.. | The ID of the offering. |
| `quantity` | integer | yes |  | The number of device slots to purchase in an offering request. |
| `offeringPromotionId` | string | no | length 4.. | The ID of the offering promotion to be applied to the purchase. |

Response (`PurchaseOfferingResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `offeringTransaction` | [OfferingTransaction](shapes-1.md#offeringtransaction) |  | Represents the offering transaction for the purchase result. |

Errors: [`ArgumentException`](shapes-1.md#argumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotEligibleException`](shapes-1.md#noteligibleexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceAccountException`](shapes-1.md#serviceaccountexception)

### `RenewOffering`

- Explicitly sets the quantity of devices to renew for an offering, starting from the `effectiveDate` of the next period. The API returns a `NotEligible` error if the user is not permitted to invoke the operation. If you must be able to invoke this operation, contact aws-devicefarm-support@amazon.com.
- HTTP: `POST /` with `X-Amz-Target: DeviceFarm_20150623.RenewOffering`
- CLI: `aws devicefarm renew-offering`
- boto3: `renew_offering` (client `devicefarm`)
- IAM actions: `devicefarm:RenewOffering`

Request (`RenewOfferingRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `offeringId` | string | yes | length 32.. | The ID of a request to renew an offering. |
| `quantity` | integer | yes |  | The quantity requested in an offering renewal. |

Response (`RenewOfferingResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `offeringTransaction` | [OfferingTransaction](shapes-1.md#offeringtransaction) |  | Represents the status of the offering transaction for the renewal. |

Errors: [`ArgumentException`](shapes-1.md#argumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotEligibleException`](shapes-1.md#noteligibleexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceAccountException`](shapes-1.md#serviceaccountexception)

### `ScheduleRun`

- Schedules a run.
- HTTP: `POST /` with `X-Amz-Target: DeviceFarm_20150623.ScheduleRun`
- CLI: `aws devicefarm schedule-run`
- boto3: `schedule_run` (client `devicefarm`)
- IAM actions: `devicefarm:ScheduleRun`, `iam:PassRole`

Request (`ScheduleRunRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `projectArn` | string | yes | length 32..1011; pattern `^arn:aws:devicefarm:.+$` | The ARN of the project for the run to be scheduled. |
| `appArn` | string | no | length 32..1011; pattern `^arn:aws:devicefarm:.+$` | The ARN of an application package to run tests against, created with CreateUpload. See ListUploads. |
| `devicePoolArn` | string | no | length 32..1011; pattern `^arn:aws:devicefarm:.+$` | The ARN of the device pool for the run to be scheduled. |
| `deviceSelectionConfiguration` | [DeviceSelectionConfiguration](shapes-1.md#deviceselectionconfiguration) | no |  | The filter criteria used to dynamically select a set of devices for a test run and the maximum number of devices to be included in the run.<br>Either `devicePoolArn` or `deviceSelectionConfiguration` is required in a request.<br>Note:<br>If the filters select devices by attribute and do not include a `DEVICE_TYPE` filter, only physical devices are selected. If the filters select devices by ARN, the run uses the devices you list. |
| `name` | string | no | length 0..256 | The name for the run to be scheduled. |
| `test` | [ScheduleRunTest](shapes-1.md#scheduleruntest) | yes |  | Information about the test for the run to be scheduled. |
| `configuration` | [ScheduleRunConfiguration](shapes-1.md#schedulerunconfiguration) | no |  | Information about the settings for the run to be scheduled. |
| `executionConfiguration` | [ExecutionConfiguration](shapes-1.md#executionconfiguration) | no |  | Specifies configuration information about a test run, such as the execution timeout (in minutes). |

Response (`ScheduleRunResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `run` | [Run](shapes-1.md#run) |  | Information about the scheduled run. |

Errors: [`ArgumentException`](shapes-1.md#argumentexception), [`IdempotencyException`](shapes-1.md#idempotencyexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceAccountException`](shapes-1.md#serviceaccountexception)

Example from the model (`smithy.api#examples` of `ScheduleRun`, lines 9201-9216 of the model file, verbatim): To schedule a test run

```json
          {
            "title": "To schedule a test run",
            "documentation": "The following example schedules a test run named MyRun.",
            "input": {
              "projectArn": "arn:aws:devicefarm:us-west-2:123456789101:project:EXAMPLE-GUID-123-456",
              "devicePoolArn": "arn:aws:devicefarm:us-west-2:123456789101:pool:EXAMPLE-GUID-123-456",
              "name": "MyRun",
              "test": {
                "type": "APPIUM_JAVA_JUNIT",
                "testPackageArn": "arn:aws:devicefarm:us-west-2:123456789101:test:EXAMPLE-GUID-123-456"
              }
            },
            "output": {
              "run": {}
            }
          }
```

### `StopJob`

- Initiates a stop request for the current job. AWS Device Farm immediately stops the job on the device where tests have not started. You are not billed for this device. On the device where tests have started, setup suite and teardown suite tests run to completion on the device. You are billed for setup, teardown, and any tests that were in progress or already completed.
- HTTP: `POST /` with `X-Amz-Target: DeviceFarm_20150623.StopJob`
- CLI: `aws devicefarm stop-job`
- boto3: `stop_job` (client `devicefarm`)
- IAM actions: `devicefarm:StopJob`

Request (`StopJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 32..1011; pattern `^arn:aws:devicefarm:.+$` | Represents the Amazon Resource Name (ARN) of the Device Farm job to stop. |

Response (`StopJobResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `job` | [Job](shapes-1.md#job) |  | The job that was stopped. |

Errors: [`ArgumentException`](shapes-1.md#argumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceAccountException`](shapes-1.md#serviceaccountexception)

### `StopRemoteAccessSession`

- Ends a specified remote access session.
- HTTP: `POST /` with `X-Amz-Target: DeviceFarm_20150623.StopRemoteAccessSession`
- CLI: `aws devicefarm stop-remote-access-session`
- boto3: `stop_remote_access_session` (client `devicefarm`)
- IAM actions: `devicefarm:StopRemoteAccessSession`

Request (`StopRemoteAccessSessionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 32..1011; pattern `^arn:aws:devicefarm:.+$` | The Amazon Resource Name (ARN) of the remote access session to stop. |

Response (`StopRemoteAccessSessionResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `remoteAccessSession` | [RemoteAccessSession](shapes-1.md#remoteaccesssession) |  | A container that represents the metadata from the service about the remote access session you are stopping. |

Errors: [`ArgumentException`](shapes-1.md#argumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceAccountException`](shapes-1.md#serviceaccountexception)

### `StopRun`

- Initiates a stop request for the current test run. AWS Device Farm immediately stops the run on devices where tests have not started. You are not billed for these devices. On devices where tests have started executing, setup suite and teardown suite tests run to completion on those devices. You are billed for setup, teardown, and any tests that were in progress or already completed.
- HTTP: `POST /` with `X-Amz-Target: DeviceFarm_20150623.StopRun`
- CLI: `aws devicefarm stop-run`
- boto3: `stop_run` (client `devicefarm`)
- IAM actions: `devicefarm:StopRun`

Request (`StopRunRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 32..1011; pattern `^arn:aws:devicefarm:.+$` | Represents the Amazon Resource Name (ARN) of the Device Farm run to stop. |

Response (`StopRunResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `run` | [Run](shapes-1.md#run) |  | The run that was stopped. |

Errors: [`ArgumentException`](shapes-1.md#argumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceAccountException`](shapes-1.md#serviceaccountexception)

Example from the model (`smithy.api#examples` of `StopRun`, lines 9621-9630 of the model file, verbatim): To stop a test run

```json
          {
            "title": "To stop a test run",
            "documentation": "The following example stops a specific test run.",
            "input": {
              "arn": "arn:aws:devicefarm:us-west-2:123456789101:run:EXAMPLE-GUID-123-456"
            },
            "output": {
              "run": {}
            }
          }
```

### `TagResource`

- Associates the specified tags to a resource with the specified `resourceArn`. If existing tags on a resource are not specified in the request parameters, they are not changed. When a resource is deleted, the tags associated with that resource are also deleted.
- HTTP: `POST /` with `X-Amz-Target: DeviceFarm_20150623.TagResource`
- CLI: `aws devicefarm tag-resource`
- boto3: `tag_resource` (client `devicefarm`)
- IAM actions: `devicefarm:TagResource`

Request (`TagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 32..1011; pattern `^arn:aws:devicefarm:.+$` | The Amazon Resource Name (ARN) of the resource or resources to which to add tags. You can associate tags with the following Device Farm resources: `PROJECT`, `TESTGRID_PROJECT`, `RUN`, `NETWORK_PROFILE`, `INSTANCE_PROFILE`, `DEVICE_INSTANCE`, `SESSION`, `DEVICE_POOL`, `DEVICE`, and `VPCE_CONFIGURATION`. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | yes | length 0..150 | The tags to add to the resource. A tag is an array of key-value pairs. Tag keys can have a maximum character length of 128 characters. Tag values can have a maximum length of 256 characters. |

Response (`TagResourceResponse`):

(no members)

Errors: [`ArgumentException`](shapes-1.md#argumentexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TagOperationException`](shapes-1.md#tagoperationexception), [`TagPolicyException`](shapes-1.md#tagpolicyexception), [`TooManyTagsException`](shapes-1.md#toomanytagsexception)

### `UntagResource`

- Deletes the specified tags from a resource.
- HTTP: `POST /` with `X-Amz-Target: DeviceFarm_20150623.UntagResource`
- CLI: `aws devicefarm untag-resource`
- boto3: `untag_resource` (client `devicefarm`)
- IAM actions: `devicefarm:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 32..1011; pattern `^arn:aws:devicefarm:.+$` | The Amazon Resource Name (ARN) of the resource or resources from which to delete tags. You can associate tags with the following Device Farm resources: `PROJECT`, `TESTGRID_PROJECT`, `RUN`, `NETWORK_PROFILE`, `INSTANCE_PROFILE`, `DEVICE_INSTANCE`, `SESSION`, `DEVICE_POOL`, `DEVICE`, and `VPCE_CONFIGURATION`. |
| `TagKeys` | list<string> | yes | length 0..150 | The keys of the tags to be removed. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`ArgumentException`](shapes-1.md#argumentexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TagOperationException`](shapes-1.md#tagoperationexception)

### `UpdateDeviceInstance`

- Updates information about a private device instance.
- HTTP: `POST /` with `X-Amz-Target: DeviceFarm_20150623.UpdateDeviceInstance`
- CLI: `aws devicefarm update-device-instance`
- boto3: `update_device_instance` (client `devicefarm`)
- IAM actions: `devicefarm:UpdateDeviceInstance`

Request (`UpdateDeviceInstanceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 32..1011; pattern `^arn:aws:devicefarm:.+$` | The Amazon Resource Name (ARN) of the device instance. |
| `profileArn` | string | no | length 32..1011; pattern `^arn:aws:devicefarm:.+$` | The ARN of the profile that you want to associate with the device instance. |
| `labels` | list<string> | no |  | An array of strings that you want to associate with the device instance. |

Response (`UpdateDeviceInstanceResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `deviceInstance` | [DeviceInstance](shapes-1.md#deviceinstance) |  | An object that contains information about your device instance. |

Errors: [`ArgumentException`](shapes-1.md#argumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceAccountException`](shapes-1.md#serviceaccountexception)

### `UpdateDevicePool`

- Modifies the name, description, and rules in a device pool given the attributes and the pool ARN. Rule updates are all-or-nothing, meaning they can only be updated as a whole (or not at all).
- HTTP: `POST /` with `X-Amz-Target: DeviceFarm_20150623.UpdateDevicePool`
- CLI: `aws devicefarm update-device-pool`
- boto3: `update_device_pool` (client `devicefarm`)
- IAM actions: `devicefarm:UpdateDevicePool`

Request (`UpdateDevicePoolRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 32..1011; pattern `^arn:aws:devicefarm:.+$` | The Amazon Resource Name (ARN) of the Device Farm device pool to update. |
| `name` | string | no | length 0..256 | A string that represents the name of the device pool to update. |
| `description` | string | no | length 0..16384 | A description of the device pool to update. |
| `rules` | list<[Rule](shapes-1.md#rule)> | no |  | Represents the rules to modify for the device pool. Updating rules is optional. If you update rules for your request, the update replaces the existing rules.<br>Note:<br>A device pool contains either physical devices or virtual devices, but not both. If you define the pool with attribute rules and those rules do not include a `DEVICE_TYPE` rule, the pool contains only physical devices. If you define the pool by listing device ARNs, the pool contains the devices you list. |
| `maxDevices` | integer | no |  | The number of devices that Device Farm can add to your device pool. Device Farm adds devices that are available and that meet the criteria that you assign for the `rules` parameter. Depending on how many devices meet these constraints, your device pool might contain fewer devices than the value for this parameter.<br>By specifying the maximum number of devices, you can control the costs that you incur by running tests.<br>If you use this parameter in your request, you cannot use the `clearMaxDevices` parameter in the same request. |
| `clearMaxDevices` | boolean | no |  | Sets whether the `maxDevices` parameter applies to your device pool. If you set this parameter to `true`, the `maxDevices` parameter does not apply, and Device Farm does not limit the number of devices that it adds to your device pool. In this case, Device Farm adds all available devices that meet the criteria specified in the `rules` parameter.<br>If you use this parameter in your request, you cannot use the `maxDevices` parameter in the same request. |

Response (`UpdateDevicePoolResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `devicePool` | [DevicePool](shapes-1.md#devicepool) |  | The device pool you just updated. |

Errors: [`ArgumentException`](shapes-1.md#argumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceAccountException`](shapes-1.md#serviceaccountexception)

Example from the model (`smithy.api#examples` of `UpdateDevicePool`, lines 10693-10711 of the model file, verbatim): To update a device pool

```json
          {
            "title": "To update a device pool",
            "documentation": "The following example updates the specified device pool with a new name and description. It also enables remote access of devices in the device pool.",
            "input": {
              "arn": "arn:aws:devicefarm:us-west-2::devicepool:082d10e5-d7d7-48a5-ba5c-12345EXAMPLE",
              "name": "NewName",
              "description": "NewDescription",
              "rules": [
                {
                  "attribute": "REMOTE_ACCESS_ENABLED",
                  "operator": "EQUALS",
                  "value": "True"
                }
              ]
            },
            "output": {
              "devicePool": {}
            }
          }
```

### `UpdateInstanceProfile`

- Updates information about an existing private device instance profile.
- HTTP: `POST /` with `X-Amz-Target: DeviceFarm_20150623.UpdateInstanceProfile`
- CLI: `aws devicefarm update-instance-profile`
- boto3: `update_instance_profile` (client `devicefarm`)
- IAM actions: `devicefarm:UpdateInstanceProfile`

Request (`UpdateInstanceProfileRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 32..1011; pattern `^arn:aws:devicefarm:.+$` | The Amazon Resource Name (ARN) of the instance profile. |
| `name` | string | no | length 0..256 | The updated name for your instance profile. |
| `description` | string | no | length 0..16384 | The updated description for your instance profile. |
| `packageCleanup` | boolean | no |  | The updated choice for whether you want to specify package cleanup. The default value is `false` for private devices. |
| `excludeAppPackagesFromCleanup` | list<string> | no |  | An array of strings that specifies the list of app packages that should not be cleaned up from the device after a test run is over.<br>The list of packages is only considered if you set `packageCleanup` to `true`. |
| `rebootAfterUse` | boolean | no |  | The updated choice for whether you want to reboot the device after use. The default value is `true`. |

Response (`UpdateInstanceProfileResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `instanceProfile` | [InstanceProfile](shapes-1.md#instanceprofile) |  | An object that contains information about your instance profile. |

Errors: [`ArgumentException`](shapes-1.md#argumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceAccountException`](shapes-1.md#serviceaccountexception)

### `UpdateNetworkProfile`

- Updates the network profile.
- HTTP: `POST /` with `X-Amz-Target: DeviceFarm_20150623.UpdateNetworkProfile`
- CLI: `aws devicefarm update-network-profile`
- boto3: `update_network_profile` (client `devicefarm`)
- IAM actions: `devicefarm:UpdateNetworkProfile`

Request (`UpdateNetworkProfileRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 32..1011; pattern `^arn:aws:devicefarm:.+$` | The Amazon Resource Name (ARN) of the project for which you want to update network profile settings. |
| `name` | string | no | length 0..256 | The name of the network profile about which you are returning information. |
| `description` | string | no | length 0..16384 | The description of the network profile about which you are returning information. |
| `type` | [NetworkProfileType](shapes-1.md#networkprofiletype) | no |  | The type of network profile to return information about. Valid values are listed here. |
| `uplinkBandwidthBits` | long | no |  | The data throughput rate in bits per second, as an integer from 0 to 104857600. |
| `downlinkBandwidthBits` | long | no |  | The data throughput rate in bits per second, as an integer from 0 to 104857600. |
| `uplinkDelayMs` | long | no |  | Delay time for all packets to destination in milliseconds as an integer from 0 to 2000. |
| `downlinkDelayMs` | long | no |  | Delay time for all packets to destination in milliseconds as an integer from 0 to 2000. |
| `uplinkJitterMs` | long | no |  | Time variation in the delay of received packets in milliseconds as an integer from 0 to 2000. |
| `downlinkJitterMs` | long | no |  | Time variation in the delay of received packets in milliseconds as an integer from 0 to 2000. |
| `uplinkLossPercent` | integer | no | range 0..100; model default `0` | Proportion of transmitted packets that fail to arrive from 0 to 100 percent. |
| `downlinkLossPercent` | integer | no | range 0..100; model default `0` | Proportion of received packets that fail to arrive from 0 to 100 percent. |

Response (`UpdateNetworkProfileResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `networkProfile` | [NetworkProfile](shapes-1.md#networkprofile) |  | A list of the available network profiles. |

Errors: [`ArgumentException`](shapes-1.md#argumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceAccountException`](shapes-1.md#serviceaccountexception)

### `UpdateProject`

- Modifies the specified project name, given the project ARN and a new name.
- HTTP: `POST /` with `X-Amz-Target: DeviceFarm_20150623.UpdateProject`
- CLI: `aws devicefarm update-project`
- boto3: `update_project` (client `devicefarm`)
- IAM actions: `devicefarm:UpdateProject`, `iam:PassRole`

Request (`UpdateProjectRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 32..1011; pattern `^arn:aws:devicefarm:.+$` | The Amazon Resource Name (ARN) of the project whose name to update. |
| `name` | string | no | length 0..256 | A string that represents the new name of the project that you are updating. |
| `defaultJobTimeoutMinutes` | integer | no |  | The number of minutes a test run in the project executes before it times out. |
| `vpcConfig` | [VpcConfig](shapes-1.md#vpcconfig) | no |  | The VPC security groups and subnets that are attached to a project. |
| `environmentVariables` | list<[EnvironmentVariable](shapes-1.md#environmentvariable)> | no | length 1..32 | A set of environment variables which are used by default for all runs in the project. These environment variables are applied to the test run during the execution of a test spec file.<br>For more information about using test spec files, please see [Custom test environments](https://docs.aws.amazon.com/devicefarm/latest/developerguide/custom-test-environments.html) in AWS Device Farm. |
| `executionRoleArn` | string | no | length 20..2048; pattern `^arn:aws:iam::[0-9]{12}:role/.+$` | An IAM role to be assumed by the test host for all runs in the project. |

Response (`UpdateProjectResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `project` | [Project](shapes-1.md#project) |  | The project to update. |

Errors: [`ArgumentException`](shapes-1.md#argumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceAccountException`](shapes-1.md#serviceaccountexception)

### `UpdateTestGridProject`

- Change details of a project.
- HTTP: `POST /` with `X-Amz-Target: DeviceFarm_20150623.UpdateTestGridProject`
- CLI: `aws devicefarm update-test-grid-project`
- boto3: `update_test_grid_project` (client `devicefarm`)
- IAM actions: `devicefarm:UpdateTestGridProject`

Request (`UpdateTestGridProjectRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `projectArn` | string | yes | length 32..1011; pattern `^arn:aws:devicefarm:.+$` | ARN of the project to update. |
| `name` | string | no | length 1..64; pattern `\S` | Human-readable name for the project. |
| `description` | string | no | length 1..2048; pattern `\S` | Human-readable description for the project. |
| `vpcConfig` | [TestGridVpcConfig](shapes-1.md#testgridvpcconfig) | no |  | The VPC security groups and subnets that are attached to a project. |

Response (`UpdateTestGridProjectResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `testGridProject` | [TestGridProject](shapes-1.md#testgridproject) |  | The project, including updated information. |

Errors: [`ArgumentException`](shapes-1.md#argumentexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `UpdateUpload`

- Updates an uploaded test spec.
- HTTP: `POST /` with `X-Amz-Target: DeviceFarm_20150623.UpdateUpload`
- CLI: `aws devicefarm update-upload`
- boto3: `update_upload` (client `devicefarm`)
- IAM actions: `devicefarm:UpdateUpload`

Request (`UpdateUploadRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 32..1011; pattern `^arn:aws:devicefarm:.+$` | The Amazon Resource Name (ARN) of the uploaded test spec. |
| `name` | string | no | length 0..256 | The upload's test spec file name. The name must not contain any forward slashes (/). The test spec file name must end with the `.yaml` or `.yml` file extension. |
| `contentType` | string | no | length 0..64 | The upload's content type (for example, `application/x-yaml`). |
| `editContent` | boolean | no |  | Set to true if the YAML file has changed and must be updated. Otherwise, set to false. |

Response (`UpdateUploadResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `upload` | [Upload](shapes-1.md#upload) |  | A test spec uploaded to Device Farm. |

Errors: [`ArgumentException`](shapes-1.md#argumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceAccountException`](shapes-1.md#serviceaccountexception)

### `UpdateVPCEConfiguration`

- Updates information about an Amazon Virtual Private Cloud (VPC) endpoint configuration.
- HTTP: `POST /` with `X-Amz-Target: DeviceFarm_20150623.UpdateVPCEConfiguration`
- CLI: `aws devicefarm update-vpce-configuration`
- boto3: `update_vpce_configuration` (client `devicefarm`)
- IAM actions: `devicefarm:UpdateVPCEConfiguration`

Request (`UpdateVPCEConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 32..1011; pattern `^arn:aws:devicefarm:.+$` | The Amazon Resource Name (ARN) of the VPC endpoint configuration you want to update. |
| `vpceConfigurationName` | string | no | length 0..1024 | The friendly name you give to your VPC endpoint configuration to manage your configurations more easily. |
| `vpceServiceName` | string | no | length 0..2048 | The name of the VPC endpoint service running in your AWS account that you want Device Farm to test. |
| `serviceDnsName` | string | no | length 0..2048 | The DNS (domain) name used to connect to your private service in your VPC. The DNS name must not already be in use on the internet. |
| `vpceConfigurationDescription` | string | no | length 0..2048 | An optional description that provides details about your VPC endpoint configuration. |

Response (`UpdateVPCEConfigurationResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `vpceConfiguration` | [VPCEConfiguration](shapes-1.md#vpceconfiguration) |  | An object that contains information about your VPC endpoint configuration. |

Errors: [`ArgumentException`](shapes-1.md#argumentexception), [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceAccountException`](shapes-1.md#serviceaccountexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/device-farm/service/2015-06-23/device-farm-2015-06-23.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_devicefarm.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/devicefarm/2015-06-23/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/devicefarm/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
