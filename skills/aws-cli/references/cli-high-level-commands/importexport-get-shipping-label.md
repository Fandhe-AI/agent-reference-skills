---
source: https://docs.aws.amazon.com/cli/latest/reference/importexport/get-shipping-label.html
---


# get-shipping-label

## Signature / Usage

### Description

This operation generates a pre-paid UPS shipping label that you will use to ship your device to AWS for processing.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/importexport-2010-06-01/GetShippingLabel)

### Synopsis

```
  get-shipping-label
--job-ids <value>
[--name <value>]
[--company <value>]
[--phone-number <value>]
[--country <value>]
[--state-or-province <value>]
[--city <value>]
[--postal-code <value>]
[--street1 <value>]
[--street2 <value>]
[--street3 <value>]
[--api-version <value>]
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

### Examples

**To create a pre-paid shipping label for a job**

The following `get-shipping-label` example creates a pre-paid shipping label for the specified job.

```bash
aws importexport get-shipping-label \
    --job-ids EX1ID \
    --name "Jane Roe" \
    --company "Example Corp." \
    --phone-number "206-555-1111" \
    --country "USA" \
    --state-or-province "WA" \
    --city "Anytown" \
    --postal-code "91011-1111" \
    --street1 "123 Any Street"
```

Output:

```json
{
    "ShippingLabelURL": "https://s3.amazonaws.com/amzn-s3-demo-bucket/shipping-label-EX1ID.pdf"
}
```

The link in the output contains the pre-paid shipping label generated in a PDF. It also contains shipping instructions with a unique bar code to identify and authenticate your device.

### Output

ShippingLabelURL -> (string)

Warning -> (string)

## Options / Props

| Option | Type | Required | Description |
| --- | --- | --- | --- |
| `--job-ids` | list | yes | See below. |
| `--name` | string | no | Specifies the name of the person responsible for shipping this package. |
| `--company` | string | no | Specifies the name of the company that will ship this package. |
| `--phone-number` | string | no | Specifies the phone number of the person responsible for shipping this package. |
| `--country` | string | no | Specifies the name of your country for the return address. |
| `--state-or-province` | string | no | Specifies the name of your state or your province for the return address. |
| `--city` | string | no | Specifies the name of your city for the return address. |
| `--postal-code` | string | no | Specifies the postal code for the return address. |
| `--street1` | string | no | Specifies the first part of the street address for the return address, for example 1234 Main Street. |
| `--street2` | string | no | Specifies the optional second part of the street address for the return address, for example Suite 100. |
| `--street3` | string | no | Specifies the optional third part of the street address for the return address, for example c/o Jane Doe. |
| `--api-version` | string | no | See below. |
| `--cli-input-json` \| `--cli-input-yaml` | string | no | See below. |
| `--generate-cli-skeleton` | string | no | Prints a JSON skeleton to standard output without sending an API request. If provided with no value or the value `input`, prints a sample input JSON that can be used as an argument for `--cli-input-json`. Similarly, if provided `yaml-input` it will print a sample input YAML that can be used with `--cli-input-yaml`. If provided with the value `output`, it validates the command inputs and returns a sample output JSON for that command. The generated JSON skeleton is not stable between versions of the AWS CLI and there are no backwards compatibility guarantees in the JSON skeleton generated. |

### `--job-ids`

(string)

Syntax:

```
"string" "string" ...
```

### `--api-version`

Specifies the version of the client tool.

### `--cli-input-json` / `--cli-input-yaml`

Reads arguments from the JSON string provided. The JSON string follows the format provided by `--generate-cli-skeleton`. If other arguments are provided on the command line, those values will override the JSON-provided values. It is not possible to pass arbitrary binary values using a JSON-provided value as the string will be taken literally. This may not be specified along with `--cli-input-yaml`.

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/importexport/get-shipping-label.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/importexport/get-shipping-label.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- The command's own options are listed in the Options / Props table; the source lists them as prose, not as a table.

## Related

- [cli-high-level-commands](./README.md)
- [importexport-cancel-job](./importexport-cancel-job.md)
- [importexport-create-job](./importexport-create-job.md)
- [importexport-get-status](./importexport-get-status.md)
- [importexport-list-jobs](./importexport-list-jobs.md)
- [importexport-update-job](./importexport-update-job.md)
