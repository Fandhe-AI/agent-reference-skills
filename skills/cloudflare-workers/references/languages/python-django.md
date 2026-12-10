---
source: https://developers.cloudflare.com/workers/languages/python/packages/django/
---

# Django on Python Workers

Django runs on Python Workers through WSGI or ASGI adaptors; D1 and Durable Objects can serve as database backends via `django-cf`.

## Signature / Usage

Quick start:

```bash
uv run pywrangler init django-worker --template https://github.com/cloudflare/python-workers-examples/tree/main/django
cd django-worker
uv run pywrangler dev
```

WSGI (`src/index.py`):

```python
import os

from django.core.wsgi import get_wsgi_application
from workers import wsgi

# your Django settings module
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "app.settings")

app = get_wsgi_application()

Default = wsgi.entrypoint(app)
```

ASGI (`src/index.py`):

```python
import os

from django.core.asgi import get_asgi_application
from workers import asgi

# your Django settings module
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "app.settings")

app = get_asgi_application()

Default = asgi.entrypoint(app)
```

Read a secret in settings (`src/app/settings.py`), created with `uv run pywrangler secret put DJANGO_SECRET_KEY`:

```python
from workers import env

SECRET_KEY = env.DJANGO_SECRET_KEY
```

## Notes

- Python Workers is optimized for ASGI, but WSGI also works with Django. Bindings are exposed to the application through `scope["env"]`. (Source inconsistency: the prose says "`workers.wsgi.fetch` / `asgi.fetch`" while the first two snippets use `entrypoint`; `wsgi.fetch(application, request, self.env)` appears in the D1 example below.)
- D1 and Durable Objects backends need `django-cf` (`dependencies = ["django", "django-cf"]`). Both are SQLite-compatible, drive the synchronous Django ORM (serve through WSGI), and do NOT support transactions: `@transaction.atomic` is a no-op and rollback does not work.
- D1 backend: add a `d1_databases` binding (`binding`, `database_name`, `database_id`), then in settings:

```python
DATABASES = {
    "default": {
        "ENGINE": "django_cf.db.backends.d1",
        # should match the binding name in your wrangler.jsonc
        "CLOUDFLARE_BINDING": "DB",
    }
}
```

```python
import os

from django.core.wsgi import get_wsgi_application
from workers import WorkerEntrypoint, wsgi

# your Django settings module
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "app.settings")
os.environ.setdefault("DJANGO_ALLOW_ASYNC_UNSAFE", "1")

application = get_wsgi_application()

class Default(WorkerEntrypoint):
    async def fetch(self, request):
        return await wsgi.fetch(application, request, self.env)
```

- Durable Objects backend: bind with `durable_objects.bindings` (`name: "DO_STORAGE"`, `class_name: "DjangoDurableObject"`) and `migrations` (`tag: "v1"`, `new_sqlite_classes: ["DjangoDurableObject"]`); settings use `"ENGINE": "django_cf.db.backends.do"`:

```python
import os

from django.core.wsgi import get_wsgi_application
from django_cf.db.backends.do.storage import set_storage
from workers import WorkerEntrypoint, DurableObject, wsgi

# your Django settings module
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "app.settings")
os.environ.setdefault("DJANGO_ALLOW_ASYNC_UNSAFE", "1")

application = get_wsgi_application()

class DjangoDurableObject(DurableObject):
    def __init__(self, ctx, env):
        super().__init__(ctx, env)

        # Tell Django to use the Durable Object storage
        set_storage(self.ctx.storage.sql)

    async def fetch(self, request):
        return await wsgi.fetch(application, request, self.env)

class Default(WorkerEntrypoint):
    async def fetch(self, request):
        id = self.env.DO_STORAGE.idFromName("my-do-backend")
        stub = self.env.DO_STORAGE.get(id)
        return await stub.fetch(request)
```

