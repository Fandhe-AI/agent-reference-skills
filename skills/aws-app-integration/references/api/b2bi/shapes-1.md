---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/b2bi/service/2022-06-23/b2bi-2022-06-23.json
---

# AWS B2B Data Interchange data types (b2bi)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `b2bi`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/b2bi/service/2022-06-23/b2bi-2022-06-23.json#L1089-L1099 (shape `CapabilityType`, lines 1089-1099 of the model file, verbatim):

```json
    "com.amazonaws.b2bi#CapabilityType": {
      "type": "enum",
      "members": {
        "EDI": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "edi"
          }
        }
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You do not have sufficient access to perform this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | length 10..1024 |  |

### AdvancedOptions

- Kind: structure
- A structure that contains advanced options for EDI processing. Currently, only X12 advanced options are supported.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `x12` | [X12AdvancedOptions](shapes-1.md#x12advancedoptions) | no |  | A structure that contains X12-specific advanced options, such as split options for processing X12 EDI files. |

### CapabilityConfiguration

- Kind: union
- A capability object. Currently, only EDI (electronic data interchange) capabilities are supported. A trading capability contains the information required to transform incoming EDI documents into JSON or XML outputs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `edi` | [EdiConfiguration](shapes-1.md#ediconfiguration) | no |  | An EDI (electronic data interchange) configuration object. |

### CapabilityDirection

- Kind: enum

| Value | Description |
|---|---|
| `INBOUND` |  |
| `OUTBOUND` |  |

### CapabilityOptions

- Kind: structure
- Contains the details for an Outbound EDI capability.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `outboundEdi` | [OutboundEdiOptions](shapes-1.md#outboundedioptions) | no |  | A structure that contains the outbound EDI options. |
| `inboundEdi` | [InboundEdiOptions](shapes-1.md#inboundedioptions) | no |  | A structure that contains the inbound EDI options for the capability. |

### CapabilitySummary

- Kind: structure
- Returns the capability summary details. A trading capability contains the information required to transform incoming EDI documents into JSON or XML outputs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `capabilityId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_-]+$` | Returns a system-assigned unique identifier for the capability. |
| `name` | string | yes | length 1..254 | The display name of the capability. |
| `type` | [CapabilityType](shapes-1.md#capabilitytype) | yes |  | Returns the type of the capability. Currently, only `edi` is supported. |
| `createdAt` | timestamp | yes |  | Returns a timestamp for creation date and time of the capability. |
| `modifiedAt` | timestamp | no |  | Returns a timestamp that identifies the most recent date and time that the capability was modified. |

### CapabilityType

- Kind: enum

| Value | Description |
|---|---|
| `edi` |  |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- A conflict exception is thrown when you attempt to delete a resource (such as a profile or a capability) that is being used by other resources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | length 10..1024 |  |

### ConversionSource

- Kind: structure
- Describes the input for an outbound transformation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `fileFormat` | [ConversionSourceFormat](shapes-1.md#conversionsourceformat) | yes |  | The format for the input file: either JSON or XML. |
| `inputFile` | [InputFileSource](shapes-1.md#inputfilesource) | yes |  | File to be converted |

### ConversionSourceFormat

- Kind: enum

| Value | Description |
|---|---|
| `JSON` |  |
| `XML` |  |

### ConversionTarget

- Kind: structure
- Provide a sample of what the output of the transformation should look like.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `fileFormat` | [ConversionTargetFormat](shapes-1.md#conversiontargetformat) | yes |  | Currently, only X12 format is supported. |
| `formatDetails` | [ConversionTargetFormatDetails](shapes-1.md#conversiontargetformatdetails) | no |  | A structure that contains the formatting details for the conversion target. |
| `outputSampleFile` | [OutputSampleFileSource](shapes-1.md#outputsamplefilesource) | no |  | Customer uses this to provide a sample on what should file look like after conversion X12 EDI use case around this would be discovering the file syntax |
| `advancedOptions` | [AdvancedOptions](shapes-1.md#advancedoptions) | no |  |  |

### ConversionTargetFormat

- Kind: enum

| Value | Description |
|---|---|
| `X12` |  |

### ConversionTargetFormatDetails

- Kind: union
- Contains a structure describing the X12 details for the conversion target.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `x12` | [X12Details](shapes-1.md#x12details) | no |  |  |

### EdiConfiguration

- Kind: structure
- Specifies the details for the EDI (electronic data interchange) transformation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `capabilityDirection` | [CapabilityDirection](shapes-1.md#capabilitydirection) | no |  | Specifies whether this is capability is for inbound or outbound transformations. |
| `type` | [EdiType](shapes-1.md#editype) | yes |  | Returns the type of the capability. Currently, only `edi` is supported. |
| `inputLocation` | [S3Location](shapes-1.md#s3location) | yes |  | Contains the Amazon S3 bucket and prefix for the location of the input file, which is contained in an `S3Location` object. |
| `outputLocation` | [S3Location](shapes-1.md#s3location) | yes |  | Contains the Amazon S3 bucket and prefix for the location of the output file, which is contained in an `S3Location` object. |
| `transformerId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_-]+$` | Returns the system-assigned unique identifier for the transformer. |

### EdiType

- Kind: union
- Specifies the details for the EDI standard that is being used for the transformer. Currently, only X12 is supported. X12 is a set of standards and corresponding messages that define specific business documents.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `x12Details` | [X12Details](shapes-1.md#x12details) | no |  | Returns the details for the EDI standard that is being used for the transformer. Currently, only X12 is supported. X12 is a set of standards and corresponding messages that define specific business documents. |

### ElementRequirement

- Kind: enum

| Value | Description |
|---|---|
| `OPTIONAL` |  |
| `MANDATORY` |  |

### FileFormat

- Kind: enum

| Value | Description |
|---|---|
| `XML` |  |
| `JSON` |  |
| `NOT_USED` |  |

### FormatOptions

- Kind: union
- A structure that contains the X12 transaction set and version.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `x12` | [X12Details](shapes-1.md#x12details) | no |  |  |

### FromFormat

- Kind: enum

| Value | Description |
|---|---|
| `X12` |  |

### InboundEdiOptions

- Kind: structure
- Contains options for processing inbound EDI files. These options allow for customizing how incoming EDI documents are processed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `x12` | [X12InboundEdiOptions](shapes-1.md#x12inboundedioptions) | no |  | A structure that contains X12-specific options for processing inbound X12 EDI files. |

### InputConversion

- Kind: structure
- Contains the input formatting options for an inbound transformer (takes an X12-formatted EDI document as input and converts it to JSON or XML.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `fromFormat` | [FromFormat](shapes-1.md#fromformat) | yes |  | The format for the transformer input: currently on `X12` is supported. |
| `formatOptions` | [FormatOptions](shapes-1.md#formatoptions) | no |  | A structure that contains the formatting options for an inbound transformer. |
| `advancedOptions` | [AdvancedOptions](shapes-1.md#advancedoptions) | no |  | Specifies advanced options for the input conversion process. These options provide additional control over how EDI files are processed during transformation. |

### InputFileSource

- Kind: union
- The input file to use for an outbound transformation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `fileContent` | string | no | length 1..5000000 | Specify the input contents, as a string, for the source of an outbound transformation. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- This exception is thrown when an error occurs in the Amazon Web Services B2B Data Interchange service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | length 10..1024 |  |
| `retryAfterSeconds` | integer | no |  | The server attempts to retry a failed command. |

### LineTerminator

- Kind: enum

| Value | Description |
|---|---|
| `CRLF` |  |
| `LF` |  |
| `CR` |  |

### Logging

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### Mapping

- Kind: structure
- Specifies the mapping template for the transformer. This template is used to map the parsed EDI file using JSONata or XSLT.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `templateLanguage` | [MappingTemplateLanguage](shapes-1.md#mappingtemplatelanguage) | yes |  | The transformation language for the template, either XSLT or JSONATA. |
| `template` | string | no | length 0..350000 | A string that represents the mapping template, in the transformation language specified in `templateLanguage`. |

### MappingTemplateLanguage

- Kind: enum

| Value | Description |
|---|---|
| `XSLT` |  |
| `JSONATA` |  |

### MappingType

- Kind: enum

| Value | Description |
|---|---|
| `JSONATA` |  |
| `XSLT` |  |

### OutboundEdiOptions

- Kind: union
- A container for outbound EDI options.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `x12` | [X12Envelope](shapes-1.md#x12envelope) | no |  | A structure that contains an X12 envelope structure. |

### OutputConversion

- Kind: structure
- Contains the formatting options for an outbound transformer (takes JSON or XML as input and converts it to an EDI document (currently only X12 format is supported).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `toFormat` | [ToFormat](shapes-1.md#toformat) | yes |  | The format for the output from an outbound transformer: only X12 is currently supported. |
| `formatOptions` | [FormatOptions](shapes-1.md#formatoptions) | no |  | A structure that contains the X12 transaction set and version for the transformer output. |
| `advancedOptions` | [AdvancedOptions](shapes-1.md#advancedoptions) | no |  |  |

### OutputSampleFileSource

- Kind: union
- Container for the location of a sample file used for outbound transformations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `fileLocation` | [S3Location](shapes-1.md#s3location) | no |  |  |

### PartnershipSummary

- Kind: structure
- A structure that contains the details for a partnership. A partnership represents the connection between you and your trading partner. It ties together a profile and one or more trading capabilities.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `profileId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_-]+$` | Returns the unique, system-generated identifier for the profile connected to this partnership. |
| `partnershipId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_-]+$` | Returns the unique, system-generated identifier for a partnership. |
| `name` | string | no | length 1..254 | Returns the name of the partnership. |
| `capabilities` | list<string> | no |  | Returns one or more capabilities associated with this partnership. |
| `capabilityOptions` | [CapabilityOptions](shapes-1.md#capabilityoptions) | no |  |  |
| `tradingPartnerId` | string | no | length 1..64; pattern `^[a-zA-Z0-9_-]+$` | Returns the unique, system-generated identifier for a trading partner. |
| `createdAt` | timestamp | yes |  | Returns a timestamp for creation date and time of the partnership. |
| `modifiedAt` | timestamp | no |  | Returns a timestamp that identifies the most recent date and time that the partnership was modified. |

### ProfileSummary

- Kind: structure
- Contains the details for a profile. A profile is the mechanism used to create the concept of a private network.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `profileId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_-]+$` | Returns the unique, system-generated identifier for the profile. |
| `name` | string | yes | length 1..254 | Returns the display name for profile. |
| `businessName` | string | yes | length 1..254 | Returns the name for the business associated with this profile. |
| `logging` | [Logging](shapes-1.md#logging) | no |  | Specifies whether or not logging is enabled for this profile. |
| `logGroupName` | string | no | length 1..512 | Returns the name of the logging group. |
| `createdAt` | timestamp | yes |  | Returns the timestamp for creation date and time of the profile. |
| `modifiedAt` | timestamp | no |  | Returns the timestamp that identifies the most recent date and time that the profile was modified. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- Occurs when the requested resource does not exist, or cannot be found. In some cases, the resource exists in a region other than the region specified in the API call.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | length 10..1024 |  |

### S3Location

- Kind: structure
- Specifies the details for the Amazon S3 file location that is being used with Amazon Web Services B2B Data Interchange. File locations in Amazon S3 are identified using a combination of the bucket and key.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bucketName` | string | no | length 3..63 | Specifies the name of the Amazon S3 bucket. |
| `key` | string | no | length 0..1024 | Specifies the Amazon S3 key for the file location. |

