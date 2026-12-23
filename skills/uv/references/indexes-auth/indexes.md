---
source: https://docs.astral.sh/uv/concepts/indexes/
---

# Package indexes

By default, uv uses the Python Package Index (PyPI) for dependency resolution and package installation. uv can be configured to use other package indexes, including private indexes, via the `[[tool.uv.index]]` configuration option (and `--index`, the analogous command-line option).

## Signature / Usage

```toml
[[tool.uv.index]]
# Optional name for the index.
name = "pytorch"
# Required URL for the index.
url = "https://download.pytorch.org/whl/cpu"
```

```shell
# On the command line.
$ uv lock --index pytorch=https://download.pytorch.org/whl/cpu
# Via an environment variable.
$ UV_INDEX=pytorch=https://download.pytorch.org/whl/cpu uv lock
```

## Defining an index

- Indexes are prioritized in the order in which they are defined: the first index listed in the configuration file is the first consulted. Indexes provided via the command line take precedence over those in the configuration file.
- By default, uv includes PyPI as the "default" index, i.e., the index used when a package is not found on any other index. To exclude PyPI, set `default = true` on another index entry (or use the `--default-index` command-line option):

```toml
[[tool.uv.index]]
name = "pytorch"
url = "https://download.pytorch.org/whl/cpu"
default = true
```

- The default index is always treated as lowest priority, regardless of its position in the list of indexes.
- Index names may only contain alphanumeric characters, dashes, underscores, and periods, and must be valid ASCII.
- When providing an index on the command line (`--index` or `--default-index`) or through an environment variable (`UV_INDEX` or `UV_DEFAULT_INDEX`), use its URL, a configured name, or the `<name>=<url>` syntax.
- With `--preview-features index-by-name`, configured index names take precedence over matching paths.

## Pinning a package to an index

A package can be pinned to a specific index by specifying the index in its `tool.uv.sources` entry. To pin a package to a proxied index, use the upstream index's name. To ensure that `torch` is always installed from the `pytorch` index:

```toml
[tool.uv.sources]
torch = { index = "pytorch" }

[[tool.uv.index]]
name = "pytorch"
url = "https://download.pytorch.org/whl/cpu"
```

To pull from a different index based on the platform, provide a list of sources disambiguated by environment markers:

```toml
[project]
dependencies = ["torch"]

[tool.uv.sources]
torch = [
  { index = "pytorch-cpu", marker = "sys_platform == 'darwin'"},
  { index = "pytorch-cu130", marker = "sys_platform != 'darwin'"},
]

[[tool.uv.index]]
name = "pytorch-cpu"
url = "https://download.pytorch.org/whl/cpu"

[[tool.uv.index]]
name = "pytorch-cu130"
url = "https://download.pytorch.org/whl/cu130"
```

An index can be marked as `explicit = true` to prevent packages from being installed from that index unless explicitly pinned to it:

```toml
[tool.uv.sources]
torch = { index = "pytorch" }

[[tool.uv.index]]
name = "pytorch"
url = "https://download.pytorch.org/whl/cpu"
explicit = true
```

## Searching across multiple indexes

By default, uv stops at the first index on which a given package is available, and limits resolutions to those present on that first index (`first-index`). If a package exists on an internal index specified via `[[tool.uv.index]]`, it is always installed from that internal index, never from PyPI. The intent is to prevent "dependency confusion" attacks.

Use the `--index-strategy` command-line option, or the `UV_INDEX_STRATEGY` environment variable, to opt in to alternate behaviors:

| Value | Description |
|-------|-------------|
| `first-index` (default) | Search for each package across all indexes, limiting the candidate versions to those present in the first index that contains the package. |
| `unsafe-first-match` | Search for each package across all indexes, but prefer the first index with a compatible version, even if newer versions are available on other indexes. |
| `unsafe-best-match` | Search for each package across all indexes, and select the best version from the combined set of candidate versions. |

## Notes

