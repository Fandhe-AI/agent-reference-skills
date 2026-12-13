---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ec2-instance-connect/service/2018-04-02/ec2-instance-connect-2018-04-02.json
---

# AWS EC2 Instance Connect data types (ec2-instance-connect)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `ec2-instance-connect`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ec2-instance-connect/service/2018-04-02/ec2-instance-connect-2018-04-02.json#L831-L847 (shape `AuthException`, lines 831-847 of the model file, verbatim):

```json
    "com.amazonaws.ec2instanceconnect#AuthException": {
      "type": "structure",
      "members": {
        "Message": {
          "target": "com.amazonaws.ec2instanceconnect#String"
        }
      },
      "traits": {
        "aws.protocols#awsQueryError": {
          "code": "Forbidden",
          "httpResponseCode": 403
        },
        "smithy.api#documentation": "<p>Either your AWS credentials are not valid or you do not have access to the EC2 instance.</p>",
        "smithy.api#error": "client",
        "smithy.api#httpError": 403
      }
    },
```

## Options / Props

### AuthException

- Kind: structure (error, client, HTTP 403)
- Either your AWS credentials are not valid or you do not have access to the EC2 instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### EC2InstanceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The specified instance was not found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### EC2InstanceStateInvalidException

- Kind: structure (error, client, HTTP 400)
- Unable to connect because the instance is not in a valid state. Connecting to a stopped or terminated instance is not supported. If the instance is stopped, start your instance, and try to connect again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### EC2InstanceTypeInvalidException

- Kind: structure (error, client, HTTP 400)
- The instance type is not supported for connecting via the serial console. Only Nitro instance types are currently supported.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### EC2InstanceUnavailableException

- Kind: structure (error, server, HTTP 503)
- The instance is currently unavailable. Wait a few minutes and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidArgsException

- Kind: structure (error, client, HTTP 400)
- One of the parameters is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### SerialConsoleAccessDisabledException

- Kind: structure (error, client, HTTP 403)
- Your account is not authorized to use the EC2 Serial Console. To authorize your account, run the EnableSerialConsoleAccess API. For more information, see [EnableSerialConsoleAccess](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_EnableSerialConsoleAccess.html) in the Amazon EC2 API Reference.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### SerialConsoleSessionLimitExceededException

- Kind: structure (error, client, HTTP 400)
- The instance currently has 1 active serial console session. Only 1 session is supported at a time.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### SerialConsoleSessionUnavailableException

- Kind: structure (error, server, HTTP 500)
- Unable to start a serial console session. Please try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### SerialConsoleSessionUnsupportedException

- Kind: structure (error, client, HTTP 400)
- Your instance's BIOS version is unsupported for serial console connection. Reboot your instance to update its BIOS, and then try again to connect.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ServiceException

- Kind: structure (error, server, HTTP 500)
- The service encountered an error. Follow the instructions in the error message and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The requests were made too frequently and have been throttled. Wait a while and try again. To increase the limit on your request frequency, contact AWS Support.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ec2-instance-connect/service/2018-04-02/ec2-instance-connect-2018-04-02.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
