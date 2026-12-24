---
source: https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-parameters.html
---

# Specifying parameter values in the AWS CLI

## Signature / Usage

Many parameters used in the AWS Command Line Interface (AWS CLI) are simple string or numeric values, such as the key-pair name `my-key-pair` in the following `aws ec2 create-key-pair` command example.

```
$ aws ec2 create-key-pair --key-name {{my-key-pair}}
```

Formatting for command can vary between terminals. For example, the AWS CLI matches `--include` patterns case-sensitively on Linux and macOS but case-insensitively on Windows. This means the two following command examples would yield different results on Linux and macOS as they view `MyFile*.txt` and `myfile*.txt` as **different** parameters.

However, on Windows the AWS CLI would process these requests as the same as it sees `MyFile*.txt` and `myfile*.txt` as the **same** parameters. The following command example demonstrates these paramaters using the `aws s3 cp` command:

Adapted (not in the official docs): the source's commands copy the directory `.` without `--recursive`, and `--include` alone does not exclude any file, so the examples add `--recursive --exclude "*"`.

```
$ aws s3 cp . s3://amzn-s3-demo-bucket/path --recursive --exclude "*" --include {{"MyFile*.txt"}}
$ aws s3 cp . s3://amzn-s3-demo-bucket/path --recursive --exclude "*" --include {{"myfile*.txt"}}
```

For more information on PowerShell's case insensitivy, see [about\_Case-Sensitivity](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_case-sensitivity) in the *PowerShell documentation*.

Git Bash may rewrite command-line arguments that look like Unix paths before the AWS CLI receives them. For example, a literal `/` can be converted to the Git Bash installation path. To pass arguments unchanged for a single command, set `MSYS_NO_PATHCONV=1`.

Sometimes you need to use quotation marks or literals around strings that include special or space characters. The rules around this formatting can also vary between terminals. For more information about using quotation marks around complex parameters, see [Using quotation marks and literals with strings in the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-parameters-quoting-strings.html).

These topics cover the most common terminal formatting rules. If you are having issues with your terminal recognizing your parameter values, be sure to review the topics in this section and also to check your terminal's documentation for their specific syntax rules.

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-parameters.html (Markdown twin https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-parameters.md; retrieved 2026-12-24; guide Document history latest entry 2025-03-20)
- Mechanical change: the page-internal links are written as absolute URLs of this page, list markers and heading levels are normalized to satisfy markdownlint, the tabbed sections are written as sub-headings, and the Topics list is omitted; the text is unchanged.
- Corrected from the official docs: the source says "$ aws s3 cp . s3://amzn-s3-demo-bucket/path --include"; https://docs.aws.amazon.com/cli/latest/reference/s3/cp.html (retrieved 2026-12-03) shows that `--recursive` performs the command "on all files or objects under the specified directory or prefix", and https://docs.aws.amazon.com/cli/latest/reference/s3/index.html (retrieved 2026-12-03) shows that "by default, all files are included. This means that providing only an --include filter will not change what files are transferred."; the examples add `--recursive --exclude "*"`.
- Corrected from the official docs: the source says "most terminals are case sensitive but Powershell is case insensitive. This means the two following command examples would yield different results for case sensitive terminals as they view"; https://github.com/aws/aws-cli/blob/2.43.2/awscli/customizations/s3/filters.py (tag 2.43.2, retrieved 2026-12-03) matches the patterns in the AWS CLI with `fnmatch.fnmatch`, which https://docs.python.org/3/library/fnmatch.html (retrieved 2026-12-03) says is "case-normalized using os.path.normcase()", and https://docs.python.org/3/library/os.path.html (retrieved 2026-12-03) says that `normcase` converts the pathname to lowercase "On Windows" and "On other operating systems, return the path unchanged"; the text attributes the case handling to the AWS CLI on each operating system.
- Corrected from the official docs: the source says "However, PowerShell would process these requests"; https://github.com/aws/aws-cli/blob/2.43.2/awscli/customizations/s3/filters.py (tag 2.43.2) and the Python documentation above (retrieved 2026-12-03) show that the matching is done by the AWS CLI, case-insensitively on Windows.

## Related

- [specify-parameter-values](./README.md)
- [Common parameter types in the AWS CLI](./cli-usage-parameters-types.md)
- [Using quotation marks and literals with strings in the AWS CLI](./cli-usage-parameters-quoting-strings.md)
- [Loading a parameter from a file in the AWS CLI](./cli-usage-parameters-file.md)
- [AWS CLI skeletons and input files in the AWS CLI](./cli-usage-skeleton.md)
- [Using shorthand syntax in the AWS CLI](./cli-usage-shorthand.md)
