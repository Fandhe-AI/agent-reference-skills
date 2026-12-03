---
source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/template-macros-author.html
---

# Create a CloudFormation macro definition

## Signature / Usage

When you create a macro definition, the macro definition makes the underlying Lambda function available in the specified account so that CloudFormation invokes it to process the templates.

### Event mapping

When CloudFormation invokes a macro's Lambda function, it sends a request in JSON format with the following structure:

```json
{
    "region" : "{{us-east-1}}",
    "accountId" : "{{$ACCOUNT_ID}}",
    "fragment" : { {{...}} },
    "transformId" : "{{$TRANSFORM_ID}}",
    "params" : { {{...}} },
    "requestId" : "{{$REQUEST_ID}}",
    "templateParameterValues" : { {{...}} }
}
```
- `region`

  The Region in which the macro resides.
- `accountId`

  The account ID of the account from which the macro is invoking the Lambda function.
- `fragment`

  The template content available for custom processing, in JSON format.
  - For macros included in the `Transform` template section, this is the entire template except for the `Transform` section.
  - For macros included in an `Fn::Transform` intrinsic function call, this includes all sibling nodes (and their children) based on the location of the intrinsic function within the template except for the `Fn::Transform` function. For more information, see [Macro template scope](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/template-macros-author.html#template-macros-scope).
- `transformId`

  The name of the macro invoking this function.
- `params`

  For `Fn::Transform` function calls, any specified parameters for the function. CloudFormation doesn't evaluate these parameters before passing them to the function.

  For macros included in the `Transform` template section, this section is empty.
- `requestId`

  The ID of the request invoking this function.
- `templateParameterValues`

  Any parameters specified in the [Parameters](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/parameters-section-structure.html) section of the template. CloudFormation evaluates these parameters before passing them to the function.

### Response format

CloudFormation expects the Lambda function to return a response in the following JSON format:

```json
{
    "requestId" : "{{$REQUEST_ID}}",
    "status" : "{{$STATUS}}",
    "fragment" : { {{...}} },
    "errorMessage": "optional error message for failures"
}
```
- `requestId`

  The ID of the request invoking this function. This must match the request ID provided by CloudFormation when invoking the function.
- `status`

  The status of the request (case-insensitive). Should be set to `success`. CloudFormation treats any other response as a failure.
- `fragment`

  The processed template content for CloudFormation to include in the processed template, including siblings. CloudFormation replaces the template content that is passed to the Lambda function with the template fragment it receives in the Lambda response.

  The processed template content must be valid JSON, and its inclusion in the processed template must result in a valid template.

  If your function doesn't actually change the template content that CloudFormation passes to it, but you still need to include that content in the processed template, your function needs to return that template content to CloudFormation in its response.
- `errorMessage`

  The error message that explains why the transform failed. CloudFormation displays this error message in the **Events** pane of the **Stack details** page for your stack.

  For example:

  ```
  Error creating change set: Transform
                              {{AWS account account
                              number}}::{{macro name}} failed with:
                              {{error message string}}.
  ```

### Create a macro definition

**To create a CloudFormation macro definition**

1. [Build a Lambda function](https://docs.aws.amazon.com/lambda/latest/dg/getting-started.html) that will handle the processing of template contents. It can process any part of a template, up to the entire template.

1. Create a CloudFormation template containing an `AWS::CloudFormation::Macro` resource type and specify the `Name` and `FunctionName` properties. The `FunctionName` property must contain the ARN of the Lambda function to invoke when CloudFormation runs the macro.

1. (Optional) To aid in debugging, you can also specify the `LogGroupName` and `LogRoleARN` properties when creating the `AWS::CloudFormation::Macro` resource type for your macro. These properties enable you to specify the CloudWatch Logs log group to which CloudFormation sends error logging information when invoking the macro's underlying Lambda function, and the role CloudFormation should assume when sending log entries to those logs.

1. [Create a stack](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/cfn-console-create-stack.html) using the template with the macro in the account you want to use it in. Or, [create a stack set with self-managed permissions](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stacksets-getting-started-create-self-managed.html) using the template with the macro in the administrator account, and then create stack instances in the target accounts.

1. After CloudFormation has successfully created the stacks that contain the macro definition, the macro is available for use within those accounts. You use a macro by referencing it in a template, at the appropriate location relevant to the template contents you want to process.

### Macro template scope

Macros referenced in the `Transform` section of a template can process the entire contents of that template.

Macros referenced in an `Fn::Transform` function can process the contents of any of the sibling elements (including children) of that `Fn::Transform` function in the template.

For example, in the template sample below, `AWS::Include` can process the `MyBucket` properties, based on the location of the `Fn::Transform` function that contains it. `MyMacro` can process the contents of the entire template because of its inclusion in the `Transform` section.

Adapted (not in the official docs): corrected `ImageId`, `Tags` Key/Value, `Fn::Transform` mapping, the `AWS::Serverless-2016-10-31` transform name and YAML indentation; see Notes.

```yaml
# Start of processable content for MyMacro
AWSTemplateFormatVersion: 2010-09-09
Transform: [MyMacro]
Resources:
    WaitCondition:
      Type: AWS::CloudFormation::WaitCondition
    MyBucket:
      Type: AWS::S3::Bucket
      # Start of processable content for AWS::Include
      Properties:
        BucketName: {{amzn-s3-demo-bucket1}}
        Tags: {{[{"Key":"key","Value":"value"}]}}
        'Fn::Transform':
          Name: 'AWS::Include'
          Parameters:
            Location: {{s3://amzn-s3-demo-bucket2/MyFileName.yaml}}
        CorsConfiguration: {{[]}}
        # End of processable content for AWS::Include
    MyEc2Instance:
      Type: AWS::EC2::Instance
      Properties:
        ImageId: {{ami-1234567890abcdef0}}
# End of processable content for MyMacro
```

### Macro evaluation order

You can reference multiple macros in a given template, including transforms hosted by CloudFormation, such as [AWS::Include](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/transform-aws-include.html) and [AWS::Serverless](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/transform-aws-serverless.html).

Macros are evaluated in order, based on their location in the template, from the most deeply nested outward to the most general. Macros at the same location in the template are evaluated serially based on the order in which they're listed.

Transforms such as `AWS::Include` and `AWS::Serverless` are treated the same as any other macros in terms of action order and scope.

For example, in the template sample below, CloudFormation evaluates the `PolicyAdder` macro first, because it's the most deeply-nested macro in the template. CloudFormation then evaluates `MyMacro` before evaluating `AWS::Serverless` because it's listed before `AWS::Serverless` in the `Transform` section.

Adapted (not in the official docs): corrected `ImageId`, `Tags` Key/Value, `Fn::Transform` mapping, the `AWS::Serverless-2016-10-31` transform name and YAML indentation; see Notes.

```yaml
AWSTemplateFormatVersion: 2010-09-09
Transform: [MyMacro, AWS::Serverless-2016-10-31]
Resources:
    WaitCondition:
      Type: AWS::CloudFormation::WaitCondition
    MyBucket:
      Type: AWS::S3::Bucket
      Properties:
        BucketName: {{amzn-s3-demo-bucket}}
        Tags: {{[{"Key":"key","Value":"value"}]}}
        'Fn::Transform':
          Name: PolicyAdder
        CorsConfiguration: {{[]}}
    MyEc2Instance:
      Type: AWS::EC2::Instance
      Properties:
        ImageId: {{ami-1234567890abcdef0}}
```

## Notes

- Source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/template-macros-author.html (Markdown twin https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/template-macros-author.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- The `{{...}}` markers in the code blocks are placeholders from the source (values to replace), so the blocks are not valid as written until the markers are replaced.
- Corrected from the official docs: the two YAML examples ("Macro template scope" and "Macro evaluation order") had `Transform` / `Resources` indented by one space under the top-level `AWSTemplateFormatVersion`; the indentation is aligned here.
- Corrected from the official docs: `ImageID` is `ImageId` in `AWS::EC2::Instance`; S3 `Tags` entries are `Key` / `Value` pairs; `Fn::Transform` takes a mapping with `Name` and `Parameters` (not a list with misaligned `Parameters`); the source text says `AWS::Transform`, which does not exist, and is changed to the SAM transform `AWS::Serverless-2016-10-31` (the identifier used in `Transform`).
- Corrected from the official docs: the source text says `LogRoleArn`, but the `AWS::CloudFormation::Macro` property is `LogRoleARN` (see `macros-example.md`); it is changed to `LogRoleARN`.

## Related

- [use-cloudformation-supplied-resource](./README.md)
- [Create custom provisioning logic with custom resources](./template-custom-resources.md)
- [CloudFormation custom resource request and response reference](./crpg-ref.md)
- [Amazon SNS-backed custom resources](./template-custom-resources-sns.md)
- [Walkthrough: Create a delay mechanism with a Lambda-backed custom resource](./walkthrough-lambda-backed-custom-resources.md)
- [`cfn-response` module](./cfn-lambda-function-code-cfnresponsemodule.md)
- [Perform custom processing on CloudFormation templates with template macros](./template-macros.md)
- [Overview of CloudFormation macros](./template-macros-overview.md)
- [Example simple string replacement macro](./macros-example.md)
- [Troubleshoot the processed template](./template-macros-troubleshoot-processed-template.md)
- [Split a template into reusable pieces using nested stacks](./using-cfn-nested-stacks.md)
- [Create wait conditions in a CloudFormation template](./using-cfn-waitcondition.md)
