---
source: https://docs.aws.amazon.com/cli/latest/reference/codecommit/credential-helper/get.html
---

# get

## Signature / Usage

### Description

get a username SigV4 credential pair based on protocol, host and path provided from standard in. This is primarily called by git to generate credentials to authenticate against AWS CodeCommit

### Synopsis

```bash
aws codecommit credential-helper get
```

### Examples

Adapted (not in the official docs): typographic quotes and the doubled backslashes are replaced with `printf` and straight quotes so that each line is passed on its own line.

```bash
printf 'protocol=https\npath=/v1/repos/myrepo\nhost=git-codecommit.us-east-1.amazonaws.com\n' | aws codecommit credential-helper get
```

## Options / Props

### Options

| Option | Type | Required | Description |
| --- | --- | --- | --- |
| `--ignore-host-check` | boolean | no | Optional. Generate credentials regardless of whether the domain is an Amazon domain. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/codecommit/credential-helper/get.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/codecommit/credential-helper/get.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section is omitted because they are the same on every command page.
- The command's own options are listed in `## Options / Props` as a table; the source lists them as prose, so the text is kept verbatim in the Description column (extra lines joined with `<br>`) and the syntax blocks follow the table.
- Adapted from the official docs: the source shows this example as plain text with typographic quotes and `echo -e` with doubled backslashes; it is rewritten with `printf` and straight quotes.

## Related

- [cli-service-customizations](./README.md)
- [codecommit-credential-helper](./codecommit-credential-helper.md)
