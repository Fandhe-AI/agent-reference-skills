---
source: https://docs.cloud.google.com/natural-language/docs/classifying-text
---

# Classifying Content

Content classification (`classifyText`) returns a list of content categories for a document. The optional `classificationModelOptions` field selects the V1 or V2 classification model. Each document needs a separate request. The examples use the `v1` endpoint and REST; client library samples are summarized in Notes.

## Signature / Usage

### Classify a string (REST, V2 model)

POST to the `documents:classifyText` REST method (`https://language.googleapis.com/v1/documents:classifyText`).

Adapted (not in the official docs): the `--data` body is written as JSON with double-quoted keys and strings inside a single-quoted shell string (the source uses single-quoted JSON inside a double-quoted shell string), the three-line `content` string is joined into one line (a JSON string cannot contain a line break), and the trailing comma after `'contentCategoriesVersion': 'V2'` is removed. Also, the whole `Authorization` header, including the `$(gcloud ...)` command substitution, is in one pair of double quotes.

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     --data '{
  "document":{
    "type":"PLAIN_TEXT",
    "content":"Google, headquartered in Mountain View, unveiled the new Android phone at the Consumer Electronic Show.  Sundar Pichai said in his keynote that users love their new Android phones."
  },
  "classificationModelOptions": {
    "v2Model": {
      "contentCategoriesVersion": "V2"
    }
  }
}' "https://language.googleapis.com/v1/documents:classifyText"
```

### Classify a file in Cloud Storage (REST, V1 model)

Adapted (not in the official docs): the `--data` body is written as JSON with double-quoted keys and strings inside a single-quoted shell string (the source uses single-quoted JSON inside a double-quoted shell string), the missing comma between the `document` object and `classificationModelOptions` is added, and the `<bucket-name>` / `<object-name>` placeholders are upper-case (`BUCKET_NAME`, `OBJECT_NAME`) so the shell does not read them as redirection. Also, the whole `Authorization` header, including the `$(gcloud ...)` command substitution, is in one pair of double quotes.

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     --data '{
  "document":{
    "type":"PLAIN_TEXT",
    "gcsContentUri":"gs://BUCKET_NAME/OBJECT_NAME"
  },
  "classificationModelOptions": {
    "v1Model": {
    }
  }
}' "https://language.googleapis.com/v1/documents:classifyText"
```

## Notes

- Corrected from the official docs: the source writes the header as `-H "Authorization: Bearer "$(gcloud auth application-default print-access-token)`, with the command substitution outside the quotes; the page quotes the whole header so the token is passed as part of one argument.
- `classificationModelOptions` (optional) selects the model: the V2 model is a newer model with better performance that supports both Version 1 and Version 2 content categories (`v2Model.contentCategoriesVersion`, `V2` in the example); the V1 model supports only Version 1 content categories.
- You must supply a text block (document) with at least twenty tokens (words) to `classifyText` when using the V1 model. The source states this requirement for the V1 model; the [basics.md](./basics.md) guide states it for `classifyText` in general.
- Supported languages: the V2 model supports `zh`, `zh-Hant`, `nl`, `en`, `fr`, `de`, `it`, `ja`, `ko`, `pt`, `ru`, `es`; the V1 model supports `en` only (see [languages.md](./languages.md)).
- The full list of categories is at https://docs.cloud.google.com/natural-language/docs/categories (Version 1 and Version 2 sections).
- Corrected from the official docs: the string example had `'contentCategoriesVersion': 'V2',` (trailing comma) and a `'content':'Google, headquartered in Mountain View, unveiled the new Android` string that continues on the next two lines; the Cloud Storage example had `'gcsContentUri':'gs://<bucket-name>/<object-name>'` with no comma between the closing `}` of `document` and `'classificationModelOptions'`. Both bodies were single-quoted (`--data "{` followed by `'document':{`).
- The source also shows Go, Java, Node.js and Python samples and C# / PHP / Ruby pointers. The Python and Node.js samples (string and Cloud Storage) contain documentation URLs in place of identifiers inside code, so those blocks are left out; the Go and Java samples are omitted because the REST examples show the same tasks.
- Source: https://docs.cloud.google.com/natural-language/docs/classifying-text (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/natural-language/docs/basics (retrieved 2026-11-28; CC BY 4.0) for the general twenty-token requirement.
- Source: https://docs.cloud.google.com/natural-language/docs/languages (retrieved 2026-11-28; CC BY 4.0) for the supported language lists.

## Related

- [basics.md](./basics.md)
- [languages.md](./languages.md)
- [moderating-text.md](./moderating-text.md)
