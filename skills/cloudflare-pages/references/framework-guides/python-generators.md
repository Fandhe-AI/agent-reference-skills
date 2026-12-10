---
source: https://developers.cloudflare.com/pages/framework-guides/deploy-a-sphinx-site/, https://developers.cloudflare.com/pages/framework-guides/deploy-an-mkdocs-site/, https://developers.cloudflare.com/pages/framework-guides/deploy-a-pelican-site/
---

# Sphinx, MkDocs and Pelican

Python-based generators. Each records its dependencies in `requirements.txt`, which Pages installs automatically; Build Image v3 includes Python 3.13 by default, and `PYTHON_VERSION` is only needed to pin another version.

## Signature / Usage

Sphinx:

```sh
mkdir my-sphinx-project
cd my-sphinx-project
python3 -m venv .venv
source .venv/bin/activate
pip install sphinx
```

Record the dependency so Pages installs it during builds, then scaffold the site:

```sh
echo "sphinx" > requirements.txt
sphinx-quickstart
```

Answers to the `sphinx-quickstart` prompts and the `.gitignore` the guide recommends:

```txt output
Separate source and build directories (y/n) [n]: y
Project name: <Your project name>
Author name(s): <Your author name>
Project release []: <Leave blank or provide a version>
Project language [en]: <Leave blank for en or provide a language code>
```

```txt title=".gitignore"
.venv/
build/
```

MkDocs:

```sh
python3 -m venv .venv
source .venv/bin/activate
pip install mkdocs
```

```sh
mkdocs new <PROJECT_NAME>
cd <PROJECT_NAME>
```

```sh
echo "mkdocs" > requirements.txt
```

Pelican:

```sh
mkdir my-pelican-site
cd my-pelican-site
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install pelican
```

```sh
echo "pelican" > requirements.txt
```

```sh
mkdir content
echo ".venv/" >> .gitignore
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| Production branch | — | — | `main` |
| Sphinx build command | — | — | `make html` |
| Sphinx build directory | — | — | `build/html` (answer `y` to "Separate source and build directories" in `sphinx-quickstart`) |
| MkDocs build command | — | — | `mkdocs build` |
| MkDocs build directory | — | — | `site` |
| Pelican build command | — | — | `pelican content` |
| Pelican build directory | — | — | `output` |
| `PYTHON_VERSION` | — | — | Optional environment variable to pin a Python version instead of the Build Image v3 default (3.13); set under **Environment variables**, see [build-image.md](../configuration/build-image.md) |

## Notes

- For new projects Cloudflare recommends Workers; see cloudflare-workers framework-guides.
- Migration (older revision of these guides): they used Pipenv, `pip freeze > requirements.txt` and `PYTHON_VERSION` 3.7 (the Sphinx guide called 3.7 the latest version supported by Pages). The current guides use a virtual environment, a hand-written `requirements.txt` and the Build Image v3 default Python.
- Sphinx, MkDocs and Pelican guides each carry a note that you can also deploy static sites to Cloudflare Workers Static Assets (https://developers.cloudflare.com/workers/static-assets/) with Git-connected Workers Builds (https://developers.cloudflare.com/workers/ci-cd/builds/).
- Pelican: `content` is the directory name set in the build command.
- Sphinx, MkDocs and Pelican themselves are out of scope for this skill.
- Source: https://developers.cloudflare.com/pages/framework-guides/deploy-a-sphinx-site/, https://developers.cloudflare.com/pages/framework-guides/deploy-an-mkdocs-site/, https://developers.cloudflare.com/pages/framework-guides/deploy-a-pelican-site/ (fetched 2026-12-10, cloudflare-docs 9849621)

## Related

- [docs-site-generators.md](./docs-site-generators.md)
- [overview.md](./overview.md)
