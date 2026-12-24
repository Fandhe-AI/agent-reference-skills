---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/using-sam-cli-configure.html
---

# Configuring the AWS SAM CLI

## Signature / Usage

One of the benefits of AWS SAM is that it optimizes a developer's time by removing repetitive tasks. AWS SAM CLI includes a configuration file named `samconfig` for this purpose. By default, no configuration to the AWS SAM CLI is needed, but you can update your configuration file to allow you to run commands with fewer parameters by allowing AWS SAM to instead reference your customized parameters in your configuration file. The examples in the following table show how you can optimize your commands:

| Original | Optimized with `samconfig` |
| --- | --- |
| **sam build --cached --parallel --use-container** | **sam build** |
| **sam local invoke --env-vars locals.json** | **sam local invoke** |
| **sam local start-api --env-vars locals.json --warm-containers EAGER** | **sam local start-api** |

The AWS SAM CLI provides a set of commands to help developers create, develop, and deploy serverless applications. Each of these commands is configurable with optional flags based on the preferences of the application and developer. For more information, see the [AWS SAM CLI content in GitHub](https://github.com/aws/aws-sam-cli)

The topics in this section show you how to create your [AWS SAM CLI configuration file](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-sam-cli-config.html) and customize its default settings to optimize development time for your serverless application.

### How to create your configuration file (the `samconfig` file)

The AWS SAM CLI configuration file (filename `samconfig`) is a text file that typically uses the TOML structure, but can also be in YAML. When using an AWS Quick Start Template, this file is created when you run the **sam init** command. You can update this file when you deploy an application using the **sam deploy --guided** command.

After the deployment is complete, the `samconfig` file contains a profile named `default` if you used the default values. When you rerun the **deploy** command, AWS SAM applies the stored configuration settings from this profile.

The benefit of the `samconfig` file is that AWS SAM stores configuration settings for any other commands available in addition to the deploy command. Beyond these values created at a new deploy, there are a number of attributes that you can set in the `samconfig` file that can simplify other aspects of the developer workflow with AWS SAM CLI.

### Configure project settings

You can specify project-specific settings, such as AWS SAM CLI command parameter values, in a configuration file to use with the AWS SAM CLI. For more information about this configuration file, see [AWS SAM CLI configuration file](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-sam-cli-config.html).

#### Using configuration files

Configuration files are structured by environment, command, and parameter value. For more information, see [Configuration file basics](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-sam-cli-config.html#serverless-sam-cli-config-basics).

**To configure a new environment**

1. Specify your new environment in your configuration file.

   The following is an example of specifying a new `prod` environment:

   *TOML*

   ```
   [prod.global.parameters]
   ```

   *YAML*

   ```yaml
   prod:
     global:
       parameters:
   ```

1. Specify parameter values as key-value pairs in the parameters section of the configuration file.

   The following is an example of specifying your application’s stack name for the `prod` environment.

   *TOML*

   ```
   [prod.global.parameters]
   stack_name = "prod-app"
   ```

   *YAML*

   ```yaml
   prod:
     global:
       parameters:
         stack_name: prod-app
   ```

1. Use the `--config-env` option to specify the environment to use.

   The following is an example:

   ```
   $ sam deploy --config-env "prod"
   ```

**To configure parameter values**

1. Specify the AWS SAM CLI command that you’d like to configure parameter values for. To configure parameter values for all AWS SAM CLI commands, use the `global` identifier.

   The following is an example of specifying parameter values for the `default` environment’s `sam deploy` command:

   *TOML*

   ```
   [default.deploy.parameters]
   confirm_changeset = true
   ```

   *YAML*

   ```yaml
   default:
     deploy:
       parameters:
         confirm_changeset: true
   ```

   The following is an example of specifying parameter values for all AWS SAM CLI commands in the `default` environment:

   *TOML*

   ```
   [default.global.parameters]
   stack_name = "sam-app"
   ```

   *YAML*

   ```yaml
   default:
     global:
       parameters:
         stack_name: sam-app
   ```

1. You can also specify parameter values and modify your configuration file through the AWS SAM CLI interactive flow.

   The following is an example of the `sam deploy --guided` interactive flow:

   Adapted (not in the official docs): the source Markdown twin wraps 9 placeholder values in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

   ```
   $ sam deploy --guided

   Configuring SAM deploy
   ======================

       Looking for config file [samconfig.toml] :  Found
       Reading default arguments  :  Success

       Setting default arguments for 'sam deploy'
       =========================================
       Stack Name [sam-app]: ENTER
       AWS Region [us-west-2]: ENTER
       #Shows you resources changes to be deployed and require a 'Y' to initiate deploy
       Confirm changes before deploy [Y/n]: n
       #SAM needs permission to be able to create roles to connect to the resources in your template
       Allow SAM CLI IAM role creation [Y/n]: ENTER
       #Preserves the state of previously provisioned resources when an operation fails
       Disable rollback [y/N]: ENTER
       HelloWorldFunction may not have authorization defined, Is this okay? [y/N]: y
       Save arguments to configuration file [Y/n]: ENTER
       SAM configuration file [samconfig.toml]: ENTER
       SAM configuration environment [default]: ENTER
   ```

For more information, see [Creating and modifying configuration files](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-sam-cli-config.html#serverless-sam-cli-config-using).

#### Examples

##### Basic TOML example

The following is an example of a `samconfig.toml` configuration file:

```
...
version = 0.1

[default]
[default.global]
[default.global.parameters]
stack_name = "sam-app"

[default.build.parameters]
cached = true
parallel = true

[default.deploy.parameters]
capabilities = "CAPABILITY_IAM"
confirm_changeset = true
resolve_s3 = true

[default.sync.parameters]
watch = true

[default.local_start_api.parameters]
warm_containers = "EAGER"

[prod]
[prod.sync]
[prod.sync.parameters]
watch = false
```

##### Basic YAML example

The following is an example of a `samconfig.yaml` configuration file:

Adapted (not in the official docs): `version 0.1` in the source is written as `version: 0.1`, as in the YAML example of https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-sam-cli-config.html.

```yaml
version: 0.1
default:
  global:
    parameters:
      stack_name: sam-app
  build:
    parameters:
      cached: true
      parallel: true
  deploy:
    parameters:
      capabilities: CAPABILITY_IAM
      confirm_changeset: true
      resolve_s3: true
  sync:
    parameters:
      watch: true
  local_start_api:
    parameters:
      warm_containers: EAGER
prod:
  sync:
    parameters:
      watch: false
```

### Configure credentials and basic settings

Use the AWS Command Line Interface (AWS CLI) to configure basic settings such as AWS credentials, default region name, and default output format. Once configured, you can use these settings with the AWS SAM CLI. To learn more, see the following from the *AWS Command Line Interface User Guide*:
- [Configuration basics](https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-quickstart.html)
- [Configuration and credential file settings](https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-files.html)
- [Named profiles for the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-profiles.html)
- [Using an IAM Identity Center enabled named profile](https://docs.aws.amazon.com/cli/latest/userguide/sso-using-profile.html)

For quick setup instructions, see [Step 2: Use the AWS CLI to configure AWS credentials](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/prerequisites.html#prerequisites-configure-credentials).

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/using-sam-cli-configure.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/using-sam-cli-configure.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Mechanical change: heading levels are shifted under the template sections; the source anchor tags are removed; the **Topics** link lists are omitted; list markers `+` are written as `-` followed by one space; the tabs are written as italic labels and the tab separator lines are removed; links are written as absolute URLs of the official pages; non-breaking spaces are written as spaces; trailing spaces in the code are removed; apart from the changes noted below, the wording is unchanged.
- Adapted from the official docs: the source Markdown twin wraps 9 placeholder values in the code on this page in double curly braces; only the braces were removed, leaving the values unchanged.
- Corrected from the official docs: the source says "sam build --cached --parallel --use-containers"; https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-cli-command-reference-sam-build.html (retrieved 2026-12-24) shows the option as `--use-container`.
- Corrected from the official docs: the source says "sam deploy -\\-guided"; the example of the interactive flow on the same page shows `sam deploy --guided`.
- Adapted from the official docs: the basic YAML example of the source has `version 0.1`; it is written as `version: 0.1`, as in https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-sam-cli-config.html (retrieved 2026-12-24).

## Related

- [README](./README.md)
- [AWS SAM CLI](./using-sam-cli.md)
- [AWS SAM CLI configuration file](../reference/serverless-sam-cli-config.md)
