---
source: https://docs.cloud.google.com/translate/docs/advanced/custom-translations
---

# Custom Translations Overview

The default Google Neural Machine Translation (NMT) model suits general-purpose text. For domain-specific or style-sensitive text, Cloud Translation - Advanced offers four ways to customize translations from your own example translations: NMT customization, TLLM customization, Adaptive Translation and glossaries. Examples are prepared as segment pairs in a TSV or TMX file.

## Signature / Usage

### Prepare examples as TSV

Each row is `Source segment` *tab* `Translated segment`. Do not include a header row with language codes; you specify the languages when you create a dataset. Content must be plain text (HTML tags or other markup are treated as plain text).

Adapted (not in the official docs): the source shows a literal `\t` between the segments; the two columns must be separated by a real tab character, which is used below.

```text
It's a beautiful day.	Es ist ein schöner Tag.
Tomorrow it will rain.	Morgen wird es regnen.
```

### Prepare examples as TMX

Cloud Translation supports a format based on TMX version 1.4. Required structure:

```xml
<?xml version='1.0' encoding='utf-8'?>
<!DOCTYPE tmx SYSTEM "tmx14.dtd">
<tmx version="1.4">
  <header segtype="sentence" o-tmf="UTF-8"
  adminlang="en" srclang="en" datatype="PlainText"/>
  <body>
    <tu>
      <tuv xml:lang="en">
        <seg>It's a beautiful day.</seg>
      </tuv>
      <tuv xml:lang="de">
        <seg>Es ist ein schöner Tag.</seg>
      </tuv>
    </tu>
    <tu>
      <tuv xml:lang="en">
        <seg>Tomorrow it will rain.</seg>
      </tuv>
      <tuv xml:lang="de">
        <seg>Morgen wird es regnen.</seg>
      </tuv>
    </tu>
  </body>
</tmx>
```

## Notes

- Customization options: NMT customization trains your own version of the standard NMT model with a substantial (rich) dataset of translation examples; TLLM customization tunes your own version of the standard Translation LLM (TLLM) model with either a limited or extensive dataset; Adaptive Translation is a lightweight customization of the TLLM model with a limited dataset, with no models to train or maintain, and works well for responses similar in style, tone and voice to your input; a glossary is a list of terms and their translations used as a custom dictionary for domain-specific terms.
- Charges: NMT and TLLM customization are charged for model training time and the number of input characters sent for translation; Adaptive Translation is charged on the number of input and output characters; glossary usage is charged on the number of characters sent for translation.
- TMX rules: the `<header>` element must identify the source language with `srclang`, and every `<tuv>` element must identify its language with `xml:lang`. All `<tu>` elements must contain a pair of `<tuv>` elements with the same source and target languages; with more than two `<tuv>` elements, only the first matching the source language and the first matching the target language are processed. A `<tu>` without a matching pair is skipped. Markup tags around a `<seg>` element are stripped; multiple `<seg>` elements in one `<tuv>` are concatenated with a space. Other XML tags are ignored.
- TMX processing aborts if the file does not conform to proper XML and TMX format (for example, a missing end tag or `<tmx>` element), or if more than 1024 invalid `<tu>` elements are skipped.
- Adapted from the official docs: the TSV example is written in the source as `It's a beautiful day.\tEs ist ein schöner Tag.` with a literal `\t`; the same page defines each row as `Source segment` *tab* `Translated segment`, so a real tab character is used.
- Minimum and maximum segment pair counts differ per feature; see the Cloud Translation data preparation page (NMT) and the adaptive translation data requirements. For a custom TLLM dataset, see "Prepare data for supervised tuning" in the Agent Platform (Vertex AI) translation tuning documentation (`gcp-agent-platform` skill).
- Supported languages and pricing are on the Supported languages and Cloud Translation pricing pages.
- Source: https://docs.cloud.google.com/translate/docs/advanced/custom-translations (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [adaptive-translation.md](./adaptive-translation.md)
- [custom-translation-quickstart.md](./custom-translation-quickstart.md)
- [automl-upgrade.md](./automl-upgrade.md)
