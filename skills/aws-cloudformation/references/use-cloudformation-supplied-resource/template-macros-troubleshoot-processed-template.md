---
source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/template-macros-troubleshoot-processed-template.html
---

# Troubleshoot the processed template

## Signature / Usage

When using a macro, the processed template can be found in the CloudFormation console.

The stage of a template indicates its processing status:
- `Original`: The template that the user originally submitted to create or update the stack or stack set.
- `Processed`: The template CloudFormation used to create or update the stack or stack set after processing any referenced macros. The processed template is formatted as JSON, even if the original template was formatted as YAML.

For troubleshooting, use the processed template. If a template doesn't reference macros, the original and processed templates are identical.

For more information, see [View stack information from the CloudFormation console](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/cfn-console-view-stack-data-resources.html).

To use the AWS CLI to get the processed template, use the [get-template](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/service_code_examples.html#get-template-sdk) command.

### Size limitation

The maximum size for a processed stack template is 51,200 bytes when passed directly into a `CreateStack`, `UpdateStack`, or `ValidateTemplate` request, or 1 MB when passed as an S3 object using an Amazon S3 template URL. However, during processing CloudFormation updates the temporary state of the template as it serially processes the macros contained in the template. Because of this, the size of the template during processing may temporarily exceed the allowed size of a fully-processed template. CloudFormation allows some buffer for these in-process templates. However, you should design your templates and macros keeping in mind the maximum allowed size for a processed stack template.

If CloudFormation returns a `Transformation data limit exceeded` error while processing your template, your template has exceeded the maximum template size CloudFormation allows during processing.

To resolve this issue, consider doing the following:
- Restructure your template into multiple templates to avoid exceeding the maximum size for in-process templates. For example:
  - Use nested stack templates to encapsulate parts of the template. For more information, see [Split a template into reusable pieces using nested stacks](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-nested-stacks.html).
  - Create multiple stacks and use cross-stack references to exchange information between them. For more information, see [Refer to resource outputs in another CloudFormation stack](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/walkthrough-crossstackref.html).
- Reduce the size of template fragment returned by a given macro. CloudFormation doesn't tamper with the contents of fragments returned by macros.

Snippet taken from https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/macros-example.html

Adapted (not in the official docs): the logical ID `2a` is renamed to `WaitHandle`; see Notes.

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

- Source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/template-macros-troubleshoot-processed-template.html (Markdown twin https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/template-macros-troubleshoot-processed-template.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Snippet taken from https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/macros-example.html (retrieved 2026-12-02): it shows a processed template, the result of macro processing that this page tells you to use for troubleshooting.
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
- [Example simple string replacement macro](./macros-example.md)
- [Split a template into reusable pieces using nested stacks](./using-cfn-nested-stacks.md)
- [Create wait conditions in a CloudFormation template](./using-cfn-waitcondition.md)
