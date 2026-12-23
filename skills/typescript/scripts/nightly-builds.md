---
source: https://www.typescriptlang.org/docs/handbook/nightly-builds.html
---

# Nightly Builds

Fetching nightly builds and configuring editors. Nightly builds are published to npm from the `main` branch by midnight PST.

## Install a nightly

```sh
npm install -D typescript@next
```

Per the TypeScript 7.0 announcement, nightlies resume under the `next` tag of the `typescript` package. See install.md for the former `@typescript/native-preview` package.

## TypeScript 7 editor support

Source: https://devblogs.microsoft.com/typescript/announcing-typescript-7-0/

- TypeScript 7 uses the Language Server Protocol (LSP); other editors work through their LSP support (check your editor's documentation).
- VS Code: a dedicated TypeScript 7 extension is available. Toggle it with the "Disable TypeScript 7 Language Server" and "Enable TypeScript 7 Language Server" commands from the command palette. The announcement says VS Code itself will ship TypeScript 7 support in the coming weeks.
- Visual Studio: the latest version automatically enables TypeScript 7 based on your workspace.
- TypeScript 7.0 exposed no stable programmatic API, so tools that embed TypeScript had to rely on TypeScript 6.0. TypeScript 7.1 ships a new API and content mappers (https://devblogs.microsoft.com/typescript/announcing-typescript-7-1/, retrieved 2026-12-23); tools written against the 6.0 API still need TypeScript 6.0.

## VS Code

Source: https://www.typescriptlang.org/docs/handbook/nightly-builds.html (retrieved 2026-12-23, TypeScript-Website `0f42ac7`)

To run the nightly editing experience for JavaScript and TypeScript, install the JavaScript and TypeScript Nightly Extension: https://marketplace.visualstudio.com/items?itemName=TypeScriptTeam.vscode-typescript-nightly

For TypeScript 6.0 and earlier, you can also point VS Code at a workspace `typescript` package via `.vscode/settings.json`:

```json
"typescript.tsdk": "<path to your folder>/node_modules/typescript/lib"
```

> Note: the official page does not limit this setting to a version. It is limited here because the published `typescript@7.1.2` package has no `lib/tsserver.js` (checked 2026-12-23). For TypeScript 7, use the extension described in "TypeScript 7 editor support" above.
