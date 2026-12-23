---
source: https://github.com/astral-sh/uv/blob/0.14.0/CHANGELOG.md
---

# Breaking changes in 0.14.0

uv 0.14.0 (released 2026-12-17) makes the cache content-addressed, uses system certificates by default on macOS and Windows, and includes further breaking changes and two deprecations. Most users are expected to upgrade without changes.

## Signature / Usage

Select the bundled Mozilla roots explicitly in an image (`UV_TLS_CA_STORE=bundled` also restores the previous behavior on macOS and Windows).

Snippet taken from https://docs.astral.sh/uv/guides/integration/docker/

```dockerfile
FROM ghcr.io/astral-sh/uv:debian-slim
ENV UV_TLS_CA_STORE=bundled
```

Lock a script that runs with `UV_LOCKED` or `UV_FROZEN` set, or deliberately lower a lockfile revision:

Adapted (not in the official docs): assembled from commands quoted inline in the 0.14.0 CHANGELOG.

```console
$ uv lock --script example.py
$ uv lock --refresh
```

Check which directory is the cache before bypassing the cache tag check. `--force` also skips the wait for the cache lock, so make sure the cache is not in use:

Adapted (not in the official docs): assembled from commands quoted inline in the 0.14.0 CHANGELOG.

```console
$ uv cache dir
$ uv cache clean --force
```

Skip configuration discovery without the removed global `--isolated` flag:

Adapted (not in the official docs): assembled from commands quoted inline in the 0.14.0 CHANGELOG.

```console
$ uv --no-config pip install requests
```

Allow `uv_build` 0.14 so the bundled build backend is used.

Snippet taken from https://docs.astral.sh/uv/concepts/build-backend/

```toml
[build-system]
requires = ["uv_build>=0.14.0,<0.15"]
build-backend = "uv_build"
```

## Notes

- Source: https://github.com/astral-sh/uv/blob/0.14.0/CHANGELOG.md (tag `0.14.0`; fetched 2026-12-23).
- The `console` examples on this page are assembled from commands that the CHANGELOG quotes inline; they are not code blocks in the official docs.

### Breaking changes

**Content-addressed cache by default.** uv stores one copy of a wheel based on its contents, and can hardlink identical files across wheels. Existing cache entries are reused, and the cache can still be shared with older versions. uv now rejects wheels with multiple entries for the same output path, even if the contents are identical (on case-insensitive file systems, also names that differ only in case). There is no opt-out while ZIP validation is enabled; `UV_INSECURE_NO_ZIP_VALIDATION=1` turns validation off as a temporary measure, but it bypasses integrity checks and can let uv install potentially malicious ZIP files. Rebuild your own affected wheels without the conflicting entries, and report affected dependencies.

**System certificates by default on macOS and Windows.** Linux still uses the bundled roots. HTTPS requests may fail if the system does not trust a root in uv's bundle. Restore the previous behavior with `--tls-ca-store bundled` or `UV_TLS_CA_STORE=bundled`; for scripts that also run on older uv versions, set `UV_SYSTEM_CERTS=false`. To try the system store on Linux, use the `system-certs-default` preview feature.

**Download size limits for package indexes.** The size advertised by the index or recorded in `uv.lock` is now an upper limit for wheel and source distribution downloads, so an index that underreports sizes makes resolution or installation fail. Fix the index. As an opt-out, set `ignore-file-sizes = true` on that index only: without the limit, an index can stall uv by sending data indefinitely (hashes are still verified, but only after the download finishes).

**`uv pip` honors build policy environment variables.** `uv pip install`, `sync`, and `compile` now read `UV_NO_BUILD`, `UV_NO_BINARY`, `UV_NO_BUILD_PACKAGE`, and `UV_NO_BINARY_PACKAGE`. Local editable requirements can still be built with `UV_NO_BUILD=1`. Opt out with `--only-binary :none:` (allow source builds) or `--no-binary :none:` (allow prebuilt wheels). For scripts shared with older uv versions, pass `--only-binary :all:` or `--no-binary :all:` (or package names) explicitly.

**Per-package build restrictions are combined.** `--no-build-package` and `--no-binary-package` no longer replace the lists from the environment; names from the command line, environment, and configuration files are merged. Put `:none:` before the names to discard the other entries, e.g. `--no-binary-package :none:,scipy`.

**Lowering a lockfile revision requires `--refresh`.** uv refuses to update a project or script lockfile if doing so would lower its `revision`. Upgrade uv and use one version across the team and CI. Opt out with `--refresh`; a newer uv raises the revision again when it next writes the lockfile.

