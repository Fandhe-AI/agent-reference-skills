# Architecture

## Scanner

Walks the filesystem to collect project metadata.

- Discovers nested `biome.json` / `biome.jsonc` files inside a monorepo
- Detects nested `.gitignore` files when [`vcs.useIgnoreFile`](../reference/configuration.md) is enabled
- Indexes `package.json` manifests and source files when project domain rules are enabled

### Scanner targeting

When project rules are disabled, the Scanner intelligently targets only the relevant folders. Running `biome check` from `packages/foo/` scans only the repository root, `packages/`, and `packages/foo/` with its subfolders (excluding `node_modules/` and ignored paths), automatically skipping sibling folders. Specifying a file path such as `packages/bar/src/index.ts` similarly targets only that directory structure. This optimization does not apply when project rules are enabled.

### Scanner configuration

Configured via [`files.includes`](../reference/configuration.md) (see "Exclude files via configuration" in `guides/configure-biome.md`).

## Parser and CST

Uses an internally forked `rowan` to implement the Green Tree / Red Tree pattern. A CST (Concrete Syntax Tree) resembles an AST but retains full program information including trivia such as whitespace, tabs, and comments.

### Trivia structure

Trivia is the information that is not important for a program to run (whitespace, tabs, comments). It is attached to nodes as either leading or trailing.

- **leading trivia**: everything up to the token or keyword, including line breaks
- **trailing trivia**: everything until the next line break (not including it)

### Resilience and recoverability

- **resilience**: continues parsing even when it encounters language-specific syntax errors
- **recoverability**: identifies the location of the error and reconstructs correct information

The CST is never directly accessible; developers read it through the Red tree, using APIs generated from the language grammar. Invalid syntax is marked with bogus nodes (e.g. `JsBogusStatement`) to protect consumers. A missing `while` parenthesis can be recovered with the parentheses and condition marked as missing, while code the parser cannot recover well becomes a bogus node.

## Daemon

Biome adopts a server-client architecture. The daemon is a long-running background server that Biome spawns in the background and uses to process requests from editors and the CLI. See `reference/daemon.md`.

## Notes

- The 2.6 official page removed the "Formatter" and "Linter" work-in-progress placeholders and the Daemon section; the Daemon paragraph above is kept from the previous version (the official page now describes the daemon in `reference/daemon.md`). The 2.6 page's description is "How Biome's scanner, parser, and daemon work under the hood" and says it is for contributors and the curious
- Source: https://biomejs.dev/internals/architecture/ (website commit 7e55b3de, 2.6.10, fetched 2026-12-10)
- The scanner indexes `package.json` manifests and source files when rules from the project domain are enabled; Scanner targeting optimisations do not apply in that case

## Related

- [Philosophy](./philosophy.md)
- [Language support](./language-support.md)
- [Daemon](../reference/daemon.md)
- [Language server](../reference/language-server.md)
