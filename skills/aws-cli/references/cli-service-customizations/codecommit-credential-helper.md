---
source: https://docs.aws.amazon.com/cli/latest/reference/codecommit/credential-helper/index.html
---

# credential-helper

## Signature / Usage

### Description

Provide a SigV4 compatible user name and password for git smart HTTP  These commands are consumed by git and should not used directly. Erase and Store are no-ops. Get is operation to generate credentials to authenticate AWS CodeCommit. Run “aws codecommit credential-helper help” for details

### Synopsis

```bash
aws codecommit credential-helper
```

### Options

*None*

### Examples

**To set up the credential helper included in the AWS CLI with AWS CodeCommit**

The following `credential-helper` example configures Git to use the credential helper included in the AWS CLI with AWS CodeCommit. The `credential-helper` utility is not designed to be called directly from the AWS CLI. Instead it is intended to be used as a parameter with the `git config` command to set up your local computer. It enables Git to use HTTPS and a cryptographically signed version of your IAM user credentials or Amazon EC2 instance role whenever Git needs to authenticate with AWS to interact with CodeCommit repositories.

```
git config --global credential.helper '!aws codecommit credential-helper $@'
git config --global credential.UseHttpPath true
```

Output:

```
[credential]
    helper = !aws codecommit credential-helper $@
    UseHttpPath = true
```

For more information, see [Setting up for AWS CodeCommit](https://docs.aws.amazon.com/codecommit/latest/userguide/setting-up.html) in the *AWS CodeCommit User Guide*. Review the content carefully, and then follow the procedures in one of the following topics: [Setup steps for HTTPS connections to AWS CodeCommit repositories on Linux, macOS, or Unix with the AWS CLI credential helper](https://docs.aws.amazon.com/codecommit/latest/userguide/setting-up-https-unixes.html) or [Setup steps for HTTPS connections to AWS CodeCommit repositories on Windows with the AWS CLI credential helper](https://docs.aws.amazon.com/codecommit/latest/userguide/setting-up-https-windows.html) in the *AWS CodeCommit User Guide*.

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/codecommit/credential-helper/index.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/codecommit/credential-helper/index.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The shared note at the top of the Examples section is omitted because they are the same on every command page.
- The command's own options are kept verbatim under `### Options` in Signature / Usage because the source lists them as prose, not as a table.
- The Available Commands list is omitted; the subcommand page is linked under Related.

## Related

- [cli-service-customizations](./README.md)
- [codecommit-credential-helper-get](./codecommit-credential-helper-get.md)
