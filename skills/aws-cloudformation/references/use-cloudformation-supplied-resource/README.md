# use-cloudformation-supplied-resource

| Name | Description | Path |
| --- | --- | --- |
| Create custom provisioning logic with custom resources | Custom resources provide a way for you to write custom provisioning logic into your CloudFormation templates and have CloudFormation run it anytime you create, update (if you changed the custom resource), or delete a stack. | [template-custom-resources.md](./template-custom-resources.md) |
| CloudFormation custom resource request and response reference | Request and response details for Create, Update, and Delete operations on CloudFormation custom resources. | [crpg-ref.md](./crpg-ref.md) |
| Amazon SNS-backed custom resources | Learn how to use custom resources and Amazon SNS notifications to invoke custom provisioning logic in CloudFormation. | [template-custom-resources-sns.md](./template-custom-resources-sns.md) |
| Walkthrough: Create a delay mechanism with a Lambda-backed custom resource | Learn how to configure and launch a Lambda-backed custom resource using our sample template. | [walkthrough-lambda-backed-custom-resources.md](./walkthrough-lambda-backed-custom-resources.md) |
| `cfn-response` module | Describes a helper module for sending responses to Lambda-backed custom resources in CloudFormation. | [cfn-lambda-function-code-cfnresponsemodule.md](./cfn-lambda-function-code-cfnresponsemodule.md) |
| Perform custom processing on CloudFormation templates with template macros | With macros, you can perform custom processing on templates, from simple actions like find-and-replace operations to extensive transformations of entire templates. | [template-macros.md](./template-macros.md) |
| Overview of CloudFormation macros | Learn about macros for CloudFormation stack templates. | [template-macros-overview.md](./template-macros-overview.md) |
| Create a CloudFormation macro definition | Learn how to create a CloudFormation macro definition. | [template-macros-author.md](./template-macros-author.md) |
| Example simple string replacement macro | Learn how to create a simple macro that inserts a specified string in place of the specified target content in the processed template. | [macros-example.md](./macros-example.md) |
| Troubleshoot the processed template | Learn how to resolve issues with macros after the template is processed for CloudFormation stack templates. | [template-macros-troubleshoot-processed-template.md](./template-macros-troubleshoot-processed-template.md) |
| Split a template into reusable pieces using nested stacks | Learn how to split large CloudFormation templates into smaller, reusable pieces. | [using-cfn-nested-stacks.md](./using-cfn-nested-stacks.md) |
| Create wait conditions in a CloudFormation template | Create a wait condition in a template to coordinate the creation of stack resources or track the progress of a configuration process. | [using-cfn-waitcondition.md](./using-cfn-waitcondition.md) |
