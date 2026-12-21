---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/b2bi/service/2022-06-23/b2bi-2022-06-23.json
---

# AWS B2B Data Interchange operations (b2bi) (part 2/2)

## Signature / Usage

Operations of `b2bi` (sdkId `b2bi`, protocol `awsJson1_0`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `TestMapping`

- Maps the input file according to the provided template file. The API call downloads the file contents from the Amazon S3 location, and passes the contents in as a string, to the `inputFileContent` parameter.
- HTTP: `POST /` with `X-Amz-Target: B2BI.TestMapping`
- CLI: `aws b2bi test-mapping`
- boto3: `test_mapping` (client `b2bi`)
- IAM actions: `b2bi:TestMapping`
- Idempotent

Request (`TestMappingRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `inputFileContent` | string | yes | length 0..5000000 | Specify the contents of the EDI (electronic data interchange) XML or JSON file that is used as input for the transform. |
| `mappingTemplate` | string | yes | length 0..350000 | Specifies the mapping template for the transformer. This template is used to map the parsed EDI file using JSONata or XSLT.<br>Note:<br>This parameter is available for backwards compatibility. Use the [Mapping](https://docs.aws.amazon.com/b2bi/latest/APIReference/API_Mapping.html) data type instead. |
| `fileFormat` | [FileFormat](shapes-1.md#fileformat) | yes |  | Specifies that the currently supported file formats for EDI transformations are `JSON` and `XML`. |

Response (`TestMappingResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `mappedFileContent` | string |  | Returns a string for the mapping that can be used to identify the mapping. Similar to a fingerprint |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `TestMapping`, lines 5357-5367 of the model file, verbatim): Sample TestMapping call

```json
          {
            "title": "Sample TestMapping call",
            "input": {
              "fileFormat": "JSON",
              "inputFileContent": "Sample file content",
              "mappingTemplate": "$"
            },
            "output": {
              "mappedFileContent": "Sample file content"
            }
          }
```

### `TestParsing`

- Parses the input EDI (electronic data interchange) file. The input file has a file size limit of 250 KB.
- HTTP: `POST /` with `X-Amz-Target: B2BI.TestParsing`
- CLI: `aws b2bi test-parsing`
- boto3: `test_parsing` (client `b2bi`)
- IAM actions: `b2bi:TestParsing`
- Idempotent

Request (`TestParsingRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `inputFile` | [S3Location](shapes-1.md#s3location) | yes |  | Specifies an `S3Location` object, which contains the Amazon S3 bucket and prefix for the location of the input file. |
| `fileFormat` | [FileFormat](shapes-1.md#fileformat) | yes |  | Specifies that the currently supported file formats for EDI transformations are `JSON` and `XML`. |
| `ediType` | [EdiType](shapes-1.md#editype) | yes |  | Specifies the details for the EDI standard that is being used for the transformer. Currently, only X12 is supported. X12 is a set of standards and corresponding messages that define specific business documents. |
| `advancedOptions` | [AdvancedOptions](shapes-1.md#advancedoptions) | no |  | Specifies advanced options for parsing the input EDI file. These options allow for more granular control over the parsing process, including split options for X12 files. |

Response (`TestParsingResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `parsedFileContent` | string |  | Returns the contents of the input file being tested, parsed according to the specified EDI (electronic data interchange) type. |
| `parsedSplitFileContents` | list<string> |  | Returns an array of parsed file contents when the input file is split according to the specified split options. Each element in the array represents a separate split file's parsed content. |
| `validationMessages` | list<string> |  | Returns an array of validation messages generated during EDI validation. These messages provide detailed information about validation errors, warnings, or confirmations based on the configured X12 validation rules such as element length constraints, code list validations, and element requirement checks. This field is populated when the `TestParsing` API validates EDI documents. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `TestParsing`, lines 5458-5476 of the model file, verbatim): Sample TestParsing call

```json
          {
            "title": "Sample TestParsing call",
            "input": {
              "ediType": {
                "x12Details": {
                  "transactionSet": "X12_110",
                  "version": "VERSION_4010"
                }
              },
              "fileFormat": "JSON",
              "inputFile": {
                "bucketName": "test-bucket",
                "key": "sampleFile.txt"
              }
            },
            "output": {
              "parsedFileContent": "Sample parsed file content"
            }
          },
```

Example from the model (`smithy.api#examples` of `TestParsing`, lines 5477-5502 of the model file, verbatim): Sample TestParsing call without EDI Splitting

```json
          {
            "title": "Sample TestParsing call without EDI Splitting",
            "input": {
              "ediType": {
                "x12Details": {
                  "transactionSet": "X12_110",
                  "version": "VERSION_4010"
                }
              },
              "fileFormat": "JSON",
              "advancedOptions": {
                "x12": {
                  "splitOptions": {
                    "splitBy": "NONE"
                  }
                }
              },
              "inputFile": {
                "bucketName": "test-bucket",
                "key": "sampleFile.txt"
              }
            },
            "output": {
              "parsedFileContent": "Sample parsed file content"
            }
          },
```

Example from the model (`smithy.api#examples` of `TestParsing`, lines 5503-5532 of the model file, verbatim): Sample TestParsing call with EDI Splitting by Transaction

```json
          {
            "title": "Sample TestParsing call with EDI Splitting by Transaction",
            "input": {
              "ediType": {
                "x12Details": {
                  "transactionSet": "X12_110",
                  "version": "VERSION_4010"
                }
              },
              "fileFormat": "JSON",
              "advancedOptions": {
                "x12": {
                  "splitOptions": {
                    "splitBy": "TRANSACTION"
                  }
                }
              },
              "inputFile": {
                "bucketName": "test-bucket",
                "key": "sampleFile.txt"
              }
            },
            "output": {
              "parsedFileContent": "",
              "parsedSplitFileContents": [
                "sample split parsed file content",
                "sample split parsed file content"
              ]
            }
          },
```

Example from the model (`smithy.api#examples` of `TestParsing`, lines 5533-5591 of the model file, verbatim): Sample TestParsing call with Validation Options

```json
          {
            "title": "Sample TestParsing call with Validation Options",
            "input": {
              "ediType": {
                "x12Details": {
                  "transactionSet": "X12_110",
                  "version": "VERSION_4010"
                }
              },
              "fileFormat": "JSON",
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
              },
              "inputFile": {
                "bucketName": "test-bucket",
                "key": "sampleFile.txt"
              }
            },
            "output": {
              "parsedFileContent": "",
              "parsedSplitFileContents": [
                "sample split parsed file content",
                "sample split parsed file content"
              ]
            }
          }
```

### `UntagResource`

- Detaches a key-value pair from the specified resource, as identified by its Amazon Resource Name (ARN). Resources are capability, partnership, profile, transformers and other entities.
- HTTP: `POST /` with `X-Amz-Target: B2BI.UntagResource`
- CLI: `aws b2bi untag-resource`
- boto3: `untag_resource` (client `b2bi`)
- IAM actions: `b2bi:UntagResource`
- Idempotent

Request (`UntagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 1..1011 | Specifies an Amazon Resource Name (ARN) for a specific Amazon Web Services resource, such as a capability, partnership, profile, or transformer. |
| `TagKeys` | list<string> | yes | length 0..200 | Specifies the key-value pairs assigned to ARNs that you can use to group and search for resources by type. You can attach this metadata to resources (capabilities, partnerships, and so on) for any purpose. |

Response: none

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `UntagResource`, lines 5954-5962 of the model file, verbatim): Sample UntagResource call

```json
          {
            "title": "Sample UntagResource call",
            "input": {
              "ResourceARN": "arn:aws:b2bi:us-west-2:123456789012:profile/p-60fbc37c87f04fce9",
              "TagKeys": [
                "sampleKey"
              ]
            }
          }
```

### `UpdateCapability`

- Updates some of the parameters for a capability, based on the specified parameters. A trading capability contains the information required to transform incoming EDI documents into JSON or XML outputs.
- HTTP: `POST /` with `X-Amz-Target: B2BI.UpdateCapability`
- CLI: `aws b2bi update-capability`
- boto3: `update_capability` (client `b2bi`)
- IAM actions: `b2bi:UpdateCapability`
- Idempotent

Request (`UpdateCapabilityRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `capabilityId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_-]+$` | Specifies a system-assigned unique identifier for the capability. |
| `name` | string | no | length 1..254 | Specifies a new name for the capability, to replace the existing name. |
| `configuration` | [CapabilityConfiguration](shapes-1.md#capabilityconfiguration) | no |  | Specifies a structure that contains the details for a capability. |
| `instructionsDocuments` | list<[S3Location](shapes-1.md#s3location)> | no | length 0..5 | Specifies one or more locations in Amazon S3, each specifying an EDI document that can be used with this capability. Each item contains the name of the bucket and the key, to identify the document's location. |

Response (`UpdateCapabilityResponse`):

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

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `UpdateCapability`, lines 6034-6098 of the model file, verbatim): Sample UpdateCapability call

```json
          {
            "title": "Sample UpdateCapability call",
            "input": {
              "capabilityId": "ca-963a8121e4fc4e348",
              "name": "b2biexample",
              "instructionsDocuments": [
                {
                  "bucketName": "test-bucket",
                  "key": "instructiondoc.txt"
                }
              ],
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
              }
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
              "modifiedAt": "2023-11-01T21:51:05.504Z",
              "name": "b2biexample",
              "type": "edi"
            }
          }
```

### `UpdatePartnership`

- Updates some of the parameters for a partnership between a customer and trading partner. A partnership represents the connection between you and your trading partner. It ties together a profile and one or more trading capabilities.
- HTTP: `POST /` with `X-Amz-Target: B2BI.UpdatePartnership`
- CLI: `aws b2bi update-partnership`
- boto3: `update_partnership` (client `b2bi`)
- IAM actions: `b2bi:UpdatePartnership`
- Idempotent

Request (`UpdatePartnershipRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `partnershipId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_-]+$` | Specifies the unique, system-generated identifier for a partnership. |
| `name` | string | no | length 1..254 | The name of the partnership, used to identify it. |
| `capabilities` | list<string> | no |  | List of the capabilities associated with this partnership. |
| `capabilityOptions` | [CapabilityOptions](shapes-1.md#capabilityoptions) | no |  | To update, specify the structure that contains the details for the associated capabilities. |

Response (`UpdatePartnershipResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `profileId` | string | length 1..64; pattern `^[a-zA-Z0-9_-]+$` | Returns the unique, system-generated identifier for the profile connected to this partnership. |
| `partnershipId` | string | length 1..64; pattern `^[a-zA-Z0-9_-]+$` | Returns the unique, system-generated identifier for a partnership. |
| `partnershipArn` | string | length 1..255 | Returns an Amazon Resource Name (ARN) for a specific Amazon Web Services resource, such as a capability, partnership, profile, or transformer. |
| `name` | string | length 1..254 | The name of the partnership, used to identify it. |
| `email` | string | length 5..254; pattern `^[\w\.\-]+@[\w\.\-]+$`; sensitive | Returns the email address associated with this trading partner. |
| `phone` | string | length 7..22; pattern `^\+?([0-9 \t\-()\/]{7,})(?:\s*(?:#\|x\.?\|ext\.?\|extension) \t*(\d+))?$`; sensitive | Returns the phone number associated with the partnership. |
| `capabilities` | list<string> |  | Returns one or more capabilities associated with this partnership. |
| `capabilityOptions` | [CapabilityOptions](shapes-1.md#capabilityoptions) |  | Returns the structure that contains the details for the associated capabilities. |
| `tradingPartnerId` | string | length 1..64; pattern `^[a-zA-Z0-9_-]+$` | Returns the unique, system-generated identifier for a trading partner. |
| `createdAt` | timestamp |  | Returns a timestamp that identifies the most recent date and time that the partnership was modified. |
| `modifiedAt` | timestamp |  | Returns a timestamp that identifies the most recent date and time that the partnership was modified. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `UpdatePartnership`, lines 6242-6265 of the model file, verbatim): Sample UpdatePartnership call

```json
          {
            "title": "Sample UpdatePartnership call",
            "input": {
              "capabilities": [
                "ca-963a8121e4fc4e348"
              ],
              "name": "b2bipartner",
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
              "partnershipArn": "arn:aws:b2bi:us-west-2:123456789012:partnership/ps-60fbc37c87f04fce9",
              "partnershipId": "ps-219fa02f5b4242af8",
              "phone": "5555555555",
              "profileId": "p-60fbc37c87f04fce9",
              "tradingPartnerId": "tp-2a17ca447f6f4a8a8"
            }
          }
```

### `UpdateProfile`

- Updates the specified parameters for a profile. A profile is the mechanism used to create the concept of a private network.
- HTTP: `POST /` with `X-Amz-Target: B2BI.UpdateProfile`
- CLI: `aws b2bi update-profile`
- boto3: `update_profile` (client `b2bi`)
- IAM actions: `b2bi:UpdateProfile`
- Idempotent

Request (`UpdateProfileRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `profileId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_-]+$` | Specifies the unique, system-generated identifier for the profile. |
| `name` | string | no | length 1..254 | The name of the profile, used to identify it. |
| `email` | string | no | length 5..254; pattern `^[\w\.\-]+@[\w\.\-]+$`; sensitive | Specifies the email address associated with this customer profile. |
| `phone` | string | no | length 7..22; pattern `^\+?([0-9 \t\-()\/]{7,})(?:\s*(?:#\|x\.?\|ext\.?\|extension) \t*(\d+))?$`; sensitive | Specifies the phone number associated with the profile. |
| `businessName` | string | no | length 1..254 | Specifies the name for the business associated with this profile. |

Response (`UpdateProfileResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `profileId` | string | length 1..64; pattern `^[a-zA-Z0-9_-]+$` | Returns the unique, system-generated identifier for the profile. |
| `profileArn` | string | length 1..255 | Returns an Amazon Resource Name (ARN) for the profile. |
| `name` | string | length 1..254 | Returns the name of the profile. |
| `email` | string | length 5..254; pattern `^[\w\.\-]+@[\w\.\-]+$`; sensitive | Returns the email address associated with this customer profile. |
| `phone` | string | length 7..22; pattern `^\+?([0-9 \t\-()\/]{7,})(?:\s*(?:#\|x\.?\|ext\.?\|extension) \t*(\d+))?$`; sensitive | Returns the phone number associated with the profile. |
| `businessName` | string | length 1..254 | Returns the name for the business associated with this profile. |
| `logging` | [Logging](shapes-1.md#logging) |  | Specifies whether or not logging is enabled for this profile. |
| `logGroupName` | string | length 1..512 | Returns the name of the logging group. |
| `createdAt` | timestamp |  | Returns a timestamp for creation date and time of the profile. |
| `modifiedAt` | timestamp |  | Returns a timestamp for last time the profile was modified. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `UpdateProfile`, lines 6425-6446 of the model file, verbatim): Sample UpdateProfile call

```json
          {
            "title": "Sample UpdateProfile call",
            "input": {
              "businessName": "John's Shipping",
              "email": "john@example.com",
              "name": "Shipping Profile",
              "phone": "5555555555",
              "profileId": "p-60fbc37c87f04fce9"
            },
            "output": {
              "businessName": "John's Trucking",
              "createdAt": "2023-11-01T21:51:05.504Z",
              "email": "john@example.com",
              "logging": "ENABLED",
              "logGroupName": "b2bi/p-60fbc37c87f04fce9-Logs",
              "modifiedAt": "2023-11-02T21:51:05.504Z",
              "name": "Shipping Profile",
              "phone": "5555555555",
              "profileArn": "arn:aws:b2bi:us-west-2:123456789012:profile/p-60fbc37c87f04fce9",
              "profileId": "p-60fbc37c87f04fce9"
            }
          }
```

### `UpdateTransformer`

- Updates the specified parameters for a transformer. A transformer can take an EDI file as input and transform it into a JSON-or XML-formatted document. Alternatively, a transformer can take a JSON-or XML-formatted document as input and transform it into an EDI file.
- HTTP: `POST /` with `X-Amz-Target: B2BI.UpdateTransformer`
- CLI: `aws b2bi update-transformer`
- boto3: `update_transformer` (client `b2bi`)
- IAM actions: `b2bi:UpdateTransformer`
- Idempotent

Request (`UpdateTransformerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `transformerId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_-]+$` | Specifies the system-assigned unique identifier for the transformer. |
| `name` | string | no | length 1..254; pattern `^[a-zA-Z0-9_-]{1,512}$` | Specify a new name for the transformer, if you want to update it. |
| `status` | [TransformerStatus](shapes-1.md#transformerstatus) | no |  | Specifies the transformer's status. You can update the state of the transformer from `inactive` to `active`. |
| `fileFormat` | [FileFormat](shapes-1.md#fileformat) | no | deprecated: This is a legacy trait. Please use input-conversion or output-conversion. | Specifies that the currently supported file formats for EDI transformations are `JSON` and `XML`. |
| `mappingTemplate` | string | no | length 0..350000; deprecated: This is a legacy trait. Please use input-conversion or output-conversion. | Specifies the mapping template for the transformer. This template is used to map the parsed EDI file using JSONata or XSLT.<br>Note:<br>This parameter is available for backwards compatibility. Use the [Mapping](https://docs.aws.amazon.com/b2bi/latest/APIReference/API_Mapping.html) data type instead. |
| `ediType` | [EdiType](shapes-1.md#editype) | no | deprecated: This is a legacy trait. Please use input-conversion or output-conversion. | Specifies the details for the EDI standard that is being used for the transformer. Currently, only X12 is supported. X12 is a set of standards and corresponding messages that define specific business documents. |
| `sampleDocument` | string | no | length 0..1024; deprecated: This is a legacy trait. Please use input-conversion or output-conversion. | Specifies a sample EDI document that is used by a transformer as a guide for processing the EDI data. |
| `inputConversion` | [InputConversion](shapes-1.md#inputconversion) | no |  | To update, specify the `InputConversion` object, which contains the format options for the inbound transformation. |
| `mapping` | [Mapping](shapes-1.md#mapping) | no |  | Specify the structure that contains the mapping template and its language (either XSLT or JSONATA). |
| `outputConversion` | [OutputConversion](shapes-1.md#outputconversion) | no |  | To update, specify the `OutputConversion` object, which contains the format options for the outbound transformation. |
| `sampleDocuments` | [SampleDocuments](shapes-1.md#sampledocuments) | no |  | Specify a structure that contains the Amazon S3 bucket and an array of the corresponding keys used to identify the location for your sample documents. |

Response (`UpdateTransformerResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `transformerId` | string | length 1..64; pattern `^[a-zA-Z0-9_-]+$` | Returns the system-assigned unique identifier for the transformer. |
| `transformerArn` | string | length 1..255 | Returns an Amazon Resource Name (ARN) for a specific Amazon Web Services resource, such as a capability, partnership, profile, or transformer. |
| `name` | string | length 1..254; pattern `^[a-zA-Z0-9_-]{1,512}$` | Returns the name of the transformer. |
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

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `UpdateTransformer`, lines 6608-6743 of the model file, verbatim): Sample UpdateTransformer call

```json
          {
            "title": "Sample UpdateTransformer call",
            "input": {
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
              "name": "transformX12",
              "status": "inactive",
              "transformerId": "tr-974c129999f84d8c9"
            },
            "output": {
              "createdAt": "2023-11-01T21:51:05.504Z",
              "modifiedAt": "2023-11-02T22:31:05.504Z",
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

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/b2bi/service/2022-06-23/b2bi-2022-06-23.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: input members of the operation `UpdateTransformer`: `fileFormat` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This is a legacy trait. Please use input-conversion or output-conversion."); `mappingTemplate` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This is a legacy trait. Please use input-conversion or output-conversion."); `ediType` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This is a legacy trait. Please use input-conversion or output-conversion."); `sampleDocument` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This is a legacy trait. Please use input-conversion or output-conversion.").
- Deprecated: output members of the operation `UpdateTransformer`: `fileFormat` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This is a legacy trait. Please use input-conversion or output-conversion."); `mappingTemplate` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This is a legacy trait. Please use input-conversion or output-conversion."); `ediType` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This is a legacy trait. Please use input-conversion or output-conversion."); `sampleDocument` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This is a legacy trait. Please use input-conversion or output-conversion.").
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_b2bi.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/b2bi/2022-06-23/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/b2bi/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
