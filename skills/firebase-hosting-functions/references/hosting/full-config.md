---
source: https://firebase.google.com/docs/hosting/full-config
---

# Configure hosting behavior

Configure Hosting in `firebase.json`: deployed files, custom 404 page, redirects, rewrites, headers, URL forms, and the priority order of responses.

## Signature / Usage

Hosting configuration lives in the `hosting` section of [`firebase.json`](https://firebase.google.com/docs/cli#the_firebasejson_file), created by `firebase init`. Running `firebase init` again and selecting Hosting overwrites the `hosting` section with the default configuration. The snippets below are fragments of that file; comments are allowed.

### Priority order of Hosting responses

The different Firebase Hosting configuration options described on this page
can sometimes overlap. If there is a conflict, Hosting determines its
response using the following priority order:

1. Reserved namespaces that begin with a `/__/*` path segment
2. Configured redirects
3. Exact-match static content
4. Configured rewrites
5. Custom 404 page
6. Default 404 page

> [!IMPORTANT]
> **Important:** Within each of `redirects` and `rewrites`, Hosting applies the *first* rule whose URL pattern matches the requested path, so order the rules deliberately. Configured `redirects` still take precedence over `rewrites`.

With [i18n rewrites](./i18n-rewrites.md), exact-match and 404 handling expand to include the "i18n content".

### Specify which files to deploy

```
"hosting": {
  "public": "public",  // the only required attribute for Hosting
  "ignore": [
    "firebase.json",
    "**/.*",
    "**/node_modules/**"
  ]
}
```

- `public` (**required**): the directory to deploy, which must exist in your project directory.
- `ignore` (optional): files to ignore on deploy, as globs handled the way Git handles `.gitignore`.

### Customize a 404/Not Found page

Create `404.html` with your content in the `public` directory. Hosting displays it for `404 Not Found` errors on your domain or subdomain.

### Configure redirects

```
"hosting": {
  // ...

  // Returns a permanent redirect to "/bar" for requests to "/foo" (but not "/foo/**")
  "redirects": [ {
    "source": "/foo",
    "destination": "/bar",
    "type": 301
  } ]
}
```

More detailed example:

Adapted (not in the official docs): the missing commas are added.
```text
"hosting": {
  // ...

  "redirects": [ {
    // Returns a permanent redirect to "/bar" for requests to both "/foo" and "/foo/**"
    "source": "/foo{,/**}",
    "destination": "/bar",
    "type": 301
  }, {
    // Returns a temporary redirect for all requests to files or directories in the "firebase" directory
    "source": "/firebase/**",
    "destination": "https://firebase.google.com/",
    "type": 302
  }, {
    // A regular expression-based redirect equivalent to the above behavior
    "regex": "/firebase/.*",
    "destination": "https://firebase.google.com/",
    "type": 302
  } ]
}
```

Hosting compares `source` or `regex` against the URL path at the start of every request, before checking whether a file exists there.

### Capture URL segments for redirects

With a `source` glob, capture a segment with a `:` prefix; add `*` after it to also capture the remaining path:

```
"hosting": {
  // ...

  "redirects": [ {
    "source": "/blog/:post*",  // captures the entire URL segment beginning at "post"
    "destination": "https://blog.myapp.com/:post", // includes the entire URL segment identified and captured by the "source" value
    "type": 301
  }, {
    "source": "/users/:id/profile",  // captures only the URL segment "id", but nothing following
    "destination": "/users/:id/newProfile",  // includes the URL segment identified and captured by the "source" value
    "type": 301
  } ]
}
```

With `regex` (RE2), use named or unnamed capture groups. Named groups are referenced with a `:` prefix, unnamed ones by their index from 1:

Adapted (not in the official docs): the backslash in `\d` is escaped so that the string is valid JSON.
```text
"hosting": {
  // ...

  "redirects": [ {
    "regex": "/blog/(?P<post>.+)",  // if you're familiar with PCRE, be aware that RE2 requires named capture groups to begin with ?P
    "destination": "https://blog.myapp.com/:post",  // includes the entire URL segment identified and captured by the `regex` value
    "type": 301
  }, {
    "regex": "/users/(\\d+)/profile",  // uses the \d directive to only match numerical path segments
    "destination": "/users/:1/newProfile",  // the first capture group to be seen in the `regex` value is named 1, and so on
    "type": 301
  } ]
}
```

### Configure rewrites

Rewrites show the same content for multiple URLs, for example for apps that use HTML5 `pushState`. Hosting applies a rewrite only if no file or directory exists at the matching URL path, and returns the destination content instead of a redirect.

```
"hosting": {
// ...

// Add the "rewrites" attribute within "hosting"
"rewrites": [ {
  // Serves index.html for requests to files or directories that do not exist
  "source": "**",
  "destination": "/index.html"
}, {
  // Serves index.html for requests to both "/foo" and "/foo/**"
  // Using "/foo/**" only matches paths like "/foo/xyz", but not "/foo"
  "source": "/foo{,/**}",
  "destination": "/index.html"
}, {
  // A regular expression-based rewrite equivalent to the above behavior
  "regex": "/foo(/.*)?",
  "destination": "/index.html"
}, {
  // Excludes specified pathways from rewrites
  "source": "!/@(js|css)/**",
  "destination": "/index.html"
} ]
}
```

### Direct requests to a function

For example, to direct all requests for `/bigben` to the `bigben` function:

Adapted (not in the official docs): the missing comma after `region` is added.
```text
"hosting": {
  // ...

  // Directs all requests from the page `/bigben` to execute the `bigben` function
  "rewrites": [ {
    "source": "/bigben",
    "function": {
      "functionId": "bigben",
      "region": "us-central1",  // optional
      "pinTag": true            // optional
    }
  } ]
}
```

See [Serve dynamic content with Cloud Functions](./functions.md) for how `region` and `pinTag` work and which HTTP methods are supported.

### Direct requests to a Cloud Run container

```
"hosting": {
 // ...

 // Directs all requests from the page `/helloworld` to trigger and run a `helloworld` container
 "rewrites": [ {
   "source": "/helloworld",
   "run": {
     "serviceId": "helloworld",  // "service name" (from when you deployed the container image)
     "region": "us-central1"  // optional (if omitted, default is us-central1)
   }
 } ]
}
```

See [Serve dynamic content with Cloud Run](./cloud-run.md) for `pinTag`, the supported regions, and HTTP methods.

### Configure headers

```
"hosting": {
  // ...

  // Applies a CORS header for all font files
  "headers": [ {
    "source": "**/*.@(eot|otf|ttf|ttc|woff|font.css)",
    "headers": [ {
      "key": "Access-Control-Allow-Origin",
      "value": "*"
    } ]
  } ]
}
```

More detailed example:

Adapted (not in the official docs): the backslash in `\w` and `\.` is escaped so that the string is valid JSON.
```text
"hosting": {
  // ...

  "headers": [ {
    // Overrides the default 1 hour browser cache with a 2 hour cache for all image files
    "source": "**/*.@(jpg|jpeg|gif|png)",
    "headers": [ {
      "key": "Cache-Control",
      "value": "max-age=7200"
    } ]
  }, {
    // A regular expression-based rewrite equivalent to the above behavior
    "regex": ".+/\\w+\\.(jpg|jpeg|gif|png)$",
    "headers": [ {
      "key": "Cache-Control",
      "value": "max-age=7200"
    } ]
  }, {
    // Sets the cache header for 404 pages to cache for 5 minutes
    "source": "404.html",
    "headers": [ {
      "key": "Cache-Control",
      "value": "max-age=300"
    } ]
  } ]
}
```

Header URL patterns are matched *before* rewrite rules are applied, and matching rules are applied in the order they are defined. Firebase Hosting overwrites `Strict-Transport-Security` on default Hosting subdomains (like `*.web.app`); connected custom domains serve the configured value.

### Control `.html` extensions

When `cleanUrls` is `true`, Hosting drops the `.html` extension from uploaded file URLs, and redirects requests that include it with a `301`.

```
"hosting": {
  // ...

  // Drops `.html` from uploaded URLs
  "cleanUrls": true
}
```

### Control trailing slashes

- `true`: Hosting redirects URLs to add a trailing slash.
- `false`: Hosting redirects URLs to remove a trailing slash.
- Unspecified: trailing slashes are used only for directory index files (for example, `about/index.html`).

```
"hosting": {
  // ...

  // Removes trailing slashes from URLs
  "trailingSlash": false
}
```

`trailingSlash` does not affect rewrites to dynamic content served by Cloud Functions or Cloud Run.

### Glob pattern matching

Hosting uses extglob-style [glob](https://en.wikipedia.org/wiki/Glob_%28programming%29) patterns:

- `firebase.json`: only matches the `firebase.json` file in the root of the `public` directory
- `**`: matches any file or folder in an arbitrary sub-directory
- `*`: only matches files and folders in the root of the `public` directory
- `**/.*`: matches any file beginning with `.` in an arbitrary sub-directory
- `**/node_modules/**`: matches any file or folder inside a `node_modules` folder at any depth
- `**/*.@(jpg|jpeg|gif|png)`: matches any file ending with exactly one of these extensions

### Full Hosting configuration example

Adapted (not in the official docs): the deprecated Dynamic Links entries and the trailing comma are removed.
```text
{
  "hosting": {

    "public": "dist/app",  // "public" is the only required attribute for Hosting

    "ignore": [
      "firebase.json",
      "**/.*",
      "**/node_modules/**"
    ],

    "redirects": [ {
      "source": "/foo",
      "destination": "/bar",
      "type": 301
    } ],

    "rewrites": [ {
      // Shows the same content for multiple URLs
      "source": "/app/**",
      "destination": "/app/index.html"
    }, {
      // Directs a request to Cloud Functions
      "source": "/bigben",
      "function": "bigben"
    }, {
      // Directs a request to a Cloud Run containerized app
      "source": "/helloworld",
      "run": {
        "serviceId": "helloworld",
        "region": "us-central1"
      }
    } ],

    "headers": [ {
      "source": "**/*.@(eot|otf|ttf|ttc|woff|font.css)",
      "headers": [ {
        "key": "Access-Control-Allow-Origin",
        "value": "*"
      } ]
    } ],

    "cleanUrls": true,

    "trailingSlash": false
  }
}
```

## Options / Props

| Field | Description |
|---|---|
| `redirects[].source` or `regex` | Pattern matched against the request URL path: a glob (`source`, recommended) or an [RE2 regular expression](https://github.com/google/re2/wiki/Syntax). |
| `redirects[].destination` | Static URL (relative or absolute) for the new request. |
| `redirects[].type` | `301` (Moved Permanently) or `302` (Found). |
| `rewrites[].source` or `regex` | Pattern that triggers the rewrite. |
| `rewrites[].destination` | A local file that must exist. |
| `rewrites[].function`, `rewrites[].run` | Target function or Cloud Run service instead of a file. |
| `headers[].source` or `regex` | Pattern that triggers the headers. Use `404.html` to match the custom 404 page. |
| `headers[].headers[]` | `key` and `value` of each [response header](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers). |
| `cleanUrls`, `trailingSlash` | URL form control (optional). |

## Notes

- `Access-Control-Allow-Origin: *` lets any website read the matched files. Use it only for public assets such as fonts.
- Comments work because `firebase-tools` 16.0.1 reads `firebase.json` with a comment-stripping parser; trailing commas and unescaped backslashes are still syntax errors.
- Corrected: the official examples miss commas in the redirects example and after `region`, use invalid JSON escapes (`\d`, `\w`, `\.`), and misspell `PROPFIND` as `PROFIND` (see [Serve dynamic content with Cloud Functions](./functions.md)).
- Omitted: the Dynamic Links rewrite section and the related `appAssociation` settings; the official page marks Firebase Dynamic Links as deprecated.
- The deployed `firebase.json` can be checked with the [Hosting REST API](https://firebase.google.com/docs/reference/hosting/rest) releases list.
- Source: https://firebase.google.com/docs/hosting/full-config (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Serve dynamic content with Cloud Functions](./functions.md)
- [Serve dynamic content with Cloud Run](./cloud-run.md)
- [Manage cache behavior](./manage-cache.md)
- [i18n rewrites](./i18n-rewrites.md)
