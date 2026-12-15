---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/imagebuilder/service/2019-12-02/imagebuilder-2019-12-02.json
---

# EC2 Image Builder operations (imagebuilder) (part 3/4)

## Signature / Usage

Operations of `imagebuilder` (sdkId `imagebuilder`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `ListImagePackages`

- Lists the packages that are associated with an image build version, as determined by Amazon Web Services Systems Manager Inventory at build time.
- HTTP: `POST /ListImagePackages` (success 200)
- CLI: `aws imagebuilder list-image-packages`
- boto3: `list_image_packages` (client `imagebuilder`)
- IAM actions: `imagebuilder:ListImagePackages`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `imagePackageList`, pageSize `maxResults`

Request (`ListImagePackagesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `imageBuildVersionArn` | string | body | yes | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws(?:-[a-z-]+)?):image/[a-z0-9-_]+/[0-9]+\.[0-9]+\.[0-9]+/[0-9]+$` | The Amazon Resource Name (ARN) of the image build version whose packages you want to list. The value must be a full build version ARN. |
| `maxResults` | integer | body | no | range 1..100 | The maximum number of items to return in a single request. If you don't specify a value, Image Builder returns up to 25 items. The largest page size that you can request is 100 items. A page can contain fewer items than the maximum, with a `nextToken` to continue paging. |
| `nextToken` | string | body | no | length 1..65535 | A token to specify where to start paginating. Use the `nextToken` value from a previously truncated response. |

Response (`ListImagePackagesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `requestId` | string | body | length 1..1024 | The request ID that uniquely identifies this request. |
| `imagePackageList` | list<[ImagePackage](shapes-1.md#imagepackage)> | body |  | The list of Image Packages returned in the response. |
| `nextToken` | string | body | length 1..65535 | The next token used for paginated responses. When this field isn't empty, there are additional elements that the service hasn't included in this request. Use this token with the next request to retrieve additional objects. |

Errors: [`CallRateLimitExceededException`](shapes-1.md#callratelimitexceededexception), [`ClientException`](shapes-1.md#clientexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InvalidPaginationTokenException`](shapes-1.md#invalidpaginationtokenexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceException`](shapes-1.md#serviceexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `ListImagePackages`, lines 11103-11134 of the model file, verbatim): List the packages in an image build version

```json
          {
            "title": "List the packages in an image build version",
            "documentation": "The following example lists the operating system packages that Image Builder detected in the specified image build version.",
            "input": {
              "imageBuildVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-recipe/1.0.0/1"
            },
            "output": {
              "requestId": "0363bd96-1a54-4736-a307-7ac6095744e0",
              "imagePackageList": [
                {
                  "packageName": "passwd",
                  "packageVersion": "0.80"
                },
                {
                  "packageName": "dracut-config-ec2",
                  "packageVersion": "3.1"
                },
                {
                  "packageName": "libsolv",
                  "packageVersion": "0.7.22"
                },
                {
                  "packageName": "libxcrypt",
                  "packageVersion": "4.4.33"
                },
                {
                  "packageName": "python3-policycoreutils",
                  "packageVersion": "3.4"
                }
              ]
            }
          }
```

### `ListImagePipelineImages`

- Returns a list of images created by the specified pipeline.
- HTTP: `POST /ListImagePipelineImages` (success 200)
- CLI: `aws imagebuilder list-image-pipeline-images`
- boto3: `list_image_pipeline_images` (client `imagebuilder`)
- IAM actions: `imagebuilder:ListImagePipelineImages`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `imageSummaryList`, pageSize `maxResults`

Request (`ListImagePipelineImagesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `imagePipelineArn` | string | body | yes | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws):image-pipeline/[a-z0-9-_]+$` | The Amazon Resource Name (ARN) of the image pipeline whose images you want to view.<br>If the ARN that you specify doesn't exist, Image Builder returns an empty list rather than a `ResourceNotFoundException` error. |
| `filters` | list<[Filter](shapes-1.md#filter)> | body | no | length 1..10 | Use the following filters to streamline results:<br>- `name`<br>- `version` |
| `maxResults` | integer | body | no | range 1..100 | The maximum number of items to return in a single request. If you don't specify a value, Image Builder returns up to 25 items. The largest page size that you can request is 100 items. A page can contain fewer items than the maximum, with a `nextToken` to continue paging. |
| `nextToken` | string | body | no | length 1..65535 | A token to specify where to start paginating. Use the `nextToken` value from a previously truncated response. |

Response (`ListImagePipelineImagesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `requestId` | string | body | length 1..1024 | The request ID that uniquely identifies this request. |
| `imageSummaryList` | list<[ImageSummary](shapes-1.md#imagesummary)> | body |  | The list of images built by this pipeline. |
| `nextToken` | string | body | length 1..65535 | The next token used for paginated responses. When this field isn't empty, there are additional elements that the service hasn't included in this request. Use this token with the next request to retrieve additional objects. |

Errors: [`CallRateLimitExceededException`](shapes-1.md#callratelimitexceededexception), [`ClientException`](shapes-1.md#clientexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InvalidPaginationTokenException`](shapes-1.md#invalidpaginationtokenexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceException`](shapes-1.md#serviceexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `ListImagePipelineImages`, lines 11239-11266 of the model file, verbatim): List the images that an image pipeline created

```json
          {
            "title": "List the images that an image pipeline created",
            "documentation": "The following example lists the images that the specified pipeline created, including a build that is still in progress.",
            "input": {
              "imagePipelineArn": "arn:aws:imagebuilder:us-west-2:111122223333:image-pipeline/my-example-pipeline"
            },
            "output": {
              "requestId": "071a0ecb-b07d-4485-832c-e6b88de8ebed",
              "imageSummaryList": [
                {
                  "arn": "arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-recipe/1.0.0/1",
                  "name": "my-example-recipe",
                  "type": "AMI",
                  "version": "1.0.0/1",
                  "platform": "Linux",
                  "state": {
                    "status": "BUILDING"
                  },
                  "owner": "111122223333",
                  "dateCreated": "2026-09-09T19:39:20.458Z",
                  "outputResources": {
                    "amis": []
                  },
                  "buildType": "USER_INITIATED"
                }
              ]
            }
          }
```

### `ListImagePipelines`

- Returns a list of image pipelines.
- HTTP: `POST /ListImagePipelines` (success 200)
- CLI: `aws imagebuilder list-image-pipelines`
- boto3: `list_image_pipelines` (client `imagebuilder`)
- IAM actions: `imagebuilder:ListImagePipelines`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `imagePipelineList`, pageSize `maxResults`

Request (`ListImagePipelinesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `filters` | list<[Filter](shapes-1.md#filter)> | body | no | length 1..10 | Use the following filters to streamline results:<br>- `description`<br>- `distributionConfigurationArn`<br>- `imageRecipeArn`<br>- `infrastructureConfigurationArn`<br>- `name`<br>- `status` |
| `maxResults` | integer | body | no | range 1..100 | The maximum number of items to return in a single request. If you don't specify a value, Image Builder returns up to 25 items. The largest page size that you can request is 100 items. A page can contain fewer items than the maximum, with a `nextToken` to continue paging. |
| `nextToken` | string | body | no | length 1..65535 | A token to specify where to start paginating. Use the `nextToken` value from a previously truncated response. |

Response (`ListImagePipelinesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `requestId` | string | body | length 1..1024 | The request ID that uniquely identifies this request. |
| `imagePipelineList` | list<[ImagePipeline](shapes-2.md#imagepipeline)> | body |  | The list of image pipelines. |
| `nextToken` | string | body | length 1..65535 | The next token used for paginated responses. When this field isn't empty, there are additional elements that the service hasn't included in this request. Use this token with the next request to retrieve additional objects. |

Errors: [`CallRateLimitExceededException`](shapes-1.md#callratelimitexceededexception), [`ClientException`](shapes-1.md#clientexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InvalidPaginationTokenException`](shapes-1.md#invalidpaginationtokenexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ServiceException`](shapes-1.md#serviceexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `ListImagePipelines`, lines 11374-11412 of the model file, verbatim): List image pipelines filtered by name

```json
          {
            "title": "List image pipelines filtered by name",
            "documentation": "The following example lists the image pipelines in your account, using a filter to match a specific pipeline name.",
            "input": {
              "filters": [
                {
                  "name": "name",
                  "values": [
                    "my-example-pipeline"
                  ]
                }
              ]
            },
            "output": {
              "requestId": "b818f3f9-b851-4de7-95f3-8fabed4e1841",
              "imagePipelineList": [
                {
                  "arn": "arn:aws:imagebuilder:us-west-2:111122223333:image-pipeline/my-example-pipeline",
                  "name": "my-example-pipeline",
                  "description": "Builds a new version of my image every Sunday",
                  "platform": "Linux",
                  "enhancedImageMetadataEnabled": true,
                  "imageRecipeArn": "arn:aws:imagebuilder:us-west-2:111122223333:image-recipe/my-example-recipe/1.0.0",
                  "infrastructureConfigurationArn": "arn:aws:imagebuilder:us-west-2:111122223333:infrastructure-configuration/my-example-infrastructure",
                  "imageTestsConfiguration": {
                    "imageTestsEnabled": true,
                    "timeoutMinutes": 720
                  },
                  "schedule": {
                    "scheduleExpression": "cron(0 9 ? * SUN *)",
                    "pipelineExecutionStartCondition": "EXPRESSION_MATCH_AND_DEPENDENCY_UPDATES_AVAILABLE"
                  },
                  "status": "ENABLED",
                  "dateCreated": "2026-09-09T19:52:05.146Z",
                  "dateUpdated": "2026-09-09T19:52:05.146Z"
                }
              ]
            }
          }
```

### `ListImageRecipes`

- Returns a list of image recipes.
- HTTP: `POST /ListImageRecipes` (success 200)
- CLI: `aws imagebuilder list-image-recipes`
- boto3: `list_image_recipes` (client `imagebuilder`)
- IAM actions: `imagebuilder:ListImageRecipes`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `imageRecipeSummaryList`, pageSize `maxResults`

Request (`ListImageRecipesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `owner` | [Ownership](shapes-1.md#ownership) | body | no |  | You can specify the recipe owner to filter results by that owner. By default, this request will only show image recipes owned by your account. To filter by a different owner, specify one of the `Valid Values` that are listed for this parameter. |
| `filters` | list<[Filter](shapes-1.md#filter)> | body | no | length 1..10 | Use the following filters to streamline results:<br>- `name`<br>- `parentImage`<br>- `platform` |
| `maxResults` | integer | body | no | range 1..100 | The maximum number of items to return in a single request. If you don't specify a value, Image Builder returns up to 25 items. The largest page size that you can request is 100 items. A page can contain fewer items than the maximum, with a `nextToken` to continue paging. |
| `nextToken` | string | body | no | length 1..65535 | A token to specify where to start paginating. Use the `nextToken` value from a previously truncated response. |

Response (`ListImageRecipesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `requestId` | string | body | length 1..1024 | The request ID that uniquely identifies this request. |
| `imageRecipeSummaryList` | list<[ImageRecipeSummary](shapes-1.md#imagerecipesummary)> | body |  | A list of `ImageRecipeSummary` objects that contain identifying characteristics for the image recipe, such as the name, the Amazon Resource Name (ARN), and the date created, along with other key details. |
| `nextToken` | string | body | length 1..65535 | The next token used for paginated responses. When this field isn't empty, there are additional elements that the service hasn't included in this request. Use this token with the next request to retrieve additional objects. |

Errors: [`CallRateLimitExceededException`](shapes-1.md#callratelimitexceededexception), [`ClientException`](shapes-1.md#clientexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InvalidPaginationTokenException`](shapes-1.md#invalidpaginationtokenexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ServiceException`](shapes-1.md#serviceexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `ListImageRecipes`, lines 11513-11540 of the model file, verbatim): List the image recipes that you own

```json
          {
            "title": "List the image recipes that you own",
            "documentation": "The following example lists the image recipes that you own.",
            "input": {
              "owner": "Self"
            },
            "output": {
              "requestId": "4b036f1a-3716-441d-a401-419249f6569e",
              "imageRecipeSummaryList": [
                {
                  "arn": "arn:aws:imagebuilder:us-west-2:111122223333:image-recipe/my-example-linux-recipe/1.0.0",
                  "name": "my-example-linux-recipe",
                  "platform": "Linux",
                  "owner": "111122223333",
                  "parentImage": "arn:aws:imagebuilder:us-west-2:aws:image/amazon-linux-2023-x86/x.x.x",
                  "dateCreated": "2026-09-09T19:30:33.064Z"
                },
                {
                  "arn": "arn:aws:imagebuilder:us-west-2:111122223333:image-recipe/my-example-windows-recipe/1.0.0",
                  "name": "my-example-windows-recipe",
                  "platform": "Windows",
                  "owner": "111122223333",
                  "parentImage": "arn:aws:imagebuilder:us-west-2:aws:image/windows-server-2022-english-full-base-x86/x.x.x",
                  "dateCreated": "2026-09-09T19:30:35.110Z"
                }
              ]
            }
          }
```

### `ListImageScanFindingAggregations`

- Returns a list of image scan aggregations for your account. You can filter by the type of key that Image Builder uses to group results. For example, if you want to get a list of findings by severity level for one of your pipelines, you might specify your pipeline with the `imagePipelineArn` filter. If you don't specify a filter, Image Builder returns an aggregation for your account.<br>To streamline results, you can use the following filters in your request:<br>- `imageBuildVersionArn`<br>- `imagePipelineArn`<br>- `vulnerabilityId`
- HTTP: `POST /ListImageScanFindingAggregations` (success 200)
- CLI: `aws imagebuilder list-image-scan-finding-aggregations`
- boto3: `list_image_scan_finding_aggregations` (client `imagebuilder`)
- IAM actions: `imagebuilder:ListImageScanFindingAggregations`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `responses`

Request (`ListImageScanFindingAggregationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `filter` | [Filter](shapes-1.md#filter) | body | no |  | A filter name and value pair that determines the type of aggregation that Image Builder returns. Use one of the following filter names:<br>- `imageBuildVersionArn`<br>- `imagePipelineArn`<br>- `vulnerabilityId`<br>If you don't specify a filter, Image Builder returns an aggregation for your account. |
| `nextToken` | string | body | no | length 1..65535 | A token to specify where to start paginating. Use the `nextToken` value from a previously truncated response. |

Response (`ListImageScanFindingAggregationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `requestId` | string | body | length 1..1024 | The request ID that uniquely identifies this request. |
| `aggregationType` | string | body | length 1..1024 | The aggregation type specifies what type of key is used to group the image scan findings. Image Builder returns results based on the request filter. If you didn't specify a filter in the request, the type defaults to `accountId`.<br>Aggregation types<br>- accountId<br>- imageBuildVersionArn<br>- imagePipelineArn<br>- vulnerabilityId<br>Each aggregation includes counts by severity level for medium severity and higher level findings, plus a total for all of the findings for each key value. |
| `responses` | list<[ImageScanFindingAggregation](shapes-2.md#imagescanfindingaggregation)> | body |  | An array of image scan finding aggregations that match the filter criteria. |
| `nextToken` | string | body | length 1..65535 | The next token used for paginated responses. When this field isn't empty, there are additional elements that the service hasn't included in this request. Use this token with the next request to retrieve additional objects. |

Errors: [`CallRateLimitExceededException`](shapes-1.md#callratelimitexceededexception), [`ClientException`](shapes-1.md#clientexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InvalidPaginationTokenException`](shapes-1.md#invalidpaginationtokenexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ServiceException`](shapes-1.md#serviceexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `ListImageScanFindingAggregations`, lines 11647-11675 of the model file, verbatim): List image scan finding aggregations for an image pipeline

```json
          {
            "title": "List image scan finding aggregations for an image pipeline",
            "documentation": "The following example aggregates vulnerability findings for images that the specified pipeline created, with counts grouped by severity level.",
            "input": {
              "filter": {
                "name": "imagePipelineArn",
                "values": [
                  "arn:aws:imagebuilder:us-west-2:111122223333:image-pipeline/my-example-pipeline"
                ]
              }
            },
            "output": {
              "requestId": "b1c9dd23-7a9c-4a52-a1f7-3b8e9e17b2c4",
              "aggregationType": "imagePipelineArn",
              "responses": [
                {
                  "imagePipelineAggregation": {
                    "imagePipelineArn": "arn:aws:imagebuilder:us-west-2:111122223333:image-pipeline/my-example-pipeline",
                    "severityCounts": {
                      "all": 25,
                      "critical": 1,
                      "high": 7,
                      "medium": 12
                    }
                  }
                }
              ]
            }
          }
```

### `ListImageScanFindings`

- Returns a list of image scan findings for your account. Amazon Inspector generates the findings when it scans images that have scanning enabled.
- HTTP: `POST /ListImageScanFindings` (success 200)
- CLI: `aws imagebuilder list-image-scan-findings`
- boto3: `list_image_scan_findings` (client `imagebuilder`)
- IAM actions: `imagebuilder:ListImageScanFindings`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `findings`, pageSize `maxResults`

Request (`ListImageScanFindingsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `filters` | list<[ImageScanFindingsFilter](shapes-1.md#imagescanfindingsfilter)> | body | no | length 1..1 | An array of name value pairs that you can use to filter your results. You can use the following filters to streamline results:<br>- `imageBuildVersionArn` – Filters findings by the image build version that was scanned.<br>- `imagePipelineArn` – Filters findings by the pipeline that created the scanned image.<br>- `vulnerabilityId` – Filters findings by vulnerability ID, for example a CVE ID.<br>- `severity` – Filters findings by severity level.<br>If you don't request a filter, then all findings in your account are listed. |
| `maxResults` | integer | body | no | range 1..100 | The maximum number of items to return in a single request. If you don't specify a value, Image Builder returns up to 25 items. The largest page size that you can request is 100 items. A page can contain fewer items than the maximum, with a `nextToken` to continue paging. |
| `nextToken` | string | body | no | length 1..65535 | A token to specify where to start paginating. Use the `nextToken` value from a previously truncated response. |

Response (`ListImageScanFindingsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `requestId` | string | body | length 1..1024 | The request ID that uniquely identifies this request. |
| `findings` | list<[ImageScanFinding](shapes-2.md#imagescanfinding)> | body |  | The image scan findings for your account that meet your request filter criteria. |
| `nextToken` | string | body | length 1..65535 | The next token used for paginated responses. When this field isn't empty, there are additional elements that the service hasn't included in this request. Use this token with the next request to retrieve additional objects. |

Errors: [`CallRateLimitExceededException`](shapes-1.md#callratelimitexceededexception), [`ClientException`](shapes-1.md#clientexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InvalidPaginationTokenException`](shapes-1.md#invalidpaginationtokenexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ServiceException`](shapes-1.md#serviceexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `ListImageScanFindings`, lines 11775-11857 of the model file, verbatim): List vulnerability findings for an image build

```json
          {
            "title": "List vulnerability findings for an image build",
            "documentation": "The following example lists the vulnerability findings that Amazon Inspector detected for the specified image build version.",
            "input": {
              "filters": [
                {
                  "name": "imageBuildVersionArn",
                  "values": [
                    "arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-recipe/1.0.0/1"
                  ]
                }
              ]
            },
            "output": {
              "requestId": "233de8e7-3b58-4319-a6af-f6774cf7d371",
              "findings": [
                {
                  "awsAccountId": "111122223333",
                  "imageBuildVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-recipe/1.0.0/1",
                  "imagePipelineArn": "arn:aws:imagebuilder:us-west-2:111122223333:image-pipeline/my-example-pipeline",
                  "type": "PACKAGE_VULNERABILITY",
                  "description": "In the Linux kernel, the following vulnerability has been resolved:\n\nvirtio: break and reset virtio devices on device_shutdown()",
                  "title": "CVE-2025-38064 - kernel",
                  "remediation": {
                    "recommendation": {
                      "text": "None Provided"
                    }
                  },
                  "severity": "HIGH",
                  "firstObservedAt": "2026-01-06T20:12:57Z",
                  "updatedAt": "2026-01-06T20:12:57Z",
                  "inspectorScore": 7.0,
                  "inspectorScoreDetails": {
                    "adjustedCvss": {
                      "scoreSource": "AMAZON_CVE",
                      "cvssSource": "AMAZON_CVE",
                      "version": "3.1",
                      "score": 7.0,
                      "scoringVector": "CVSS:3.1/AV:L/AC:H/PR:L/UI:N/S:U/C:H/I:H/A:H",
                      "adjustments": []
                    }
                  },
                  "packageVulnerabilityDetails": {
                    "vulnerabilityId": "CVE-2025-38064",
                    "vulnerablePackages": [
                      {
                        "name": "kernel",
                        "version": "4.14.355",
                        "epoch": 0,
                        "release": "280.652.amzn2",
                        "arch": "X86_64",
                        "packageManager": "OS",
                        "fixedInVersion": "0:5.15.189-131.202.amzn2",
                        "remediation": "yum update kernel"
                      }
                    ],
                    "source": "AMAZON_CVE",
                    "cvss": [
                      {
                        "baseScore": 7.0,
                        "scoringVector": "CVSS:3.1/AV:L/AC:H/PR:L/UI:N/S:U/C:H/I:H/A:H",
                        "version": "3.1",
                        "source": "AMAZON_CVE"
                      }
                    ],
                    "relatedVulnerabilities": [
                      "ALAS2-2025-2955",
                      "ALAS2023-2025-1130"
                    ],
                    "sourceUrl": "https://alas.aws.amazon.com/cve/json/v1/CVE-2025-38064.json",
                    "vendorSeverity": "Important",
                    "vendorCreatedAt": "2025-06-18T00:00:00Z",
                    "vendorUpdatedAt": "2025-06-25T00:00:00Z",
                    "referenceUrls": [
                      "https://alas.aws.amazon.com/AL2/ALAS2-2025-2955.html",
                      "https://alas.aws.amazon.com/AL2023/ALAS2023-2025-1130.html"
                    ]
                  },
                  "fixAvailable": "YES"
                }
              ]
            }
          }
```

### `ListImages`

- Returns the list of images that you have access to.
- HTTP: `POST /ListImages` (success 200)
- CLI: `aws imagebuilder list-images`
- boto3: `list_images` (client `imagebuilder`)
- IAM actions: `imagebuilder:ListImages`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `imageVersionList`, pageSize `maxResults`

Request (`ListImagesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `owner` | [Ownership](shapes-1.md#ownership) | body | no |  | Filters the list to images owned by you, by Amazon, or shared with you by other accounts. By default, only your account's images are returned. |
| `filters` | list<[Filter](shapes-1.md#filter)> | body | no | length 1..10 | Use the following filters to streamline results:<br>- `name`<br>- `osVersion`<br>- `platform`<br>- `type`<br>- `version` |
| `byName` | boolean | body | no | model default `false` | Specifies whether to return one entry per image name, with all versions of each image aggregated. Defaults to `false`, which returns one entry per image version. You can't combine this option with the `version` filter. |
| `maxResults` | integer | body | no | range 1..100 | The maximum number of items to return in a single request. If you don't specify a value, Image Builder returns up to 25 items. The largest page size that you can request is 100 items. A page can contain fewer items than the maximum, with a `nextToken` to continue paging. |
| `nextToken` | string | body | no | length 1..65535 | A token to specify where to start paginating. Use the `nextToken` value from a previously truncated response. |
| `includeDeprecated` | boolean | body | no |  | Specifies whether to include deprecated Amazon-managed images in the results. Deprecated images that you own are always returned. Defaults to `false`. |

Response (`ListImagesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `requestId` | string | body | length 1..1024 | The request ID that uniquely identifies this request. |
| `imageVersionList` | list<[ImageVersion](shapes-1.md#imageversion)> | body |  | The list of image semantic versions.<br>Note:<br>The semantic version has four nodes: \<major>.\<minor>.\<patch>/\<build>. You can assign values for the first three, and can filter on all of them.<br>Filtering: You can use wildcards (x) to specify the most recent versions or nodes when selecting the base image or components for your recipe. When you use a wildcard in any node, all nodes to the right of the first wildcard must also be wildcards. |
| `nextToken` | string | body | length 1..65535 | The next token used for paginated responses. When this field isn't empty, there are additional elements that the service hasn't included in this request. Use this token with the next request to retrieve additional objects. |

Errors: [`CallRateLimitExceededException`](shapes-1.md#callratelimitexceededexception), [`ClientException`](shapes-1.md#clientexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InvalidPaginationTokenException`](shapes-1.md#invalidpaginationtokenexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ServiceException`](shapes-1.md#serviceexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `ListImages`, lines 11958-12003 of the model file, verbatim): List images that you own

```json
          {
            "title": "List images that you own",
            "documentation": "The following example lists the image versions that you own. Setting byName to false returns each image version as its own entry, instead of grouping build versions under their image name.",
            "input": {
              "owner": "Self",
              "byName": false
            },
            "output": {
              "requestId": "19794296-a45f-4079-8741-e00d3c916318",
              "imageVersionList": [
                {
                  "arn": "arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-recipe/1.0.0",
                  "name": "my-example-recipe",
                  "type": "AMI",
                  "version": "1.0.0",
                  "platform": "Linux",
                  "osVersion": "Amazon Linux 2023",
                  "owner": "111122223333",
                  "dateCreated": "2026-09-09T19:12:18.677Z",
                  "buildType": "USER_INITIATED"
                },
                {
                  "arn": "arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-windows-image/1.0.0",
                  "name": "my-example-windows-image",
                  "type": "AMI",
                  "version": "1.0.0",
                  "platform": "Windows",
                  "osVersion": "Microsoft Windows Server 2025",
                  "owner": "111122223333",
                  "dateCreated": "2026-03-10T19:57:27.323Z",
                  "buildType": "USER_INITIATED"
                },
                {
                  "arn": "arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-windows-image/1.0.1",
                  "name": "my-example-windows-image",
                  "type": "AMI",
                  "version": "1.0.1",
                  "platform": "Windows",
                  "osVersion": "Microsoft Windows Server 2025",
                  "owner": "111122223333",
                  "dateCreated": "2026-03-10T20:32:31.795Z",
                  "buildType": "USER_INITIATED"
                }
              ]
            }
          }
```

### `ListInfrastructureConfigurations`

- Returns a list of infrastructure configurations.
- HTTP: `POST /ListInfrastructureConfigurations` (success 200)
- CLI: `aws imagebuilder list-infrastructure-configurations`
- boto3: `list_infrastructure_configurations` (client `imagebuilder`)
- IAM actions: `imagebuilder:ListInfrastructureConfigurations`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `infrastructureConfigurationSummaryList`, pageSize `maxResults`

Request (`ListInfrastructureConfigurationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `filters` | list<[Filter](shapes-1.md#filter)> | body | no | length 1..10 | You can filter on `name` to streamline results. |
| `maxResults` | integer | body | no | range 1..100 | The maximum number of items to return in a single request. If you don't specify a value, Image Builder returns up to 25 items. The largest page size that you can request is 100 items. A page can contain fewer items than the maximum, with a `nextToken` to continue paging. |
| `nextToken` | string | body | no | length 1..65535 | A token to specify where to start paginating. Use the `nextToken` value from a previously truncated response. |

Response (`ListInfrastructureConfigurationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `requestId` | string | body | length 1..1024 | The request ID that uniquely identifies this request. |
| `infrastructureConfigurationSummaryList` | list<[InfrastructureConfigurationSummary](shapes-2.md#infrastructureconfigurationsummary)> | body |  | The list of infrastructure configurations. |
| `nextToken` | string | body | length 1..65535 | The next token used for paginated responses. When this field isn't empty, there are additional elements that the service hasn't included in this request. Use this token with the next request to retrieve additional objects. |

Errors: [`CallRateLimitExceededException`](shapes-1.md#callratelimitexceededexception), [`ClientException`](shapes-1.md#clientexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InvalidPaginationTokenException`](shapes-1.md#invalidpaginationtokenexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ServiceException`](shapes-1.md#serviceexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `ListInfrastructureConfigurations`, lines 12123-12155 of the model file, verbatim): List infrastructure configurations by name

```json
          {
            "title": "List infrastructure configurations by name",
            "documentation": "The following example lists your infrastructure configurations, filtered to a specific resource name.",
            "input": {
              "filters": [
                {
                  "name": "name",
                  "values": [
                    "my-example-infrastructure-configuration"
                  ]
                }
              ]
            },
            "output": {
              "requestId": "dbadaf86-3a9d-48fc-8e34-6062ef0a70f2",
              "infrastructureConfigurationSummaryList": [
                {
                  "arn": "arn:aws:imagebuilder:us-west-2:111122223333:infrastructure-configuration/my-example-infrastructure-configuration",
                  "name": "my-example-infrastructure-configuration",
                  "description": "An example infrastructure configuration for Amazon Linux builds",
                  "dateCreated": "2026-09-09T19:37:17.350Z",
                  "tags": {
                    "Environment": "test"
                  },
                  "instanceTypes": [
                    "m5.large",
                    "m5.xlarge"
                  ],
                  "instanceProfileName": "EC2InstanceProfileForImageBuilder"
                }
              ]
            }
          }
```

### `ListLifecycleExecutionResources`

- Lists resources that the runtime instance of the image lifecycle identified for lifecycle actions.
- HTTP: `POST /ListLifecycleExecutionResources` (success 200)
- CLI: `aws imagebuilder list-lifecycle-execution-resources`
- boto3: `list_lifecycle_execution_resources` (client `imagebuilder`)
- IAM actions: `imagebuilder:ListLifecycleExecutionResources`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `resources`, pageSize `maxResults`

Request (`ListLifecycleExecutionResourcesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `lifecycleExecutionId` | string | body | yes | pattern `^lce-[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The unique identifier for a runtime instance of the lifecycle policy. |
| `parentResourceId` | string | body | no | length 1..1024 | The Amazon Resource Name (ARN) of an image build version to get the output resources for, such as AMIs or container images in Amazon ECR. You can get this value from the `resourceId` in the top-level response. If you leave this property empty, the response lists the Image Builder resources that the lifecycle execution identified for lifecycle actions. If the image build version that you specify in `parentResourceId` wasn't part of this lifecycle execution, the response contains an empty list. |
| `maxResults` | integer | body | no | range 1..100 | The maximum number of items to return in a single request. If you don't specify a value, Image Builder returns up to 25 items. The largest page size that you can request is 100 items. A page can contain fewer items than the maximum, with a `nextToken` to continue paging. |
| `nextToken` | string | body | no | length 1..65535 | A token to specify where to start paginating. Use the `nextToken` value from a previously truncated response. |

Response (`ListLifecycleExecutionResourcesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `lifecycleExecutionId` | string | body | pattern `^lce-[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The unique identifier for the runtime instance of the lifecycle policy. |
| `lifecycleExecutionState` | [LifecycleExecutionState](shapes-1.md#lifecycleexecutionstate) | body |  | The current state of the lifecycle runtime instance. |
| `resources` | list<[LifecycleExecutionResource](shapes-1.md#lifecycleexecutionresource)> | body |  | A list of resources that were identified for lifecycle actions. |
| `nextToken` | string | body | length 1..65535 | The next token used for paginated responses. When this field isn't empty, there are additional elements that the service hasn't included in this request. Use this token with the next request to retrieve additional objects. |

Errors: [`CallRateLimitExceededException`](shapes-1.md#callratelimitexceededexception), [`ClientException`](shapes-1.md#clientexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InvalidPaginationTokenException`](shapes-1.md#invalidpaginationtokenexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ServiceException`](shapes-1.md#serviceexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `ListLifecycleExecutionResources`, lines 12256-12269 of the model file, verbatim): List the resources that a lifecycle execution acted on

```json
          {
            "title": "List the resources that a lifecycle execution acted on",
            "documentation": "The following example lists the resources that the specified lifecycle execution acted on. For a scheduled resource state update that hasn't started to apply changes yet, the resources list is empty.",
            "input": {
              "lifecycleExecutionId": "lce-401aefc3-a829-46f6-8fc2-91497988a503"
            },
            "output": {
              "resources": [],
              "lifecycleExecutionId": "lce-401aefc3-a829-46f6-8fc2-91497988a503",
              "lifecycleExecutionState": {
                "status": "IN_PROGRESS"
              }
            }
          }
```

### `ListLifecycleExecutions`

- Retrieves the lifecycle runtime history for the specified resource.
- HTTP: `POST /ListLifecycleExecutions` (success 200)
- CLI: `aws imagebuilder list-lifecycle-executions`
- boto3: `list_lifecycle_executions` (client `imagebuilder`)
- IAM actions: `imagebuilder:ListLifecycleExecutions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `lifecycleExecutions`, pageSize `maxResults`

Request (`ListLifecycleExecutionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | body | no | range 1..100 | The maximum number of items to return in a single request. If you don't specify a value, Image Builder returns up to 25 items. The largest page size that you can request is 100 items. A page can contain fewer items than the maximum, with a `nextToken` to continue paging. |
| `nextToken` | string | body | no | length 1..65535 | A token to specify where to start paginating. Use the `nextToken` value from a previously truncated response. |
| `resourceArn` | string | body | yes | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws(?:-[a-z-]+)?\|third-party):(?:image-recipe\|container-recipe\|infrastructure-configuration\|distribution-configuration\|component\|image\|image-pipeline\|lifecycle-policy\|workflow\/(?:build\|test\|distribution))/[a-z0-9-_]+(?:/(?:(?:x\|[0-9]+)\.(?:x\|[0-9]+)\.(?:x\|[0-9]+))(?:/[0-9]+)?)?$` | The Amazon Resource Name (ARN) of the resource for which to list lifecycle executions. Specify a lifecycle policy ARN to list its executions, or an image build version ARN to list the executions that StartResourceStateUpdate started for that image. Other ARN types aren't valid for this request. |

Response (`ListLifecycleExecutionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `lifecycleExecutions` | list<[LifecycleExecution](shapes-1.md#lifecycleexecution)> | body |  | A list of lifecycle runtime instances for the specified resource. |
| `nextToken` | string | body | length 1..65535 | The next token used for paginated responses. When this field isn't empty, there are additional elements that the service hasn't included in this request. Use this token with the next request to retrieve additional objects. |

Errors: [`CallRateLimitExceededException`](shapes-1.md#callratelimitexceededexception), [`ClientException`](shapes-1.md#clientexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InvalidPaginationTokenException`](shapes-1.md#invalidpaginationtokenexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ServiceException`](shapes-1.md#serviceexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `ListLifecycleExecutions`, lines 12383-12403 of the model file, verbatim): List lifecycle executions for an image build version

```json
          {
            "title": "List lifecycle executions for an image build version",
            "documentation": "The following example lists the lifecycle executions that have run against the specified image build version. The execution shown was started with StartResourceStateUpdate rather than a lifecycle policy, so it has no lifecyclePolicyArn.",
            "input": {
              "resourceArn": "arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-recipe/1.0.0/1"
            },
            "output": {
              "lifecycleExecutions": [
                {
                  "lifecycleExecutionId": "lce-401aefc3-a829-46f6-8fc2-91497988a503",
                  "resourcesImpactedSummary": {
                    "hasImpactedResources": false
                  },
                  "state": {
                    "status": "IN_PROGRESS"
                  },
                  "startTime": "2026-09-09T21:42:29Z"
                }
              ]
            }
          }
```

### `ListLifecyclePolicies`

- Retrieves a list of lifecycle policies in your Amazon Web Services account.
- HTTP: `POST /ListLifecyclePolicies` (success 200)
- CLI: `aws imagebuilder list-lifecycle-policies`
- boto3: `list_lifecycle_policies` (client `imagebuilder`)
- IAM actions: `imagebuilder:ListLifecyclePolicies`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `lifecyclePolicySummaryList`, pageSize `maxResults`

Request (`ListLifecyclePoliciesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `filters` | list<[Filter](shapes-1.md#filter)> | body | no | length 1..10 | Use the following filters to streamline results: `name`, `resourceType`, and `status`. Filter names are matched exactly as shown. |
| `maxResults` | integer | body | no | range 1..100 | The maximum number of items to return in a single request. If you don't specify a value, Image Builder returns up to 25 items. The largest page size that you can request is 100 items. A page can contain fewer items than the maximum, with a `nextToken` to continue paging. |
| `nextToken` | string | body | no | length 1..65535 | A token to specify where to start paginating. Use the `nextToken` value from a previously truncated response. |

Response (`ListLifecyclePoliciesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `lifecyclePolicySummaryList` | list<[LifecyclePolicySummary](shapes-1.md#lifecyclepolicysummary)> | body |  | A list of lifecycle policies in your Amazon Web Services account that meet the criteria specified in the request. |
| `nextToken` | string | body | length 1..65535 | The next token used for paginated responses. When this field isn't empty, there are additional elements that the service hasn't included in this request. Use this token with the next request to retrieve additional objects. |

Errors: [`CallRateLimitExceededException`](shapes-1.md#callratelimitexceededexception), [`ClientException`](shapes-1.md#clientexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InvalidPaginationTokenException`](shapes-1.md#invalidpaginationtokenexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ServiceException`](shapes-1.md#serviceexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `ListLifecyclePolicies`, lines 12499-12534 of the model file, verbatim): List enabled lifecycle policies

```json
          {
            "title": "List enabled lifecycle policies",
            "documentation": "The following example lists the lifecycle policies in your account that have ENABLED status.",
            "input": {
              "filters": [
                {
                  "name": "status",
                  "values": [
                    "ENABLED"
                  ]
                }
              ]
            },
            "output": {
              "lifecyclePolicySummaryList": [
                {
                  "arn": "arn:aws:imagebuilder:us-west-2:111122223333:lifecycle-policy/my-example-ami-policy",
                  "name": "my-example-ami-policy",
                  "description": "Deletes AMI image builds after they reach 6 months old",
                  "status": "ENABLED",
                  "executionRole": "arn:aws:iam::111122223333:role/my-example-lifecycle-role",
                  "resourceType": "AMI_IMAGE",
                  "dateCreated": "2026-09-09T19:36:17Z"
                },
                {
                  "arn": "arn:aws:imagebuilder:us-west-2:111122223333:lifecycle-policy/my-example-container-policy",
                  "name": "my-example-container-policy",
                  "description": "Deletes container image builds after they reach 6 months old",
                  "status": "ENABLED",
                  "executionRole": "arn:aws:iam::111122223333:role/my-example-lifecycle-role",
                  "resourceType": "CONTAINER_IMAGE",
                  "dateCreated": "2026-09-09T19:36:19Z"
                }
              ]
            }
          }
```

### `ListTagsForResource`

- Returns the list of tags for the specified resource.
- HTTP: `GET /tags/{resourceArn}` (success 200)
- CLI: `aws imagebuilder list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `imagebuilder`)
- IAM actions: `imagebuilder:ListTagsForResource`

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws(?:-[a-z-]+)?\|third-party):(?:image-recipe\|container-recipe\|infrastructure-configuration\|distribution-configuration\|component\|image\|image-pipeline\|lifecycle-policy\|workflow\/(?:build\|test\|distribution))/[a-z0-9-_]+(?:/(?:(?:x\|[0-9]+)\.(?:x\|[0-9]+)\.(?:x\|[0-9]+))(?:/[0-9]+)?)?$` | The Amazon Resource Name (ARN) of the resource whose tags you want to retrieve. |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tags` | map<string, string> | body | length 1..50 | The tags for the specified resource. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceException`](shapes-1.md#serviceexception)

Example from the model (`smithy.api#examples` of `ListTagsForResource`, lines 12617-12629 of the model file, verbatim): List the tags for a resource

```json
          {
            "title": "List the tags for a resource",
            "documentation": "The following example lists the tags that are assigned to an existing component build version.",
            "input": {
              "resourceArn": "arn:aws:imagebuilder:us-west-2:111122223333:component/my-example-component/1.0.0/1"
            },
            "output": {
              "tags": {
                "CostCenter": "12345",
                "Environment": "Production"
              }
            }
          }
```

### `ListWaitingWorkflowSteps`

- Lists the workflow steps in your Amazon Web Services account that have paused at a `WaitForAction` step, and are waiting for you to respond. To send a response, call SendWorkflowStepAction.
- HTTP: `POST /ListWaitingWorkflowSteps` (success 200)
- CLI: `aws imagebuilder list-waiting-workflow-steps`
- boto3: `list_waiting_workflow_steps` (client `imagebuilder`)
- IAM actions: `imagebuilder:ListWaitingWorkflowSteps`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `steps`, pageSize `maxResults`

Request (`ListWaitingWorkflowStepsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | body | no | range 1..100 | The maximum number of items to return in a single request. If you don't specify a value, Image Builder returns up to 25 items. The largest page size that you can request is 100 items. A page can contain fewer items than the maximum, with a `nextToken` to continue paging. |
| `nextToken` | string | body | no | length 1..65535 | A token to specify where to start paginating. Use the `nextToken` value from a previously truncated response. |

Response (`ListWaitingWorkflowStepsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `steps` | list<[WorkflowStepExecution](shapes-2.md#workflowstepexecution)> | body |  | An array of the workflow steps that are waiting for action in your Amazon Web Services account. Each step is paused at a `WaitForAction` step, and remains in the list until you respond with SendWorkflowStepAction or the wait times out. |
| `nextToken` | string | body | length 1..65535 | The next token used for paginated responses. When this field isn't empty, there are additional elements that the service hasn't included in this request. Use this token with the next request to retrieve additional objects. |

Errors: [`CallRateLimitExceededException`](shapes-1.md#callratelimitexceededexception), [`ClientException`](shapes-1.md#clientexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InvalidPaginationTokenException`](shapes-1.md#invalidpaginationtokenexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ServiceException`](shapes-1.md#serviceexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `ListWaitingWorkflowSteps`, lines 12702-12721 of the model file, verbatim): List workflow steps that are waiting for an action

```json
          {
            "title": "List workflow steps that are waiting for an action",
            "documentation": "The following example lists the workflow steps in your account that are paused at a WaitForAction step, waiting for you to resume or stop the workflow with SendWorkflowStepAction.",
            "input": {
              "maxResults": 25
            },
            "output": {
              "steps": [
                {
                  "stepExecutionId": "step-8eb24d7a-036e-46b5-94a3-90a5d8b5ac4a",
                  "imageBuildVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-wait-recipe/1.0.0/1",
                  "workflowExecutionId": "wf-782460a6-8dc5-4262-90ff-0509eef0053c",
                  "workflowBuildVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:workflow/build/my-example-wait-workflow/1.0.0/1",
                  "name": "WaitForApproval",
                  "action": "WaitForAction",
                  "startTime": "2026-09-09T20:02:59.931Z"
                }
              ]
            }
          }
```

### `ListWorkflowBuildVersions`

- Returns a list of build versions for a specific workflow resource.
- HTTP: `POST /ListWorkflowBuildVersions` (success 200)
- CLI: `aws imagebuilder list-workflow-build-versions`
- boto3: `list_workflow_build_versions` (client `imagebuilder`)
- IAM actions: `imagebuilder:ListWorkflowBuildVersions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `workflowSummaryList`, pageSize `maxResults`

Request (`ListWorkflowBuildVersionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `workflowVersionArn` | string | body | no | pattern `^arn:aws(?:-[a-z]+)*:imagebuilder:[a-z]{2,}(?:-[a-z]+)+-[0-9]+:(?:[0-9]{12}\|aws(?:-[a-z-]+)?):workflow/(build\|test\|distribution)/[a-z0-9-_]+/(?:[0-9]+\|x)\.(?:[0-9]+\|x)\.(?:[0-9]+\|x)$` | The Amazon Resource Name (ARN) of the workflow resource for which to get a list of build versions. The version segments can contain wildcards (`x`) to match multiple versions of the workflow. If you don't specify an ARN, the response lists build versions for all of the workflows in your account. |
| `maxResults` | integer | body | no | range 1..100 | The maximum number of items to return in a single request. If you don't specify a value, Image Builder returns up to 25 items. The largest page size that you can request is 100 items. A page can contain fewer items than the maximum, with a `nextToken` to continue paging. |
| `nextToken` | string | body | no | length 1..65535 | A token to specify where to start paginating. Use the `nextToken` value from a previously truncated response. |

Response (`ListWorkflowBuildVersionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `workflowSummaryList` | list<[WorkflowSummary](shapes-2.md#workflowsummary)> | body |  | A list that contains metadata for the build versions of the workflow resource specified in the request. |
| `nextToken` | string | body | length 1..65535 | The next token used for paginated responses. When this field isn't empty, there are additional elements that the service hasn't included in this request. Use this token with the next request to retrieve additional objects. |

Errors: [`CallRateLimitExceededException`](shapes-1.md#callratelimitexceededexception), [`ClientException`](shapes-1.md#clientexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InvalidPaginationTokenException`](shapes-1.md#invalidpaginationtokenexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ServiceException`](shapes-1.md#serviceexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `ListWorkflowBuildVersions`, lines 12810-12840 of the model file, verbatim): List the build versions of a workflow

```json
          {
            "title": "List the build versions of a workflow",
            "documentation": "The following example lists the build versions that exist for version 1.0.0 of the specified workflow, with the most recent build version first and the change description for each build version showing what changed.",
            "input": {
              "workflowVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:workflow/build/my-example-workflow/1.0.0"
            },
            "output": {
              "workflowSummaryList": [
                {
                  "arn": "arn:aws:imagebuilder:us-west-2:111122223333:workflow/build/my-example-workflow/1.0.0/2",
                  "name": "my-example-workflow",
                  "version": "1.0.0",
                  "description": "Workflow to build my example image",
                  "changeDescription": "Added a step to collect image metadata from the build instance",
                  "type": "BUILD",
                  "owner": "111122223333",
                  "dateCreated": "2026-09-09T19:56:38.339Z"
                },
                {
                  "arn": "arn:aws:imagebuilder:us-west-2:111122223333:workflow/build/my-example-workflow/1.0.0/1",
                  "name": "my-example-workflow",
                  "version": "1.0.0",
                  "description": "Workflow to build my example image",
                  "changeDescription": "Initial version",
                  "type": "BUILD",
                  "owner": "111122223333",
                  "dateCreated": "2026-09-09T19:41:14.997Z"
                }
              ]
            }
          }
```

### `ListWorkflowExecutions`

- Returns a list of workflow runtime instance metadata objects for a specific image build version.
- HTTP: `POST /ListWorkflowExecutions` (success 200)
- CLI: `aws imagebuilder list-workflow-executions`
- boto3: `list_workflow_executions` (client `imagebuilder`)
- IAM actions: `imagebuilder:ListWorkflowExecutions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `workflowExecutions`, pageSize `maxResults`

Request (`ListWorkflowExecutionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | body | no | range 1..100 | The maximum number of items to return in a single request. If you don't specify a value, Image Builder returns up to 25 items. The largest page size that you can request is 100 items. A page can contain fewer items than the maximum, with a `nextToken` to continue paging. |
| `nextToken` | string | body | no | length 1..65535 | A token to specify where to start paginating. Use the `nextToken` value from a previously truncated response. |
| `imageBuildVersionArn` | string | body | yes | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws(?:-[a-z-]+)?):image/[a-z0-9-_]+/[0-9]+\.[0-9]+\.[0-9]+/[0-9]+$` | List all workflow runtime instances for the specified image build version resource ARN. |

Response (`ListWorkflowExecutionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `requestId` | string | body | length 1..1024 | The request ID that uniquely identifies this request. |
| `workflowExecutions` | list<[WorkflowExecutionMetadata](shapes-2.md#workflowexecutionmetadata)> | body |  | An array of runtime details that represents each time a workflow ran for the requested image build version. Image Builder retains workflow execution records for a limited time, so this array can be empty for older image build versions. |
| `imageBuildVersionArn` | string | body | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws(?:-[a-z-]+)?):image/[a-z0-9-_]+/[0-9]+\.[0-9]+\.[0-9]+/[0-9]+$` | The resource Amazon Resource Name (ARN) of the image build version for which you requested a list of workflow runtime details. |
| `message` | string | body | length 0..500 | The failure reason for the image build version, if it's in a failed state. This comes from the image itself, not from an individual workflow, so it's available even when no workflow executions remain for the image. |
| `nextToken` | string | body | length 1..65535 | The next token used for paginated responses. When this field isn't empty, there are additional elements that the service hasn't included in this request. Use this token with the next request to retrieve additional objects. |

Errors: [`CallRateLimitExceededException`](shapes-1.md#callratelimitexceededexception), [`ClientException`](shapes-1.md#clientexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InvalidPaginationTokenException`](shapes-1.md#invalidpaginationtokenexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ServiceException`](shapes-1.md#serviceexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `ListWorkflowExecutions`, lines 12935-12973 of the model file, verbatim): List the workflow runtime instances for an image build version

```json
          {
            "title": "List the workflow runtime instances for an image build version",
            "documentation": "The following example lists the workflow runtime instances that ran for the specified image build version, which was built with the Image Builder default build and test workflows.",
            "input": {
              "imageBuildVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-recipe/1.0.0/1"
            },
            "output": {
              "requestId": "c78ef9a3-cce8-4e7d-ae96-426fb7e59f5d",
              "workflowExecutions": [
                {
                  "workflowBuildVersionArn": "arn:aws:imagebuilder:us-west-2:aws:workflow/build/build-image/1.0.3/1",
                  "workflowExecutionId": "wf-165b1cb6-3a62-4618-a021-94ddcbe32908",
                  "type": "BUILD",
                  "status": "COMPLETED",
                  "totalStepCount": 7,
                  "totalStepsSucceeded": 5,
                  "totalStepsFailed": 0,
                  "totalStepsSkipped": 2,
                  "startTime": "2026-09-09T19:12:23.175Z",
                  "endTime": "2026-09-09T19:19:06.158Z",
                  "retried": false
                },
                {
                  "workflowBuildVersionArn": "arn:aws:imagebuilder:us-west-2:aws:workflow/test/test-image/1.0.3/1",
                  "workflowExecutionId": "wf-1a3639b8-1366-4b73-8347-706874020dad",
                  "type": "TEST",
                  "status": "COMPLETED",
                  "totalStepCount": 4,
                  "totalStepsSucceeded": 2,
                  "totalStepsFailed": 0,
                  "totalStepsSkipped": 2,
                  "startTime": "2026-09-09T19:19:11.709Z",
                  "endTime": "2026-09-09T19:21:47.830Z",
                  "retried": false
                }
              ],
              "imageBuildVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-recipe/1.0.0/1"
            }
          }
```

### `ListWorkflowStepExecutions`

- Returns runtime data for each step in a runtime instance of the workflow that you specify in the request.
- HTTP: `POST /ListWorkflowStepExecutions` (success 200)
- CLI: `aws imagebuilder list-workflow-step-executions`
- boto3: `list_workflow_step_executions` (client `imagebuilder`)
- IAM actions: `imagebuilder:ListWorkflowStepExecutions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `steps`, pageSize `maxResults`

Request (`ListWorkflowStepExecutionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | body | no | range 1..100 | The maximum number of items to return in a single request. If you don't specify a value, Image Builder returns up to 25 items. The largest page size that you can request is 100 items. A page can contain fewer items than the maximum, with a `nextToken` to continue paging. |
| `nextToken` | string | body | no | length 1..65535 | A token to specify where to start paginating. Use the `nextToken` value from a previously truncated response. |
| `workflowExecutionId` | string | body | yes | pattern `^wf-[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The unique identifier that Image Builder assigned to keep track of runtime details when it ran the workflow. |

Response (`ListWorkflowStepExecutionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `requestId` | string | body | length 1..1024 | The request ID that uniquely identifies this request. |
| `steps` | list<[WorkflowStepMetadata](shapes-2.md#workflowstepmetadata)> | body |  | Contains an array of runtime details that represents each step in this runtime instance of the workflow. |
| `workflowBuildVersionArn` | string | body | length 0..1024; pattern `^arn:aws(?:-[a-z]+)*:imagebuilder:[a-z]{2,}(?:-[a-z]+)+-[0-9]+:(?:[0-9]{12}\|aws(?:-[a-z-]+)?):workflow/(build\|test\|distribution)/[a-z0-9-_]+/[0-9]+\.[0-9]+\.[0-9]+/[0-9]+$` | The build version Amazon Resource Name (ARN) for the Image Builder workflow resource that defines the steps for this runtime instance of the workflow. |
| `workflowExecutionId` | string | body | pattern `^wf-[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The unique identifier that Image Builder assigned to keep track of runtime details when it ran the workflow. |
| `imageBuildVersionArn` | string | body | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws(?:-[a-z-]+)?):image/[a-z0-9-_]+/[0-9]+\.[0-9]+\.[0-9]+/[0-9]+$` | The image build version resource Amazon Resource Name (ARN) that's associated with the specified runtime instance of the workflow. |
| `message` | string | body | length 0..500 | The output message from the list action, if applicable. |
| `nextToken` | string | body | length 1..65535 | The next token used for paginated responses. When this field isn't empty, there are additional elements that the service hasn't included in this request. Use this token with the next request to retrieve additional objects. |

Errors: [`CallRateLimitExceededException`](shapes-1.md#callratelimitexceededexception), [`ClientException`](shapes-1.md#clientexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InvalidPaginationTokenException`](shapes-1.md#invalidpaginationtokenexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ServiceException`](shapes-1.md#serviceexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `ListWorkflowStepExecutions`, lines 13087-13167 of the model file, verbatim): List the steps that ran in a workflow execution

```json
          {
            "title": "List the steps that ran in a workflow execution",
            "documentation": "The following example lists runtime details for each step in the specified runtime instance of a workflow, in this case the build workflow from an image build.",
            "input": {
              "workflowExecutionId": "wf-165b1cb6-3a62-4618-a021-94ddcbe32908"
            },
            "output": {
              "requestId": "c6258beb-bc78-40dc-8bf9-fa5a8a93d3f3",
              "steps": [
                {
                  "stepExecutionId": "step-2e6fef0d-657c-4b7e-8706-ff24da9afa01",
                  "name": "LaunchBuildInstance",
                  "action": "LaunchInstance",
                  "status": "COMPLETED",
                  "inputs": "{\"waitFor\": \"ssmAgent\"}",
                  "outputs": "{\"instanceId\": \"i-1234567890abcdef0\"}",
                  "startTime": "2026-09-09T19:12:23.418Z",
                  "endTime": "2026-09-09T19:14:50.822Z"
                },
                {
                  "stepExecutionId": "step-f76c24fe-dc70-435b-8dc1-987a0ca6d5a5",
                  "name": "ApplyBuildComponents",
                  "action": "ExecuteComponents",
                  "status": "SKIPPED",
                  "inputs": "{\"instanceId.$\": \"$.stepOutputs.LaunchBuildInstance.instanceId\"}",
                  "startTime": "2026-09-09T19:14:51.229Z",
                  "endTime": "2026-09-09T19:14:51.229Z"
                },
                {
                  "stepExecutionId": "step-aa880a39-e72c-4561-aa05-eb3de860441a",
                  "name": "InventoryCollection",
                  "action": "CollectImageMetadata",
                  "status": "COMPLETED",
                  "inputs": "{\"instanceId\": \"i-1234567890abcdef0\"}",
                  "outputs": "{\"osVersion\": \"Amazon Linux 2023\", \"associationId\": \"7416ce2e-4ee8-4660-8c42-a09a03f61010\"}",
                  "startTime": "2026-09-09T19:14:51.818Z",
                  "endTime": "2026-09-09T19:16:26.267Z"
                },
                {
                  "stepExecutionId": "step-572bdd17-25c4-4729-9f2e-7fd611807751",
                  "name": "RunSanitizeScript",
                  "action": "SanitizeInstance",
                  "status": "COMPLETED",
                  "outputs": "{\"status\": \"Success\", \"output\": \"Skipping cleanup\\n\", \"runCommandId\": \"9eef9fe1-12e8-4c97-8e9a-4e79632864f4\"}",
                  "startTime": "2026-09-09T19:16:26.742Z",
                  "endTime": "2026-09-09T19:16:36.559Z"
                },
                {
                  "stepExecutionId": "step-06026579-939d-4b1b-b36e-fa58cb712a48",
                  "name": "RunSysPrepScript",
                  "action": "RunSysPrep",
                  "status": "SKIPPED",
                  "inputs": "{\"instanceId.$\": \"$.stepOutputs.LaunchBuildInstance.instanceId\"}",
                  "startTime": "2026-09-09T19:16:36.973Z",
                  "endTime": "2026-09-09T19:16:36.973Z"
                },
                {
                  "stepExecutionId": "step-50e4312d-400c-453e-957c-714cbee6961c",
                  "name": "CreateOutputAMI",
                  "action": "CreateImage",
                  "status": "COMPLETED",
                  "inputs": "{\"instanceId\": \"i-1234567890abcdef0\"}",
                  "outputs": "{\"imageId\": \"ami-1234567890abcdef0\"}",
                  "startTime": "2026-09-09T19:16:37.499Z",
                  "endTime": "2026-09-09T19:19:02.135Z"
                },
                {
                  "stepExecutionId": "step-22673db0-e280-4948-b9b5-789791531c34",
                  "name": "TerminateBuildInstance",
                  "action": "TerminateInstance",
                  "status": "COMPLETED",
                  "inputs": "{\"instanceId\": \"i-1234567890abcdef0\"}",
                  "startTime": "2026-09-09T19:19:02.546Z",
                  "endTime": "2026-09-09T19:19:06.132Z"
                }
              ],
              "workflowBuildVersionArn": "arn:aws:imagebuilder:us-west-2:aws:workflow/build/build-image/1.0.3/1",
              "workflowExecutionId": "wf-165b1cb6-3a62-4618-a021-94ddcbe32908",
              "imageBuildVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-recipe/1.0.0/1"
            }
          }
```

### `ListWorkflows`

- Lists workflow versions based on filtering parameters. To list the build versions of a specific workflow version, call ListWorkflowBuildVersions.
- HTTP: `POST /ListWorkflows` (success 200)
- CLI: `aws imagebuilder list-workflows`
- boto3: `list_workflows` (client `imagebuilder`)
- IAM actions: `imagebuilder:ListWorkflows`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `workflowVersionList`, pageSize `maxResults`

Request (`ListWorkflowsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `owner` | [Ownership](shapes-1.md#ownership) | body | no |  | Filters results based on the workflow owner. By default, this request returns the workflows that your account owns (`Self`). Specify `Amazon` to list the workflows that Image Builder manages. Image Builder rejects the `Shared` and `ThirdParty` owner values for workflows, and `AWSMarketplace` returns no results. |
| `filters` | list<[Filter](shapes-1.md#filter)> | body | no | length 1..10 | Filters to narrow the list of workflows. You can filter on `name`, `version`, `description`, and `type`. |
| `byName` | boolean | body | no | model default `false` | Specifies whether to return one entry per workflow name, with all versions of each workflow aggregated. Defaults to `false`, which returns one entry per workflow version. You can't combine this option with the `version` filter. |
| `maxResults` | integer | body | no | range 1..100 | The maximum number of items to return in a single request. If you don't specify a value, Image Builder returns up to 25 items. The largest page size that you can request is 100 items. A page can contain fewer items than the maximum, with a `nextToken` to continue paging. |
| `nextToken` | string | body | no | length 1..65535 | A token to specify where to start paginating. Use the `nextToken` value from a previously truncated response. |

Response (`ListWorkflowsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `workflowVersionList` | list<[WorkflowVersion](shapes-2.md#workflowversion)> | body |  | A list of workflow versions that match the request criteria. |
| `nextToken` | string | body | length 1..65535 | The next token used for paginated responses. When this field isn't empty, there are additional elements that the service hasn't included in this request. Use this token with the next request to retrieve additional objects. |

Errors: [`CallRateLimitExceededException`](shapes-1.md#callratelimitexceededexception), [`ClientException`](shapes-1.md#clientexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InvalidPaginationTokenException`](shapes-1.md#invalidpaginationtokenexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ServiceException`](shapes-1.md#serviceexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `ListWorkflows`, lines 13293-13321 of the model file, verbatim): List workflows that you own

```json
          {
            "title": "List workflows that you own",
            "documentation": "The following example lists the workflow versions that you own.",
            "input": {
              "owner": "Self"
            },
            "output": {
              "workflowVersionList": [
                {
                  "arn": "arn:aws:imagebuilder:us-west-2:111122223333:workflow/build/my-example-build-workflow/1.0.0",
                  "name": "my-example-build-workflow",
                  "version": "1.0.0",
                  "description": "Builds my example image",
                  "type": "BUILD",
                  "owner": "111122223333",
                  "dateCreated": "2026-09-09T19:56:09.033Z"
                },
                {
                  "arn": "arn:aws:imagebuilder:us-west-2:111122223333:workflow/test/my-example-test-workflow/1.0.0",
                  "name": "my-example-test-workflow",
                  "version": "1.0.0",
                  "description": "Tests my example image",
                  "type": "TEST",
                  "owner": "111122223333",
                  "dateCreated": "2026-09-09T19:56:12.440Z"
                }
              ]
            }
          }
```

### `PutComponentPolicy`

- Applies a policy to a component. The preferred way to share resources is with the RAM API [CreateResourceShare](https://docs.aws.amazon.com/ram/latest/APIReference/API_CreateResourceShare.html). If you use the PutComponentPolicy operation instead, you must also call the RAM API [PromoteResourceShareCreatedFromPolicy](https://docs.aws.amazon.com/ram/latest/APIReference/API_PromoteResourceShareCreatedFromPolicy.html). Otherwise, the resource isn't visible to the principals that it's shared with.
- HTTP: `PUT /PutComponentPolicy` (success 200)
- CLI: `aws imagebuilder put-component-policy`
- boto3: `put_component_policy` (client `imagebuilder`)
- IAM actions: `imagebuilder:PutComponentPolicy`

Request (`PutComponentPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `componentArn` | string | body | yes | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws(?:-[a-z-]+)?\|third-party):component/[a-z0-9-_]+/[0-9]+\.[0-9]+\.[0-9]+/[0-9]+$` | The Amazon Resource Name (ARN) of the component that this policy should be applied to. |
| `policy` | string | body | yes | length 1..30000 | The policy to apply. |

Response (`PutComponentPolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `requestId` | string | body | length 1..1024 | The request ID that uniquely identifies this request. |
| `componentArn` | string | body | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws(?:-[a-z-]+)?\|third-party):component/[a-z0-9-_]+/[0-9]+\.[0-9]+\.[0-9]+/[0-9]+$` | The Amazon Resource Name (ARN) of the component that this policy was applied to. |

Errors: [`CallRateLimitExceededException`](shapes-1.md#callratelimitexceededexception), [`ClientException`](shapes-1.md#clientexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceException`](shapes-1.md#serviceexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `PutComponentPolicy`, lines 13951-13962 of the model file, verbatim): Share a component with another account

```json
          {
            "title": "Share a component with another account",
            "documentation": "The following example applies a resource policy that grants another account permission to get and list the component.",
            "input": {
              "componentArn": "arn:aws:imagebuilder:us-west-2:111122223333:component/my-shared-component/1.0.0/1",
              "policy": "{\"Version\": \"2012-10-17\", \"Statement\": [{\"Effect\": \"Allow\", \"Principal\": {\"AWS\": \"arn:aws:iam::444455556666:root\"}, \"Action\": [\"imagebuilder:GetComponent\", \"imagebuilder:ListComponents\"], \"Resource\": [\"arn:aws:imagebuilder:us-west-2:111122223333:component/my-shared-component/1.0.0/1\"]}]}"
            },
            "output": {
              "requestId": "ad5a3a66-95c0-4eb5-b34e-f28980256275",
              "componentArn": "arn:aws:imagebuilder:us-west-2:111122223333:component/my-shared-component/1.0.0/1"
            }
          }
```

### `PutContainerRecipePolicy`

- Applies a policy to a container recipe. The preferred way to share resources is with the RAM API [CreateResourceShare](https://docs.aws.amazon.com/ram/latest/APIReference/API_CreateResourceShare.html). If you use the PutContainerRecipePolicy operation instead, you must also call the RAM API [PromoteResourceShareCreatedFromPolicy](https://docs.aws.amazon.com/ram/latest/APIReference/API_PromoteResourceShareCreatedFromPolicy.html). Otherwise, the resource isn't visible to the principals that it's shared with.
- HTTP: `PUT /PutContainerRecipePolicy` (success 200)
- CLI: `aws imagebuilder put-container-recipe-policy`
- boto3: `put_container_recipe_policy` (client `imagebuilder`)
- IAM actions: `imagebuilder:PutContainerRecipePolicy`

Request (`PutContainerRecipePolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `containerRecipeArn` | string | body | yes | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws):container-recipe/[a-z0-9-_]+/(?:[0-9]+\|x)\.(?:[0-9]+\|x)\.(?:[0-9]+\|x)$` | The Amazon Resource Name (ARN) of the container recipe that this policy should be applied to. |
| `policy` | string | body | yes | length 1..30000 | The policy to apply to the container recipe. |

Response (`PutContainerRecipePolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `requestId` | string | body | length 1..1024 | The request ID that uniquely identifies this request. |
| `containerRecipeArn` | string | body | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws):container-recipe/[a-z0-9-_]+/(?:[0-9]+\|x)\.(?:[0-9]+\|x)\.(?:[0-9]+\|x)$` | The Amazon Resource Name (ARN) of the container recipe that this policy was applied to. |

Errors: [`CallRateLimitExceededException`](shapes-1.md#callratelimitexceededexception), [`ClientException`](shapes-1.md#clientexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceException`](shapes-1.md#serviceexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `PutContainerRecipePolicy`, lines 14050-14061 of the model file, verbatim): Share a container recipe with another account

```json
          {
            "title": "Share a container recipe with another account",
            "documentation": "The following example applies a resource policy that grants another AWS account permission to view and use the specified container recipe.",
            "input": {
              "containerRecipeArn": "arn:aws:imagebuilder:us-west-2:111122223333:container-recipe/my-example-container-recipe-shared/1.0.0",
              "policy": "{\"Version\": \"2012-10-17\", \"Statement\": [{\"Sid\": \"AllowSharedAccountContainerRecipeAccess\", \"Effect\": \"Allow\", \"Principal\": {\"AWS\": \"arn:aws:iam::444455556666:root\"}, \"Action\": [\"imagebuilder:GetContainerRecipe\", \"imagebuilder:ListContainerRecipes\"], \"Resource\": \"arn:aws:imagebuilder:us-west-2:111122223333:container-recipe/my-example-container-recipe-shared/1.0.0\"}]}"
            },
            "output": {
              "requestId": "dd917975-9d5d-49ce-9d94-daa753088dec",
              "containerRecipeArn": "arn:aws:imagebuilder:us-west-2:111122223333:container-recipe/my-example-container-recipe-shared/1.0.0"
            }
          }
```

### `PutImagePolicy`

- Applies a policy to an image. The preferred way to share resources is with the RAM API [CreateResourceShare](https://docs.aws.amazon.com/ram/latest/APIReference/API_CreateResourceShare.html). If you use the PutImagePolicy operation instead, you must also call the RAM API [PromoteResourceShareCreatedFromPolicy](https://docs.aws.amazon.com/ram/latest/APIReference/API_PromoteResourceShareCreatedFromPolicy.html). Otherwise, the resource isn't visible to the principals that it's shared with.
- HTTP: `PUT /PutImagePolicy` (success 200)
- CLI: `aws imagebuilder put-image-policy`
- boto3: `put_image_policy` (client `imagebuilder`)
- IAM actions: `imagebuilder:PutImagePolicy`

Request (`PutImagePolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `imageArn` | string | body | yes | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws(?:-[a-z-]+)?):image/[a-z0-9-_]+/[0-9]+\.[0-9]+\.[0-9]+/[0-9]+$` | The Amazon Resource Name (ARN) of the image that this policy should be applied to. |
| `policy` | string | body | yes | length 1..30000 | The resource policy to apply to the image, as a JSON policy document. Image Builder validates the policy with Amazon Web Services RAM before applying it, and rejects invalid policies with `InvalidParameterValueException`. |

Response (`PutImagePolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `requestId` | string | body | length 1..1024 | The request ID that uniquely identifies this request. |
| `imageArn` | string | body | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws(?:-[a-z-]+)?):image/[a-z0-9-_]+/[0-9]+\.[0-9]+\.[0-9]+/[0-9]+$` | The Amazon Resource Name (ARN) of the image that this policy was applied to. |

Errors: [`CallRateLimitExceededException`](shapes-1.md#callratelimitexceededexception), [`ClientException`](shapes-1.md#clientexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceException`](shapes-1.md#serviceexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `PutImagePolicy`, lines 14149-14160 of the model file, verbatim): Share an image with another AWS account

```json
          {
            "title": "Share an image with another AWS account",
            "documentation": "The following example applies a resource policy to an image build version that grants another AWS account permission to view the image.",
            "input": {
              "imageArn": "arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-recipe/1.0.0/1",
              "policy": "{\"Version\": \"2012-10-17\", \"Statement\": [{\"Effect\": \"Allow\", \"Principal\": {\"AWS\": \"arn:aws:iam::444455556666:root\"}, \"Action\": [\"imagebuilder:GetImage\", \"imagebuilder:ListImages\"], \"Resource\": [\"arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-recipe/1.0.0/1\"]}]}"
            },
            "output": {
              "requestId": "7bbf7e76-0f08-430d-b77e-17c161725825",
              "imageArn": "arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-recipe/1.0.0/1"
            }
          }
```

### `PutImageRecipePolicy`

- Applies a policy to an image recipe. The preferred way to share resources is with the RAM API [CreateResourceShare](https://docs.aws.amazon.com/ram/latest/APIReference/API_CreateResourceShare.html). If you use the PutImageRecipePolicy operation instead, you must also call the RAM API [PromoteResourceShareCreatedFromPolicy](https://docs.aws.amazon.com/ram/latest/APIReference/API_PromoteResourceShareCreatedFromPolicy.html). Otherwise, the resource isn't visible to the principals that it's shared with.
- HTTP: `PUT /PutImageRecipePolicy` (success 200)
- CLI: `aws imagebuilder put-image-recipe-policy`
- boto3: `put_image_recipe_policy` (client `imagebuilder`)
- IAM actions: `imagebuilder:PutImageRecipePolicy`

Request (`PutImageRecipePolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `imageRecipeArn` | string | body | yes | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws):image-recipe/[a-z0-9-_]+/(?:[0-9]+\|x)\.(?:[0-9]+\|x)\.(?:[0-9]+\|x)$` | The Amazon Resource Name (ARN) of the image recipe that this policy should be applied to. |
| `policy` | string | body | yes | length 1..30000 | The policy to apply. |

Response (`PutImageRecipePolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `requestId` | string | body | length 1..1024 | The request ID that uniquely identifies this request. |
| `imageRecipeArn` | string | body | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws):image-recipe/[a-z0-9-_]+/(?:[0-9]+\|x)\.(?:[0-9]+\|x)\.(?:[0-9]+\|x)$` | The Amazon Resource Name (ARN) of the image recipe that this policy was applied to. |

Errors: [`CallRateLimitExceededException`](shapes-1.md#callratelimitexceededexception), [`ClientException`](shapes-1.md#clientexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceException`](shapes-1.md#serviceexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `PutImageRecipePolicy`, lines 14248-14259 of the model file, verbatim): Share an image recipe with another account

```json
          {
            "title": "Share an image recipe with another account",
            "documentation": "The following example applies a resource policy that grants another AWS account permission to view the specified image recipe.",
            "input": {
              "imageRecipeArn": "arn:aws:imagebuilder:us-west-2:111122223333:image-recipe/my-example-recipe/1.0.0",
              "policy": "{\"Version\": \"2012-10-17\", \"Statement\": [{\"Effect\": \"Allow\", \"Principal\": {\"AWS\": \"arn:aws:iam::444455556666:root\"}, \"Action\": [\"imagebuilder:GetImageRecipe\", \"imagebuilder:ListImageRecipes\"], \"Resource\": \"arn:aws:imagebuilder:us-west-2:111122223333:image-recipe/my-example-recipe/1.0.0\"}]}"
            },
            "output": {
              "requestId": "3a27bb63-329e-40ab-88f2-c1638504bd35",
              "imageRecipeArn": "arn:aws:imagebuilder:us-west-2:111122223333:image-recipe/my-example-recipe/1.0.0"
            }
          }
```

### `RetryImage`

- Retries a failed or canceled image build without rebuilding the phases that already completed. The image re-runs asynchronously in place: the same build version returns to the test or distribution phase where it failed and continues from there. No new image build version is created. Retry is only supported for AMI-based images.
- HTTP: `PUT /RetryImage` (success 200)
- CLI: `aws imagebuilder retry-image`
- boto3: `retry_image` (client `imagebuilder`)
- IAM actions: `imagebuilder:RetryImage`

Request (`RetryImageRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `imageBuildVersionArn` | string | body | yes | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws(?:-[a-z-]+)?):image/[a-z0-9-_]+/[0-9]+\.[0-9]+\.[0-9]+/[0-9]+$` | The Amazon Resource Name (ARN) of the image build version that you want to retry. The image must be in the `FAILED` or `CANCELLED` state. |
| `clientToken` | string | body | yes | length 1..64 | A unique, case-sensitive identifier you provide to ensure that the operation runs no more than one time. If you retry a request with the same client token, Image Builder returns the original response without running the operation again. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html) in the Amazon EC2 API Reference. |

Response (`RetryImageResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `clientToken` | string | body | length 1..64 | The client token that uniquely identifies the request. |
| `imageBuildVersionArn` | string | body | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws(?:-[a-z-]+)?):image/[a-z0-9-_]+/[0-9]+\.[0-9]+\.[0-9]+/[0-9]+$` | The ARN of the image to be retried. |

Errors: [`CallRateLimitExceededException`](shapes-1.md#callratelimitexceededexception), [`ClientException`](shapes-1.md#clientexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`IdempotentParameterMismatchException`](shapes-1.md#idempotentparametermismatchexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ServiceException`](shapes-1.md#serviceexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `RetryImage`, lines 14657-14668 of the model file, verbatim): Retry an image build

```json
          {
            "title": "Retry an image build",
            "documentation": "The following example retries a cancelled image build, which resumes in place from the phase where it stopped.",
            "input": {
              "imageBuildVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-recipe/1.0.0/1",
              "clientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLEfffff"
            },
            "output": {
              "clientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLEfffff",
              "imageBuildVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-recipe/1.0.0/1"
            }
          }
```

### `SendWorkflowStepAction`

- Sends an action to a workflow step that has paused at a `WaitForAction` step, so that image creation can continue. To find the steps that are waiting for an action, call ListWaitingWorkflowSteps.
- HTTP: `PUT /SendWorkflowStepAction` (success 200)
- CLI: `aws imagebuilder send-workflow-step-action`
- boto3: `send_workflow_step_action` (client `imagebuilder`)
- IAM actions: `imagebuilder:SendWorkflowStepAction`

Request (`SendWorkflowStepActionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `stepExecutionId` | string | body | yes | pattern `^step-[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | Uniquely identifies the waiting workflow step that you send the action to. To get this identifier, call ListWaitingWorkflowSteps. |
| `imageBuildVersionArn` | string | body | yes | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws(?:-[a-z-]+)?):image/[a-z0-9-_]+/[0-9]+\.[0-9]+\.[0-9]+/[0-9]+$` | The Amazon Resource Name (ARN) of the image build version associated with the workflow step execution. This value must match the image that owns the waiting step. If the ARN does not correspond to the image running the workflow, then the request fails with a validation error. |
| `action` | [WorkflowStepActionType](shapes-2.md#workflowstepactiontype) | body | yes |  | The action to perform on the paused workflow step. `RESUME` completes the waiting step, and the workflow continues. `STOP` fails the step, and the step's `onFailure` setting determines whether the workflow continues or aborts. The workflow step must be in a waiting state to accept an action. The request fails if the step has already timed out or been actioned. |
| `reason` | string | body | no | length 1..1024 | The reason for the action. This value is stored with the step execution record and is accessible in subsequent workflow steps via step output references. |
| `clientToken` | string | body | yes | length 1..64 | A unique, case-sensitive identifier you provide to ensure that the operation runs no more than one time. If you retry a request with the same client token, Image Builder returns the original response without running the operation again. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html) in the Amazon EC2 API Reference. |

Response (`SendWorkflowStepActionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `stepExecutionId` | string | body | pattern `^step-[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The unique identifier for the workflow step that received the action, as specified in the request. |
| `imageBuildVersionArn` | string | body | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws(?:-[a-z-]+)?):image/[a-z0-9-_]+/[0-9]+\.[0-9]+\.[0-9]+/[0-9]+$` | The Amazon Resource Name (ARN) of the image build version that received the action request. |
| `clientToken` | string | body | length 1..64 | The client token that uniquely identifies the request. |

Errors: [`CallRateLimitExceededException`](shapes-1.md#callratelimitexceededexception), [`ClientException`](shapes-1.md#clientexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`IdempotentParameterMismatchException`](shapes-1.md#idempotentparametermismatchexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceException`](shapes-1.md#serviceexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `SendWorkflowStepAction`, lines 14887-14901 of the model file, verbatim): Stop a workflow step that is waiting for action

```json
          {
            "title": "Stop a workflow step that is waiting for action",
            "documentation": "The following example sends the STOP action to a workflow step that has paused the image build, identified by the step execution ID that ListWaitingWorkflowSteps returns.",
            "input": {
              "stepExecutionId": "step-8eb24d7a-036e-46b5-94a3-90a5d8b5ac4a",
              "imageBuildVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-wait-recipe/1.0.0/1",
              "action": "STOP",
              "clientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE67890"
            },
            "output": {
              "stepExecutionId": "step-8eb24d7a-036e-46b5-94a3-90a5d8b5ac4a",
              "imageBuildVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-wait-recipe/1.0.0/1",
              "clientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE67890"
            }
          }
```

### `StartImagePipelineExecution`

- Manually triggers a pipeline to create an image. You can start a build this way whether the pipeline is enabled or disabled. The response returns as soon as Image Builder creates the new image resource and queues the build. Use the returned `imageBuildVersionArn` with GetImage to track build progress.
- HTTP: `PUT /StartImagePipelineExecution` (success 200)
- CLI: `aws imagebuilder start-image-pipeline-execution`
- boto3: `start_image_pipeline_execution` (client `imagebuilder`)
- IAM actions: `imagebuilder:StartImagePipelineExecution`, `imagebuilder:TagResource`

Request (`StartImagePipelineExecutionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `imagePipelineArn` | string | body | yes | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws):image-pipeline/[a-z0-9-_]+$` | The Amazon Resource Name (ARN) of the image pipeline that you want to manually invoke. |
| `clientToken` | string | body | yes | length 1..64 | A unique, case-sensitive identifier you provide to ensure that the operation runs no more than one time. If you retry a request with the same client token, Image Builder returns the original response without running the operation again. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html) in the Amazon EC2 API Reference. |
| `tags` | map<string, string> | body | no | length 1..50 | The tags for Image Builder to apply to the image resource that's created when pipeline execution starts. |

Response (`StartImagePipelineExecutionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `requestId` | string | body | length 1..1024 | The request ID that uniquely identifies this request. |
| `clientToken` | string | body | length 1..64 | The client token that uniquely identifies the request. |
| `imageBuildVersionArn` | string | body | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws(?:-[a-z-]+)?):image/[a-z0-9-_]+/[0-9]+\.[0-9]+\.[0-9]+/[0-9]+$` | The Amazon Resource Name (ARN) of the image that the request created. |

Errors: [`CallRateLimitExceededException`](shapes-1.md#callratelimitexceededexception), [`ClientException`](shapes-1.md#clientexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`IdempotentParameterMismatchException`](shapes-1.md#idempotentparametermismatchexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceException`](shapes-1.md#serviceexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `StartImagePipelineExecution`, lines 15162-15174 of the model file, verbatim): Start a pipeline build manually

```json
          {
            "title": "Start a pipeline build manually",
            "documentation": "The following example starts a build for the specified pipeline. The response returns the ARN of the new image build version.",
            "input": {
              "imagePipelineArn": "arn:aws:imagebuilder:us-west-2:111122223333:image-pipeline/my-example-pipeline",
              "clientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE66666"
            },
            "output": {
              "requestId": "f477f64c-9ece-4478-977d-5821f8ed051b",
              "clientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE66666",
              "imageBuildVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-recipe/1.0.0/1"
            }
          }
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/imagebuilder/service/2019-12-02/imagebuilder-2019-12-02.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_imagebuilder.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/imagebuilder/2019-12-02/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/imagebuilder/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
