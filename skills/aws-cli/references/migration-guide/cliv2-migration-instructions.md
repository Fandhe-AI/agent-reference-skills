---
source: https://docs.aws.amazon.com/cli/latest/userguide/cliv2-migration-instructions.html
---

# Installing AWS CLI version 2 from AWS CLI version 1

## Signature / Usage

This topic provides instructions for migrating from AWS CLI version 1 to AWS CLI version 2.

AWS CLI versions 1 and 2 use the same `aws` command name. If you have both versions installed, your computer uses the first one found in your search path. If you previously installed AWS CLI version 1, we recommend that you do one of the following to use AWS CLI version 2:
- **Recommended** – [Uninstall AWS CLI version 1 and use only AWS CLI version 2](https://docs.aws.amazon.com/cli/latest/userguide/cliv2-migration-instructions.html#cliv2-migration-instructions-migrate).
- [To have both version installed](https://docs.aws.amazon.com/cli/latest/userguide/cliv2-migration-instructions.html#cliv2-migration-instructions-side-by-side), use your operating system's ability to create a symbolic link (symlink) or alias with a different name for one of the two `aws` commands.

For information on breaking changes between version 1 and version 2, see [New features and changes in the AWS CLI version 2](https://docs.aws.amazon.com/cli/latest/userguide/cliv2-migration-changes.html).

### Replacing version 1 with version 2

Perform the following steps to replace AWS CLI version 1 with AWS CLI version 2. 

**To replace AWS CLI version 1 with AWS CLI version 2**

1. Prepare any existing scripts you have for the migration by confirming any breaking changes between version 1 and version 2 in [New features and changes in the AWS CLI version 2](https://docs.aws.amazon.com/cli/latest/userguide/cliv2-migration-changes.html). You can use the upgrade debug mode feature to guide your preparation by following the instructions in [Using upgrade debug mode to upgrade AWS CLI version 1 to AWS CLI version 2](https://docs.aws.amazon.com/cli/latest/userguide/cli-upgrade-debug-mode.html).

1. Uninstall the AWS CLI version 1 by following the uninstall instructions for your operating system in [Installing, updating, and uninstalling the AWS CLI version 1](https://docs.aws.amazon.com/cli/v1/userguide/cli-chap-install.html).

1. Confirm that the AWS CLI is completely uninstalled by using the following command.

   ```
   $ aws --version
   ```

   Complete one of the following based on the output:
   - **No version returned:** You've successfully uninstalled the AWS CLI version 1 and can proceed to the next step.
   - **A version is returned:** You still have an install of the AWS CLI version 1. For troubleshooting steps, see [The "`aws --version`" command returns a version after uninstalling the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-troubleshooting.html#tshoot-uninstall-1). Perform troubleshooting steps until no version output is received.

1. Install the AWS CLI version 2 by following the appropriate install instructions for your operating system in [Installing or updating to the latest version of the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html).

### Side-by-side install

To have both versions installed, use your operating system's ability to create a symbolic link (symlink) or alias with a different name for one of the two `aws` commands. 

1. Install the AWS CLI version 2 by following the appropriate install instructions for your operating system in [Installing or updating to the latest version of the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html).

1. Use your operating system's ability to create a symlink or alias with a different name for one of the two `aws` commands, such as using {{`aws2`}} for AWS CLI version 2. The following are symlink examples for AWS CLI version 2. Replace the {{PATH}} with your install location.

#### Linux and macOS

   You can use a [symbolic link](https://www.linux.com/topic/desktop/understanding-linux-links/) or [alias](https://www.linux.com/topic/desktop/aliases-diy-shell-commands/) on Linux and macOS.

   ```
   $ alias aws2='{{PATH}}'
   ```

#### Windows command prompt

   [`DOSKEY`](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/doskey) on Windows.

   Adapted (not in the official docs): the executable path is quoted and `$*` forwards the command-line arguments to it.

   ```
   C:\> doskey aws2="{{PATH}}" $*
   ```

## Notes

- Adapted from the official docs: the source's `doskey aws2={{PATH}}` is written as `doskey aws2="{{PATH}}" $*` so paths with spaces work and arguments are passed through.
- Source: https://docs.aws.amazon.com/cli/latest/userguide/cliv2-migration-instructions.html (Markdown twin https://docs.aws.amazon.com/cli/latest/userguide/cliv2-migration-instructions.md; retrieved 2026-12-02; guide Document history latest entry 2025-03-20)
- Mechanical change: the page-internal links are written as absolute URLs of this page, list-marker and link-text spacing is normalized to satisfy markdownlint, and the Topics list is omitted; the text is unchanged.
- Mechanical change: the source's tabbed sections are written as headings (the separator lines `------` and the tab markers are removed); the text under each tab is unchanged.
- Corrected from the official docs: the source says "** Recommended"; the space after the opening bold marker is removed so that the bold text renders (a markdownlint MD037 fix).

## Related

- [migration-guide](./README.md)
- [New features and changes in the AWS CLI version 2](./cliv2-migration-changes.md)
- [Using upgrade debug mode to upgrade AWS CLI version 1 to AWS CLI version 2](./cli-upgrade-debug-mode.md)
- [Using AWS CLI v1-to-v2 Migration Tool to upgrade AWS CLI version 1 to AWS CLI version 2](./cli-migration-tool.md)