**`UV_LOCKED` / `UV_FROZEN` require script lockfiles.** `uv run` of a script with inline metadata and no lockfile now fails instead of warning. Lock the script and commit `example.py.lock`, or override with `--no-locked` / `--no-frozen`.

**Invalid `exclude-newer` values are errors.** An invalid `exclude-newer` or `exclude-newer-package` value in `pyproject.toml` previously made uv warn and ignore the file's uv settings. No opt-out: correct the value (e.g. `"7 days"`, not `"7 dayz"`).

**Conditional index pins are honored in workspaces.** A conditionally pinned index now applies only where its condition is met, instead of possibly locking the wrong index for some environments. No opt-out.

**`native-tls` options removed.** `--native-tls` and `--no-native-tls` are rejected, `UV_NATIVE_TLS` is ignored, and the `native-tls` setting is no longer recognized. Use `--tls-ca-store system` / `bundled` (also `UV_TLS_CA_STORE`, `tls-ca-store`). For versions before 0.13.17, use `--system-certs` / `--no-system-certs`, `UV_SYSTEM_CERTS`, or `system-certs`.

**`uv cache clean` / `prune` require a valid cache tag.** Both check for a valid `CACHEDIR.TAG` file before removing files from a nonempty directory. `--force` opts out; check the directory with `uv cache dir` first and ensure the cache is not in use.

**Invalid console and GUI script names are rejected.** Names may contain only letters, numbers, `.`, `-`, and `_`, and cannot consist entirely of periods. uv checks them when installing wheels and `uv_build` when building. No opt-out: rename (e.g. `foo+bar` to `foo-bar`) and rebuild, or report the dependency.

**Older `uv_build` requirements are resolved separately.** Projects that require `uv_build<0.14` may make uv download an older backend instead of using the bundled one, which can break offline builds. Allow 0.14, e.g. `uv_build>=0.14.0,<0.15`.

**`REQUESTED` is written only for direct requirements.** In a fresh environment, `uv pip install requests` marks `requests` but not `urllib3`. Requirements from a `requirements.txt` file count as direct. There is no way to mark every package again; `UV_NO_INSTALLER_METADATA=1` disables installer metadata entirely.

**Global `--isolated` removed.** Use `--no-config` to skip configuration discovery. `uv run --isolated` and `UV_ISOLATED=1` still run a command in a fresh virtual environment without creating or updating the project lockfile.

**Legacy tar backend removed.** `UV_LEGACY_TAR_BACKEND` is ignored and `tar-codec` is always used. No opt-out: report a source distribution that only worked with the legacy backend.

**Relative publish check paths resolve against `--directory`.** `uv publish --directory work --check-url ./simple` now checks `work/simple`. To check the same index across uv versions, pass an absolute path via `--check-url` or `UV_PUBLISH_CHECK_URL`.

**Invalid dependency and Python version specifiers are rejected.** uv no longer repairs values such as `torch (>=1.9.*)`; it skips distributions with invalid `Requires-Dist` or `Requires-Python` specifiers, so a pinned version may become unavailable. No opt-out: move to a version with valid metadata or relax the pin.

**Environment marker nesting is limited to 32 levels** of parentheses (the number of `and` / `or` conditions is not limited). No opt-out: remove redundant parentheses or report the dependency.

**`include-group` nesting is limited to 32 levels** (a group may still include more than 32 groups directly). No opt-out: shorten the chain by inlining a referenced group.

**`uv init --virtual` removed.** Use `uv init --no-package`.

**`uv venv --system` / `--no-system` removed.** They had no effect; delete them.

**`--python-fetch` removed.** Its value was ignored; delete the option and its value. To disable automatic Python downloads set `UV_PYTHON_DOWNLOADS=manual`; to disable all downloads pass `--no-python-downloads` or set `UV_PYTHON_DOWNLOADS=never`.

### Deprecations

- **Dates and datetimes without a UTC offset in `exclude-newer` / `exclude-newer-package` configuration** now warn, because the cutoff depends on the system time zone. Use the timestamp suggested in the warning; `--preview-features local-date-exclude-newer` turns the warning into an error, and a future version will error. Dates given on the command line or in `UV_EXCLUDE_NEWER` are unaffected.
- **`UV_SYSTEM_PYTHON` is renamed to `UV_PIP_SYSTEM_PYTHON`** (for `uv pip` and `uv python find` without `--script`). To support older uv versions, set both to the same value, which does not trigger the warning. A future version will ignore `UV_SYSTEM_PYTHON`.

## Related

- [Breaking changes in 0.13.0](./breaking-changes-0-13.md)
- [Versioning policy](./versioning-policy.md)
- [TLS certificates](../indexes-auth/certificates.md)
- [Caching](../configuration/cache.md)
