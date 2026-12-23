---
source: https://docs.aws.amazon.com/cli/latest/reference/cloudformation/package.html
---

# package

## Signature / Usage

### Description

Packages the local artifacts (local paths) that your AWS CloudFormation template
references. The command uploads local artifacts, such as source code for an AWS
Lambda function or a Swagger file for an AWS API Gateway REST API, to an S3
bucket. The command returns a copy of your template, replacing references to
local artifacts with the S3 location where the command uploaded the artifacts.

Use this command to quickly upload local artifacts that might be required by
your template. After you package your template’s artifacts, run the `deploy`
command to deploy the returned template.

This command can upload local artifacts referenced in the following places:

> - `BodyS3Location` property for the `AWS::ApiGateway::RestApi` resource
> - `Code` property for the `AWS::Lambda::Function` resource
> - `Content` property for the `AWS::Lambda::LayerVersion` resource
> - `CodeUri` property for the `AWS::Serverless::Function` resource
> - `ContentUri` property for the `AWS::Serverless::LayerVersion` resource
> - `Location` property for the `AWS::Serverless::Application` resource
> - `DefinitionS3Location` property for the `AWS::AppSync::GraphQLSchema` resource
> - `RequestMappingTemplateS3Location` property for the `AWS::AppSync::Resolver` resource
> - `ResponseMappingTemplateS3Location` property for the `AWS::AppSync::Resolver` resource
> - `RequestMappingTemplateS3Location` property for the `AWS::AppSync::FunctionConfiguration` resource
> - `ResponseMappingTemplateS3Location` property for the `AWS::AppSync::FunctionConfiguration` resource
> - `DefinitionUri` property for the `AWS::Serverless::Api` resource
> - `Location` parameter for the `AWS::Include` transform
> - `SourceBundle` property for the `AWS::ElasticBeanstalk::ApplicationVersion` resource
> - `TemplateURL` property for the `AWS::CloudFormation::Stack` resource
> - `Command.ScriptLocation` property for the `AWS::Glue::Job` resource
> - `DefinitionS3Location` property for the `AWS::StepFunctions::StateMachine` resource
> - `DefinitionUri` property for the `AWS::Serverless::StateMachine` resource
> - `S3` property for the `AWS::CodeCommit::Repository` resource

To specify a local artifact in your template, specify a path to a local file or folder,
as either an absolute or relative path. The relative path is a location
that is relative to your template’s location.

For example, if your AWS Lambda function source code is in the
`/home/user/code/lambdafunction/` folder, specify
`CodeUri: /home/user/code/lambdafunction` for the
`AWS::Serverless::Function` resource. The command returns a template and replaces
the local path with the S3 location: `CodeUri: s3://amzn-s3-demo-bucket/lambdafunction.zip`.

If you specify a file, the command directly uploads it to the S3 bucket. If you
specify a folder, the command zips the folder and then uploads the .zip file.
For most resources, if you don’t specify a path, the command zips and uploads the
current working directory. The exception is `AWS::ApiGateway::RestApi`;
if you don’t specify a `BodyS3Location`, this command will not upload an artifact to S3.

Before the command uploads artifacts, it checks if the artifacts are already
present in the S3 bucket to prevent unnecessary uploads. If the values match, the
command doesn’t upload the artifacts. Use the `--force-upload flag` to skip this
check and always upload the artifacts. The command uses MD5 checksums to compare
files by default. If MD5 is not available in the environment, a SHA256 checksum is used.

> [!WARNING]
> **Security considerations**
>
> The `package` command treats the supplied CloudFormation template as
> trusted build input. The properties listed above (for example,
> `CodeUri`, `ContentUri`, `TemplateURL`, and the `Location` parameter
> for the `AWS::Include` transform) cause the CLI to read files from the
> local filesystem at the paths the template specifies and upload them to the
> S3 bucket you provide, using your own AWS credentials and operating-system
> identity. Paths in the template are not constrained to the template’s
> directory; relative paths that traverse above the template directory (for
> example, `CodeUri: ../src/my-function`) are supported by design to enable
> monorepo, shared-fragment, and nested-stack layouts.
>
> When the command zips a folder, it follows symbolic links to files and
> folders, including links whose targets are outside the folder being
> packaged. The contents of each link’s target are added to the .zip file
> under the link’s name. Artifact folders referenced by the template are therefore
> trusted build input in the same way as the template itself.
>
> Do not run `aws cloudformation package` against templates from sources
> you do not trust, or against artifact folders that contain content you do
> not trust. A malicious template author, or anyone who can add a symbolic
> link to an artifact folder, can cause arbitrary readable files on your
> machine, such as credentials or other sensitive files, to be uploaded to
> the configured S3 bucket.

