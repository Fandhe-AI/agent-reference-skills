---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/using-samcli-terraform.html
---

# Using the AWS SAM CLI with Terraform for local debugging and testing

## Signature / Usage

This topic covers how to use supported AWS Serverless Application Model Command Line Interface (AWS SAM CLI) commands with your Terraform projects and Terraform Cloud.

To provide feedback and submit feature requests, create a [GitHub Issue](https://github.com/aws/aws-sam-cli/issues/new?labels=area%2Fterraform).

### Local testing with sam local invoke

> [!NOTE]
> To use the AWS SAM CLI to test locally, you must have Docker installed and configured. For instructions, see [Installing Docker to use with the AWS SAM CLI](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/install-docker.html).

The following is an example of testing your Lambda Event Function locally by passing in an event:

Adapted (not in the official docs): the source Markdown twin wraps 2 placeholder values in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept. The stray `-` at the end of the command is removed.

```
$ sam local invoke --hook-name terraform hello_world_function -e events/event.json
```

To learn more about using this command, see [Introduction to testing with sam local invoke](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/using-sam-cli-local-invoke.html).

### Local testing with sam local start-api

To use `sam local start-api` with Terraform, run the following:

```
$ sam local start-api --hook-name terraform
```

The following is an example:

```
$ sam local start-api --hook-name terraform

Running Prepare Hook to prepare the current application
Executing prepare hook of hook "terraform"
Initializing Terraform application
...
Creating terraform plan and getting JSON output
....
Generating metadata file

Unresolvable attributes discovered in project, run terraform apply to resolve them.

Finished generating metadata file. Storing in...
Prepare hook completed and metadata file generated at: ...
Mounting HelloWorldFunction at http://127.0.0.1:3000/hello [GET]
Mounting None at http://127.0.0.1:3000/hello [POST]
You can now browse to the above endpoints to invoke your functions. You do not need to restart/reload SAM CLI while working on your functions, changes will be reflected instantly/automatically. If you
used sam build before running local commands, you will need to re-run sam build for the changes to be picked up. You only need to restart SAM CLI if you update your AWS SAM template
2023-06-26 13:21:20  * Running on http://127.0.0.1:3000/ (Press CTRL+C to quit)
```

To learn more about this command, see [Introduction to testing with sam local start-api](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/using-sam-cli-local-start-api.html).

#### Lambda Event Functions that use Lambda authorizers

For Lambda functions configured to use Lambda authorizers, the AWS SAM CLI will automatically invoke your Lambda authorizer before invoking your Lambda function endpoint.
- To learn more about this feature in the AWS SAM CLI, see [Lambda Event Functions that use Lambda authorizers](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/using-sam-cli-local-start-api.html#using-sam-cli-local-start-api-authorizers).
- For more information on using Lambda authorizers in Terraform, see [Resource: aws\_api\_gateway\_authorizer](https://registry.terraform.io/providers/hashicorp/aws/latest/docs/resources/api_gateway_authorizer#example-usage) in the *Terraform registry*.

### Local testing with sam local start-lambda

The following is an example of testing your Lambda function locally with the AWS Command Line Interface (AWS CLI):

1. Use the AWS SAM CLI to create a local testing environment:

   Adapted (not in the official docs): the source Markdown twin wraps 1 placeholder value in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

   ```
   $ sam local start-lambda --hook-name terraform hello_world_function
   ```

1. Use the AWS CLI to invoke your function locally:

   Adapted (not in the official docs): the source Markdown twin wraps 2 placeholder values in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

   ```
   $ aws lambda invoke --function-name hello_world_function --endpoint-url http://127.0.0.1:3001/ response.json --cli-binary-format raw-in-base64-out --payload file://events/event.json
   ```

To learn more about this command, see [Introduction to testing with sam local start-lambda](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/using-sam-cli-local-start-lambda.html).

### Terraform limitations

The following are limitations when using the AWS SAM CLI with Terraform:
- Lambda functions linked to multiple layers.
- Terraform local variables that define links between resources.
- Referencing a Lambda function that hasn’t been created yet. This includes functions that are defined in the body attribute of the REST API resource.

To avoid these limitations, you can run `terraform apply` when a new resource is added.

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/using-samcli-terraform.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/using-samcli-terraform.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Mechanical change: heading levels are shifted under the template sections; the **Topics** link lists are omitted; list markers `+` are written as `-` followed by one space; callouts are written as GitHub alerts; links are written as absolute URLs of the official pages; non-breaking spaces are written as spaces; trailing spaces in the code are removed; the wording is unchanged.
- Adapted from the official docs: the source Markdown twin wraps 5 placeholder values in the code on this page in double curly braces; only the braces were removed, leaving the values unchanged.
- Adapted from the official docs: the source command ends with a separate `-`; https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-cli-command-reference-sam-local-invoke.html (retrieved 2026-12-24) lists one argument, the resource ID, which the command already has.
- https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-cli-command-reference-sam-local-start-lambda.html (retrieved 2026-12-24) shows only `<options>` in the usage of `sam local start-lambda`, but the command also accepts optional function logical IDs, as in the example on this page: https://github.com/aws/aws-sam-cli/blob/v1.176.0/samcli/commands/local/start_lambda/cli.py declares the argument `function_logical_ids`.

## Related

- [README](./README.md)
- [Getting started with Terraform support for AWS SAM CLI](./gs-terraform-support.md)
- [Using the AWS SAM CLI with Serverless.tf for local debugging and testing](./using-samcli-serverlesstf.md)
