---
source: https://docs.cloud.google.com/translate/docs/overview
---

# Google translation offerings

Google Cloud translation offerings let websites and applications translate text with state-of-the-art translation models. Depending on the use case, the models are applied programmatically through the Cloud Translation API or accessed through Vertex AI. This documentation set covers only the Cloud Translation API.

## Signature / Usage

### Call the standard Translation LLM through the Basic API

Snippet taken from https://docs.cloud.google.com/translate/docs/translate-text

```bash
curl -X POST \
     -H "Content-Type: application/json; charset=utf-8" \
     -d '{
       "q": ["The old lighthouse stood on the edge of the cliff."],
       "target": "es",
       "model": "projects/PROJECT_ID/locations/REGION_NAME/models/general/translation-llm"
     }' \
     "https://translation.googleapis.com/language/translate/v2?key=YOUR_API_KEY"
```

## Notes

- Translation options from the source: **Cloud Translation - Basic API** provides quick, plug-and-play access to the standard Neural Machine Translation (NMT) model. **Cloud Translation - Advanced API** provides access to an advanced Translation LLM (TLLM) model and the standard NMT model; it supports customizations of the NMT model and TLLM model and Adaptive Translation using the TLLM model (customization and localization with a limited number of example translation pairs, optionally in multi-sentence context windows), plus glossary support and document, batch and real-time translation. **Vertex AI Model Garden Platform** lets you access and customize other models directly, for building your own end-to-end translation MLOps pipeline (foundation models for translation-adjacent tasks, Vertex fine tuning and embeddings; NMT custom models and a TLLM supervised fine-tuning model). **Vertex AI Studio (UI experience)** provides rapid prototyping, quick experimentation and fine-tuning, lets you choose between the NMT and TLLM models, and upload example translation pairs for Adaptive Translation or to fine-tune and customize models.
- This site only covers the Cloud Translation API. For Vertex AI offerings, the source points to the Vertex AI Model Garden and Vertex AI Studio documentation. Those are covered by `gcp-agent-platform` (Gemini models, Model Garden) and `gcp-agent-platform-ml` (custom training), not by this skill.
- The snippet is a Basic (v2) request authenticated with an API key in the URL query; restrict that key (for example to the Cloud Translation API) and do not commit it.
- Snippet taken from https://docs.cloud.google.com/translate/docs/translate-text
- The Translating text page (the snippet above) also shows calling the standard Translation LLM through the Basic API by passing its full model resource name in `model`.
- The source includes a diagram (`translation_paths.png`) illustrating the options; it is not reproduced here.
- Source: https://docs.cloud.google.com/translate/docs/overview (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [api-overview.md](./api-overview.md)
- [translate-text.md](./translate-text.md)
- [translation-llm.md](./translation-llm.md)
