---
source: https://antigravity.google/docs/customization-discovery
---

# Discovery manifests and personal customization folders

JSON manifests (`skills.json`, `rules.json`, `agents.json`, `plugins.json`) that load customizations stored outside the standard folders or nested deeper than the scan reaches, plus personal folders in a shared repository.

## Signature / Usage

`.agents/skills.json`:

```json
{
  "entries": [
    {
      "path": "tools/agent-skills",
      "exclude": ["load-test"]
    },
    {
      "path": ".agents/skills",
      "include_only": ["database/migrate-schema"]
    }
  ]
}
```

Inherit a shared manifest:

```json
{
  "inherits": [
    {
      "path": "/home/developer/team-config/.agents/skills.json",
      "include_only": ["fix-lint-errors"]
    }
  ]
}
```

Personal `~/.gemini/config/skills.json`:

```json
{
  "entries": [
    { "path": "/home/developer/team-config/skills" }
  ]
}
```

`.gemini/config.json` at the repository root:

```json
{
  "personal_customization_dir": "people/{user}"
}
```

## Options / Props

Top-level manifest fields:

| Field | Type | Description |
| --- | --- | --- |
| `entries` | Array of objects | Folders to scan, or single customizations to load. |
| `inherits` | Array of objects | Other manifests of the same type to include. |
| `exclude` | Array of strings | Customizations to hide. Antigravity skips matching items in every location, including your personal folder. For an exception in the Antigravity CLI, see which customization wins in customization-discovery.md. |

Fields in each object in `entries` and `inherits`:

| Field | Type | Description |
| --- | --- | --- |
| `path` | String | Required. In `entries`, a folder that Antigravity scans one level deep, or the folder or file of a single customization. In `inherits`, the path to another manifest. |
| `include_only` | Array of strings | Load only the matching items. Can name nested items, such as `database/migrate-schema`. |
| `exclude` | Array of strings | Skip the matching items. |

## Notes

- Manifests add to the standard folders; they don't replace them. Skills, rules, custom agents, and plugins each have their own manifest: `skills.json`, `rules.json`, `agents.json`, and `plugins.json`. Put a manifest in a `.agents/` folder for one project, or in `~/.gemini/config/` for all your projects. Antigravity reads the manifests in every `.agents/` folder between the workspace folder and the repository root.
- The first example entry loads every skill in `tools/agent-skills/` except `load-test`; the second adds the nested `migrate-schema` skill the one-level scan skips. A `rules.json` works the same way (for example, `"include_only": ["security/api-keys.md"]` loads the nested rule); rules listed in `rules.json` keep their frontmatter, so their `trigger` still applies.
- Path resolution: in a project's manifest, relative paths start at the folder that contains the `.agents/` folder (such as the repository root for `.agents/skills.json`), and if a relative path doesn't exist there Antigravity tries it from the repository root. In a personal manifest, relative paths in `entries` start at `~/.gemini/config/`; use absolute or `~`-prefixed paths in `inherits`. Absolute and home-relative paths work in both: leading `~` and `~/` (`~\` on Windows) expand to your home directory, but forms such as `~user/...` don't. When an inherited manifest outside your project sits in a `.agents/` folder, its relative paths start at the folder that contains that `.agents/` folder (here `/home/developer/team-config/`).
- `include_only` and `exclude` match items by folder name (skills, plugins, and custom agents stored in folders), file name with or without `.md` (rules and custom agent files), or relative path for nested items. Wildcards aren't supported: a pattern such as `load-*` doesn't match `load-test`.
- Sharing across projects: point a manifest at a shared checkout with an absolute path, or add an existing manifest to `inherits`, optionally narrowed with `include_only` or `exclude`. To load shared skills in every project, list their folder in your personal `~/.gemini/config/skills.json`.
- Personal folders in a shared repository: `.gemini/config.json` at the repository root makes Antigravity load each person's customizations from their own folder. It replaces `{user}` with your user name from the `USER` environment variable (`USERNAME` on Windows), or your operating system account name if unset, resolves the path from the repository root, and reads the `.agents/` folder inside it (such as `people/alex/.agents/skills/`). These customizations take priority over the project's own `.agents/` folder, and relative paths in manifests in that folder start at the repository root.
- Source: https://antigravity.google/docs/customization-discovery (retrieved 2026-12-23)

## Related

- [customization-discovery.md](./customization-discovery.md)
- [rule-includes-and-limits.md](./rule-includes-and-limits.md)
- [agent-skills.md](./agent-skills.md)
