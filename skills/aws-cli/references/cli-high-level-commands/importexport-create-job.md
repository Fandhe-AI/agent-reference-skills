---
source: https://docs.aws.amazon.com/cli/latest/reference/importexport/create-job.html
---


# create-job

## Signature / Usage

### Description

This operation initiates the process of scheduling an upload or download of your data. You include in the request a manifest that describes the data transfer specifics. The response to the request includes a job ID, which you can use in other operations, a signature that you use to identify your storage device, and the address where you should ship your storage device.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/importexport-2010-06-01/CreateJob)

### Synopsis

```
  create-job
--job-type <value>
--manifest <value>
[--manifest-addendum <value>]
--validate-only | --no-validate-only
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

**To create an import job**

The following `create-job` example creates an import job from a manifest file.

```bash
aws importexport create-job \
    --job-type import \
    --manifest file://manifest \
    --no-validate-only
```

The file `manifest` is a YAML formatted text file in the current directory.

Contents of `manifest`:

```
manifestVersion: 2.0;
returnAddress:
    name: Jane Roe
    company: Example Corp.
    street1: 123 Any Street
    city: Anytown
    stateOrProvince: WA
    postalCode: 91011-1111
    phoneNumber: 206-555-1111
    country: USA
deviceId: 49382
eraseDevice: yes
notificationEmail: john.doe@example.com;jane.roe@example.com
bucket: amzn-s3-demo-bucket
```

Output:

```json
{
    "JobId": "EX1ID",
    "JobType": "Import",
    "Signature": "ktKDXpdbEXAMPLEyGFJmQO744UHw=",
    "SignatureFileContents": "version:2.0\nsigningMethod:HmacSHA1\njobId:EX1ID\nsignature:ktKDXpdbEXAMPLEyGFJmQO744UHw=",
    "WarningMessage": "**** Device will be erased before being returned. ****"
}
```

You can also pass the manifest as a string in quotes.

```bash
aws importexport create-job \
    --job-type import \
    --no-validate-only \
    --manifest 'manifestVersion: 2.0;
    returnAddress:
    name: Jane Roe
    company: Example Corp.
    street1: 123 Any Street
    city: Anytown
    stateOrProvince: WA
    postalCode: 91011-1111
    phoneNumber: 206-555-1111
    country: USA
    deviceId: 49382
    eraseDevice: yes
    notificationEmail: john.doe@example.com;jane.roe@example.com
    bucket: amzn-s3-demo-bucket'
```

For information on quoting string arguments and using files, see [Specifying parameter values in the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-parameters.html) in the *AWS CLI User Guide*.

### Output

JobId -> (string)

> A unique identifier which refers to a particular job.

JobType -> (string)

> Specifies whether the job to initiate is an import or export job.

> Possible values:

> - `Import`
> - `Export`

Signature -> (string)

> An encrypted code used to authenticate the request and response, for example, “DV+TpDfx1/TdSE9ktyK9k/bDTVI=”. Only use this value is you want to create the signature file yourself. Generally you should use the SignatureFileContents value.

SignatureFileContents -> (string)

> The actual text of the SIGNATURE file to be written to disk.

WarningMessage -> (string)

> An optional message notifying you of non-fatal issues with the job, such as use of an incompatible Amazon S3 bucket name.

ArtifactList -> (list)

> A collection of artifacts.

> (structure)

> > A discrete item that contains the description and URL of an artifact (such as a PDF).

> > Description -> (string)

> > > The associated description for this object.

> > URL -> (string)

> > > The URL for a given Artifact.

## Options / Props

| Option | Type | Required | Description |
| --- | --- | --- | --- |
| `--job-type` | string | yes | See below. |
| `--manifest` | string | yes | The UTF-8 encoded text of the manifest file. |
| `--manifest-addendum` | string | no | See below. |
| `--validate-only` \| `--no-validate-only` | boolean | yes | See below. |
| `--api-version` | string | no | See below. |
| `--cli-input-json` \| `--cli-input-yaml` | string | no | See below. |
| `--generate-cli-skeleton` | string | no | Prints a JSON skeleton to standard output without sending an API request. If provided with no value or the value `input`, prints a sample input JSON that can be used as an argument for `--cli-input-json`. Similarly, if provided `yaml-input` it will print a sample input YAML that can be used with `--cli-input-yaml`. If provided with the value `output`, it validates the command inputs and returns a sample output JSON for that command. The generated JSON skeleton is not stable between versions of the AWS CLI and there are no backwards compatibility guarantees in the JSON skeleton generated. |

### `--job-type`

Specifies whether the job to initiate is an import or export job.

> Possible values:

> - `Import`
> - `Export`

### `--manifest-addendum`

For internal use only.

### `--validate-only` / `--no-validate-only`

Validate the manifest and parameter values in the request but do not actually create a job.

### `--api-version`

Specifies the version of the client tool.

### `--cli-input-json` / `--cli-input-yaml`

Reads arguments from the JSON string provided. The JSON string follows the format provided by `--generate-cli-skeleton`. If other arguments are provided on the command line, those values will override the JSON-provided values. It is not possible to pass arbitrary binary values using a JSON-provided value as the string will be taken literally. This may not be specified along with `--cli-input-yaml`.

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/importexport/create-job.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/importexport/create-job.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- The command's own options are listed in the Options / Props table; the source lists them as prose, not as a table.
- A manifest with `eraseDevice: yes` makes the storage device be erased, as the `WarningMessage` in the source output states; the manifest values (names, addresses, phone numbers, email) are the source placeholders.

## Related

- [cli-high-level-commands](./README.md)
- [importexport-cancel-job](./importexport-cancel-job.md)
- [importexport-get-shipping-label](./importexport-get-shipping-label.md)
- [importexport-get-status](./importexport-get-status.md)
- [importexport-list-jobs](./importexport-list-jobs.md)
- [importexport-update-job](./importexport-update-job.md)
