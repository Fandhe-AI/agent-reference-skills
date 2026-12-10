---
source: https://docs.expo.dev/router/introduction/
---

# Introduction to Expo Router

Expo Router is an open-source file-based routing library for Universal React Native applications built with Expo. When a file is added to the **app** directory, the file automatically becomes a route in your navigation.

## Signature / Usage

Create a new project with Expo Router already installed and configured:

```sh
npx create-expo-app@latest my-app
cd my-app
npx expo start
```

## Notes

- Key features: native (built on React Native Screens), shareable (every screen is deep linkable), offline-first, optimized (lazy evaluation in production via async routes), universal Fast Refresh, universal (Android, iOS, web share one navigation structure), discoverable (build-time static rendering on web).
- Expo Router is only available in Expo CLI projects with Metro (Expo CLI can be used in any React Native project).
- Basic static rendering (SSG) is supported. Server-side rendering requires custom infrastructure (per this page; with `web.output: 'server'` server rendering is available, see App config and Notation).
- Other navigation libraries such as React Navigation can still be used. React Native Navigation by Wix is not available in Expo Go and is not yet compatible with `expo-dev-client`.
- Expo Router is file-based and built on React Navigation. Its `Link`, `useRouter` and `Stack` differ from the same-named APIs in react-router and tanstack-router.
- The official page shows these commands in separate blocks; a project name and cd were added so the snippet runs as one sequence.
- Page modification date: November 17, 2026 (fetched 2026-12-10).
- Source: https://docs.expo.dev/router/introduction/ (docs/pages/router/introduction.mdx at main commit baaa7e6 (retrieved 2026-12-10)).

## Related

- [Manual installation](./installation.md)
- [Core concepts](./core-concepts.md)
