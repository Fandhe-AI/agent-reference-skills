---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ec2-instance-connect/service/2018-04-02/ec2-instance-connect-2018-04-02.json
---

# AWS EC2 Instance Connect operations (ec2-instance-connect)

## Signature / Usage

Operations of `ec2-instance-connect` (sdkId `EC2 Instance Connect`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `SendSSHPublicKey`

- Pushes an SSH public key to the specified EC2 instance for use by the specified user. The key remains for 60 seconds. For more information, see [Connect to your Linux instance using EC2 Instance Connect](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/Connect-using-EC2-Instance-Connect.html) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `X-Amz-Target: AWSEC2InstanceConnectService.SendSSHPublicKey`
- CLI: `aws ec2-instance-connect send-ssh-public-key`
- boto3: `send_ssh_public_key` (client `ec2-instance-connect`)
- IAM actions: `ec2-instance-connect:SendSSHPublicKey`

Request (`SendSSHPublicKeyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceId` | string | yes | length 10..32; pattern `^i-[a-f0-9]+$` | The ID of the EC2 instance. |
| `InstanceOSUser` | string | yes | length 1..32; pattern `^(^[A-Za-z_][A-Za-z0-9\@\._-]{0,30}[A-Za-z0-9\$_-]?$)\|(^(?=.{2,32}$)[0-9]{1,32}[A-Za-z\@\._-][A-Za-z0-9\@\._-]*[A-Za-z0-9\$_-]?$)$` | The OS user on the EC2 instance for whom the key can be used to authenticate. |
| `SSHPublicKey` | string | yes | length 80..4096 | The public key material. To use the public key, you must have the matching private key. |
| `AvailabilityZone` | string | no | length 6..32; pattern `^(\w+-){2,3}\d+\w+$` | The Availability Zone in which the EC2 instance was launched. |

Response (`SendSSHPublicKeyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RequestId` | string |  | The ID of the request. Please provide this ID when contacting AWS Support for assistance. |
| `Success` | boolean | model default `false` | Is true if the request succeeds and an error otherwise. |

Errors: [`AuthException`](shapes-1.md#authexception), [`EC2InstanceNotFoundException`](shapes-1.md#ec2instancenotfoundexception), [`EC2InstanceStateInvalidException`](shapes-1.md#ec2instancestateinvalidexception), [`EC2InstanceUnavailableException`](shapes-1.md#ec2instanceunavailableexception), [`InvalidArgsException`](shapes-1.md#invalidargsexception), [`ServiceException`](shapes-1.md#serviceexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

Example from the model (`smithy.api#examples` of `SendSSHPublicKey`, lines 1009-1022 of the model file, verbatim): To push an SSH key to an EC2 instance

```json
          {
            "title": "To push an SSH key to an EC2 instance",
            "documentation": "The following example pushes a sample SSH public key to the EC2 instance i-abcd1234 in AZ us-west-2b for use by the instance OS user ec2-user.",
            "input": {
              "InstanceId": "i-abcd1234",
              "InstanceOSUser": "ec2-user",
              "SSHPublicKey": "ssh-rsa AAAAB3NzaC1yc2EAAAADAQABAAABAQC3FlHqj2eqCdrGHuA6dRjfZXQ4HX5lXEIRHaNbxEwE5Te7xNF7StwhrDtiV7IdT5fDqbRyGw/szPj3xGkNTVoElCZ2dDFb2qYZ1WLIpZwj/UhO9l2mgfjR56UojjQut5Jvn2KZ1OcyrNO0J83kCaJCV7JoVbXY79FBMUccYNY45zmv9+1FMCfY6i2jdIhwR6+yLk8oubL8lIPyq7X+6b9S0yKCkB7Peml1DvghlybpAIUrC9vofHt6XP4V1i0bImw1IlljQS+DUmULRFSccATDscCX9ajnj7Crhm0HAZC0tBPXpFdHkPwL3yzYo546SCS9LKEwz62ymxxbL9k7h09t",
              "AvailabilityZone": "us-west-2a"
            },
            "output": {
              "RequestId": "abcd1234-abcd-1234-abcd-1234abcd1234",
              "Success": true
            }
          }
```

### `SendSerialConsoleSSHPublicKey`

- Pushes an SSH public key to the specified EC2 instance. The key remains for 60 seconds, which gives you 60 seconds to establish a serial console connection to the instance using SSH. For more information, see [EC2 Serial Console](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-serial-console.html) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `X-Amz-Target: AWSEC2InstanceConnectService.SendSerialConsoleSSHPublicKey`
- CLI: `aws ec2-instance-connect send-serial-console-ssh-public-key`
- boto3: `send_serial_console_ssh_public_key` (client `ec2-instance-connect`)
- IAM actions: `ec2-instance-connect:SendSerialConsoleSSHPublicKey`

Request (`SendSerialConsoleSSHPublicKeyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceId` | string | yes | length 10..32; pattern `^i-[a-f0-9]+$` | The ID of the EC2 instance. |
| `SerialPort` | integer | no | range 0..0; model default `0` | The serial port of the EC2 instance. Currently only port 0 is supported.<br>Default: 0 |
| `SSHPublicKey` | string | yes | length 80..4096 | The public key material. To use the public key, you must have the matching private key. For information about the supported key formats and lengths, see [Requirements for key pairs](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-key-pairs.html#how-to-generate-your-own-key-and-import-it-to-aws) in the Amazon EC2 User Guide. |

Response (`SendSerialConsoleSSHPublicKeyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RequestId` | string |  | The ID of the request. Please provide this ID when contacting AWS Support for assistance. |
| `Success` | boolean | model default `false` | Is true if the request succeeds and an error otherwise. |

Errors: [`AuthException`](shapes-1.md#authexception), [`EC2InstanceNotFoundException`](shapes-1.md#ec2instancenotfoundexception), [`EC2InstanceStateInvalidException`](shapes-1.md#ec2instancestateinvalidexception), [`EC2InstanceTypeInvalidException`](shapes-1.md#ec2instancetypeinvalidexception), [`EC2InstanceUnavailableException`](shapes-1.md#ec2instanceunavailableexception), [`InvalidArgsException`](shapes-1.md#invalidargsexception), [`SerialConsoleAccessDisabledException`](shapes-1.md#serialconsoleaccessdisabledexception), [`SerialConsoleSessionLimitExceededException`](shapes-1.md#serialconsolesessionlimitexceededexception), [`SerialConsoleSessionUnavailableException`](shapes-1.md#serialconsolesessionunavailableexception), [`SerialConsoleSessionUnsupportedException`](shapes-1.md#serialconsolesessionunsupportedexception), [`ServiceException`](shapes-1.md#serviceexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ec2-instance-connect/service/2018-04-02/ec2-instance-connect-2018-04-02.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ec2-instance-connect.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/ec2-instance-connect/2018-04-02/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/ec2-instance-connect/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
