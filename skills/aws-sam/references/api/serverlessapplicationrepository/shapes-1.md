---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/serverlessapplicationrepository/service/2017-09-08/serverlessapplicationrepository-2017-09-08.json
---

# AWSServerlessApplicationRepository data types (serverlessapplicationrepository)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `serverlessapplicationrepository`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/serverlessapplicationrepository/service/2017-09-08/serverlessapplicationrepository-2017-09-08.json#L1884-L1905 (shape `RollbackConfiguration`, lines 1884-1905 of the model file, verbatim):

```json
    "com.amazonaws.serverlessapplicationrepository#RollbackConfiguration": {
      "type": "structure",
      "members": {
        "MonitoringTimeInMinutes": {
          "target": "com.amazonaws.serverlessapplicationrepository#__integer",
          "traits": {
            "smithy.api#documentation": "<p>This property corresponds to the content of the same name for the <i>AWS CloudFormation <a href=\"https://docs.aws.amazon.com/goto/WebAPI/cloudformation-2010-05-15/RollbackConfiguration\">RollbackConfiguration</a>\n </i> Data Type.</p>",
            "smithy.api#jsonName": "monitoringTimeInMinutes"
          }
        },
        "RollbackTriggers": {
          "target": "com.amazonaws.serverlessapplicationrepository#__listOfRollbackTrigger",
          "traits": {
            "smithy.api#documentation": "<p>This property corresponds to the content of the same name for the <i>AWS CloudFormation <a href=\"https://docs.aws.amazon.com/goto/WebAPI/cloudformation-2010-05-15/RollbackConfiguration\">RollbackConfiguration</a>\n </i> Data Type.</p>",
            "smithy.api#jsonName": "rollbackTriggers"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>This property corresponds to the <i>AWS CloudFormation <a href=\"https://docs.aws.amazon.com/goto/WebAPI/cloudformation-2010-05-15/RollbackConfiguration\">RollbackConfiguration</a>\n </i> Data Type.</p>"
      }
    },
```

## Options / Props

### ApplicationDependencySummary

