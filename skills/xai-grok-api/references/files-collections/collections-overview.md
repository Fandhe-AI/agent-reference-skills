---
source: https://docs.grok.com/developers/files/collections
---

# Collections overview

Collections provide persistent document storage with an embedding index and semantic search across many documents, for RAG applications and large document sets.

## Signature / Usage

Snippet taken from https://docs.grok.com/developers/files/collections/api

```bash
curl https://management-api.x.ai/v1/collections \
  -X POST \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $XAI_MANAGEMENT_API_KEY" \
  -d '{"collection_name": "SEC Filings"}'
```

## Notes

### Core concepts

- There are two entities in the Collections service: a File (a single user-uploaded file) and a Collection (a group of files linked together, with an embedding index for efficient retrieval).
- When creating a collection you can automatically generate embeddings for any files uploaded to it, then perform semantic search across files in multiple collections.
- A single file can belong to multiple collections.

### What you can do

- Create collections to organize documents; upload documents in various formats (HTML, PDF, text, etc.).
- Search semantically across documents using natural language queries.
- Configure chunking and embeddings to optimize retrieval.
- Manage documents by listing, updating, and deleting them.

### Getting started

- Using the Console: https://docs.grok.com/console/collections
- Using the API: see `manage-collections.md` and the pages linked below.

### Metadata fields

Collections support metadata fields: structured attributes attached to documents for filtered retrieval, contextual embeddings, and data integrity constraints. Options such as `required`, `unique`, and `inject_into_chunk` are set in the collection's field definitions. See `metadata-fields.md`.

### Usage limits and privacy

- To upload files and add them to a collection you must have credits in your account.
- Maximum file size: 100MB. Contact xAI (https://x.ai/contact) to increase limits.
- User data stored on Collections is not used for model training.

### Supported MIME types

Any `UTF-8` encoded text file is supported; special file conversion and chunking applies to certain MIME types. The source lists the following as a non-exhaustive list:

`application/csv`, `application/dart`, `application/ecmascript`, `application/epub`, `application/epub+zip`, `application/json`, `application/ms-java`, `application/msword`, `application/pdf`, `application/typescript`, `application/vnd.adobe.pdf`, `application/vnd.curl`, `application/vnd.dart`, `application/vnd.jupyter`, `application/vnd.ms-excel`, `application/vnd.ms-outlook`, `application/vnd.oasis.opendocument.text`, `application/vnd.openxmlformats-officedocument.presentationml.presentation`, `application/vnd.openxmlformats-officedocument.presentationml.slide`, `application/vnd.openxmlformats-officedocument.presentationml.slideshow`, `application/vnd.openxmlformats-officedocument.presentationml.template`, `application/vnd.openxmlformats-officedocument.spreadsheetml.sheet`, `application/vnd.openxmlformats-officedocument.spreadsheetml.template`, `application/vnd.openxmlformats-officedocument.wordprocessingml.document`, `application/x-csh`, `application/x-epub+zip`, `application/x-hwp`, `application/x-hwp-v5`, `application/x-latex`, `application/x-pdf`, `application/x-php`, `application/x-powershell`, `application/x-sh`, `application/x-shellscript`, `application/x-tex`, `application/x-zsh`, `application/xhtml`, `application/xml`, `application/zip`, `text/cache-manifest`, `text/calendar`, `text/css`, `text/csv`, `text/html`, `text/javascript`, `text/jsx`, `text/markdown`, `text/n3`, `text/php`, `text/plain`, `text/rtf`, `text/tab-separated-values`, `text/troff`, `text/tsv`, `text/tsx`, `text/turtle`, `text/uri-list`, `text/vcard`, `text/vtt`, `text/x-asm`, `text/x-bibtex`, `text/x-c`, `text/x-c++hdr`, `text/x-c++src`, `text/x-chdr`, `text/x-coffeescript`, `text/x-csh`, `text/x-csharp`, `text/x-csrc`, `text/x-d`, `text/x-diff`, `text/x-emacs-lisp`, `text/x-erlang`, `text/x-go`, `text/x-haskell`, `text/x-java`, `text/x-java-properties`, `text/x-java-source`, `text/x-kotlin`, `text/x-lisp`, `text/x-lua`, `text/x-objcsrc`, `text/x-pascal`, `text/x-perl`, `text/x-perl-script`, `text/x-python`, `text/x-python-script`, `text/x-r-markdown`, `text/x-rst`, `text/x-ruby-script`, `text/x-rust`, `text/x-sass`, `text/x-scala`, `text/x-scheme`, `text/x-script.python`, `text/x-scss`, `text/x-sh`, `text/x-sql`, `text/x-swift`, `text/x-tcl`, `text/x-tex`, `text/x-vbasic`, `text/x-vcalendar`, `text/xml`, `text/xml-dtd`, `text/yaml`

### Files vs Collections

- Files attach documents directly to chat messages for conversation context (see `overview.md`); Collections are persistent storage with semantic search across many documents.
- Collections are an xAI Grok API feature; they are unrelated to Gemini or OpenAI vector stores of other skills.
- Source: https://docs.grok.com/developers/files/collections (retrieved 2026-12-07)

## Related

- [collections-management-key.md](./collections-management-key.md)
- [manage-collections.md](./manage-collections.md)
- [metadata-fields.md](./metadata-fields.md)
- [overview.md](./overview.md)
