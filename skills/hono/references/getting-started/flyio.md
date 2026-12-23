# Fly.io

Fly.io runs applications as containers on Fly Machines. It builds a container image from the project, so the Node.js starter from create-hono runs there without changes.

## Signature / Usage

Install flyctl (macOS with Homebrew shown) and log in (`fly auth signup` for a new account):

```sh
brew install flyctl
```

```sh
fly auth login
```

Create the project (select `nodejs`) and run it locally:

```sh
npm create hono@latest my-app
```

```sh
cd my-app
npm i
```

```sh
npm run dev
```

Create the app and deploy it, then open it:

```sh
fly launch
```

```sh
fly apps open
```

Deploy again after a change:

```sh
fly deploy
```

## Notes

- `fly launch` detects Node.js, writes a `Dockerfile` and a `fly.toml`, adds `@flydotio/dockerfile` to the dev dependencies, and shows the settings it picked before creating anything. The generated `fly.toml` sends traffic to port `3000`, the port the starter listens on.
- Source: https://hono.dev/docs/getting-started/flyio (honojs/website@7b9e9a7, retrieved 2026-12-23)

## Related

- [Node.js](./nodejs.md)