- Kind: structure
- A nested application summary.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationId` | string | yes |  | The Amazon Resource Name (ARN) of the nested application. |
| `SemanticVersion` | string | yes |  | The semantic version of the nested application. |

### ApplicationPolicyStatement

- Kind: structure
- Policy statement applied to the application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Actions` | list<string> | yes |  | For the list of actions supported for this operation, see [Application Permissions](https://docs.aws.amazon.com/serverlessrepo/latest/devguide/access-control-resource-based.html#application-permissions). |
| `PrincipalOrgIDs` | list<string> | no |  | An array of PrinciplalOrgIDs, which corresponds to AWS IAM [aws:PrincipalOrgID](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.html#principal-org-id) global condition key. |
| `Principals` | list<string> | yes |  | An array of AWS account IDs, or \* to make the application public. |
| `StatementId` | string | no |  | A unique ID for the statement. |

### ApplicationSummary

- Kind: structure
- Summary of details about the application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationId` | string | yes |  | The application Amazon Resource Name (ARN). |
| `Author` | string | yes |  | The name of the author publishing the app.<br>Minimum length=1. Maximum length=127.<br>Pattern "^[a-z0-9]\(([a-z0-9]\|-(?!-))\*[a-z0-9])?$"; |
| `CreationTime` | string | no |  | The date and time this resource was created. |
| `Description` | string | yes |  | The description of the application.<br>Minimum length=1. Maximum length=256 |
| `HomePageUrl` | string | no |  | A URL with more information about the application, for example the location of your GitHub repository for the application. |
| `Labels` | list<string> | no |  | Labels to improve discovery of apps in search results.<br>Minimum length=1. Maximum length=127. Maximum number of labels: 10<br>Pattern: "^[a-zA-Z0-9+\\-\_:\\/@]+$"; |
| `Name` | string | yes |  | The name of the application.<br>Minimum length=1. Maximum length=140<br>Pattern: "[a-zA-Z0-9\\-]+"; |
| `SpdxLicenseId` | string | no |  | A valid identifier from [https://spdx.org/licenses/](https://spdx.org/licenses/). |

### BadRequestException

- Kind: structure (error, client, HTTP 400)
- One of the parameters in the request is invalid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorCode` | string | no |  | 400 |
| `Message` | string | no |  | One of the parameters in the request is invalid. |

### Capability

- Kind: enum
- Values that must be specified in order to deploy some applications.

| Value | Description |
|---|---|
| `CAPABILITY_IAM` |  |
| `CAPABILITY_NAMED_IAM` |  |
| `CAPABILITY_AUTO_EXPAND` |  |
| `CAPABILITY_RESOURCE_POLICY` |  |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- The resource already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorCode` | string | no |  | 409 |
| `Message` | string | no |  | The resource already exists. |

### ForbiddenException

- Kind: structure (error, client, HTTP 403)
- The client is not authenticated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorCode` | string | no |  | 403 |
| `Message` | string | no |  | The client is not authenticated. |

### InternalServerErrorException

- Kind: structure (error, server, HTTP 500)
- The AWS Serverless Application Repository service encountered an internal error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorCode` | string | no |  | 500 |
| `Message` | string | no |  | The AWS Serverless Application Repository service encountered an internal error. |

### NotFoundException

- Kind: structure (error, client, HTTP 404)
- The resource (for example, an access policy statement) specified in the request doesn't exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorCode` | string | no |  | 404 |
| `Message` | string | no |  | The resource (for example, an access policy statement) specified in the request doesn't exist. |

### ParameterDefinition

- Kind: structure
- Parameters supported by the application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AllowedPattern` | string | no |  | A regular expression that represents the patterns to allow for String types. |
| `AllowedValues` | list<string> | no |  | An array containing the list of values allowed for the parameter. |
| `ConstraintDescription` | string | no |  | A string that explains a constraint when the constraint is violated. For example, without a constraint description, a parameter that has an allowed pattern of [A-Za-z0-9]+ displays the following error message when the user specifies an invalid value:<br>Malformed input-Parameter MyParameter must match pattern [A-Za-z0-9]+<br>By adding a constraint description, such as "must contain only uppercase and lowercase letters and numbers," you can display the following customized error message:<br>Malformed input-Parameter MyParameter must contain only uppercase and lowercase letters and numbers. |
| `DefaultValue` | string | no |  | A value of the appropriate type for the template to use if no value is specified when a stack is created. If you define constraints for the parameter, you must specify a value that adheres to those constraints. |
| `Description` | string | no |  | A string of up to 4,000 characters that describes the parameter. |
| `MaxLength` | integer | no |  | An integer value that determines the largest number of characters that you want to allow for String types. |
| `MaxValue` | integer | no |  | A numeric value that determines the largest numeric value that you want to allow for Number types. |
| `MinLength` | integer | no |  | An integer value that determines the smallest number of characters that you want to allow for String types. |
| `MinValue` | integer | no |  | A numeric value that determines the smallest numeric value that you want to allow for Number types. |
| `Name` | string | yes |  | The name of the parameter. |
| `NoEcho` | boolean | no |  | Whether to mask the parameter value whenever anyone makes a call that describes the stack. If you set the value to true, the parameter value is masked with asterisks (\*\*\*\*\*). |
| `ReferencedByResources` | list<string> | yes |  | A list of AWS SAM resources that use this parameter. |
| `Type` | string | no |  | The type of the parameter.<br>Valid values: String \| Number \| List\<Number> \| CommaDelimitedList<br>String: A literal string.<br>For example, users can specify "MyUserName".<br>Number: An integer or float. AWS CloudFormation validates the parameter value as a number. However, when you use the parameter elsewhere in your template (for example, by using the Ref intrinsic function), the parameter value becomes a string.<br>For example, users might specify "8888".<br>List\<Number>: An array of integers or floats that are separated by commas. AWS CloudFormation validates the parameter value as numbers. However, when you use the parameter elsewhere in your template (for example, by using the Ref intrinsic function), the parameter value becomes a list of strings.<br>For example, users might specify "80,20", and then Ref results in ["80","20"].<br>CommaDelimitedList: An array of literal strings that are separated by commas. The total number of strings should be one more than the total number of commas. Also, each member string is space-trimmed.<br>For example, users might specify "test,dev,prod", and then Ref results in ["test","dev","prod"]. |

### ParameterValue

- Kind: structure
- Parameter value of the application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes |  | The key associated with the parameter. If you don't specify a key and value for a particular parameter, AWS CloudFormation uses the default value that is specified in your template. |
| `Value` | string | yes |  | The input value associated with the parameter. |

### RollbackConfiguration

- Kind: structure
- This property corresponds to the AWS CloudFormation [RollbackConfiguration](https://docs.aws.amazon.com/goto/WebAPI/cloudformation-2010-05-15/RollbackConfiguration) Data Type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MonitoringTimeInMinutes` | integer | no |  | This property corresponds to the content of the same name for the AWS CloudFormation [RollbackConfiguration](https://docs.aws.amazon.com/goto/WebAPI/cloudformation-2010-05-15/RollbackConfiguration) Data Type. |
| `RollbackTriggers` | list<[RollbackTrigger](shapes-1.md#rollbacktrigger)> | no |  | This property corresponds to the content of the same name for the AWS CloudFormation [RollbackConfiguration](https://docs.aws.amazon.com/goto/WebAPI/cloudformation-2010-05-15/RollbackConfiguration) Data Type. |

### RollbackTrigger

- Kind: structure
- This property corresponds to the AWS CloudFormation [RollbackTrigger](https://docs.aws.amazon.com/goto/WebAPI/cloudformation-2010-05-15/RollbackTrigger) Data Type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes |  | This property corresponds to the content of the same name for the AWS CloudFormation [RollbackTrigger](https://docs.aws.amazon.com/goto/WebAPI/cloudformation-2010-05-15/RollbackTrigger) Data Type. |
| `Type` | string | yes |  | This property corresponds to the content of the same name for the AWS CloudFormation [RollbackTrigger](https://docs.aws.amazon.com/goto/WebAPI/cloudformation-2010-05-15/RollbackTrigger) Data Type. |

### Status

- Kind: enum

| Value | Description |
|---|---|
| `PREPARING` |  |
| `ACTIVE` |  |
| `EXPIRED` |  |

### Tag

- Kind: structure
- This property corresponds to the AWS CloudFormation [Tag](https://docs.aws.amazon.com/goto/WebAPI/cloudformation-2010-05-15/Tag) Data Type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes |  | This property corresponds to the content of the same name for the AWS CloudFormation [Tag](https://docs.aws.amazon.com/goto/WebAPI/cloudformation-2010-05-15/Tag) Data Type. |
| `Value` | string | yes |  | This property corresponds to the content of the same name for the AWS CloudFormation [Tag](https://docs.aws.amazon.com/goto/WebAPI/cloudformation-2010-05-15/Tag) Data Type. |

### TooManyRequestsException

- Kind: structure (error, client, HTTP 429)
- The client is sending more than the allowed number of requests per unit of time.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorCode` | string | no |  | 429 |
| `Message` | string | no |  | The client is sending more than the allowed number of requests per unit of time. |

### Version

- Kind: structure
- Application version details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationId` | string | yes |  | The application Amazon Resource Name (ARN). |
| `CreationTime` | string | yes |  | The date and time this resource was created. |
| `ParameterDefinitions` | list<[ParameterDefinition](shapes-1.md#parameterdefinition)> | yes |  | An array of parameter types supported by the application. |
| `RequiredCapabilities` | list<[Capability](shapes-1.md#capability)> | yes |  | A list of values that you must specify before you can deploy certain applications. Some applications might include resources that can affect permissions in your AWS account, for example, by creating new AWS Identity and Access Management (IAM) users. For those applications, you must explicitly acknowledge their capabilities by specifying this parameter.<br>The only valid values are CAPABILITY_IAM, CAPABILITY_NAMED_IAM, CAPABILITY_RESOURCE_POLICY, and CAPABILITY_AUTO_EXPAND.<br>The following resources require you to specify CAPABILITY_IAM or CAPABILITY_NAMED_IAM: [AWS::IAM::Group](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-iam-group.html), [AWS::IAM::InstanceProfile](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-iam-instanceprofile.html), [AWS::IAM::Policy](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-iam-policy.html), and [AWS::IAM::Role](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-iam-role.html). If the application contains IAM resources, you can specify either CAPABILITY_IAM or CAPABILITY_NAMED_IAM. If the application contains IAM resources with custom names, you must specify CAPABILITY_NAMED_IAM.<br>The following resources require you to specify CAPABILITY_RESOURCE_POLICY: [AWS::Lambda::Permission](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-lambda-permission.html), [AWS::IAM:Policy](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-iam-policy.html), [AWS::ApplicationAutoScaling::ScalingPolicy](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-applicationautoscaling-scalingpolicy.html), [AWS::S3::BucketPolicy](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3-policy.html), [AWS::SQS::QueuePolicy](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-sqs-policy.html), and [AWS::SNS::TopicPolicy](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-sns-policy.html).<br>Applications that contain one or more nested applications require you to specify CAPABILITY_AUTO_EXPAND.<br>If your application template contains any of the above resources, we recommend that you review all permissions associated with the application before deploying. If you don't specify this parameter for an application that requires capabilities, the call will fail. |
| `ResourcesSupported` | boolean | yes |  | Whether all of the AWS resources contained in this application are supported in the region in which it is being retrieved. |
| `SemanticVersion` | string | yes |  | The semantic version of the application:<br>[https://semver.org/](https://semver.org/) |
| `SourceCodeArchiveUrl` | string | no |  | A link to the S3 object that contains the ZIP archive of the source code for this version of your application.<br>Maximum size 50 MB |
| `SourceCodeUrl` | string | no |  | A link to a public repository for the source code of your application, for example the URL of a specific GitHub commit. |
| `TemplateUrl` | string | yes |  | A link to the packaged AWS SAM template of your application. |

### VersionSummary

- Kind: structure
- An application version summary.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationId` | string | yes |  | The application Amazon Resource Name (ARN). |
| `CreationTime` | string | yes |  | The date and time this resource was created. |
| `SemanticVersion` | string | yes |  | The semantic version of the application:<br>[https://semver.org/](https://semver.org/) |
| `SourceCodeUrl` | string | no |  | A link to a public repository for the source code of your application, for example the URL of a specific GitHub commit. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/serverlessapplicationrepository/service/2017-09-08/serverlessapplicationrepository-2017-09-08.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
