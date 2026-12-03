---
source: https://docs.aws.amazon.com/sdkref/latest/guide/file-location.html
---

# Finding and changing the location of the shared `config` and `credentials` files of AWS SDKs and tools

## Signature / Usage

The shared AWS `config` and `credentials` files are plaintext files that hold configuration information for the AWS SDKs and tools. The files reside locally in your environment and used automatically by SDK code or by AWS CLI commands that you run in that environment. For example, on your own computer or when developing on an Amazon Elastic Compute Cloud instance.

When the SDK or tool runs, it checks for these files and loads any available configuration settings. If the files do not exist, the SDK or tool loads no settings from them. The SDK does not guarantee that it creates them; create them yourself or by an explicit operation such as `aws configure`.

By default, the files are in a folder named `.aws` that is placed in your `home` or user folder.

| Operating system | Default location and name of files |
| --- | --- |
| Linux and macOS | `~/.aws/config`<br />`~/.aws/credentials` |
| Windows | `%USERPROFILE%\.aws\config`<br />`%USERPROFILE%\.aws\credentials` |

### Home directory resolution

`~` is only used for home directory resolution when it:
- Starts the path
- Is followed immediately by `/` or a platform specific separator. On windows, `~/` and `~\` both resolve to the home directory.

When determining the home directory, the following variables are checked:
- (All platforms) The `HOME` environment variable
- (Windows platforms) The `USERPROFILE` environment variable
- (Windows platforms) The concatenation of `HOMEDRIVE` and `HOMEPATH` environment variables (`$HOMEDRIVE$HOMEPATH`)
- (Optional per SDK or tool) An SDK or tool-specific home path resolution function or variable

When possible, if a user's home directory is specified at the start of the path (for example, `~username/`), it is resolved to the requested user name's home directory (for example, `/home/username/.aws/config`).

### Change the default location of these files

You can use any of the following to override where these files are loaded from by the SDK or tool.

#### Use environment variables

The following environment variables can be set to change the location or name of these files from the default to a custom value:
- `config` file environment variable: **`AWS_CONFIG_FILE`**
- `credentials` file environment variable: **`AWS_SHARED_CREDENTIALS_FILE`**

##### Linux/macOS

You can specify an alternate location by running the following [export](https://linuxconfig.org/learning-linux-commands-export) commands on Linux or macOS.

```
$ export AWS_CONFIG_FILE=/some/file/path/on/the/system/config-file-name
$ export AWS_SHARED_CREDENTIALS_FILE=/some/other/file/path/on/the/system/credentials-file-name
```

##### Windows

You can specify an alternate location by running the following [setx](https://docs.microsoft.com/windows-server/administration/windows-commands/setx) commands on Windows.

```
C:\> setx AWS_CONFIG_FILE c:\some\file\path\on\the\system\config-file-name
C:\> setx AWS_SHARED_CREDENTIALS_FILE c:\some\other\file\path\on\the\system\credentials-file-name
```

For more information on configuring your system using environment variables, see [Using environment variables to globally configure AWS SDKs and tools](https://docs.aws.amazon.com/sdkref/latest/guide/environment-variables.html).

#### Use JVM system properties

Adapted (not in the official docs): the `aws.sharedCredentialsFile` label below is corrected from "environment variable" to "JVM system property".

For the SDK for Kotlin running on the JVM and for SDK for Java 2.x, you can set the following JVM system properties to change the location or name of these files from the default to a custom value:
- `config` file JVM system property: **`aws.configFile`**
- `credentials` file JVM system property: **`aws.sharedCredentialsFile`**

For instructions on how to set JVM system properties, see [How to set JVM system properties](https://docs.aws.amazon.com/sdkref/latest/guide/jvm-system-properties.html#jvm-sys-props-set). The SDK for Java 1.x does not support these system properties.

## Notes

- Source: https://docs.aws.amazon.com/sdkref/latest/guide/file-location.html (Markdown twin https://docs.aws.amazon.com/sdkref/latest/guide/file-location.md; retrieved 2026-12-02; guide Document history latest entry 2026-08-14)
- Mechanical change: heading levels are shifted under the template sections, list markers and link-text spacing are normalized to satisfy markdownlint, and trailing whitespace is removed; the text is unchanged.
- Mechanical change: the source's tabbed sections are written as headings (the separator lines `------` and the tab markers are removed); the text under each tab is unchanged.
- Corrected from the official docs: the `aws.sharedCredentialsFile` line in the JVM system properties list is labeled "environment variable" in the source, but it is a JVM system property (the environment variable is `AWS_SHARED_CREDENTIALS_FILE`).
- Corrected from the official docs: the source says a basic file is automatically created by the SDK or tool when the files do not exist. Reading and creating are different: loading does not create the files, and creating them needs an explicit operation such as `aws configure`.

## Related

- [sdkref](./README.md)
- [Using shared `config` and `credentials` files to globally configure AWS SDKs and tools](./file-format.md)
- [Using environment variables to globally configure AWS SDKs and tools](./environment-variables.md)
- [Configuration and credential file settings in the AWS CLI](../configure-the-aws-cli/cli-configure-files.md)
