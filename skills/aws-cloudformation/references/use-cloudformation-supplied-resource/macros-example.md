---
source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/macros-example.html
---

# Example simple string replacement macro

## Signature / Usage

The following example walks you through the process of using macros, from defining the macro in a template, to creating a Lambda function for the macro, and then to using the macro in a template.

In this example, we create a simple macro that inserts the specified string in place of the specified target content in the processed template. And then we'll use it to insert a blank `WaitHandleCondition` in the specified location in the processed template.

### Creating a macro

Before using a macro, we first have to complete two things: create the Lambda function that performs the desired template processing, and then make that Lambda function available to CloudFormation by creating a macro definition.

The following sample template contains the definition for our example macro. To make the macro available in a specific AWS account, create a stack from the template. The macro definition specifies the macro name, a brief description, and references the ARN of the Lambda function that CloudFormation invokes when this macro is used in a template. (We haven't included a `LogGroupName` or `LogRoleARN` property for error logging.)

In this example, assume that the stack created from this template is named `JavaMacroFunc`. Because the macro `Name` property is set to the stack name, the resulting macro is named `JavaMacroFunc` as well.

Adapted (not in the official docs): `Resources` is aligned with the top-level key; see Notes.

Adapted (not in the official docs): the logical ID `2a` is renamed to `WaitHandle`; see Notes.

```yaml
AWSTemplateFormatVersion: 2010-09-09
Resources:
  Macro:
    Type: AWS::CloudFormation::Macro
    Properties:
      Name: {{!Sub '${AWS::StackName}'}}
      Description: {{Adds a blank WaitConditionHandle named WaitHandle}}
      FunctionName: {{'arn:aws:lambda:us-east-1:012345678910:function:JavaMacroFunc'}}
```

### Using the macro

To use our macro, we include it in a template using the `Fn::Transform` intrinsic function.

When we create a stack using the template below, CloudFormation calls our example macro. The underlying Lambda function replaces one specified string with another specified string. In this case, the result is a blank `AWS::CloudFormation::WaitConditionHandle` is inserted into the processed template.

```yaml
Parameters:
  ExampleParameter:
    Type: String
    Default: 'SampleMacro'

Resources:
  WaitHandle:
    Fn::Transform:
      Name: "JavaMacroFunc"
      Parameters:
        replacement: 'AWS::CloudFormation::WaitConditionHandle'
        target: '$$REPLACEMENT$$'
    Type: '$$REPLACEMENT$$'
```
- The macro to invoke is specified as `JavaMacroFunc`, which is from the previous macro definition example.
- The macro is passed two parameters, `target` and `replacement`, which represent the target string and its desired replacement value.
- The macro can operate on the contents of the `Type` node because `Type` is a sibling of the `Fn::Transform` function referencing the macro.
- The resulting `AWS::CloudFormation::WaitConditionHandle` is named `WaitHandle`.
- The template also contains a template parameter, `ExampleParameter`, which the macro also has access to (but doesn't use in this case).

### Lambda input data

When CloudFormation processes our example template during stack creation, it passes the following event mapping to the Lambda function referenced in the `JavaMacroFunc` macro definition.
- `region` : `us-east-1`
- `accountId` : `012345678910`
- `fragment` :

  ```json
  {
    "Type": "$$REPLACEMENT$$"
  }
  ```
- `transformId` : `012345678910::JavaMacroFunc`
- `params` :

  ```json
  {
      "replacement": "AWS::CloudFormation::WaitConditionHandle",
      "target": "$$REPLACEMENT$$"
  }
  ```
- `requestId` : `5dba79b5-f117-4de0-9ce4-d40363bfb6ab`
- `templateParameterValues` :

  ```json
  {
      "ExampleParameter": "SampleMacro"
  }
  ```

`fragment` contains JSON representing the template fragment that the macro can process. This fragment consists of the siblings of the `Fn::Transform` function call, but not the function call itself. Also, `params` contains JSON representing the macro parameters. In this case, replacement and target. Similarly, `templateParameterValues` contains JSON representing the parameters specified for the template as a whole.

### Lambda function response

Following is the mapping that the Lambda function returns to CloudFormation for processing.
- `requestId` : `5dba79b5-f117-4de0-9ce4-d40363bfb6ab`
- `status` : `SUCCESS`
- `fragment` :

  ```json
  {
    "Type": "AWS::CloudFormation::WaitConditionHandle"
  }
  ```

The `requestId` matches that sent from CloudFormation, and a `status` value of `SUCCESS` denotes that the Lambda function successfully processed the template fragment included in the request. In this response, `fragment` contains JSON representing the content to insert into the processed template in place of the original template snippet.

### Resulting processed template

After CloudFormation receives a successful response from the Lambda function, it inserts the returned template fragment into the processed template.

Below is the resulting processed template for our example. The `Fn::Transform` intrinsic function call that referenced the `JavaMacroFunc` macro is no longer included. The template fragment returned by the Lambda function is included in the appropriate location, with the result that the content `"Type": "$$REPLACEMENT$$"` has been replaced with `"Type": "AWS::CloudFormation::WaitConditionHandle"`.

```json
{
    "Parameters": {
        "ExampleParameter": {
            "Default": "SampleMacro",
            "Type": "String"
        }
    },
    "Resources": {
        "WaitHandle": {
            "Type": "AWS::CloudFormation::WaitConditionHandle"
        }
    }
}
```

## Notes

- Source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/macros-example.html (Markdown twin https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/macros-example.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Dropped languages: Java (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- The `{{...}}` markers in the code blocks are placeholders from the source (values to replace), so the blocks are not valid as written until the markers are replaced.
- Caution: in the first YAML example (the macro definition) `Resources:` and the lines under it are indented below `AWSTemplateFormatVersion`; align them with the top-level keys when you copy the template.
- Corrected from the official docs: in the macro definition template, `Resources` was indented under `AWSTemplateFormatVersion`; it is now a top-level key.
- Adapted (not in the official docs): the logical ID `2a` in the source starts with a digit, which is not a valid CloudFormation logical ID (alphanumeric only is allowed, and the example needs a name to start with a letter by convention); it is renamed to `WaitHandle`.

## Related

- [use-cloudformation-supplied-resource](./README.md)
- [Create custom provisioning logic with custom resources](./template-custom-resources.md)
- [CloudFormation custom resource request and response reference](./crpg-ref.md)
- [Amazon SNS-backed custom resources](./template-custom-resources-sns.md)
- [Walkthrough: Create a delay mechanism with a Lambda-backed custom resource](./walkthrough-lambda-backed-custom-resources.md)
- [`cfn-response` module](./cfn-lambda-function-code-cfnresponsemodule.md)
- [Perform custom processing on CloudFormation templates with template macros](./template-macros.md)
- [Overview of CloudFormation macros](./template-macros-overview.md)
- [Create a CloudFormation macro definition](./template-macros-author.md)
- [Troubleshoot the processed template](./template-macros-troubleshoot-processed-template.md)
- [Split a template into reusable pieces using nested stacks](./using-cfn-nested-stacks.md)
- [Create wait conditions in a CloudFormation template](./using-cfn-waitcondition.md)
