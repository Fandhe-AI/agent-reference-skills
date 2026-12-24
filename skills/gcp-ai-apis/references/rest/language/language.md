---
source:
  - https://language.googleapis.com/$discovery/rest?version=v2
  - https://language.googleapis.com/$discovery/rest?version=v1
  - https://language.googleapis.com/$discovery/rest?version=v1beta2
---

# Cloud Natural Language API REST API (language)

## Signature / Usage

Base URL: `https://language.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v2). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `language.documents.analyzeEntities`

- Versions: v2, v1, v1beta2
- `POST https://language.googleapis.com/v2/documents:analyzeEntities`
- Finds named entities (currently proper names and common nouns) in the text along with entity types, probability, mentions for each entity, and other properties.
- Scopes: `https://www.googleapis.com/auth/cloud-language`, `https://www.googleapis.com/auth/cloud-platform`
- Request: [`AnalyzeEntitiesRequest`](../../rest-schemas/language/language-1.md#analyzeentitiesrequest) (same fields in v2, v1, v1beta2; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes)); Response: [`AnalyzeEntitiesResponse` (v2)](../../rest-schemas/language/language-1.md#analyzeentitiesresponse), [`AnalyzeEntitiesResponse` (v1, v1beta2)](../../rest-schemas/language/language-1.md#analyzeentitiesresponse-v1)

### `language.documents.analyzeEntitySentiment`

- Versions: v1, v1beta2
- `POST https://language.googleapis.com/v1/documents:analyzeEntitySentiment`
- Finds entities, similar to AnalyzeEntities in the text and analyzes sentiment associated with each entity and its mentions.
- Scopes: `https://www.googleapis.com/auth/cloud-language`, `https://www.googleapis.com/auth/cloud-platform`
- Request: [`AnalyzeEntitySentimentRequest`](../../rest-schemas/language/language-1.md#analyzeentitysentimentrequest) (same fields in v1, v1beta2; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes)); Response: `AnalyzeEntitySentimentResponse`

### `language.documents.analyzeSentiment`

- Versions: v2, v1, v1beta2
- `POST https://language.googleapis.com/v2/documents:analyzeSentiment`
- Analyzes the sentiment of the provided text.
- Scopes: `https://www.googleapis.com/auth/cloud-language`, `https://www.googleapis.com/auth/cloud-platform`
- Request: [`AnalyzeSentimentRequest`](../../rest-schemas/language/language-1.md#analyzesentimentrequest) (same fields in v2, v1, v1beta2; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes)); Response: [`AnalyzeSentimentResponse` (v2)](../../rest-schemas/language/language-1.md#analyzesentimentresponse), [`AnalyzeSentimentResponse` (v1, v1beta2)](../../rest-schemas/language/language-1.md#analyzesentimentresponse-v1)

### `language.documents.analyzeSyntax`

- Versions: v1, v1beta2
- `POST https://language.googleapis.com/v1/documents:analyzeSyntax`
- Analyzes the syntax of the text and provides sentence boundaries and tokenization along with part of speech tags, dependency trees, and other properties.
- Scopes: `https://www.googleapis.com/auth/cloud-language`, `https://www.googleapis.com/auth/cloud-platform`
- Request: [`AnalyzeSyntaxRequest`](../../rest-schemas/language/language-1.md#analyzesyntaxrequest) (same fields in v1, v1beta2; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes)); Response: `AnalyzeSyntaxResponse`

### `language.documents.annotateText`

- Versions: v2, v1, v1beta2
- `POST https://language.googleapis.com/v2/documents:annotateText`
- A convenience method that provides all features in one call.
- Scopes: `https://www.googleapis.com/auth/cloud-language`, `https://www.googleapis.com/auth/cloud-platform`
- Request: [`AnnotateTextRequest`](../../rest-schemas/language/language-1.md#annotatetextrequest) (same fields in v2, v1, v1beta2; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes)); Response: [`AnnotateTextResponse` (v2)](../../rest-schemas/language/language-1.md#annotatetextresponse), [`AnnotateTextResponse` (v1, v1beta2)](../../rest-schemas/language/language-1.md#annotatetextresponse-v1)

### `language.documents.classifyText`

- Versions: v2, v1, v1beta2
- `POST https://language.googleapis.com/v2/documents:classifyText`
- Classifies a document into categories.
- Scopes: `https://www.googleapis.com/auth/cloud-language`, `https://www.googleapis.com/auth/cloud-platform`
- Request: [`ClassifyTextRequest` (v2)](../../rest-schemas/language/language-1.md#classifytextrequest), [`ClassifyTextRequest`](../../rest-schemas/language/language-1.md#classifytextrequest-v1) (same fields in v1, v1beta2; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes)); Response: [`ClassifyTextResponse` (v2)](../../rest-schemas/language/language-1.md#classifytextresponse), [`ClassifyTextResponse` (v1, v1beta2)](../../rest-schemas/language/language-1.md#classifytextresponse-v1)
- Request body fields that not every version has (Discovery documents): `classificationModelOptions` (v1, v1beta2 only). Send only the fields of the version you call.

### `language.documents.moderateText`

- Versions: v2, v1, v1beta2
- `POST https://language.googleapis.com/v2/documents:moderateText`
- Moderates a document for harmful and sensitive categories.
- Scopes: `https://www.googleapis.com/auth/cloud-language`, `https://www.googleapis.com/auth/cloud-platform`
- Request: [`ModerateTextRequest` (v2)](../../rest-schemas/language/language-1.md#moderatetextrequest), [`ModerateTextRequest`](../../rest-schemas/language/language-1.md#moderatetextrequest-v1) (same fields in v1, v1beta2; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes)); Response: [`ModerateTextResponse` (v2)](../../rest-schemas/language/language-1.md#moderatetextresponse), [`ModerateTextResponse` (v1, v1beta2)](../../rest-schemas/language/language-1.md#moderatetextresponse-v1)
- Request body fields that not every version has (Discovery documents): `modelVersion` (v2 only). Send only the fields of the version you call.

### Example request

Generated from the Discovery entry of `language.documents.analyzeEntities` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
POST /v2/documents:analyzeEntities HTTP/1.1
Host: language.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Notes

- Generated from the Discovery document(s) v2, v1, v1beta2 of `language` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/language.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v2 (revision 20260628) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/language.v2.json, v1 (revision 20260628) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/language.v1.json, v1beta2 (revision 20260628) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/language.v1beta2.json). Resources on this page: documents.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/language/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Source: https://language.googleapis.com/$discovery/rest?version=v2, https://language.googleapis.com/$discovery/rest?version=v1, https://language.googleapis.com/$discovery/rest?version=v1beta2 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
