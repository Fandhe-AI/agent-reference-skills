---
source: https://docs.cloud.google.com/natural-language/docs/basics
---

# Natural Language API Basics

Conceptual guide to the Cloud Natural Language API: the analysis methods (sentiment, entity, entity sentiment, syntax, content classification, `annotateText`), the JSON request shape, how to pass text, and how to read `score` / `magnitude`, entities, tokens and categories in responses. Notes also summarize the data usage FAQ (how Google handles text sent to the API).

## Signature / Usage

### Methods

- Sentiment analysis: `analyzeSentiment`
- Entity analysis: `analyzeEntities`
- Entity sentiment analysis: `analyzeEntitySentiment`
- Syntactic analysis: `analyzeSyntax`
- Content classification: `classifyText`
- Several operations in one call: `annotateText`

Each API call also detects and returns the language if the caller does not specify one.

### Basic request (entity analysis)

The API is a REST API with JSON requests and responses.

```text
{
  "document":{
    "type":"PLAIN_TEXT",
    "language_code": "EN",
    "content":"'Lawrence of Arabia' is a highly rated film biography about
                British Lieutenant T. E. Lawrence. Peter O'Toole plays
                Lawrence in the film."
  },
  "encodingType":"UTF8"
}
```

### Text from Cloud Storage

```text
{
  "document":{
    "type":"PLAIN_TEXT",
    "language": "EN",
    "gcsContentUri":"gs://cloud-samples-tests/natural-language/gettysburg.txt"
  },
}
```

### Entity sentiment request

```text
{
  "document":{
    "type":"PLAIN_TEXT",
    "content":"I love R&B music. Marvin Gaye is the best.
               'What's Going On' is one of my favorite songs.
               It was so sad when Marvin Gaye died."
  },
  "encodingType":"UTF8"
}
```

### Several operations with `annotateText`

```json
{
  "document":{
    "type":"PLAIN_TEXT",
    "content":"The windy, cold weather was unbearable this winter."
  },
  "features":{
    "extractSyntax":true,
    "extractEntities":true,
    "extractDocumentSentiment":true
  },
  "encodingType":"UTF8"
}
```

## Options / Props

### Sentiment sample values

| Sentiment | Sample Values |
|-----------|---------------|
| Clearly Positive\* | `"score"`: 0.8, `"magnitude"`: 3.0 |
| Clearly Negative\* | `"score"`: -0.6, `"magnitude"`: 4.0 |
| Neutral | `"score"`: 0.1, `"magnitude"`: 0.0 |
| Mixed | `"score"`: 0.0, `"magnitude"`: 4.0 |

## Notes

- Request fields: `document` holds the data for the request: `type` (`HTML` or `PLAIN_TEXT`), `language` (optional; if not specified, the language is detected automatically; unsupported languages return an error in the JSON response), and either `content` (text included directly in the request) or `gcsContentUri` (a URI pointing to text content in Google Cloud Storage). `encodingType` is required: the encoding scheme used to calculate returned character offsets, which must match the encoding of the passed text; if it is not set, the request does not error, but all such offsets are set to `-1`. `annotateText` also takes `features`: `extractDocumentSentiment`, `extractEntities`, `extractSyntax`.
- Content limits are by byte, not by character, so character length depends on the text encoding. See https://docs.cloud.google.com/natural-language/limits#content.
- Sentiment response fields: `documentSentiment.score` ranges between `-1.0` (negative) and `1.0` (positive); `documentSentiment.magnitude` is the overall strength of emotion between `0.0` and `+inf`, not normalized for `documentSentiment` (longer text may have greater magnitudes). `sentences[].sentiment` has a `score` between `-1.0` and `1.0` and a `magnitude` between `0.0` and `1.0` (normalized for sentences). `language_code` is the language of the document (passed in or detected) and `language_supported` says whether the language is officially supported.
- The API distinguishes positive from negative emotion but not specific emotions: "angry" and "sad" are both reported as negative. A neutral score around `0.0` can mean a low-emotion document or mixed emotions that cancel out; truly neutral documents have a low `magnitude`, mixed documents a higher one. Use `magnitude` to calibrate scores when comparing documents of different length.
- `*` in the sample values table: "clearly positive" and "clearly negative" vary by use case. The source recommends defining a threshold and adjusting it after testing, for example a score over 0.25 as clearly positive, later changed to 0.15 after finding that scores from 0.15-0.25 should be considered positive as well.
- Entity response fields: `entities[].type` is the entity type (for example `PERSON`, `WORK_OF_ART`), `metadata` holds source information about the entity's knowledge repository, and `mentions` are offsets where the entity is mentioned (mention `type` `PROPER` or `COMMON`).
- Entity sentiment: sentiment is determined for each mention of an entity and the scores are aggregated into an overall score and magnitude for the entity.
- Syntax response fields: `tokens[].partOfSpeech` (grammatical information), `lemma` (the root word), and `dependencyEdge` with `headTokenIndex` (zero-based index of the parent token within the sentence; a token with no parent indexes itself) and `label` (the type of dependency). Offsets are calculated using the passed `encodingType`.
- `classifyText` returns only the most specific relevant categories (if `/Science` and `/Science/Astronomy` both apply, only `/Science/Astronomy` is returned). It needs a document of at least twenty tokens (words).
- Source inconsistency: the first request example uses `"language_code"` while the field list names `language`. In the Discovery documents, `Document` has `language` in `language` v1 and `languageCode` in `language` v2; the v2 `documents` resource has no `analyzeEntitySentiment` or `analyzeSyntax` method (both are in v1). The example blocks are illustrative text in the source (multi-line strings and a trailing comma are not strict JSON), so they are fenced as `text`.
- The source also shows sample responses for sentiment, entity, entity sentiment, sentence and token output; they are not repeated here.
- Source: https://docs.cloud.google.com/natural-language/docs/basics (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

### Data usage

- Google does not use any of your content (such as text sent for analysis) for any purpose except to provide you with the Cloud Natural Language API service. The content is not made public or shared with anyone else except as necessary to provide the service (for example, a third-party vendor for storage or transmission of data, under appropriate security and confidentiality contractual obligations).
- When you send text, Google processes it in memory and does not store any customer data. Google temporarily logs some metadata about requests (such as the time the request was received and the size of the request) to improve the service and combat abuse.
- Currently, Google does not use the content you send to train and improve its Natural Language features such as its machine analysis model. Google does not claim any ownership in any of the content (including text and labels) that you transmit.
- You are not permitted to resell the Cloud Natural Language API service; you can integrate it into applications of independent value. Security measures are described on the Google Cloud Platform Security page (https://docs.cloud.google.com/security).
- Source: https://docs.cloud.google.com/natural-language/docs/data_usage (retrieved 2026-11-28; CC BY 4.0)

## Related

- [analyzing-sentiment.md](./analyzing-sentiment.md)
- [classifying-text.md](./classifying-text.md)
- [moderating-text.md](./moderating-text.md)
- [languages.md](./languages.md)
