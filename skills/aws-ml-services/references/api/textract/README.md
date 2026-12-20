# Amazon Textract API (textract)

| Name | Description | Path |
|---|---|---|
| `AnalyzeDocument` | Analyzes an input document for relationships between detected items. | [operations-1.md](operations-1.md#analyzedocument) |
| `AnalyzeExpense` | `AnalyzeExpense` synchronously analyzes an input document for financially related relationships between text. | [operations-1.md](operations-1.md#analyzeexpense) |
| `AnalyzeID` | Analyzes identity documents for relevant information. | [operations-1.md](operations-1.md#analyzeid) |
| `CreateAdapter` | Creates an adapter, which can be fine-tuned for enhanced performance on user provided documents. | [operations-1.md](operations-1.md#createadapter) |
| `CreateAdapterVersion` | Creates a new version of an adapter. | [operations-1.md](operations-1.md#createadapterversion) |
| `CreateBlueprint` | Creates a blueprint that defines the schema Amazon Textract uses to extract structured data from a document during a ... | [operations-1.md](operations-1.md#createblueprint) |
| `CreateBlueprintVersion` | Creates a new, immutable version of an existing blueprint so that projects can pin to a specific version. | [operations-1.md](operations-1.md#createblueprintversion) |
| `CreateProject` | Creates a project that groups the configuration used to run document insights jobs. | [operations-1.md](operations-1.md#createproject) |
| `DeleteAdapter` | Deletes an Amazon Textract adapter. | [operations-1.md](operations-1.md#deleteadapter) |
| `DeleteAdapterVersion` | Deletes an Amazon Textract adapter version. | [operations-1.md](operations-1.md#deleteadapterversion) |
| `DeleteBlueprint` | Deletes a blueprint, or a specific version of a blueprint. | [operations-1.md](operations-1.md#deleteblueprint) |
| `DeleteProject` | Deletes a project. | [operations-1.md](operations-1.md#deleteproject) |
| `DetectDocumentText` | Detects text in the input document. | [operations-1.md](operations-1.md#detectdocumenttext) |
| `GetAdapter` | Gets configuration information for an adapter specified by an AdapterId, returning information on AdapterName, ... | [operations-1.md](operations-1.md#getadapter) |
| `GetAdapterVersion` | Gets configuration information for the specified adapter version, including: AdapterId, AdapterVersion, FeatureTypes, ... | [operations-1.md](operations-1.md#getadapterversion) |
| `GetBlueprint` | Gets the details of a blueprint, including its schema, encryption settings, and timestamps. | [operations-1.md](operations-1.md#getblueprint) |
| `GetDocumentAnalysis` | Gets the results for an Amazon Textract asynchronous operation that analyzes text in a document. | [operations-1.md](operations-1.md#getdocumentanalysis) |
| `GetDocumentInsights` | Gets the status and results of a document insights job that was started by StartDocumentInsights. | [operations-1.md](operations-1.md#getdocumentinsights) |
| `GetDocumentTextDetection` | Gets the results for an Amazon Textract asynchronous operation that detects text in a document. | [operations-1.md](operations-1.md#getdocumenttextdetection) |
| `GetExpenseAnalysis` | Gets the results for an Amazon Textract asynchronous operation that analyzes invoices and receipts. | [operations-1.md](operations-1.md#getexpenseanalysis) |
| `GetLendingAnalysis` | Gets the results for an Amazon Textract asynchronous operation that analyzes text in a lending document. | [operations-1.md](operations-1.md#getlendinganalysis) |
| `GetLendingAnalysisSummary` | Gets summarized results for the `StartLendingAnalysis` operation, which analyzes text in a lending document. | [operations-1.md](operations-1.md#getlendinganalysissummary) |
| `GetProject` | Gets the details of a project, including its configuration, status, and timestamps. | [operations-1.md](operations-1.md#getproject) |
| `ListAdapterVersions` | List all version of an adapter that meet the specified filtration criteria. | [operations-1.md](operations-1.md#listadapterversions) |
| `ListAdapters` | Lists all adapters that match the specified filtration criteria. | [operations-1.md](operations-1.md#listadapters) |
| `ListBlueprints` | Lists the blueprints that are available to the caller, with optional filtering by project and resource owner. | [operations-1.md](operations-1.md#listblueprints) |
| `ListProjects` | Lists the projects that are available to the caller, with optional filtering by blueprint. | [operations-1.md](operations-1.md#listprojects) |
| `ListTagsForResource` | Lists all tags for an Amazon Textract resource. | [operations-1.md](operations-1.md#listtagsforresource) |
| `StartDocumentAnalysis` | Starts the asynchronous analysis of an input document for relationships between detected items such as key-value pairs, ... | [operations-1.md](operations-1.md#startdocumentanalysis) |
| `StartDocumentInsights` | Starts an asynchronous job that analyzes a document using the configuration defined by a project or a set of blueprints. | [operations-1.md](operations-1.md#startdocumentinsights) |
| `StartDocumentTextDetection` | Starts the asynchronous detection of text in a document. | [operations-1.md](operations-1.md#startdocumenttextdetection) |
| `StartExpenseAnalysis` | Starts the asynchronous analysis of invoices or receipts for data like contact information, items purchased, and vendor ... | [operations-1.md](operations-1.md#startexpenseanalysis) |
| `StartLendingAnalysis` | Starts the classification and analysis of an input document. | [operations-1.md](operations-1.md#startlendinganalysis) |
| `TagResource` | Adds one or more tags to the specified resource. | [operations-1.md](operations-1.md#tagresource) |
| `UntagResource` | Removes any tags with the specified keys from the specified resource. | [operations-1.md](operations-1.md#untagresource) |
| `UpdateAdapter` | Update the configuration for an adapter. | [operations-1.md](operations-1.md#updateadapter) |
| `UpdateBlueprint` | Updates an existing blueprint, replacing its schema and, optionally, its encryption configuration. | [operations-1.md](operations-1.md#updateblueprint) |
| `UpdateProject` | Updates the configuration of an existing project. | [operations-1.md](operations-1.md#updateproject) |
| Data types | Structures, unions, enums and errors referenced by the operations of `textract`. | [shapes-1.md](shapes-1.md) |
