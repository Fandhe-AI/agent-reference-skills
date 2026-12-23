---
source: https://modelcontextprotocol.io/extensions/skills/overview
---

# Skills Extension

The `io.modelcontextprotocol/skills` extension lets MCP servers expose Agent Skills (a directory with `SKILL.md` and supporting files) that clients discover and read through the Resources primitive. SEP-2640 is Final.

## Signature / Usage

Servers **MUST** declare both the `resources` capability and the extension in `server/discover`, and implement `skills/list` and `skills/get`; skill files are served through `resources/read`:

```json
{
  "capabilities": {
    "resources": {},
    "extensions": {
      "io.modelcontextprotocol/skills": {
        "directoryRead": true
      }
    }
  }
}
```

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "skills/list",
  "params": {}
}
```

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "result": {
    "resultType": "complete",
    "skills": [
      {
        "uri": "skill://code-review/SKILL.md",
        "frontmatter": {
          "name": "code-review",
          "description": "Review code using the team's checklist."
        },
        "resources": [
          {
            "uri": "skill://code-review/SKILL.md",
            "digest": "sha256:d2489d6c182e8df9c178563ff9f2eac7998a0c1bb1278c52a7fd5306e4259160",
            "size": 149
          },
          {
            "uri": "skill://code-review/references/checklist.md",
            "digest": "sha256:dbab2de7bf7db9cc95cb6ce681c3690b26184db39f75b958a0287ca6d9e24e20",
            "size": 65
          }
        ]
      }
    ],
    "ttlMs": 300000,
    "cacheScope": "public"
  }
}
```

```json
{
  "jsonrpc": "2.0",
  "id": 2,
  "method": "skills/get",
  "params": {
    "uri": "skill://code-review/SKILL.md"
  }
}
```

## Options / Props

| Method | Description |
| --- | --- |
| `skills/list` | List skills (supports pagination and caching). Each entry is complete. |
| `skills/get` | Get one entry by `uri` under `result.skill`; also used to refresh an entry. |
| `resources/read` | Read `SKILL.md` and supporting files. |
| `resources/directory/read` | Optional directory listing; only if the server declares `directoryRead: true` (default `false`). |

| Entry field | Meaning |
| --- | --- |
| `uri` | The resource URI of the skill's `SKILL.md`. |
| `frontmatter` | All YAML frontmatter fields, unchanged, including `name` and `description`. |
| `resources` | The complete file manifest (URI, SHA-256 digest, byte size per file), or `"dynamic"` for generated content. |

| Error condition | Handling |
| --- | --- |
| Unknown skill/file, or invalid directory URI | JSON-RPC `-32602` (Invalid params). |
| Internal server failure | JSON-RPC `-32603` (Internal error). |
| Digest, size, frontmatter, or manifest mismatch | Host rejects content and refreshes the entry. |

## Notes

- Source: https://raw.githubusercontent.com/modelcontextprotocol/modelcontextprotocol/fb2bcf7ed6be7c262d60b4323690b08d08b8c1ad/docs/extensions/skills/overview.mdx (`main` commit `fb2bcf7`, retrieved 2026-12-23; unversioned site path `/extensions/`). The specification is in `modelcontextprotocol/ext-skills` (`specification/beta/skills.mdx`, not reproduced here). The examples in the source omit `_meta` for brevity; every request must include the required request metadata.
- Examples use protocol revision `2026-07-28` or later. SDK and host support is still being implemented; see the client matrix.
- Results of `skills/list` and `skills/get` **MUST** include `resultType: "complete"`, `ttlMs` and `cacheScope`; the cache fields do not provide content integrity.
- Skill identity is the originating server identity plus the skill URI; names are not unique, and hosts **MUST** preserve both in registries, approvals and caches. Servers **SHOULD** use the `skill://` scheme; hosts **MUST NOT** identify a skill solely by URI scheme.
- Servers **MAY** return empty or partial listings but **MUST** answer `skills/get` for every skill they serve; hosts **MUST** support loading by URI.
- `SKILL.md` **MUST** begin with YAML frontmatter with `name` and `description`, and the last segment of its parent directory **MUST** match `name`. Relative references resolve against the skill root.
- Reading `SKILL.md` via `resources/read` does not activate a skill: the host routes it through its skill-loading path, which verifies the content and applies any required user approval. Hosts **MUST NOT** retrieve files ahead of need; approval binds to the manifest.
- Integrity: for skills with a manifest, hosts **MUST** restrict reads to manifest URIs, verify each file's byte size and SHA-256 before use, and compare parsed frontmatter with the entry. Failed content **MUST NOT** be used. Persisted approval **MUST** bind to the complete set of URIs and digests; any change requires approval again. Disk caches must be immutable to the model, its tools and other users, or verified on every access, and excluded from filesystem-skill discovery paths, keeping MCP origin.
- Digests show consistency with the server's manifest, not trust. For `"resources": "dynamic"` hosts **MAY** decline; if accepted they **MUST** still verify frontmatter and **MUST NOT** treat persisted approval as covering future content.
- Security: hosts **MUST** prevent same-name skills from silently replacing one another, tag content with its originating server and bind reads to it (cross-server reads need explicit per-call approval naming both), treat skill content as untrusted input, require explicit per-skill approval for host-side code execution and grants such as `allowed-tools`, and obtain fresh consent before activating a nested skill.
- Servers **SHOULD NOT** exceed 512 files or 16 MiB per skill; hosts **MUST** support skills up to these limits.
- Directory reading returns direct children only (child directories use `mimeType: "inode/directory"`, URIs have no trailing slash, paginated); it does not extend the retained manifest.

## Related

- [Extensions Overview](./extensions-overview.md)
- [Resources](../server-features/resources.md)
- [Extension Client Matrix](./client-matrix.md)
