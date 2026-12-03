---
source: https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-using.html
---

# Using the AWS CLI

## Signature / Usage

This section provides a comprehensive overview of the general use, common features, and options available in the AWS Command Line Interface (AWS CLI), going beyond the details covered in the Configuration [Using endpoints in the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-endpoints.html) section. 

This guide delves into the fundamental aspects of writing AWS CLI commands, including their basic structure, formatting, and filtering capabilities. By understanding these core elements, you'll be able to construct commands that precisely target the resources and actions you require, without the need to navigate complex web-based consoles.

Additionally, this highlights the help content and documentation available for the AWS CLI. From the built-in command line help to the comprehensive [AWS CLI version 2 reference guide](https://docs.aws.amazon.com/cli/latest/reference/), you'll have access to information to assist you in exploring the features and capabilities of the AWS CLI. 

For AWS service specific examples and use cases, see [Examples for the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-code-examples.html) or the [AWS CLI version 2 reference guide](https://docs.aws.amazon.com/cli/latest/reference/). These provide command specific information and demonstrate examples on how to leverage the AWS CLI for various AWS services.

> [!NOTE]
> By default, the AWS CLI sends requests to AWS services by using HTTPS on TCP port 443. To ensure successful use of the AWS CLI, you must be able to make outbound connections on this port.

### Examples for the AWS CLI

This chapter provides a collection of examples that show you how to use the AWS Command Line Interface (AWS CLI) with AWS services.

**The AWS CLI has the following types of examples in this guide:**
- **[Guided command examples](https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-services.html)** - Guided command examples for the AWS CLI User Guide on how to use the AWS CLI with some AWS services. These are often more detailed examples than the examples from the [AWS CLI version 2 reference guide](https://docs.aws.amazon.com/cli/latest/reference/index.html).
- **[AWS CLI command examples](https://docs.aws.amazon.com/cli/latest/userguide/cli_code_examples.html)** - Open source command examples that are also available in the [AWS CLI version 2 reference guide](https://docs.aws.amazon.com/cli/latest/reference/index.html). Command examples are hosted in the [AWS CLI](https://github.com/aws/aws-cli/tree/develop/awscli/examples) repository on *GitHub*.
- **[AWS CLI using Bash scripting code examples](https://docs.aws.amazon.com/cli/latest/userguide/bash_code_examples.html)** - Open source bash scripting examples. Bash scripting examples are hosted in the [AWS Code Examples Repository](https://github.com/awsdocs/aws-doc-sdk-examples) on *GitHub*.

Snippet taken from https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-welcome.html

```
$ aws --version
aws-cli/2.27.41 Python/3.11.6 Linux/5.10.205-195.807.amzn2.x86_64 botocore/1.18.6
```

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-using.html (Markdown twin https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-using.md; retrieved 2026-12-02; guide Document history latest entry 2025-03-20)
- Mechanical change: the source's bold callout labels (Note, Important, Warning) are written as GitHub alerts (`> [!NOTE]` etc.); the text is unchanged.
- Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-code-examples.html (Markdown twin https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-code-examples.md; retrieved 2026-12-02; guide Document history latest entry 2025-03-20): merged as "Examples for the AWS CLI" (decision 2026-12-02). The "Example feedback" paragraph (a request for feedback) is omitted.
- Snippet taken from https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-welcome.html (retrieved 2026-12-02): the source page has no code; the version check is the simplest command to run before using the commands described in this section.

## Related

- [overview](./README.md)
- [Authentication and access credentials for the AWS CLI](./cli-chap-authentication.md)
- [Migration guide for the AWS CLI version 2](./cliv2-migration.md)
