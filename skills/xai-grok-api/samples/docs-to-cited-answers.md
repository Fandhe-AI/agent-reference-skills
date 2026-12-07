---
source: https://docs.grok.com/cookbook/examples/docs-to-cited-answers
---

# Docs to Cited Answers

Cookbook document Q&A assistant that searches a collection with a metadata filter and has Grok answer only from the found passages, quoting and citing each one.

## Signature / Usage

Upload the sample handbook to a new collection (Node.js 22.13 or later; needs `XAI_API_KEY` and `XAI_MANAGEMENT_API_KEY`, both in `.env` at the repo root or exported):

```bash
cd examples/docs-to-cited-answers/typescript
npm install
npm run ingest
```

Start the web app:

```bash
npm run web
```

Ask from the terminal with a filter:

```bash
npm start -- "Can I return a sale item after 30 days?" --filter 'version="2025"'
```

## Notes

- Paths are relative to the root of the official cookbook repository, xai-cookbook (https://github.com/xai-org/xai-cookbook); `cd examples/docs-to-cited-answers/typescript` assumes you start there.
- Creating collections and adding documents goes through the Management API, which does not accept API keys; that is why a management key with the `AddFileToCollection` permission and the Collections Endpoint permissions is needed. Only `npm run ingest` uses it.
- A document is added in two steps: `client.files.upload()` and `POST /v1/collections/{collection_id}/documents/{file_id}`. The collection splits documents into 500-character chunks. The SDK does not cover the Management API or `POST /v1/documents/search`, so those calls use `fetch`.
- The filter uses AIP-160 syntax such as `version="2026"`, `team="Finance" AND version="2026"`, or `version="2025" OR team="People"`. The filter defaults to `version="2026"`; `--filter ""` searches every document.
- `writeAnswer()` sends numbered passages to `grok-4.7` with a JSON schema whose fields are the quotes, whether the passages answer the question, and the answer. Quotes come first so Grok picks the evidence before it writes; an answer without a verifiable quote becomes "I couldn't find that in your documents."
- The built-in `collectionsSearch()` tool is not used here because the API rejected `filters` on it with `Argument not supported: filters`.
- Source: https://docs.grok.com/cookbook/examples/docs-to-cited-answers (retrieved 2026-12-07)

## Related

- [Collections search](../references/tools/collections-search.md)
- [Manage collections](../references/files-collections/manage-collections.md)
- [Upload files](../references/files-collections/upload-files.md)
- [Citations](../references/tools/citations.md)
