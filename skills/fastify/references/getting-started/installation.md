---
source: https://fastify.dev/docs/latest/Guides/Getting-Started/
---

# Installation

Install Fastify via npm or yarn to start building a server.

## Signature / Usage

```sh
npm i fastify
```

```sh
yarn add fastify
```

## Notes

- Target version for this skill: v5.12.10
- v6 (prerelease): npm publishes 6.0.0-rc.0 under the dist-tag `next` (`fastify@next`); `fastify` without a tag installs v5 (`latest`, 5.12.10). Pre-release APIs may change. See [migration-v6](../guides/migration-v6.md).
- Security releases: upgrade to 5.12.10 or later.
  - [v5.12.9](https://github.com/fastify/fastify/releases/tag/v5.12.9): GHSA-xf8g-mcp2-r5vm (authentication bypass on early client disconnect during an `async` hook), GHSA-5jx6-q7gq-p2vm (memory amplification from tiny request body chunks), GHSA-fqjj-x8w6-f5vq (crash on `handlerTimeout` with pending hooks), GHSA-5qj4-j8jg-phhx (header validation bypass via a header schema with a registered `$id`).
  - [v5.12.10](https://github.com/fastify/fastify/releases/tag/v5.12.10): GHSA-7qrp-hgc9-5878 (HTTP/2 stream payload leak).
- If using ECMAScript Modules (ESM), add `"type": "module"` to `package.json`:

  ```json
  {
    "type": "module"
  }
  ```

## Related

- [first-server.md](./first-server.md)
- [cli-usage.md](./cli-usage.md)
