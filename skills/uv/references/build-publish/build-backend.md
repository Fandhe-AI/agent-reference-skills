---
source: https://docs.astral.sh/uv/concepts/build-backend/
---

# Build backend

The uv build backend (`uv_build`) is a native PEP 517 build backend that transforms a source tree into a source distribution or a wheel.

## Signature / Usage

```toml
[build-system]
requires = ["uv_build>=0.14.0,<0.15"]
build-backend = "uv_build"
```

To create a new project that uses the uv build backend, use `uv init`:

```console
$ uv init
```

## Choosing a build backend

- uv supports all build backends (as specified by PEP 517), but also provides a native build backend (`uv_build`) that integrates tightly with uv to improve performance and user experience.
- The uv build backend is a great choice for most Python projects. It has reasonable defaults, with the goal of requiring zero configuration for most users, but provides flexible configuration to accommodate most Python project structures. It validates project metadata and structures, preventing common mistakes.
- The uv build backend currently **only supports pure Python code**. An alternative backend is required to build a library with extension modules.
- When build scripts or a more flexible project layout are required, consider using the hatchling build backend instead.

## Bundled build backend

The build backend is published as a separate package (`uv_build`) that is optimized for portability and small binary size. However, the `uv` executable also includes a copy of the build backend, which will be used during builds performed by uv, e.g., during `uv build`, if its version is compatible with the `uv_build` requirement. If it's not compatible, a compatible version of the `uv_build` package will be used. Other build frontends, such as `python -m build`, will always use the `uv_build` package, typically choosing the latest compatible version.

## Notes

- Applications are packaged by default since v0.12; with `--no-package` the project has no build system (see [uv init](../project-commands/uv-init.md)).
- The uv build backend follows the same versioning policy as uv. Including an upper bound on the `uv_build` version ensures that your package continues to build correctly as new versions are released.
- Changed in 0.13.0: no breaking changes to the configuration of the uv build backend. If your `[build-system]` table includes an upper bound on `uv_build`, update it to allow 0.13, e.g., `uv_build>=0.13.0,<0.14`.
- Changed in 0.14.0: `uv_build` checks console and GUI script names when building wheels. Names can contain only letters, numbers, `.`, `-`, and `_`, and names consisting entirely of periods are invalid. There is no opt-out.
- Changed in 0.14.0: for a project that requires `uv_build<0.14`, uv may not use the bundled backend and may need to download an older one, which can cause offline builds to fail. To use the bundled backend, allow `uv_build` 0.14 in `[build-system]`.
- Source: https://github.com/astral-sh/uv/blob/0.14.0/docs/concepts/build-backend.md, https://github.com/astral-sh/uv/blob/0.14.0/docs/concepts/projects/init.md, https://github.com/astral-sh/uv/blob/0.14.0/CHANGELOG.md (tag `0.14.0`; fetched 2026-12-23).

## Related

- [Build backend modules](./build-backend-modules.md)
- [Build backend file inclusion](./build-backend-file-inclusion.md)
- [Build backend settings](./build-backend-settings.md)
- [uv build](./uv-build.md)
- [Breaking changes in 0.13.0](../getting-started/breaking-changes-0-13.md)
- [Breaking changes in 0.14.0](../getting-started/breaking-changes-0-14.md)
