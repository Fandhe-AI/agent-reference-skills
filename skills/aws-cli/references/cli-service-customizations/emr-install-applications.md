---
source: https://docs.aws.amazon.com/cli/latest/reference/emr/install-applications.html
---

# install-applications

## Signature / Usage

### Description

Installs applications on a running cluster. Currently only Hive and Pig can be installed using this command, and this command is only supported by AMI versions (3.x and 2.x).

### Synopsis

```
  install-applications
--cluster-id <value>
--applications <value> [<value>...]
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

`--cluster-id` (string) [required]

> A unique string that identifies a cluster. The `create-cluster` command returns this identifier. You can use the `list-clusters` command to get cluster IDs.

`--applications` (list) [required]

> The applications to be installed. Takes the following parameters: `Name` and `Args` .

> (structure)

> > Name -> (string) [required]

> > > Application name.

> > > Possible values:

> > > - `MapR`
> > > - `HUE`
> > > - `HIVE`
> > > - `PIG`
> > > - `HBASE`
> > > - `IMPALA`
> > > - `GANGLIA`
> > > - `HADOOP`
> > > - `SPARK`

> > Args -> (list)

> > > A list of arguments to pass to the application.

> > > (string)

Shorthand Syntax:

```
Name=string,Args=string,string ...
```

JSON Syntax:

```json
[
  {
    "Name": "MapR"|"HUE"|"HIVE"|"PIG"|"HBASE"|"IMPALA"|"GANGLIA"|"HADOOP"|"SPARK",
    "Args": ["string", ...]
  }
  ...
]
```

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/emr/install-applications.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/emr/install-applications.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section is omitted because it is the same on every command page.
- The command's own options are kept verbatim under `### Options` in Signature / Usage because the source lists them as prose, not as a table.

## Related

- [cli-service-customizations](./README.md)
- [emr-create-cluster-part-1](./emr-create-cluster-part-1.md)
- [emr-create-hbase-backup](./emr-create-hbase-backup.md)
- [emr-disable-hbase-backups](./emr-disable-hbase-backups.md)
- [emr-get](./emr-get.md)
- [emr-modify-cluster-attributes](./emr-modify-cluster-attributes.md)
