---
source: https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-parameters.html
---

# Specifying parameter values in the AWS CLI

## Signature / Usage

Many parameters used in the AWS Command Line Interface (AWS CLI) are simple string or numeric values, such as the key-pair name `my-key-pair` in the following `aws ec2 create-key-pair` command example.

```
$ aws ec2 create-key-pair --key-name {{my-key-pair}}
```

Formatting for command can vary between terminals. For example, most terminals are case sensitive but Windows file paths and PowerShell are case insensitive. This means the two following command examples would yield different results on case sensitive systems, which view `MyFile*.txt` and `myfile*.txt` as **different** patterns.

However, on a case insensitive file system such as Windows, the same patterns can match the same files. The `--include` pattern is matched by the AWS CLI itself, not by PowerShell, so the result depends on the platform's path matching rather than on the shell. The following command example demonstrates these patterns using the `aws s3 cp` command:

```
$ aws s3 cp . s3://amzn-s3-demo-bucket/path --recursive --exclude "*" --include {{"MyFile*.txt"}}
$ aws s3 cp . s3://amzn-s3-demo-bucket/path --recursive --exclude "*" --include {{"myfile*.txt"}}
```

For more information on PowerShell's case insensitivy, see [about\_Case-Sensitivity](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_case-sensitivity) in the *PowerShell documentation*.

Sometimes you need to use quotation marks or literals around strings that include special or space characters. The rules around this formatting can also vary between terminals. For more information about using quotation marks around complex parameters, see [Using quotation marks and literals with strings in the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-parameters-quoting-strings.html).

These topics cover the most common terminal formatting rules. If you are having issues with your terminal recognizing your parameter values, be sure to review the topics in this section and also to check your terminal's documentation for their specific syntax rules.

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-parameters.html (Markdown twin https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-parameters.md; retrieved 2026-12-02; guide Document history latest entry 2025-03-20)
- Mechanical change: the page-internal links are written as absolute URLs of this page, list markers and heading levels are normalized to satisfy markdownlint, the tabbed sections are written as sub-headings, and the Topics list is omitted; the text is unchanged.
- Corrected from the official docs: the `aws s3 cp . ...` examples copy a directory (`.`) without `--recursive`; they are written `--recursive --exclude "*" --include ...` so that only the matching files are copied.

## Related

- [specify-parameter-values](./README.md)
- [Common parameter types in the AWS CLI](./cli-usage-parameters-types.md)
- [Using quotation marks and literals with strings in the AWS CLI](./cli-usage-parameters-quoting-strings.md)
- [Loading a parameter from a file in the AWS CLI](./cli-usage-parameters-file.md)
- [AWS CLI skeletons and input files in the AWS CLI](./cli-usage-skeleton.md)
- [Using shorthand syntax in the AWS CLI](./cli-usage-shorthand.md)
