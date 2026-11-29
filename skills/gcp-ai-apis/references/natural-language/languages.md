---
source: https://docs.cloud.google.com/natural-language/docs/languages
---

# Language Support

Languages supported by the Natural Language API, per feature. Languages are specified with the optional `language` parameter using ISO-639-1 or BCP-47 identifiers; if it is omitted the language is auto-detected.

## Signature / Usage

The source page has no code. Language codes conform to ISO-639-1 or BCP-47 identifiers; if you do not specify a `language` parameter, the language for the request is auto-detected. The gcloud help example below sets the language of the input text with `--language`.

```bash
gcloud ml language analyze-sentiment \
    --content-file='gs://bucket_name/mycontent.html' \
    --content-type=HTML --encoding-type=utf8 --language=ja-JP
```

## Options / Props

### Content classification, V2 model

| Language | ISO-639-1 Code |
|----------|----------------|
| Chinese (Simplified) | `zh` |
| Chinese (Traditional) | `zh-Hant` |
| Dutch | `nl` |
| English | `en` |
| French | `fr` |
| German | `de` |
| Italian | `it` |
| Japanese | `ja` |
| Korean | `ko` |
| Portuguese (Brazilian \& Continental) | `pt` |
| Russian | `ru` |
| Spanish | `es` |

### Content classification, V1 model

| Language | ISO-639-1 Code |
|----------|----------------|
| English | `en` |

### Syntactic analysis and entity analysis (same list)

| Language | ISO-639-1 Code |
|----------|----------------|
| Chinese (Simplified) | `zh` |
| Chinese (Traditional) | `zh-Hant` |
| English | `en` |
| French | `fr` |
| German | `de` |
| Italian | `it` |
| Japanese | `ja` |
| Korean | `ko` |
| Portuguese (Brazilian \& Continental) | `pt` |
| Russian | `ru` |
| Spanish | `es` |

### Sentiment analysis

| Language | ISO-639-1 Code |
|----------|----------------|
| Arabic | `ar` |
| Chinese (Simplified) | `zh` |
| Chinese (Traditional) | `zh-Hant` |
| Dutch | `nl` |
| English | `en` |
| French | `fr` |
| German | `de` |
| Indonesian | `id` |
| Italian | `it` |
| Japanese | `ja` |
| Korean | `ko` |
| Portuguese (Brazilian \& Continental) | `pt` |
| Spanish | `es` |
| Thai | `th` |
| Turkish | `tr` |
| Vietnamese | `vi` |

### Entity sentiment analysis

| Language | ISO-639-1 Code |
|----------|----------------|
| English | `en` |
| Japanese | `ja` |
| Spanish | `es` |

### Text moderation

| Language | ISO-639-1 Code |
|----------|----------------|
| Arabic | \*`ar` |
| Chinese (Simplified) | `zh` |
| Dutch | \*`nl` |
| English | `en` |
| French | `fr` |
| German | `de` |
| Hindi | \*`hi` |
| Indonesian | \*`id` |
| Italian | `it` |
| Japanese | `ja` |
| Korean | `ko` |
| Portuguese (Brazilian \& Continental) | `pt` |
| Russian | \*`ru` |
| Spanish | `es` |

## Notes

- The list of supported languages differs depending on the feature.
- Text moderation: the source marks `ar`, `nl`, `hi`, `id` and `ru` with `*` without explaining the mark on this page. The moderating-text page lists the same five languages with "limited" support, which means results may vary by type of text (for example webpage, chat message) for some attributes.
- Syntactic analysis and entity analysis have identical lists in the source; they are shown once here.
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/ml/language/analyze-sentiment (gcloud 593.0.0 help).
- Source: https://docs.cloud.google.com/natural-language/docs/languages (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/natural-language/docs/moderating-text (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0) for the "limited" support meaning.

## Related

- [basics.md](./basics.md)
- [classifying-text.md](./classifying-text.md)
- [moderating-text.md](./moderating-text.md)
- [analyzing-sentiment.md](./analyzing-sentiment.md)
