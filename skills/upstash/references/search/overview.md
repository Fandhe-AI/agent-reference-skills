# What is Upstash Search?

Upstash Search is a standalone, AI-powered search product combining full-text and semantic search with intelligent ranking, serverless scaling, and no infrastructure management.

## Notes

- **Not the same as Redis Search** (`references/redis/search-*.md` in this skill): Redis Search is a full-text (and, since `@upstash/redis` 1.41.0, hybrid) search extension built into an Upstash Redis database (Tantivy-based, indexes existing Redis keys). Upstash Search is a separate product/database type that combines semantic (vector) and full-text search from the ground up and does not index Redis keys
- Setup is plug-and-play with sensible presets; designed for serverless architectures and frameworks like Next.js
- Built on the same LLM/vector expertise as Upstash Vector and Redis
- Scales to large datasets; Upstash reports indexing Wikipedia across seven languages as a capability demonstration
- Creating new Upstash Search databases is no longer supported; for new projects the official docs point to Redis Search (Source: https://upstash.com/docs/search/overall/getstarted, fetched 2026-12-24 from upstash/docs `1edb649b`)

## Related

- [getting-started.md](./getting-started.md)
- [pricing.md](./pricing.md)
- Redis Search: [search-introduction.md](../redis/search-introduction.md)
