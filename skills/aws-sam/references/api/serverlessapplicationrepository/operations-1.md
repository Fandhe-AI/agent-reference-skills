---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/serverlessapplicationrepository/service/2017-09-08/serverlessapplicationrepository-2017-09-08.json
---

# AWSServerlessApplicationRepository operations (serverlessapplicationrepository)

## Signature / Usage

Operations of `serverlessapplicationrepository` (sdkId `ServerlessApplicationRepository`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CreateApplication`, built from the `smithy.api#http` trait; no values or body.

```http
POST /applications HTTP/1.1
```

## Options / Props

### `CreateApplication`

- Creates an application, optionally including an AWS SAM file to create the first application version in the same call.
- HTTP: `POST /applications` (success 201)
- CLI: `aws serverlessrepo create-application`
- boto3: `create_application` (client `serverlessrepo`)
- IAM actions: `serverlessrepo:CreateApplication`

Request (`CreateApplicationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Author` | string | body | yes |  | The name of the author publishing the app.<br>Minimum length=1. Maximum length=127.<br>Pattern "^[a-z0-9]\(([a-z0-9]\|-(?!-))\*[a-z0-9])?$"; |
| `Description` | string | body | yes |  | The description of the application.<br>Minimum length=1. Maximum length=256 |
| `HomePageUrl` | string | body | no |  | A URL with more information about the application, for example the location of your GitHub repository for the application. |
| `Labels` | list<string> | body | no |  | Labels to improve discovery of apps in search results.<br>Minimum length=1. Maximum length=127. Maximum number of labels: 10<br>Pattern: "^[a-zA-Z0-9+\\-\_:\\/@]+$"; |
| `LicenseBody` | string | body | no |  | A local text file that contains the license of the app that matches the spdxLicenseID value of your application. The file has the format file://\<path>/\<filename>.<br>Maximum size 5 MB<br>You can specify only one of licenseBody and licenseUrl; otherwise, an error results. |
| `LicenseUrl` | string | body | no |  | A link to the S3 object that contains the license of the app that matches the spdxLicenseID value of your application.<br>Maximum size 5 MB<br>You can specify only one of licenseBody and licenseUrl; otherwise, an error results. |
| `Name` | string | body | yes |  | The name of the application that you want to publish.<br>Minimum length=1. Maximum length=140<br>Pattern: "[a-zA-Z0-9\\-]+"; |
| `ReadmeBody` | string | body | no |  | A local text readme file in Markdown language that contains a more detailed description of the application and how it works. The file has the format file://\<path>/\<filename>.<br>Maximum size 5 MB<br>You can specify only one of readmeBody and readmeUrl; otherwise, an error results. |
| `ReadmeUrl` | string | body | no |  | A link to the S3 object in Markdown language that contains a more detailed description of the application and how it works.<br>Maximum size 5 MB<br>You can specify only one of readmeBody and readmeUrl; otherwise, an error results. |
| `SemanticVersion` | string | body | no |  | The semantic version of the application:<br>[https://semver.org/](https://semver.org/) |
| `SourceCodeArchiveUrl` | string | body | no |  | A link to the S3 object that contains the ZIP archive of the source code for this version of your application.<br>Maximum size 50 MB |
| `SourceCodeUrl` | string | body | no |  | A link to a public repository for the source code of your application, for example the URL of a specific GitHub commit. |
| `SpdxLicenseId` | string | body | no |  | A valid identifier from [https://spdx.org/licenses/](https://spdx.org/licenses/). |
| `TemplateBody` | string | body | no |  | The local raw packaged AWS SAM template file of your application. The file has the format file://\<path>/\<filename>.<br>You can specify only one of templateBody and templateUrl; otherwise an error results. |
| `TemplateUrl` | string | body | no |  | A link to the S3 object containing the packaged AWS SAM template of your application.<br>You can specify only one of templateBody and templateUrl; otherwise an error results. |

Response (`CreateApplicationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ApplicationId` | string | body |  | The application Amazon Resource Name (ARN). |
| `Author` | string | body |  | The name of the author publishing the app.<br>Minimum length=1. Maximum length=127.<br>Pattern "^[a-z0-9]\(([a-z0-9]\|-(?!-))\*[a-z0-9])?$"; |
| `CreationTime` | string | body |  | The date and time this resource was created. |
| `Description` | string | body |  | The description of the application.<br>Minimum length=1. Maximum length=256 |
| `HomePageUrl` | string | body |  | A URL with more information about the application, for example the location of your GitHub repository for the application. |
| `IsVerifiedAuthor` | boolean | body |  | Whether the author of this application has been verified. This means means that AWS has made a good faith review, as a reasonable and prudent service provider, of the information provided by the requester and has confirmed that the requester's identity is as claimed. |
| `Labels` | list<string> | body |  | Labels to improve discovery of apps in search results.<br>Minimum length=1. Maximum length=127. Maximum number of labels: 10<br>Pattern: "^[a-zA-Z0-9+\\-\_:\\/@]+$"; |
| `LicenseUrl` | string | body |  | A link to a license file of the app that matches the spdxLicenseID value of your application.<br>Maximum size 5 MB |
| `Name` | string | body |  | The name of the application.<br>Minimum length=1. Maximum length=140<br>Pattern: "[a-zA-Z0-9\\-]+"; |
| `ReadmeUrl` | string | body |  | A link to the readme file in Markdown language that contains a more detailed description of the application and how it works.<br>Maximum size 5 MB |
| `SpdxLicenseId` | string | body |  | A valid identifier from https://spdx.org/licenses/. |
| `VerifiedAuthorUrl` | string | body |  | The URL to the public profile of a verified author. This URL is submitted by the author. |
| `Version` | [Version](shapes-1.md#version) | body |  | Version information about the application. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `CreateApplicationVersion`

- Creates an application version.
- HTTP: `PUT /applications/{ApplicationId}/versions/{SemanticVersion}` (success 201)
- CLI: `aws serverlessrepo create-application-version`
- boto3: `create_application_version` (client `serverlessrepo`)
- IAM actions: `serverlessrepo:CreateApplicationVersion`

Request (`CreateApplicationVersionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApplicationId` | string | uri | yes |  | The Amazon Resource Name (ARN) of the application. |
| `SemanticVersion` | string | uri | yes |  | The semantic version of the new version. |
| `SourceCodeArchiveUrl` | string | body | no |  | A link to the S3 object that contains the ZIP archive of the source code for this version of your application.<br>Maximum size 50 MB |
| `SourceCodeUrl` | string | body | no |  | A link to a public repository for the source code of your application, for example the URL of a specific GitHub commit. |
| `TemplateBody` | string | body | no |  | The raw packaged AWS SAM template of your application. |
| `TemplateUrl` | string | body | no |  | A link to the packaged AWS SAM template of your application. |

Response (`CreateApplicationVersionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ApplicationId` | string | body |  | The application Amazon Resource Name (ARN). |
| `CreationTime` | string | body |  | The date and time this resource was created. |
| `ParameterDefinitions` | list<[ParameterDefinition](shapes-1.md#parameterdefinition)> | body |  | An array of parameter types supported by the application. |
| `RequiredCapabilities` | list<[Capability](shapes-1.md#capability)> | body |  | A list of values that you must specify before you can deploy certain applications. Some applications might include resources that can affect permissions in your AWS account, for example, by creating new AWS Identity and Access Management (IAM) users. For those applications, you must explicitly acknowledge their capabilities by specifying this parameter.<br>The only valid values are CAPABILITY_IAM, CAPABILITY_NAMED_IAM, CAPABILITY_RESOURCE_POLICY, and CAPABILITY_AUTO_EXPAND.<br>The following resources require you to specify CAPABILITY_IAM or CAPABILITY_NAMED_IAM: [AWS::IAM::Group](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-iam-group.html), [AWS::IAM::InstanceProfile](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-iam-instanceprofile.html), [AWS::IAM::Policy](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-iam-policy.html), and [AWS::IAM::Role](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-iam-role.html). If the application contains IAM resources, you can specify either CAPABILITY_IAM or CAPABILITY_NAMED_IAM. If the application contains IAM resources with custom names, you must specify CAPABILITY_NAMED_IAM.<br>The following resources require you to specify CAPABILITY_RESOURCE_POLICY: [AWS::Lambda::Permission](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-lambda-permission.html), [AWS::IAM:Policy](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-iam-policy.html), [AWS::ApplicationAutoScaling::ScalingPolicy](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-applicationautoscaling-scalingpolicy.html), [AWS::S3::BucketPolicy](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3-policy.html), [AWS::SQS::QueuePolicy](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-sqs-policy.html), and [AWS::SNS::TopicPolicy](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-sns-policy.html).<br>Applications that contain one or more nested applications require you to specify CAPABILITY_AUTO_EXPAND.<br>If your application template contains any of the above resources, we recommend that you review all permissions associated with the application before deploying. If you don't specify this parameter for an application that requires capabilities, the call will fail. |
| `ResourcesSupported` | boolean | body |  | Whether all of the AWS resources contained in this application are supported in the region in which it is being retrieved. |
| `SemanticVersion` | string | body |  | The semantic version of the application:<br>[https://semver.org/](https://semver.org/) |
| `SourceCodeArchiveUrl` | string | body |  | A link to the S3 object that contains the ZIP archive of the source code for this version of your application.<br>Maximum size 50 MB |
| `SourceCodeUrl` | string | body |  | A link to a public repository for the source code of your application, for example the URL of a specific GitHub commit. |
| `TemplateUrl` | string | body |  | A link to the packaged AWS SAM template of your application. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `CreateCloudFormationChangeSet`

- Creates an AWS CloudFormation change set for the given application.
- HTTP: `POST /applications/{ApplicationId}/changesets` (success 201)
- CLI: `aws serverlessrepo create-cloud-formation-change-set`
- boto3: `create_cloud_formation_change_set` (client `serverlessrepo`)
- IAM actions: `serverlessrepo:CreateCloudFormationChangeSet`

Request (`CreateCloudFormationChangeSetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApplicationId` | string | uri | yes |  | The Amazon Resource Name (ARN) of the application. |
| `Capabilities` | list<string> | body | no |  | A list of values that you must specify before you can deploy certain applications. Some applications might include resources that can affect permissions in your AWS account, for example, by creating new AWS Identity and Access Management (IAM) users. For those applications, you must explicitly acknowledge their capabilities by specifying this parameter.<br>The only valid values are CAPABILITY_IAM, CAPABILITY_NAMED_IAM, CAPABILITY_RESOURCE_POLICY, and CAPABILITY_AUTO_EXPAND.<br>The following resources require you to specify CAPABILITY_IAM or CAPABILITY_NAMED_IAM: [AWS::IAM::Group](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-iam-group.html), [AWS::IAM::InstanceProfile](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-iam-instanceprofile.html), [AWS::IAM::Policy](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-iam-policy.html), and [AWS::IAM::Role](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-iam-role.html). If the application contains IAM resources, you can specify either CAPABILITY_IAM or CAPABILITY_NAMED_IAM. If the application contains IAM resources with custom names, you must specify CAPABILITY_NAMED_IAM.<br>The following resources require you to specify CAPABILITY_RESOURCE_POLICY: [AWS::Lambda::Permission](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-lambda-permission.html), [AWS::IAM:Policy](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-iam-policy.html), [AWS::ApplicationAutoScaling::ScalingPolicy](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-applicationautoscaling-scalingpolicy.html), [AWS::S3::BucketPolicy](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3-policy.html), [AWS::SQS::QueuePolicy](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-sqs-policy.html), and [AWS::SNS:TopicPolicy](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-sns-policy.html).<br>Applications that contain one or more nested applications require you to specify CAPABILITY_AUTO_EXPAND.<br>If your application template contains any of the above resources, we recommend that you review all permissions associated with the application before deploying. If you don't specify this parameter for an application that requires capabilities, the call will fail. |
| `ChangeSetName` | string | body | no |  | This property corresponds to the parameter of the same name for the AWS CloudFormation [CreateChangeSet](https://docs.aws.amazon.com/goto/WebAPI/cloudformation-2010-05-15/CreateChangeSet) API. |
| `ClientToken` | string | body | no |  | This property corresponds to the parameter of the same name for the AWS CloudFormation [CreateChangeSet](https://docs.aws.amazon.com/goto/WebAPI/cloudformation-2010-05-15/CreateChangeSet) API. |
| `Description` | string | body | no |  | This property corresponds to the parameter of the same name for the AWS CloudFormation [CreateChangeSet](https://docs.aws.amazon.com/goto/WebAPI/cloudformation-2010-05-15/CreateChangeSet) API. |
| `NotificationArns` | list<string> | body | no |  | This property corresponds to the parameter of the same name for the AWS CloudFormation [CreateChangeSet](https://docs.aws.amazon.com/goto/WebAPI/cloudformation-2010-05-15/CreateChangeSet) API. |
| `ParameterOverrides` | list<[ParameterValue](shapes-1.md#parametervalue)> | body | no |  | A list of parameter values for the parameters of the application. |
| `ResourceTypes` | list<string> | body | no |  | This property corresponds to the parameter of the same name for the AWS CloudFormation [CreateChangeSet](https://docs.aws.amazon.com/goto/WebAPI/cloudformation-2010-05-15/CreateChangeSet) API. |
| `RollbackConfiguration` | [RollbackConfiguration](shapes-1.md#rollbackconfiguration) | body | no |  | This property corresponds to the parameter of the same name for the AWS CloudFormation [CreateChangeSet](https://docs.aws.amazon.com/goto/WebAPI/cloudformation-2010-05-15/CreateChangeSet) API. |
| `SemanticVersion` | string | body | no |  | The semantic version of the application:<br>[https://semver.org/](https://semver.org/) |
| `StackName` | string | body | yes |  | This property corresponds to the parameter of the same name for the AWS CloudFormation [CreateChangeSet](https://docs.aws.amazon.com/goto/WebAPI/cloudformation-2010-05-15/CreateChangeSet) API. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | body | no |  | This property corresponds to the parameter of the same name for the AWS CloudFormation [CreateChangeSet](https://docs.aws.amazon.com/goto/WebAPI/cloudformation-2010-05-15/CreateChangeSet) API. |
| `TemplateId` | string | body | no |  | The UUID returned by CreateCloudFormationTemplate.<br>Pattern: [0-9a-fA-F]{8}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{12} |

Response (`CreateCloudFormationChangeSetResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ApplicationId` | string | body |  | The application Amazon Resource Name (ARN). |
| `ChangeSetId` | string | body |  | The Amazon Resource Name (ARN) of the change set.<br>Length constraints: Minimum length of 1.<br>Pattern: ARN:[-a-zA-Z0-9:/]\* |
| `SemanticVersion` | string | body |  | The semantic version of the application:<br>[https://semver.org/](https://semver.org/) |
| `StackId` | string | body |  | The unique ID of the stack. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `CreateCloudFormationTemplate`

- Creates an AWS CloudFormation template.
- HTTP: `POST /applications/{ApplicationId}/templates` (success 201)
- CLI: `aws serverlessrepo create-cloud-formation-template`
- boto3: `create_cloud_formation_template` (client `serverlessrepo`)
- IAM actions: `serverlessrepo:CreateCloudFormationTemplate`

Request (`CreateCloudFormationTemplateRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApplicationId` | string | uri | yes |  | The Amazon Resource Name (ARN) of the application. |
| `SemanticVersion` | string | body | no |  | The semantic version of the application:<br>[https://semver.org/](https://semver.org/) |

Response (`CreateCloudFormationTemplateResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ApplicationId` | string | body |  | The application Amazon Resource Name (ARN). |
| `CreationTime` | string | body |  | The date and time this resource was created. |
| `ExpirationTime` | string | body |  | The date and time this template expires. Templates expire 1 hour after creation. |
| `SemanticVersion` | string | body |  | The semantic version of the application:<br>[https://semver.org/](https://semver.org/) |
| `Status` | [Status](shapes-1.md#status) | body |  | Status of the template creation workflow.<br>Possible values: PREPARING \| ACTIVE \| EXPIRED |
| `TemplateId` | string | body |  | The UUID returned by CreateCloudFormationTemplate.<br>Pattern: [0-9a-fA-F]{8}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{12} |
| `TemplateUrl` | string | body |  | A link to the template that can be used to deploy the application using AWS CloudFormation. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `DeleteApplication`

- Deletes the specified application.
- HTTP: `DELETE /applications/{ApplicationId}` (success 204)
- CLI: `aws serverlessrepo delete-application`
- boto3: `delete_application` (client `serverlessrepo`)
- IAM actions: `serverlessrepo:DeleteApplication`

Request (`DeleteApplicationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApplicationId` | string | uri | yes |  | The Amazon Resource Name (ARN) of the application. |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetApplication`

- Gets the specified application.
- HTTP: `GET /applications/{ApplicationId}` (success 200)
- CLI: `aws serverlessrepo get-application`
- boto3: `get_application` (client `serverlessrepo`)
- IAM actions: `serverlessrepo:GetApplication`

Request (`GetApplicationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApplicationId` | string | uri | yes |  | The Amazon Resource Name (ARN) of the application. |
| `SemanticVersion` | string | query `semanticVersion` | no |  | The semantic version of the application to get. |

Response (`GetApplicationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ApplicationId` | string | body |  | The application Amazon Resource Name (ARN). |
| `Author` | string | body |  | The name of the author publishing the app.<br>Minimum length=1. Maximum length=127.<br>Pattern "^[a-z0-9]\(([a-z0-9]\|-(?!-))\*[a-z0-9])?$"; |
| `CreationTime` | string | body |  | The date and time this resource was created. |
| `Description` | string | body |  | The description of the application.<br>Minimum length=1. Maximum length=256 |
| `HomePageUrl` | string | body |  | A URL with more information about the application, for example the location of your GitHub repository for the application. |
| `IsVerifiedAuthor` | boolean | body |  | Whether the author of this application has been verified. This means means that AWS has made a good faith review, as a reasonable and prudent service provider, of the information provided by the requester and has confirmed that the requester's identity is as claimed. |
| `Labels` | list<string> | body |  | Labels to improve discovery of apps in search results.<br>Minimum length=1. Maximum length=127. Maximum number of labels: 10<br>Pattern: "^[a-zA-Z0-9+\\-\_:\\/@]+$"; |
| `LicenseUrl` | string | body |  | A link to a license file of the app that matches the spdxLicenseID value of your application.<br>Maximum size 5 MB |
| `Name` | string | body |  | The name of the application.<br>Minimum length=1. Maximum length=140<br>Pattern: "[a-zA-Z0-9\\-]+"; |
| `ReadmeUrl` | string | body |  | A link to the readme file in Markdown language that contains a more detailed description of the application and how it works.<br>Maximum size 5 MB |
| `SpdxLicenseId` | string | body |  | A valid identifier from https://spdx.org/licenses/. |
| `VerifiedAuthorUrl` | string | body |  | The URL to the public profile of a verified author. This URL is submitted by the author. |
| `Version` | [Version](shapes-1.md#version) | body |  | Version information about the application. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetApplicationPolicy`

- Retrieves the policy for the application.
- HTTP: `GET /applications/{ApplicationId}/policy` (success 200)
- CLI: `aws serverlessrepo get-application-policy`
- boto3: `get_application_policy` (client `serverlessrepo`)
- IAM actions: `serverlessrepo:GetApplicationPolicy`

Request (`GetApplicationPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApplicationId` | string | uri | yes |  | The Amazon Resource Name (ARN) of the application. |

Response (`GetApplicationPolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Statements` | list<[ApplicationPolicyStatement](shapes-1.md#applicationpolicystatement)> | body |  | An array of policy statements applied to the application. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetCloudFormationTemplate`

- Gets the specified AWS CloudFormation template.
- HTTP: `GET /applications/{ApplicationId}/templates/{TemplateId}` (success 200)
- CLI: `aws serverlessrepo get-cloud-formation-template`
- boto3: `get_cloud_formation_template` (client `serverlessrepo`)
- IAM actions: `serverlessrepo:GetCloudFormationTemplate`

Request (`GetCloudFormationTemplateRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApplicationId` | string | uri | yes |  | The Amazon Resource Name (ARN) of the application. |
| `TemplateId` | string | uri | yes |  | The UUID returned by CreateCloudFormationTemplate.<br>Pattern: [0-9a-fA-F]{8}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{12} |

Response (`GetCloudFormationTemplateResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ApplicationId` | string | body |  | The application Amazon Resource Name (ARN). |
| `CreationTime` | string | body |  | The date and time this resource was created. |
| `ExpirationTime` | string | body |  | The date and time this template expires. Templates expire 1 hour after creation. |
| `SemanticVersion` | string | body |  | The semantic version of the application:<br>[https://semver.org/](https://semver.org/) |
| `Status` | [Status](shapes-1.md#status) | body |  | Status of the template creation workflow.<br>Possible values: PREPARING \| ACTIVE \| EXPIRED |
| `TemplateId` | string | body |  | The UUID returned by CreateCloudFormationTemplate.<br>Pattern: [0-9a-fA-F]{8}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{12} |
| `TemplateUrl` | string | body |  | A link to the template that can be used to deploy the application using AWS CloudFormation. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `ListApplicationDependencies`

- Retrieves the list of applications nested in the containing application.
- HTTP: `GET /applications/{ApplicationId}/dependencies` (success 200)
- CLI: `aws serverlessrepo list-application-dependencies`
- boto3: `list_application_dependencies` (client `serverlessrepo`)
- IAM actions: `serverlessrepo:ListApplicationDependencies`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxItems`

Request (`ListApplicationDependenciesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApplicationId` | string | uri | yes |  | The Amazon Resource Name (ARN) of the application. |
| `MaxItems` | integer | query `maxItems` | no | range 1..100 | The total number of items to return. |
| `NextToken` | string | query `nextToken` | no |  | A token to specify where to start paginating. |
| `SemanticVersion` | string | query `semanticVersion` | no |  | The semantic version of the application to get. |

Response (`ListApplicationDependenciesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Dependencies` | list<[ApplicationDependencySummary](shapes-1.md#applicationdependencysummary)> | body |  | An array of application summaries nested in the application. |
| `NextToken` | string | body |  | The token to request the next page of results. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `ListApplicationVersions`

- Lists versions for the specified application.
- HTTP: `GET /applications/{ApplicationId}/versions` (success 200)
- CLI: `aws serverlessrepo list-application-versions`
- boto3: `list_application_versions` (client `serverlessrepo`)
- IAM actions: `serverlessrepo:ListApplicationVersions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxItems`

Request (`ListApplicationVersionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApplicationId` | string | uri | yes |  | The Amazon Resource Name (ARN) of the application. |
| `MaxItems` | integer | query `maxItems` | no | range 1..100 | The total number of items to return. |
| `NextToken` | string | query `nextToken` | no |  | A token to specify where to start paginating. |

Response (`ListApplicationVersionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | body |  | The token to request the next page of results. |
| `Versions` | list<[VersionSummary](shapes-1.md#versionsummary)> | body |  | An array of version summaries for the application. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `ListApplications`

- Lists applications owned by the requester.
- HTTP: `GET /applications` (success 200)
- CLI: `aws serverlessrepo list-applications`
- boto3: `list_applications` (client `serverlessrepo`)
- IAM actions: `serverlessrepo:ListApplications`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxItems`

Request (`ListApplicationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxItems` | integer | query `maxItems` | no | range 1..100 | The total number of items to return. |
| `NextToken` | string | query `nextToken` | no |  | A token to specify where to start paginating. |

Response (`ListApplicationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Applications` | list<[ApplicationSummary](shapes-1.md#applicationsummary)> | body |  | An array of application summaries. |
| `NextToken` | string | body |  | The token to request the next page of results. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `PutApplicationPolicy`

- Sets the permission policy for an application. For the list of actions supported for this operation, see [Application Permissions](https://docs.aws.amazon.com/serverlessrepo/latest/devguide/access-control-resource-based.html#application-permissions) .
- HTTP: `PUT /applications/{ApplicationId}/policy` (success 200)
- CLI: `aws serverlessrepo put-application-policy`
- boto3: `put_application_policy` (client `serverlessrepo`)
- IAM actions: `serverlessrepo:PutApplicationPolicy`

Request (`PutApplicationPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApplicationId` | string | uri | yes |  | The Amazon Resource Name (ARN) of the application. |
| `Statements` | list<[ApplicationPolicyStatement](shapes-1.md#applicationpolicystatement)> | body | yes |  | An array of policy statements applied to the application. |

Response (`PutApplicationPolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Statements` | list<[ApplicationPolicyStatement](shapes-1.md#applicationpolicystatement)> | body |  | An array of policy statements applied to the application. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `UnshareApplication`

- Unshares an application from an AWS Organization.<br>This operation can be called only from the organization's master account.
- HTTP: `POST /applications/{ApplicationId}/unshare` (success 204)
- CLI: `aws serverlessrepo unshare-application`
- boto3: `unshare_application` (client `serverlessrepo`)
- IAM actions: `serverlessrepo:UnshareApplication`

Request (`UnshareApplicationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApplicationId` | string | uri | yes |  | The Amazon Resource Name (ARN) of the application. |
| `OrganizationId` | string | body | yes |  | The AWS Organization ID to unshare the application from. |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `UpdateApplication`

- Updates the specified application.
- HTTP: `PATCH /applications/{ApplicationId}` (success 200)
- CLI: `aws serverlessrepo update-application`
- boto3: `update_application` (client `serverlessrepo`)
- IAM actions: `serverlessrepo:UpdateApplication`

Request (`UpdateApplicationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApplicationId` | string | uri | yes |  | The Amazon Resource Name (ARN) of the application. |
| `Author` | string | body | no |  | The name of the author publishing the app.<br>Minimum length=1. Maximum length=127.<br>Pattern "^[a-z0-9]\(([a-z0-9]\|-(?!-))\*[a-z0-9])?$"; |
| `Description` | string | body | no |  | The description of the application.<br>Minimum length=1. Maximum length=256 |
| `HomePageUrl` | string | body | no |  | A URL with more information about the application, for example the location of your GitHub repository for the application. |
| `Labels` | list<string> | body | no |  | Labels to improve discovery of apps in search results.<br>Minimum length=1. Maximum length=127. Maximum number of labels: 10<br>Pattern: "^[a-zA-Z0-9+\\-\_:\\/@]+$"; |
| `ReadmeBody` | string | body | no |  | A text readme file in Markdown language that contains a more detailed description of the application and how it works.<br>Maximum size 5 MB |
| `ReadmeUrl` | string | body | no |  | A link to the readme file in Markdown language that contains a more detailed description of the application and how it works.<br>Maximum size 5 MB |

Response (`UpdateApplicationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ApplicationId` | string | body |  | The application Amazon Resource Name (ARN). |
| `Author` | string | body |  | The name of the author publishing the app.<br>Minimum length=1. Maximum length=127.<br>Pattern "^[a-z0-9]\(([a-z0-9]\|-(?!-))\*[a-z0-9])?$"; |
| `CreationTime` | string | body |  | The date and time this resource was created. |
| `Description` | string | body |  | The description of the application.<br>Minimum length=1. Maximum length=256 |
| `HomePageUrl` | string | body |  | A URL with more information about the application, for example the location of your GitHub repository for the application. |
| `IsVerifiedAuthor` | boolean | body |  | Whether the author of this application has been verified. This means means that AWS has made a good faith review, as a reasonable and prudent service provider, of the information provided by the requester and has confirmed that the requester's identity is as claimed. |
| `Labels` | list<string> | body |  | Labels to improve discovery of apps in search results.<br>Minimum length=1. Maximum length=127. Maximum number of labels: 10<br>Pattern: "^[a-zA-Z0-9+\\-\_:\\/@]+$"; |
| `LicenseUrl` | string | body |  | A link to a license file of the app that matches the spdxLicenseID value of your application.<br>Maximum size 5 MB |
| `Name` | string | body |  | The name of the application.<br>Minimum length=1. Maximum length=140<br>Pattern: "[a-zA-Z0-9\\-]+"; |
| `ReadmeUrl` | string | body |  | A link to the readme file in Markdown language that contains a more detailed description of the application and how it works.<br>Maximum size 5 MB |
| `SpdxLicenseId` | string | body |  | A valid identifier from https://spdx.org/licenses/. |
| `VerifiedAuthorUrl` | string | body |  | The URL to the public profile of a verified author. This URL is submitted by the author. |
| `Version` | [Version](shapes-1.md#version) | body |  | Version information about the application. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/serverlessapplicationrepository/service/2017-09-08/serverlessapplicationrepository-2017-09-08.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_serverlessrepo.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/serverlessrepo/2017-09-08/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/serverlessrepo/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
