---
source: https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-parameters-quoting-strings.html
---

# Using quotation marks and literals with strings in the AWS CLI

## Signature / Usage

There are primarily two ways single and double quotes are used in the AWS CLI.
- [Using quotation marks around strings that contain white spaces](https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-parameters-quoting-strings.html#cli-usage-parameters-quoting-strings-around)
- [Using quotation marks inside strings](https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-parameters-quoting-strings.html#cli-usage-parameters-quoting-strings-containing)

### Using quotation marks around strings that contain white spaces

Parameter names and their values are separated by spaces on the command line. If a string value contains an embedded space, then you must surround the entire string with quotation marks to prevent the AWS CLI from misinterpreting the space as a divider between the value and the next parameter name. Which type of quotation mark you use depends on the operating system you are running the AWS CLI on.

#### Linux and macOS

Use single quotation marks `' '`

```
$ aws ec2 create-key-pair --key-name 'my key pair'
```

For more information on using quotes, see the user documentation for your preferred shell.

#### Windows command prompt

Use double quotation marks `" "` .

```
C:\> aws ec2 create-key-pair --key-name "my key pair"
```

Optionally, you can separate the parameter name from the value with an equals sign `=` instead of a space. This is typically necessary only if the value of the parameter starts with a hyphen.

```
$ aws ec2 delete-key-pair --key-name=-mykey
```

### Using quotation marks inside strings

Strings might contain quotation marks, and your shell might require escaping quotations for them to work properly. One of the common parameter value types is a JSON string. This is complex since it includes spaces and double quotation marks `" "` around each element name and value in the JSON structure. The way you enter JSON-formatted parameters on the command line differs depending on your operating system.

For more advanced JSON usage in the command line, consider using a command line JSON processor, like `jq`, to create JSON strings. For more information on `jq`, see the [jq repository](http://stedolan.github.io/jq/) on *GitHub*.

#### Linux and macOS

For Linux and macOS to interpret strings literally use single quotation marks `' '` to enclose the JSON data structure, as in the following example. You do not need to escape double quotation marks embedded in the JSON string, as they are being treated literally. Since the JSON is enclosed in single quotation marks, any single quotation marks in the string cannot be escaped with a backslash; instead, close the single-quoted string, add an escaped single quote, and reopen the string (`'\''`).

Adapted (not in the official docs): a backslash does not escape a single quotation mark inside single quotation marks in Linux and macOS shells. To include one, close the single-quoted string, add an escaped quote, and reopen it (`'\''`), or read the JSON from a file with `file://`.

```
$ aws dynamodb put-item \
    --table-name {{my-table}} \
    --item '{"id":{"S":"it'\''s"}}'
```

Adapted (not in the official docs): the `{{'}}` placeholder markers around the JSON are written as plain single quotation marks so that the command runs as written.

```
$ aws ec2 run-instances \
    --image-id ami-12345678 \
    --block-device-mappings '[{"DeviceName":"/dev/sdb","Ebs":{"VolumeSize":20,"DeleteOnTermination":false,"VolumeType":"standard"}}]'
```

For more information on using quotes, see the user documentation for your preferred shell.

#### Windows command prompt

The Windows command prompt requires double quotation marks `" "` to enclose the JSON data structure. Also, to prevent the command processor from misinterpreting the double quotation marks embedded in the JSON, you must also escape (precede with a backslash `\` character) each double quotation mark `"` within the JSON data structure itself, as in the following example.

Adapted (not in the official docs): the `{{ }}` placeholder markers inside the quoted JSON are removed so that the command runs as written.

```
C:\> aws ec2 run-instances ^
    --image-id ami-12345678 ^
    --block-device-mappings "[{\"DeviceName\":\"/dev/sdb\",\"Ebs\":{\"VolumeSize\":20,\"DeleteOnTermination\":false,\"VolumeType\":\"standard\"}}]"
```

Only the outermost double quotation marks are not escaped.

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-parameters-quoting-strings.html (Markdown twin https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-parameters-quoting-strings.md; retrieved 2026-12-02; guide Document history latest entry 2025-03-20)
- Dropped languages: PowerShell (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- Mechanical change: the page-internal links are written as absolute URLs of this page, list markers and heading levels are normalized to satisfy markdownlint, the tabbed sections are written as sub-headings, and the Topics list is omitted; the text is unchanged.
- Caution: `aws ec2 delete-key-pair --key-name=-mykey` deletes the named key pair in your account; use a throwaway key name when trying the example.
- Corrected from the official docs: the source says "will need to be escaped, this is usually accomplished using a backslash before the single quote `\'`."; the POSIX Shell Command Language (https://pubs.opengroup.org/onlinepubs/9799919799/utilities/V3_chap02.html, section 2.2.2, retrieved 2026-12-03) shows that "A single-quote cannot occur within single-quotes."; the text says to close and reopen the single-quoted string (`'\''`).
- Adapted (not in the official docs): the source says "{{'}}"; this marker surrounds the JSON in the Linux / macOS `--block-device-mappings` example, and the source places `{{ }}` placeholder markers around the quotes and escapes in the Windows command prompt example; the markers are removed so that the commands run as written.

## Related

- [specify-parameter-values](./README.md)
- [Specifying parameter values in the AWS CLI](./cli-usage-parameters.md)
- [Common parameter types in the AWS CLI](./cli-usage-parameters-types.md)
- [Loading a parameter from a file in the AWS CLI](./cli-usage-parameters-file.md)
- [AWS CLI skeletons and input files in the AWS CLI](./cli-usage-skeleton.md)
- [Using shorthand syntax in the AWS CLI](./cli-usage-shorthand.md)
