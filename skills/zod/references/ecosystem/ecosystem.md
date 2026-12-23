---
source: https://zod.dev/ecosystem
---

# Ecosystem

Overview of the Zod ecosystem including integrations, tools, and community resources.

> **Note** -- The Ecosystem section was wiped clean with the release of Zod 4. Libraries listed here have been updated to work with Zod 4. For libraries that work with Zod 3, refer to [v3.zod.dev](https://v3.zod.dev/?id=ecosystem).

## Resources

- [Total TypeScript Zod Tutorial](https://www.totaltypescript.com/tutorials/zod) by [@mattpocockuk](https://x.com/mattpocockuk)
- [Fixing TypeScript's Blindspot: Runtime Typechecking](https://www.youtube.com/watch?v=rY_XqfSHock) by [@jherr](https://x.com/jherr)
- [Validate Environment Variables With Zod](https://catalins.tech/validate-environment-variables-with-zod/) by [@catalinmpit](https://x.com/catalinmpit)

## API Libraries

| Name | Description |
|------|-------------|
| [`tRPC`](https://github.com/trpc/trpc) | Build end-to-end typesafe APIs without GraphQL. |
| [`GQLoom`](https://gqloom.dev/) | Weave GraphQL schema and resolvers using Zod. |
| [`oRPC`](https://orpc.unnoq.com/) | Typesafe APIs Made Simple |
| [`Express Zod API`](https://github.com/RobinTail/express-zod-api) | Build Express-based API with I/O validation and middlewares, OpenAPI docs and type-safe client. |
| [`nestjs-zod`](https://github.com/BenLorantfy/nestjs-zod) | Integrate nestjs and zod. Create nestjs DTOs using zod, serialize with zod, and generate OpenAPI documentation from zod schemas |
| [`Zod Sockets`](https://github.com/RobinTail/zod-sockets) | Socket.IO solution with I/O validation, an AsyncAPI generator, and a type-safe events map. |
| [`Zod JSON-RPC`](https://github.com/danscan/zod-jsonrpc) | Type-safe JSON-RPC 2.0 client/server library using Zod. |
| [`upfetch`](https://github.com/L-Blondy/up-fetch) | Advanced fetch client builder |
| [`zodql`](https://github.com/mattiasahlsen/zodql) | Use a single Zod schema as the source of truth for a GraphQL query, its inferred response type, and runtime validation. |

## Form Integrations

| Name | Description |
|------|-------------|
| [`regle`](https://github.com/victorgarciaesgi/regle) | Headless form validation library for Vue.js. |
| [`conform`](https://conform.guide/api/zod/parseWithZod) | A type-safe form validation library utilizing web fundamentals to progressively enhance HTML Forms with full support for server frameworks like Remix and Next.js. |
| [`Superforms`](https://superforms.rocks) | Making SvelteKit forms a pleasure to use! |
| [`zod-validation-error`](https://github.com/causaly/zod-validation-error) | Generate user-friendly error messages from ZodError instances. |
| [`zod-i18n-map`](https://github.com/aiji42/zod-i18n) | Translate Zod error messages with i18next, including per-request languages and field names. |
| [`svelte-jsonschema-form`](https://x0k.dev/svelte-jsonschema-form/validators/zod4/) | Svelte 5 library for creating forms based on JSON schema. |
| [`frrm`](https://www.npmjs.com/package/frrm) | Tiny 0.5kb Zod-based, HTML form abstraction that goes brr. |
| [`react-f3`](https://www.npmjs.com/package/react-f3) | Components, hooks & utilities for creating and managing delightfully simple form experiences in React. |
| [`Attaform`](https://attaform.dev) | Type-safe, Zod-first form library for Vue 3 and Nuxt. |
| [`zod-form-action`](https://github.com/Vish05/zod-form-action) | A tiny helper for wiring Zod validation into React's useActionState — typed field errors, zero boilerplate. |

## Zod to X

| Name | Description |
|------|-------------|
| [`zod-openapi`](https://github.com/samchungy/zod-openapi) | Use Zod Schemas to create OpenAPI v3.x documentation |
| [`fastify-zod-openapi`](https://github.com/samchungy/fastify-zod-openapi) | Fastify type provider, validation, serialization and @fastify/swagger support for Zod schemas |
| [`zod2md`](https://github.com/matejchalk/zod2md) | Generate Markdown docs from Zod schemas |
| [`prisma-zod-generator`](https://github.com/omar-dulaimi/prisma-zod-generator) | Generate Zod schemas from Prisma schema with full ZodObject method support |
| [`@traversable/zod`](https://github.com/traversable/schema/tree/main/packages/zod) | Build your own "Zod to x" library, or pick one of 25+ off-the-shelf transformers |
| [`zod-mongo-schema`](https://github.com/udohjeremiah/zod-mongo-schema) | Convert Zod schemas to MongoDB-compatible JSON Schemas effortlessly |
| [`convex-helpers`](https://github.com/get-convex/convex-helpers/blob/main/packages/convex-helpers/README.md#zod-validation) | Use Zod to validate arguments and return values of Convex functions, and to create Convex database schemas |
| [`@nullix/zod-mongoose`](https://zodmongoose.com/) | Convert zod schemas into typesafe mongoose schemas with full transparent mongoose options and helpers |

## X to Zod

| Name | Description |
|------|-------------|
| [`orval`](https://github.com/orval-labs/orval) | Generate Zod schemas from OpenAPI schemas |
| [`kubb`](https://github.com/kubb-labs/kubb) | The ultimate toolkit for working with APIs. |
| [`Hey API`](https://heyapi.dev/openapi-ts/plugins/zod) | OpenAPI to TypeScript codegen. Production-ready SDKs, Zod schemas, TanStack Query hooks, and 20+ plugins. Used by Vercel, OpenCode, and PayPal. |
| [`valype`](https://github.com/yuzheng14/valype) | Typescript's type definition to runtime validator (including zod). |
| [`Prisma Zod Generator`](https://github.com/omar-dulaimi/prisma-zod-generator) | Generates Zod schemas with input/result/pure variants, minimal/full/custom, selective emit/filtering, single/multi-file output, @zod rules, relation depth guards. |
| [`DRZL`](https://github.com/use-drzl/drzl) | Drizzle ORM toolkit that can generate Zod validators from schema(s), plus typed services and strongly typed routers (oRPC/tRPC/etc). |
| [`convex-helpers`](https://github.com/get-convex/convex-helpers/blob/main/packages/convex-helpers/README.md#zod-validation) | Generate Zod schemas from Convex validators |
| [`Hono Takibi`](https://github.com/nakita628/hono-takibi) | Hono Takibi is a code generator from OpenAPI to @hono/zod-openapi |
| [`tauri-typegen`](https://github.com/thwbh/tauri-typegen) | tauri-typegen allows you to generate Zod schemas and validation hooks for the Rust @tauri-apps/tauri cross-platform application framework. |
| [`@apical-ts/craft`](https://gunzip.github.io/apical-ts/) | An OpenAPI-to-TypeScript generator for building type-safe clients and servers with Zod. |

## Mocking Libraries

| Name | Description |
|------|-------------|
| [`zod-schema-faker`](https://github.com/soc221b/zod-schema-faker) | Generate mock data from zod schemas. Powered by @faker-js/faker and randexp.js. |
| [`zocker`](https://zocker.sigrist.dev) | Generates valid, semantically meaningful data for your Zod schemas. |
| [`@traversable/zod-test`](https://github.com/traversable/schema/tree/main/packages/zod-test) | Random zod schema generator built for fuzz testing; includes generators for both valid and invalid data |
| [`Mimlet`](https://jeffreynijs.github.io/mimlet/) | Typed fixture builders for Zod 4 with schema-driven input generation and native validation. |

## Powered by Zod

| Name | Description |
|------|-------------|
| [`zod-config`](https://github.com/alexmarqs/zod-config) | Load configurations across multiple sources with flexible adapters, ensuring type safety with Zod. |
| [`Composable Functions`](https://github.com/seasonedcc/composable-functions) | Types and functions to make composition easy and safe. |
| [`zod-xlsx`](https://github.com/sidwebworks/zod-xlsx) | A xlsx based resource validator using Zod schemas for data imports and more |
| [`bupkis`](https://github.com/boneskull/bupkis) | Uncommonly extensible assertions for the beautiful people |
| [`Fn Sphere`](https://github.com/lawvs/fn-sphere) | A Zod-first toolkit for building powerful, type-safe filter experiences across web apps. |
| [`zodgres`](https://github.com/endel/zodgres) | Postgres.js + Zod: Database collections with static type inference and automatic migrations |
| [`validex`](https://github.com/chiptoma/validex) | 25 tree-shakeable validation rules for common fields (email, phone, password, etc.) with structured error codes, i18n, and framework adapters. |
| [`json-up`](https://github.com/Nano-Collective/json-up) | A fast, type-safe JSON migration tool with Zod schema validation. |
| [`@chrock-studio/overload`](https://jsr.io/@chrock-studio/overload) | A lightweight, type-safe runtime function overloading library that allows runtime dispatch based on argument types. |
| [`ArkEnv`](https://github.com/yamcodes/arkenv) | Environment variable validation from editor to runtime, for Next.js, Nuxt, Node.js, Vite, Bun, and more. |
| [`fullproduct.dev`](https://fullproduct.dev) | Zod & TS-first approach to building Universal Expo + Next.js apps using schemas as single source of truth |
| [`MongoZod`](https://mongozod.dev) | MongoDB with a Zod schema as the single source of truth: it validates every write, types every query and defines what each endpoint accepts. |

## Zod Utilities

| Name | Description |
|------|-------------|
| [`zod-compiler`](https://github.com/gajus/zod-compiler) | Compile Zod schemas into zero-overhead validation functions at build time. Works with Vite, webpack, esbuild, Rollup, etc. |
| [`babel-plugin-zod-hoist`](https://github.com/gajus/babel-plugin-zod-hoist) | Babel plugin that optimizes Zod performance by hoisting schema definitions to the top of the file, avoiding repeated initialization overhead. |
| [`eslint-plugin-import-zod`](https://github.com/samchungy/eslint-plugin-import-zod) | ESLint plugin to enforce namespace imports for Zod. |
| [`zod-playground`](https://github.com/marilari88/zod-playground) | Interactive playground for testing and exploring Zod and Zod mini schemas in real-time. |
| [`eslint-zod`](https://github.com/marcalexiei/eslint-zod) | ESLint plugins that add custom linting rules to enforce best practices when using Zod and/or Zod Mini. |
| [`Zod Compare`](https://github.com/lawvs/zod-compare) | A utility library for recursively comparing Zod schemas. |
| [`zod-ir`](https://github.com/Reza-kh80/zod-ir) | Comprehensive validation for Iranian data structures (National Code, Bank Cards, Sheba, Crypto, etc) with smart metadata extraction (Bank Names, Logos). Zero dependencies. |
| [`Zod AOT`](https://github.com/wakita181009/zod-aot) | Compile Zod schemas into zero-overhead validation functions at build time. 2-64x faster validation with no code changes. |
| [`@chrock-studio/zod-utils`](https://jsr.io/@chrock-studio/zod-utils) | A collection of Zod utilities focusing on enhanced functionality (e.g. classless Rich Domain Models while maintaining pure data structures). |
| [`oxlint-plugin-import-zod`](https://github.com/samchungy/oxlint-plugin-import-zod) | Oxlint plugin to enforce namespace imports for Zod. |
| [`shorn`](https://shorn.dev) | Compact binary serialization that uses your Zod schema as the wire format. No IDL or codegen. |
| [`zod-india`](https://github.com/Krrishkumar125/zod-india) | Zod schemas for Indian identifiers (GSTIN, PAN, IFSC, UPI, Aadhaar, PIN) with GSTIN and Aadhaar checksum validation. |

## Notes

- Source: https://zod.dev/ecosystem (fetched 2026-12-23)
- Source: https://github.com/colinhacks/zod/blob/03e2223d5bdf5c0ff97d2eeb59ce9aa608d10c4a/packages/docs/components/ecosystem.tsx (fetched 2026-12-23)

## Related

- [For Library Authors](../ecosystem/library-authors.md)