### SampleDocumentKeys

- Kind: structure
- An array of the Amazon S3 keys used to identify the location for your sample documents.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `input` | string | no | length 0..1024 | An array of keys for your input sample documents. |
| `output` | string | no | length 0..1024 | An array of keys for your output sample documents. |

### SampleDocuments

- Kind: structure
- Describes a structure that contains the Amazon S3 bucket and an array of the corresponding keys used to identify the location for your sample documents.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bucketName` | string | yes | length 3..63 | Contains the Amazon S3 bucket that is used to hold your sample documents. |
| `keys` | list<[SampleDocumentKeys](shapes-1.md#sampledocumentkeys)> | yes |  | Contains an array of the Amazon S3 keys used to identify the location for your sample documents. |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- Occurs when the calling command attempts to exceed one of the service quotas, for example trying to create a capability when you already have the maximum number of capabilities allowed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | length 10..1024 |  |
| `resourceId` | string | yes |  | The ID for the resource that exceeded the quota, which caused the exception. |
| `resourceType` | string | yes |  | The resource type (profile, partnership, transformer, or capability) that exceeded the quota, which caused the exception. |
| `serviceCode` | string | yes |  | The code responsible for exceeding the quota, which caused the exception. |
| `quotaCode` | string | yes |  | The quota that was exceeded, which caused the exception. |

### Tag

- Kind: structure
- Creates a key-value pair for a specific resource. Tags are metadata that you can use to search for and group a resource for various purposes. You can apply tags to capabilities, partnerships, profiles and transformers. A tag key can take more than one value. For example, to group capabilities for accounting purposes, you might create a tag called `Group` and assign the values `Research` and `Accounting` to that group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128 | Specifies the name assigned to the tag that you create. |
| `Value` | string | yes | length 0..256 | Contains one or more values that you assigned to the key name that you create. |

### TemplateDetails

- Kind: union
- A data structure that contains the information to use when generating a mapping template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `x12` | [X12Details](shapes-1.md#x12details) | no |  |  |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was denied due to throttling: the data speed and rendering may be limited depending on various parameters and conditions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | length 10..1024 |  |
| `retryAfterSeconds` | integer | no |  | The server attempts to retry a command that was throttled. |

### ToFormat

- Kind: enum

| Value | Description |
|---|---|
| `X12` |  |

### TransformerJobStatus

- Kind: enum

| Value | Description |
|---|---|
| `running` |  |
| `succeeded` |  |
| `failed` |  |

### TransformerStatus

- Kind: enum

| Value | Description |
|---|---|
| `active` |  |
| `inactive` |  |

### TransformerSummary

- Kind: structure
- Contains the details for a transformer object. A transformer can take an EDI file as input and transform it into a JSON-or XML-formatted document. Alternatively, a transformer can take a JSON-or XML-formatted document as input and transform it into an EDI file.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `transformerId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_-]+$` | Returns the system-assigned unique identifier for the transformer. |
| `name` | string | yes | length 1..254; pattern `^[a-zA-Z0-9_-]{1,512}$` | Returns the descriptive name for the transformer. |
| `status` | [TransformerStatus](shapes-1.md#transformerstatus) | yes |  | Returns the state of the newly created transformer. The transformer can be either `active` or `inactive`. For the transformer to be used in a capability, its status must `active`. |
| `createdAt` | timestamp | yes |  | Returns a timestamp indicating when the transformer was created. For example, `2023-07-20T19:58:44.624Z`. |
| `modifiedAt` | timestamp | no |  | Returns a timestamp representing the date and time for the most recent change for the transformer object. |
| `fileFormat` | [FileFormat](shapes-1.md#fileformat) | no | model default `"NOT_USED"`; deprecated: This is a legacy trait. Please use input-conversion or output-conversion. | Returns that the currently supported file formats for EDI transformations are `JSON` and `XML`. |
| `mappingTemplate` | string | no | length 0..350000; model default `"NOT_USED"`; deprecated: This is a legacy trait. Please use input-conversion or output-conversion. | Returns the mapping template for the transformer. This template is used to map the parsed EDI file using JSONata or XSLT. |
| `ediType` | [EdiType](shapes-1.md#editype) | no | deprecated: This is a legacy trait. Please use input-conversion or output-conversion. | Returns the details for the EDI standard that is being used for the transformer. Currently, only X12 is supported. X12 is a set of standards and corresponding messages that define specific business documents. |
| `sampleDocument` | string | no | length 0..1024; deprecated: This is a legacy trait. Please use input-conversion or output-conversion. | Returns a sample EDI document that is used by a transformer as a guide for processing the EDI data. |
| `inputConversion` | [InputConversion](shapes-1.md#inputconversion) | no |  | Returns a structure that contains the format options for the transformation. |
| `mapping` | [Mapping](shapes-1.md#mapping) | no |  | Returns the structure that contains the mapping template and its language (either XSLT or JSONATA). |
| `outputConversion` | [OutputConversion](shapes-1.md#outputconversion) | no |  | Returns the `OutputConversion` object, which contains the format options for the outbound transformation. |
| `sampleDocuments` | [SampleDocuments](shapes-1.md#sampledocuments) | no |  | Returns a structure that contains the Amazon S3 bucket and an array of the corresponding keys used to identify the location for your sample documents. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- Occurs when a B2BI object cannot be validated against a request from another object. This exception can be thrown during standard EDI validation or when custom validation rules fail, such as when element length constraints are violated, invalid codes are used in code list validations, or required elements are missing based on configured element requirement rules.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes | length 10..1024 |  |

### WrapFormat

- Kind: enum

| Value | Description |
|---|---|
| `SEGMENT` |  |
| `ONE_LINE` |  |
| `LINE_LENGTH` |  |

### WrapOptions

- Kind: structure
- Contains options for wrapping (line folding) in X12 EDI files. Wrapping controls how long lines are handled in the EDI output.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `wrapBy` | [WrapFormat](shapes-1.md#wrapformat) | yes |  | Specifies the method used for wrapping lines in the EDI output. Valid values:<br>- `SEGMENT`: Wraps by segment.<br>- `ONE_LINE`: Indicates that the entire content is on a single line.<br>Note:<br>When you specify `ONE_LINE`, do not provide either the line length nor the line terminator value.<br>- `LINE_LENGTH`: Wraps by character count, as specified by `lineLength` value. |
| `lineTerminator` | [LineTerminator](shapes-1.md#lineterminator) | no |  | Specifies the character sequence used to terminate lines when wrapping. Valid values:<br>- `CRLF`: carriage return and line feed<br>- `LF`: line feed)<br>- `CR`: carriage return |
| `lineLength` | integer | no | range 1.. | Specifies the maximum length of a line before wrapping occurs. This value is used when `wrapBy` is set to `LINE_LENGTH`. |

### X12AcknowledgmentOptions

- Kind: structure
- Contains options for configuring X12 acknowledgments. These options control how functional and technical acknowledgments are handled.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `functionalAcknowledgment` | [X12FunctionalAcknowledgment](shapes-1.md#x12functionalacknowledgment) | yes |  | Specifies whether functional acknowledgments (997/999) should be generated for incoming X12 transactions. Valid values are `DO_NOT_GENERATE`, `GENERATE_ALL_SEGMENTS` and `GENERATE_WITHOUT_TRANSACTION_SET_RESPONSE_LOOP`.<br>If you choose `GENERATE_WITHOUT_TRANSACTION_SET_RESPONSE_LOOP`, Amazon Web Services B2B Data Interchange skips the AK2_Loop when generating an acknowledgment document. |
| `technicalAcknowledgment` | [X12TechnicalAcknowledgment](shapes-1.md#x12technicalacknowledgment) | yes |  | Specifies whether technical acknowledgments (TA1) should be generated for incoming X12 interchanges. Valid values are `DO_NOT_GENERATE` and `GENERATE_ALL_SEGMENTS` and. |

### X12AdvancedOptions

- Kind: structure
- Contains advanced options specific to X12 EDI processing, such as splitting large X12 files into smaller units.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `splitOptions` | [X12SplitOptions](shapes-1.md#x12splitoptions) | no |  | Specifies options for splitting X12 EDI files. These options control how large X12 files are divided into smaller, more manageable units. |
| `validationOptions` | [X12ValidationOptions](shapes-1.md#x12validationoptions) | no |  | Specifies validation options for X12 EDI processing. These options control how validation rules are applied during EDI document processing, including custom validation rules for element length constraints, code list validations, and element requirement checks. |

### X12CodeListValidationRule

- Kind: structure
- Defines a validation rule that modifies the allowed code values for a specific X12 element. This rule allows you to add or remove valid codes from an element's standard code list, providing flexibility to accommodate trading partner-specific requirements or industry variations. You can specify codes to add to expand the allowed values beyond the X12 standard, or codes to remove to restrict the allowed values for stricter validation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `elementId` | string | yes |  | Specifies the four-digit element ID to which the code list modifications apply. This identifies which X12 element will have its allowed code values modified. |
| `codesToAdd` | list<string> | no |  | Specifies a list of code values to add to the element's allowed values. These codes will be considered valid for the specified element in addition to the standard codes defined by the X12 specification. |
| `codesToRemove` | list<string> | no |  | Specifies a list of code values to remove from the element's allowed values. These codes will be considered invalid for the specified element, even if they are part of the standard codes defined by the X12 specification. |

### X12ControlNumbers

- Kind: structure
- Contains configuration for X12 control numbers used in X12 EDI generation. Control numbers are used to uniquely identify interchanges, functional groups, and transaction sets.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `startingInterchangeControlNumber` | integer | no | range 1..999999999 | Specifies the starting interchange control number (ISA13) to use for X12 EDI generation. This number is incremented for each new interchange. For the ISA (interchange) envelope, Amazon Web Services B2B Data Interchange generates an interchange control number that is unique for the ISA05 and ISA06 (sender) & ISA07 and ISA08 (receiver) combination. |
| `startingFunctionalGroupControlNumber` | integer | no | range 1..999999999 | Specifies the starting functional group control number (GS06) to use for X12 EDI generation. This number is incremented for each new functional group. For the GS (functional group) envelope, Amazon Web Services B2B Data Interchange generates a functional group control number that is unique to the sender ID, receiver ID, and functional identifier code combination. |
| `startingTransactionSetControlNumber` | integer | no | range 1..999999999 | Specifies the starting transaction set control number (ST02) to use for X12 EDI generation. This number is incremented for each new transaction set. |

### X12Delimiters

- Kind: structure
- In X12 EDI messages, delimiters are used to mark the end of segments or elements, and are defined in the interchange control header. The delimiters are part of the message's syntax and divide up its different elements.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `componentSeparator` | string | no | length 1..1; pattern `` ^[!&'()*+,\-./:;?=%@\[\]_{}\|<>~^`"]$ `` | The component, or sub-element, separator. The default value is `:` (colon). |
| `dataElementSeparator` | string | no | length 1..1; pattern `` ^[!&'()*+,\-./:;?=%@\[\]_{}\|<>~^`"]$ `` | The data element separator. The default value is `*` (asterisk). |
| `segmentTerminator` | string | no | length 1..1; pattern `` ^[!&'()*+,\-./:;?=%@\[\]_{}\|<>~^`"]$ `` | The segment terminator. The default value is `~` (tilde). |

### X12Details

- Kind: structure
- A structure that contains the X12 transaction set and version. The X12 structure is used when the system transforms an EDI (electronic data interchange) file.<br>Note:<br>If an EDI input file contains more than one transaction, each transaction must have the same transaction set and version, for example 214/4010. If not, the transformer cannot parse the file.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `transactionSet` | [X12TransactionSet](shapes-1.md#x12transactionset) | no |  | Returns an enumerated type where each value identifies an X12 transaction set. Transaction sets are maintained by the X12 Accredited Standards Committee. |
| `version` | [X12Version](shapes-1.md#x12version) | no |  | Returns the version to use for the specified X12 transaction set. |

### X12ElementLengthValidationRule

- Kind: structure
- Defines a validation rule that specifies custom length constraints for a specific X12 element. This rule allows you to override the standard minimum and maximum length requirements for an element, enabling validation of trading partner-specific length requirements that may differ from the X12 specification. Both minimum and maximum length values must be specified and must be between 1 and 200 characters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `elementId` | string | yes |  | Specifies the four-digit element ID to which the length constraints will be applied. This identifies which X12 element will have its length requirements modified. |
| `maxLength` | integer | yes | range 1..1000000 | Specifies the maximum allowed length for the identified element. This value must be between 1 and 200 characters and defines the upper limit for the element's content length. |
| `minLength` | integer | yes | range 1..1000000 | Specifies the minimum required length for the identified element. This value must be between 1 and 200 characters and defines the lower limit for the element's content length. |

### X12ElementRequirementValidationRule

- Kind: structure
- Defines a validation rule that modifies the requirement status of a specific X12 element within a segment. This rule allows you to make optional elements mandatory or mandatory elements optional, providing flexibility to accommodate different trading partner requirements and business rules. The rule targets a specific element position within a segment and sets its requirement status to either OPTIONAL or MANDATORY.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `elementPosition` | string | yes |  | Specifies the position of the element within an X12 segment for which the requirement status will be modified. The format follows the pattern of segment identifier followed by element position (e.g., "ST-01" for the first element of the ST segment). |
| `requirement` | [ElementRequirement](shapes-1.md#elementrequirement) | yes |  | Specifies the requirement status for the element at the specified position. Valid values are OPTIONAL (the element may be omitted) or MANDATORY (the element must be present). |

### X12Envelope

- Kind: structure
- A wrapper structure for an X12 definition object.<br>the X12 envelope ensures the integrity of the data and the efficiency of the information exchange. The X12 message structure has hierarchical levels. From highest to the lowest, they are:<br>- Interchange Envelope<br>- Functional Group<br>- Transaction Set

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `common` | [X12OutboundEdiHeaders](shapes-1.md#x12outboundediheaders) | no |  | A container for the X12 outbound EDI headers. |
| `wrapOptions` | [WrapOptions](shapes-1.md#wrapoptions) | no |  |  |

### X12FunctionalAcknowledgment

- Kind: enum

| Value | Description |
|---|---|
| `DO_NOT_GENERATE` |  |
| `GENERATE_ALL_SEGMENTS` |  |
| `GENERATE_WITHOUT_TRANSACTION_SET_RESPONSE_LOOP` |  |

### X12FunctionalGroupHeaders

- Kind: structure
- Part of the X12 message structure. These are the functional group headers for the X12 EDI object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `applicationSenderCode` | string | no | length 2..15; pattern `^[a-zA-Z0-9 ]*$` | A value representing the code used to identify the party transmitting a message, at position GS-02. |
| `applicationReceiverCode` | string | no | length 2..15; pattern `^[a-zA-Z0-9 ]*$` | A value representing the code used to identify the party receiving a message, at position GS-03. |
| `responsibleAgencyCode` | string | no | length 1..2; pattern `^[a-zA-Z0-9]*$` | A code that identifies the issuer of the standard, at position GS-07. |

### X12GS05TimeFormat

- Kind: enum
- Specifies the time format in the GS05 element (time) of the functional group header. The following formats use 24-hour clock time:<br>- `HHMM` - Hours and minutes<br>- `HHMMSS` - Hours, minutes, and seconds<br>- `HHMMSSDD` - Hours, minutes, seconds, and decimal seconds<br>Where:<br>- `HH` - Hours (00-23)<br>- `MM` - Minutes (00-59)<br>- `SS` - Seconds (00-59)<br>- `DD` - Hundredths of seconds (00-99)

| Value | Description |
|---|---|
| `HHMM` |  |
| `HHMMSS` |  |
| `HHMMSSDD` |  |

### X12InboundEdiOptions

- Kind: structure
- Contains options specific to processing inbound X12 EDI files.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `acknowledgmentOptions` | [X12AcknowledgmentOptions](shapes-1.md#x12acknowledgmentoptions) | no |  | Specifies acknowledgment options for inbound X12 EDI files. These options control how functional and technical acknowledgments are handled. |

### X12InterchangeControlHeaders

- Kind: structure
- In X12, the Interchange Control Header is the first segment of an EDI document and is part of the Interchange Envelope. It contains information about the sender and receiver, the date and time of transmission, and the X12 version being used. It also includes delivery information, such as the sender and receiver IDs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `senderIdQualifier` | string | no | length 2..2; pattern `^[a-zA-Z0-9]*$` | Located at position ISA-05 in the header. Qualifier for the sender ID. Together, the ID and qualifier uniquely identify the sending trading partner. |
| `senderId` | string | no | length 15..15; pattern `^[a-zA-Z0-9 ]*$` | Located at position ISA-06 in the header. This value (along with the `senderIdQualifier`) identifies the sender of the interchange. |
| `receiverIdQualifier` | string | no | length 2..2; pattern `^[a-zA-Z0-9]*$` | Located at position ISA-07 in the header. Qualifier for the receiver ID. Together, the ID and qualifier uniquely identify the receiving trading partner. |
| `receiverId` | string | no | length 15..15; pattern `^[a-zA-Z0-9 ]*$` | Located at position ISA-08 in the header. This value (along with the `receiverIdQualifier`) identifies the intended recipient of the interchange. |
| `repetitionSeparator` | string | no | length 1..1 | Located at position ISA-11 in the header. This string makes it easier when you need to group similar adjacent element values together without using extra segments.<br>Note:<br>This parameter is only honored for version greater than 401 (`VERSION_4010` and higher).<br>For versions less than 401, this field is called [StandardsId](https://www.stedi.com/edi/x12-004010/segment/ISA#ISA-11), in which case our service sets the value to `U`. |
| `acknowledgmentRequestedCode` | string | no | length 1..1; pattern `^[a-zA-Z0-9]*$` | Located at position ISA-14 in the header. The value "1" indicates that the sender is requesting an interchange acknowledgment at receipt of the interchange. The value "0" is used otherwise. |
| `usageIndicatorCode` | string | no | length 1..1; pattern `^[a-zA-Z0-9]*$` | Located at position ISA-15 in the header. Specifies how this interchange is being used:<br>- `T` indicates this interchange is for testing.<br>- `P` indicates this interchange is for production.<br>- `I` indicates this interchange is informational. |

### X12OutboundEdiHeaders

- Kind: structure
- A structure containing the details for an outbound EDI object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `interchangeControlHeaders` | [X12InterchangeControlHeaders](shapes-1.md#x12interchangecontrolheaders) | no |  | In X12 EDI messages, delimiters are used to mark the end of segments or elements, and are defined in the interchange control header. |
| `functionalGroupHeaders` | [X12FunctionalGroupHeaders](shapes-1.md#x12functionalgroupheaders) | no |  | The functional group headers for the X12 object. |
| `delimiters` | [X12Delimiters](shapes-1.md#x12delimiters) | no |  | The delimiters, for example semicolon (`;`), that separates sections of the headers for the X12 object. |
| `validateEdi` | boolean | no |  | Specifies whether or not to validate the EDI for this X12 object: `TRUE` or `FALSE`. When enabled, this performs both standard EDI validation and applies any configured custom validation rules including element length constraints, code list validations, and element requirement checks. Validation results are returned in the response validation messages. |
| `controlNumbers` | [X12ControlNumbers](shapes-1.md#x12controlnumbers) | no |  | Specifies control number configuration for outbound X12 EDI headers. These settings determine the starting values for interchange, functional group, and transaction set control numbers. |
| `gs05TimeFormat` | [X12GS05TimeFormat](shapes-1.md#x12gs05timeformat) | no |  |  |

### X12SplitBy

- Kind: enum

| Value | Description |
|---|---|
| `NONE` |  |
| `TRANSACTION` |  |

### X12SplitOptions

- Kind: structure
- Contains options for splitting X12 EDI files into smaller units. This is useful for processing large EDI files more efficiently.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `splitBy` | [X12SplitBy](shapes-1.md#x12splitby) | yes |  | Specifies the method used to split X12 EDI files. Valid values include `TRANSACTION` (split by individual transaction sets), or `NONE` (no splitting). |

### X12TechnicalAcknowledgment

- Kind: enum

| Value | Description |
|---|---|
| `DO_NOT_GENERATE` |  |
| `GENERATE_ALL_SEGMENTS` |  |

### X12TransactionSet

- Kind: enum

| Value | Description |
|---|---|
| `X12_100` |  |
| `X12_101` |  |
| `X12_102` |  |
| `X12_103` |  |
| `X12_104` |  |
| `X12_105` |  |
| `X12_106` |  |
| `X12_107` |  |
| `X12_108` |  |
| `X12_109` |  |
| `X12_110` |  |
| `X12_111` |  |
| `X12_112` |  |
| `X12_113` |  |
| `X12_120` |  |
| `X12_121` |  |
| `X12_124` |  |
| `X12_125` |  |
| `X12_126` |  |
| `X12_127` |  |
| `X12_128` |  |
| `X12_129` |  |
| `X12_130` |  |
| `X12_131` |  |
| `X12_132` |  |
| `X12_133` |  |
| `X12_135` |  |
| `X12_138` |  |
| `X12_139` |  |
| `X12_140` |  |
| `X12_141` |  |
| `X12_142` |  |
| `X12_143` |  |
| `X12_144` |  |
| `X12_146` |  |
| `X12_147` |  |
| `X12_148` |  |
| `X12_149` |  |
| `X12_150` |  |
| `X12_151` |  |
| `X12_152` |  |
| `X12_153` |  |
| `X12_154` |  |
| `X12_155` |  |
| `X12_157` |  |
| `X12_158` |  |
| `X12_159` |  |
| `X12_160` |  |
| `X12_161` |  |
| `X12_163` |  |
| `X12_170` |  |
| `X12_175` |  |
| `X12_176` |  |
| `X12_179` |  |
| `X12_180` |  |
| `X12_185` |  |
| `X12_186` |  |
| `X12_187` |  |
| `X12_188` |  |
| `X12_189` |  |
| `X12_190` |  |
| `X12_191` |  |
| `X12_194` |  |
| `X12_195` |  |
| `X12_196` |  |
| `X12_197` |  |
| `X12_198` |  |
| `X12_199` |  |
| `X12_200` |  |
| `X12_201` |  |
| `X12_202` |  |
| `X12_203` |  |
| `X12_204` |  |
| `X12_205` |  |
| `X12_206` |  |
| `X12_210` |  |
| `X12_211` |  |
| `X12_212` |  |
| `X12_213` |  |
| `X12_214` |  |
| `X12_215` |  |
| `X12_216` |  |
| `X12_217` |  |
| `X12_218` |  |
| `X12_219` |  |
| `X12_220` |  |
| `X12_222` |  |
| `X12_223` |  |
| `X12_224` |  |
| `X12_225` |  |
| `X12_227` |  |
| `X12_228` |  |
| `X12_240` |  |
| `X12_242` |  |
| `X12_244` |  |
| `X12_245` |  |
| `X12_248` |  |
| `X12_249` |  |
| `X12_250` |  |
| `X12_251` |  |
| `X12_252` |  |
| `X12_255` |  |
| `X12_256` |  |
| `X12_259` |  |
| `X12_260` |  |
| `X12_261` |  |
| `X12_262` |  |
| `X12_263` |  |
| `X12_264` |  |
| `X12_265` |  |
| `X12_266` |  |
| `X12_267` |  |
| `X12_268` |  |
| `X12_269` |  |
| `X12_270` |  |
| `X12_271` |  |
| `X12_272` |  |
| `X12_273` |  |
| `X12_274` |  |
| `X12_275` |  |
| `X12_276` |  |
| `X12_277` |  |
| `X12_278` |  |
| `X12_280` |  |
| `X12_283` |  |
| `X12_284` |  |
| `X12_285` |  |
| `X12_286` |  |
| `X12_288` |  |
| `X12_290` |  |
| `X12_300` |  |
| `X12_301` |  |
| `X12_303` |  |
| `X12_304` |  |
| `X12_309` |  |
| `X12_310` |  |
| `X12_311` |  |
| `X12_312` |  |
| `X12_313` |  |
| `X12_315` |  |
| `X12_317` |  |
| `X12_319` |  |
| `X12_322` |  |
| `X12_323` |  |
| `X12_324` |  |
| `X12_325` |  |
| `X12_326` |  |
| `X12_350` |  |
| `X12_352` |  |
| `X12_353` |  |
| `X12_354` |  |
| `X12_355` |  |
| `X12_356` |  |
| `X12_357` |  |
| `X12_358` |  |
| `X12_361` |  |
| `X12_362` |  |
| `X12_404` |  |
| `X12_410` |  |
| `X12_412` |  |
| `X12_414` |  |
| `X12_417` |  |
| `X12_418` |  |
| `X12_419` |  |
| `X12_420` |  |
| `X12_421` |  |
| `X12_422` |  |
| `X12_423` |  |
| `X12_424` |  |
| `X12_425` |  |
| `X12_426` |  |
| `X12_429` |  |
| `X12_431` |  |
| `X12_432` |  |
| `X12_433` |  |
| `X12_434` |  |
| `X12_435` |  |
| `X12_436` |  |
| `X12_437` |  |
| `X12_440` |  |
| `X12_451` |  |
| `X12_452` |  |
| `X12_453` |  |
| `X12_455` |  |
| `X12_456` |  |
| `X12_460` |  |
| `X12_463` |  |
| `X12_466` |  |
| `X12_468` |  |
| `X12_470` |  |
| `X12_475` |  |
| `X12_485` |  |
| `X12_486` |  |
| `X12_490` |  |
| `X12_492` |  |
| `X12_494` |  |
| `X12_500` |  |
| `X12_501` |  |
| `X12_503` |  |
| `X12_504` |  |
| `X12_511` |  |
| `X12_517` |  |
| `X12_521` |  |
| `X12_527` |  |
| `X12_536` |  |
| `X12_540` |  |
| `X12_561` |  |
| `X12_567` |  |
| `X12_568` |  |
| `X12_601` |  |
| `X12_602` |  |
| `X12_620` |  |
| `X12_625` |  |
| `X12_650` |  |
| `X12_715` |  |
| `X12_753` |  |
| `X12_754` |  |
| `X12_805` |  |
| `X12_806` |  |
| `X12_810` |  |
| `X12_811` |  |
| `X12_812` |  |
| `X12_813` |  |
| `X12_814` |  |
| `X12_815` |  |
| `X12_816` |  |
| `X12_818` |  |
| `X12_819` |  |
| `X12_820` |  |
| `X12_821` |  |
| `X12_822` |  |
| `X12_823` |  |
| `X12_824` |  |
| `X12_826` |  |
| `X12_827` |  |
| `X12_828` |  |
| `X12_829` |  |
| `X12_830` |  |
| `X12_831` |  |
| `X12_832` |  |
| `X12_833` |  |
| `X12_834` |  |
| `X12_835` |  |
| `X12_836` |  |
| `X12_837` |  |
| `X12_838` |  |
| `X12_839` |  |
| `X12_840` |  |
| `X12_841` |  |
| `X12_842` |  |
| `X12_843` |  |
| `X12_844` |  |
| `X12_845` |  |
| `X12_846` |  |
| `X12_847` |  |
| `X12_848` |  |
| `X12_849` |  |
| `X12_850` |  |
| `X12_851` |  |
| `X12_852` |  |
| `X12_853` |  |
| `X12_854` |  |
| `X12_855` |  |
| `X12_856` |  |
| `X12_857` |  |
| `X12_858` |  |
| `X12_859` |  |
| `X12_860` |  |
| `X12_861` |  |
| `X12_862` |  |
| `X12_863` |  |
| `X12_864` |  |
| `X12_865` |  |
| `X12_866` |  |
| `X12_867` |  |
| `X12_868` |  |
| `X12_869` |  |
| `X12_870` |  |
| `X12_871` |  |
| `X12_872` |  |
| `X12_873` |  |
| `X12_874` |  |
| `X12_875` |  |
| `X12_876` |  |
| `X12_877` |  |
| `X12_878` |  |
| `X12_879` |  |
| `X12_880` |  |
| `X12_881` |  |
| `X12_882` |  |
| `X12_883` |  |
| `X12_884` |  |
| `X12_885` |  |
| `X12_886` |  |
| `X12_887` |  |
| `X12_888` |  |
| `X12_889` |  |
| `X12_891` |  |
| `X12_893` |  |
| `X12_894` |  |
| `X12_895` |  |
| `X12_896` |  |
| `X12_920` |  |
| `X12_924` |  |
| `X12_925` |  |
| `X12_926` |  |
| `X12_928` |  |
| `X12_940` |  |
| `X12_943` |  |
| `X12_944` |  |
| `X12_945` |  |
| `X12_947` |  |
| `X12_980` |  |
| `X12_990` |  |
| `X12_993` |  |
| `X12_996` |  |
| `X12_997` |  |
| `X12_998` |  |
| `X12_999` |  |
| `X12_270_X279` |  |
| `X12_271_X279` |  |
| `X12_275_X210` |  |
| `X12_275_X211` |  |
| `X12_276_X212` |  |
| `X12_277_X212` |  |
| `X12_277_X214` |  |
| `X12_277_X364` |  |
| `X12_278_X217` |  |
| `X12_820_X218` |  |
| `X12_820_X306` |  |
| `X12_824_X186` |  |
| `X12_834_X220` |  |
| `X12_834_X307` |  |
| `X12_834_X318` |  |
| `X12_835_X221` |  |
| `X12_837_X222` |  |
| `X12_837_X223` |  |
| `X12_837_X224` |  |
| `X12_837_X291` |  |
| `X12_837_X292` |  |
| `X12_837_X298` |  |
| `X12_999_X231` |  |

### X12ValidationOptions

- Kind: structure
- Contains configuration options for X12 EDI validation. This structure allows you to specify custom validation rules that will be applied during EDI document processing, including element length constraints, code list modifications, and element requirement changes. These validation options provide flexibility to accommodate trading partner-specific requirements while maintaining EDI compliance. The validation rules are applied in addition to standard X12 validation to ensure documents meet both standard and custom requirements.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `validationRules` | list<[X12ValidationRule](shapes-1.md#x12validationrule)> | no |  | Specifies a list of validation rules to apply during EDI document processing. These rules can include code list modifications, element length constraints, and element requirement changes. |

### X12ValidationRule

- Kind: union
- Represents a single validation rule that can be applied during X12 EDI processing. This is a union type that can contain one of several specific validation rule types: code list validation rules for modifying allowed element codes, element length validation rules for enforcing custom length constraints, or element requirement validation rules for changing mandatory/optional status. Each validation rule targets specific aspects of EDI document validation to ensure compliance with trading partner requirements and business rules.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `codeListValidationRule` | [X12CodeListValidationRule](shapes-1.md#x12codelistvalidationrule) | no |  | Specifies a code list validation rule that modifies the allowed code values for a specific X12 element. This rule enables you to customize which codes are considered valid for an element, allowing for trading partner-specific code requirements. |
| `elementLengthValidationRule` | [X12ElementLengthValidationRule](shapes-1.md#x12elementlengthvalidationrule) | no |  | Specifies an element length validation rule that defines custom length constraints for a specific X12 element. This rule allows you to enforce minimum and maximum length requirements that may differ from the standard X12 specification. |
| `elementRequirementValidationRule` | [X12ElementRequirementValidationRule](shapes-1.md#x12elementrequirementvalidationrule) | no |  | Specifies an element requirement validation rule that modifies whether a specific X12 element is required or optional within a segment. This rule provides flexibility to accommodate different trading partner requirements for element presence. |

### X12Version

- Kind: enum

| Value | Description |
|---|---|
| `VERSION_4010` |  |
| `VERSION_4030` |  |
| `VERSION_4050` |  |
| `VERSION_4060` |  |
| `VERSION_5010` |  |
| `VERSION_5010_HIPAA` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/b2bi/service/2022-06-23/b2bi-2022-06-23.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).
- Deprecated: members of the data type `TransformerSummary`: `fileFormat` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This is a legacy trait. Please use input-conversion or output-conversion."); `mappingTemplate` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This is a legacy trait. Please use input-conversion or output-conversion."); `ediType` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This is a legacy trait. Please use input-conversion or output-conversion."); `sampleDocument` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This is a legacy trait. Please use input-conversion or output-conversion.").

## Related

- [README](README.md)