- Named indexes referenced via `tool.uv.sources` must be defined within the project's `pyproject.toml`; indexes provided via the command line, environment variables, or user-level configuration are not recognized.
- In a workspace, a member can reference an index defined in its own `pyproject.toml` or in the workspace root's `pyproject.toml`; if both define the same name, the member's definition takes precedence. However, per-index settings such as `cache-control`, `ignore-error-codes`, and `ignore-file-sizes` are read from the workspace configuration, so define the index at the workspace root to apply them, even if only one member uses it.
- If an index is marked as both `default = true` and `explicit = true`, it is treated as an explicit index (only usable via `tool.uv.sources`) while also removing PyPI as the default index.
- `unsafe-best-match` is the closest to pip's behavior, but exposes users to the risk of "dependency confusion" attacks.
- Source: https://docs.astral.sh/uv/concepts/indexes/ (uv 0.14.0, tag `0.14.0`; fetched 2026-12-23). Proxy indexes were added in 0.13.13 as a preview feature (`proxy-index`).

### Ignoring incorrect file sizes

By default, uv stops downloading a wheel or source distribution if it exceeds the size reported by the index. If an index reports incorrect sizes, set `ignore-file-sizes = true` for that index. uv will still verify hashes, but only once the download finishes, so without the limit an index can stall uv by sending data indefinitely. Use it only for the affected index (uv 0.14.0 or later).

```toml
[[tool.uv.index]]
name = "internal"
url = "https://internal.example.com/simple"
ignore-file-sizes = true
```

With `ignore-file-sizes = true`, uv omits file sizes from that index when generating a `pylock.toml` file. The setting does not affect how uv checks sizes when installing from `pylock.toml`.

### Proxy indexes

Note: Proxy indexes are in [preview](../configuration/preview-features.md) and may change in future releases.
Pass `--preview-features proxy-index` or set
`preview-features = ["proxy-index"]` in your uv configuration to silence the preview warning.

Proxy indexes route package resolution and downloads through an alternative registry without
changing the upstream index and package download URLs recorded in lockfiles.

This is useful when a local policy requires some contributors to use a registry that excludes newly
published packages, while others use the upstream index directly. Configuring the relationship
between the proxy and upstream index lets both groups share a lockfile without changing its URLs.

To configure a proxy index, add a `[[tool.uv.proxy-index]]` entry with `proxy-for` set to the
upstream index's name or Simple API URL. The proxy's `url` tells uv where to look up packages, and
its `artifact-base-url` tells uv where to download them. In `uv.toml`, use `[[proxy-index]]`
instead.

A URL target selects an existing index, including PyPI when it is the implicit default. It must be
an absolute HTTP(S) URL without credentials, a query, or a fragment. To proxy PyPI across projects
that use it as the default, add this entry to your user-level [`uv.toml`](../configuration/configuration-files.md):

```toml
[[proxy-index]]
name = "mirror"
url = "https://proxy.example.com/simple/"
artifact-base-url = "https://proxy.example.com/files/"
proxy-for = "https://pypi.org/simple/"
```

Note: PyPI's `artifact-base-url` defaults to `https://files.pythonhosted.org/packages/`.

You can also configure proxy indexes using environment variables. The following settings are
equivalent to the `uv.toml` entry above.

```bash
export UV_PROXY_INDEX=mirror=https://proxy.example.com/simple/
export UV_PROXY_INDEX_MIRROR_PROXY_FOR=https://pypi.org/simple/
export UV_PROXY_INDEX_MIRROR_ARTIFACT_BASE_URL=https://proxy.example.com/files/
```

`UV_PROXY_INDEX` accepts one or more `name=URL` entries separated by whitespace. Each proxy requires
both companion variables. As with index credentials, uppercase the proxy name and
replace hyphens and periods with underscores in the variable names. Set
`UV_PROXY_INDEX_{name}_PROXY_FOR` to the upstream's Simple API URL or its exact name.

For each upstream, uv uses the first matching proxy declaration in full. uv reads proxies in
declaration order within each source, starting with `UV_PROXY_INDEX`, followed by project, user, and
system configuration.

Proxy names must be unique across the environment and configuration files, even when one proxy
overrides another.

For a proxy named `mirror`, use `UV_INDEX_MIRROR_USERNAME` and `UV_INDEX_MIRROR_PASSWORD` for
authentication.

When downloading a file recorded in `uv.lock`, uv rewrites its URL to use the proxy without looking
it up in the proxy's package listing. Hiding the file from the listing does not block the download:
the proxy must reject the download itself. uv can still reuse a cached copy.

When installing from `pylock.toml`, uv can use the proxy only if `packages.index` identifies the
upstream index for that package. Without this field, uv downloads directly from the recorded
artifact URL. `uv pip compile --format pylock.toml` records the upstream URL in `packages.index`
when it selects a file from a proxied index.

