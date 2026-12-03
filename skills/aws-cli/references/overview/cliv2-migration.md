---
source: https://docs.aws.amazon.com/cli/latest/userguide/cliv2-migration.html
---

# Migration guide for the AWS CLI version 2

## Signature / Usage

This section contains instructions for updating the AWS CLI version 1 to AWS CLI version 2. The AWS CLI version 2 builds on AWS CLI version 1 and includes features and enhancements based on community feedback. The AWS CLI version 2 is the most recent major version of the AWS CLI and supports all of the latest features. Some features that were introduced in version 2 are not backported to version 1 and you must upgrade to access those features. 

To prevent unexpected issues, before you migrate to version 2, [learn about the differences between the versions](https://docs.aws.amazon.com/cli/latest/userguide/cliv2-migration-changes.html). The AWS CLI version 2 includes new features and changes that might require you to update your scripts or commands for backwards compatibility.

AWS CLI versions 1 and 2 use the same `aws` command name. If you have both versions installed, your computer uses the first one found in your search path. This could result in your `aws` command name calling your old AWS CLI version, even when you have the new one installed.

To update to the AWS CLI version 2, follow one of the below instructions:
- If you previously installed AWS CLI version 1, follow the instructions in [Installing AWS CLI version 2 from AWS CLI version 1](https://docs.aws.amazon.com/cli/latest/userguide/cliv2-migration-instructions.html).
- If you have not previously installed AWS CLI version 1, follow the instructions in [Getting started with the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-getting-started.html). 

### Using AWS CLI Migration Tools to Mitigate Breakage

There are changes in behavior between AWS CLI version 1 and AWS CLI version 2 that might require you to update your scripts or commands. Upgrading to AWS CLI version 2 without verifying that your existing scripts are safely migrated risks encountering unexpected effects when running the scripts with AWS CLI version 2, such as making unintended changes to the resources on your AWS accounts.

There are two AWS-owned tools that you can use to guide your migration. Regardless of which tool you use, we recommend that you reference [Breaking changes between AWS CLI version 1 and AWS CLI version 2](https://docs.aws.amazon.com/cli/latest/userguide/cliv2-migration-changes.html#cliv2-migration-changes-breaking) in the [New features and changes in the AWS CLI version 2](https://docs.aws.amazon.com/cli/latest/userguide/cliv2-migration-changes.html) guide.

#### Upgrade Debug Mode

Upgrade debug mode is a feature in AWS CLI version 1 that is available in versions `1.44.0` and higher. When this feature is enabled, each AWS CLI command that you execute is checked to determine if it is likely to have different behavior in AWS CLI version 2, assuming the execution environment stays the same. If an executed command would have different behavior in AWS CLI version 2, a warning will be shown alongside the command output with suggested actions that can be taken to preserve AWS CLI version 1 behavior in AWS CLI version 2.

The main reason to use upgrade debug mode to guide your migration is that it has high coverage for detecting whether commands will face a change of behavior. In total, 15 out of the 16 breaking changes described in [Breaking changes between AWS CLI version 1 and AWS CLI version 2](https://docs.aws.amazon.com/cli/latest/userguide/cliv2-migration-changes.html#cliv2-migration-changes-breaking) can be detected with upgrade debug mode—see [Limitations](https://docs.aws.amazon.com/cli/latest/userguide/cli-upgrade-debug-mode.html#upgrade-mode-limitations) in [Using upgrade debug mode to upgrade AWS CLI version 1 to AWS CLI version 2](https://docs.aws.amazon.com/cli/latest/userguide/cli-upgrade-debug-mode.html) for the limitations of this feature. On the other hand, the main downside of using upgrade debug mode is that its output is only relevant within its execution environment; if any AWS CLI configuration settings change in the environment after migrating to AWS CLI version 2, breaking changes may still occur, and you should re-verify using upgrade debug mode in the updated environment.

#### AWS CLI v1-to-v2 Migration Tool

The AWS CLI v1-to-v2 Migration Tool is a standalone tool that can be used with Python 3.9 and higher. This tool is a static linter that runs independently of the AWS CLI. It lints bash scripts containing AWS CLI version 1 commands that may have different behavior in AWS CLI version 2. For most commands that it detects as likely to have different behavior in AWS CLI version 2, it can automatically update the command within the script to preserve AWS CLI version 1 behavior in AWS CLI version 2.

The main reason to use the AWS CLI v1-to-v2 Migration Tool to guide your migration is that it can automatically update your scripts to preserve AWS CLI version 1 behavior in AWS CLI version 2, saving you time and effort in making the updates yourself. On the other hand, the main downside to using the migration tool is that it has lower coverage for detecting whether commands will face a change of behavior. Being a static tool, it does not check for changes in behavior that is determined at runtime.

### Choosing Between Upgrade Debug Mode and AWS CLI v1-to-v2 Migration Tool

The following table highlights the main differences between upgrade debug mode and the AWS CLI v1-to-v2 Migration Tool, and can be used to help guide you to choosing the right tool for your use case.

| Upgrade debug mode | AWS CLI v1-to-v2 Migration Tool | 
| --- | --- | 
| Detects 15 out of the 16 breaking changes between AWS CLI version 1 and AWS CLI version 2. | Detects 7 out of the 16 breaking changes between AWS CLI version 1 and AWS CLI version 2. | 
| Compatible with any terminal program that can run the AWS CLI. | Only supports linting bash scripts. | 
| Requires AWS CLI version 1, version 1.44.0 or higher. | Runs independently of the AWS CLI; it does not require the AWS CLI to be installed. | 
| Manual fixes must be made to preserve AWS CLI version 1 behavior in AWS CLI version 2. | Automatically fixes most AWS CLI version 1 commands that it detects as likely to have different behavior in AWS CLI version 2. | 
| Detections and suggested fixes are only relevant to the execution environment (i.e. AWS CLI configuration) that it is executed in. | Detections and suggested fixes are independent of the environment. | 
| Requires executing each AWS CLI command under test for change of behavior. | Does not require executing any AWS CLI commands. Only needs to be executed once per bash script. | 
| Has exactly 5 known cases where it will output false positive detections. | Has exactly 3 known cases where it will output false positive detections. | 

The following table shows which of the [Breaking changes between AWS CLI version 1 and AWS CLI version 2](https://docs.aws.amazon.com/cli/latest/userguide/cliv2-migration-changes.html#cliv2-migration-changes-breaking) are supported in each of the two migration tools.

| Breaking change | Detected by upgrade debug mode | Detected by AWS CLI v1-to-v2 Migration Tool | 
| --- | --- | --- | 
| [Environment variable added to set text file encoding](https://docs.aws.amazon.com/cli/latest/userguide/cliv2-migration-changes.html#cliv2-migration-encodingenvvar) | Yes | No | 
| [Binary parameters are passed as base64-encoded strings by default](https://docs.aws.amazon.com/cli/latest/userguide/cliv2-migration-changes.html#cliv2-migration-binaryparam) | Yes | Yes | 
| [Improved Amazon S3 handling of file properties and tags for multipart copies](https://docs.aws.amazon.com/cli/latest/userguide/cliv2-migration-changes.html#cliv2-migration-s3-copy-metadata) | Yes | Yes | 
| [No automatic retrieval of `http://` or `https://` URLs for parameters](https://docs.aws.amazon.com/cli/latest/userguide/cliv2-migration-changes.html#cliv2-migration-paramfile) | Yes | No | 
| [Pager used for all output by default](https://docs.aws.amazon.com/cli/latest/userguide/cliv2-migration-changes.html#cliv2-migration-output-pager) | Yes | Yes | 
| [Timestamp output values are standardized to ISO 8601 format](https://docs.aws.amazon.com/cli/latest/userguide/cliv2-migration-changes.html#cliv2-migration-timestamp) | Yes | No | 
| [Improved handling of CloudFormation deployments that result in no changes](https://docs.aws.amazon.com/cli/latest/userguide/cliv2-migration-changes.html#cliv2-migration-cfn) | Yes | Yes | 
| [Changed default behavior for Regional Amazon S3 endpoint for `us-east-1` Region](https://docs.aws.amazon.com/cli/latest/userguide/cliv2-migration-changes.html#cliv2-migration-s3-regional-endpoint) | Yes | No | 
| [Changed default behavior for Regional AWS STS endpoints](https://docs.aws.amazon.com/cli/latest/userguide/cliv2-migration-changes.html#cliv2-migration-sts-regional-endpoint) | Yes | No | 
| [`ecr get-login` removed and replaced with `ecr get-login-password`](https://docs.aws.amazon.com/cli/latest/userguide/cliv2-migration-changes.html#cliv2-migration-ecr-get-login) | Yes | Yes | 
| [AWS CLI version 2 support for plugins is changing](https://docs.aws.amazon.com/cli/latest/userguide/cliv2-migration-changes.html#cliv2-migration-profile-plugins) | Yes | No | 
| [Hidden alias support removed](https://docs.aws.amazon.com/cli/latest/userguide/cliv2-migration-changes.html#cliv2-migration-aliases) | Yes | Yes | 
| [The `api_versions` configuration file setting is not supported](https://docs.aws.amazon.com/cli/latest/userguide/cliv2-migration-changes.html#cliv2-migration-api-versions) | Yes | No | 
| [AWS CLI version 2 uses only Signature v4 to authenticate Amazon S3 requests](https://docs.aws.amazon.com/cli/latest/userguide/cliv2-migration-changes.html#cliv2-migration-sigv4) | Yes | No | 
| [AWS CLI version 2 is more consistent with paging parameters](https://docs.aws.amazon.com/cli/latest/userguide/cliv2-migration-changes.html#cliv2-migration-skeleton-paging) | Yes | Yes | 
| [AWS CLI version 2 provides more consistent return codes across all commands](https://docs.aws.amazon.com/cli/latest/userguide/cliv2-migration-changes.html#cliv2-migration-return-codes) | No | No | 
| [AWS CLI version 2 uses CRC64NVME checksums by default for high-level Amazon S3 uploads](https://docs.aws.amazon.com/cli/latest/userguide/cliv2-migration-changes.html#cliv2-migration-checksums) | Yes | No | 

Snippet taken from https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-welcome.html

```
$ aws --version
aws-cli/2.27.41 Python/3.11.6 Linux/5.10.205-195.807.amzn2.x86_64 botocore/1.18.6
```

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/userguide/cliv2-migration.html (Markdown twin https://docs.aws.amazon.com/cli/latest/userguide/cliv2-migration.md; retrieved 2026-12-02; guide Document history latest entry 2025-03-20)
- Snippet taken from https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-welcome.html (retrieved 2026-12-02): the source page has no code; versions 1 and 2 share the `aws` command name, so `aws --version` shows which one your search path finds first.

## Related

- [overview](./README.md)
- [Using the AWS CLI](./cli-chap-using.md)
