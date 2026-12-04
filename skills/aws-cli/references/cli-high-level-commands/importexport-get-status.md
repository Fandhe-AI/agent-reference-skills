---
source: https://docs.aws.amazon.com/cli/latest/reference/importexport/get-status.html
---


# get-status

## Signature / Usage

### Description

This operation returns information about a job, including where the job is in the processing pipeline, the status of the results, and the signature value associated with the job. You can only return information about jobs you own.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/importexport-2010-06-01/GetStatus)

### Synopsis

```
  get-status
--job-id <value>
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

**To get the status of a job**

The following `get-status` example returns the status of the specified job.

```bash
aws importexport get-status \
    --job-id EX1ID
```

Output:

```json
{
    "JobId": "EX1ID",
    "JobType": "Import",
    "LocationCode": "NotReceived",
    "LocationMessage": "AWS has not received your device.",
    "ProgressCode": "Pending",
    "ProgressMessage": "The specified job has not started.",
    "ErrorCount": 0,
    "Signature": "ktKDXpdbEXAMPLEyGFJmQO744UHw=",
    "SignatureFileContents": "version:2.0\nsigningMethod:HmacSHA1\njobId:EX1ID\nsignature:ktKDXpdbEXAMPLEyGFJmQO744UHw=",
    "CurrentManifest": "manifestVersion:2.0\ngenerator:Text editor\nbucket:amzn-s3-demo-bucket\ndeviceId:49382\neraseDevice:yes\nnotificationEmail:john.doe@example.com;jane.roe@example.com\ntrueCryptPassword:password123\nacl:private\nserviceLevel:standard\nreturnAddress:\n    name: Jane Roe\n    company: Example Corp.\n    street1: 123 Any Street\n    street2:\n    street3:\n    city: Anytown\n    stateOrProvince: WA\n    postalCode: 91011-1111\n    country:USA\n    phoneNumber:206-555-1111",
    "CreationDate": "2015-05-27T18:58:21Z"
}
```

When you ship your device, it will be delivered to a sorting facility, and then forwarded on to an AWS data center. Note that when you send a get-status command, the status of your job will not show as `At AWS` until the shipment has been received at the AWS data center.

### Output

JobId -> (string)

> A unique identifier which refers to a particular job.

JobType -> (string)

> Specifies whether the job to initiate is an import or export job.

> Possible values:

> - `Import`
> - `Export`

LocationCode -> (string)

> A token representing the location of the storage device, such as “AtAWS”.

LocationMessage -> (string)

> A more human readable form of the physical location of the storage device.

ProgressCode -> (string)

> A token representing the state of the job, such as “Started”.

ProgressMessage -> (string)

> A more human readable form of the job status.

Carrier -> (string)

> Name of the shipping company. This value is included when the LocationCode is “Returned”.

TrackingNumber -> (string)

> The shipping tracking number assigned by AWS Import/Export to the storage device when it’s returned to you. We return this value when the LocationCode is “Returned”.

LogBucket -> (string)

> Amazon S3 bucket for user logs.

LogKey -> (string)

> The key where the user logs were stored.

ErrorCount -> (integer)

> Number of errors. We return this value when the ProgressCode is Success or SuccessWithErrors.

Signature -> (string)

> An encrypted code used to authenticate the request and response, for example, “DV+TpDfx1/TdSE9ktyK9k/bDTVI=”. Only use this value is you want to create the signature file yourself. Generally you should use the SignatureFileContents value.

SignatureFileContents -> (string)

> An encrypted code used to authenticate the request and response, for example, “DV+TpDfx1/TdSE9ktyK9k/bDTVI=”. Only use this value is you want to create the signature file yourself. Generally you should use the SignatureFileContents value.

CurrentManifest -> (string)

> The last manifest submitted, which will be used to process the job.

CreationDate -> (timestamp)

> Timestamp of the CreateJob request in ISO8601 date format. For example “2010-03-28T20:27:35Z”.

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
| `--job-id` | string | yes | A unique identifier which refers to a particular job. |
| `--api-version` | string | no | See below. |
| `--cli-input-json` \| `--cli-input-yaml` | string | no | See below. |
| `--generate-cli-skeleton` | string | no | Prints a JSON skeleton to standard output without sending an API request. If provided with no value or the value `input`, prints a sample input JSON that can be used as an argument for `--cli-input-json`. Similarly, if provided `yaml-input` it will print a sample input YAML that can be used with `--cli-input-yaml`. If provided with the value `output`, it validates the command inputs and returns a sample output JSON for that command. The generated JSON skeleton is not stable between versions of the AWS CLI and there are no backwards compatibility guarantees in the JSON skeleton generated. |

### `--api-version`

Specifies the version of the client tool.

### `--cli-input-json` / `--cli-input-yaml`

Reads arguments from the JSON string provided. The JSON string follows the format provided by `--generate-cli-skeleton`. If other arguments are provided on the command line, those values will override the JSON-provided values. It is not possible to pass arbitrary binary values using a JSON-provided value as the string will be taken literally. This may not be specified along with `--cli-input-yaml`.

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/importexport/get-status.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/importexport/get-status.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- The command's own options are listed in the Options / Props table; the source lists them as prose, not as a table.

## Related

- [cli-high-level-commands](./README.md)
- [importexport-cancel-job](./importexport-cancel-job.md)
- [importexport-create-job](./importexport-create-job.md)
- [importexport-get-shipping-label](./importexport-get-shipping-label.md)
- [importexport-list-jobs](./importexport-list-jobs.md)
- [importexport-update-job](./importexport-update-job.md)
