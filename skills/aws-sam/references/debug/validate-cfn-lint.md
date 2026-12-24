---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/validate-cfn-lint.html
---

# Validate your AWS SAM applications with CloudFormation Linter

## Signature / Usage

 AWS CloudFormation Linter (cfn-lint) is an open-source tool that you can use to perform detailed validation on your CloudFormation templates. Cfn-lint contains rules that are guided by the CloudFormation resource specification. Use cfn-lint to compare your resources against those rules to receive detailed messages on errors, warnings, or informational suggestions. Alternatively, create your own custom rules to validate against. To learn more about cfn-lint, see [cfn-lint](https://github.com/aws-cloudformation/cfn-lint) in the *CloudFormation GitHub repository*.

 You can use cfn-lint to validate your AWS Serverless Application Model (AWS SAM) templates through the AWS SAM Command Line Interface (AWS SAM CLI) by running **sam validate** with the **--lint** option.

```
sam validate --lint
```

 To customize cfn-lint behavior, such as creating custom rules or specifying validation options, you can define a configuration file. To learn more, see [Config File](https://github.com/aws-cloudformation/cfn-lint#config-file) in the *cfn-lint CloudFormation GitHub repository*. When you run **sam validate --lint**, cfn-lint behavior defined in your configuration file will be applied.

### Examples

#### Perform cfn-lint validation on an AWS SAM template

```
sam validate --lint --template myTemplate.yaml
```

### Learn more

 To learn more about the **sam validate** command, see [sam validate](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-cli-command-reference-sam-validate.html).

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/validate-cfn-lint.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/validate-cfn-lint.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Mechanical change: heading levels are shifted under the template sections; links are written as absolute URLs of the official pages; non-breaking spaces are written as spaces; the wording is unchanged.

## Related

- [README](./README.md)
- [Pass multiple runtime arguments when debugging with AWS SAM](./serverless-sam-cli-using-debugging-additional-arguments.md)
- [Locally debug functions with AWS SAM](./serverless-sam-cli-using-debugging.md)