- With `django-cf` 0.2.17, set `DJANGO_ALLOW_ASYNC_UNSAFE=1` before initializing Django in the WSGI examples for the D1 and Durable Objects backends (shown in those examples). The backends need this setting to run Django's synchronous ORM in the Worker; it disables Django's async-safety checks for the application. Do not use it as a workaround for other database backends.
- Choose a database setup: (1) if you need Django's ORM on Python Workers, use the `django-cf` backends for D1 or SQLite-backed Durable Objects (no transactions; limits on ORM expressions and lookups, below); (2) if you need Django's ORM with PostgreSQL, run Django in a standard Python environment such as Cloudflare Containers (cloudflare-sandbox-containers skill) and use Django's PostgreSQL settings to connect without Hyperdrive, which avoids the SQLite function limitations that affect the Django admin's date hierarchy; (3) if you need PostgreSQL from Python Workers without Django's ORM, query PostgreSQL with `asyncpg` through Hyperdrive (https://developers.cloudflare.com/hyperdrive/examples/python-workers/; PlanetScale Postgres is one provider option). Django's built-in PostgreSQL backend does not use `asyncpg`; using it with `psycopg` on Python Workers needs a compatible build of `libpq`. Even with a compatible driver, Django ORM queries can raise `SynchronousOnlyOperation` under WSGI, and ASGI can fail when Django attempts to start a thread; do not disable Django's async-safety checks to work around these PostgreSQL errors.
- SQLite user-defined functions and ORM lookups: Django's standard SQLite backend registers Python user-defined functions (UDFs) on its `sqlite3` connection for expressions such as `TruncDay` and lookups such as `__regex`. Neither the D1 binding nor the Durable Objects SQL API exposes `sqlite3.Connection.create_function()`, even when Django runs inside the Durable Object and uses `ctx.storage.sql` directly (a Durable Object RPC method cannot be called by SQLite as a SQL function). In `django-cf` 0.2.17 these ORM features fail on both D1 and Durable Objects because the backends do not register the required functions: date and time lookups and expressions (`__month`, `__day`, `__week_day`, `__hour`, `__date`, `Extract*`, `TruncDate`, `TruncTime`); duration arithmetic such as `F("start") + timedelta(days=1)` and `F("end") - F("start")`; regular expression lookups (`__regex`, `__iregex`); hash, string, and math functions (`MD5`, `SHA*`, `LPad`, `RPad`, `Repeat`, `Reverse`, `Cot`, `Power`, `Ceil`); statistical aggregates (`StdDev`, `Variance`). Separately, in 0.2.17 `Trunc*` expressions that use the rewrite to built-in SQLite functions and `QuerySet.datetimes()` on a `DateTimeField` with `USE_TZ=True` fail on both backends with `Wrong number of parameter bindings for SQL query.` (the rewrite removes two placeholders but still passes their values, and does not convert the timestamp to the requested time zone). Lookups that still call unavailable functions can fail with `no such function` (for example `__regex` uses `REGEXP`). These errors reach Python as `pyodide.ffi.JsException`, not Django's `OperationalError`. Workarounds: filter by day with timestamp ranges (with `USE_TZ=True` convert the start of the local day and the start of the next local day separately to UTC and filter with `timestamp__gte=start_utc` and `timestamp__lt=end_utc`; this filters rows by day but does not group them by day); use `__startswith` / `__contains` for literal prefix or substring matches if SQLite's `LIKE` behavior (case-insensitive for ASCII letters) meets your needs; test queries on each backend you use (start with `uv run pywrangler dev`, then verify against D1 or a SQLite-backed Durable Object in a deployed test environment, including around local midnight and daylight saving changes). The built-in Django admin date list filter already uses range comparisons; test `date_hierarchy` separately, because selecting a date applies a range filter but building the navigation still uses date truncation.
- Static files: collect Django's static files into the directory you deploy with Workers Static Assets. In the example project, update the settings as shown below (keep existing `INSTALLED_APPS` entries and add `django.contrib.staticfiles`), add a sample stylesheet so there is a file to collect, then run `collectstatic` before `pywrangler dev` and before deploying (Wrangler fails if the asset directory does not exist; replace `hello_django.settings` with your settings module if it differs). Set `assets.directory` to `./public` in your Wrangler configuration; `collectstatic` writes the stylesheet to `public/static/example.css`; open `/static/example.css` on your local and deployed Worker to verify. By default requests that match static assets bypass the Python handler, so you do not need to forward them through `ASSETS.fetch()`; if your Worker needs to authenticate requests or modify responses for a path, configure Worker-first routing for that path (see ../static-assets/routing-worker-script.md) and use an assets binding to fetch assets from your Worker code. Keep collected files out of version control; to regenerate them before deployment, add `collectstatic` to a custom build command.

```python
from pathlib import Path

INSTALLED_APPS = ["django.contrib.staticfiles"]
STATIC_URL = "/static/"
STATICFILES_DIRS = [Path(__file__).resolve().parent / "static"]
STATIC_ROOT = Path(__file__).resolve().parents[2] / "public" / "static"
```

```css
body {
	font-family: system-ui, sans-serif;
}
```

```sh
uv run django-admin collectstatic --settings=hello_django.settings --pythonpath=src --noinput
```

- Examples in `cloudflare/python-workers-examples`: `django` and `django-todo-d1`.
- Source: https://developers.cloudflare.com/workers/languages/python/packages/django/ (cloudflare-docs production 9849621, fetched 2026-12-10)

## Related

- [python-packages.md](./python-packages.md)
- [python-flask.md](./python-flask.md)
- [python-fastapi.md](./python-fastapi.md)
