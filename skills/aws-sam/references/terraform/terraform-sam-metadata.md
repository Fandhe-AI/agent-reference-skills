---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/terraform-sam-metadata.html
---

# sam metadata resource

## Signature / Usage

This page contains reference information for the **sam metadata resource** resource type used with Terraform projects.
- For an introduction to using the AWS Serverless Application Model Command Line Interface (AWS SAM CLI) with Terraform, see [What is AWS SAM CLI support for Terraform?](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/terraform-support.html#what-is-terraform-support).
- To use the AWS SAM CLI with Terraform, see [Using the AWS SAM CLI with Terraform for local debugging and testing](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/using-samcli-terraform.html).

### Examples

#### sam metadata resource referencing a Lambda Event Function using the ZIP package type

Adapted (not in the official docs): `resource_name` is `aws_lambda_function.tf_lambda_func`, the address of the function that the example defines.

```hcl
# Lambda function resource
resource "aws_lambda_function" "tf_lambda_func" {
  filename = "${path.module}/python/hello-world.zip"
  handler = "index.lambda_handler"
  runtime = "python3.8"
  function_name = "function_example"
  role = aws_iam_role.iam_for_lambda.arn
  depends_on = [
    null_resource.build_lambda_function # function build logic
  ]
}

# sam metadata resource
resource "null_resource" "sam_metadata_function_example" {
  triggers = {
    resource_name = "aws_lambda_function.tf_lambda_func"
    resource_type = "ZIP_LAMBDA_FUNCTION"
    original_source_code = "${path.module}/python"
    built_output_path = "${path.module}/building/function_example"
  }
  depends_on = [
    null_resource.build_lambda_function # function build logic
  ]
}
```

#### sam metadata resource referencing a Lambda Event Function using the image package type

Adapted (not in the official docs): the missing closing quotation mark after `sam_metadata_function` is added.

```hcl
resource "null_resource" "sam_metadata_function" {
  triggers = {
    resource_name = "aws_lambda_function.image_function"
    resource_type = "IMAGE_LAMBDA_FUNCTION"
    docker_context = local.lambda_src_path
    docker_file = "Dockerfile"
    docker_build_args = jsonencode(var.build_args)
    docker_tag = "latest"
  }
}
```

#### sam metadata resource referencing a Lambda layer

Adapted (not in the official docs): `layer_build_path` is written as `local.layer_build_path`, in the same way as `local.layer_src`.

```hcl
resource "null_resource" "sam_metadata_layer1" {
  triggers = {
    resource_name = "aws_lambda_layer_version.layer"
    resource_type = "LAMBDA_LAYER"
    original_source_code = local.layer_src
    built_output_path = "${path.module}/${local.layer_build_path}"
  }
  depends_on = [null_resource.layer_build]
}
```

## Options / Props

| Argument | Description |
| --- | --- |
| built\_output\_path | The path to your AWS Lambda Event Function's built artifacts. |
| docker\_build\_args | Decoded string of the Docker build arguments JSON object. This argument is optional. |
| docker\_context | The path to the directory containing the Docker image build context. |
| docker\_file | The path to the Docker file. This path is relative to the `docker_context` path.<br />This argument is optional. Default value is `Dockerfile`. |
| docker\_tag | The value of the created Docker image tag. This value is optional. |
| depends\_on | The path to the building resource for your Lambda function or layer. To learn more, see [The **depends\_on** argument](https://developer.hashicorp.com/terraform/language/meta-arguments/depends_on) in the Terraform registry. |
| original\_source\_code | The path to where your Lambda function is defined. This value can be a string, array of strings, or a decoded JSON object as a string.<br />- For string arrays, only the first value is used since multiple code paths are not supported. <br />- For JSON objects, the `source_code_property` must also be defined.  |
| resource\_name | The Lambda function name. |
| resource\_type | The format of your Lambda function package type. Accepted values are:<br />- `IMAGE_LAMBDA_FUNCTION` <br />- `LAMBDA_LAYER` <br />- `ZIP_LAMBDA_FUNCTION`  |
| source\_code\_property | The path to the Lambda resource code in the JSON object. Define this property when original\_source\_code is a JSON object. |

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/terraform-sam-metadata.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/terraform-sam-metadata.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Mechanical change: heading levels are shifted under the template sections; the **Topics** link lists are omitted; the "Arguments" section is moved under Options / Props; list markers `+` are written as `-` followed by one space; links are written as absolute URLs of the official pages; non-breaking spaces are written as spaces; the language label of the Terraform code blocks is `hcl` instead of `python.py`; the wording is unchanged.
- Adapted from the official docs: the source leaves out the closing quotation mark of the resource name in the image example, and refers to `layer_build_path` without `local.` or `var.` in the layer example; https://developer.hashicorp.com/terraform/language/expressions/references (retrieved 2026-12-24) lists `local.<NAME>` for local values.
- Adapted from the official docs: in the ZIP example, the source sets `resource_name` to `aws_lambda_function.function_example`, but the example names the resource `tf_lambda_func` (`function_example` is its `function_name`); the same Terraform page gives `<RESOURCE TYPE>.<NAME>` as the form of a resource reference.
- Deprecated: https://docs.aws.amazon.com/lambda/latest/dg/runtime-support-policy.html (retrieved 2026-12-24) states "| Python 3.8 |  python3.8  | Amazon Linux 2 |  Oct 14, 2024  |  Jul 29, 2027  |  Aug 31, 2027  |" in its "Deprecated runtimes" table; `python3.8` is used in one example on this page.

## Related

- [README](./README.md)
- [Getting started with Terraform support for AWS SAM CLI](./gs-terraform-support.md)
- [AWS SAM CLI Terraform support](./terraform-support.md)
