---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/iot-jobs-data-plane/service/2017-09-29/iot-jobs-data-plane-2017-09-29.json
---

# AWS IoT Jobs Data Plane (`iot-jobs-data-plane`)

## Signature / Usage

- IoT Jobs is a service that allows you to define a set of jobs — remote operations that are sent to and executed on one or more devices connected to Amazon Web Services IoT Core.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/iot-jobs-data-plane/service/2017-09-29/iot-jobs-data-plane-2017-09-29.json#L463-L470 (the `aws.api#service` trait of `IotLaserThingJobManagerExternalService`, lines 463-470 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "IoT Jobs Data Plane",
          "arnNamespace": "iot-jobs-data",
          "cloudFormationName": "IoTJobsDataPlane",
          "cloudTrailEventSource": "iotjobsdataplane.amazonaws.com",
          "docId": "iot-jobs-data-2017-09-29",
          "endpointPrefix": "data.jobs.iot"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `iot-jobs-data-plane` |
| sdkId | `IoT Jobs Data Plane` |
| API version | `2017-09-29` |
| CLI namespace | `aws iot-jobs-data` |
| IAM prefix | `iotjobsdata` |
| Skill | Out of scope |
| Guides | not matched (no `llms.txt` whose product equals the model title) |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/iot-jobs-data-plane/service/2017-09-29/iot-jobs-data-plane-2017-09-29.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_iot-jobs-data.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/iot-jobs-data/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
