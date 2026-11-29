---
source: https://docs.cloud.google.com/natural-language/docs/analyzing-sentiment
---

# Analyzing Sentiment

Sentiment analysis (`analyzeSentiment`) identifies the prevailing emotional opinion in a document (positive, negative or neutral). Each document needs a separate request. Examples cover text sent inline and files in Cloud Storage, using REST (`v2`) and gcloud.

## Signature / Usage

### String via REST

POST to the `documents:analyzeSentiment` REST method (`https://language.googleapis.com/v2/documents:analyzeSentiment`).

Adapted (not in the official docs): the `--data` body is written as JSON with double-quoted keys and strings inside a single-quoted shell string (the source uses single-quoted JSON inside a double-quoted shell string). Also, the whole `Authorization` header, including the `$(gcloud ...)` command substitution, is in one pair of double quotes.

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     --data '{
  "encodingType": "UTF8",
  "document": {
    "type": "PLAIN_TEXT",
    "content": "Enjoy your vacation!"
  }
}' "https://language.googleapis.com/v2/documents:analyzeSentiment"
```

If the request is successful, the server returns a `200 OK` HTTP status code and the response in JSON format, with `documentSentiment` (`magnitude`, `score`) and per-sentence `text` and `sentiment`.

### String via gcloud

```bash
gcloud ml language analyze-sentiment --content="Enjoy your vacation!"
```

### Cloud Storage via REST

The API can analyze a file in Cloud Storage without sending its contents in the request body.

Adapted (not in the official docs): the `--data` body is written as JSON with double-quoted keys and strings inside a single-quoted shell string (the source uses single-quoted JSON inside a double-quoted shell string), and the `<bucket-name>` / `<object-name>` placeholders are upper-case (`BUCKET_NAME`, `OBJECT_NAME`) because a pasted `<x>` is read by the shell as a redirection. Also, the whole `Authorization` header, including the `$(gcloud ...)` command substitution, is in one pair of double quotes.

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     --data '{
  "document":{
    "type":"PLAIN_TEXT",
    "gcsContentUri":"gs://BUCKET_NAME/OBJECT_NAME"
  }
}' "https://language.googleapis.com/v2/documents:analyzeSentiment"
```

### Cloud Storage via gcloud

```bash
gcloud ml language analyze-sentiment --content-file=gs://YOUR_BUCKET_NAME/YOUR_FILE_NAME
```

## Notes

- Corrected from the official docs: the source writes the header as `-H "Authorization: Bearer "$(gcloud auth application-default print-access-token)`, with the command substitution outside the quotes; the page quotes the whole header so the token is passed as part of one argument.
- `documentSentiment.score` greater than zero indicates positive sentiment, less than zero negative sentiment. How to interpret `score` and `magnitude` is in [basics.md](./basics.md).
- If `document.language_code` is not specified the language is detected automatically. Supported languages are listed in [languages.md](./languages.md).
- Source inconsistency: the source's sample responses show `"language": "en"` (and the Cloud Storage REST response shows `"language_code": "en"`), while the `language` v2 Discovery document names the `AnalyzeSentimentResponse` field `languageCode` (with `languageSupported`). The sample responses are not repeated here.
- Corrected from the official docs: both REST bodies were single-quoted JSON (`--data "{` followed by `'encodingType': 'UTF8',` or `'document':{`), and the Cloud Storage request used `'gcsContentUri':'gs://<bucket-name>/<object-name>'`.
- gcloud: `gcloud ml language analyze-sentiment` (gcloud 593.0.0, GA) takes exactly one of `--content` (input text on the command line) or `--content-file` (a local file or a Cloud Storage `gs://bucket/object` path), plus optional `--content-type` (`html`, `plain-text`), `--encoding-type` (`none`, `utf16`, `utf32`, `utf8`) and `--language`. Its help says "This command uses the language/v1 API", while the REST examples above use `v2`.
- The source also shows Go, Java, Node.js and Python samples and C#, PHP and Ruby pointers. The Python and Node.js samples and the Go string sample contain documentation URLs in place of identifiers inside code, so those blocks are left out; the Java samples and the Go Cloud Storage sample are omitted because the REST and gcloud examples show the same tasks. The Python sample uses `google.cloud.language_v2` with `language_v2.LanguageServiceClient()`.
- Source: https://docs.cloud.google.com/natural-language/docs/analyzing-sentiment (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- gcloud reference: https://docs.cloud.google.com/sdk/gcloud/reference/ml/language/analyze-sentiment

## Related

- [basics.md](./basics.md)
- [languages.md](./languages.md)
- [classifying-text.md](./classifying-text.md)
