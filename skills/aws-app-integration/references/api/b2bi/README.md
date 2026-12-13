# AWS B2B Data Interchange API (b2bi)

| Name | Description | Path |
|---|---|---|
| `CreateCapability` | Instantiates a capability based on the specified parameters. | [operations-1.md](operations-1.md#createcapability) |
| `CreatePartnership` | Creates a partnership between a customer and a trading partner, based on the supplied parameters. | [operations-1.md](operations-1.md#createpartnership) |
| `CreateProfile` | Creates a customer profile. | [operations-1.md](operations-1.md#createprofile) |
| `CreateStarterMappingTemplate` | Amazon Web Services B2B Data Interchange uses a mapping template in JSONata or XSLT format to transform a customer ... | [operations-1.md](operations-1.md#createstartermappingtemplate) |
| `CreateTransformer` | Creates a transformer. | [operations-1.md](operations-1.md#createtransformer) |
| `DeleteCapability` | Deletes the specified capability. | [operations-1.md](operations-1.md#deletecapability) |
| `DeletePartnership` | Deletes the specified partnership. | [operations-1.md](operations-1.md#deletepartnership) |
| `DeleteProfile` | Deletes the specified profile. | [operations-1.md](operations-1.md#deleteprofile) |
| `DeleteTransformer` | Deletes the specified transformer. | [operations-1.md](operations-1.md#deletetransformer) |
| `GenerateMapping` | Takes sample input and output documents and uses Amazon Bedrock to generate a mapping automatically. | [operations-1.md](operations-1.md#generatemapping) |
| `GetCapability` | Retrieves the details for the specified capability. | [operations-1.md](operations-1.md#getcapability) |
| `GetPartnership` | Retrieves the details for a partnership, based on the partner and profile IDs specified. | [operations-1.md](operations-1.md#getpartnership) |
| `GetProfile` | Retrieves the details for the profile specified by the profile ID. | [operations-1.md](operations-1.md#getprofile) |
| `GetTransformer` | Retrieves the details for the transformer specified by the transformer ID. | [operations-1.md](operations-1.md#gettransformer) |
| `GetTransformerJob` | Returns the details of the transformer run, based on the Transformer job ID. | [operations-1.md](operations-1.md#gettransformerjob) |
| `ListCapabilities` | Lists the capabilities associated with your Amazon Web Services account for your current or specified region. | [operations-1.md](operations-1.md#listcapabilities) |
| `ListPartnerships` | Lists the partnerships associated with your Amazon Web Services account for your current or specified region. | [operations-1.md](operations-1.md#listpartnerships) |
| `ListProfiles` | Lists the profiles associated with your Amazon Web Services account for your current or specified region. | [operations-1.md](operations-1.md#listprofiles) |
| `ListTagsForResource` | Lists all of the tags associated with the Amazon Resource Name (ARN) that you specify. | [operations-1.md](operations-1.md#listtagsforresource) |
| `ListTransformers` | Lists the available transformers. | [operations-1.md](operations-1.md#listtransformers) |
| `StartTransformerJob` | Runs a job, using a transformer, to parse input EDI (electronic data interchange) file into the output structures used ... | [operations-1.md](operations-1.md#starttransformerjob) |
| `TagResource` | Attaches a key-value pair to a resource, as identified by its Amazon Resource Name (ARN). | [operations-1.md](operations-1.md#tagresource) |
| `TestConversion` | This operation mimics the latter half of a typical Outbound EDI request. | [operations-1.md](operations-1.md#testconversion) |
| `TestMapping` | Maps the input file according to the provided template file. | [operations-2.md](operations-2.md#testmapping) |
| `TestParsing` | Parses the input EDI (electronic data interchange) file. | [operations-2.md](operations-2.md#testparsing) |
| `UntagResource` | Detaches a key-value pair from the specified resource, as identified by its Amazon Resource Name (ARN). | [operations-2.md](operations-2.md#untagresource) |
| `UpdateCapability` | Updates some of the parameters for a capability, based on the specified parameters. | [operations-2.md](operations-2.md#updatecapability) |
| `UpdatePartnership` | Updates some of the parameters for a partnership between a customer and trading partner. | [operations-2.md](operations-2.md#updatepartnership) |
| `UpdateProfile` | Updates the specified parameters for a profile. | [operations-2.md](operations-2.md#updateprofile) |
| `UpdateTransformer` | Updates the specified parameters for a transformer. | [operations-2.md](operations-2.md#updatetransformer) |
| Data types | Structures, unions, enums and errors referenced by the operations of `b2bi`. | [shapes-1.md](shapes-1.md) |
