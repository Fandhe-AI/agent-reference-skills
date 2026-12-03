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

### Options

`--ignore-host-check` (boolean)
Optional. Generate credentials regardless of whether the domain is an Amazon domain.

### Examples

echo -e “protocol=https\\npath=/v1/repos/myrepo\\nhost=git-codecommit.us-east-1.amazonaws.com” | aws codecommit credential-helper get

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/codecommit/credential-helper/get.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/codecommit/credential-helper/get.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section is omitted because they are the same on every command page.
- The command's own options are kept verbatim under `### Options` in Signature / Usage because the source lists them as prose, not as a table.
- Caution: the source shows this example as plain text with typographic quotes; replace them with straight quotes before running it.

## Related

- [cli-service-customizations](./README.md)
- [codecommit-credential-helper](./codecommit-credential-helper.md)
