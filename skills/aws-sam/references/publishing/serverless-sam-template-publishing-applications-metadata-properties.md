---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-sam-template-publishing-applications-metadata-properties.html
---

# AWS SAM template Metadata section properties

## Signature / Usage

`AWS::ServerlessRepo::Application` is a metadata key that you can use to specify application information that you want published to the AWS Serverless Application Repository.

> [!NOTE]
> CloudFormation [intrinsic functions](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/intrinsic-function-reference.html) aren't supported by the `AWS::ServerlessRepo::Application` metadata key.

### Use cases

This section lists the use cases for publishing applications, along with the `Metadata` properties that are processed for that use case. Properties that are *not* listed for a given use case are ignored.
- **Creating a new application** – A new application is created if there is no application in the AWS Serverless Application Repository with a matching name for an account.
  - `Name`
  - `SpdxLicenseId`
  - `LicenseUrl`
  - `Description`
  - `Author`
  - `ReadmeUrl`
  - `Labels`
  - `HomePageUrl`
  - `SourceCodeUrl`
  - `SemanticVersion`
  - The content of the AWS SAM template (for example, any event sources, resources, and Lambda Event Function code)

- **Creating an application version** – An application version is created if there is already an application in the AWS Serverless Application Repository with a matching name for an account *and* the SemanticVersion *is* changing.
  - `Description`
  - `Author`
  - `ReadmeUrl`
  - `Labels`
  - `HomePageUrl`
  - `SourceCodeUrl`
  - `SemanticVersion`
  - The content of the AWS SAM template (for example, any event sources, resources, and Lambda function code)

- **Updating an application** – An application is updated if there is already an application in the AWS Serverless Application Repository with a matching name for an account *and* the SemanticVersion *is not* changing.
  - `Description`
  - `Author`
  - `ReadmeUrl`
  - `Labels`
  - `HomePageUrl`

### Example

The following is an example `Metadata` section:

Adapted (not in the official docs): the source Markdown twin wraps 9 placeholder values in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```
Metadata:
  AWS::ServerlessRepo::Application:
    Name: my-app
    Description: hello world
    Author: user1
    SpdxLicenseId: Apache-2.0
    LicenseUrl: LICENSE.txt
    ReadmeUrl: README.md
    Labels: ['tests']
    HomePageUrl: https://github.com/user1/my-app-project
    SemanticVersion: 0.0.1
    SourceCodeUrl: https://github.com/user1/my-app-project
```

## Options / Props

This table provides information about the properties of the `Metadata` section of the AWS SAM template. This section is required to publish applications to the AWS Serverless Application Repository using the AWS SAM CLI.

| Property | Type | Required | Description |
| --- | --- | --- | --- |
| Name | String | TRUE | The name of the application.<br />Minimum length=1. Maximum length=140.<br />Pattern: `"[a-zA-Z0-9\\-]+";` |
| Description | String | TRUE | The description of the application.<br />Minimum length=1. Maximum length=256. |
| Author | String | TRUE | The name of the author publishing the application.<br />Minimum length=1. Maximum length=127.<br />Pattern: `"^[a-z0-9](([a-z0-9]\|-(?!-))*[a-z0-9])?$";` |
| SpdxLicenseId | String | FALSE | A valid license identifier. To view the list of valid license identifiers, see [SPDX License List](https://spdx.org/licenses/) on the Software Package Data Exchange (SPDX) website. |
| LicenseUrl | String | FALSE | The reference to a local license file, or an Amazon S3 link to a license file, that matches the spdxLicenseID value of your application.<br />An AWS SAM template file that hasn't been packaged using the `sam package` command can have a reference to a local file for this property. However, for an application to be published using the `sam publish` command, this property must be a reference to an Amazon S3 bucket.<br />Maximum size: 5 MB.<br />You must provide a value for this property in order to make your application public. Note that you cannot update this property after your application has been published. So, to add a license to an application, you must either delete it first, or publish a new application with a different name. |
| ReadmeUrl | String | FALSE | The reference to a local readme file or an Amazon S3 link to the readme file that contains a more detailed description of the application and how it works.<br />An AWS SAM template file that hasn't been packaged using the `sam package` command can have a reference to a local file for this property. However, to be published using the `sam publish` command, this property must be a reference to an Amazon S3 bucket.<br />Maximum size: 5 MB. |
| Labels | String | FALSE | The labels that improve discovery of applications in search results.<br />Minimum length=1. Maximum length=127. Maximum number of labels: 10.<br />Pattern: `"^[a-zA-Z0-9+\\-_:\\/@]+$";` |
| HomePageUrl | String | FALSE | A URL with more information about the application—for example, the location of your GitHub repository for the application.  |
| SemanticVersion | String | FALSE | The semantic version of the application. For the Semantic Versioning specification, see the [Semantic Versioning](https://semver.org/) website.<br />You must provide a value for this property in order to make your application public. |
| SourceCodeUrl | String | FALSE | A link to a public repository for the source code of your application. |

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-sam-template-publishing-applications-metadata-properties.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-sam-template-publishing-applications-metadata-properties.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Mechanical change: heading levels are shifted under the template sections; the "Properties" section is moved under Options / Props; list markers `+` are written as `-` followed by one space; callouts are written as GitHub alerts; non-breaking spaces are written as spaces; the wording is unchanged.
- Adapted from the official docs: the source Markdown twin wraps 9 placeholder values in the code on this page in double curly braces; only the braces were removed, leaving the values unchanged.

## Related

- [README](./README.md)
- [Publishing your application with the AWS SAM CLI](./serverless-sam-template-publishing-applications.md)