To proxy a different index, configure its `artifact-base-url`. Give the upstream a `name` if you
want to select it by name:

```toml
[[index]]
name = "private"
url = "https://packages.example.com/simple/"
artifact-base-url = "https://downloads.example.com/packages/"

[[proxy-index]]
name = "private-mirror"
url = "https://proxy.example.com/simple/"
artifact-base-url = "https://proxy.example.com/files/"
proxy-for = "private"
```

For a named upstream, use `UV_INDEX_{name}_ARTIFACT_BASE_URL` to set or override its
`artifact-base-url`. For example, the following environment variables give `uv lock` the same
configuration as the `uv.toml` above.

```bash
export UV_INDEX=private=https://packages.example.com/simple/
export UV_INDEX_PRIVATE_ARTIFACT_BASE_URL=https://downloads.example.com/packages/
export UV_PROXY_INDEX=private-mirror=https://proxy.example.com/simple/
export UV_PROXY_INDEX_PRIVATE_MIRROR_PROXY_FOR=private
export UV_PROXY_INDEX_PRIVATE_MIRROR_ARTIFACT_BASE_URL=https://proxy.example.com/files/
```

Package files must have the same path after each index's `artifact-base-url`. For example,
`https://downloads.example.com/packages/example/package.whl` maps to
`https://proxy.example.com/files/example/package.whl`. Proxies that change package file paths are
not supported. uv does not check the upstream path when locking, so a proxy that changes it can
produce a lockfile that works only through the proxy. To check, try a frozen install without the
proxy in a fresh environment with an empty cache.

uv requires a supported hash for each proxied artifact it writes to `uv.lock` or `pylock.toml`,
including when exporting an existing `uv.lock`. `uv sync --frozen` can install a proxied artifact if
the existing `uv.lock` has no hash for it, but verifies the hash when one is present.

With the `wheel-variants` preview enabled, uv fetches `*-variants.json` metadata from the URL
advertised by the proxy. The `artifact-base-url` mapping does not apply to this metadata.

If artifact downloads require authentication on a different host, configure the credentials on
`artifact-base-url`.

#### Sharing a mirror with older versions of uv

If you already set `UV_DEFAULT_INDEX` to your PyPI mirror, you can leave it set and declare the
mirror as a proxy.

```bash
export UV_DEFAULT_INDEX=https://proxy.example.com/simple/
export UV_PROXY_INDEX="mirror=$UV_DEFAULT_INDEX"
export UV_PROXY_INDEX_MIRROR_PROXY_FOR=https://pypi.org/simple/
export UV_PROXY_INDEX_MIRROR_ARTIFACT_BASE_URL=https://proxy.example.com/files/
export UV_DEFAULT_INDEX_IS_PROXY=1
```

Run `uv lock` to replace mirror URLs in `uv.lock` with PyPI and `files.pythonhosted.org` URLs.
If the lockfile already uses those URLs, they stay the same. uv looks up packages and downloads
files through the mirror.

The upstream keeps the priority of the default it replaces, whether you set that default on the
command line, in the environment, or in a file. Here, PyPI still takes precedence over the project's
default.

This works when the default is just the proxy URL and `proxy-for` selects a default index. If
several proxies serve that index, only the first can stand in for it. If you also pass
`--index https://pypi.org/simple/`, the URL matches that extra index first and uv rejects the
configuration. You can declare the proxy in a config file, but keep it in the environment if an
older uv reads the same file and would reject `[[proxy-index]]`.

Before sharing the updated lockfile, check whether older clients can reach
`files.pythonhosted.org`. Versions that ignore `UV_PROXY_INDEX` still resolve against the mirror,
but `uv sync --frozen` downloads from the URLs in the lockfile. If your network blocks direct
downloads, upgrade those clients before migrating the lockfile. On older versions, `uv lock --check`
can also fail and `uv lock` can write the mirror URLs back.

`uv add --default-index <mirror-url>` leaves the mirror out of `pyproject.toml`. Pass the option
again on subsequent commands or keep `UV_DEFAULT_INDEX` set.

## Related

- [Index authentication](./index-authentication.md)
- [Flat indexes and --index-url](./flat-indexes.md)
- [Authentication](./authentication.md)
