---
source: https://docs.aws.amazon.com/lambda/latest/dg/governance-config.html
---

# Implement preventative controls for Lambda with AWS Config

## Signature / Usage

It is essential to ensure compliance in your serverless applications as early in the development process as possible. In this topic, we cover how to implement preventative controls using [AWS Config](https://docs.aws.amazon.com/config/latest/developerguide/WhatIsConfig.html). With AWS Config, you can implement compliance checks earlier in the development process and implement the same controls in your CI/CD pipelines. This also standardizes your controls in a centrally managed repository of rules so that you can apply your controls consistently across your AWS accounts.

For example, suppose your compliance administrators defined a requirement to ensure that all Lambda functions include AWS X-Ray tracing. With AWS Config's proactive mode, you can run compliance checks on your Lambda function resources before deployment, reducing the risk of deploying improperly configured Lambda functions and saving developers time by giving them faster feedback on infrastructure as code templates. The following is a visualization of the flow for preventative controls with AWS Config:

Consider a requirement that all Lambda functions must have tracing enabled. In response, the platform team identifies the need for a specific AWS Config rule to run proactively across all accounts. This rule flags any Lambda function that lacks a configured X-Ray tracing configuration as a non-compliant resource. The team develops a rule, packages it in a [conformance pack](https://docs.aws.amazon.com/config/latest/developerguide/conformance-packs.html), and deploys the conformance pack across all AWS accounts to ensure that all accounts in the organization uniformly apply these controls. You can write the rule in AWS CloudFormation Guard 2.x.x syntax, which takes the following form:

```
rule name when condition { assertion }
```

 The platform team takes further action by mandating that every AWS CloudFormation deployment invokes a pre-create/update [hook](https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/hooks-structure.html). They assume full responsibility for developing this hook and configuring the pipeline, strengthening the centralized control of compliance rules and sustaining their consistent application across all deployments. To develop, package, and register a hook, see [Developing AWS CloudFormation Hooks](https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/hooks-develop.html) in the CloudFormation Command Line Interface (CFN-CLI) documentation. You can use the [CloudFormation CLI](https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/initiating-hooks-project-python.html) to create the hook project:

```
cfn init
```

This command asks you for some basic information about your hook project and creates a project with following files in it:

```
README.md
{{<hook-name>}}.json
rpdk.log
src/handler.py
template.yml
hook-role.yaml
```

As a hook developer, you need to add the desired target resource type in the `<hook-name>.json` configuration file. In the configuration below, a hook is configured to execute before any Lambda function is created using CloudFormation. You can add similar handlers for `preUpdate` and `preDelete` actions as well.

```
    "handlers": {
        "preCreate": {
            "targetNames": [
                "AWS::Lambda::Function"
            ],
            "permissions": []
        }
    }
```

You also need to ensure that the CloudFormation hook has appropriate permissions to call the AWS Config APIs. You can do that by updating the role definition file named `hook-role.yaml`. The role definition file has the following trust policy by default, which allows CloudFormation to assume the role.

Adapted (not in the official docs): added the `Action: sts:AssumeRole` line, which a trust policy statement requires.

```yaml
      AssumeRolePolicyDocument:
        Version: '2012-10-17'
        Statement:
          - Effect: Allow
            Principal:
              Service:
                - hooks.cloudformation.amazonaws.com
                - resources.cloudformation.amazonaws.com
            Action: sts:AssumeRole
```

To allow this hook to call config APIs, you must add following permissions to the Policy statement. Then you submit the hook project using the `cfn submit` command, where CloudFormation creates a role for you with the required permissions.

Adapted (not in the official docs): closed the unterminated string `"*` in the `Resource` line as `"*"`, and added `config:StartResourceEvaluation`, which the hook needs to call the API described below.

```yaml
      Policies:
        - PolicyName: HookTypePolicy
          PolicyDocument:
            Version: '2012-10-17'
            Statement:
              - Effect: Allow
                Action:
                  - "config:Describe*"
                  - "config:Get*"
                  - "config:List*"
                  - "config:SelectResourceConfig"
                  - "config:StartResourceEvaluation"
                Resource: "*"
```

Next, you need to write a Lambda function in a `src/handler.py` file. Within this file, you find methods named `preCreate`, `preUpdate`, and `preDelete` already created when you initiated the project. You aim to write a common, reusable function that calls the AWS Config `StartResourceEvaluation` API in proactive mode using the AWS SDK for Python (Boto3). This API call takes resource properties as input and evaluates the resource against the rule definition.

After this step you can register the hook and configure it to listen to all AWS Lambda function creation events.

 A developer prepares the infrastructure as code (IaC) template for a serverless microservice using Lambda. This preparation includes adherence to internal standards, followed by locally testing and committing the template to the repository. Here's an example IaC template:

Adapted (not in the official docs): indented everything below `MyLambdaFunction:` by two more spaces so that `Type` and `Properties` are children of the resource.

```yaml
  MyLambdaFunction:
    Type: 'AWS::Lambda::Function'
    Properties:
      Handler: index.handler
      Role: !GetAtt LambdaExecutionRole.Arn
      FunctionName: MyLambdaFunction
      Code:
        ZipFile: |
          import json

          def handler(event, context):
              return {
                  'statusCode': 200,
                  'body': json.dumps('Hello World!')
              }
      Runtime: python3.14
      TracingConfig:
          Mode: PassThrough
      MemorySize: 256
      Timeout: 10
```

As part of the CI/CD process, when the CloudFormation template is deployed, the CloudFormation service invokes the pre-create/update hook right before provisioning `AWS::Lambda::Function` resource type. The hook uses AWS Config rules running in proactive mode to verify that the Lambda function configuration includes the mandated tracing configuration. The response from the hook determines the next step.

If compliant, the hook signals success, and CloudFormation proceeds to provision the resources. If not, the CloudFormation stack deployment fails, the pipeline comes to an immediate halt, and the system records the details for subsequent review. Compliance notifications are sent to the relevant stakeholders.

You can find the hook success/fail information in the CloudFormation console:

If you have logs enabled for your CloudFormation hook, you can capture the hook evaluation result. Here is a sample log for a hook with a failed status, indicating that the Lambda function does not have X-Ray enabled:

If the developer chooses to change the IaC to update `TracingConfig Mode` value to `Active` and redeploy, the hook executes successfully and the stack proceeds with creating the Lambda resource.

In this way, you can implement preventative controls with AWS Config in proactive mode when developing and deploying serverless resources in your AWS accounts. By integrating AWS Config rules into the CI/CD pipeline, you can identify and optionally block non-compliant resource deployments, such as Lambda functions that lack an active tracing configuration. This ensures that only resources that comply with the latest governance policies are deployed into your AWS environments.

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/governance-config.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/governance-config.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Omitted: 4 image(s) (figures and screenshots); sentences that refer to them are kept, and the figures are not reproduced.
- Adapted (not in the official docs): the `Resource: "*` line of the `hook-role.yaml` policy was closed as `Resource: "*"`, and the `MyLambdaFunction` template was re-indented so that `Type` and `Properties` are children of the resource.
- The `Resource: "*"` in the `hook-role.yaml` policy is the wildcard of the source example; the resource types of each AWS Config action are listed in https://docs.aws.amazon.com/service-authorization/latest/reference/list_awsconfig.html.
- Adapted (not in the official docs): the trust policy gained `Action: sts:AssumeRole` because https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_action.html (retrieved 2026-12-08) states that "Statements must include either an `Action` or `NotAction` element"; the permissions policy gained `config:StartResourceEvaluation` because the page has the hook call the AWS Config `StartResourceEvaluation` API, and https://docs.aws.amazon.com/service-authorization/latest/reference/list_awsconfig.html (retrieved 2026-12-08) lists `config:StartResourceEvaluation` as the permission for that API.
- Omitted: the sample Guard rule (`lambda_tracing_check`) and the sentence that introduces it, because the rule checks `tracingConfig.mode` only `when configuration.tracingConfig exists`, so a function without `tracingConfig` is skipped instead of being flagged, which does not meet the stated requirement that all Lambda functions have tracing enabled.
- Omitted: the two Python code blocks (`validate_lambda_tracing_config` and `pre_create_handler`) and the sentence that introduces the second one, because they read the Boto3 responses (dictionaries) as attributes (`eval_response.ResourceEvaluationId`, `compliance_response.EvaluationResults[0].ComplianceType`) and pass arguments to `LOG.info` without format specifiers; making them work would need steps that are not in the source (decision 2026-12-06).
- Distance: the CloudFormation templates and AWS SAM templates here are covered by the aws-cloudformation skill; for Google Cloud infrastructure as code see gcp-iac.

## Related

- [security-governance-and-compliance](./README.md)
- [governance-cloudformation-guard](./governance-cloudformation-guard.md)
- [governance-config-detection](./governance-config-detection.md)
