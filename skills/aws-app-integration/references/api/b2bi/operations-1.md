---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/b2bi/service/2022-06-23/b2bi-2022-06-23.json
---

# AWS B2B Data Interchange operations (b2bi) (part 1/2)

## Signature / Usage

Operations of `b2bi` (sdkId `b2bi`, protocol `awsJson1_0`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `CreateCapability`

- Instantiates a capability based on the specified parameters. A trading capability contains the information required to transform incoming EDI documents into JSON or XML outputs.
- HTTP: `POST /` with `X-Amz-Target: B2BI.CreateCapability`
- CLI: `aws b2bi create-capability`
- boto3: `create_capability` (client `b2bi`)
- IAM actions: `b2bi:CreateCapability`, `b2bi:TagResource`
- Idempotent

Request (`CreateCapabilityRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..254 | Specifies the name of the capability, used to identify it. |
| `type` | [CapabilityType](shapes-1.md#capabilitytype) | yes |  | Specifies the type of the capability. Currently, only `edi` is supported. |
| `configuration` | [CapabilityConfiguration](shapes-1.md#capabilityconfiguration) | yes |  | Specifies a structure that contains the details for a capability. |
| `instructionsDocuments` | list<[S3Location](shapes-1.md#s3location)> | no | length 0..5 | Specifies one or more locations in Amazon S3, each specifying an EDI document that can be used with this capability. Each item contains the name of the bucket and the key, to identify the document's location. |
| `clientToken` | string | no |  | Reserved for future use. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | Specifies the key-value pairs assigned to ARNs that you can use to group and search for resources by type. You can attach this metadata to resources (capabilities, partnerships, and so on) for any purpose. |

Response (`CreateCapabilityResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `capabilityId` | string | length 1..64; pattern `^[a-zA-Z0-9_-]+$` | Returns a system-assigned unique identifier for the capability. |
| `capabilityArn` | string | length 1..255 | Returns an Amazon Resource Name (ARN) for a specific Amazon Web Services resource, such as a capability, partnership, profile, or transformer. |
| `name` | string | length 1..254 | Returns the name of the capability used to identify it. |
| `type` | [CapabilityType](shapes-1.md#capabilitytype) |  | Returns the type of the capability. Currently, only `edi` is supported. |
| `configuration` | [CapabilityConfiguration](shapes-1.md#capabilityconfiguration) |  | Returns a structure that contains the details for a capability. |
| `instructionsDocuments` | list<[S3Location](shapes-1.md#s3location)> | length 0..5 | Returns one or more locations in Amazon S3, each specifying an EDI document that can be used with this capability. Each item contains the name of the bucket and the key, to identify the document's location. |
| `createdAt` | timestamp |  | Returns a timestamp for creation date and time of the capability. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `CreateCapability`, lines 1250-1320 of the model file, verbatim): Sample CreateCapability call

```json
          {
            "title": "Sample CreateCapability call",
            "input": {
              "name": "b2biexample",
              "type": "edi",
              "configuration": {
                "edi": {
                  "type": {
                    "x12Details": {
                      "transactionSet": "X12_110",
                      "version": "VERSION_4010"
                    }
                  },
                  "inputLocation": {
                    "bucketName": "test-bucket",
                    "key": "input/"
                  },
                  "outputLocation": {
                    "bucketName": "test-bucket",
                    "key": "output/"
                  },
                  "transformerId": "tr-9a893cf536df4658b"
                }
              },
              "instructionsDocuments": [
                {
                  "bucketName": "test-bucket",
                  "key": "instructiondoc.txt"
                }
              ],
              "clientToken": "foo",
              "tags": [
                {
                  "Key": "capabilityKey1",
                  "Value": "capabilityValue1"
                }
              ]
            },
            "output": {
              "capabilityArn": "arn:aws:b2bi:us-west-2:123456789012:capability/ca-963a8121e4fc4e348",
              "capabilityId": "ca-963a8121e4fc4e348",
              "createdAt": "2023-11-01T21:51:05.504Z",
              "configuration": {
                "edi": {
                  "type": {
                    "x12Details": {
                      "transactionSet": "X12_110",
                      "version": "VERSION_4010"
                    }
                  },
                  "inputLocation": {
                    "bucketName": "test-bucket",
                    "key": "input/"
                  },
                  "outputLocation": {
                    "bucketName": "test-bucket",
                    "key": "output/"
                  },
                  "transformerId": "tr-9a893cf536df4658b"
                }
              },
              "instructionsDocuments": [
                {
                  "bucketName": "test-bucket",
                  "key": "instructiondoc.txt"
                }
              ],
              "name": "b2biexample",
              "type": "edi"
            }
          }
```

### `CreatePartnership`

- Creates a partnership between a customer and a trading partner, based on the supplied parameters. A partnership represents the connection between you and your trading partner. It ties together a profile and one or more trading capabilities.
- HTTP: `POST /` with `X-Amz-Target: B2BI.CreatePartnership`
- CLI: `aws b2bi create-partnership`
- boto3: `create_partnership` (client `b2bi`)
- IAM actions: `b2bi:CreatePartnership`, `b2bi:TagResource`
- Idempotent

Request (`CreatePartnershipRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `profileId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_-]+$` | Specifies the unique, system-generated identifier for the profile connected to this partnership. |
| `name` | string | yes | length 1..254 | Specifies a descriptive name for the partnership. |
| `email` | string | yes | length 5..254; pattern `^[\w\.\-]+@[\w\.\-]+$`; sensitive | Specifies the email address associated with this trading partner. |
| `phone` | string | no | length 7..22; pattern `^\+?([0-9 \t\-()\/]{7,})(?:\s*(?:#\|x\.?\|ext\.?\|extension) \t*(\d+))?$`; sensitive | Specifies the phone number associated with the partnership. |
| `capabilities` | list<string> | yes |  | Specifies a list of the capabilities associated with this partnership. |
| `capabilityOptions` | [CapabilityOptions](shapes-1.md#capabilityoptions) | no |  | Specify the structure that contains the details for the associated capabilities. |
| `clientToken` | string | no |  | Reserved for future use. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | Specifies the key-value pairs assigned to ARNs that you can use to group and search for resources by type. You can attach this metadata to resources (capabilities, partnerships, and so on) for any purpose. |

Response (`CreatePartnershipResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `profileId` | string | length 1..64; pattern `^[a-zA-Z0-9_-]+$` | Returns the unique, system-generated identifier for the profile connected to this partnership. |
| `partnershipId` | string | length 1..64; pattern `^[a-zA-Z0-9_-]+$` | Returns the unique, system-generated identifier for a partnership. |
| `partnershipArn` | string | length 1..255 | Returns an Amazon Resource Name (ARN) for a specific Amazon Web Services resource, such as a capability, partnership, profile, or transformer. |
| `name` | string | length 1..254 | Returns a descriptive name for the partnership. |
| `email` | string | length 5..254; pattern `^[\w\.\-]+@[\w\.\-]+$`; sensitive | Returns the email address associated with this trading partner. |
| `phone` | string | length 7..22; pattern `^\+?([0-9 \t\-()\/]{7,})(?:\s*(?:#\|x\.?\|ext\.?\|extension) \t*(\d+))?$`; sensitive | Returns the phone number associated with the partnership. |
| `capabilities` | list<string> |  | Returns one or more capabilities associated with this partnership. |
| `capabilityOptions` | [CapabilityOptions](shapes-1.md#capabilityoptions) |  | Returns the structure that contains the details for the associated capabilities. |
| `tradingPartnerId` | string | length 1..64; pattern `^[a-zA-Z0-9_-]+$` | Returns the unique, system-generated identifier for a trading partner. |
| `createdAt` | timestamp |  | Returns a timestamp for creation date and time of the partnership. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `CreatePartnership`, lines 1472-1503 of the model file, verbatim): Sample CreatePartnership call

```json
          {
            "title": "Sample CreatePartnership call",
            "input": {
              "capabilities": [
                "ca-963a8121e4fc4e348"
              ],
              "clientToken": "foo",
              "email": "john@example.com",
              "name": "b2bipartner",
              "phone": "5555555555",
              "profileId": "p-60fbc37c87f04fce9",
              "tags": [
                {
                  "Key": "sampleKey1",
                  "Value": "sampleValue1"
                }
              ]
            },
            "output": {
              "capabilities": [
                "ca-963a8121e4fc4e348"
              ],
              "createdAt": "2023-11-01T21:51:05.504Z",
              "email": "john@example.com",
              "name": "b2bipartner",
              "partnershipArn": "arn:aws:b2bi:us-west-2:123456789012:partnership/ps-60fbc37c87f04fce9",
              "partnershipId": "ps-219fa02f5b4242af8",
              "phone": "5555555555",
              "profileId": "p-60fbc37c87f04fce9",
              "tradingPartnerId": "tp-2a17ca447f6f4a8a8"
            }
          }
```

### `CreateProfile`

- Creates a customer profile. You can have up to five customer profiles, each representing a distinct private network. A profile is the mechanism used to create the concept of a private network.
- HTTP: `POST /` with `X-Amz-Target: B2BI.CreateProfile`
- CLI: `aws b2bi create-profile`
- boto3: `create_profile` (client `b2bi`)
- IAM actions: `b2bi:CreateProfile`, `b2bi:TagResource`
- Idempotent

Request (`CreateProfileRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..254 | Specifies the name of the profile. |
| `email` | string | no | length 5..254; pattern `^[\w\.\-]+@[\w\.\-]+$`; sensitive | Specifies the email address associated with this customer profile. |
| `phone` | string | yes | length 7..22; pattern `^\+?([0-9 \t\-()\/]{7,})(?:\s*(?:#\|x\.?\|ext\.?\|extension) \t*(\d+))?$`; sensitive | Specifies the phone number associated with the profile. |
| `businessName` | string | yes | length 1..254 | Specifies the name for the business associated with this profile. |
| `logging` | [Logging](shapes-1.md#logging) | yes |  | Specifies whether or not logging is enabled for this profile. |
| `clientToken` | string | no |  | Reserved for future use. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | Specifies the key-value pairs assigned to ARNs that you can use to group and search for resources by type. You can attach this metadata to resources (capabilities, partnerships, and so on) for any purpose. |

Response (`CreateProfileResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `profileId` | string | length 1..64; pattern `^[a-zA-Z0-9_-]+$` | Returns the unique, system-generated identifier for the profile. |
| `profileArn` | string | length 1..255 | Returns an Amazon Resource Name (ARN) for the profile. |
| `name` | string | length 1..254 | Returns the name of the profile, used to identify it. |
| `businessName` | string | length 1..254 | Returns the name for the business associated with this profile. |
| `phone` | string | length 7..22; pattern `^\+?([0-9 \t\-()\/]{7,})(?:\s*(?:#\|x\.?\|ext\.?\|extension) \t*(\d+))?$`; sensitive | Returns the phone number associated with the profile. |
| `email` | string | length 5..254; pattern `^[\w\.\-]+@[\w\.\-]+$`; sensitive | Returns the email address associated with this customer profile. |
| `logging` | [Logging](shapes-1.md#logging) |  | Returns whether or not logging is turned on for this profile. |
| `logGroupName` | string | length 1..512 | Returns the name of the logging group. |
| `createdAt` | timestamp |  | Returns a timestamp representing the time the profile was created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `CreateProfile`, lines 1694-1721 of the model file, verbatim): Sample CreateProfile call

```json
          {
            "title": "Sample CreateProfile call",
            "input": {
              "businessName": "John's Shipping",
              "clientToken": "foo",
              "email": "john@example.com",
              "logging": "ENABLED",
              "name": "Shipping Profile",
              "phone": "5555555555",
              "tags": [
                {
                  "Key": "sampleKey",
                  "Value": "sampleValue"
                }
              ]
            },
            "output": {
              "businessName": "John's Trucking",
              "createdAt": "2023-11-01T21:51:05.504Z",
              "email": "john@example.com",
              "logging": "ENABLED",
              "logGroupName": "b2bi/p-60fbc37c87f04fce9-Logs",
              "name": "Shipping Profile",
              "phone": "5555555555",
              "profileArn": "arn:aws:b2bi:us-west-2:123456789012:profile/p-60fbc37c87f04fce9",
              "profileId": "p-60fbc37c87f04fce9"
            }
          }
```

### `CreateStarterMappingTemplate`

- Amazon Web Services B2B Data Interchange uses a mapping template in JSONata or XSLT format to transform a customer input file into a JSON or XML file that can be converted to EDI.<br>If you provide a sample EDI file with the same structure as the EDI files that you wish to generate, then the service can generate a mapping template. The starter template contains placeholder values which you can replace with JSONata or XSLT expressions to take data from your input file and insert it into the JSON or XML file that is used to generate the EDI.<br>If you do not provide a sample EDI file, then the service can generate a mapping template based on the EDI settings in the `templateDetails` parameter.<br>Currently, we only support generating a template that can generate the input to produce an Outbound X12 EDI file.
- HTTP: `POST /` with `X-Amz-Target: B2BI.CreateStarterMappingTemplate`
- CLI: `aws b2bi create-starter-mapping-template`
- boto3: `create_starter_mapping_template` (client `b2bi`)
- IAM actions: `b2bi:CreateStarterMappingTemplate`

Request (`CreateStarterMappingTemplateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `outputSampleLocation` | [S3Location](shapes-1.md#s3location) | no |  | Specify the location of the sample EDI file that is used to generate the mapping template. |
| `mappingType` | [MappingType](shapes-1.md#mappingtype) | yes |  | Specify the format for the mapping template: either JSONATA or XSLT. |
| `templateDetails` | [TemplateDetails](shapes-1.md#templatedetails) | yes |  | Describes the details needed for generating the template. Specify the X12 transaction set and version for which the template is used: currently, we only support X12. |

Response (`CreateStarterMappingTemplateResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `mappingTemplate` | string |  | Returns a string that represents the mapping template. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `CreateStarterMappingTemplate`, lines 1880-1898 of the model file, verbatim): Sample CreateStarterMappingTemplate call

```json
          {
            "title": "Sample CreateStarterMappingTemplate call",
            "input": {
              "mappingType": "JSONATA",
              "templateDetails": {
                "x12": {
                  "transactionSet": "X12_110",
                  "version": "VERSION_4010"
                }
              },
              "outputSampleLocation": {
                "bucketName": "output-sample-bucket",
                "key": "output-sample-key"
              }
            },
            "output": {
              "mappingTemplate": "Example Mapping Template"
            }
          }
```

### `CreateTransformer`

- Creates a transformer. Amazon Web Services B2B Data Interchange currently supports two scenarios:<br>- Inbound EDI: the Amazon Web Services customer receives an EDI file from their trading partner. Amazon Web Services B2B Data Interchange converts this EDI file into a JSON or XML file with a service-defined structure. A mapping template provided by the customer, in JSONata or XSLT format, is optionally applied to this file to produce a JSON or XML file with the structure the customer requires.<br>- Outbound EDI: the Amazon Web Services customer has a JSON or XML file containing data that they wish to use in an EDI file. A mapping template, provided by the customer (in either JSONata or XSLT format) is applied to this file to generate a JSON or XML file in the service-defined structure. This file is then converted to an EDI file.<br>Note:<br>The following fields are provided for backwards compatibility only: `fileFormat`, `mappingTemplate`, `ediType`, and `sampleDocument`.<br>- Use the `mapping` data type in place of `mappingTemplate` and `fileFormat`<br>- Use the `sampleDocuments` data type in place of `sampleDocument`<br>- Use either the `inputConversion` or `outputConversion` in place of `ediType`
- HTTP: `POST /` with `X-Amz-Target: B2BI.CreateTransformer`
- CLI: `aws b2bi create-transformer`
- boto3: `create_transformer` (client `b2bi`)
- IAM actions: `b2bi:CreateTransformer`, `b2bi:TagResource`
- Idempotent

Request (`CreateTransformerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..254; pattern `^[a-zA-Z0-9_-]{1,512}$` | Specifies the name of the transformer, used to identify it. |
| `clientToken` | string | no |  | Reserved for future use. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | Specifies the key-value pairs assigned to ARNs that you can use to group and search for resources by type. You can attach this metadata to resources (capabilities, partnerships, and so on) for any purpose. |
| `fileFormat` | [FileFormat](shapes-1.md#fileformat) | no | deprecated: This is a legacy trait. Please use input-conversion or output-conversion. | Specifies that the currently supported file formats for EDI transformations are `JSON` and `XML`. |
| `mappingTemplate` | string | no | length 0..350000; deprecated: This is a legacy trait. Please use input-conversion or output-conversion. | Specifies the mapping template for the transformer. This template is used to map the parsed EDI file using JSONata or XSLT.<br>Note:<br>This parameter is available for backwards compatibility. Use the [Mapping](https://docs.aws.amazon.com/b2bi/latest/APIReference/API_Mapping.html) data type instead. |
| `ediType` | [EdiType](shapes-1.md#editype) | no | deprecated: This is a legacy trait. Please use input-conversion or output-conversion. | Specifies the details for the EDI standard that is being used for the transformer. Currently, only X12 is supported. X12 is a set of standards and corresponding messages that define specific business documents. |
| `sampleDocument` | string | no | length 0..1024; deprecated: This is a legacy trait. Please use input-conversion or output-conversion. | Specifies a sample EDI document that is used by a transformer as a guide for processing the EDI data. |
| `inputConversion` | [InputConversion](shapes-1.md#inputconversion) | no |  | Specify the `InputConversion` object, which contains the format options for the inbound transformation. |
| `mapping` | [Mapping](shapes-1.md#mapping) | no |  | Specify the structure that contains the mapping template and its language (either XSLT or JSONATA). |
| `outputConversion` | [OutputConversion](shapes-1.md#outputconversion) | no |  | A structure that contains the `OutputConversion` object, which contains the format options for the outbound transformation. |
| `sampleDocuments` | [SampleDocuments](shapes-1.md#sampledocuments) | no |  | Specify a structure that contains the Amazon S3 bucket and an array of the corresponding keys used to identify the location for your sample documents. |

Response (`CreateTransformerResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `transformerId` | string | length 1..64; pattern `^[a-zA-Z0-9_-]+$` | Returns the system-assigned unique identifier for the transformer. |
| `transformerArn` | string | length 1..255 | Returns an Amazon Resource Name (ARN) for a specific Amazon Web Services resource, such as a capability, partnership, profile, or transformer. |
| `name` | string | length 1..254; pattern `^[a-zA-Z0-9_-]{1,512}$` | Returns the name of the transformer, used to identify it. |
| `status` | [TransformerStatus](shapes-1.md#transformerstatus) |  | Returns the state of the newly created transformer. The transformer can be either `active` or `inactive`. For the transformer to be used in a capability, its status must `active`. |
| `createdAt` | timestamp |  | Returns a timestamp for creation date and time of the transformer. |
| `fileFormat` | [FileFormat](shapes-1.md#fileformat) | model default `"NOT_USED"`; deprecated: This is a legacy trait. Please use input-conversion or output-conversion. | Returns that the currently supported file formats for EDI transformations are `JSON` and `XML`. |
| `mappingTemplate` | string | length 0..350000; model default `"NOT_USED"`; deprecated: This is a legacy trait. Please use input-conversion or output-conversion. | Returns the mapping template for the transformer. This template is used to map the parsed EDI file using JSONata or XSLT. |
| `ediType` | [EdiType](shapes-1.md#editype) | deprecated: This is a legacy trait. Please use input-conversion or output-conversion. | Returns the details for the EDI standard that is being used for the transformer. Currently, only X12 is supported. X12 is a set of standards and corresponding messages that define specific business documents. |
| `sampleDocument` | string | length 0..1024; deprecated: This is a legacy trait. Please use input-conversion or output-conversion. | Returns a sample EDI document that is used by a transformer as a guide for processing the EDI data. |
| `inputConversion` | [InputConversion](shapes-1.md#inputconversion) |  | Returns the `InputConversion` object, which contains the format options for the inbound transformation. |
| `mapping` | [Mapping](shapes-1.md#mapping) |  | Returns the structure that contains the mapping template and its language (either XSLT or JSONATA). |
| `outputConversion` | [OutputConversion](shapes-1.md#outputconversion) |  | Returns the `OutputConversion` object, which contains the format options for the outbound transformation. |
| `sampleDocuments` | [SampleDocuments](shapes-1.md#sampledocuments) |  | Returns a structure that contains the Amazon S3 bucket and an array of the corresponding keys used to identify the location for your sample documents. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `CreateTransformer`, lines 1997-2136 of the model file, verbatim): Sample CreateTransformer call

```json
          {
            "title": "Sample CreateTransformer call",
            "input": {
              "clientToken": "foo",
              "name": "transformX12",
              "inputConversion": {
                "fromFormat": "X12",
                "formatOptions": {
                  "x12": {
                    "transactionSet": "X12_110",
                    "version": "VERSION_4010"
                  }
                },
                "advancedOptions": {
                  "x12": {
                    "splitOptions": {
                      "splitBy": "NONE"
                    },
                    "validationOptions": {
                      "validationRules": [
                        {
                          "codeListValidationRule": {
                            "elementId": "1234",
                            "codesToAdd": [
                              "A",
                              "B",
                              "C"
                            ],
                            "codesToRemove": [
                              "X",
                              "Y",
                              "Z"
                            ]
                          }
                        },
                        {
                          "elementRequirementValidationRule": {
                            "elementPosition": "NM1-01",
                            "requirement": "MANDATORY"
                          }
                        },
                        {
                          "elementLengthValidationRule": {
                            "elementId": "5678",
                            "maxLength": 10,
                            "minLength": 2
                          }
                        }
                      ]
                    }
                  }
                }
              },
              "mapping": {
                "templateLanguage": "JSONATA",
                "template": "{}"
              },
              "sampleDocuments": {
                "bucketName": "test-bucket",
                "keys": [
                  {
                    "input": "sampleDoc.txt"
                  }
                ]
              },
              "tags": [
                {
                  "Key": "sampleKey",
                  "Value": "sampleValue"
                }
              ]
            },
            "output": {
              "createdAt": "2023-11-01T21:51:05.504Z",
              "name": "transformX12",
              "inputConversion": {
                "fromFormat": "X12",
                "formatOptions": {
                  "x12": {
                    "transactionSet": "X12_110",
                    "version": "VERSION_4010"
                  }
                },
                "advancedOptions": {
                  "x12": {
                    "splitOptions": {
                      "splitBy": "NONE"
                    },
                    "validationOptions": {
                      "validationRules": [
                        {
                          "codeListValidationRule": {
                            "elementId": "1234",
                            "codesToAdd": [
                              "A",
                              "B",
                              "C"
                            ],
                            "codesToRemove": [
                              "X",
                              "Y",
                              "Z"
                            ]
                          }
                        },
                        {
                          "elementRequirementValidationRule": {
                            "elementPosition": "NM1-01",
                            "requirement": "MANDATORY"
                          }
                        },
                        {
                          "elementLengthValidationRule": {
                            "elementId": "5678",
                            "maxLength": 10,
                            "minLength": 2
                          }
                        }
                      ]
                    }
                  }
                }
              },
              "mapping": {
                "templateLanguage": "JSONATA",
                "template": "{}"
              },
              "sampleDocuments": {
                "bucketName": "test-bucket",
                "keys": [
                  {
                    "input": "sampleDoc.txt"
                  }
                ]
              },
              "status": "inactive",
              "transformerArn": "arn:aws:b2bi:us-west-2:123456789012:transformer/tr-974c129999f84d8c9",
              "transformerId": "tr-974c129999f84d8c9"
            }
          }
```

### `DeleteCapability`

- Deletes the specified capability. A trading capability contains the information required to transform incoming EDI documents into JSON or XML outputs.
- HTTP: `POST /` with `X-Amz-Target: B2BI.DeleteCapability`
- CLI: `aws b2bi delete-capability`
- boto3: `delete_capability` (client `b2bi`)
- IAM actions: `b2bi:DeleteCapability`
- Idempotent

Request (`DeleteCapabilityRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `capabilityId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_-]+$` | Specifies a system-assigned unique identifier for the capability. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `DeleteCapability`, lines 2379-2384 of the model file, verbatim): Sample DeleteCapabilty call

```json
          {
            "title": "Sample DeleteCapabilty call",
            "input": {
              "capabilityId": "ca-963a8121e4fc4e348"
            }
          }
```

### `DeletePartnership`

- Deletes the specified partnership. A partnership represents the connection between you and your trading partner. It ties together a profile and one or more trading capabilities.
- HTTP: `POST /` with `X-Amz-Target: B2BI.DeletePartnership`
- CLI: `aws b2bi delete-partnership`
- boto3: `delete_partnership` (client `b2bi`)
- IAM actions: `b2bi:DeletePartnership`
- Idempotent

Request (`DeletePartnershipRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `partnershipId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_-]+$` | Specifies the unique, system-generated identifier for a partnership. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `DeletePartnership`, lines 2441-2446 of the model file, verbatim): Sample DeletePartnership call

```json
          {
            "title": "Sample DeletePartnership call",
            "input": {
              "partnershipId": "ps-219fa02f5b4242af8"
            }
          }
```

### `DeleteProfile`

- Deletes the specified profile. A profile is the mechanism used to create the concept of a private network.
- HTTP: `POST /` with `X-Amz-Target: B2BI.DeleteProfile`
- CLI: `aws b2bi delete-profile`
- boto3: `delete_profile` (client `b2bi`)
- IAM actions: `b2bi:DeleteProfile`
- Idempotent

Request (`DeleteProfileRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `profileId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_-]+$` | Specifies the unique, system-generated identifier for the profile. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `DeleteProfile`, lines 2507-2512 of the model file, verbatim): Sample DeleteProfile call

```json
          {
            "title": "Sample DeleteProfile call",
            "input": {
              "profileId": "p-60fbc37c87f04fce9"
            }
          }
```

### `DeleteTransformer`

- Deletes the specified transformer. A transformer can take an EDI file as input and transform it into a JSON-or XML-formatted document. Alternatively, a transformer can take a JSON-or XML-formatted document as input and transform it into an EDI file.
- HTTP: `POST /` with `X-Amz-Target: B2BI.DeleteTransformer`
- CLI: `aws b2bi delete-transformer`
- boto3: `delete_transformer` (client `b2bi`)
- IAM actions: `b2bi:DeleteTransformer`
- Idempotent

Request (`DeleteTransformerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `transformerId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_-]+$` | Specifies the system-assigned unique identifier for the transformer. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `DeleteTransformer`, lines 2569-2574 of the model file, verbatim): Sample DeleteTransformer call

```json
          {
            "title": "Sample DeleteTransformer call",
            "input": {
              "transformerId": "tr-974c129999f84d8c9"
            }
          }
```

### `GenerateMapping`

- Takes sample input and output documents and uses Amazon Bedrock to generate a mapping automatically. Depending on the accuracy and other factors, you can then edit the mapping for your needs.<br>Note:<br>Before you can use the AI-assisted feature for Amazon Web Services B2B Data Interchange you must enable models in Amazon Bedrock. For details, see [AI-assisted template mapping prerequisites](https://docs.aws.amazon.com/b2bi/latest/userguide/ai-assisted-mapping.html#ai-assist-prereq) in the Amazon Web Services B2B Data Interchange User guide.<br>To generate a mapping, perform the following steps:<br>- Start with an X12 EDI document to use as the input.<br>- Call `TestMapping` using your EDI document.<br>- Use the output from the `TestMapping` operation as either input or output for your GenerateMapping call, along with your sample file.
- HTTP: `POST /` with `X-Amz-Target: B2BI.GenerateMapping`
- CLI: `aws b2bi generate-mapping`
- boto3: `generate_mapping` (client `b2bi`)
- IAM actions: `b2bi:GenerateMapping`
- Idempotent

Request (`GenerateMappingRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `inputFileContent` | string | yes | length 0..5000000 | Provide the contents of a sample X12 EDI file, either in JSON or XML format, to use as a starting point for the mapping. |
| `outputFileContent` | string | yes | length 0..5000000 | Provide the contents of a sample X12 EDI file, either in JSON or XML format, to use as a target for the mapping. |
| `mappingType` | [MappingType](shapes-1.md#mappingtype) | yes |  | Specify the mapping type: either `JSONATA` or `XSLT.` |

Response (`GenerateMappingResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `mappingTemplate` | string |  | Returns a mapping template based on your inputs. |
| `mappingAccuracy` | float | range 0.0..1.0 | Returns a percentage that estimates the accuracy of the generated mapping. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `GenerateMapping`, lines 2784-2795 of the model file, verbatim): Sample GenerateMapping call

```json
          {
            "title": "Sample GenerateMapping call",
            "input": {
              "inputFileContent": "Sample input file content",
              "outputFileContent": "Sample output file content",
              "mappingType": "JSONATA"
            },
            "output": {
              "mappingTemplate": "Sample mapping content",
              "mappingAccuracy": 0.95
            }
          }
```

### `GetCapability`

- Retrieves the details for the specified capability. A trading capability contains the information required to transform incoming EDI documents into JSON or XML outputs.
- HTTP: `POST /` with `X-Amz-Target: B2BI.GetCapability`
- CLI: `aws b2bi get-capability`
- boto3: `get_capability` (client `b2bi`)
- IAM actions: `b2bi:GetCapability`
- Read-only

Request (`GetCapabilityRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `capabilityId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_-]+$` | Specifies a system-assigned unique identifier for the capability. |

Response (`GetCapabilityResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `capabilityId` | string | length 1..64; pattern `^[a-zA-Z0-9_-]+$` | Returns a system-assigned unique identifier for the capability. |
| `capabilityArn` | string | length 1..255 | Returns an Amazon Resource Name (ARN) for a specific Amazon Web Services resource, such as a capability, partnership, profile, or transformer. |
| `name` | string | length 1..254 | Returns the name of the capability, used to identify it. |
| `type` | [CapabilityType](shapes-1.md#capabilitytype) |  | Returns the type of the capability. Currently, only `edi` is supported. |
| `configuration` | [CapabilityConfiguration](shapes-1.md#capabilityconfiguration) |  | Returns a structure that contains the details for a capability. |
| `instructionsDocuments` | list<[S3Location](shapes-1.md#s3location)> | length 0..5 | Returns one or more locations in Amazon S3, each specifying an EDI document that can be used with this capability. Each item contains the name of the bucket and the key, to identify the document's location. |
| `createdAt` | timestamp |  | Returns a timestamp for creation date and time of the capability. |
| `modifiedAt` | timestamp |  | Returns a timestamp for last time the capability was modified. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `GetCapability`, lines 2904-2942 of the model file, verbatim): Sample GetCapabilty call

```json
          {
            "title": "Sample GetCapabilty call",
            "input": {
              "capabilityId": "ca-963a8121e4fc4e348"
            },
            "output": {
              "capabilityArn": "arn:aws:b2bi:us-west-2:123456789012:capability/ca-963a8121e4fc4e348",
              "capabilityId": "ca-963a8121e4fc4e348",
              "configuration": {
                "edi": {
                  "type": {
                    "x12Details": {
                      "transactionSet": "X12_110",
                      "version": "VERSION_4010"
                    }
                  },
                  "inputLocation": {
                    "bucketName": "test-bucket",
                    "key": "input/"
                  },
                  "outputLocation": {
                    "bucketName": "test-bucket",
                    "key": "output/"
                  },
                  "transformerId": "tr-9a893cf536df4658b"
                }
              },
              "createdAt": "2023-11-01T21:51:05.504Z",
              "instructionsDocuments": [
                {
                  "bucketName": "test-bucket",
                  "key": "instructiondoc.txt"
                }
              ],
              "modifiedAt": "2023-11-02T21:51:05.504Z",
              "name": "b2biexample",
              "type": "edi"
            }
          }
```

### `GetPartnership`

- Retrieves the details for a partnership, based on the partner and profile IDs specified. A partnership represents the connection between you and your trading partner. It ties together a profile and one or more trading capabilities.
- HTTP: `POST /` with `X-Amz-Target: B2BI.GetPartnership`
- CLI: `aws b2bi get-partnership`
- boto3: `get_partnership` (client `b2bi`)
- IAM actions: `b2bi:GetPartnership`
- Read-only

Request (`GetPartnershipRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `partnershipId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_-]+$` | Specifies the unique, system-generated identifier for a partnership. |

Response (`GetPartnershipResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `profileId` | string | length 1..64; pattern `^[a-zA-Z0-9_-]+$` | Returns the unique, system-generated identifier for the profile connected to this partnership. |
| `partnershipId` | string | length 1..64; pattern `^[a-zA-Z0-9_-]+$` | Returns the unique, system-generated identifier for a partnership. |
| `partnershipArn` | string | length 1..255 | Returns an Amazon Resource Name (ARN) for a specific Amazon Web Services resource, such as a capability, partnership, profile, or transformer. |
| `name` | string | length 1..254 | Returns the display name of the partnership |
| `email` | string | length 5..254; pattern `^[\w\.\-]+@[\w\.\-]+$`; sensitive | Returns the email address associated with this trading partner. |
| `phone` | string | length 7..22; pattern `^\+?([0-9 \t\-()\/]{7,})(?:\s*(?:#\|x\.?\|ext\.?\|extension) \t*(\d+))?$`; sensitive | Returns the phone number associated with the partnership. |
| `capabilities` | list<string> |  | Returns one or more capabilities associated with this partnership. |
| `capabilityOptions` | [CapabilityOptions](shapes-1.md#capabilityoptions) |  |  |
| `tradingPartnerId` | string | length 1..64; pattern `^[a-zA-Z0-9_-]+$` | Returns the unique identifier for the partner for this partnership. |
| `createdAt` | timestamp |  | Returns a timestamp for creation date and time of the partnership. |
| `modifiedAt` | timestamp |  | Returns a timestamp that identifies the most recent date and time that the partnership was modified. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `GetPartnership`, lines 3058-3077 of the model file, verbatim): Sample GetPartnership call

```json
          {
            "title": "Sample GetPartnership call",
            "input": {
              "partnershipId": "ps-219fa02f5b4242af8"
            },
            "output": {
              "capabilities": [
                "ca-963a8121e4fc4e348"
              ],
              "createdAt": "2023-11-01T21:51:05.504Z",
              "email": "john@example.com",
              "modifiedAt": "2023-11-01T21:51:05.504Z",
              "name": "b2bipartner",
              "partnershipArn": "arn:aws:b2bi:us-west-2:123456789012:partnership/ps-219fa02f5b4242af8",
              "partnershipId": "ps-219fa02f5b4242af8",
              "phone": "5555555555",
              "profileId": "p-60fbc37c87f04fce9",
              "tradingPartnerId": "tp-2a17ca447f6f4a8a8"
            }
          }
```

### `GetProfile`

- Retrieves the details for the profile specified by the profile ID. A profile is the mechanism used to create the concept of a private network.
- HTTP: `POST /` with `X-Amz-Target: B2BI.GetProfile`
- CLI: `aws b2bi get-profile`
- boto3: `get_profile` (client `b2bi`)
- IAM actions: `b2bi:GetProfile`
- Read-only

Request (`GetProfileRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `profileId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_-]+$` | Specifies the unique, system-generated identifier for the profile. |

Response (`GetProfileResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `profileId` | string | length 1..64; pattern `^[a-zA-Z0-9_-]+$` | Returns the unique, system-generated identifier for the profile. |
| `profileArn` | string | length 1..255 | Returns an Amazon Resource Name (ARN) for a specific Amazon Web Services resource, such as a capability, partnership, profile, or transformer. |
| `name` | string | length 1..254 | Returns the name of the profile, used to identify it. |
| `email` | string | length 5..254; pattern `^[\w\.\-]+@[\w\.\-]+$`; sensitive | Returns the email address associated with this customer profile. |
| `phone` | string | length 7..22; pattern `^\+?([0-9 \t\-()\/]{7,})(?:\s*(?:#\|x\.?\|ext\.?\|extension) \t*(\d+))?$`; sensitive | Returns the phone number associated with the profile. |
| `businessName` | string | length 1..254 | Returns the name for the business associated with this profile. |
| `logging` | [Logging](shapes-1.md#logging) |  | Returns whether or not logging is enabled for this profile. |
| `logGroupName` | string | length 1..512 | Returns the name of the logging group. |
| `createdAt` | timestamp |  | Returns a timestamp for creation date and time of the transformer. |
| `modifiedAt` | timestamp |  | Returns a timestamp for last time the profile was modified. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `GetProfile`, lines 3209-3225 of the model file, verbatim): Sample GetProfile call

```json
          {
            "title": "Sample GetProfile call",
            "input": {
              "profileId": "p-60fbc37c87f04fce9"
            },
            "output": {
              "businessName": "John's Trucking",
              "createdAt": "2023-11-01T21:51:05.504Z",
              "email": "john@example.com",
              "logging": "ENABLED",
              "logGroupName": "b2bi/p-60fbc37c87f04fce9-Logs",
              "name": "Shipping Profile",
              "phone": "5555555555",
              "profileArn": "arn:aws:b2bi:us-west-2:123456789012:profile/p-60fbc37c87f04fce9",
              "profileId": "p-60fbc37c87f04fce9"
            }
          }
```

### `GetTransformer`

- Retrieves the details for the transformer specified by the transformer ID. A transformer can take an EDI file as input and transform it into a JSON-or XML-formatted document. Alternatively, a transformer can take a JSON-or XML-formatted document as input and transform it into an EDI file.
- HTTP: `POST /` with `X-Amz-Target: B2BI.GetTransformer`
- CLI: `aws b2bi get-transformer`
- boto3: `get_transformer` (client `b2bi`)
- IAM actions: `b2bi:GetTransformer`
- Read-only

Request (`GetTransformerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `transformerId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_-]+$` | Specifies the system-assigned unique identifier for the transformer. |

Response (`GetTransformerResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `transformerId` | string | length 1..64; pattern `^[a-zA-Z0-9_-]+$` | Returns the system-assigned unique identifier for the transformer. |
| `transformerArn` | string | length 1..255 | Returns an Amazon Resource Name (ARN) for a specific Amazon Web Services resource, such as a capability, partnership, profile, or transformer. |
| `name` | string | length 1..254; pattern `^[a-zA-Z0-9_-]{1,512}$` | Returns the name of the transformer, used to identify it. |
| `status` | [TransformerStatus](shapes-1.md#transformerstatus) |  | Returns the state of the newly created transformer. The transformer can be either `active` or `inactive`. For the transformer to be used in a capability, its status must `active`. |
| `createdAt` | timestamp |  | Returns a timestamp for creation date and time of the transformer. |
| `modifiedAt` | timestamp |  | Returns a timestamp for last time the transformer was modified. |
| `fileFormat` | [FileFormat](shapes-1.md#fileformat) | model default `"NOT_USED"`; deprecated: This is a legacy trait. Please use input-conversion or output-conversion. | Returns that the currently supported file formats for EDI transformations are `JSON` and `XML`. |
| `mappingTemplate` | string | length 0..350000; model default `"NOT_USED"`; deprecated: This is a legacy trait. Please use input-conversion or output-conversion. | Returns the mapping template for the transformer. This template is used to map the parsed EDI file using JSONata or XSLT. |
| `ediType` | [EdiType](shapes-1.md#editype) | deprecated: This is a legacy trait. Please use input-conversion or output-conversion. | Returns the details for the EDI standard that is being used for the transformer. Currently, only X12 is supported. X12 is a set of standards and corresponding messages that define specific business documents. |
| `sampleDocument` | string | length 0..1024; deprecated: This is a legacy trait. Please use input-conversion or output-conversion. | Returns a sample EDI document that is used by a transformer as a guide for processing the EDI data. |
| `inputConversion` | [InputConversion](shapes-1.md#inputconversion) |  | Returns the `InputConversion` object, which contains the format options for the inbound transformation. |
| `mapping` | [Mapping](shapes-1.md#mapping) |  | Returns the structure that contains the mapping template and its language (either XSLT or JSONATA). |
| `outputConversion` | [OutputConversion](shapes-1.md#outputconversion) |  | Returns the `OutputConversion` object, which contains the format options for the outbound transformation. |
| `sampleDocuments` | [SampleDocuments](shapes-1.md#sampledocuments) |  | Returns a structure that contains the Amazon S3 bucket and an array of the corresponding keys used to identify the location for your sample documents. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `GetTransformer`, lines 3353-3425 of the model file, verbatim): Sample GetTransformer call

```json
          {
            "title": "Sample GetTransformer call",
            "input": {
              "transformerId": "tr-974c129999f84d8c9"
            },
            "output": {
              "createdAt": "2023-11-01T21:51:05.504Z",
              "name": "transformX12",
              "inputConversion": {
                "fromFormat": "X12",
                "formatOptions": {
                  "x12": {
                    "transactionSet": "X12_110",
                    "version": "VERSION_4010"
                  }
                },
                "advancedOptions": {
                  "x12": {
                    "splitOptions": {
                      "splitBy": "NONE"
                    },
                    "validationOptions": {
                      "validationRules": [
                        {
                          "codeListValidationRule": {
                            "elementId": "1234",
                            "codesToAdd": [
                              "A",
                              "B",
                              "C"
                            ],
                            "codesToRemove": [
                              "X",
                              "Y",
                              "Z"
                            ]
                          }
                        },
                        {
                          "elementRequirementValidationRule": {
                            "elementPosition": "NM1-01",
                            "requirement": "MANDATORY"
                          }
                        },
                        {
                          "elementLengthValidationRule": {
                            "elementId": "5678",
                            "maxLength": 10,
                            "minLength": 2
                          }
                        }
                      ]
                    }
                  }
                }
              },
              "mapping": {
                "templateLanguage": "JSONATA",
                "template": "{}"
              },
              "sampleDocuments": {
                "bucketName": "test-bucket",
                "keys": [
                  {
                    "input": "sampleDoc.txt"
                  }
                ]
              },
              "status": "inactive",
              "transformerArn": "arn:aws:b2bi:us-west-2:123456789012:transformer/tr-974c129999f84d8c9",
              "transformerId": "tr-974c129999f84d8c9"
            }
          }
```

### `GetTransformerJob`

- Returns the details of the transformer run, based on the Transformer job ID.<br>Note:<br>If 30 days have elapsed since your transformer job was started, the system deletes it. So, if you run `GetTransformerJob` and supply a `transformerId` and `transformerJobId` for a job that was started more than 30 days previously, you receive a 404 response.
- HTTP: `POST /` with `X-Amz-Target: B2BI.GetTransformerJob`
- CLI: `aws b2bi get-transformer-job`
- boto3: `get_transformer_job` (client `b2bi`)
- IAM actions: `b2bi:GetTransformerJob`
- Read-only

Request (`GetTransformerJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `transformerJobId` | string | yes | length 25..25; pattern `^[a-zA-Z0-9_-]+$` | Specifies the unique, system-generated identifier for a transformer run. |
| `transformerId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_-]+$` | Specifies the system-assigned unique identifier for the transformer. |

Response (`GetTransformerJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `status` | [TransformerJobStatus](shapes-1.md#transformerjobstatus) |  | Returns the current state of the transformer job, either `running`, `succeeded`, or `failed`. |
| `outputFiles` | list<[S3Location](shapes-1.md#s3location)> |  | Returns the location for the output files. If the caller specified a directory for the output, then this contains the full path to the output file, including the file name generated by the service. |
| `message` | string |  | Returns an optional error message, which gets populated when the job is not run successfully. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `GetTransformerJob`, lines 3463-3479 of the model file, verbatim): Sample GetTransformerJob call

```json
          {
            "title": "Sample GetTransformerJob call",
            "input": {
              "transformerId": "tr-974c129999f84d8c9",
              "transformerJobId": "tj-vpYxfV7yQOqjMSYllEslLw"
            },
            "output": {
              "status": "succeeded",
              "outputFiles": [
                {
                  "bucketName": "gt-edi-test",
                  "key": "output/sample-214.edi.2023-11-01T10:44:03.353Z.json"
                }
              ],
              "message": "Transformed, writing output"
            }
          }
```

### `ListCapabilities`

- Lists the capabilities associated with your Amazon Web Services account for your current or specified region. A trading capability contains the information required to transform incoming EDI documents into JSON or XML outputs.
- HTTP: `POST /` with `X-Amz-Target: B2BI.ListCapabilities`
- CLI: `aws b2bi list-capabilities`
- boto3: `list_capabilities` (client `b2bi`)
- IAM actions: `b2bi:ListCapabilities`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `capabilities`
- Read-only

Request (`ListCapabilitiesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | no | length 1..2048 | When additional results are obtained from the command, a `NextToken` parameter is returned in the output. You can then pass the `NextToken` parameter in a subsequent command to continue listing additional resources. |
| `maxResults` | integer | no | range 1..100 | Specifies the maximum number of capabilities to return. |

Response (`ListCapabilitiesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `capabilities` | list<[CapabilitySummary](shapes-1.md#capabilitysummary)> |  | Returns one or more capabilities associated with this partnership. |
| `nextToken` | string | length 1..2048 | When additional results are obtained from the command, a `NextToken` parameter is returned in the output. You can then pass the `NextToken` parameter in a subsequent command to continue listing additional resources. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `ListCapabilities`, lines 3852-3870 of the model file, verbatim): Sample ListCapabilities call

```json
          {
            "title": "Sample ListCapabilities call",
            "input": {
              "maxResults": 50,
              "nextToken": "foo"
            },
            "output": {
              "capabilities": [
                {
                  "capabilityId": "ca-963a8121e4fc4e348",
                  "createdAt": "2023-11-01T21:51:05.504Z",
                  "modifiedAt": "2023-11-01T21:51:05.504Z",
                  "name": "b2biexample",
                  "type": "edi"
                }
              ],
              "nextToken": "foo"
            }
          }
```

### `ListPartnerships`

- Lists the partnerships associated with your Amazon Web Services account for your current or specified region. A partnership represents the connection between you and your trading partner. It ties together a profile and one or more trading capabilities.
- HTTP: `POST /` with `X-Amz-Target: B2BI.ListPartnerships`
- CLI: `aws b2bi list-partnerships`
- boto3: `list_partnerships` (client `b2bi`)
- IAM actions: `b2bi:ListPartnerships`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `partnerships`
- Read-only

Request (`ListPartnershipsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `profileId` | string | no | length 1..64; pattern `^[a-zA-Z0-9_-]+$` | Specifies the unique, system-generated identifier for the profile connected to this partnership. |
| `nextToken` | string | no | length 1..2048 | When additional results are obtained from the command, a `NextToken` parameter is returned in the output. You can then pass the `NextToken` parameter in a subsequent command to continue listing additional resources. |
| `maxResults` | integer | no | range 1..100 | Specifies the maximum number of capabilities to return. |

Response (`ListPartnershipsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `partnerships` | list<[PartnershipSummary](shapes-1.md#partnershipsummary)> |  | Specifies a list of your partnerships. |
| `nextToken` | string | length 1..2048 | When additional results are obtained from the command, a `NextToken` parameter is returned in the output. You can then pass the `NextToken` parameter in a subsequent command to continue listing additional resources. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `ListPartnerships`, lines 3957-3980 of the model file, verbatim): Sample ListPartnerships call

```json
          {
            "title": "Sample ListPartnerships call",
            "input": {
              "maxResults": 50,
              "nextToken": "foo",
              "profileId": "p-60fbc37c87f04fce9"
            },
            "output": {
              "nextToken": "string",
              "partnerships": [
                {
                  "capabilities": [
                    "ca-963a8121e4fc4e348"
                  ],
                  "createdAt": "2023-11-01T21:51:05.504Z",
                  "modifiedAt": "2023-11-01T21:51:05.504Z",
                  "name": "b2bipartner",
                  "partnershipId": "ps-219fa02f5b4242af8",
                  "profileId": "p-60fbc37c87f04fce9",
                  "tradingPartnerId": "tp-2a17ca447f6f4a8a8"
                }
              ]
            }
          }
```

### `ListProfiles`

- Lists the profiles associated with your Amazon Web Services account for your current or specified region. A profile is the mechanism used to create the concept of a private network.
- HTTP: `POST /` with `X-Amz-Target: B2BI.ListProfiles`
- CLI: `aws b2bi list-profiles`
- boto3: `list_profiles` (client `b2bi`)
- IAM actions: `b2bi:ListProfiles`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `profiles`
- Read-only

Request (`ListProfilesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | no | length 1..2048 | When additional results are obtained from the command, a `NextToken` parameter is returned in the output. You can then pass the `NextToken` parameter in a subsequent command to continue listing additional resources. |
| `maxResults` | integer | no | range 1..100 | Specifies the maximum number of profiles to return. |

Response (`ListProfilesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `profiles` | list<[ProfileSummary](shapes-1.md#profilesummary)> |  | Returns an array of `ProfileSummary` objects. |
| `nextToken` | string | length 1..2048 | When additional results are obtained from the command, a `NextToken` parameter is returned in the output. You can then pass the `NextToken` parameter in a subsequent command to continue listing additional resources. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `ListProfiles`, lines 4071-4090 of the model file, verbatim): Sample ListProfiles call

```json
          {
            "title": "Sample ListProfiles call",
            "input": {
              "maxResults": 50,
              "nextToken": "foo"
            },
            "output": {
              "nextToken": "foo",
              "profiles": [
                {
                  "businessName": "John's Trucking",
                  "createdAt": "2023-11-01T21:51:05.504Z",
                  "logging": "ENABLED",
                  "logGroupName": "b2bi/p-60fbc37c87f04fce9-Logs",
                  "name": "Shipping Profile",
                  "profileId": "p-60fbc37c87f04fce9"
                }
              ]
            }
          }
```

### `ListTagsForResource`

- Lists all of the tags associated with the Amazon Resource Name (ARN) that you specify. The resource can be a capability, partnership, profile, or transformer.
- HTTP: `POST /` with `X-Amz-Target: B2BI.ListTagsForResource`
- CLI: `aws b2bi list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `b2bi`)
- IAM actions: `b2bi:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 1..1011 | Requests the tags associated with a particular Amazon Resource Name (ARN). An ARN is an identifier for a specific Amazon Web Services resource, such as a capability, partnership, profile, or transformer. |

Response (`ListTagsForResourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Tags` | list<[Tag](shapes-1.md#tag)> | length 0..200 | Returns the key-value pairs assigned to ARNs that you can use to group and search for resources by type. You can attach this metadata to resources (capabilities, partnerships, and so on) for any purpose. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `ListTagsForResource`, lines 4171-4184 of the model file, verbatim): Sample ListTagsForResources call

```json
          {
            "title": "Sample ListTagsForResources call",
            "input": {
              "ResourceARN": "arn:aws:b2bi:us-west-2:123456789012:profile/p-60fbc37c87f04fce9"
            },
            "output": {
              "Tags": [
                {
                  "Key": "sampleKey",
                  "Value": "SampleValue"
                }
              ]
            }
          }
```

### `ListTransformers`

- Lists the available transformers. A transformer can take an EDI file as input and transform it into a JSON-or XML-formatted document. Alternatively, a transformer can take a JSON-or XML-formatted document as input and transform it into an EDI file.
- HTTP: `POST /` with `X-Amz-Target: B2BI.ListTransformers`
- CLI: `aws b2bi list-transformers`
- boto3: `list_transformers` (client `b2bi`)
- IAM actions: `b2bi:ListTransformers`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `transformers`
- Read-only

Request (`ListTransformersRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | no | length 1..2048 | When additional results are obtained from the command, a `NextToken` parameter is returned in the output. You can then pass the `NextToken` parameter in a subsequent command to continue listing additional resources. |
| `maxResults` | integer | no | range 1..100 | Specifies the number of items to return for the API response. |

Response (`ListTransformersResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `transformers` | list<[TransformerSummary](shapes-1.md#transformersummary)> |  | Returns an array of one or more transformer objects.<br>For each transformer, a `TransformerSummary` object is returned. The `TransformerSummary` contains all the details for a specific transformer. |
| `nextToken` | string | length 1..2048 | When additional results are obtained from the command, a `NextToken` parameter is returned in the output. You can then pass the `NextToken` parameter in a subsequent command to continue listing additional resources. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `ListTransformers`, lines 4249-4276 of the model file, verbatim): Sample ListTransformers call

```json
          {
            "title": "Sample ListTransformers call",
            "input": {
              "maxResults": 50,
              "nextToken": "foo"
            },
            "output": {
              "nextToken": "foo",
              "transformers": [
                {
                  "createdAt": "2023-11-01T21:51:05.504Z",
                  "ediType": {
                    "x12Details": {
                      "transactionSet": "X12_110",
                      "version": "VERSION_4010"
                    }
                  },
                  "fileFormat": "JSON",
                  "mappingTemplate": "$",
                  "modifiedAt": "2023-11-01T21:51:05.504Z",
                  "name": "transformJSON",
                  "sampleDocument": "s3://test-bucket/sampleDoc.txt",
                  "status": "inactive",
                  "transformerId": "tr-974c129999f84d8c9"
                }
              ]
            }
          }
```

### `StartTransformerJob`

- Runs a job, using a transformer, to parse input EDI (electronic data interchange) file into the output structures used by Amazon Web Services B2B Data Interchange.<br>If you only want to transform EDI (electronic data interchange) documents, you don't need to create profiles, partnerships or capabilities. Just create and configure a transformer, and then run the `StartTransformerJob` API to process your files.<br>Note:<br>The system stores transformer jobs for 30 days. During that period, you can run [GetTransformerJob](https://docs.aws.amazon.com/b2bi/latest/APIReference/API_GetTransformerJob.html) and supply its `transformerId` and `transformerJobId` to return details of the job.
- HTTP: `POST /` with `X-Amz-Target: B2BI.StartTransformerJob`
- CLI: `aws b2bi start-transformer-job`
- boto3: `start_transformer_job` (client `b2bi`)
- IAM actions: `b2bi:StartTransformerJob`
- Idempotent

Request (`StartTransformerJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `inputFile` | [S3Location](shapes-1.md#s3location) | yes |  | Specifies the location of the input file for the transformation. The location consists of an Amazon S3 bucket and prefix. |
| `outputLocation` | [S3Location](shapes-1.md#s3location) | yes |  | Specifies the location of the output file for the transformation. The location consists of an Amazon S3 bucket and prefix. |
| `transformerId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_-]+$` | Specifies the system-assigned unique identifier for the transformer. |
| `clientToken` | string | no |  | Reserved for future use. |

Response (`StartTransformerJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `transformerJobId` | string | length 25..25; pattern `^[a-zA-Z0-9_-]+$` | Returns the unique, system-generated identifier for a transformer run. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `StartTransformerJob`, lines 4942-4959 of the model file, verbatim): Sample StartTransformerJob call

```json
          {
            "title": "Sample StartTransformerJob call",
            "input": {
              "clientToken": "foo",
              "inputFile": {
                "bucketName": "test-bucket",
                "key": "input/inputFile.txt"
              },
              "outputLocation": {
                "bucketName": "test-bucket",
                "key": "output/"
              },
              "transformerId": "tr-974c129999f84d8c9"
            },
            "output": {
              "transformerJobId": "tj-vpYxfV7yQOqjMSYllEslLw"
            }
          }
```

### `TagResource`

- Attaches a key-value pair to a resource, as identified by its Amazon Resource Name (ARN). Resources are capability, partnership, profile, transformers and other entities.<br>There is no response returned from this call.
- HTTP: `POST /` with `X-Amz-Target: B2BI.TagResource`
- CLI: `aws b2bi tag-resource`
- boto3: `tag_resource` (client `b2bi`)
- IAM actions: `b2bi:TagResource`

Request (`TagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 1..1011 | Specifies an Amazon Resource Name (ARN) for a specific Amazon Web Services resource, such as a capability, partnership, profile, or transformer. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | yes | length 0..200 | Specifies the key-value pairs assigned to ARNs that you can use to group and search for resources by type. You can attach this metadata to resources (capabilities, partnerships, and so on) for any purpose. |

Response: none

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `TagResource`, lines 5126-5137 of the model file, verbatim): Sample TagResource call

```json
          {
            "title": "Sample TagResource call",
            "input": {
              "ResourceARN": "arn:aws:b2bi:us-west-2:123456789012:profile/p-60fbc37c87f04fce9",
              "Tags": [
                {
                  "Key": "sampleKey",
                  "Value": "SampleValue"
                }
              ]
            }
          }
```

### `TestConversion`

- This operation mimics the latter half of a typical Outbound EDI request. It takes an input JSON/XML in the B2Bi shape as input, converts it to an X12 EDI string, and return that string.
- HTTP: `POST /` with `X-Amz-Target: B2BI.TestConversion`
- CLI: `aws b2bi test-conversion`
- boto3: `test_conversion` (client `b2bi`)
- IAM actions: `b2bi:TestConversion`
- Idempotent

Request (`TestConversionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `source` | [ConversionSource](shapes-1.md#conversionsource) | yes |  | Specify the source file for an outbound EDI request. |
| `target` | [ConversionTarget](shapes-1.md#conversiontarget) | yes |  | Specify the format (X12 is the only currently supported format), and other details for the conversion target. |

Response (`TestConversionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `convertedFileContent` | string |  | Returns the converted file content. |
| `validationMessages` | list<string> |  | Returns an array of validation messages that Amazon Web Services B2B Data Interchange generates during the conversion process. These messages include both standard EDI validation results and custom validation messages when custom validation rules are configured. Custom validation messages provide detailed feedback on element length constraints, code list validations, and element requirement checks applied during the outbound EDI generation process. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `TestConversion`, lines 5217-5276 of the model file, verbatim): Sample TestConversion call

```json
          {
            "title": "Sample TestConversion call",
            "input": {
              "source": {
                "fileFormat": "JSON",
                "inputFile": {
                  "fileContent": "Sample file content"
                }
              },
              "target": {
                "fileFormat": "X12",
                "formatDetails": {
                  "x12": {
                    "transactionSet": "X12_110",
                    "version": "VERSION_4010"
                  }
                },
                "advancedOptions": {
                  "x12": {
                    "validationOptions": {
                      "validationRules": [
                        {
                          "codeListValidationRule": {
                            "elementId": "1280",
                            "codesToAdd": [
                              "X",
                              "Y",
                              "Z"
                            ],
                            "codesToRemove": [
                              "A",
                              "B",
                              "C"
                            ]
                          }
                        },
                        {
                          "elementRequirementValidationRule": {
                            "elementPosition": "NM1-01",
                            "requirement": "OPTIONAL"
                          }
                        },
                        {
                          "elementLengthValidationRule": {
                            "elementId": "0803",
                            "maxLength": 30,
                            "minLength": 5
                          }
                        }
                      ]
                    }
                  }
                }
              }
            },
            "output": {
              "convertedFileContent": "Sample converted file content",
              "validationMessages": []
            }
          }
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/b2bi/service/2022-06-23/b2bi-2022-06-23.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: input members of the operation `CreateTransformer`: `fileFormat` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This is a legacy trait. Please use input-conversion or output-conversion."); `mappingTemplate` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This is a legacy trait. Please use input-conversion or output-conversion."); `ediType` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This is a legacy trait. Please use input-conversion or output-conversion."); `sampleDocument` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This is a legacy trait. Please use input-conversion or output-conversion.").
- Deprecated: output members of the operation `CreateTransformer`: `fileFormat` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This is a legacy trait. Please use input-conversion or output-conversion."); `mappingTemplate` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This is a legacy trait. Please use input-conversion or output-conversion."); `ediType` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This is a legacy trait. Please use input-conversion or output-conversion."); `sampleDocument` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This is a legacy trait. Please use input-conversion or output-conversion.").
- Deprecated: output members of the operation `GetTransformer`: `fileFormat` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This is a legacy trait. Please use input-conversion or output-conversion."); `mappingTemplate` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This is a legacy trait. Please use input-conversion or output-conversion."); `ediType` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This is a legacy trait. Please use input-conversion or output-conversion."); `sampleDocument` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This is a legacy trait. Please use input-conversion or output-conversion.").
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_b2bi.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/b2bi/2022-06-23/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/b2bi/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