### Synopsis

```
  package
--template-file <value>
--s3-bucket <value>
[--s3-prefix <value>]
[--kms-key-id <value>]
[--output-template-file <value>]
[--use-json]
[--force-upload]
[--metadata <value>]
[--debug]
[--endpoint-url <value>]
[--no-verify-ssl]
[--no-paginate]
[--output <value>]
[--query <value>]
[--profile <value>]
[--region <value>]
[--version <value>]
[--color <value>]
[--no-sign-request]
[--ca-bundle <value>]
[--cli-read-timeout <value>]
[--cli-connect-timeout <value>]
[--cli-binary-format <value>]
[--no-cli-pager]
[--cli-auto-prompt]
[--no-cli-auto-prompt]
[--cli-error-format <value>]
[--help]
```

### Examples

**To package local artifacts and export a template**

The following `package` example exports a template named `template.json` by uploading local
artifacts to the S3 bucket `bucket-name` and writes the exported template to
`packaged-template.json`.

```bash
aws cloudformation package \
    --template-file /path_to_template/template.json \
    --s3-bucket bucket-name \
    --output-template-file packaged-template.json \
    --use-json
```

Output:

```
Successfully packaged artifacts and wrote output template to file packaged-template.json.
Execute the following command to deploy the packaged template
aws cloudformation deploy --template-file /path_to_current_directory/packaged-template.json --stack-name <YOUR STACK NAME>
```

For more information, see [Upload local artifacts to an S3 bucket with the AWS CLI](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-cli-package.html) in the *AWS CloudFormation User Guide*.

## Options / Props

### Options

| Option | Type | Required | Description |
| --- | --- | --- | --- |
| `--template-file` | string | yes | The path where your AWS CloudFormation template is located. |
| `--s3-bucket` | string | yes | The name of the S3 bucket where this command uploads the artifacts that are referenced in your template. |
| `--s3-prefix` | string | no | A prefix name that the command adds to the artifacts’ name when it uploads them to the S3 bucket. The prefix name is a path name (folder name) for the S3 bucket. |
| `--kms-key-id` | string | no | The ID of an AWS KMS key that the command uses to encrypt artifacts that are at rest in the S3 bucket. |
| `--output-template-file` | string | no | The path to the file where the command writes the output AWS CloudFormation template. If you don’t specify a path, the command writes the template to the standard output. |
| `--use-json` | boolean | no | Indicates whether to use JSON as the format for the output AWS CloudFormation template. YAML is used by default. |
| `--force-upload` | boolean | no | Indicates whether to override existing files in the S3 bucket. Specify this flag to upload artifacts even if they match existing artifacts in the S3 bucket. |
| `--metadata` | map | no | A map of metadata to attach to *ALL* the artifacts that are referenced in your template.key -> (string)<br>value -> (string) |

### Syntax of `--metadata`

Shorthand Syntax:

```
KeyName1=string,KeyName2=string
```

JSON Syntax:

```json
{"string": "string"
  ...}
```

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/cloudformation/package.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/cloudformation/package.md; AWS CLI v2 command reference; retrieved 2026-12-24)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- The command's own options are listed in `## Options / Props` as a table; the source lists them as prose, so the text is kept verbatim in the Description column (extra lines joined with `<br>`) and the syntax blocks follow the table.
- The CloudFormation API operations are covered by `aws-cloudformation`; Google Cloud infrastructure as code is covered by `gcp-iac`.
- The Security considerations warning is kept as a GitHub alert; do not run this command on templates from untrusted sources or against artifact folders that contain untrusted content.

## Related

- [cli-service-customizations](./README.md)
- [cloudformation-deploy](./cloudformation-deploy.md)
