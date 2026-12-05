---
source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/continuous-delivery-codepipeline-cfn-artifacts.html
---

# CloudFormation artifacts

## Signature / Usage

CodePipeline performs tasks on artifacts as CodePipeline runs a pipeline. For CloudFormation, artifacts can include a stack template file, a template configuration file, or both. CodePipeline uses these artifacts to work with CloudFormation stacks and change sets.

If you use Amazon Simple Storage Service (Amazon S3) as a source repository, you must zip the template and template configuration files into a single file before you upload them to an S3 bucket. For other repositories, such as GitHub and AWS CodeCommit, upload artifacts without zipping them. For more information, see [Create a pipeline, stages, and actions](https://docs.aws.amazon.com/codepipeline/latest/userguide/pipelines-create.html) in the *AWS CodePipeline User Guide*.

You can add as many files as you need to your repository. For example, you might want to include two different configurations for the same template: one for a test configuration and another for a production configuration.

This topic describes each artifact type.

### Stack template file

A stack template file defines the resources that CloudFormation provisions and configures. These files are the same template files that you use when you create or update stacks using CloudFormation. You can use YAML or JSON-formatted templates. For more information about templates, see [CloudFormation template sections](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/template-anatomy.html).

### Template configuration file

A template configuration file is a JSON-formatted text file that can specify template parameter values, a [stack policy](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/protect-stack-resources.html), and tags. Use these configuration files to specify parameter values or a stack policy for a stack. All of the parameter values that you specify must be declared in the associated template.

If you include sensitive information—such as passwords—in this file, restrict access to it. For example, if you upload your artifact to an S3 bucket, use [S3 bucket policies or user policies](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-management.html) to restrict access.

To create a configuration file, use the following format :

```json
{
  "Parameters" : {
    "{{NameOfTemplateParameter}}" : "{{ValueOfParameter}}",
    ...
  },
  "Tags" : {
    "{{TagKey}}" : "{{TagValue}}",
    ...
  }, 
  "StackPolicy" : {
    "Statement" : [
      {{StackPolicyStatement}}
    ]
  }
}
```

The following example specifies `TestEC2Key` for the `KeyName` parameter, adds a `Department` tag whose value is `Marketing`, and adds a stack policy that allows all update actions except for an update that deletes a resource.

```json
{
  "Parameters" : {
    "KeyName" : "TestEC2Key"
  },
  "Tags" : {
    "Department" : "Marketing"
  },
  "StackPolicy" : {
    "Statement" : [
      {
        "Effect" : "Allow",
        "NotAction" : "Update:Delete",
        "Principal": "*",
        "Resource" : "*"
      }
    ]
  }
}
```

## Notes

- Source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/continuous-delivery-codepipeline-cfn-artifacts.html (Markdown twin https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/continuous-delivery-codepipeline-cfn-artifacts.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Omitted: the Topics link list (page navigation and thumbnails).
- Omitted: the See also link list.
- Caution: the example stack policy uses `"Principal": "*"` and `"Resource": "*"` as in the source; it is an intentionally broad example, so narrow it before production use.

## Related

- [continuous-delivery](./README.md)
- [Walkthrough: Building a pipeline for test and production stacks](./continuous-delivery-codepipeline-basic-walkthrough.md)
- [CloudFormation configuration properties reference](./continuous-delivery-codepipeline-action-reference.md)
- [Using parameter override functions with CodePipeline pipelines](./continuous-delivery-codepipeline-parameter-override-functions.md)
