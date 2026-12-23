---
source: https://tanstack.com/form/latest/docs/installation
---

# Installation

Install the React adapter, plus a meta-framework adapter or the devtools packages when you need them.

## Signature / Usage

React adapter:

Snippet taken from https://tanstack.com/form/latest/docs/installation.md?framework=react

```sh
npm i @tanstack/react-form
```

Meta-framework adapters for TanStack Start, Next.js, and Remix (install the one you use):

Snippet taken from https://tanstack.com/form/latest/docs/installation.md?framework=react

```sh
npm i @tanstack/react-form-start
npm i @tanstack/react-form-nextjs
npm i @tanstack/react-form-remix
```

Devtools, as a dev dependency:

Snippet taken from https://tanstack.com/form/latest/docs/installation.md?framework=react

```sh
npm i @tanstack/react-devtools
npm i @tanstack/react-form-devtools
```

## Notes

- Source: https://github.com/TanStack/form/blob/@tanstack/react-form@1.33.6/docs/installation.md (tag @tanstack/react-form@1.33.6, commit 9e4588b; retrieved 2026-12-23)
- Source: https://tanstack.com/form/latest/docs/installation.md?framework=react (not version-pinned; retrieved 2026-12-23)
- The tagged markdown lists the package names in tab directives without commands. The `npm i` blocks above come from the rendered React variant on tanstack.com, which is not version-pinned (retrieved 2026-12-23); the package names match the tagged source.
- The text says to install the devtools adapter as a dev dependency, while the official command has no `-D` flag. Add it if your package manager should record a dev dependency.
- If you support older browsers, you may need polyfills and have to transpile the library from `node_modules` yourself.

## Related

- [TypeScript](./typescript.md)
- [Devtools](../guides/devtools.md)
- [SSR and meta-frameworks](../guides/ssr.md)
