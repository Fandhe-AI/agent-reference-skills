---
source: https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/runtime-update.html
---

# Updating Lambda runtimes for resource types and hooks

## Signature / Usage

AWS CloudFormation resource types and hooks are developed using CloudFormation CLI language plug-ins available for Go, Java, Python, and TypeScript. The language plug-ins eventually need to be updated in order to maintain compatibility.

You can update your runtime by modifying parameters in the `.rpdk-config` and `template.yml` files. These files are found in your resource provider or hooks package. We recommend that your CloudFormation resource types and hooks use supported [Lambda runtimes](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html).

### Upgrading the Python runtime

**Steps to upgrade to Python 3.11**Upgrade to Python 3.11

1. In the `.rpdk-config` file:
   - Change the `runtime` parameter to `python3.11`.
   - Change the `language` parameter to `python311`.

   The following is an example `.rpdk-config` file using the `python3.11` runtime:

   ```json
   {
       "artifact_type": "RESOURCE",
       "typeName": "AWS::EC2::Instance",
       "language": "python311",
       "runtime": "python3.11",
       "entrypoint": "aws_ec2_instance.handlers.resource",
       "testEntrypoint": "aws_ec2_instance.handlers.test_entrypoint",
       "settings": {
           "version": false,
           "subparser_name": null,
           "verbose": 0,
           "force": false,
           "type_name": null,
           "artifact_type": null,
           "endpoint_url": null,
           "region": null,
           "target_schemas": [],
           "profile": null,
           "use_docker": true,
           "no_docker": false,
           "protocolVersion": "2.0.0"
       }
   }
   ```

1. In the `template.yml` file:
   - In `TypeFunction` and `TestEntrypoint`, change the `Runtime` parameters to `python3.11`.

   The following is an example `template.yml` file using the `python3.11` runtime:

   ```yaml
   AWSTemplateFormatVersion: "2010-09-09"
   Transform: AWS::Serverless-2016-10-31
   Description: AWS SAM template for the AWS::EC2::Instance resource type

   Globals:
     Function:
       Timeout: 180  # docker start-up times can be long for SAM CLI
       MemorySize: 256

   Resources:
     TypeFunction:
       Type: AWS::Serverless::Function
       Properties:
         Handler: aws_ec2_instance.handlers.resource
         Runtime: python3.11
         CodeUri: build/

     TestEntrypoint:
       Type: AWS::Serverless::Function
       Properties:
         Handler: aws_ec2_instance.handlers.test_entrypoint
         Runtime: python3.11
         CodeUri: build/
   ```

### Upgrading the Node.js runtime

**Steps to upgrade to Node.js 18**Upgrade to Node.js 18

1. In the `.rpdk-config` file, change the `runtime` parameter to `nodejs18.x`.

   ```json
   {
       "artifact_type": "RESOURCE",
       "typeName": "Dynatrace::Environment::Metric",
       "language": "typescript",
       "runtime": "nodejs18.x",
       "entrypoint": "dist/Dynatrace-Environment-Metric/src/handlers.entrypoint",
       "testEntrypoint": "dist/Dynatrace-Environment-Metric/src/handlers.testEntrypoint",
       "settings": {
           "version": false,
           "subparser_name": null,
           "verbose": 0,
           "force": false,
           "type_name": null,
           "artifact_type": null,
           "endpoint_url": null,
           "region": null,
           "target_schemas": [],
           "useDocker": false,
           "protocolVersion": "2.0.0"
       },
       "contractSettings":{
           "typeConfiguration": {
               "configuration": {
                   "DynatraceAccess": {
                       "Token": "{{resolve:ssm-secure:/cfn/dynatrace/token:1}}",
                       "Endpoint": "{{resolve:ssm-secure:/cfn/dynatrace/endpoint:1}}"
                   }
               },
               "configurationAlias": "default"
           }
       }
   }
   ```

1. In the `template.yml` file:
   - In `TestEntrypoint` and `TypeFunction`, change the `Runtime` parameters to `nodejs18.x`.

   The following is an example `template.yml` file using the `nodejs18.x` runtime:

   ```yaml
   AWSTemplateFormatVersion: "2010-09-09"
   Transform: AWS::Serverless-2016-10-31
   Description: AWS SAM template for the Dynatrace::Environment::Metric resource type

   Globals:
     Function:
       Timeout: 180  # docker start-up times can be long for SAM CLI
       MemorySize: 256

   Resources:
     TestEntrypoint:
       Type: AWS::Serverless::Function
       Properties:
         Handler: dist/Dynatrace-Environment-Metric/src/handlers.testEntrypoint
         Runtime: nodejs18.x
         CodeUri: ./

     TypeFunction:
       Type: AWS::Serverless::Function
       Properties:
         Handler: dist/Dynatrace-Environment-Metric/src/handlers.entrypoint
         Runtime: nodejs18.x
         CodeUri: ./
   ```

## Notes

- Source: https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/runtime-update.html (Markdown twin https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/runtime-update.md; retrieved 2026-12-02; guide Document history latest entry 2023-12-08)
- Omitted: the `Upgrading the Java runtime` and `Upgrading the Go runtime` sections; aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only (decision 2026-12-02).
- Caution: the upgrade targets on this page (Python 3.11 and Node.js 18) are the ones the source shows (guide Document history latest entry 2023-12-08) and are kept as written. The Lambda Developer Guide lists Node.js 18 (`nodejs18.x`) as a deprecated runtime with the deprecation date Sep 1, 2025, block function create Jul 29, 2027, and block function update Aug 31, 2027 (https://docs.aws.amazon.com/lambda/latest/dg/runtime-support-policy.html, retrieved 2026-12-06), so `nodejs18.x` is not a safe upgrade target, and it lists Python 3.11 (`python3.11`) with the deprecation date Jun 30, 2027 (https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html, retrieved 2026-12-06). Before you change `runtime` / `Runtime`, check the current supported runtimes on that page; this guide does not state which newer runtimes each CloudFormation CLI language plug-in supports.
- `{{resolve:ssm-secure:...}}` in the code blocks is a CloudFormation dynamic reference that is resolved at run time and must be kept as written. Replace only the parameter names and values with your own.

## Related

- [extensions](./README.md)
- [What is the CloudFormation Command Line Interface (CFN-CLI)?](./what-is-cloudformation-cli.md)
- [Registering extensions](./resource-type-register.md)
