---
source: https://docs.aws.amazon.com/sdkref/latest/guide/version-support-matrix.html
---

# AWS SDKs and Tools version lifecycle

## Signature / Usage

The table below shows the list of available AWS Software Development Kit (SDK) major versions and where they are in the maintenance lifecycle with associated timelines. For detailed information on the lifecycle for the major versions of AWS SDKs and Tools and their underlying dependencies, see [AWS SDKs and Tools maintenance policy](https://docs.aws.amazon.com/sdkref/latest/guide/maint-policy.html).

| SDK | Major version | Current Phase | General Availability Date | Notes |
| --- | --- | --- | --- | --- |
| [AWS CLI](https://github.com/aws/aws-cli) | 1.x | Maintenance Announcement | 9/2/2013 | See [announcement](https://aws.amazon.com/blogs/developer/cli-v1-maintenance-mode-announcement/) for details and dates |
| [AWS CLI](https://github.com/aws/aws-cli/tree/v2) | 2.x | General Availability | 2/10/2020 |  |
| [SDK for C\+\+](https://github.com/aws/aws-sdk-cpp) | 1.x | General Availability | 9/2/2015 |  |
| [SDK for Go V2](https://github.com/aws/aws-sdk-go-v2) | V2 1.x | General Availability | 1/19/2021 |  |
| [SDK for Go](https://github.com/aws/aws-sdk-go) | 1.x | End-of-Support | 11/19/2015 |  |
| [SDK for Java](https://github.com/aws/aws-sdk-java) | 1.x | End-of-Support | 3/25/2010 |  |
| [SDK for Java](https://github.com/aws/aws-sdk-java-v2) | 2.x | General Availability | 11/20/2018 |  |
| [SDK for JavaScript](https://github.com/aws/aws-sdk-js/releases/tag/v1.0.0) | 1.x | End-of-Support | 5/6/2013 |  |
| [SDK for JavaScript](https://github.com/aws/aws-sdk-js/releases/tag/v2.0.0) | 2.x | End-of-Support | 6/19/2014 |  |
| [SDK for JavaScript](https://github.com/aws/aws-sdk-js-v3) | 3.x | General Availability | 12/15/2020 |  |
| [SDK for Kotlin](https://github.com/awslabs/aws-sdk-kotlin) | 1.x | General Availability | 11/27/2023 |  |
| [SDK for .NET](https://www.nuget.org/packages/AWSSDK/) | 1.x | End-of-Support | 11/2009 |  |
| [SDK for .NET](https://www.nuget.org/packages/AWSSDK/) | 2.x | End-of-Support | 11/8/2013 |  |
| [SDK for .NET](https://github.com/aws/aws-sdk-net/tree/aws-sdk-net-v3.7) | 3.x | End-of-Support | 6/01/2026 |  |
| [SDK for .NET](https://github.com/aws/aws-sdk-net) | 4.x | General Availability | 4/28/2025 |  |
| [SDK for PHP](https://github.com/aws/aws-sdk-php/tree/2.8) | 2.x | End-of-Support | 11/2/2012 |  |
| [SDK for PHP](https://github.com/aws/aws-sdk-php) | 3.x | General Availability | 5/27/2015 |  |
| [SDK for Python (Boto2)](https://github.com/boto/boto) | 1.x | End-of-Support | 7/13/2011 |  |
| [SDK for Python (Boto3)](https://github.com/boto/boto3) | 1.x | General Availability | 6/22/2015 |  |
| [SDK for Python (Botocore)](https://github.com/boto/botocore) | 1.x | General Availability | 6/22/2015 |  |
| [SDK for Ruby](https://github.com/aws/aws-sdk-ruby/tree/version-1) | 1.x | End-of-Support | 7/14/2011 |  |
| [SDK for Ruby](https://github.com/aws/aws-sdk-ruby/tree/version-2) | 2.x | End-of-Support | 2/15/2015 |  |
| [SDK for Ruby](https://github.com/aws/aws-sdk-ruby) | 3.x | General Availability | 8/29/2017 |  |
| [SDK for SAP ABAP](https://docs.aws.amazon.com/sdk-for-sapabap/latest/developer-guide/) | 1.x | General Availability | 6/30/2023 |  |
| [SDK for Rust](https://github.com/awslabs/aws-sdk-rust) | 1.x | General Availability | 11/27/2023 |  |
| [SDK for Swift](https://github.com/awslabs/aws-sdk-swift) | 1.x | General Availability | 9/17/2024 |  |
| Tools for PowerShell | 2.x | End-of-Support | 11/8/2013 |  |
| Tools for PowerShell | 3.x | End-of-Support | 7/29/2015 |  |
| [Tools for PowerShell](https://github.com/aws/aws-tools-for-powershell/tree/v4.1) | 4.x | End-of-support | 06/01/2026 |  |
| [Tools for PowerShell](https://github.com/aws/aws-tools-for-powershell) | 5.x | General Availability | 6/23/2025 |  |

Searching for an SDK or tool not mentioned? Encryption SDKs, IoT Device SDKs, and Mobile SDKs, for example, are not included in this guide. To find documentation on these other tools, see [Tools to Build on AWS](https://aws.amazon.com/tools/).

Snippet taken from https://docs.aws.amazon.com/cli/latest/userguide/getting-started-version.html

```
$ which aws
/usr/local/bin/aws
$ aws --version
aws-cli/2.27.41 Python/3.11.6 Darwin/23.3.0
```

## Notes

- Source: https://docs.aws.amazon.com/sdkref/latest/guide/version-support-matrix.html (Markdown twin https://docs.aws.amazon.com/sdkref/latest/guide/version-support-matrix.md; retrieved 2026-12-02; guide Document history latest entry 2026-08-14)
- Mechanical change: heading levels are shifted under the template sections, list markers and link-text spacing are normalized to satisfy markdownlint, and trailing whitespace is removed; the text is unchanged.
- Snippet taken from https://docs.aws.amazon.com/cli/latest/userguide/getting-started-version.html (retrieved 2026-12-02): the source page has no code; this shows how to check the installed AWS CLI version, to compare it with the versions named on this page.

## Related

- [sdkref](./README.md)
- [AWS SDKs and Tools maintenance policy](./maint-policy.md)
- [What is covered in the AWS SDKs and Tools Reference Guide](./overview.md)
- [Protocol support changes for AWS service clients (part 1 of 2)](./service-protocol-updates-part-1.md)
