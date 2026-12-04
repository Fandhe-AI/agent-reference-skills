---
source: https://docs.aws.amazon.com/cli/latest/reference/sdb/delete-domain.html
---

# delete-domain

## Signature / Usage

### Description

The `DeleteDomain` operation deletes a domain. Any items (and their attributes) in the domain are deleted as well. The `DeleteDomain` operation might take 10 or more seconds to complete.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/sdb-2009-04-15/DeleteDomain)

### Synopsis

```
  delete-domain
--domain-name <value>
[--cli-input-json | --cli-input-yaml]
[--generate-cli-skeleton <value>]
[--debug]
[--endpoint-url <value>]
[--no-verify-ssl]
[--no-paginate]
[--output <value>]
[--query <value>]
[--profile <value>]
[--region <value>]
[--version <value>]
[--color <value>]
[--no-sign-request]
[--ca-bundle <value>]
[--cli-read-timeout <value>]
[--cli-connect-timeout <value>]
[--cli-binary-format <value>]
[--no-cli-pager]
[--cli-auto-prompt]
[--no-cli-auto-prompt]
[--cli-error-format <value>]
[--help]
```

### Options

`--domain-name` (string) [required]
The name of the domain to delete.

### Output

None

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/sdb/delete-domain.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/sdb/delete-domain.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section and the shared `--cli-input-json` / `--cli-input-yaml` and `--generate-cli-skeleton` options are omitted because they are the same on every command page.
- The command's own options are kept verbatim under `### Options` in Signature / Usage because the source lists them as prose, not as a table.
- Caution: this command deletes the domain and all the items in it; check the target before running it.

## Related

- [cli-high-level-commands](./README.md)
- [sdb](./sdb.md)
