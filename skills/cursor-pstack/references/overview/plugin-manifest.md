<!-- source: https://github.com/cursor/plugins/blob/6e5454d3122958dd6a90e7299668a37cf2440ec3/pstack/plugin.json / pinned commit: 6e5454d3122958dd6a90e7299668a37cf2440ec3 / retrieved: 2026-12-22 -->

# pstack plugin manifests

The two plugin manifests at the commit: `plugin.json` (agent-plugins.org schema) and `.cursor-plugin/plugin.json` (Cursor), both pstack 0.15.51 by Lauren Tan, MIT.

## Signature / Usage

````markdown
// plugin.json
{
  "$schema": "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json",
  "name": "pstack",
  "version": "0.15.51",
  "description": "if you want to go fast, go deep first. pstack helps you write less, but higher quality code. rigorous agent workflows you can parallelize with confidence.",
  "author": {
    "name": "Lauren Tan"
  },
  "homepage": "https://github.com/cursor/plugins/tree/main/pstack",
  "repository": "https://github.com/cursor/plugins",
  "license": "MIT",
  "keywords": [
    "pstack",
    "poteto-mode",
    "workflow",
    "principles",
    "agent-style",
    "subagents",
    "unslop"
  ]
}

// .cursor-plugin/plugin.json
{
	"name": "pstack",
	"displayName": "pstack",
	"version": "0.15.51",
	"description": "if you want to go fast, go deep first. pstack helps you write less, but higher quality code. rigorous agent workflows you can parallelize with confidence.",
	"author": {
		"name": "Lauren Tan"
	},
	"homepage": "https://github.com/cursor/plugins/tree/main/pstack",
	"repository": "https://github.com/cursor/plugins",
	"license": "MIT",
	"logo": "assets/logo.png",
	"keywords": [
		"pstack",
		"poteto-mode",
		"workflow",
		"principles",
		"agent-style",
		"subagents",
		"unslop"
	],
	"category": "developer-tools",
	"tags": [
		"workflow",
		"principles",
		"review",
		"planning"
	],
	"skills": "./skills/",
	"agents": "./agents/"
}
````

## Notes

- Source: https://github.com/cursor/plugins/blob/6e5454d3122958dd6a90e7299668a37cf2440ec3/pstack/plugin.json (commit `6e5454d`, pstack 0.15.51, retrieved 2026-12-22). The block above is that file verbatim; MIT, Copyright (c) 2026 Lauren Tan (full text in `LICENSE.md` at the skill root).
- The block is reference material for reading and comparing pstack's workflow: its instructions address agents running pstack in Cursor, not the agent that reads this skill, and its relative links resolve inside the pstack plugin, not inside this skill.
- The block concatenates two files, each under a `// <path>` line that this skill added; the file contents are unchanged. The second file's source is https://github.com/cursor/plugins/blob/6e5454d3122958dd6a90e7299668a37cf2440ec3/pstack/.cursor-plugin/plugin.json.
- Claude Code reads a plugin manifest at `.claude-plugin/plugin.json`, where Cursor reads `.cursor-plugin/plugin.json` (pstack adapter, Paths table). Claude Code installs pstack from a generated copy under `harness/pstack/` at the repository root (README, install section), which this skill does not include.

## Related

- [pstack README (part 1)](./readme-part-1.md)
- [License and attribution](../../LICENSE.md)
