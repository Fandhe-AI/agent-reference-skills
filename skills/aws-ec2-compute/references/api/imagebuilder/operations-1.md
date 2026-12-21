---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/imagebuilder/service/2019-12-02/imagebuilder-2019-12-02.json
---

# EC2 Image Builder operations (imagebuilder) (part 1/4)

## Signature / Usage

Operations of `imagebuilder` (sdkId `imagebuilder`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `CancelImageCreation`

- Cancels the creation of an image. This operation can only be used on images in a non-terminal state. Cancellation is asynchronous: the request returns immediately, then Image Builder stops the running build and moves the image to the `CANCELLED` state. Output resources that the build already created, such as AMIs and snapshots, aren't removed.
- HTTP: `PUT /CancelImageCreation` (success 200)
- CLI: `aws imagebuilder cancel-image-creation`
- boto3: `cancel_image_creation` (client `imagebuilder`)
- IAM actions: `imagebuilder:CancelImageCreation`

Request (`CancelImageCreationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `imageBuildVersionArn` | string | body | yes | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws(?:-[a-z-]+)?):image/[a-z0-9-_]+/[0-9]+\.[0-9]+\.[0-9]+/[0-9]+$` | The Amazon Resource Name (ARN) of the image that you want to cancel creation for. |
| `clientToken` | string | body | yes | length 1..64 | A unique, case-sensitive identifier you provide to ensure that the operation runs no more than one time. If you retry a request with the same client token, Image Builder returns the original response without running the operation again. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html) in the Amazon EC2 API Reference. |

Response (`CancelImageCreationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `requestId` | string | body | length 1..1024 | The request ID that uniquely identifies this request. |
| `clientToken` | string | body | length 1..64 | The client token that uniquely identifies the request. |
| `imageBuildVersionArn` | string | body | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws(?:-[a-z-]+)?):image/[a-z0-9-_]+/[0-9]+\.[0-9]+\.[0-9]+/[0-9]+$` | The Amazon Resource Name (ARN) of the image whose creation this request canceled. |

Errors: [`CallRateLimitExceededException`](shapes-1.md#callratelimitexceededexception), [`ClientException`](shapes-1.md#clientexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`IdempotentParameterMismatchException`](shapes-1.md#idempotentparametermismatchexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ServiceException`](shapes-1.md#serviceexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `CancelImageCreation`, lines 364-376 of the model file, verbatim): Cancel an image build

```json
          {
            "title": "Cancel an image build",
            "documentation": "The following example cancels a build that is in progress for the specified image build version.",
            "input": {
              "imageBuildVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-recipe/1.0.0/1",
              "clientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE77777"
            },
            "output": {
              "requestId": "fead325f-72d9-42b5-b2ed-c5294984c6a9",
              "clientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE77777",
              "imageBuildVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-recipe/1.0.0/1"
            }
          }
```

### `CancelLifecycleExecution`

- Cancels a lifecycle execution – a single run of lifecycle actions that a lifecycle policy or a StartResourceStateUpdate request started. You can only cancel an execution that hasn't reached a terminal state. Cancellation is asynchronous and doesn't undo completed lifecycle actions.
- HTTP: `PUT /CancelLifecycleExecution` (success 200)
- CLI: `aws imagebuilder cancel-lifecycle-execution`
- boto3: `cancel_lifecycle_execution` (client `imagebuilder`)
- IAM actions: `imagebuilder:CancelLifecycleExecution`

Request (`CancelLifecycleExecutionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `lifecycleExecutionId` | string | body | yes | pattern `^lce-[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | Identifies the specific runtime instance of the image lifecycle to cancel. |
| `clientToken` | string | body | yes | length 1..64 | A unique, case-sensitive identifier you provide to ensure that the operation runs no more than one time. If you retry a request with the same client token, Image Builder returns the original response without running the operation again. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html) in the Amazon EC2 API Reference. |

Response (`CancelLifecycleExecutionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `lifecycleExecutionId` | string | body | pattern `^lce-[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The unique identifier of the lifecycle execution that the cancellation request applies to. The cancellation completes asynchronously. |

Errors: [`CallRateLimitExceededException`](shapes-1.md#callratelimitexceededexception), [`ClientException`](shapes-1.md#clientexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`IdempotentParameterMismatchException`](shapes-1.md#idempotentparametermismatchexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ServiceException`](shapes-1.md#serviceexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `CancelLifecycleExecution`, lines 471-481 of the model file, verbatim): Cancel a lifecycle execution

```json
          {
            "title": "Cancel a lifecycle execution",
            "documentation": "The following example cancels the scheduled resource state update associated with the specified lifecycle execution ID before it runs.",
            "input": {
              "lifecycleExecutionId": "lce-401aefc3-a829-46f6-8fc2-91497988a503",
              "clientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE97531"
            },
            "output": {
              "lifecycleExecutionId": "lce-401aefc3-a829-46f6-8fc2-91497988a503"
            }
          }
```

### `CreateComponent`

- Creates a new component that can be used to build, validate, test, and assess your image. The component is based on a YAML document that you specify using exactly one of the following methods:<br>- Inline, using the `data` property in the request body.<br>- A URL that points to a YAML document file stored in Amazon S3, using the `uri` property in the request body.<br>Image Builder determines the component type from the document. If the document contains a single phase named `test`, the component type is `TEST`. Otherwise, the component type is `BUILD`.
- HTTP: `PUT /CreateComponent` (success 200)
- CLI: `aws imagebuilder create-component`
- boto3: `create_component` (client `imagebuilder`)
- IAM actions: `imagebuilder:CreateComponent`, `imagebuilder:TagResource`

Request (`CreateComponentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | pattern `^[-_A-Za-z-0-9][-_A-Za-z0-9 ]{1,126}[-_A-Za-z-0-9]$` | The name of the component. Image Builder generates the component ARN from a normalized form of the name, so names that differ only in case, spaces, or underscores count as the same name. If a component with the same name and semantic version already exists in your account in the same Amazon Web Services Region, the request creates a new build version for it. If the content is also identical to the latest build version, the request fails because the component already exists. |
| `semanticVersion` | string | body | yes | pattern `^[0-9]+\.[0-9]+\.[0-9]+$` | The semantic version of the component. This version follows the semantic version syntax.<br>Note:<br>The semantic version has four nodes: \<major>.\<minor>.\<patch>/\<build>. You can assign values for the first three, and can filter on all of them.<br>Assignment: For the first three nodes, you can assign any positive integer value, including zero. The upper limit is 2^30-1, or 1073741823, for each node. Image Builder automatically assigns the build number to the fourth node.<br>Patterns: You can use any numeric pattern that adheres to the assignment requirements for the nodes that you can assign. For example, you might choose a software version pattern, such as 1.0.0, or a date, such as 2021.01.01. |
| `description` | string | body | no | length 1..1024 | Describes the contents of the component. |
| `changeDescription` | string | body | no | length 1..1024 | The change description of the component. Describes what change has been made in this version, or what makes this version different from other versions of the component. |
| `platform` | [Platform](shapes-1.md#platform) | body | yes |  | The operating system platform of the component. |
| `supportedOsVersions` | list<string> | body | no | length 1..25 | The operating system (OS) version supported by the component. If the OS information is available, a prefix match is performed against the base image OS version during image recipe creation. |
| `data` | string | body | no | length 1..16000; pattern `^[^\x00]+$` | Component `data` contains inline YAML document content for the component. Alternatively, you can specify the `uri` of a YAML document file stored in Amazon S3. However, you cannot specify both properties. |
| `uri` | string | body | no |  | The `uri` of a YAML component document file. This must be an S3 URL (`s3://bucket/key`), and you must have permission to access the S3 bucket it points to. If you use Amazon S3, you can specify component content up to your service quota for component size, which is 64 KB by default.<br>Alternatively, you can specify the YAML document inline, using the component `data` property. You cannot specify both properties. |
| `kmsKeyId` | string | body | no | length 1..1024 | The Amazon Resource Name (ARN) that uniquely identifies the KMS key used to encrypt this component. This can be either the Key ARN or the Alias ARN. For more information, see [Key identifiers (KeyId)](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#key-id-key-ARN) in the Key Management Service Developer Guide. If you don't specify a key, Image Builder encrypts the component data with a KMS key that Image Builder owns. |
| `tags` | map<string, string> | body | no | length 1..50 | The tags that apply to the component. |
| `clientToken` | string | body | yes | length 1..64 | A unique, case-sensitive identifier you provide to ensure that the operation runs no more than one time. If you retry a request with the same client token, Image Builder returns the original response without running the operation again. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html) in the Amazon EC2 API Reference. |
| `dryRun` | boolean | body | no | model default `false` | Validates the required permissions and request parameters without performing the operation. If validation succeeds, the operation returns a `DryRunOperationException` error response. |

Response (`CreateComponentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `requestId` | string | body | length 1..1024 | The request ID that uniquely identifies this request. |
| `clientToken` | string | body | length 1..64 | The client token that uniquely identifies the request. |
| `componentBuildVersionArn` | string | body | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws(?:-[a-z-]+)?\|third-party):component/[a-z0-9-_]+/[0-9]+\.[0-9]+\.[0-9]+/[0-9]+$` | The Amazon Resource Name (ARN) of the component that the request created. |
| `latestVersionReferences` | [LatestVersionReferences](shapes-1.md#latestversionreferences) | body |  | A set of wildcard version ARNs that always reference the latest version of the resource. ARNs are included for the latest version overall, and for the latest versions within the same major, minor, and patch levels. |

Errors: [`CallRateLimitExceededException`](shapes-1.md#callratelimitexceededexception), [`ClientException`](shapes-1.md#clientexception), [`DryRunOperationException`](shapes-1.md#dryrunoperationexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`IdempotentParameterMismatchException`](shapes-1.md#idempotentparametermismatchexception), [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`InvalidVersionNumberException`](shapes-1.md#invalidversionnumberexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ServiceException`](shapes-1.md#serviceexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `CreateComponent`, lines 1456-1478 of the model file, verbatim): Create a component from a document stored in Amazon S3

```json
          {
            "title": "Create a component from a document stored in Amazon S3",
            "documentation": "The following example creates a component from a YAML definition document that's stored in an Amazon S3 bucket. The definition document for this component includes an AppVersion parameter that recipes can set when they include the component.",
            "input": {
              "name": "my-example-parameterized-component",
              "semanticVersion": "1.0.0",
              "description": "Installs a configurable version of my application",
              "platform": "Linux",
              "uri": "s3://amzn-s3-demo-bucket/components/install-my-app.yaml",
              "clientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE10101"
            },
            "output": {
              "requestId": "0cec8e32-a5c6-4aeb-ac3a-6471c8a2a8a9",
              "clientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE10101",
              "componentBuildVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:component/my-example-parameterized-component/1.0.0/1",
              "latestVersionReferences": {
                "latestVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:component/my-example-parameterized-component/x.x.x",
                "latestMajorVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:component/my-example-parameterized-component/1.x.x",
                "latestMinorVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:component/my-example-parameterized-component/1.0.x",
                "latestPatchVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:component/my-example-parameterized-component/1.0.0"
              }
            }
          },
```

Example from the model (`smithy.api#examples` of `CreateComponent`, lines 1479-1501 of the model file, verbatim): Create a component from an inline document

```json
          {
            "title": "Create a component from an inline document",
            "documentation": "The following example creates a build component from a YAML document provided inline in the request.",
            "input": {
              "name": "my-example-component",
              "semanticVersion": "1.0.0",
              "description": "Installs the latest version of my application",
              "platform": "Linux",
              "data": "name: InstallMyApp\ndescription: Installs my application\nschemaVersion: 1.0\nphases:\n  - name: build\n    steps:\n      - name: InstallApp\n        action: ExecuteBash\n        inputs:\n          commands:\n            - sudo yum -y install my-app\n",
              "clientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
            },
            "output": {
              "requestId": "e769f240-fb6a-4253-88d1-20a80cbe787d",
              "clientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
              "componentBuildVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:component/my-example-component/1.0.0/1",
              "latestVersionReferences": {
                "latestVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:component/my-example-component/x.x.x",
                "latestMajorVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:component/my-example-component/1.x.x",
                "latestMinorVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:component/my-example-component/1.0.x",
                "latestPatchVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:component/my-example-component/1.0.0"
              }
            }
          }
```

### `CreateContainerRecipe`

- Creates a new container recipe. Container recipes define how images are configured, tested, and assessed.
- HTTP: `PUT /CreateContainerRecipe` (success 200)
- CLI: `aws imagebuilder create-container-recipe`
- boto3: `create_container_recipe` (client `imagebuilder`)
- IAM actions: `imagebuilder:CreateContainerRecipe`, `imagebuilder:GetComponent`, `imagebuilder:GetImage`, `imagebuilder:TagResource`

Request (`CreateContainerRecipeRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `containerType` | [ContainerType](shapes-1.md#containertype) | body | yes |  | The type of container to create. |
| `name` | string | body | yes | pattern `^[-_A-Za-z-0-9][-_A-Za-z0-9 ]{1,126}[-_A-Za-z-0-9]$` | The name of the container recipe. The recipe name, combined with the semantic version, must be unique to your account in each Amazon Web Services Region. Image Builder generates the container recipe ARN from a normalized form of the name, so names that differ only in case, spaces, or underscores count as the same name. |
| `description` | string | body | no | length 1..1024 | The description of the container recipe. |
| `semanticVersion` | string | body | yes | pattern `^(?:[0-9]+\|x)\.(?:[0-9]+\|x)\.(?:[0-9]+\|x)$` | The semantic version of the container recipe. This version follows the semantic version syntax.<br>Note:<br>The semantic version has four nodes: \<major>.\<minor>.\<patch>/\<build>. You can assign values for the first three, and can filter on all of them.<br>Assignment: For the first three nodes, you can assign any positive integer value, including zero. The upper limit is 2^30-1, or 1073741823, for each node. Image Builder automatically assigns the build number to the fourth node.<br>Patterns: You can use any numeric pattern that adheres to the assignment requirements for the nodes that you can assign. For example, you might choose a software version pattern, such as 1.0.0, or a date, such as 2021.01.01. |
| `components` | list<[ComponentConfiguration](shapes-1.md#componentconfiguration)> | body | no | length 1.. | The components included in the container recipe. You can specify each component only one time in a recipe. |
| `instanceConfiguration` | [InstanceConfiguration](shapes-1.md#instanceconfiguration) | body | no |  | A group of options that can be used to configure an instance for building and testing container images. |
| `dockerfileTemplateData` | string | body | no | length 1..16000; pattern `^[^\x00]+$` | The Dockerfile template used to build your image, as an inline data blob. You must specify exactly one of the `dockerfileTemplateData` or `dockerfileTemplateUri` properties. For the contextual variables that the template can include, see [Create a new version of a container recipe](https://docs.aws.amazon.com/imagebuilder/latest/userguide/create-container-recipes.html) in the EC2 Image Builder User Guide. |
| `dockerfileTemplateUri` | string | body | no |  | The Amazon S3 URI for the Dockerfile template that is used to build your container image. You must have permission to read the object. Image Builder reads the object once, when it creates the recipe, and stores its content in the recipe. Later changes to the S3 object don't affect the recipe. You must specify exactly one of the `dockerfileTemplateData` or `dockerfileTemplateUri` properties. |
| `platformOverride` | [Platform](shapes-1.md#platform) | body | no |  | Specifies the operating system platform when you use a custom base image. Container recipes support only the Linux and Windows platforms. |
| `imageOsVersionOverride` | string | body | no | length 1..1024 | Specifies the operating system version for the base image. Use this property only when the base image is a container image from a registry. When the base image is an Image Builder image, the operating system version comes from the parent image. |
| `parentImage` | string | body | yes | length 1..1024 | The base image for the container recipe. This can be an Image Builder image resource ARN or a container image URI from a registry, for example `amazonlinux:latest`. |
| `tags` | map<string, string> | body | no | length 1..50 | Tags that are attached to the container recipe. |
| `workingDirectory` | string | body | no | length 1..1024 | The working directory for use during build and test workflows. |
| `targetRepository` | [TargetContainerRepository](shapes-2.md#targetcontainerrepository) | body | yes |  | The destination repository for the container image. The Amazon ECR repository must already exist in the Amazon Web Services Region where the build runs. |
| `kmsKeyId` | string | body | no | length 1..1024 | The Amazon Resource Name (ARN) that uniquely identifies which KMS key is used to encrypt the Dockerfile template. This can be either the Key ARN or the Alias ARN. For more information, see [Key identifiers (KeyId)](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#key-id-key-ARN) in the Key Management Service Developer Guide. |
| `clientToken` | string | body | yes | length 1..64 | A unique, case-sensitive identifier you provide to ensure that the operation runs no more than one time. If you retry a request with the same client token, Image Builder returns the original response without running the operation again. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html) in the Amazon EC2 API Reference. |
| `dryRun` | boolean | body | no | model default `false` | Validates the required permissions and request parameters without performing the operation. If validation succeeds, the operation returns a `DryRunOperationException` error response. |

Response (`CreateContainerRecipeResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `requestId` | string | body | length 1..1024 | The request ID that uniquely identifies this request. |
| `clientToken` | string | body | length 1..64 | The client token that uniquely identifies the request. |
| `containerRecipeArn` | string | body | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws):container-recipe/[a-z0-9-_]+/(?:[0-9]+\|x)\.(?:[0-9]+\|x)\.(?:[0-9]+\|x)$` | Returns the Amazon Resource Name (ARN) of the container recipe that the request created. |
| `latestVersionReferences` | [LatestVersionReferences](shapes-1.md#latestversionreferences) | body |  | A set of wildcard version ARNs that always reference the latest version of the resource. ARNs are included for the latest version overall, and for the latest versions within the same major, minor, and patch levels. |

Errors: [`CallRateLimitExceededException`](shapes-1.md#callratelimitexceededexception), [`ClientException`](shapes-1.md#clientexception), [`DryRunOperationException`](shapes-1.md#dryrunoperationexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`IdempotentParameterMismatchException`](shapes-1.md#idempotentparametermismatchexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`InvalidVersionNumberException`](shapes-1.md#invalidversionnumberexception), [`ResourceAlreadyExistsException`](shapes-1.md#resourcealreadyexistsexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ServiceException`](shapes-1.md#serviceexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `CreateContainerRecipe`, lines 1677-1722 of the model file, verbatim): Create a container recipe with a custom build instance configuration

```json
          {
            "title": "Create a container recipe with a custom build instance configuration",
            "documentation": "The following example creates a container recipe that customizes the Amazon EC2 instance that builds the container image. The build instance launches from an Amazon ECS-optimized instance image and uses a 40 GiB gp3 volume.",
            "input": {
              "containerType": "DOCKER",
              "name": "my-example-container-recipe",
              "semanticVersion": "1.1.0",
              "description": "A container recipe that builds on an ECS-optimized instance image with a larger build volume",
              "parentImage": "amazonlinux:latest",
              "components": [
                {
                  "componentArn": "arn:aws:imagebuilder:us-west-2:111122223333:component/my-example-container-component/1.0.0/1"
                }
              ],
              "instanceConfiguration": {
                "image": "ami-1234567890abcdef0",
                "blockDeviceMappings": [
                  {
                    "deviceName": "/dev/xvda",
                    "ebs": {
                      "volumeSize": 40,
                      "volumeType": "gp3",
                      "deleteOnTermination": true
                    }
                  }
                ]
              },
              "dockerfileTemplateData": "FROM {{{ imagebuilder:parentImage }}}\n{{{ imagebuilder:environments }}}\n{{{ imagebuilder:components }}}\n",
              "targetRepository": {
                "service": "ECR",
                "repositoryName": "my-example-container-repo"
              },
              "clientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE40404"
            },
            "output": {
              "requestId": "4b6fc7f3-5b6b-4086-858e-22d4c7f9a37f",
              "clientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE40404",
              "containerRecipeArn": "arn:aws:imagebuilder:us-west-2:111122223333:container-recipe/my-example-container-recipe/1.1.0",
              "latestVersionReferences": {
                "latestVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:container-recipe/my-example-container-recipe/x.x.x",
                "latestMajorVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:container-recipe/my-example-container-recipe/1.x.x",
                "latestMinorVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:container-recipe/my-example-container-recipe/1.1.x",
                "latestPatchVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:container-recipe/my-example-container-recipe/1.1.0"
              }
            }
          },
```

Example from the model (`smithy.api#examples` of `CreateContainerRecipe`, lines 1723-1754 of the model file, verbatim): Create a container recipe with an inline Dockerfile template

```json
          {
            "title": "Create a container recipe with an inline Dockerfile template",
            "documentation": "The following example creates a Docker container recipe that applies one build component, using the latest Amazon Linux container image as the parent and an existing ECR repository as the target.",
            "input": {
              "containerType": "DOCKER",
              "name": "my-example-container-recipe",
              "semanticVersion": "1.0.0",
              "parentImage": "amazonlinux:latest",
              "components": [
                {
                  "componentArn": "arn:aws:imagebuilder:us-west-2:111122223333:component/my-example-container-component/1.0.0/1"
                }
              ],
              "dockerfileTemplateData": "FROM {{{ imagebuilder:parentImage }}}\n{{{ imagebuilder:environments }}}\n{{{ imagebuilder:components }}}\n",
              "targetRepository": {
                "service": "ECR",
                "repositoryName": "my-example-container-repo"
              },
              "clientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE99999"
            },
            "output": {
              "requestId": "20b16948-45a4-4b3a-9a17-d54779847365",
              "clientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE99999",
              "containerRecipeArn": "arn:aws:imagebuilder:us-west-2:111122223333:container-recipe/my-example-container-recipe/1.0.0",
              "latestVersionReferences": {
                "latestVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:container-recipe/my-example-container-recipe/x.x.x",
                "latestMajorVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:container-recipe/my-example-container-recipe/1.x.x",
                "latestMinorVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:container-recipe/my-example-container-recipe/1.0.x",
                "latestPatchVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:container-recipe/my-example-container-recipe/1.0.0"
              }
            }
          }
```

### `CreateDistributionConfiguration`

- Creates a new distribution configuration. Distribution configurations define and configure the outputs for your images, including the target Regions, accounts, and settings for each Region.
- HTTP: `PUT /CreateDistributionConfiguration` (success 200)
- CLI: `aws imagebuilder create-distribution-configuration`
- boto3: `create_distribution_configuration` (client `imagebuilder`)
- IAM actions: `imagebuilder:CreateDistributionConfiguration`, `imagebuilder:TagResource`, `iam:PassRole`

Request (`CreateDistributionConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | pattern `^[-_A-Za-z-0-9][-_A-Za-z0-9 ]{1,126}[-_A-Za-z-0-9]$` | The name of the distribution configuration. Distribution configuration names must be unique to your account in each Amazon Web Services Region. Image Builder generates the distribution configuration ARN from a normalized form of the name, so names that differ only in case, spaces, or underscores count as the same name. |
| `description` | string | body | no | length 1..1024 | The description of the distribution configuration. |
| `distributions` | list<[Distribution](shapes-2.md#distribution)> | body | yes |  | The distribution settings for the configuration. Each entry defines how output images are distributed in one target Amazon Web Services Region. A Region can appear at most once in the list. |
| `tags` | map<string, string> | body | no | length 1..50 | The tags of the distribution configuration. |
| `clientToken` | string | body | yes | length 1..64 | A unique, case-sensitive identifier you provide to ensure that the operation runs no more than one time. If you retry a request with the same client token, Image Builder returns the original response without running the operation again. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html) in the Amazon EC2 API Reference. |
| `dryRun` | boolean | body | no | model default `false` | Validates the required permissions and request parameters without performing the operation. If validation succeeds, the operation returns a `DryRunOperationException` error response. |

Response (`CreateDistributionConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `requestId` | string | body | length 1..1024 | The request ID that uniquely identifies this request. |
| `clientToken` | string | body | length 1..64 | The client token that uniquely identifies the request. |
| `distributionConfigurationArn` | string | body | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws):distribution-configuration/[a-z0-9-_]+$` | The Amazon Resource Name (ARN) of the distribution configuration that was created by this request. |

Errors: [`CallRateLimitExceededException`](shapes-1.md#callratelimitexceededexception), [`ClientException`](shapes-1.md#clientexception), [`DryRunOperationException`](shapes-1.md#dryrunoperationexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`IdempotentParameterMismatchException`](shapes-1.md#idempotentparametermismatchexception), [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceAlreadyExistsException`](shapes-1.md#resourcealreadyexistsexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ServiceException`](shapes-1.md#serviceexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `CreateDistributionConfiguration`, lines 1962-1989 of the model file, verbatim): Create a distribution configuration

```json
          {
            "title": "Create a distribution configuration",
            "documentation": "The following example creates a distribution configuration that distributes the output AMI to two Regions. The AMI name includes the build date, so that repeated builds create unique AMI names.",
            "input": {
              "name": "my-example-distribution",
              "description": "Copies the output AMI to a second Region",
              "distributions": [
                {
                  "region": "us-west-2",
                  "amiDistributionConfiguration": {
                    "name": "my-example-image-{{ imagebuilder:buildDate }}"
                  }
                },
                {
                  "region": "us-east-1",
                  "amiDistributionConfiguration": {
                    "name": "my-example-image-{{ imagebuilder:buildDate }}"
                  }
                }
              ],
              "clientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE44444"
            },
            "output": {
              "requestId": "ca5312ad-a273-4c8c-817e-042941a5762d",
              "clientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE44444",
              "distributionConfigurationArn": "arn:aws:imagebuilder:us-west-2:111122223333:distribution-configuration/my-example-distribution"
            }
          },
```

Example from the model (`smithy.api#examples` of `CreateDistributionConfiguration`, lines 1990-2028 of the model file, verbatim): Create a distribution configuration with launch permissions and a launch template update

```json
          {
            "title": "Create a distribution configuration with launch permissions and a launch template update",
            "documentation": "The following example creates a distribution configuration that distributes the output AMI to two Regions. In us-east-1, it shares the AMI with another AWS account. In us-west-2, it sets the new AMI as the default version of your launch template.",
            "input": {
              "name": "my-example-distribution",
              "description": "Distributes the output AMI to two Regions and shares it with another account",
              "distributions": [
                {
                  "region": "us-west-2",
                  "amiDistributionConfiguration": {
                    "name": "my-example-image-{{ imagebuilder:buildDate }}"
                  },
                  "launchTemplateConfigurations": [
                    {
                      "launchTemplateId": "lt-1234567890abcdef0",
                      "setDefaultVersion": true
                    }
                  ]
                },
                {
                  "region": "us-east-1",
                  "amiDistributionConfiguration": {
                    "name": "my-example-image-{{ imagebuilder:buildDate }}",
                    "launchPermission": {
                      "userIds": [
                        "444455556666"
                      ]
                    }
                  }
                }
              ],
              "clientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE56789"
            },
            "output": {
              "requestId": "13c97ae8-8e39-4e12-af78-25e70def0933",
              "clientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE56789",
              "distributionConfigurationArn": "arn:aws:imagebuilder:us-west-2:111122223333:distribution-configuration/my-example-distribution"
            }
          }
```

### `CreateImage`

- Creates a new image along with all configured output resources defined in the distribution configuration. You must specify exactly one recipe for your image, using either a `containerRecipeArn` or an `imageRecipeArn`.<br>The response returns as soon as Image Builder creates the new image resource. The image build process runs asynchronously. To check its progress, call [GetImage](https://docs.aws.amazon.com/imagebuilder/latest/APIReference/API_GetImage.html) and check the image status.
- HTTP: `PUT /CreateImage` (success 200)
- CLI: `aws imagebuilder create-image`
- boto3: `create_image` (client `imagebuilder`)
- IAM actions: `imagebuilder:CreateImage`, `imagebuilder:GetContainerRecipe`, `imagebuilder:GetDistributionConfiguration`, `imagebuilder:GetImageRecipe`, `imagebuilder:GetInfrastructureConfiguration`, `imagebuilder:GetWorkflow`, `imagebuilder:TagResource`, `iam:PassRole`

Request (`CreateImageRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `imageRecipeArn` | string | body | no | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws):image-recipe/[a-z0-9-_]+/(?:[0-9]+\|x)\.(?:[0-9]+\|x)\.(?:[0-9]+\|x)$` | The Amazon Resource Name (ARN) of the image recipe that defines how images are configured, tested, and assessed. You must specify either this property or `containerRecipeArn`, but not both. |
| `containerRecipeArn` | string | body | no | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws):container-recipe/[a-z0-9-_]+/(?:[0-9]+\|x)\.(?:[0-9]+\|x)\.(?:[0-9]+\|x)$` | The Amazon Resource Name (ARN) of the container recipe that defines how images are configured and tested. You must specify either this property or `imageRecipeArn`, but not both. |
| `distributionConfigurationArn` | string | body | no | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws):distribution-configuration/[a-z0-9-_]+$` | The Amazon Resource Name (ARN) of the distribution configuration that defines and configures the outputs of the image build. If you don't specify a distribution configuration, Image Builder creates the output image only in the account and Amazon Web Services Region where the build runs. |
| `infrastructureConfigurationArn` | string | body | yes | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws):infrastructure-configuration/[a-z0-9-_]+$` | The Amazon Resource Name (ARN) of the infrastructure configuration that defines the environment in which your image will be built and tested. |
| `imageTestsConfiguration` | [ImageTestsConfiguration](shapes-1.md#imagetestsconfiguration) | body | no |  | Settings that determine whether Image Builder runs tests on the image after building it. Image tests are enabled by default. |
| `enhancedImageMetadataEnabled` | boolean | body | no |  | Specifies whether to collect additional information about the image being created, including the operating system (OS) version and package list. Defaults to `true`. |
| `tags` | map<string, string> | body | no | length 1..50 | The tags of the image. |
| `clientToken` | string | body | yes | length 1..64 | A unique, case-sensitive identifier you provide to ensure that the operation runs no more than one time. If you retry a request with the same client token, Image Builder returns the original response without running the operation again. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html) in the Amazon EC2 API Reference. |
| `imageScanningConfiguration` | [ImageScanningConfiguration](shapes-1.md#imagescanningconfiguration) | body | no |  | The settings that determine whether and how Amazon Inspector scans the image for vulnerabilities. |
| `workflows` | list<[WorkflowConfiguration](shapes-2.md#workflowconfiguration)> | body | no |  | The array of workflow configuration objects for the build. If you specify workflows, they replace the default workflows that Image Builder otherwise runs for the build, and you must also provide an `executionRole`. |
| `executionRole` | string | body | no | length 1..2048; pattern `^(?:arn:aws(?:-[a-z]+)*:iam::[0-9]{12}:role/)?[a-zA-Z_0-9+=,.@\-_/]+$` | The name or Amazon Resource Name (ARN) for the IAM role you create that grants Image Builder access to perform workflow actions. This property is required if you specify `workflows`. If you don't provide a role, Image Builder uses the Image Builder service-linked role in your account, and creates it if it doesn't exist. |
| `loggingConfiguration` | [ImageLoggingConfiguration](shapes-1.md#imageloggingconfiguration) | body | no |  | The CloudWatch Logs log group where Image Builder sends the image build logs. If you specify a log group name outside of the `/aws/imagebuilder/` namespace, you must also provide an `executionRole` that has permission to write to that log group. |

Response (`CreateImageResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `requestId` | string | body | length 1..1024 | The request ID that uniquely identifies this request. |
| `clientToken` | string | body | length 1..64 | The client token that uniquely identifies the request. |
| `imageBuildVersionArn` | string | body | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws(?:-[a-z-]+)?):image/[a-z0-9-_]+/[0-9]+\.[0-9]+\.[0-9]+/[0-9]+$` | The Amazon Resource Name (ARN) of the image that the request created. |
| `latestVersionReferences` | [LatestVersionReferences](shapes-1.md#latestversionreferences) | body |  | A set of wildcard version ARNs that always reference the latest version of the resource. ARNs are included for the latest version overall, and for the latest versions within the same major, minor, and patch levels. |

Errors: [`CallRateLimitExceededException`](shapes-1.md#callratelimitexceededexception), [`ClientException`](shapes-1.md#clientexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`IdempotentParameterMismatchException`](shapes-1.md#idempotentparametermismatchexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ServiceException`](shapes-1.md#serviceexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `CreateImage`, lines 2152-2171 of the model file, verbatim): Create an image

```json
          {
            "title": "Create an image",
            "documentation": "The following example creates a new image from the specified image recipe and infrastructure configuration.",
            "input": {
              "imageRecipeArn": "arn:aws:imagebuilder:us-west-2:111122223333:image-recipe/my-example-recipe/1.0.0",
              "infrastructureConfigurationArn": "arn:aws:imagebuilder:us-west-2:111122223333:infrastructure-configuration/my-example-infrastructure",
              "clientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLEeeeee"
            },
            "output": {
              "requestId": "62e9b43f-a9fd-4272-89fb-ce6235d07ab4",
              "clientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLEeeeee",
              "imageBuildVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-recipe/1.0.0/1",
              "latestVersionReferences": {
                "latestVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-recipe/x.x.x",
                "latestMajorVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-recipe/1.x.x",
                "latestMinorVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-recipe/1.0.x",
                "latestPatchVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-recipe/1.0.0"
              }
            }
          },
```

Example from the model (`smithy.api#examples` of `CreateImage`, lines 2172-2205 of the model file, verbatim): Create an image with custom build and parallel test workflows

```json
          {
            "title": "Create an image with custom build and parallel test workflows",
            "documentation": "The following example creates an image that uses your custom build and test workflows. It uses the Image Builder service-linked role as the execution role. Both test workflows are in the same parallel group, so they can run at the same time after the build workflow completes.",
            "input": {
              "imageRecipeArn": "arn:aws:imagebuilder:us-west-2:111122223333:image-recipe/my-example-recipe/1.0.0",
              "infrastructureConfigurationArn": "arn:aws:imagebuilder:us-west-2:111122223333:infrastructure-configuration/my-example-infrastructure",
              "workflows": [
                {
                  "workflowArn": "arn:aws:imagebuilder:us-west-2:111122223333:workflow/build/my-example-workflow/1.0.0/1"
                },
                {
                  "workflowArn": "arn:aws:imagebuilder:us-west-2:111122223333:workflow/test/my-example-integration-tests/1.0.0/1",
                  "parallelGroup": "post-build-tests"
                },
                {
                  "workflowArn": "arn:aws:imagebuilder:us-west-2:111122223333:workflow/test/my-example-compliance-tests/1.0.0/1",
                  "parallelGroup": "post-build-tests"
                }
              ],
              "executionRole": "arn:aws:iam::111122223333:role/aws-service-role/imagebuilder.amazonaws.com/AWSServiceRoleForImageBuilder",
              "clientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE01234"
            },
            "output": {
              "requestId": "359f18b1-814f-4857-987f-924214970897",
              "clientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE01234",
              "imageBuildVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-recipe/1.0.0/1",
              "latestVersionReferences": {
                "latestVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-recipe/x.x.x",
                "latestMajorVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-recipe/1.x.x",
                "latestMinorVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-recipe/1.0.x",
                "latestPatchVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-recipe/1.0.0"
              }
            }
          }
```

### `CreateImagePipeline`

- Creates a new image pipeline. Use image pipelines to automate the creation and distribution of images. You must specify exactly one recipe for the pipeline, using either a `containerRecipeArn` or an `imageRecipeArn`.
- HTTP: `PUT /CreateImagePipeline` (success 200)
- CLI: `aws imagebuilder create-image-pipeline`
- boto3: `create_image_pipeline` (client `imagebuilder`)
- IAM actions: `imagebuilder:CreateImagePipeline`, `imagebuilder:GetContainerRecipe`, `imagebuilder:GetDistributionConfiguration`, `imagebuilder:GetImageRecipe`, `imagebuilder:GetInfrastructureConfiguration`, `imagebuilder:GetWorkflow`, `imagebuilder:TagResource`, `iam:PassRole`

Request (`CreateImagePipelineRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | pattern `^[-_A-Za-z-0-9][-_A-Za-z0-9 ]{1,126}[-_A-Za-z-0-9]$` | The name of the image pipeline. Pipeline names must be unique to your account in each Amazon Web Services Region. Image Builder generates the pipeline ARN from a normalized form of the name, so names that differ only in case, spaces, or underscores count as the same name. |
| `description` | string | body | no | length 1..1024 | The description of the image pipeline. |
| `imageRecipeArn` | string | body | no | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws):image-recipe/[a-z0-9-_]+/(?:[0-9]+\|x)\.(?:[0-9]+\|x)\.(?:[0-9]+\|x)$` | The Amazon Resource Name (ARN) of the image recipe that configures images created by this image pipeline. You must specify either this property or `containerRecipeArn`, but not both. |
| `containerRecipeArn` | string | body | no | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws):container-recipe/[a-z0-9-_]+/(?:[0-9]+\|x)\.(?:[0-9]+\|x)\.(?:[0-9]+\|x)$` | The Amazon Resource Name (ARN) of the container recipe that is used to configure images created by this container pipeline. You must specify either this property or `imageRecipeArn`, but not both. |
| `infrastructureConfigurationArn` | string | body | yes | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws):infrastructure-configuration/[a-z0-9-_]+$` | The Amazon Resource Name (ARN) of the infrastructure configuration that builds images created by this image pipeline. |
| `distributionConfigurationArn` | string | body | no | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws):distribution-configuration/[a-z0-9-_]+$` | The Amazon Resource Name (ARN) of the distribution configuration that configures and distributes images created by this image pipeline. |
| `imageTestsConfiguration` | [ImageTestsConfiguration](shapes-1.md#imagetestsconfiguration) | body | no |  | Specifies the test settings that Image Builder applies to images that this pipeline creates. If you don't provide test settings, Image Builder stores a default configuration with image tests enabled. |
| `enhancedImageMetadataEnabled` | boolean | body | no |  | Specifies whether to collect additional information about the image being created, including the operating system (OS) version and package list. Defaults to `true`. |
| `schedule` | [Schedule](shapes-1.md#schedule) | body | no |  | The schedule of the image pipeline. If you don't provide a schedule, the pipeline runs only when you call StartImagePipelineExecution. |
| `status` | [PipelineStatus](shapes-1.md#pipelinestatus) | body | no |  | The status of the image pipeline. If you don't specify a status, it defaults to `ENABLED`. A disabled pipeline doesn't run on its schedule, but you can still start builds manually. |
| `tags` | map<string, string> | body | no | length 1..50 | The tags of the image pipeline. |
| `imageTags` | map<string, string> | body | no | length 1..50 | The tags that Image Builder applies to the Image Builder image resource that this pipeline's scheduled executions create. These tags don't apply to the output AMI. To tag output AMIs, use `amiTags` in the pipeline's distribution configuration. |
| `clientToken` | string | body | yes | length 1..64 | A unique, case-sensitive identifier you provide to ensure that the operation runs no more than one time. If you retry a request with the same client token, Image Builder returns the original response without running the operation again. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html) in the Amazon EC2 API Reference. |
| `imageScanningConfiguration` | [ImageScanningConfiguration](shapes-1.md#imagescanningconfiguration) | body | no |  | The settings that determine whether and how Amazon Inspector scans the images that this pipeline creates. |
| `workflows` | list<[WorkflowConfiguration](shapes-2.md#workflowconfiguration)> | body | no |  | The array of workflow configuration objects for builds that this pipeline starts. If you specify workflows, they replace the default workflows that Image Builder otherwise runs for the pipeline's builds. For example, if your list doesn't include a test workflow, the pipeline's builds don't run one. You must also specify `executionRole` when you provide workflows. |
| `executionRole` | string | body | no | length 1..2048; pattern `^(?:arn:aws(?:-[a-z]+)*:iam::[0-9]{12}:role/)?[a-zA-Z_0-9+=,.@\-_/]+$` | The name or Amazon Resource Name (ARN) for the IAM role you create that grants Image Builder access to perform workflow actions. |
| `loggingConfiguration` | [PipelineLoggingConfiguration](shapes-1.md#pipelineloggingconfiguration) | body | no |  | Specifies the logging configuration for the image pipeline. Use this to define custom CloudWatch Logs log groups for your pipeline execution logs and image build logs. The service manages log groups with names starting with `/aws/imagebuilder/` using the service-linked role. For custom log group names outside of this prefix, you must also provide an `executionRole`. |
| `dryRun` | boolean | body | no | model default `false` | Validates the required permissions and request parameters without performing the operation. If validation succeeds, the operation returns a `DryRunOperationException` error response. |

Response (`CreateImagePipelineResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `requestId` | string | body | length 1..1024 | The request ID that uniquely identifies this request. |
| `clientToken` | string | body | length 1..64 | The client token that uniquely identifies the request. |
| `imagePipelineArn` | string | body | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws):image-pipeline/[a-z0-9-_]+$` | The Amazon Resource Name (ARN) of the image pipeline that was created by this request. |

Errors: [`CallRateLimitExceededException`](shapes-1.md#callratelimitexceededexception), [`ClientException`](shapes-1.md#clientexception), [`DryRunOperationException`](shapes-1.md#dryrunoperationexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`IdempotentParameterMismatchException`](shapes-1.md#idempotentparametermismatchexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceAlreadyExistsException`](shapes-1.md#resourcealreadyexistsexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ServiceException`](shapes-1.md#serviceexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `CreateImagePipeline`, lines 2260-2281 of the model file, verbatim): Create an image pipeline

```json
          {
            "title": "Create an image pipeline",
            "documentation": "The following example creates a pipeline that builds a new image version every Sunday at 9:00 AM UTC, if the base image or components have updates.",
            "input": {
              "name": "my-example-pipeline",
              "description": "Builds a new version of my image every Sunday",
              "imageRecipeArn": "arn:aws:imagebuilder:us-west-2:111122223333:image-recipe/my-example-recipe/1.0.0",
              "infrastructureConfigurationArn": "arn:aws:imagebuilder:us-west-2:111122223333:infrastructure-configuration/my-example-infrastructure",
              "distributionConfigurationArn": "arn:aws:imagebuilder:us-west-2:111122223333:distribution-configuration/my-example-distribution",
              "schedule": {
                "scheduleExpression": "cron(0 9 ? * SUN *)",
                "pipelineExecutionStartCondition": "EXPRESSION_MATCH_AND_DEPENDENCY_UPDATES_AVAILABLE"
              },
              "status": "ENABLED",
              "clientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE55555"
            },
            "output": {
              "requestId": "db0a9329-35ef-4b53-98d0-a34385e44e28",
              "clientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE55555",
              "imagePipelineArn": "arn:aws:imagebuilder:us-west-2:111122223333:image-pipeline/my-example-pipeline"
            }
          },
```

Example from the model (`smithy.api#examples` of `CreateImagePipeline`, lines 2282-2316 of the model file, verbatim): Create an image pipeline with scanning, custom workflows, and an auto-disable policy

```json
          {
            "title": "Create an image pipeline with scanning, custom workflows, and an auto-disable policy",
            "documentation": "The following example creates a pipeline that uses your custom build workflow and enables image scanning. The schedule evaluates its cron expression in the America/Los_Angeles time zone. The auto-disable policy disables the pipeline after 3 consecutive failed scheduled builds.",
            "input": {
              "name": "my-example-pipeline",
              "description": "Builds a scanned image with my custom build workflow on Sunday mornings when dependency updates are available",
              "imageRecipeArn": "arn:aws:imagebuilder:us-west-2:111122223333:image-recipe/my-example-recipe/1.1.0",
              "infrastructureConfigurationArn": "arn:aws:imagebuilder:us-west-2:111122223333:infrastructure-configuration/my-example-infrastructure",
              "distributionConfigurationArn": "arn:aws:imagebuilder:us-west-2:111122223333:distribution-configuration/my-example-distribution",
              "workflows": [
                {
                  "workflowArn": "arn:aws:imagebuilder:us-west-2:111122223333:workflow/build/my-example-workflow/1.0.0/1"
                }
              ],
              "executionRole": "arn:aws:iam::111122223333:role/aws-service-role/imagebuilder.amazonaws.com/AWSServiceRoleForImageBuilder",
              "imageScanningConfiguration": {
                "imageScanningEnabled": true
              },
              "schedule": {
                "scheduleExpression": "cron(0 9 ? * SUN *)",
                "timezone": "America/Los_Angeles",
                "pipelineExecutionStartCondition": "EXPRESSION_MATCH_AND_DEPENDENCY_UPDATES_AVAILABLE",
                "autoDisablePolicy": {
                  "failureCount": 3
                }
              },
              "status": "ENABLED",
              "clientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE30303"
            },
            "output": {
              "requestId": "f8da3ec9-4b76-4aa3-817a-c35a90f59dca",
              "clientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE30303",
              "imagePipelineArn": "arn:aws:imagebuilder:us-west-2:111122223333:image-pipeline/my-example-pipeline"
            }
          }
```

### `CreateImageRecipe`

- Creates a new image recipe. Image recipes define how images are configured, tested, and assessed.
- HTTP: `PUT /CreateImageRecipe` (success 200)
- CLI: `aws imagebuilder create-image-recipe`
- boto3: `create_image_recipe` (client `imagebuilder`)
- IAM actions: `imagebuilder:CreateImageRecipe`, `imagebuilder:GetComponent`, `imagebuilder:GetImage`, `imagebuilder:TagResource`

Request (`CreateImageRecipeRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | pattern `^[-_A-Za-z-0-9][-_A-Za-z0-9 ]{1,126}[-_A-Za-z-0-9]$` | The name of the image recipe. The recipe name, combined with the semantic version, must be unique to your account in each Amazon Web Services Region. Image Builder generates the image recipe ARN from a normalized form of the name, so names that differ only in case, spaces, or underscores count as the same name. |
| `description` | string | body | no | length 1..1024 | The description of the image recipe. |
| `semanticVersion` | string | body | yes | pattern `^(?:[0-9]+\|x)\.(?:[0-9]+\|x)\.(?:[0-9]+\|x)$` | The semantic version of the image recipe. This version follows the semantic version syntax.<br>Note:<br>The semantic version has four nodes: \<major>.\<minor>.\<patch>/\<build>. You can assign values for the first three, and can filter on all of them.<br>Assignment: For the first three nodes, you can assign any positive integer value, including zero. The upper limit is 2^30-1, or 1073741823, for each node. Image Builder automatically assigns the build number to the fourth node.<br>Patterns: You can use any numeric pattern that adheres to the assignment requirements for the nodes that you can assign. For example, you might choose a software version pattern, such as 1.0.0, or a date, such as 2021.01.01. |
| `components` | list<[ComponentConfiguration](shapes-1.md#componentconfiguration)> | body | no | length 1.. | The components included in the image recipe. Components are optional. A recipe with no components bakes the base image without additional customization. You can specify each component only one time in a recipe. Components with a status of `DEPRECATED` or `DISABLED` can't be added to new recipes. |
| `parentImage` | string | body | yes | length 1..1024 | The base image for customizations specified in the image recipe. You can specify the parent image using one of the following options:<br>- AMI ID<br>- Image Builder image Amazon Resource Name (ARN)<br>- Amazon Web Services Systems Manager (SSM) Parameter Store Parameter, prefixed by `ssm:`, followed by the parameter name or ARN.<br>- Amazon Web Services Marketplace product ID<br>If you enter an AMI ID or an SSM parameter that contains the AMI ID, you must have access to the AMI. The AMI must also be in the Region where you're creating the recipe. |
| `blockDeviceMappings` | list<[InstanceBlockDeviceMapping](shapes-1.md#instanceblockdevicemapping)> | body | no |  | The block device mappings that Image Builder applies to the build instance and the output AMI. For example, you can override the size of the base image's root volume or attach additional EBS volumes. |
| `tags` | map<string, string> | body | no | length 1..50 | The tags of the image recipe. |
| `workingDirectory` | string | body | no | length 1..1024 | The working directory used during build and test workflows. If you don't specify a working directory, Image Builder uses `/tmp` for Linux and macOS build instances, and `C:/` for Windows build instances. |
| `additionalInstanceConfiguration` | [AdditionalInstanceConfiguration](shapes-2.md#additionalinstanceconfiguration) | body | no |  | The additional settings and launch scripts for your build instances. |
| `amiTags` | map<string, string> | body | no | length 1..50 | Tags that are applied to the AMI that Image Builder creates during the Build phase prior to image distribution. |
| `amiWatermarks` | list<string> | body | no | length 1..5 | The AMI watermark names to attach to the output AMI from this recipe. AMI watermarks are lineage markers. They automatically propagate to derivative AMIs when the source AMI is copied or distributed across Regions or accounts.<br>Note:<br>AMI watermarks are supported only for image recipes. AMIs with watermarks cannot be made public. |
| `clientToken` | string | body | yes | length 1..64 | A unique, case-sensitive identifier you provide to ensure that the operation runs no more than one time. If you retry a request with the same client token, Image Builder returns the original response without running the operation again. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html) in the Amazon EC2 API Reference. |
| `dryRun` | boolean | body | no | model default `false` | Validates the required permissions and request parameters without performing the operation. If validation succeeds, the operation returns a `DryRunOperationException` error response. |

Response (`CreateImageRecipeResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `requestId` | string | body | length 1..1024 | The request ID that uniquely identifies this request. |
| `clientToken` | string | body | length 1..64 | The client token that uniquely identifies the request. |
| `imageRecipeArn` | string | body | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws):image-recipe/[a-z0-9-_]+/(?:[0-9]+\|x)\.(?:[0-9]+\|x)\.(?:[0-9]+\|x)$` | The Amazon Resource Name (ARN) of the image recipe that was created by this request. |
| `latestVersionReferences` | [LatestVersionReferences](shapes-1.md#latestversionreferences) | body |  | A set of wildcard version ARNs that always reference the latest version of the resource. ARNs are included for the latest version overall, and for the latest versions within the same major, minor, and patch levels. |

Errors: [`CallRateLimitExceededException`](shapes-1.md#callratelimitexceededexception), [`ClientException`](shapes-1.md#clientexception), [`DryRunOperationException`](shapes-1.md#dryrunoperationexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`IdempotentParameterMismatchException`](shapes-1.md#idempotentparametermismatchexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`InvalidVersionNumberException`](shapes-1.md#invalidversionnumberexception), [`ResourceAlreadyExistsException`](shapes-1.md#resourcealreadyexistsexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ServiceException`](shapes-1.md#serviceexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `CreateImageRecipe`, lines 2521-2547 of the model file, verbatim): Create an image recipe

```json
          {
            "title": "Create an image recipe",
            "documentation": "The following example creates an image recipe that applies a custom component on top of the latest Amazon Linux 2023 base image.",
            "input": {
              "name": "my-example-recipe",
              "semanticVersion": "1.0.0",
              "description": "An image recipe that installs my application on Amazon Linux 2023",
              "parentImage": "arn:aws:imagebuilder:us-west-2:aws:image/amazon-linux-2023-x86/x.x.x",
              "components": [
                {
                  "componentArn": "arn:aws:imagebuilder:us-west-2:111122223333:component/my-example-component/1.0.0/1"
                }
              ],
              "clientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222"
            },
            "output": {
              "requestId": "89f4af2f-4f28-45e6-a9d8-abeba591df6a",
              "clientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
              "imageRecipeArn": "arn:aws:imagebuilder:us-west-2:111122223333:image-recipe/my-example-recipe/1.0.0",
              "latestVersionReferences": {
                "latestVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:image-recipe/my-example-recipe/x.x.x",
                "latestMajorVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:image-recipe/my-example-recipe/1.x.x",
                "latestMinorVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:image-recipe/my-example-recipe/1.0.x",
                "latestPatchVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:image-recipe/my-example-recipe/1.0.0"
              }
            }
          },
```

Example from the model (`smithy.api#examples` of `CreateImageRecipe`, lines 2548-2593 of the model file, verbatim): Create an image recipe with component parameters and block device mappings

```json
          {
            "title": "Create an image recipe with component parameters and block device mappings",
            "documentation": "The following example creates an image recipe that configures its components and storage. The AppVersion component parameter selects the application version to install. The block device mapping increases the root volume to an encrypted 30 GiB gp3 volume.",
            "input": {
              "name": "my-example-recipe",
              "semanticVersion": "1.1.0",
              "description": "Installs a specific version of my application on Amazon Linux 2023 with a larger encrypted root volume",
              "parentImage": "arn:aws:imagebuilder:us-west-2:aws:image/amazon-linux-2023-x86/x.x.x",
              "components": [
                {
                  "componentArn": "arn:aws:imagebuilder:us-west-2:111122223333:component/my-example-parameterized-component/1.0.0/1",
                  "parameters": [
                    {
                      "name": "AppVersion",
                      "value": [
                        "2.5.0"
                      ]
                    }
                  ]
                }
              ],
              "blockDeviceMappings": [
                {
                  "deviceName": "/dev/xvda",
                  "ebs": {
                    "volumeSize": 30,
                    "volumeType": "gp3",
                    "encrypted": true,
                    "deleteOnTermination": true
                  }
                }
              ],
              "clientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE20202"
            },
            "output": {
              "requestId": "e3bdc054-d12e-4578-a847-68a18da724ca",
              "clientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE20202",
              "imageRecipeArn": "arn:aws:imagebuilder:us-west-2:111122223333:image-recipe/my-example-recipe/1.1.0",
              "latestVersionReferences": {
                "latestVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:image-recipe/my-example-recipe/x.x.x",
                "latestMajorVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:image-recipe/my-example-recipe/1.x.x",
                "latestMinorVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:image-recipe/my-example-recipe/1.1.x",
                "latestPatchVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:image-recipe/my-example-recipe/1.1.0"
              }
            }
          }
```

### `CreateInfrastructureConfiguration`

- Creates a new infrastructure configuration. An infrastructure configuration defines the environment in which your image will be built and tested.
- HTTP: `PUT /CreateInfrastructureConfiguration` (success 200)
- CLI: `aws imagebuilder create-infrastructure-configuration`
- boto3: `create_infrastructure_configuration` (client `imagebuilder`)
- IAM actions: `imagebuilder:CreateInfrastructureConfiguration`, `imagebuilder:TagResource`, `iam:GetInstanceProfile`, `iam:PassRole`

Request (`CreateInfrastructureConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | pattern `^[-_A-Za-z-0-9][-_A-Za-z0-9 ]{1,126}[-_A-Za-z-0-9]$` | The name of the infrastructure configuration. Infrastructure configuration names must be unique to your account in each Amazon Web Services Region. Image Builder generates the infrastructure configuration ARN from a normalized form of the name, so names that differ only in case, spaces, or underscores count as the same name. |
| `description` | string | body | no | length 1..1024 | The description of the infrastructure configuration. |
| `instanceTypes` | list<string> | body | no |  | The instance types of the infrastructure configuration. You can specify one or more instance types to use for this build. Image Builder picks one of these instance types based on availability. If you don't specify instance types, Image Builder selects compatible instance types automatically. If you specify a Dedicated Host, Image Builder uses only instance types that the host supports. |
| `instanceProfileName` | string | body | yes | length 1..256; pattern `^[\w+=,.@-]+$` | The instance profile to associate with the instance used to customize your Amazon EC2 AMI. The instance profile must exist in your account. |
| `securityGroupIds` | list<string> | body | no |  | The security group IDs to associate with the instance used to customize your Amazon EC2 AMI. |
| `subnetId` | string | body | no | length 1..1024 | The subnet ID in which to place the instance used to customize your Amazon EC2 AMI. If you specify `subnetId`, you must also specify one or more security group IDs in `securityGroupIds`. Otherwise, the request fails. |
| `logging` | [Logging](shapes-1.md#logging) | body | no |  | The logging configuration of the infrastructure configuration. When you configure S3 logs, Image Builder writes logs from the build and test process to the specified bucket under the key prefix. |
| `keyPair` | string | body | no | length 1..1024 | The key pair of the infrastructure configuration. You can use this to log on to and debug the instance used to create your image. |
| `terminateInstanceOnFailure` | boolean | body | no |  | Specifies whether to terminate the instance on failure. Set to false if you want Image Builder to retain the instance used to configure your AMI if the build or test phase of your workflow fails. Defaults to `true`. |
| `terminateInstanceOnCompletion` | boolean | body | no |  | Specifies whether Image Builder terminates build and test instances when image creation ends without a failure (success, cancellation, or expiration). Defaults to `true`. |
| `snsTopicArn` | string | body | no | pattern `^arn:aws[^:]*:sns:[^:]+:[0-9]{12}:[a-zA-Z0-9-_]{1,256}$` | The Amazon Resource Name (ARN) of the SNS topic to which Image Builder sends image build event notifications. Specify a standard topic. Image Builder doesn't support FIFO topics. Image Builder validates the topic when you create or update the configuration. You must have permission to publish to the topic.<br>Note:<br>EC2 Image Builder can't send notifications to SNS topics that are encrypted using keys from other accounts. If your SNS topic is encrypted, the key must be owned by the same account that owns your Image Builder resources. |
| `resourceTags` | map<string, string> | body | no | length 1..30 | The metadata tags to assign to the Amazon EC2 instance that Image Builder launches during the build process. Tags are formatted as key value pairs. Tag keys can't begin with `aws:` or match one of the following reserved keys: `CreatedBy`, `Ec2ImageBuilderArn`, `Name`, or `Tags`. |
| `instanceMetadataOptions` | [InstanceMetadataOptions](shapes-1.md#instancemetadataoptions) | body | no |  | The instance metadata service (IMDS) settings that Image Builder applies to the EC2 build and test instances it launches during image creation. If you don't set these options, the EC2 launch defaults for the instance apply. For more information about instance metadata options, see one of the following links:<br>- [Configure the instance metadata options](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/configuring-instance-metadata-options.html) in the Amazon EC2 User Guide for Linux instances.<br>- [Configure the instance metadata options](https://docs.aws.amazon.com/AWSEC2/latest/WindowsGuide/configuring-instance-metadata-options.html) in the Amazon EC2 Windows Guide for Windows instances. |
| `tags` | map<string, string> | body | no | length 1..50 | The metadata tags to assign to the infrastructure configuration resource that Image Builder creates as output. Tags are formatted as key value pairs. |
| `placement` | [Placement](shapes-2.md#placement) | body | no |  | The instance placement settings that define where the build and test instances that Image Builder launches during image creation run. These settings don't affect instances that you launch from the output image. |
| `parentInstance` | [ParentInstanceConfiguration](shapes-1.md#parentinstanceconfiguration) | body | no |  | The Amazon EC2 Auto Scaling group that Image Builder takes the build instance from, instead of launching a new instance. This applies only to the build phase.<br>To use this feature, the execution role for the build must have permissions to describe the Auto Scaling group, tag the instance while it's still in the group, and detach it from the group. For more information, see [Build on an instance from an Auto Scaling group](https://docs.aws.amazon.com/imagebuilder/latest/userguide/infra-config-parent-instance.html) in the EC2 Image Builder User Guide. |
| `clientToken` | string | body | yes | length 1..64 | A unique, case-sensitive identifier you provide to ensure that the operation runs no more than one time. If you retry a request with the same client token, Image Builder returns the original response without running the operation again. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html) in the Amazon EC2 API Reference. |
| `dryRun` | boolean | body | no | model default `false` | Validates the required permissions and request parameters without performing the operation. If validation succeeds, the operation returns a `DryRunOperationException` error response. |

Response (`CreateInfrastructureConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `requestId` | string | body | length 1..1024 | The request ID that uniquely identifies this request. |
| `clientToken` | string | body | length 1..64 | The client token that uniquely identifies the request. |
| `infrastructureConfigurationArn` | string | body | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws):infrastructure-configuration/[a-z0-9-_]+$` | The Amazon Resource Name (ARN) of the infrastructure configuration that was created by this request. |

Errors: [`CallRateLimitExceededException`](shapes-1.md#callratelimitexceededexception), [`ClientException`](shapes-1.md#clientexception), [`DryRunOperationException`](shapes-1.md#dryrunoperationexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`IdempotentParameterMismatchException`](shapes-1.md#idempotentparametermismatchexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceAlreadyExistsException`](shapes-1.md#resourcealreadyexistsexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ServiceException`](shapes-1.md#serviceexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `CreateInfrastructureConfiguration`, lines 2887-2906 of the model file, verbatim): Create an infrastructure configuration

```json
          {
            "title": "Create an infrastructure configuration",
            "documentation": "The following example creates an infrastructure configuration that gives Image Builder a choice of two instance types for its build and test instances.",
            "input": {
              "name": "my-example-infrastructure",
              "description": "An infrastructure configuration for Amazon Linux builds",
              "instanceProfileName": "EC2InstanceProfileForImageBuilder",
              "instanceTypes": [
                "t3.medium",
                "t3.large"
              ],
              "terminateInstanceOnFailure": true,
              "clientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE33333"
            },
            "output": {
              "requestId": "67082698-415b-4d9f-8be0-84a58380b93f",
              "clientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE33333",
              "infrastructureConfigurationArn": "arn:aws:imagebuilder:us-west-2:111122223333:infrastructure-configuration/my-example-infrastructure"
            }
          },
```

Example from the model (`smithy.api#examples` of `CreateInfrastructureConfiguration`, lines 2907-2933 of the model file, verbatim): Create an infrastructure configuration with instance placement and metadata options

```json
          {
            "title": "Create an infrastructure configuration with instance placement and metadata options",
            "documentation": "The following example creates an infrastructure configuration. It places your build and test instances in a single Availability Zone and requires IMDSv2 for instance metadata requests. It also applies resource tags to the resources that Image Builder creates during the build.",
            "input": {
              "name": "my-example-infrastructure",
              "description": "An infrastructure configuration that pins build instances to one Availability Zone and requires IMDSv2",
              "instanceProfileName": "my-example-instance-role",
              "placement": {
                "availabilityZone": "us-west-2a"
              },
              "instanceMetadataOptions": {
                "httpTokens": "required",
                "httpPutResponseHopLimit": 2
              },
              "resourceTags": {
                "CostCenter": "12345",
                "Environment": "test"
              },
              "terminateInstanceOnFailure": true,
              "clientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE98765"
            },
            "output": {
              "requestId": "b96b54d8-daa6-4fdf-b25a-7b570bc2ab25",
              "clientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE98765",
              "infrastructureConfigurationArn": "arn:aws:imagebuilder:us-west-2:111122223333:infrastructure-configuration/my-example-infrastructure"
            }
          }
```

### `CreateLifecyclePolicy`

- Creates a lifecycle policy resource.
- HTTP: `PUT /CreateLifecyclePolicy` (success 200)
- CLI: `aws imagebuilder create-lifecycle-policy`
- boto3: `create_lifecycle_policy` (client `imagebuilder`)
- IAM actions: `imagebuilder:CreateLifecyclePolicy`, `imagebuilder:TagResource`, `iam:PassRole`

Request (`CreateLifecyclePolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | pattern `^[-_A-Za-z-0-9][-_A-Za-z0-9 ]{1,126}[-_A-Za-z-0-9]$` | The name of the lifecycle policy to create. Policy names must be unique to your account in each Amazon Web Services Region. Image Builder generates the policy ARN from a normalized form of the name, so names that differ only in case, spaces, or underscores count as the same name. You can't change the name after creation. |
| `description` | string | body | no | length 1..1024 | Optional description for the lifecycle policy. |
| `status` | [LifecyclePolicyStatus](shapes-1.md#lifecyclepolicystatus) | body | no |  | Indicates whether the lifecycle policy resource is enabled. If you don't specify a status, it defaults to `ENABLED`. Only enabled policies run on their schedule. |
| `executionRole` | string | body | yes | length 1..2048; pattern `^(?:arn:aws(?:-[a-z]+)*:iam::[0-9]{12}:role/)?[a-zA-Z_0-9+=,.@\-_/]+$` | The name or Amazon Resource Name (ARN) for the IAM role you create that grants Image Builder access to run lifecycle actions. You must have permission to pass the role, and the role's trust policy must allow the Image Builder service principal to assume it. |
| `resourceType` | [LifecyclePolicyResourceType](shapes-1.md#lifecyclepolicyresourcetype) | body | yes |  | The type of Image Builder resource that the lifecycle policy applies to. The resource type determines the allowed rule actions: policies for AMI-based Image Builder images support `DELETE`, `DEPRECATE`, and `DISABLE`, and policies for container-based Image Builder images support only `DELETE`. You can't change the resource type after creation. |
| `policyDetails` | list<[LifecyclePolicyDetail](shapes-1.md#lifecyclepolicydetail)> | body | yes | length 1..3 | Configuration details for the lifecycle policy rules. A policy can contain at most one rule per action type: one `DELETE`, one `DEPRECATE`, and one `DISABLE`. |
| `resourceSelection` | [LifecyclePolicyResourceSelection](shapes-1.md#lifecyclepolicyresourceselection) | body | yes |  | Selection criteria for the resources that the lifecycle policy applies to. You must specify exactly one selection criteria: either recipes or a tag map, not both. |
| `tags` | map<string, string> | body | no | length 1..50 | Tags to apply to the lifecycle policy resource. |
| `clientToken` | string | body | yes | length 1..64 | A unique, case-sensitive identifier you provide to ensure that the operation runs no more than one time. If you retry a request with the same client token, Image Builder returns the original response without running the operation again. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html) in the Amazon EC2 API Reference. |
| `dryRun` | boolean | body | no | model default `false` | Validates the required permissions and request parameters without performing the operation. If validation succeeds, the operation returns a `DryRunOperationException` error response. |

Response (`CreateLifecyclePolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `clientToken` | string | body | length 1..64 | The client token that uniquely identifies the request. |
| `lifecyclePolicyArn` | string | body | length 0..1024; pattern `^arn:aws(?:-[a-z]+)*:imagebuilder:[a-z]{2,}(?:-[a-z]+)+-[0-9]+:(?:[0-9]{12}\|aws):lifecycle-policy/[a-z0-9-_]+$` | The Amazon Resource Name (ARN) of the lifecycle policy that the request created. |

Errors: [`CallRateLimitExceededException`](shapes-1.md#callratelimitexceededexception), [`ClientException`](shapes-1.md#clientexception), [`DryRunOperationException`](shapes-1.md#dryrunoperationexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`IdempotentParameterMismatchException`](shapes-1.md#idempotentparametermismatchexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceAlreadyExistsException`](shapes-1.md#resourcealreadyexistsexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ServiceException`](shapes-1.md#serviceexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `CreateLifecyclePolicy`, lines 3135-3165 of the model file, verbatim): Create a lifecycle policy

```json
          {
            "title": "Create a lifecycle policy",
            "documentation": "The following example creates a lifecycle policy that deletes AMI-based images six months after they were created, selecting the images that match the specified resource tags.",
            "input": {
              "name": "my-example-lifecycle-policy",
              "executionRole": "arn:aws:iam::111122223333:role/my-example-lifecycle-role",
              "resourceType": "AMI_IMAGE",
              "policyDetails": [
                {
                  "action": {
                    "type": "DELETE"
                  },
                  "filter": {
                    "type": "AGE",
                    "value": 6,
                    "unit": "MONTHS"
                  }
                }
              ],
              "resourceSelection": {
                "tagMap": {
                  "Environment": "test"
                }
              },
              "clientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE13579"
            },
            "output": {
              "clientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE13579",
              "lifecyclePolicyArn": "arn:aws:imagebuilder:us-west-2:111122223333:lifecycle-policy/my-example-lifecycle-policy"
            }
          },
```

Example from the model (`smithy.api#examples` of `CreateLifecyclePolicy`, lines 3166-3210 of the model file, verbatim): Create a lifecycle policy with exclusion rules

```json
          {
            "title": "Create a lifecycle policy with exclusion rules",
            "documentation": "The following example creates a lifecycle policy that deletes images created from the specified recipe version after six months. The policy excludes images whose AMIs launched an instance within the last 30 days or are tagged to be retained.",
            "input": {
              "name": "my-example-lifecycle-policy",
              "executionRole": "arn:aws:iam::111122223333:role/my-example-lifecycle-role",
              "resourceType": "AMI_IMAGE",
              "policyDetails": [
                {
                  "action": {
                    "type": "DELETE"
                  },
                  "filter": {
                    "type": "AGE",
                    "value": 6,
                    "unit": "MONTHS"
                  },
                  "exclusionRules": {
                    "amis": {
                      "lastLaunched": {
                        "value": 30,
                        "unit": "DAYS"
                      },
                      "tagMap": {
                        "Retention": "keep"
                      }
                    }
                  }
                }
              ],
              "resourceSelection": {
                "recipes": [
                  {
                    "name": "my-example-recipe",
                    "semanticVersion": "1.0.0"
                  }
                ]
              },
              "clientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE43210"
            },
            "output": {
              "clientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE43210",
              "lifecyclePolicyArn": "arn:aws:imagebuilder:us-west-2:111122223333:lifecycle-policy/my-example-lifecycle-policy"
            }
          }
```

### `CreateWorkflow`

- Creates a new workflow or a new version of an existing workflow. If a workflow with the same name and semantic version already exists, and your request changes its configuration, Image Builder creates a new build version. If the configuration is identical to the latest build version, the request fails because that workflow configuration already exists.
- HTTP: `PUT /CreateWorkflow` (success 200)
- CLI: `aws imagebuilder create-workflow`
- boto3: `create_workflow` (client `imagebuilder`)
- IAM actions: `imagebuilder:CreateWorkflow`, `imagebuilder:TagResource`

Request (`CreateWorkflowRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | pattern `^[-_A-Za-z-0-9][-_A-Za-z0-9 ]{1,126}[-_A-Za-z-0-9]$` | The name of the workflow to create. Image Builder generates the workflow ARN from a normalized form of the name, so names that differ only in case, spaces, or underscores count as the same name. If a workflow with the same name and semantic version already exists in your account in the same Amazon Web Services Region, the request creates a new build version for it. If the content is also identical to the latest build version, the request fails because the workflow already exists. |
| `semanticVersion` | string | body | yes | pattern `^[0-9]+\.[0-9]+\.[0-9]+$` | The semantic version of this workflow resource. The semantic version syntax adheres to the following rules.<br>Note:<br>The semantic version has four nodes: \<major>.\<minor>.\<patch>/\<build>. You can assign values for the first three, and can filter on all of them.<br>Assignment: For the first three nodes, you can assign any positive integer value, including zero. The upper limit is 2^30-1, or 1073741823, for each node. Image Builder automatically assigns the build number to the fourth node.<br>Patterns: You can use any numeric pattern that adheres to the assignment requirements for the nodes that you can assign. For example, you might choose a software version pattern, such as 1.0.0, or a date, such as 2021.01.01. |
| `description` | string | body | no | length 1..1024 | Describes the workflow. |
| `changeDescription` | string | body | no | length 1..1024 | Describes what change has been made in this version of the workflow, or what makes this version different from other versions of the workflow. |
| `data` | string | body | no | length 1..16000; pattern `^[^\x00]+$` | The UTF-8 encoded YAML document content for the workflow, up to 16,000 characters. For larger documents, store the document in Amazon S3 and specify the `uri` property instead. You must specify exactly one of the `data` or `uri` properties. |
| `uri` | string | body | no |  | The `uri` of a YAML workflow document file stored in Amazon S3. This must be an S3 URL (`s3://bucket/key`), and you must have permission to access the S3 bucket it points to. A workflow document that you provide from Amazon S3 can be up to your service quota for workflow size.<br>Alternatively, you can specify the YAML document inline, using the workflow `data` property. You must specify exactly one of the `data` or `uri` properties. |
| `kmsKeyId` | string | body | no | length 1..1024 | The Amazon Resource Name (ARN) that uniquely identifies the KMS key used to encrypt this workflow resource. This can be either the Key ARN or the Alias ARN. For more information, see [Key identifiers (KeyId)](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#key-id-key-ARN) in the Key Management Service Developer Guide. If you don't specify a key, Image Builder encrypts the workflow document with a KMS key that Image Builder owns. |
| `tags` | map<string, string> | body | no | length 1..50 | Tags that apply to the workflow resource. |
| `clientToken` | string | body | yes | length 1..64 | A unique, case-sensitive identifier you provide to ensure that the operation runs no more than one time. If you retry a request with the same client token, Image Builder returns the original response without running the operation again. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html) in the Amazon EC2 API Reference. |
| `type` | [WorkflowType](shapes-2.md#workflowtype) | body | yes |  | The image creation stage that this workflow applies to. Image Builder validates the workflow document steps against the stage you specify. |
| `dryRun` | boolean | body | no | model default `false` | Validates the required permissions and request parameters without performing the operation. If validation succeeds, the operation returns a `DryRunOperationException` error response. |

Response (`CreateWorkflowResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `clientToken` | string | body | length 1..64 | The client token that uniquely identifies the request. |
| `workflowBuildVersionArn` | string | body | length 0..1024; pattern `^arn:aws(?:-[a-z]+)*:imagebuilder:[a-z]{2,}(?:-[a-z]+)+-[0-9]+:(?:[0-9]{12}\|aws(?:-[a-z-]+)?):workflow/(build\|test\|distribution)/[a-z0-9-_]+/[0-9]+\.[0-9]+\.[0-9]+/[0-9]+$` | The Amazon Resource Name (ARN) of the workflow resource that the request created. |
| `latestVersionReferences` | [LatestVersionReferences](shapes-1.md#latestversionreferences) | body |  | A set of wildcard version ARNs that always reference the latest version of the resource. ARNs are included for the latest version overall, and for the latest versions within the same major, minor, and patch levels. |

Errors: [`CallRateLimitExceededException`](shapes-1.md#callratelimitexceededexception), [`ClientException`](shapes-1.md#clientexception), [`DryRunOperationException`](shapes-1.md#dryrunoperationexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`IdempotentParameterMismatchException`](shapes-1.md#idempotentparametermismatchexception), [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`InvalidVersionNumberException`](shapes-1.md#invalidversionnumberexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ServiceException`](shapes-1.md#serviceexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `CreateWorkflow`, lines 3364-3385 of the model file, verbatim): Create a build workflow from an inline document

```json
          {
            "title": "Create a build workflow from an inline document",
            "documentation": "The following example creates a build workflow from a YAML workflow document provided inline in the request.",
            "input": {
              "name": "my-example-workflow",
              "semanticVersion": "1.0.0",
              "description": "Workflow to build an AMI",
              "type": "BUILD",
              "data": "name: my-example-workflow\ndescription: Workflow to build an AMI\nschemaVersion: 1.0\nsteps:\n  - name: LaunchBuildInstance\n    action: LaunchInstance\n    onFailure: Abort\n    inputs:\n      waitFor: ssmAgent\n  - name: ApplyBuildComponents\n    action: ExecuteComponents\n    onFailure: Abort\n    inputs:\n      instanceId.$: $.stepOutputs.LaunchBuildInstance.instanceId\n  - name: CreateOutputAMI\n    action: CreateImage\n    onFailure: Abort\n    inputs:\n      instanceId.$: $.stepOutputs.LaunchBuildInstance.instanceId\n  - name: TerminateBuildInstance\n    action: TerminateInstance\n    onFailure: Continue\n    inputs:\n      instanceId.$: $.stepOutputs.LaunchBuildInstance.instanceId\n",
              "clientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE54321"
            },
            "output": {
              "clientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE54321",
              "workflowBuildVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:workflow/build/my-example-workflow/1.0.0/1",
              "latestVersionReferences": {
                "latestVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:workflow/build/my-example-workflow/x.x.x",
                "latestMajorVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:workflow/build/my-example-workflow/1.x.x",
                "latestMinorVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:workflow/build/my-example-workflow/1.0.x",
                "latestPatchVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:workflow/build/my-example-workflow/1.0.0"
              }
            }
          }
```

### `DeleteComponent`

- Deletes a component build version. The request fails with `ResourceDependencyException` if an image recipe or container recipe references this component version. It also fails if the component build version is shared with other accounts.
- HTTP: `DELETE /DeleteComponent` (success 200)
- CLI: `aws imagebuilder delete-component`
- boto3: `delete_component` (client `imagebuilder`)
- IAM actions: `imagebuilder:DeleteComponent`

Request (`DeleteComponentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `componentBuildVersionArn` | string | query `componentBuildVersionArn` | yes | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws(?:-[a-z-]+)?\|third-party):component/[a-z0-9-_]+/[0-9]+\.[0-9]+\.[0-9]+/[0-9]+$` | The Amazon Resource Name (ARN) of the component build version to delete. |

Response (`DeleteComponentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `requestId` | string | body | length 1..1024 | The request ID that uniquely identifies this request. |
| `componentBuildVersionArn` | string | body | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws(?:-[a-z-]+)?\|third-party):component/[a-z0-9-_]+/[0-9]+\.[0-9]+\.[0-9]+/[0-9]+$` | The Amazon Resource Name (ARN) of the component build version that this request deleted. |

Errors: [`CallRateLimitExceededException`](shapes-1.md#callratelimitexceededexception), [`ClientException`](shapes-1.md#clientexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceDependencyException`](shapes-1.md#resourcedependencyexception), [`ServiceException`](shapes-1.md#serviceexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `DeleteComponent`, lines 3648-3658 of the model file, verbatim): Delete a component build version

```json
          {
            "title": "Delete a component build version",
            "documentation": "The following example deletes the specified component build version.",
            "input": {
              "componentBuildVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:component/my-example-component/1.0.0/1"
            },
            "output": {
              "requestId": "c75a1764-2ca3-4cb4-9ce9-6d49f87942b0",
              "componentBuildVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:component/my-example-component/1.0.0/1"
            }
          }
```

### `DeleteContainerRecipe`

- Deletes a container recipe. The request fails with `ResourceDependencyException` if the recipe is shared with other accounts, or if an image pipeline references it.
- HTTP: `DELETE /DeleteContainerRecipe` (success 200)
- CLI: `aws imagebuilder delete-container-recipe`
- boto3: `delete_container_recipe` (client `imagebuilder`)
- IAM actions: `imagebuilder:DeleteContainerRecipe`

Request (`DeleteContainerRecipeRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `containerRecipeArn` | string | query `containerRecipeArn` | yes | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws):container-recipe/[a-z0-9-_]+/(?:[0-9]+\|x)\.(?:[0-9]+\|x)\.(?:[0-9]+\|x)$` | The Amazon Resource Name (ARN) of the container recipe to delete. |

Response (`DeleteContainerRecipeResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `requestId` | string | body | length 1..1024 | The request ID that uniquely identifies this request. |
| `containerRecipeArn` | string | body | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws):container-recipe/[a-z0-9-_]+/(?:[0-9]+\|x)\.(?:[0-9]+\|x)\.(?:[0-9]+\|x)$` | The Amazon Resource Name (ARN) of the container recipe that was deleted. |

Errors: [`CallRateLimitExceededException`](shapes-1.md#callratelimitexceededexception), [`ClientException`](shapes-1.md#clientexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceDependencyException`](shapes-1.md#resourcedependencyexception), [`ServiceException`](shapes-1.md#serviceexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `DeleteContainerRecipe`, lines 3737-3747 of the model file, verbatim): Delete a container recipe

```json
          {
            "title": "Delete a container recipe",
            "documentation": "The following example deletes the specified container recipe.",
            "input": {
              "containerRecipeArn": "arn:aws:imagebuilder:us-west-2:111122223333:container-recipe/my-example-container-recipe/1.0.0"
            },
            "output": {
              "requestId": "988e934a-b785-4705-aff1-4d9840a165aa",
              "containerRecipeArn": "arn:aws:imagebuilder:us-west-2:111122223333:container-recipe/my-example-container-recipe/1.0.0"
            }
          }
```

### `DeleteDistributionConfiguration`

- Deletes a distribution configuration. You can't delete a configuration that an image pipeline still references. The request fails with `ResourceDependencyException`. Update or delete the referencing pipelines first.
- HTTP: `DELETE /DeleteDistributionConfiguration` (success 200)
- CLI: `aws imagebuilder delete-distribution-configuration`
- boto3: `delete_distribution_configuration` (client `imagebuilder`)
- IAM actions: `imagebuilder:DeleteDistributionConfiguration`

Request (`DeleteDistributionConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `distributionConfigurationArn` | string | query `distributionConfigurationArn` | yes | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws):distribution-configuration/[a-z0-9-_]+$` | The Amazon Resource Name (ARN) of the distribution configuration to delete. |

Response (`DeleteDistributionConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `requestId` | string | body | length 1..1024 | The request ID that uniquely identifies this request. |
| `distributionConfigurationArn` | string | body | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws):distribution-configuration/[a-z0-9-_]+$` | The Amazon Resource Name (ARN) of the distribution configuration that was deleted. |

Errors: [`CallRateLimitExceededException`](shapes-1.md#callratelimitexceededexception), [`ClientException`](shapes-1.md#clientexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceDependencyException`](shapes-1.md#resourcedependencyexception), [`ServiceException`](shapes-1.md#serviceexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `DeleteDistributionConfiguration`, lines 3826-3836 of the model file, verbatim): Delete a distribution configuration

```json
          {
            "title": "Delete a distribution configuration",
            "documentation": "The following example deletes the specified distribution configuration.",
            "input": {
              "distributionConfigurationArn": "arn:aws:imagebuilder:us-west-2:111122223333:distribution-configuration/my-example-distribution-configuration"
            },
            "output": {
              "requestId": "2b752b77-2038-40f4-996a-0a6da1be5e92",
              "distributionConfigurationArn": "arn:aws:imagebuilder:us-west-2:111122223333:distribution-configuration/my-example-distribution-configuration"
            }
          }
```

### `DeleteImage`

- Deletes an Image Builder image resource. This does not delete any EC2 AMIs or ECR container images that are created during the image build process. You must clean those up separately, using the appropriate Amazon EC2 or Amazon ECR console actions, or API or CLI commands.<br>The request fails with `ResourceDependencyException` if the image is shared with other accounts, or if other resources depend on it. It also fails while the image build is still running. Cancel an in-progress build with CancelImageCreation before you delete the image.<br>- To deregister an EC2 Linux AMI, see [Deregister your Linux AMI](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/deregister-ami.html) in the Amazon EC2 User Guide .<br>- To deregister an EC2 Windows AMI, see [Deregister your Windows AMI](https://docs.aws.amazon.com/AWSEC2/latest/WindowsGuide/deregister-ami.html) in the Amazon EC2 Windows Guide .<br>- To delete a container image from Amazon ECR, see [Deleting an image](https://docs.aws.amazon.com/AmazonECR/latest/userguide/delete_image.html) in the Amazon ECR User Guide.
- HTTP: `DELETE /DeleteImage` (success 200)
- CLI: `aws imagebuilder delete-image`
- boto3: `delete_image` (client `imagebuilder`)
- IAM actions: `imagebuilder:DeleteImage`

Request (`DeleteImageRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `imageBuildVersionArn` | string | query `imageBuildVersionArn` | yes | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws(?:-[a-z-]+)?):image/[a-z0-9-_]+/[0-9]+\.[0-9]+\.[0-9]+/[0-9]+$` | The Amazon Resource Name (ARN) of the Image Builder image resource to delete. |

Response (`DeleteImageResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `requestId` | string | body | length 1..1024 | The request ID that uniquely identifies this request. |
| `imageBuildVersionArn` | string | body | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws(?:-[a-z-]+)?):image/[a-z0-9-_]+/[0-9]+\.[0-9]+\.[0-9]+/[0-9]+$` | The Amazon Resource Name (ARN) of the Image Builder image resource that this request deleted. |

Errors: [`CallRateLimitExceededException`](shapes-1.md#callratelimitexceededexception), [`ClientException`](shapes-1.md#clientexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceDependencyException`](shapes-1.md#resourcedependencyexception), [`ServiceException`](shapes-1.md#serviceexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `DeleteImage`, lines 3915-3925 of the model file, verbatim): Delete an image build version

```json
          {
            "title": "Delete an image build version",
            "documentation": "The following example deletes the Image Builder image record for the specified build version - EC2 AMIs or ECR container images that the build created aren't removed.",
            "input": {
              "imageBuildVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-recipe/1.0.0/1"
            },
            "output": {
              "requestId": "fd45526c-ec37-4345-8843-329e4268e00e",
              "imageBuildVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-recipe/1.0.0/1"
            }
          }
```

### `DeleteImagePipeline`

- Deletes an image pipeline. Images that the pipeline created aren't deleted - remove those separately with DeleteImage. You can delete a pipeline while a build that it started is still running. The build continues independently.
- HTTP: `DELETE /DeleteImagePipeline` (success 200)
- CLI: `aws imagebuilder delete-image-pipeline`
- boto3: `delete_image_pipeline` (client `imagebuilder`)
- IAM actions: `imagebuilder:DeleteImagePipeline`

Request (`DeleteImagePipelineRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `imagePipelineArn` | string | query `imagePipelineArn` | yes | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws):image-pipeline/[a-z0-9-_]+$` | The Amazon Resource Name (ARN) of the image pipeline to delete. |

Response (`DeleteImagePipelineResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `requestId` | string | body | length 1..1024 | The request ID that uniquely identifies this request. |
| `imagePipelineArn` | string | body | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws):image-pipeline/[a-z0-9-_]+$` | The Amazon Resource Name (ARN) of the image pipeline that was deleted. |

Errors: [`CallRateLimitExceededException`](shapes-1.md#callratelimitexceededexception), [`ClientException`](shapes-1.md#clientexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceDependencyException`](shapes-1.md#resourcedependencyexception), [`ServiceException`](shapes-1.md#serviceexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `DeleteImagePipeline`, lines 3968-3978 of the model file, verbatim): Delete an image pipeline

```json
          {
            "title": "Delete an image pipeline",
            "documentation": "The following example deletes an image pipeline.",
            "input": {
              "imagePipelineArn": "arn:aws:imagebuilder:us-west-2:111122223333:image-pipeline/my-example-pipeline"
            },
            "output": {
              "requestId": "0536e4e9-5331-493a-921e-e8f86d367043",
              "imagePipelineArn": "arn:aws:imagebuilder:us-west-2:111122223333:image-pipeline/my-example-pipeline"
            }
          }
```

### `DeleteImageRecipe`

- Deletes an image recipe.
- HTTP: `DELETE /DeleteImageRecipe` (success 200)
- CLI: `aws imagebuilder delete-image-recipe`
- boto3: `delete_image_recipe` (client `imagebuilder`)
- IAM actions: `imagebuilder:DeleteImageRecipe`

Request (`DeleteImageRecipeRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `imageRecipeArn` | string | query `imageRecipeArn` | yes | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws):image-recipe/[a-z0-9-_]+/(?:[0-9]+\|x)\.(?:[0-9]+\|x)\.(?:[0-9]+\|x)$` | The Amazon Resource Name (ARN) of the image recipe to delete. |

Response (`DeleteImageRecipeResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `requestId` | string | body | length 1..1024 | The request ID that uniquely identifies this request. |
| `imageRecipeArn` | string | body | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws):image-recipe/[a-z0-9-_]+/(?:[0-9]+\|x)\.(?:[0-9]+\|x)\.(?:[0-9]+\|x)$` | The Amazon Resource Name (ARN) of the image recipe that was deleted. |

Errors: [`CallRateLimitExceededException`](shapes-1.md#callratelimitexceededexception), [`ClientException`](shapes-1.md#clientexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceDependencyException`](shapes-1.md#resourcedependencyexception), [`ServiceException`](shapes-1.md#serviceexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `DeleteImageRecipe`, lines 4057-4067 of the model file, verbatim): Delete an image recipe

```json
          {
            "title": "Delete an image recipe",
            "documentation": "The following example deletes the specified image recipe version.",
            "input": {
              "imageRecipeArn": "arn:aws:imagebuilder:us-west-2:111122223333:image-recipe/my-example-recipe/1.0.0"
            },
            "output": {
              "requestId": "a27ae6de-0adc-4cbb-9705-a4b8751857b8",
              "imageRecipeArn": "arn:aws:imagebuilder:us-west-2:111122223333:image-recipe/my-example-recipe/1.0.0"
            }
          }
```

### `DeleteInfrastructureConfiguration`

- Deletes an infrastructure configuration. You can't delete a configuration that an image pipeline still references. The request fails with `ResourceDependencyException`. Update or delete the referencing pipelines first.
- HTTP: `DELETE /DeleteInfrastructureConfiguration` (success 200)
- CLI: `aws imagebuilder delete-infrastructure-configuration`
- boto3: `delete_infrastructure_configuration` (client `imagebuilder`)
- IAM actions: `imagebuilder:DeleteInfrastructureConfiguration`

Request (`DeleteInfrastructureConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `infrastructureConfigurationArn` | string | query `infrastructureConfigurationArn` | yes | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws):infrastructure-configuration/[a-z0-9-_]+$` | The Amazon Resource Name (ARN) of the infrastructure configuration to delete. |

Response (`DeleteInfrastructureConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `requestId` | string | body | length 1..1024 | The request ID that uniquely identifies this request. |
| `infrastructureConfigurationArn` | string | body | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws):infrastructure-configuration/[a-z0-9-_]+$` | The Amazon Resource Name (ARN) of the infrastructure configuration that was deleted. |

Errors: [`CallRateLimitExceededException`](shapes-1.md#callratelimitexceededexception), [`ClientException`](shapes-1.md#clientexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceDependencyException`](shapes-1.md#resourcedependencyexception), [`ServiceException`](shapes-1.md#serviceexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `DeleteInfrastructureConfiguration`, lines 4182-4192 of the model file, verbatim): Delete an infrastructure configuration

```json
          {
            "title": "Delete an infrastructure configuration",
            "documentation": "The following example deletes the infrastructure configuration with the specified ARN.",
            "input": {
              "infrastructureConfigurationArn": "arn:aws:imagebuilder:us-west-2:111122223333:infrastructure-configuration/my-example-infrastructure"
            },
            "output": {
              "requestId": "fbae57f4-59fc-48ab-a25e-c67b0d9b454c",
              "infrastructureConfigurationArn": "arn:aws:imagebuilder:us-west-2:111122223333:infrastructure-configuration/my-example-infrastructure"
            }
          }
```

### `DeleteLifecyclePolicy`

- Deletes the specified lifecycle policy resource. Deleting the policy removes its schedule, so no further lifecycle runs occur for that policy. If a lifecycle execution is in progress for the policy, Image Builder cancels it. Deletion doesn't revert actions that the policy already applied to your resources.
- HTTP: `DELETE /DeleteLifecyclePolicy` (success 200)
- CLI: `aws imagebuilder delete-lifecycle-policy`
- boto3: `delete_lifecycle_policy` (client `imagebuilder`)
- IAM actions: `imagebuilder:DeleteLifecyclePolicy`

Request (`DeleteLifecyclePolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `lifecyclePolicyArn` | string | query `lifecyclePolicyArn` | yes | length 0..1024; pattern `^arn:aws(?:-[a-z]+)*:imagebuilder:[a-z]{2,}(?:-[a-z]+)+-[0-9]+:(?:[0-9]{12}\|aws):lifecycle-policy/[a-z0-9-_]+$` | The Amazon Resource Name (ARN) of the lifecycle policy resource to delete. |

Response (`DeleteLifecyclePolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `lifecyclePolicyArn` | string | body | length 0..1024; pattern `^arn:aws(?:-[a-z]+)*:imagebuilder:[a-z]{2,}(?:-[a-z]+)+-[0-9]+:(?:[0-9]{12}\|aws):lifecycle-policy/[a-z0-9-_]+$` | The Amazon Resource Name (ARN) of the lifecycle policy that was deleted. |

Errors: [`CallRateLimitExceededException`](shapes-1.md#callratelimitexceededexception), [`ClientException`](shapes-1.md#clientexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceDependencyException`](shapes-1.md#resourcedependencyexception), [`ServiceException`](shapes-1.md#serviceexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `DeleteLifecyclePolicy`, lines 4271-4280 of the model file, verbatim): Delete a lifecycle policy

```json
          {
            "title": "Delete a lifecycle policy",
            "documentation": "The following example deletes the specified lifecycle policy.",
            "input": {
              "lifecyclePolicyArn": "arn:aws:imagebuilder:us-west-2:111122223333:lifecycle-policy/my-example-lifecycle-policy"
            },
            "output": {
              "lifecyclePolicyArn": "arn:aws:imagebuilder:us-west-2:111122223333:lifecycle-policy/my-example-lifecycle-policy"
            }
          }
```

### `DeleteWorkflow`

- Deletes a specific workflow resource. You can't delete a workflow build version while an image pipeline references it. The request fails with `ResourceDependencyException`.
- HTTP: `DELETE /DeleteWorkflow` (success 200)
- CLI: `aws imagebuilder delete-workflow`
- boto3: `delete_workflow` (client `imagebuilder`)
- IAM actions: `imagebuilder:DeleteWorkflow`

Request (`DeleteWorkflowRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `workflowBuildVersionArn` | string | query `workflowBuildVersionArn` | yes | length 0..1024; pattern `^arn:aws(?:-[a-z]+)*:imagebuilder:[a-z]{2,}(?:-[a-z]+)+-[0-9]+:(?:[0-9]{12}\|aws(?:-[a-z-]+)?):workflow/(build\|test\|distribution)/[a-z0-9-_]+/[0-9]+\.[0-9]+\.[0-9]+/[0-9]+$` | The Amazon Resource Name (ARN) of the workflow resource to delete. |

Response (`DeleteWorkflowResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `workflowBuildVersionArn` | string | body | length 0..1024; pattern `^arn:aws(?:-[a-z]+)*:imagebuilder:[a-z]{2,}(?:-[a-z]+)+-[0-9]+:(?:[0-9]{12}\|aws(?:-[a-z-]+)?):workflow/(build\|test\|distribution)/[a-z0-9-_]+/[0-9]+\.[0-9]+\.[0-9]+/[0-9]+$` | The Amazon Resource Name (ARN) of the workflow resource that this request deleted. |

Errors: [`CallRateLimitExceededException`](shapes-1.md#callratelimitexceededexception), [`ClientException`](shapes-1.md#clientexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceDependencyException`](shapes-1.md#resourcedependencyexception), [`ServiceException`](shapes-1.md#serviceexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `DeleteWorkflow`, lines 4353-4362 of the model file, verbatim): Delete a workflow build version

```json
          {
            "title": "Delete a workflow build version",
            "documentation": "The following example deletes the workflow build version that the ARN specifies.",
            "input": {
              "workflowBuildVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:workflow/build/my-example-workflow/1.0.0/1"
            },
            "output": {
              "workflowBuildVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:workflow/build/my-example-workflow/1.0.0/1"
            }
          }
```

### `DistributeImage`

- Distributes an existing AMI to target Regions and accounts without running the full image build process. This operation only runs the distribution phase on an image that has already been built.
- HTTP: `PUT /DistributeImage` (success 200)
- CLI: `aws imagebuilder distribute-image`
- boto3: `distribute_image` (client `imagebuilder`)
- IAM actions: `imagebuilder:DistributeImage`, `imagebuilder:GetDistributionConfiguration`, `imagebuilder:GetImage`, `imagebuilder:TagResource`, `iam:PassRole`

Request (`DistributeImageRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `sourceImage` | string | body | yes | length 1..1024 | The source image to distribute. You can specify the source in any of the following formats:<br>- An AMI ID.<br>- An Amazon Web Services Systems Manager Parameter Store reference, prefixed by `ssm:`, followed by the parameter name or ARN.<br>- An Image Builder image Amazon Resource Name (ARN). An image version ARN resolves to the latest available build version.<br>Whichever format you use, the source must resolve to an AMI in the current Amazon Web Services Region. |
| `distributionConfigurationArn` | string | body | yes | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws):distribution-configuration/[a-z0-9-_]+$` | The Amazon Resource Name (ARN) of the distribution configuration. The configuration defines target Regions, accounts, and AMI settings. The distribution configuration must be in the same Region as this operation. |
| `executionRole` | string | body | yes | length 1..2048; pattern `^(?:arn:aws(?:-[a-z]+)*:iam::[0-9]{12}:role/)?[a-zA-Z_0-9+=,.@\-_/]+$` | The name or Amazon Resource Name (ARN) of the IAM role that Image Builder assumes to distribute the image. |
| `tags` | map<string, string> | body | no | length 1..50 | The tags to apply to the new Image Builder image resource that this operation creates. To tag the output AMIs, use `amiTags` in the distribution configuration. |
| `clientToken` | string | body | yes | length 1..64 | A unique, case-sensitive identifier you provide to ensure that the operation runs no more than one time. If you retry a request with the same client token, Image Builder returns the original response without running the operation again. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html) in the Amazon EC2 API Reference. |
| `loggingConfiguration` | [ImageLoggingConfiguration](shapes-1.md#imageloggingconfiguration) | body | no |  | The logging configuration for the distribution. |

Response (`DistributeImageResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `clientToken` | string | body | length 1..64 | The client token that uniquely identifies the request. |
| `imageBuildVersionArn` | string | body | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws(?:-[a-z-]+)?):image/[a-z0-9-_]+/[0-9]+\.[0-9]+\.[0-9]+/[0-9]+$` | The Amazon Resource Name (ARN) of the new Image Builder image resource that this operation creates to track the distribution. Use this ARN with GetImage to monitor distribution progress. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`CallRateLimitExceededException`](shapes-1.md#callratelimitexceededexception), [`ClientException`](shapes-1.md#clientexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`IdempotentParameterMismatchException`](shapes-1.md#idempotentparametermismatchexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceException`](shapes-1.md#serviceexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `DistributeImage`, lines 4473-4486 of the model file, verbatim): Distribute an existing AMI

```json
          {
            "title": "Distribute an existing AMI",
            "documentation": "The following example distributes an AMI that you own to the targets defined in the specified distribution configuration. It returns the ARN of a new Image Builder image resource that you can use with GetImage to monitor distribution progress.",
            "input": {
              "sourceImage": "ami-1234567890abcdef0",
              "distributionConfigurationArn": "arn:aws:imagebuilder:us-west-2:111122223333:distribution-configuration/my-example-distribution-configuration",
              "executionRole": "arn:aws:iam::111122223333:role/aws-service-role/imagebuilder.amazonaws.com/AWSServiceRoleForImageBuilder",
              "clientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE86420"
            },
            "output": {
              "clientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE86420",
              "imageBuildVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-source-ami/1.0.0/1"
            }
          }
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/imagebuilder/service/2019-12-02/imagebuilder-2019-12-02.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Mentions deprecation: input members of the operation `CreateImageRecipe`: the model description of `components` says "The components included in the image recipe. Components are optional. A recipe with no components bakes the base image without additional customization. You can specify each component only one time in a recipe. Components with a status of DEPRECATED or DISABLED can't be added to new recipes." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_imagebuilder.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/imagebuilder/2019-12-02/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/imagebuilder/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
