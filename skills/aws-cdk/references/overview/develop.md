---
source: https://docs.aws.amazon.com/cdk/v2/guide/develop.html
---

# Developing AWS CDK applications

## Signature / Usage

Manage your infrastructure on AWS by developing applications using the AWS Cloud Development Kit (AWS CDK).

### Prerequisites

Before you can start developing applications, complete all set up steps in [Getting started with the AWS CDK](https://docs.aws.amazon.com/cdk/v2/guide/getting-started.html).

### Developing AWS CDK applications overview

At a high-level, developing CDK applications involves the following steps:

1. **Create a CDK project** – A CDK [project](https://docs.aws.amazon.com/cdk/v2/guide/projects.html) consists of the files and folders that store and organize your CDK code.

1. **Create a CDK app** – Within a CDK project, you use the `App` construct to define a CDK [application](https://docs.aws.amazon.com/cdk/v2/guide/apps.html).

1. **Create a CDK stack** – Within the scope of your CDK app, you define one or more CDK [stacks](https://docs.aws.amazon.com/cdk/v2/guide/stacks.html).

1. **Define your infrastructure** – Within the scope of a CDK stack, you use [constructs](https://docs.aws.amazon.com/cdk/v2/guide/constructs.html) from the AWS Construct Library to define the AWS resources and properties that will become your infrastructure. Using a general-purpose programming [language](https://docs.aws.amazon.com/cdk/v2/guide/languages.html) of your choice, you can use logic, such as conditional statements and loops, to define your infrastructure based on certain conditions.

### Get started with developing CDK applications

To get started, you can use the AWS CDK Command Line Interface (AWS CDK CLI) `cdk init` command. Provide the `--language` option to specify the programming language to use. This command creates a starting CDK project and imports the main AWS Construct Library and core modules.

Snippet taken from https://docs.aws.amazon.com/cdk/v2/guide/cli.html

```
mkdir my-cdk-app
cd my-cdk-app
cdk init <TEMPLATE> --language <LANGUAGE>
```

### Import and use the AWS CDK Library

After you create a CDK project, import and use constructs from the AWS CDK Library to begin defining your infrastructure. For instructions, see [Work with the AWS CDK library](https://docs.aws.amazon.com/cdk/v2/guide/work-with.html).

### Next steps

When ready to deploy your application, use the CDK CLI `cdk deploy` command. For instructions, see [Deploy AWS CDK applications](https://docs.aws.amazon.com/cdk/v2/guide/deploy.html).

## Notes

- Source: https://docs.aws.amazon.com/cdk/v2/guide/develop.html (Markdown twin https://docs.aws.amazon.com/cdk/v2/guide/develop.md; retrieved 2026-12-02; guide Document history latest entry 2026-10-10)
- Snippet taken from https://docs.aws.amazon.com/cdk/v2/guide/cli.html (retrieved 2026-12-02): the source page has no code, so the `cdk init` command of the "AWS CDK CLI" page (see `cli.md`) is shown here, because this page describes `cdk init` with the `--language` option.

## Related

- [overview](./README.md)
- [Learn AWS CDK core concepts](./core-concepts.md)
- [Deploying AWS CDK applications](./deploy.md)
