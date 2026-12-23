---
source: https://firebase.google.com/docs/hosting/i18n-rewrites
---

# Internationalization rewrites

Serve different static content depending on the user's country (from the IP address) and preferred language (from `Accept-Language`).

## Signature / Usage

### Set up i18n rewrites

1. Inside your `public` folder, create an "i18n content" directory with a subfolder for each language and country combination:

Adapted (not in the official docs): the fence language of the directory tree is `text`.
```text
public/
    index.html  // your site's default homepage
    404.html  // your site's custom 404 page

    localized-files/
        ALL_ca/
            index.html
        es_ALL/
            index.html
            404.html
        fr/
            index.html
            404.html
        fr_ca/
            index.html
```

   Subfolders are named `languageCode_countryCode` (that language *and* country) or `languageCode` (any country, equivalent to `languageCode_ALL`). Use `ALL` (case-sensitive) for any country (`es_ALL/`) or any language (`ALL_ca/`).

2. Add the `i18n` attribute to `firebase.json`:

Adapted (not in the official docs): the placeholder `...` and the file-name comment are removed.
```text
"hosting": {

  "public": "public",

  "ignore": [
    "firebase.json",
    "**/.*",
    "**/node_modules/**"
  ],

  "i18n": {
    "root": "/localized-files"  // directory that contains your "i18n content"
  }
}
```

   `root` is the directory that contains all the "i18n content" subfolders (`/` if they are at the root of `public`). Leading and trailing slashes are optional.

3. Deploy your content and config.

### Country and language codes

Use lowercase for country and language codes. Country codes are [ISO 3166-1 alpha-2](https://en.wikipedia.org/wiki/ISO_3166-1) codes derived from the IP address. Language codes are [ISO 639-1](https://en.wikipedia.org/wiki/List_of_ISO_639-1_codes) codes from `Accept-Language`, ordered by quality value. Hosting drops regional subtags, so `es-419` or `es-US` cannot be used in folder names.

To serve content for specific countries, use language-country folders. For example, Spain gets `es_es/`, and every other country with `es` or `es-419` gets `es_ALL/`:

```text
public/
    // matches requests that aren't specified by your "i18n content" subfolders
    index.html  // the site's default homepage

    localized-files/

        // matches requests from Spain with a language preference of `es` or `es-foo`
        es_es/
            index.html

        // matches requests from any other country with a language preference of `es` or `es-foo`
        es_ALL/
            index.html
```

### Priority order for "i18n content"

1. Reserved namespaces that begin with a `/__/*` path segment

2. Configured [redirects](./full-config.md)

3. Exact-match static content

   1. Language code + Country code (for example, content from `fr_ca/`)

      The order follows the quality values for each language in the request's
      `Accept-Language` header.

   2. Country code only (for example, content from `ALL_ca/`)

   3. Language code only (for example, content from `fr/` or `es_ALL/`)

      The order follows the quality values for each language in the request's
      `Accept-Language` header.

   4. "Default" exact-match static content

      This is content that's outside the "i18n content" directory, like at the
      root of the `public` directory.

4. Configured [rewrites](./full-config.md)

5. 404 handling

   1. i18n 404 pages

      This follows the same priority order listed above for exact-match
      static content.

   2. [Custom 404](./full-config.md) page

   3. Default 404 page (provided by Firebase)

### Example

For a request with languages `fr`, `en` and country `ca`, Hosting searches in this order:

1. `public/localized-files/fr_ca/`
2. `public/localized-files/en_ca/`
3. `public/localized-files/ALL_ca/`
4. `public/localized-files/fr_ALL/`
5. `public/localized-files/fr/`
6. `public/localized-files/en_ALL/`
7. `public/localized-files/en/`
8. `public/`
9. 404 handling

With the directory above, `index.html` is served from `fr_ca/`. For `awesome-page.html`, which has no exact match anywhere, the `404.html` of `fr/` is served. If both `fr/` and `fr_ALL/` exist, `fr_ALL/` is served first.

### Override language and country codes with cookies

Set the `firebase-country-override` and `firebase-language-override` cookies to test combinations or to implement a language picker:

```
document.cookie = "firebase-country-override=ca";
document.cookie = "firebase-language-override=fr,en";
```

## Notes

- Language cookie overrides must be a comma-separated list of codes in order of preference, without subtags or quality values. Cookie overrides are not reflected in logs.
- Country and language selection is a convenience, not access control: cookies are set by the client, and every file in the public directory can be requested directly.
- Source: https://firebase.google.com/docs/hosting/i18n-rewrites (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Configure hosting behavior](./full-config.md)
- [Manage cache behavior](./manage-cache.md)
