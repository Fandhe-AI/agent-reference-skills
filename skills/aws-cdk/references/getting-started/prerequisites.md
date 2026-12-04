---
source: https://docs.aws.amazon.com/cdk/v2/guide/prerequisites.html
---

# AWS CDK prerequisites

## Signature / Usage

Complete all prerequisites before getting started with the AWS Cloud Development Kit (AWS CDK).

### Sign up for an AWS account

To get started with AWS, you need an AWS account. For information about creating an AWS account, see [Getting started with an AWS account](https://docs.aws.amazon.com/accounts/latest/reference/getting-started.html) in the *AWS Account Management Reference Guide*.

### Install and configure the AWS CLI

When you develop AWS CDK applications on your local machine, you will use the AWS Cloud Development Kit (AWS CDK) Command Line Interface (CLI) to interact with AWS, such as deploying applications to provision your AWS resources. To interact with AWS outside of the AWS Management Console, you must configure security credentials on your local machine. To do this, we recommend that you install and use the AWS Command Line Interface (AWS CLI).

For instructions on installing the AWS CLI, see [Install or update to the latest version of the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html) in the *AWS Command Line Interface User Guide*.

How you configure security credentials will depend on how you or your organization manages users. For instructions, see [Authentication and access credentials](https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-authentication.html) in the *AWS Command Line Interface User Guide*.

After installing and configuring the AWS CLI, you should have the following:
- The AWS CLI installed on your local machine.
- Credentials configured in a `config` on your local machine using the AWS CLI.

### Install Node.js and programming language prerequisites

All AWS CDK developers, regardless of the supported programming language that you will use, require [Node.js](https://nodejs.org/en/download/) 22.x or later. All supported programming languages use the same backend, which runs on Node.js. We recommend a version in [active long-term support](https://nodejs.org/en/about/releases/).

For more information on supported Node.js versions, see [Supported Node versions](https://docs.aws.amazon.com/cdk/v2/guide/node-versions.html).

Other programming language prerequisites depend on the language that you will use to develop AWS CDK applications:

**Example**  
- *TypeScript*: TypeScript 3.8 or later (`npm -g install typescript`)
- *JavaScript*: No additional requirements
- *Python*: Python 3.9 or later including `pip` and `virtualenv`

**Third-party language deprecation**  
Each language version is only supported until it is EOL (End Of Life) and is subject to change with prior notice.

Snippet taken from https://docs.aws.amazon.com/cdk/v2/guide/work-with-cdk-typescript.html

```bash
$ npm install -g typescript
```

## Notes

- Source: https://docs.aws.amazon.com/cdk/v2/guide/prerequisites.html (Markdown twin https://docs.aws.amazon.com/cdk/v2/guide/prerequisites.md; retrieved 2026-12-02; guide Document history latest entry 2026-10-10)
- The Markdown twin flattened the language tabs of the "Example" list, so the language labels (TypeScript, JavaScript, Python) were restored in order; the Java, C# and Go entries were omitted as dropped languages (decision 2026-12-02).
- Snippet taken from https://docs.aws.amazon.com/cdk/v2/guide/work-with-cdk-typescript.html (retrieved 2026-12-02): the source page has no code, so the TypeScript install command from the "Work with the AWS CDK in TypeScript" page (see `work-with-cdk-typescript.md`) is shown here to illustrate the TypeScript prerequisite.
- Mechanical change (MD037): spaces just inside the emphasis markers (`* text*`) around the book titles were removed; the wording is unchanged.
- Omitted: the "Next steps" link to the getting-started page.
- Source inconsistency: the page requires Node.js 22.x or later, but the "Supported Node.js versions" page (https://docs.aws.amazon.com/cdk/v2/guide/node-versions.html, retrieved 2026-12-02) lists 20.x as supported until 2026-10-30; see `../versioning-and-stability/node-versions.md`.

## Related

- [getting-started](./README.md)
- [hello-world](./hello-world.md)
- [Getting started with the AWS CDK](../overview/getting-started.md)
