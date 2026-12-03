---
source: https://docs.aws.amazon.com/sdkref/latest/guide/environment-variables.html
---

# Using environment variables to globally configure AWS SDKs and tools

## Signature / Usage

Environment variables provide another way to specify configuration options and credentials when using AWS SDKs and tools. Environment variables can be useful for scripting or temporarily setting a named profile as the default. For the list of environment variables supported by most SDKs, see [Environment variables list](https://docs.aws.amazon.com/sdkref/latest/guide/settings-reference.html#EVarSettings).

**Precedence of options**
- If you specify a setting by using its environment variable, it overrides any value loaded from a profile in the shared AWS `config` and `credentials` files.
- If you specify a setting by using a parameter on the AWS CLI command line, it overrides any value from either the corresponding environment variable or a profile in the configuration file.

### How to set environment variables

The following examples show how you can configure environment variables for the default user.

#### Linux, macOS, or Unix

```
$ export AWS_ACCESS_KEY_ID={{AKIAIOSFODNN7EXAMPLE}}
$ export AWS_SECRET_ACCESS_KEY={{wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY}}
$ export AWS_SESSION_TOKEN={{AQoEXAMPLEH4aoAH0gNCAPy...truncated...zrkuWJOgQs8IZZaIv2BXIa2R4Olgk}}
$ export AWS_REGION={{us-west-2}}
```

Setting the environment variable changes the value used until the end of your shell session, or until you set the variable to a different value. You can make the variables persistent across future sessions by setting them in your shell's startup script.

#### Windows Command Prompt

```
C:\> setx AWS_ACCESS_KEY_ID {{AKIAIOSFODNN7EXAMPLE}}
C:\> setx AWS_SECRET_ACCESS_KEY {{wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY}}
C:\> setx AWS_SESSION_TOKEN {{AQoEXAMPLEH4aoAH0gNCAPy...truncated...zrkuWJOgQs8IZZaIv2BXIa2R4Olgk}}
C:\> setx AWS_REGION {{us-west-2}}
```

Using [`set`](https://docs.microsoft.com/en-us/windows-server/administration/windows-commands/set_1) to set an environment variable changes the value used until the end of the current Command Prompt session, or until you set the variable to a different value. Using [`setx`](https://docs.microsoft.com/en-us/windows-server/administration/windows-commands/setx) to set an environment variable changes the value used in Command Prompt sessions that you create after running the command. It does ***not*** affect the current Command Prompt session or other command shells that are already running at the time you run the command. To also set the variable in the current session, use `set` as well.

### Serverless environment variable setup

If you use a serverless architecture for development, you have other options for setting environment variables. Depending on your container, you can use different strategies for code running in those containers to see and access environment variables, similar to non-cloud environments.

For example, with AWS Lambda, you can directly set environment variables. For details, see [Using AWS Lambda environment variables](https://docs.aws.amazon.com/lambda/latest/dg/configuration-envvars.html) in the *AWS Lambda Developer Guide*.

In Serverless Framework, you can often set SDK environment variables in the `serverless.yml` file under the provider key under the environment setting. For information on the `serverless.yml` file, see [General function settings](https://www.serverless.com/framework/docs/providers/aws/guide/serverless.yml#general-function-settings) in the Serverless Framework documentation.

Regardless of which mechanism you use to set container environment variables, there are some that are reserved by the container, such as those documented for Lambda at [Defined runtime environment variables](https://docs.aws.amazon.com/lambda/latest/dg/configuration-envvars.html#configuration-envvars-runtime). Always consult the official documentation for the container that you're using to determine how environment variables are treated and whether there are any restrictions.

## Notes

- Source: https://docs.aws.amazon.com/sdkref/latest/guide/environment-variables.html (Markdown twin https://docs.aws.amazon.com/sdkref/latest/guide/environment-variables.md; retrieved 2026-12-02; guide Document history latest entry 2026-08-14)
- Dropped languages: PowerShell (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- Mechanical change: heading levels are shifted under the template sections, list markers and link-text spacing are normalized to satisfy markdownlint, and trailing whitespace is removed; the text is unchanged.
- Mechanical change: the source's tabbed sections are written as headings (the separator lines `------` and the tab markers are removed); the text under each tab is unchanged.
- The access key IDs, secret keys, session tokens and account IDs in the examples are the AWS documentation example values (`AKIAIOSFODNN7EXAMPLE`, `wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY`, `123456789012` etc.); replace them with your own, and do not commit real credentials.
- Corrected from the official docs: the source says `setx` changes the value in the current Command Prompt session; it does not. Use `set` for the current session and `setx` for sessions started afterwards.

## Related

- [sdkref](./README.md)
- [Using shared `config` and `credentials` files to globally configure AWS SDKs and tools](./file-format.md)
- [Finding and changing the location of the shared `config` and `credentials` files of AWS SDKs and tools](./file-location.md)
- [Authentication and access using AWS SDKs and tools](./access.md)
- [Configuring environment variables for the AWS CLI](../configure-the-aws-cli/cli-configure-envvars.md)
